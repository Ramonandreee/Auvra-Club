# 13 — Art Direction & Visual Identity (AAA / Fotorrealista)

> *Auvra Club (codinome Project ATLAS) — Bíblia de Pré-Produção*
> Documento 13 de 13 · Confidencial
> *Inclui: Identidade Visual, Design System (UI), Direção de Arte 3D Fotorrealista, Performance*

---

## 1. Filosofia Visual

> **Auvra Club não pode parecer software interno, painel administrativo, protótipo ou jogo indie. Tem de parecer feito por um grande estúdio.**

A identidade visual transmite, em cada tela e cada rua: **sucesso, crescimento, riqueza, poder empresarial, luxo discreto, tecnologia, eficiência, inovação.** O jogador deve *sentir* que constrói um império.

Bússola estética (em ordem de prioridade):
1. **Fidelidade física** (PBR, luz baseada em física) no mundo 3D.
2. **Luxo discreto** — premium sem espalhafato; cor usada com parcimônia.
3. **Consistência absoluta** — uma única linguagem (cantos, sombras, tipografia, espaçamento, animação).
4. **Minimalismo** — muito espaço negativo; informação aparece quando necessária.
5. **Polimento** — micro-animações, alinhamento perfeito, nada arbitrário.

> **Referência = nível de qualidade e acabamento das maiores produções contemporâneas.** Nada de copiar elementos característicos de franquias específicas. Toda identidade, arquitetura e direção de arte são **originais**.

## 2. Honestidade de Escopo (o que é alcançável onde)

| Camada | Onde vive | Teto de qualidade realista |
|--------|-----------|-----------------------------|
| **UI / HUD / menus** | O jogo web `town/` (HTML/CSS) | Interface premium responsiva (§3) |
| **Mundo 3D jogável hoje** | `town/` — Wall Street (Three.js/WebGL) | Estilizado-realista; tone mapping, bloom, env reflections, fog, materiais PBR-ish. **Não** é fotorrealismo |
| **Fotorrealismo pleno** | Produção futura em **UE5.6** — ver [doc 10](10-TECHNICAL-ARCHITECTURE.md), [doc 11](11-PRODUCTION-PLAN.md) | MetaHuman, Nanite, Lumen/GI, vegetação por folha, materiais PBR completos |

> Fotorrealismo "indistinguível de uma foto" é a **produção em engine** (Lumen GI, ray tracing, MetaHumans, Nanite, vegetação procedural). Este documento define a **direção** que essa produção persegue, e o **design system** que já elevamos na UI dos protótipos.

## 3. Design System (UI) — a linguagem única

Aplicado no HUD e nos menus do jogo (`town/`). Os componentes principais compartilham **design tokens**.

### 3.1 Grid & espaçamento
- **Base 8px.** Escala: 4 · 8 · 12 · 16 · 24 · 32 · 48 · 64.
- Respiros generosos; densidade controlada; nada apertado, nada esparso.

### 3.2 Raios (cantos)
`--r-sm` de 8 px para controles, `--r-md` de 12 px para painéis e `--r-lg` de 16 px para as janelas do editor.

### 3.3 Elevação (sombras) & profundidade
A elevação usa `--e-1` nos controles, `--e-2` nos painéis e `--e-3` nos modais. Superfícies azul-carvão e bordas sólidas mantêm o texto legível sobre a cidade.

### 3.4 Cor (paleta refinada, pouca cor)
- **Base:** near-black levemente azulado (`#080c12` → `#121a24`), em camadas de superfície translúcida.
- **Acento único:** **ouro discreto** (`#edd18e` / `#caa762`) — usado só para destacar o que importa (valores, foco, marca).
- **Funcionais (econômicas):** verde (`#77deb0`), vermelho (`#ff9b96`), azul (`#9acaff`).
- **Texto:** alto contraste off-white (`#f0f3f7`), muted, dim. A cor de legenda é `#bcc7d3` sobre as superfícies escuras.

### 3.5 Tipografia
- Georgia em títulos e marca, com fonte de sistema em controles, texto e valores. Corpo de 14 px e legendas de 11 px.
- **Números sempre `tabular-nums`** (alinhamento de valores monetários).
- Poucos tamanhos; peso e tracking fazem a hierarquia, não dezenas de tamanhos.

### 3.6 Movimento
- `--motion` usa 140 ms com `ease-out` nos controles e nos avisos. O foco por teclado usa um anel dourado.
- `prefers-reduced-motion` desliga transições e animações da interface.

### 3.7 Componentes (todos conversam entre si)
Topbar (glass) · Cards (glass + realce) · Tabs (segmented control) · Botões (primary/gold, secondary, ghost, small; estados hover/active/focus/disabled) · Inputs · Modais · Rows/listas · KPIs · Tags/pills · Barras · Toast (glass) · Radar/HUD · Prompt contextual. **Um só vocabulário visual.**

### 3.8 Personagens no jogo web

O editor usa abas de Corpo, Rosto, Cabelo, Roupa e Acessórios, com prévia 3D independente da
iluminação da cidade. A câmera se aproxima nas abas de rosto e cabelo. Os controles principais
ocupam pelo menos 44 px, com safe areas nos quatro lados para telas de 640 × 360 a 932 × 430.

A silhueta segue uma proporção de aproximadamente 7,5 cabeças e permite ajustar massa, altura,
ombros, quadril, cintura e traços faciais. Anéis conectados formam o tronco e os membros, com
pesos suaves no ombro, cotovelo, quadril, joelho e pescoço. Mãos, dedos agrupados, pés e mandíbula
têm ossos próprios. Variação de cor por vértice e sombreamento no atlas de rosto dão profundidade
à pele. Cabelo em cascas usa variação direcional de brilho e recorte alpha nas pontas.
Lã, algodão e couro têm regiões de rugosidade próprias no atlas. As camadas de vestuário e os
acessórios seguem o rig em uma única malha por pessoa.

Parado, o personagem respira, muda o apoio e move a cabeça. A velocidade altera a passada durante
a caminhada e a corrida. O rig mistura essas poses com os gestos de telefone e café. O LOD0
preserva detalhes de rosto, cabelo e roupa. O LOD1 reduz a malha e o LOD2 simplifica a silhueta
da multidão. O cache reutiliza geometrias por aparência e LOD e compartilha materiais por atlas.

## 4. Direção de Arte 3D (alvo fotorrealista — produção UE5)

### 4.1 Materiais (PBR completo)
Todo material: **Albedo · Normal · Roughness · Metallic · AO · (Height quando necessário).**
- **Vidro:** espessura, refração, reflexão, transparência física.
- **Metal:** resposta correta à luz + reflexos.
- **Madeira:** fibras naturais. **Concreto:** desgaste. **Asfalto:** rachaduras, remendos, variação. **Mármore/cerâmica/plástico/água:** cada um com assinatura física.

### 4.2 Iluminação (baseada em física)
GI (Lumen) · sombras em cascata + suaves · luz indireta/bounce · reflexos em tempo real (Lumen/SSR) · AO · volumetria (god rays, neblina) · céu físico · **exposição automática / adaptação dos olhos** · Golden Hour, noite convincente, neon e luzes urbanas.

### 4.3 Personagens (padrão captura facial/corporal)
Anatomia correta, biotipos/idades/etnias variados, pele com poros e microdetalhe, rugas, barba/cabelo por fios, sobrancelhas/cílios, olhos fisicamente corretos, dentes, unhas, imperfeições. Roupas com materiais distintos (algodão, couro, jeans, lã, seda, sintéticos) reagindo à luz. **Pipeline: MetaHuman** ([doc 07](07-NPC-AI-ARCHITECTURE.md), [doc 10](10-TECHNICAL-ARCHITECTURE.md)).

### 4.4 Animação (sem sensação robótica)
Aceleração/desaceleração natural, peso e transferência de massa, movimento secundário, correções de equilíbrio, respiração, micromovimentos involuntários, piscadas, olhar dinâmico, faciais sutis.

### 4.5 Veículos
Interior modelado, painel, bancos com costuras, cintos, volante, espelhos, suspensão funcional, pneus/freios/discos/pinças, pintura multicamadas, reflexos, sujeira dinâmica e desgaste progressivo. Cada categoria com identidade própria; nada genérico.

### 4.6 Cidade (Nova York viva, a partir de Wall Street)
Fachadas únicas (sem repetição perceptível), vitrines e interiores visíveis com luz interna, letreiros/placas, semáforos, postes, cabos, lixeiras, bancos, hidrantes, caixas elétricas, bueiros, calçadas detalhadas, ciclovias, sinalização horizontal, vegetação urbana. Cada região conta uma história: financeiro, comercial, residencial, industrial, portuário, rural — coerentes com [doc 04](04-WORLD-DESIGN.md).
**Assinatura de Nova York (obrigatória):** cânions de calcário e vidro da Wall Street, marcos fiéis (Trinity, Federal Hall, a Bolsa, 40 Wall…), táxis amarelos, caixas d'água de madeira nos telhados, escadas de incêndio nos prédios de tijolo, entradas de metrô com globos verdes, chaminés de vapor listradas no asfalto, placas verdes de esquina, balizadores de segurança. **Sem marcas reais** em fachadas e letreiros (ver [04](04-WORLD-DESIGN.md) §1).

### 4.7 Vegetação
Árvores completas (galhos, folhas individuais, variação), arbustos, flores, capim; vento, sombras próprias, subsurface (luz atravessando folhas); compatível com o bioma da região.

### 4.8 Atmosfera & vida
Pássaros, insetos, fumaça distante, poeira, folhas ao vento, vapor de bueiros, poças e reflexos pós-chuva, marcas de pneu, lixo ocasional, pedestres e trânsito coerentes. **Cada rua transmite atividade constante.**

### 4.9 Céu & clima
Nuvens volumétricas, nascer/pôr do sol, lua, estrelas, mudança de luz ao longo do dia; sistema de clima (sol, chuva, garoa, tempestade, neblina, vento), cada um alterando a atmosfera.

### 4.10 Efeitos (sem exagero)
Bloom discreto, motion blur configurável, DOF, SSR, partículas (dust/smoke/rain), heat haze, lens dirt e lens flare discretos.

## 4.1 Referências de personagem (v1, nov/2026)
Folhas geradas no ChatGPT pelo dono do projeto. São o **alvo visual** dos personagens do jogo web: o artista ou o Claude ajusta o modelo do MakeHuman para se aproximar delas. Não são assets do jogo. Ficam em [`art/personagens/`](art/personagens/):

| Arquivo | O que define |
|---|---|
| `01-executivo-folha.jpg` | Executivo de referência: terno grafite slim, camisa branca, gravata marinho; proporções; linha do cabelo |
| `02-executiva-folha.jpg` | Executiva: tailleur grafite, blusa off-white, saia lápis, coque baixo |
| `03-diversidade.jpg` | 6 pessoas: tons de pele, idades e cabelos variados com a mesma roupa social |
| `04-roupas-por-fase.jpg` | Guarda-roupa por fase: casual → social → terno → alfaiataria → luxo (masculino e feminino) |
| `05-acessorios.jpg` | Acessórios isolados (base para modelos 3D dos acessórios) |

**Fluxo ChatGPT + Claude:** o ChatGPT gera imagens, texturas e conceitos (sem marcas reais, fundo neutro). O Claude integra no jogo (código, 3D, iluminação, tingimento) e valida no celular. As texturas de tecido do jogo (`town/models/tex/`) saíram desse fluxo.

## 5. Mundo como UI (diegese) & Multiplayer-ready
- HUD minimalista; informação contextual; menus inteligentes; transições cinematográficas (alinha com [doc 09](09-UX-UI.md)).
- Design **preparado para multiplayer**: nomes de jogadores, indicadores, listas eficientes, chat, convites, guildas, empresas, mercado — componentizados e escaláveis desde já ([doc 10](10-TECHNICAL-ARCHITECTURE.md) §6).

## 6. Responsividade
Funciona sem quebra em UltraWide, 4K, 2K, 1080p, 1366×768, Windows com escala, Linux e (futuro) Steam Deck. Tokens + grid garantem proporção em qualquer resolução.

## 7. Performance (visual AAA sem desperdício)
LOD, instancing, occlusion culling, streaming (World Partition), texture streaming + mipmaps, meshes otimizadas, **Nanite** quando aplicável, **Virtual Textures**, bom uso de memória. Cada ganho visual respeita o budget por distrito ([doc 10](10-TECHNICAL-ARCHITECTURE.md) §10).

## 8. Organização (tema reutilizável)
Tema global + design tokens + componentes reutilizáveis; zero duplicação; nada de medidas mágicas. A UI dos protótipos já segue isto; a produção UE5 espelha os mesmos tokens em UMG/Slate.

---

> **Anterior:** [← 12 — Business Plan](12-BUSINESS-PLAN.md) · **Voltar ao índice:** [README](../README.md)
