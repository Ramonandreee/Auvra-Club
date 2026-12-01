# Carros do ChatGPT → jogo

Gera `town/models/cars/` (texturas `car0..5.webp`, interiores `int*.webp` e `cars.json`, embutido no `index.html` como `CARX`)
a partir das folhas de vistas técnicas geradas no ChatGPT (lateral, frente, traseira e cima, fundo branco).

1. `views.py boxes.json` — acha as 4 vistas de cada folha.
2. `wheels3.py prof.json <dbg>` — acha as rodas (centro, aro e raio do pneu) na vista lateral.
3. `build.py prof.json town/models/cars <dbg>` — mede teto, largura e seções; grava a textura RGBA
   (alfa 255 = pintura que pode mudar de cor, 128 = faróis/lanternas que acendem à noite) e o `cars.json`.

Os caminhos das imagens de entrada (`up=`/`F=`) apontam para os uploads da sessão: ajuste antes de rodar de novo.
Requer `numpy`, `scipy`, `Pillow` e `opencv-python-headless`.
