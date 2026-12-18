"""ECLIPSE proof scene: original metallic title and orbital geometry."""
import bpy, math, sys, argparse
from pathlib import Path
from mathutils import Vector
args=argparse.ArgumentParser()
args.add_argument('--output',default='output/demo')
args.add_argument('--preview',action='store_true')
opts=args.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
out=Path(opts.output).resolve();out.mkdir(parents=True,exist_ok=True)
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
scene=bpy.context.scene
scene.render.engine='CYCLES';scene.cycles.samples=80 if opts.preview else 128
scene.cycles.use_denoising=False  # Enable manually if build includes OIDN or OptiX.
scene.render.resolution_x=1080;scene.render.resolution_y=1920
scene.render.resolution_percentage=33 if opts.preview else 100
scene.render.fps=60;scene.frame_start=1;scene.frame_end=180
scene.render.image_settings.file_format='PNG'
scene.world.use_nodes=True;scene.world.node_tree.nodes.get('Background').inputs['Color'].default_value=(.008,.012,.02,1);scene.world.node_tree.nodes.get('Background').inputs['Strength'].default_value=.18
def mat(name,col,metal=0,rough=.35,em=0):
    m=bpy.data.materials.new(name);m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF')
    p.inputs['Base Color'].default_value=(*col,1);p.inputs['Metallic'].default_value=metal
    p.inputs['Roughness'].default_value=rough
    p.inputs['Emission Color'].default_value=(*col,1);p.inputs['Emission Strength'].default_value=em
    return m
chrome=mat('Titanium',(0.40,.46,.56),.9,.25)
dark=mat('Obsidian',(.018,.025,.040),.65,.32)
amber=mat('Amber filament',(1,.28,.045),.4,.35,3)
teal=mat('Cyan filament',(.04,.65,1),.3,.35,2)
def aim(obj,point): obj.rotation_euler=(Vector(point)-obj.location).to_track_quat('-Z','Y').to_euler()
def area(name,loc,col,power,size,target=(0,0,1)):
    bpy.ops.object.light_add(type='AREA',location=loc)
    o=bpy.context.object;o.name=name;o.data.color=col;o.data.energy=power;o.data.shape='DISK';o.data.size=size;aim(o,target)
def text(body,loc,size,material,extrude,bevel):
    bpy.ops.object.text_add(location=loc,rotation=(math.pi/2,0,0))
    o=bpy.context.object;o.data.body=body;o.data.align_x='CENTER';o.data.align_y='CENTER';o.data.size=size;o.data.extrude=extrude;o.data.bevel_depth=bevel;o.data.bevel_resolution=4;o.data.materials.append(material);return o
title=text('ECLIPSE',(0,0,1.7),.84,chrome,.12,.025)
sub=text('THE SPACE BETWEEN',(0,-.05,1.10),.15,teal,.006,.002)
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.36));bpy.context.object.data.materials.append(dark)
for i in range(5):
    bpy.ops.mesh.primitive_torus_add(major_radius=1.65+i*.24,minor_radius=.014+(i%2)*.01,major_segments=96,minor_segments=12,location=(0,.35+i*.12,1.7),rotation=(math.pi/2+i*.10,0,i*.14))
    o=bpy.context.object;o.data.materials.append(amber if i%2==0 else teal)
    o.keyframe_insert(data_path='rotation_euler',frame=1)
    o.rotation_euler.z+=.65+i*.08;o.rotation_euler.x+=.2;o.keyframe_insert(data_path='rotation_euler',frame=180)
# Geometric satellites. Fixed deterministic positions.
for i in range(18):
    a=2*math.pi*i/18;r=2.25+(i%3)*.12
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.035+(i%3)*.015,location=(r*math.cos(a),.1+(i%4)*.35,1.7+r*math.sin(a)))
    bpy.context.object.data.materials.append(amber if i%3 else teal)
area('Amber key',(-3,-3,5),(1,.37,.09),900,3)
area('Cyan rim',(3,0,4),(.08,.6,1),1100,3)
area('White softbox',(0,-5,5),(.9,.95,1),450,4)
bpy.ops.object.camera_add(location=(.8,-8.8,3.0));cam=bpy.context.object;scene.camera=cam
cam.data.lens=36;aim(cam,(0,0,1.7))
cam.keyframe_insert(data_path='location',frame=1);cam.keyframe_insert(data_path='rotation_euler',frame=1)
cam.location=(-.45,-7.7,2.65);aim(cam,(0,0,1.7))
cam.keyframe_insert(data_path='location',frame=180);cam.keyframe_insert(data_path='rotation_euler',frame=180)
scene.frame_set(90)
scene.render.filepath='//frame_'
bpy.ops.wm.save_as_mainfile(filepath=str(out/'Eclipse.blend'))
if opts.preview:
    scene.render.filepath=str(out/'proof.png');bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
