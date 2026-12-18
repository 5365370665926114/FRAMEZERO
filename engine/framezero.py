"""FRAMEZERO: local media analysis and technical validation."""
import argparse, hashlib, json, shutil, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

def run(*args):
    p = subprocess.run([str(x) for x in args], capture_output=True, check=False)
    if p.returncode:
        raise RuntimeError(f"{args[0]} failed: {p.stderr.decode(errors='replace')[-1800:]}")
    return p.stdout

def probe(path):
    return json.loads(run('ffprobe','-v','error','-show_streams','-show_format','-of','json',path))

def sha(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return h.hexdigest()

def maxima(values, threshold, min_gap):
    candidates=[i for i in range(1,len(values)-1) if values[i]>=threshold and values[i]>values[i-1] and values[i]>=values[i+1]]
    selected=[]
    for i in sorted(candidates,key=lambda i:values[i], reverse=True):
        if all(abs(i-j)>=min_gap for j in selected): selected.append(i)
    return sorted(selected)

def audio(path, has_audio):
    if not has_audio: return {'present': False}
    sr=22050; hop=256; n=1024
    raw=run('ffmpeg','-v','error','-i',path,'-vn','-af','pan=mono|c0=c0','-ar',sr,'-f','f32le','-')
    x=np.frombuffer(raw,dtype='<f4')
    if len(x)<n:return {'present':True,'peaks_seconds':[]}
    frames=np.lib.stride_tricks.sliding_window_view(x,n)[::hop]
    spec=np.log1p(np.abs(np.fft.rfft(frames*np.hanning(n),axis=1)))
    flux=np.r_[0,np.maximum(np.diff(spec,axis=0),0).sum(axis=1)]
    peaks=maxima(flux,float(np.percentile(flux,85)),round(.12*sr/hop))
    centered=flux-flux.mean(); ac=np.correlate(centered,centered,'full')[len(centered)-1:]
    lo=round(60/200*sr/hop); hi=min(len(ac)-1,round(60/65*sr/hop))
    bpm=None
    if hi>lo and ac[0]>1e-9:
        lag=lo+int(np.argmax(ac[lo:hi+1]))
        if ac[lag]/ac[0]>.08:bpm=round(60*sr/(lag*hop),1)
    return {'present':True,'sample_rate_analysis':sr,'estimated_bpm_not_verified':bpm,'peak_level_dbfs':round(float(20*np.log10(max(1e-9,np.max(np.abs(x))))),2),'peak_candidates_seconds':[round((i*hop+n/2)/sr,3) for i in peaks]}

def cuts(path):
    rate=15; w,h=96,96
    raw=run('ffmpeg','-v','error','-i',path,'-an','-vf',f'fps={rate},scale={w}:{h},format=gray','-f','rawvideo','-threads','1','-')
    ar=np.frombuffer(raw,dtype=np.uint8).reshape(-1,h,w).astype(np.float32)/255
    if len(ar)<3: return []
    diff=np.r_[0,np.abs(np.diff(ar,axis=0)).mean(axis=(1,2))]
    threshold=max(.15,float(np.percentile(diff,91)))
    return [{'seconds':round(i/rate,3),'difference':round(float(diff[i]),3)} for i in maxima(diff,threshold,3)]

def sheet(path,out,duration):
    rate=2; w,h=224,224
    raw=run('ffmpeg','-v','error','-i',path,'-an','-vf',f'fps={rate},scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,format=rgb24','-f','rawvideo','-threads','1','-')
    frames=np.frombuffer(raw,dtype=np.uint8).reshape(-1,h,w,3)
    cols=5; cellh=h+22
    canvas=Image.new('RGB',(cols*w,((len(frames)+cols-1)//cols)*cellh),(18,18,20)); d=ImageDraw.Draw(canvas)
    for i,f in enumerate(frames):
        xx=(i%cols)*w; yy=(i//cols)*cellh
        canvas.paste(Image.fromarray(f),(xx,yy));d.text((xx+6,yy+h+3),f'~{i/rate:05.2f}s',fill='white')
    canvas.save(out,quality=90)

def analyze(path,out):
    meta=probe(path); v=next(s for s in meta['streams'] if s['codec_type']=='video')
    duration=float(meta['format']['duration']); out.mkdir(parents=True,exist_ok=True)
    result={'file':path.name,'sha256':sha(path),'size_bytes':path.stat().st_size,'duration':duration,'width':v['width'],'height':v['height'],'frame_rate':v['avg_frame_rate'],'codec':v['codec_name'],'possible_cuts':cuts(path),'audio':audio(path, any(s['codec_type']=='audio' for s in meta['streams'])),'notes':'Automated candidates only; verify against original playback. Contact sheet times approximate.'}
    (out/(path.stem+'.json')).write_text(json.dumps(result,indent=2),encoding='utf-8')
    sheet(path,out/(path.stem+'.jpg'),duration)
    return result

def validate(plan):
    for k in ('fps','width','height','duration_frames'):
        if type(plan.get(k)) is not int or plan[k]<=0:raise ValueError(f'{k} must be positive integer')
    if not plan.get('scenes'):raise ValueError('At least one scene required')
    end=0; seen=set()
    for scene in plan['scenes']:
        sid=scene.get('id')
        if not sid or sid in seen:raise ValueError('scene id must be unique')
        seen.add(sid)
        if type(scene.get('start')) is not int or type(scene.get('end')) is not int or scene['start']!=end or scene['end']<=scene['start']:raise ValueError('scene ranges must be contiguous, positive, integer frames')
        end=scene['end']
    if end!=plan['duration_frames']:raise ValueError('scene ranges must span duration')

def main():
    p=argparse.ArgumentParser(); sub=p.add_subparsers(dest='cmd',required=True)
    sub.add_parser('doctor'); a=sub.add_parser('analyze');a.add_argument('path',type=Path);a.add_argument('--output',type=Path,required=True)
    a=sub.add_parser('validate');a.add_argument('path',type=Path)
    a=sub.add_parser('inspect');a.add_argument('path',type=Path)
    a=sub.add_parser('encode');a.add_argument('pattern');a.add_argument('output',type=Path);a.add_argument('--fps',type=int,default=60);a.add_argument('--audio',type=Path)
    args=p.parse_args()
    if args.cmd=='doctor':
        for tool in ['python','ffmpeg','ffprobe','blender','aerender','afterfx','claude','git','gh']:
            print(f'{tool}: {shutil.which(tool) or "not on PATH (check local installation)"}')
    elif args.cmd=='validate':
        validate(json.loads(args.path.read_text(encoding='utf8')));print('PASS: valid scene plan')
    elif args.cmd=='analyze':
        files=sorted(args.path.glob('*.mp4')) if args.path.is_dir() else [args.path]
        if not files:raise ValueError('No MP4 files')
        for f in files: print(json.dumps(analyze(f,args.output),ensure_ascii=False))
    elif args.cmd=='inspect':
        data=probe(args.path);run('ffmpeg','-v','error','-xerror','-i',args.path,'-f','null','-');print(json.dumps(data,indent=2));print('PASS: decoded without reported errors')
    elif args.cmd=='encode':
        if args.fps<=0:raise ValueError('fps must be positive')
        args.output.parent.mkdir(parents=True,exist_ok=True); extra=['-i',args.audio,'-c:a','aac','-b:a','192k','-shortest'] if args.audio else []
        run('ffmpeg','-n','-v','error','-framerate',args.fps,'-i',args.pattern,*extra,'-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',args.output)
        run('ffmpeg','-v','error','-xerror','-i',args.output,'-f','null','-');print(args.output)
if __name__=='__main__':
    try: main()
    except (RuntimeError,ValueError,OSError) as e:print(f'ERROR: {e}',file=sys.stderr);sys.exit(1)
