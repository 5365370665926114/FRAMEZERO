# Pipeline de produção
1. Ingestão: ffprobe, hashes, frame rate, aspect ratio, áudio e licença; manter originais.
2. Análise: CLI analyze detecta candidatos de corte e picos, gera contact sheet; revisão humana/visual é obrigatória.
3. Direção: escolha um conceito, protagonista, tensão e resolução; 2–3 paletas e escolha baseada em teste.
4. Planejamento: JSON com duração em frames, fps, dimensão, cenas contíguas, motivo, câmera, luz, efeito, áudio.
5. Assets: modelos/footage próprios ou licenciados, fontes locais autorizadas, arquivos de referência separados.
6. Layout: montar cenas com animação de câmera e provas estáticas; testar mobile e enquadramento.
7. Render 3D: Blender com passes RGBA, depth/mist e cryptomatte quando necessários; sequência EXR/PNG, nunca apenas MP4 intermediário se for compor.
8. Composição: After Effects — organizar precomps, máscaras, tracking/animação, refino de matte, grade e efeitos ópticos.
9. Música: alinhar cortes pelo mapa auditivo; não quantizar toda a montagem.
10. QA: primeiro provas, depois proxy, master, comparação A/B. Conferir sincronização frame a frame nas transições.
11. Entrega: MP4 H.264 yuv420p AAC, master de alta qualidade quando possível, fontes editáveis, relatório técnico e logs. Para plataforma vertical, checar áreas de UI e margens com preview real.

## Fluxo recomendado
- `python engine/framezero.py validate projects/demo.json`
- `python engine/framezero.py analyze references/videos --output references/analysis`
- `blender -b -t 4 -P blender/demo.py -- --output output/demo --preview`
- `python engine/framezero.py inspect caminho.mp4`
- `python engine/framezero.py encode output/demo/frame_%04d.png output/demo.mp4 --fps 60`
- After Effects: execute JSX no aplicativo; exporte .aep compatível; valide aerender com caminho instalado.
