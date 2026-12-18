# Catálogo técnico (backlog criativo, não recursos já implementados)
| Família | Técnicas candidatas | Implementação |
|---|---|---|
| Câmera | dolly, orbit, truck, crane, parallax, whip, rack focus, dolly zoom, handheld damped | rig de câmera e curvas, focal length, DOF |
| Tempo | remap, speed ramp, freeze, reverberação temporal, hold, reverse, match cut | keyframes, máscaras pós-remap, optical flow revisado |
| Tipografia | extrusão, bevel, liquid metal, chrome, fracture, letter assembly, deform, kinetic, tracked type | Blender text/mesh, AE per-character animator |
| Vidro | refração, gotas, vidro quebrado, prismas, espelhos, lens warp | shader transmission, normals, geometry, displacement |
| Partículas | vortex, dust, embers, sparks, trails, orbit, dissolve, flock | geometry nodes, instancing, simulação |
| Iluminação | rim, spot, volumetric rays, flicker controlado, ambient, emissive accents | luz de área, volume, HDRI autorizado |
| Composição | roto, masks, matte, tracking, occlusion, depth fog, foreground layers | AE, passes, máscaras animadas |
| Transições | shape match, occlusion wipe, lens pass, portal, shutter, zoom through, reflection match | composição temporal e movimento compartilhado |
| Color | split tones, selective hue, curves, film grain, halation, bloom, highlight rolloff | grade por plano e ajuste global |
| UI motion | voting reveal, cards, counters, HUD, kinetic grids, icon morph | shapes originais, animation curves |
## Padrão de implementação
Cada efeito implementado deve ter documentação, parâmetros, cena de prova, fixture de teste e limites. Para efeito com simulação, fixar seed; cachear resultados e revisar artefatos. Não invocar plugins ausentes. Não reproduzir assinaturas de autores.
