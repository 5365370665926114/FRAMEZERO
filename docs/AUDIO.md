# Montagem musical
O analisador extrai primeiro canal de áudio em PCM mono 22050 Hz. Calcula mudanças de energia e fluxo espectral em janelas sobrepostas; detecta máximos locais como candidatos de impacto. BPM sugerido via autocorrelação é estimativa e pode estar em meio/dobro tempo. Confirme ouvindo a faixa.
- Divida em intro, preparação, mudança de energia, clímax e fim.
- Anote transientes importantes; classifique kick, snare, vocal e efeitos por audição.
- Defina markers em frames: round(segundos * fps). Deslocamentos criativos de 1–3 frames podem gerar antecipação ou resposta.
- Reserve silêncio/contraste e ajuste ritmo do movimento, não só cortes.
- Evite clipping e efeitos que abafem vocais. Use fades curtos em cortes de áudio.
- Música de referência não é licença de reutilização.
