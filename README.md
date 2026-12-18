# FRAMEZERO
Estúdio de motion design cinematográfico programável para Claude Code. Base de produção e estudo de edits, não um filtro automático nem garantia de viralização.

## Iniciar no Windows
1. Instale Python 3.11+, FFmpeg (incluindo ffprobe), Blender 4.3+, Git e GitHub CLI; After Effects é opcional/licenciado, mas recomendado para composição avançada.
2. Abra PowerShell na raiz e execute `powershell -ExecutionPolicy Bypass -File scripts/setup.ps1`.
3. Execute `python engine/framezero.py doctor`.
4. Execute `python engine/framezero.py analyze references/videos --output references/analysis`.
5. Abra Claude Code nesta pasta com `claude`. Solicite: "Leia CLAUDE.md e docs/; produza um edit original com as minhas mídias, seguindo o pipeline e entregando render verificável."
6. Para testar o motor 3D: `blender -b -t 4 -P blender/demo.py -- --output output/demo --preview`. O comando cria uma cena editável e renderiza um frame de prova. Retire --preview para renderizar a animação inteira.
7. After Effects: File > Scripts > Run Script File > `after-effects/demo.jsx`. Salve o projeto .aep em output/. Renderize usando aerender conforme a configuração local.

## Conteúdo
- `references/videos/`: quatro MP4 originais recebidos, apenas para estudo; não são licenciados pelo projeto.
- `references/analysis/`: metadados, hashes, folhas de contato, estimativas de picos de áudio e possíveis cortes.
- `CLAUDE.md`, `docs/`, `.claude/commands/`: direção, regras, guias e comandos de produção.
- `engine/`: análise e inspeção técnica, validação de plano e codificação de sequência.
- `blender/`, `after-effects/`: demos editáveis e código para expansão.
- `projects/demo.json`: exemplo de plano temporal original.
- `tests/`: testes da lógica; After Effects requer validação no seu PC.

## Publicar
Execute `powershell -ExecutionPolicy Bypass -File scripts/PUBLICAR-GITHUB.ps1`. O script usa a sua sessão do GitHub CLI e cria FRAMEZERO como PUBLICO, caso ainda não exista. Não sobrescreve repositório existente. A publicação inclui os MP4 originais; confirme antes que possui autorização de republicação. Nenhuma credencial é salva neste projeto.

## Limites
O Blender e o After Effects são motores reais; Claude escreve e executa código, mas não substitui aquisição/licenciamento de material, supervisão visual e revisão criativa. O código inicial não implementa todos os VFX descritos: o catálogo é um backlog técnico. Não publique mídia sem autorização.
