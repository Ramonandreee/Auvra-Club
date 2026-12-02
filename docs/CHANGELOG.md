# Changelog — Bíblia de Pré-Produção (Project ATLAS / MOGUL)

Registro de versões da documentação de pré-produção. Segue versionamento semântico de documento (Major.Minor).

## 2.43.1 — 2026-12-02
- **perf(town): jogo mais fluido (frente 1 do plano "qualidade AAA no celular").**
  - **Medido antes:** na rua, ao meio-dia, eram ~220 chamadas de desenho e ~680 mil triângulos por quadro. O código do jogo usa menos de 3% do tempo; o resto é desenho na placa de vídeo, que é onde está o corte.
  - **Cortes sem mudança visível de perto:** as 3.400 luzinhas de Natal viraram pontos de luz (antes cada uma era uma esfera de 20 triângulos, 68 mil no total). Guirlandas dos postes, lixeiras e hidrantes ficaram com bem menos triângulos e o mobiliário deixou de projetar sombra. Os carros novos ficaram com metade das fatias (~9 mil → ~3,5 mil triângulos), já que o detalhe está na textura.
  - **Longe da câmera:** pessoas a mais de 72 m e carros a mais de 150 m deixam de ser desenhados (50/110 m na qualidade baixa e 105/210 m na alta). A lógica (colisão, trânsito) continua igual, e ninguém troca de aparência.
  - **Sombra mais leve** na qualidade média (filtro simples); a sombra suave fica só na alta.
  - **Qualidade automática:** nos primeiros segundos de partida, o jogo mede o FPS real. Se estiver abaixo de 30 (ou de 45 na alta), baixa um nível de gráficos e avisa. Escolher a qualidade manualmente em Ajustes desliga o ajuste automático.
  - **Resultado no teste (mesma cena):** triângulos de ~680 mil para ~495 mil (−27%) e chamadas de 220 para 196. No teste automático, a entrada na partida caiu de 30–40 s para ~5,5 s, e o personagem percorreu 4× mais distância no mesmo tempo.

## 2.43.0 — 2026-12-01
- **feat(town): carros novos, desenhados pelo ChatGPT.**
  - **6 carros novos** (sedã usado, sedã executivo, SUV de luxo, esportivo, supercarro e limusine), feitos a partir de folhas de vistas técnicas geradas no ChatGPT. Para cada folha, o jogo mede a silhueta lateral, a largura vista de cima, a seção vista de frente e de trás e as rodas, e monta a carroceria em fatias. A própria folha vira a textura: cada face usa a vista que olha para ela, então faróis, grades, frisos, vidros e lanternas são os desenhos do ChatGPT. As rodas são 3D, com o aro desenhado na folha.
  - **Onde aparecem:** concessionária, sua garagem, o carro que você dirige, Rydr (X, Comfort e Black), jogadores online de carro e o trânsito: sedãs, SUVs, executivos pretos, esportivos e os táxis amarelos (o sedã pintado de amarelo, com luminoso no teto). Hatch, picape, van, caminhão, ônibus e moto seguem com os modelos antigos.
  - **Pintura:** a textura tem uma máscara de pintura, então a pintura da garagem (8 cores) funciona em todos os carros e o trânsito ganha variedade de cores. Nos carros pretos repintados, o teto fica preto (acabamento em dois tons).
  - **À noite:** faróis e lanternas da textura acendem.
  - **Câmera de dentro:** cada carro tem o interior gerado no ChatGPT (couro caramelo no executivo, alcântara com amarelo no supercarro, bege na limusine…), com os vidros recortados para ver a rua real. Funciona no Rydr (botão de câmera) e, novo, no seu carro: um botão 👁️ aparece enquanto você dirige.
  - Scripts de conversão em `tools/cars/`.

## 2.42.1 — 2026-12-01
- **feat(town): heliponto de cobertura realista.**
  - **Estrutura:** a plataforma de aço fica sobre colunas com contraventamento, vigas de borda, longarinas por baixo e calha. As chapas de 1 m em volta foram trocadas por **rede de proteção inclinada**, com quadro e suportes, como nos helipontos de verdade.
  - **Piso:** pranchas de alumínio antiderrapantes, borda branca da área de toque, círculo de pouso amarelo, H grande, limite de peso "6.0" e marcas dos esquis.
  - **Acesso:** **casa do elevador** no canto, com painéis de alumínio, faixa de vidro com montantes (acesa por dentro à noite), laje de concreto, portas de aço com moldura dourada, botoeira, letreiro "ELEVADOR · SAÍDA", farol vermelho no teto e armário de extintor. Você chega saindo do elevador; para descer, anda até a porta dele.
  - **Escada de emergência:** alçapão com guarda-corpo amarelo, placa "SAÍDA DE EMERGÊNCIA" e degraus descendo até a cobertura do prédio.
  - **Detalhes:** luzes verdes no perímetro, luzes amarelas no círculo, holofotes nos cantos, biruta laranja e branca balançando com o vento e canhão de espuma.

## 2.42.0 — 2026-12-01
- **feat(town): helicóptero novo, desenhado pelo ChatGPT.**
  - **Exterior:** modelado a partir das vistas técnicas geradas no ChatGPT. Fuselagem em seções, azul-marinho com parte de baixo grafite e faixa dourada que sobe da cabine até a cauda. Cabine envidraçada fumê com bolha no nariz e janelas laterais com batente da porta. Carenagem do motor com dois escapes cromados, rotor de 5 pás com pontas douradas e disco de giro. Cauda com rotor carenado (fenestron) de aro dourado e ventoinha de 10 pás girando, deriva com ponta dourada, estabilizador com placas nas pontas, esquis tubulares, luz de topo e antena.
  - **Cabine:** a câmera de dentro usa a imagem da cabine do ChatGPT (painel com 3 telas, console, manche, couro caramelo e carbono). Os vidros são recortados e mostram a cidade real do jogo. A imagem fica presa ao helicóptero e a câmera acompanha a inclinação da cabine. Dá para olhar um pouco para os lados e para cima ou baixo, sem sair da cabine. À noite, o interior escurece.
  - **Correção:** a câmera era atualizada um quadro antes do veículo andar, o que fazia a câmera de dentro "escorregar" na subida. Agora ela é atualizada depois.
  - **Curvas mais suaves:** a inclinação máxima nas curvas caiu de cerca de 45° para 13°.

## 2.41.1 — 2026-12-01
- **fix(town): passeio de helicóptero mais bonito.**
  - **Câmera de fora:** mais perto (13 m em vez de 24 m), com o helicóptero grande no quadro.
  - **Rotor:** ganhou um disco translúcido de giro.
  - **Câmera de dentro:** o casco fica escondido enquanto você está na cabine (antes a câmera ficava dentro da fuselagem e aparecia uma esfera preta enorme). A cabine ganhou painel fino com telas, molduras do para-brisa e da porta, teto, bancos e o piloto ao lado com fone. O olhar fica limitado a cerca de 110° para cada lado e não aponta direto para o chão, para não "entrar" no casco nem girar a imagem.

## 2.41.0 — 2026-12-01
- **feat(town): entradas e saídas vividas, e canceláveis.**
  - **Entrar só ao chegar à porta:** tocar em Entrar faz o personagem andar até a porta (com rota, se precisar). A porta abre quando ele se aproxima, ele atravessa e só então a tela escurece. Se você mexer o analógico no caminho, a entrada é cancelada: a porta fecha e aparece "Entrada cancelada". Antes, a entrada acontecia sozinha depois de 2,3 s, mesmo que você fosse para outro lado.
  - **Do lado de dentro:** o personagem aparece na porta e dá alguns passos para dentro, com a câmera dentro da sala mostrando a chegada (antes ela ficava atrás da parede).
  - **Sair e elevador:** Sair e Elevador também exigem ir até a porta (também canceláveis). Ao sair, a câmera fica do lado da rua e mostra o personagem saindo pela porta (antes ela olhava para o chão).
  - **Metrô:** Descer leva o personagem até a boca da escada antes de começar a descida (cancelável).
  - **Carro e Rydr:** o personagem vai até a porta do carro antes de entrar. Ao chegar de Rydr, ele desce pela lateral do carro e se afasta para a calçada.
  - **Balsa e helicóptero:** a balsa exige ir até o cais (cancelável). No helicóptero, o personagem caminha até a aeronave e embarca antes da decolagem.
  - Ações chamadas de longe (pelo celular ou pela agenda) continuam só com a transição.

## 2.40.1 — 2026-12-01
- **feat(town): escadaria de verdade no metrô.**
  - **Na rua:** a calçada ganhou um poço aberto em cada entrada, em vez da placa escura no chão. São 12 degraus de granito com focinho de metal descendo 3 m, paredes de azulejo, corrimãos, borda de granito, patamar e passagem coberta com a luz da estação no fundo.
  - **Andando na escada:** ao tocar em **Descer**, o personagem desce a escada até o túnel, e a cena continua na estação com ele descendo a escadaria até a plataforma. Em **Subir**, ele sobe a escadaria da estação até a luz do dia e sai pela escada da rua (a câmera mostra a subida de cima).
  - **Na estação:** escadaria de 12 degraus subindo da plataforma, com paredes de azulejo, corrimãos, teto inclinado e luz do dia lá em cima, no lugar do bloco sobre o buraco preto.
  - **Bancos:** agora têm ripas de madeira e pés de metal.
  - **Marquises das portarias:** ganharam tirantes de aço presos à parede.

## 2.40.0 — 2026-12-01
- **feat(town): metrô de verdade.** As 8 entradas viraram estações: perto da escada aparece **Descer**. Cada estação leva o nome da rua transversal mais próxima.
  - **Plataforma:** azulejos brancos com faixa de mosaico e o nome da estação, trilhos com dormentes, colunas verdes de aço, faixa amarela na borda, bancos (dá para sentar), luminárias, túneis nos dois lados, mapa da linha, a escada de volta para a rua e passageiros esperando. Não dá para cair nos trilhos.
  - **Viagem:** no mapa (ou na borda da plataforma) você escolhe a estação. A passagem custa $3 e vale para qualquer estação, e a viagem leva de 3 a 6 minutos de jogo, conforme a distância. O trem de 3 vagões de aço, com janelas acesas e faixa colorida, chega desacelerando e abre as portas. Você embarca e desce na outra estação, onde vê o trem fechar as portas e partir. Ao subir a escada, sai na rua da estação de destino.
  - De vez em quando passa um trem direto pela plataforma.
  - O metrô entrou no "Como jogar".

## 2.39.1 — 2026-12-01
- **feat(town): portaria própria na entrada dos prédios.** A porta não fica mais por cima de uma vitrine. O trecho central da fachada virou portaria: revestimento de pedra (granito nas torres, calcário nos residenciais), pilastras, cornija e rodapé, arandelas douradas e, nas torres e residenciais, bandeira de vidro sobre a porta e marquise. A bandeira acende à noite como saguão iluminado. Os toldos das lojas deixam de aparecer nesse trecho. Nas lojas com entrada própria, a portaria é mais estreita e mantém o letreiro e o toldo da loja.

## 2.39.0 — 2026-12-01
- **feat(town): fachadas de loja variadas.**
  - **8 tipos de loja de rua:** café, banco, farmácia, delicatessen, moda, floricultura, pizzaria e eletrônicos. Cada um tem letreiro com marca fictícia (Café Aurora, Halden Bank, Clarke Pharmacy, Corner Market, Maison Vell, Petal & Stem, Nonna's Pizza, Volt e outras) e vitrine temática: balcão e luminárias, caixa eletrônico, prateleiras e cruz verde, caixotes de frutas e "OPEN 24H", manequins, baldes de flores, forno e pizza, telas.
  - **4 combinações de fachada,** sorteadas por prédio, para a rua não repetir a mesma loja.
  - **Toldos 3D por loja,** alinhados com a vitrine e na cor da marca (listrados quando a marca tem duas ou três cores). Bancos e farmácias ficam sem toldo.
  - **À noite,** as vitrines acendem na cor de cada loja e os letreiros brilham (as telas ficam azuis, e o "OPEN" e a cruz da farmácia ficam neon).
  - O texto dos letreiros é desenhado já compensando a proporção da textura, para não sair esticado.

## 2.38.1 — 2026-12-01
- **feat(town): folhas e casca fotográficas nas árvores** (geradas no ChatGPT). As folhas são um cacho recortado com fundo transparente: a borda foi limpa e a textura virou um WebP de 512 px (~75 KB). A casca é sem emenda, com 256×512 px. Se não carregarem, o jogo usa as texturas geradas por código.

## 2.38.0 — 2026-12-01
- **feat(town): árvores de verdade e rua com detalhes de Nova York.**
  - **Árvores:** as bolas verdes de baixo polígono foram substituídas por árvores com tronco com casca, galhos e copa feita de cachos de folhas recortadas. Há 3 formatos, e cada árvore tem giro, tamanho e tom de verde próprios. As folhas balançam com o vento e a sombra no chão sai recortada. O custo para o celular fica praticamente igual ao das árvores antigas (tudo instanciado).
  - **Calçada:** hidrantes, lixeiras de arame, caixas de jornal coloridas e caixas de correio azuis (sem marca), sempre no meio-fio. Ficam longe de esquinas, postes, árvores, entradas do metrô e portas, e todos têm colisão.
  - **Asfalto:** tampas de bueiro de ferro e remendos com rachaduras espalhados pelas ruas.

## 2.37.3 — 2026-12-01
- **fix(town): metrô, helicóptero e Bowling Green.**
  - **Entradas do metrô:** saíram das esquinas e foram para o meio da calçada, encostadas no meio-fio, sem invadir a faixa de pedestres. Cada uma procura um lugar livre de postes, semáforos, placas e árvores. A colisão agora segue a orientação da escada, então o personagem não atravessa mais as grades. Degraus de granito e globos na boca da escada.
  - **Helicóptero:** decola e pousa na vertical, em cima do heliponto. Sobe acima dos prédios do caminho (calcula a altura dos prédios ao redor da rota) e não atravessa mais as torres. Na subida e na descida, ele vai mais devagar e não gira o nariz. Nos voos para outro heliponto, pousa no heliponto de destino.
  - **Bowling Green:** a chaminé de vapor que ficava no meio da rua foi removida. O touro de bronze foi para o centro da praça e foi esculpido de novo como peça única: cabeça baixa em investida, chifres, rabo erguido e focinho polido. O chafariz ganhou água: espelho d'água, bacia de cima com água, jato central, cortina de água escorrendo e gotas.
  - **Vitrines:** as lojas da rua têm vitrines mais altas que o personagem (~3,6 m), com letreiro, prateleiras e porta com puxador.

## 2.37.2 — 2026-12-01
- **feat(town): acessórios com forma de verdade:** pastas com aba e fechos, bolsa em trapézio, relógios com aro e pulseira, copo de café e celular.

## 2.37.1 — 2026-12-01
- **feat(town): carros mais detalhados.**
  - **Acabamento por peça:** pintura brilhante que reflete o céu, vidro escuro reflexivo, pneu de borracha fosca, cromados e plásticos foscos. Cada carro continua sendo um único objeto, com um único material: o acabamento vem de um atributo `pbr` por vértice, inferido pela cor da peça.
  - **Faróis e lanternas:** acendem à noite (faróis brancos, lanternas vermelhas, o luminoso do táxi). Durante o dia ficam levemente acesos.
  - **Bug corrigido:** faróis e lanternas ficavam enterrados dentro da carroceria e não apareciam.
  - **Detalhes novos:** rodas com 5 raios e cubo, frisos das portas e soleira, e maçanetas cromadas.

## 2.37.0 — 2026-12-01
- **feat(town): casa e escritório da empresa com mais detalhes, no padrão das lojas.**
  - **Casa (todas as categorias):**
    - criado-mudo com abajur aceso, tapete ao pé da cama e cortinas na janela;
    - livros de verdade nas 3 prateleiras da estante;
    - cozinha com armários altos, cooktop, pia com torneira e chaleira;
    - cabideiro com casaco perto da porta, quadro do skyline e luz quente no teto;
    - a partir do apartamento: mesa de centro e luminária de pé na sala.
  - **Escritório:**
    - parede de ripas de madeira atrás do logo, com faixa de luz, e piso de madeira na entrada;
    - área de espera com sofá e mesinha;
    - divisória, caneca e papéis em cada mesa;
    - estante de pastas, quadro branco com as metas do trimestre, impressora, bebedouro e quadros na parede da porta.
  - Só decoração: só as peças grandes bloqueiam a passagem, e os pontos de interação continuam alcançáveis.

## 2.36.0 — 2026-12-01
- **feat(town): texturas da cidade feitas com o ChatGPT.** Seis materiais sem emenda (asfalto, calçada em placas, calcário, granito, mármore e concreto), cerca de 370 KB no total, viram detalhe de superfície que multiplica a cor já existente:
  - **Chão:** asfalto nas ruas e placas de concreto nas calçadas e praças, escolhidos pelo tom do piso e projetados no espaço do mundo. O detalhe fica nítido de perto, onde antes o chão era uma imagem única e borrada, e some com a distância, sem padrão repetido.
  - **Fachadas:** calcário, concreto, granito ou mármore conforme o estilo do prédio, só na parede. O vidro fica de fora, porque o mapa de metal marca as janelas.
  - **Pedras soltas:** frades, bases e pedestais usam projeção triplanar.
  - Fica desligado na qualidade baixa.

## 2.35.5 — 2026-12-01
- **feat(town): Natal revisado.**
  - **Árvore em frente à Bolsa:**
    - 11 camadas de galhos com pontas caídas e tom de abeto variado, no lugar de 5 cones empilhados;
    - 150 bolas de vidro (vermelho, dourado e prata) que refletem o céu;
    - estrela dourada de 5 pontas;
    - neve nas pontas das camadas nos dias de neve.
  - **À noite:** a árvore acende uma luz quente que ilumina a praça e as fachadas em volta. Ela desliga dentro dos prédios.
  - **Neve:** flocos menores e afastados da câmera, sem as "bolas" brancas que apareciam perto da lente.

## 2.35.4 — 2026-12-01
- **fix(town): linha do cabelo.**
  - **Corte "curto" e os demais:** a borda dos fios usa transparência pontilhada (`alphaHash`) no lugar do recorte seco, e a franja parece de fios em vez de serrilhada. Fica desligada na qualidade baixa.
  - **Corte "médio":** a franja deixou de ser cortada com recorte poligonal e passou a ser levantada suavemente para a testa, penteada para cima, sem cobrir as sobrancelhas.
- **feat(town): "Como jogar" reescrito no visual novo.** Linhas com ícone em 5 seções: Controles, Primeiros dias, O celular, Crescer e Fases. As fases aparecem como etiquetas, com a sua fase atual em destaque. O texto cobre a trava da caminhada, o GPS, os apps do celular, os contatos da praça, contratar quem se paga, a Bolsa e o provador das lojas.

## 2.35.3 — 2026-12-01
- **perf(town): abertura muito mais leve.**
  - **Antes:** atrás da tela de login o jogo baixava cerca de 37 MB, com 22 modelos realistas de pessoas da rua de 1,5 a 2 MB cada, todos ao mesmo tempo.
  - **Agora, em ordem:**
    1. até o login, só a página e o motor 3D (cerca de 1 MB);
    2. o seu personagem, logo depois que a conta abre e já com a roupa certa;
    3. as pessoas da rua, só depois de tocar em **Jogar**.
  - **Fila de download:** no máximo 2 modelos por vez, com o seu personagem, a prévia e o provador sempre na frente.
  - Depois do primeiro download, o service worker guarda os modelos no aparelho.
- **fix(town): a prévia da tela Personagem voltou a usar o modelo realista.** Desde a 2.34.2 ela ficava presa no modelo simples, porque a troca de visual zerava a decisão "simples × realista", que só deve valer para as pessoas da rua.

## 2.35.2 — 2026-12-01
- **feat(town): pele refeita no ChatGPT para as 10 pessoas.**
  - m2–m5 e f2–f5 ganharam pele nova, com poros, variação natural de cor e marcas de idade nas pessoas mais velhas. São usadas nas pessoas da rua, em 1024 px, cerca de 70 KB cada.
  - **Realinhamento automático:** as imagens do ChatGPT vieram deslocadas (até 30 px) e um pouco esticadas na vertical. A montagem (`apply_skin.py`, no scratchpad) mede olhos, nariz, boca e orelhas, calcula escala e posição por eixo por mínimos quadrados e realinha a imagem. Olhos, nariz e boca ficaram a no máximo 4 px do lugar. A fenda dos olhos é restaurada do original, porque o olho 3D a cobre.

## 2.35.1 — 2026-12-01
- **feat(town): pele refeita também nas pessoas da rua.**
  - As pessoas da rua que usam a base m1/f1 (jaqueta, suéter, polo, vestidos…) passam a usar a pele refeita no ChatGPT, em 1024 px (`models/skin/npc/`). É o mesmo peso da textura original, e o tom de cada pessoa é mantido.
  - O caminho já está pronto para as outras 8 pessoas: `SKIN_NPC[id]` mais `models/skin/npc/<id>.jpg`, montados pelo mesmo processo (alinhamento conferido e fenda dos olhos restaurada).

## 2.35.0 — 2026-12-01
- **feat(town): variedade de roupas na rua, sem troca de aparência.**
  - As pessoas da rua voltaram a usar jaqueta e jeans, polo, suéter, camisa, cargo, moletom, vestido e saia, além de terno e camiseta.
  - A versão realista usa os mesmos modelos de roupa do jogador e das lojas, com a cor de roupa, cabelo e pele de cada pessoa. De longe e de perto é a mesma pessoa, com a mesma roupa.
- **feat(town): lojas de roupa com cara de loja.** Cada loja tem um tema:
  - **Básicos:** madeira clara e mesa de dobrados.
  - **Front Street:** tijolo, carpete e parede de tênis e sapatos.
  - **Maiden Lane:** madeira, tapete e rolos de tecido de alfaiataria.
  - **Maison Verlaine e Atelier Ravelle:** mármore, paredes escuras, ouro e vitrines de vidro com joias.
  - **Em todas:**
    - araras com roupas penduradas e prateleiras de dobrados;
    - provadores com cortina, que abrem a coleção com o provador 3D;
    - espelho, caixa com sacola e trilho de luz.
  - **Manequins:** três manequins com as peças da loja no modelo realista, com pele de manequim e cores de vitrine. Tocar num deles abre a peça para provar.

## 2.34.2 — 2026-12-01
- **fix(town): pessoas da rua não trocam mais de aparência, e todos têm a mesma altura.**
  - **Causa da troca:** só as 6 pessoas mais próximas ficavam na versão realista. Ao andar ou girar a câmera esse grupo mudava, e as pessoas alternavam entre a versão simples e a realista. A realista ainda vinha com outra roupa e outras cores, então parecia outra pessoa.
  - **Decisão única:** a escolha entre versão simples e realista acontece uma vez só, quando a pessoa chega a cerca de 18 m, e vale até ela passar de 22 m. Numa simulação de 80 s andando e girando a câmera, as trocas perto da câmera caíram de 36 para 6, e as 6 restantes são pessoas que a simulação recria do nada a menos de 15 m.
  - **Mesma aparência nas duas versões:**
    - a realista usa as mesmas cores de roupa e de cabelo e os mesmos acessórios da simples;
    - a roupa sorteada para pessoas da rua passou a ser uma que as duas versões mostram igual: terno/tailleur ou camiseta e calça.
  - **Altura padrão:** todos os personagens têm a mesma altura (jogador, outros jogadores e pessoas da rua).
    - Os modelos realistas, que iam de 1,26 m a 1,78 m na base da cabeça, foram normalizados para 1,61 m, igual ao modelo simples.
    - O controle "Altura" saiu do editor.

## 2.34.1 — 2026-11-30
- **feat(town): provador nas lojas.**
  - Ao tocar numa peça, o cartão mostra o seu personagem realista em 3D vestindo a peça, já com as cores de vitrine.
  - Ele gira devagar sozinho e dá para arrastar para girar. Nada muda no seu visual até você comprar ou vestir.
  - **Como funciona:** a pessoa do provador é desenhada no canvas 3D, exatamente embaixo do quadro (coberto por ele), e copiada para o canvas 2D do cartão no mesmo quadro. Não cria um segundo contexto WebGL nem lê pixels da GPU; o custo só existe com o cartão aberto.
  - Funciona deitado e em pé (altura no espaço do jogo) e com a interface ampliada do tablet.

## 2.34.0 — 2026-11-30
- **feat(town): roupas das lojas revisadas — cada peça tem visual próprio no personagem realista.**
  - Antes, várias peças diferentes caíam no mesmo modelo: o jogador pagava e o personagem não mudava.
  - **22 modelos novos** gerados com MakeHuman/MPFB, só com assets CC0 (`m1_*`, `f1_*` em `tools/mh/cast.json`). Os nomes das peças agora descrevem o que se vê:
    - **Masculino:** camiseta e bermuda; camiseta branca e jeans; camiseta e cargo; camisa jeans; suéter de tricô; jaqueta de couro e botas; camisa listrada e jeans; terno clássico; smoking; dinner jacket branco.
    - **Feminino:** regata e short jeans; conjunto esportivo; camiseta e cargo; gola alta e calça; tricô e saia longa; jaqueta e botas; camisa e saia; blusa e saia rodada; tailleur trespassado; vestido tubinho; vestido de gala; alta-costura.
  - **Saem da vitrine** as peças sem modelo realista que as diferencie: blazer, smart, trench, old money, bespoke e colete. Quem já comprou continua com elas.
  - **Cores de vitrine:** vestir uma peça pela loja aplica as cores sugeridas dela (por exemplo, tubinho preto, gala marinho, alta-costura bordô, tricô caramelo). O editor continua permitindo trocar.
  - **Visual da fase 2:** passa a ser "Polo e chino" ("Blusa e calça" no feminino).
  - **Tingimento:** blusas e regatas por fora da calça não têm mais emenda na cintura, e as saias ficam lisas.

## 2.33.1 — 2026-11-30
- **fix(town): responsividade revisada em 10 telas.**
  - **Telas testadas:** iPhone SE, 13 e Pro Max (deitado e em pé), Android, iPad (deitado e em pé) e computador, em 11 telas cada: abertura, login, menu, personagem, ajustes, HUD, GPS, celular, banco, vagas e mapa. Uma checagem automática procura qualquer elemento saindo da tela.
  - **Abertura e login centralizados na tela física:** com o app instalado e o celular em pé, a barra de status preta se funde com o fundo, então o conteúdo agora fica no centro da tela inteira, não só da área abaixo da barra.
  - **Interface proporcional em tablet e computador:** o layout foi desenhado para celular deitado (cerca de 844×390) e ficava pequeno numa tela grande. Agora HUD, menus, painéis, mapa e teclado ganham escala de até 1,5×; o 3D não muda. O toque e o arrasto no mapa grande e a rolagem em pé foram ajustados à escala.
  - **Abas do editor de personagem:** cabem inteiras no iPhone SE. Antes "Acessórios" ficava cortada.

## 2.33.0 — 2026-11-30
- **feat(town): roupas por fase iguais à referência e personagem sem "pessoas prontas".**
  - **Sem pessoas prontas:** sai do editor o seletor "Pessoa" (Clássico, Executivo, Jovem, Sênior, Moderno). O personagem do jogador é uma base só por gênero, com a pele em alta resolução, e se personaliza pelos controles do editor. As pessoas da rua continuam variadas.
  - **8 modelos novos** gerados com MakeHuman/MPFB, só com assets CC0 (`tools/mh/cast.json`), para as roupas de [docs/art/personagens/04](art/personagens/04-roupas-por-fase.jpg):
    - **Masculino:**
      1. casual: jaqueta e camiseta pretas, jeans escuro, tênis branco;
      2. social: polo creme, calça cáqui, sapato marrom;
      3. terno grafite;
      4. alfaiataria: terno marinho com gravata;
      5. luxo: terno trespassado marrom.
    - **Feminino:**
      1. suéter creme, jeans, tênis;
      2. blusa creme, calça cáqui, sapatilha;
      3. tailleur grafite;
      4. terninho marinho;
      5. vestido champanhe liso com salto dourado.
    - Não existe sobretudo nem jaqueta bomber CC0; entram as peças mais próximas.
  - **Roupa → modelo:** cada estilo do guarda-roupa aponta para a variante mais próxima (`REAL_VAR`).
  - **Visual por fase:** novas cores e calçados por gênero (`PHASE_LOOKS`).
  - **Jogo novo:** começa no visual da fase 1, e "Casual" passa a ser peça básica grátis.
  - **Tingimento:**
    - jaqueta + camiseta + jeans em duas cores (a de cima e a de baixo);
    - vestido e blusa lisos, sem a estampa original;
    - creme e cáqui mais fiéis;
    - suéter por cima da calça, sem emenda na cintura.

## 2.32.1 — 2026-11-30
- **feat(town): pele realista feita com o ChatGPT.**
  - **Rosto em alta resolução:** a pele da cabeça das pessoas "Clássico" (m1) e "Clássica" (f1) foi refeita no ChatGPT sobre o mesmo mapa UV, com poros, variação natural de cor e lábios definidos.
    - Conferida ponto a ponto: olhos, nariz, boca e orelhas a no máximo 2 px do original.
    - A fenda dos olhos volta ao original, porque a pintura de íris avermelhava as pálpebras.
    - A textura fica em 2048 px (cerca de 260 KB) e só é carregada para o personagem do jogador.
  - **Poros:** relevo de pele, gerado no ChatGPT e tornado sem emenda, em todos os personagens realistas. Fica desligado na qualidade baixa.

## 2.32.0 — 2026-11-30
- **feat(town): personagem realista mais perto das referências do ChatGPT.**
  - **Referências:** 5 folhas de personagem geradas no ChatGPT viram o alvo visual, em `docs/art/personagens/` e na seção 4.1 do docs/13.
  - **Tecidos:** sarja de lã, malha e couro geradas no ChatGPT, tornadas sem emenda, com mapa de relevo.
    - Ternos, calças, camisas, sapatos, pastas e cachecol ganham relevo de tecido, inclusive nas pessoas da rua.
    - As roupas do jogador ganham também a trama na cor escolhida.
    - Fica desligado na qualidade baixa.
  - **Olhos:** o castanho deixou de ser avermelhado e virou um castanho natural.
  - **Cabelo, sobrancelhas e cílios:** bordas suavizadas (alpha-to-coverage) quando o antisserrilhado está ligado.
  - **Linha do cabelo:** a máscara do couro cabeludo é suavizada pelos vizinhos da malha.
  - **Coque feminino:** cabelo puxado para trás com coque baixo na nuca, como na referência. Antes era um corte curto com franja.
  - **Sapatos:** couro escuro com roupa social (um modelo vinha com bota vermelha).
  - **Luz de estúdio na tela Personagem:** luz principal quente, preenchimento suave e contraluz recortando a silhueta.
  - **Novas cores:** grafite, caramelo e café (roupa); grafite e cáqui (calça).
  - **Visual por fase:** "social" passa a usar camisa off-white com calça cáqui, e "terno" passa a ser terno grafite.

## 2.31.0 — 2026-11-30
- **feat(town): acessórios bem visíveis no personagem realista.**
  - **Pastas e bolsas** (pasta de couro, pasta italiana, bolsa exótica) agora pendem pela gravidade. A cada quadro a orientação é refeita em pé, com alça, ao lado da perna, qualquer que seja a pose do braço. Antes ficavam tortas, atravessadas na perna.
  - **Celular e café** ficaram alinhados à mão e à frente dos dedos. O celular tem tela acesa; o café tem tampa e cinta. Antes ficavam escondidos dentro da mão.
  - **Relógios:** pulseira em volta do pulso, logo depois da manga, e mostrador nas costas do pulso. Antes o mostrador ficava escondido dentro da pulseira, por baixo da manga.
  - **Colar de pérolas:** segue a superfície do peito, por cima da roupa ou do decote. Antes afundava sob a camisa.
  - **Cachecol:** gola enrolada e duas pontas caindo sobre o peito. Antes parecia uma gravata-borboleta.
  - Saiu do editor o aviso de que o modelo realista não usava acessórios, que estava desatualizado.

## 2.30.1 — 2026-11-30
- **fix(town): abertura fluida e com slogan.**
  - O nome do servidor ("Wall Street") saiu da tela de abertura, porque teremos vários servidores. No lugar dele entra o slogan oficial: *"Você não administra um império. Você vive um."*
  - A abertura agora tem entrada em etapas (logo, nome, slogan e barra fina de carregamento) no lugar do pulso infinito do logo. Com "reduzir movimento" ativado, não há animação.
  - **Bug corrigido:** a abertura sumia antes de a conta terminar de carregar, e o jogador via o cenário cru por alguns segundos. Agora ela fica até o menu estar pronto e sai com um esmaecimento suave.
  - Depois de entrar ou criar conta, a abertura volta com "Entrando…" enquanto o save carrega.
  - Se a rede travar, ela se fecha sozinha em 20 s para não prender o jogador.
- **fix(town): avisos sem sobreposição.**
  - Avisos rápidos, como "Rota traçada", agora aparecem embaixo, no centro, na faixa livre entre o analógico e o botão de ação.
  - Dicas aparecem logo acima dos avisos. Os dois têm largura limitada para nunca cobrir o topo, o GPS ou os cartões.

## 2.30.0 — 2026-11-30
- **feat(town): apps do celular no visual novo.**
  - **Peças em comum:**
    - linha de app com ícone ou avatar de iniciais, título, subtítulo, valor à direita e seta;
    - etiquetas de status: Ir, feito, perdido, seu emprego;
    - estados vazios com ícone e explicação;
    - cabeçalhos de seção.
  - **Agenda:** compromissos agrupados em Hoje, Amanhã e datas. Só os pendentes traçam rota.
  - **Mensagens:** avatar, prévia de 2 linhas, hora e ponto azul nas não lidas, agrupadas por dia.
  - **Contatos:** avatar, barra de relação e botões redondos de ligar e de localizar.
  - **Amigos e Online:** avatares com indicador de online, ranking com posição e botões Adicionar e Conversar.
  - **Vagas:** separadas em "Seu emprego", "Abertas para você" e "Em breve", com o pagamento em destaque.
  - **Notícias:** lista limpa por dia.
  - **Investir:** a escolha de corretora usa as linhas novas.
  - **Banco:** abas sem emoji.
  - **Todos os painéis laterais:** títulos, seções, linhas e botões perdem o emoji do início e as linhas viram cartões arredondados.
- **fix(town): trava da caminhada só para a frente.**
  - Antes, passar o analógico da borda em qualquer direção travava o movimento na diagonal. Como a câmera acompanha a direção do movimento, o personagem andava em curva sozinho.
  - Agora a trava só arma quando o analógico passa da borda para a frente (±37°) e segue exatamente reto.
  - Um toque no analógico solta a trava, como antes.

## 2.29.3 — 2026-11-30
- **fix(town): GPS discreto na lateral direita.**
  - O cartão de navegação saiu do centro da tela e virou um cartão pequeno à direita, logo abaixo do painel de data e hora (e do minimapa, quando ele aparece).
  - O visual ficou mais leve: seta menor, letra menor e borda mais suave.
  - A instrução pode quebrar em até 2 linhas para não cortar o nome da rua.

## 2.29.2 — 2026-11-30
- **fix(town): o GPS não cobre mais a data e a hora.**
  - O cartão de navegação era centralizado na tela e ficava por cima do painel de data e hora.
  - Agora ele ocupa só o espaço livre da barra do topo: entre dinheiro e energia (ou o cartão do guia) e o painel de data e hora.
  - Quando não há espaço suficiente, como com o celular em pé, desce para uma segunda linha, centralizada, sem tapar nada.

## 2.29.1 — 2026-11-30
- **fix(town): topo da tela sem borrão no iPhone (app instalado, em pé).**
  - Causa: com `apple-mobile-web-app-status-bar-style: black-translucent` o app desenha por baixo da barra de status, e o iOS 26+ borra ~110 px do topo. A faixa sólida da v51 só deixava a barra opaca; o borrão continuava.
  - Correção: a meta passou para `black`. O app começa abaixo da barra de status e o sistema não borra nada. Com o celular em pé, a altura do jogo deixou de ser esticada até a tela física.
  - O iOS só lê essa meta ao adicionar o app à tela de início. Instalações antigas (detectadas porque a altura do app é igual à da tela) mantêm a faixa sólida e recebem um aviso, uma vez por sessão, sugerindo remover e adicionar o app de novo pelo Safari.

## 2.29.0 — 2026-11-30
- **feat(town): medidor de desempenho.** Serve para ajustar o jogo com números do aparelho de verdade; daqui só dá para testar num simulador sem placa de vídeo.
  - **Ajustes → Medidor de desempenho:** um indicador pequeno, sob o minimapa, mostra os quadros por segundo (verde ≥50, amarelo ≥30, vermelho abaixo), o pior travamento do último segundo, os desenhos por quadro e os triângulos.
  - **Ajustes → Medir desempenho (20 s):** mede enquanto você joga e mostra um cartão com:
    - os números: média de fps, pior 5%, travada máxima, % de quadros lentos (>33 ms) e desenhos por quadro;
    - o contexto: aparelho e versão do iOS, densidade, tela (em pé/girado), qualidade, personagens realistas, trânsito, lugar, Natal ou neve, e pessoas na rua.
  - **Copiar relatório:** copia tudo isso em texto para colar na conversa. O último relatório também fica salvo no aparelho.
  - Referência no simulador, na rua da Bolsa: ~186 desenhos e ~396 mil triângulos por quadro, um ponto de partida para otimizar.

## 2.28.1 — 2026-11-30
- **chore(town): limpeza de sobras de versões antigas.**
  - Saem a sala da Sede (`buildSedeRoom`), o gancho de reunião na Sede (`sedeMeetingHook`) e os ramos que entravam na Sede. A Sede não existe mais como prédio, e as reuniões com contatos só acontecem no restaurante ou no Federal Hall.
  - Saem os atalhos Banco, Amigos e Ajustes do `onTool`, que não estão mais na barra ▦.
  - Foram ~1,5 KB a menos.
- **fix(town): as metas da fase voltam a ter acesso.** Com o quadro de metas fora de casa, o painel de objetivos tinha ficado sem caminho. Agora o cartão da missão (🎯) diz "toque para ver as metas" e abre o painel lateral com os objetivos da fase, as dicas e as notícias.
- **docs:** o README não menciona mais reunião "na sua sede".

## 2.28.0 — 2026-11-30
- **feat(town): telas antigas no visual novo.**
  - **Janela da empresa (painel lateral):** segue o modelo do Patrimônio.
    - **Topo:** o valor aparece grande em dourado, com setor, escala e participação logo abaixo.
    - **Números:** lucro por dia, receita por dia, equipe e operação, com uma barrinha de cor.
    - **Ações:** linhas com ícone de traço e custo em dourado à direita (Contratar, Expandir, Otimizar, Gerente, IPO e Vender). Ações indisponíveis ficam apagadas.
  - **Contato (cartão de decisão):** iniciais, nome, papel e traço; relação em barra com rótulo; o que a pessoa lembra de você. As ações viram uma grade de botões com descrição, e "Fechar" fica discreto.
  - **Eventos (cartão de decisão):** ícone, título e "Acontecimento · escolha uma saída", com as escolhas lado a lado.
  - **Componentes reutilizáveis:** `actRows` (linhas de ação para painéis) e `choiceGrid` (grade de escolhas para cartões). Os emojis do começo dos rótulos saem nos cartões.
  - Os textos das metas citam "Otimizar operação" e "Expandir operação" sem emoji, como nos botões.

## 2.27.5 — 2026-11-30
- **fix(town): topo da tela borrado no iPhone.** No iOS 26 e posteriores, apps instalados na tela de início recebem um efeito de borda do sistema que borra tudo o que é desenhado perto da barra de status. Com o celular em pé, essa faixa cobria parte do jogo e dos painéis.
  - O próprio iOS desliga o efeito quando a página tem um elemento fixo e sólido encostado no topo físico da tela (pelo menos 6 px de altura, 80% de largura, a até 4 px do topo); a barra de status passa a ter cor sólida, sem borrar nada.
  - Uma faixa `#iosTop` faz isso: altura da área segura do topo (mínimo de 6 px), cor do fundo do app (#0d0e0c), sem bloquear toques.
  - Ela fica no `<html>`, que não gira. Com o celular em pé, o `<body>` é girado 90°, e um filho dele não ficaria no topo físico.

## 2.27.4 — 2026-11-30
- **fix(town): checagem de todos os interiores.** A checagem de sobreposição e de itens tocáveis colados, criada para as casas, rodou em 59 entradas: prédios (saguão e andares), lojas, marcos, lugares especiais, o escritório da empresa e a garagem. Ela achou dois lugares com problema.
  - **Concessionária (Manhattan Motors):** os 6 carros que giram ficavam a 4 m um do outro, e as plataformas se encostavam (0,4 m de sobreposição). A sala ficou mais larga, de 26 para 31 m, com 5 m entre os carros.
  - **Igrejas (Trinity e St. Paul's):** o suporte de velas entrava no altar. Ele foi para o lado.
- **fix(town): contratar só quem se paga.** A simulação mostrou que, numa loja recém-aberta, cada funcionário rende ~$44 por dia e custa ~$69 (lucro: 0 funcionários +$31, 1 +$7, 2 −$17, 3 −$40). Mesmo assim, o guia e o primeiro mês mandavam contratar e ter 3 funcionários.
  - **Entrevista:** o cartão mostra quanto a pessoa rende para a loja por dia (pelo currículo até a pergunta sobre experiência) e quanto custa, com "✓ se paga" ou "ainda não se paga: amplie a loja ou otimize a operação antes".
  - **Guia:** o passo 9 vira "Entreviste um candidato"; contratar é opcional.
  - **Primeiro mês:** "Tenha 3 funcionários" vira "Contrate quem se paga" e vem depois de otimizar a operação e ampliar a loja. Isso é alcançável: com operação em ~75% e 1 ampliação, 21% dos candidatos se pagam pela pretensão (38% oferecendo −10%); com 2 ampliações, 65% (79%).
  - A economia não mudou.
- **fix(town): varredura no modo em pé.** A outra metade (mapa, construir, painéis, eventos, lojas, banco e interiores) não tem nada cortado ou sobreposto. Os ajustes foram de texto e estilo:
  - "Como jogar" não fala mais da Sede.
  - A janela "Sua casa" mostra o seu prédio de verdade, não mais sempre "Residências Pearl St".
  - "Valuation" virou "Valor" e "Exit para um fundo" virou "Venda para um fundo de investimento".
  - A janela da empresa abre como painel lateral.

## 2.27.3 — 2026-11-29
- **fix(town): casa organizada.** Nas casas, os móveis se sobrepunham. A escrivaninha do notebook, a mesa do tablet e a bancada da cozinha ocupavam o mesmo lugar, e a TV ficava sobre a estante e o box. Uma checagem automática achou 16 problemas na quitinete e outros em todas as categorias, como plantas fora da parede, itens tocáveis colados e obstáculos duplicados.
  - **Planta única para as 5 categorias:**
    - **Fundo (janela):** cama à esquerda e escrivaninha à direita com o notebook e o tablet de imóveis, de frente para a vista; estante de cursos no canto.
    - **Parede direita:** closet no meio e cozinha perto da porta.
    - **Parede esquerda:** TV no meio (sofá de frente nas casas maiores) e box do banheiro no canto da porta.
    - **Garagem:** ao lado do elevador.
    - **Decoração:** quadros na parede da porta; plantas só onde há espaço livre.
  - **Resultado:** nenhum móvel se sobrepõe e nada fica fora da parede. Os itens tocáveis ficam a pelo menos 0,9 m uns dos outros, exceto notebook e tablet, que dividem a escrivaninha a 0,85 m.
  - **Removidos da casa:** o relógio de parede, a arte automática e a placa do quadro de metas, que flutuava na janela. As metas continuam na estante e no 🎯.
- **fix(town): mesas da Stone St na frente da portaria.** As mesas e os guarda-sóis do restaurante ao ar livre ficavam na porta do prédio da quitinete, e o marcador do guia caía em cima deles.
  - Agora as mesas são montadas depois que as portas são conhecidas (`buildCafeTables`).
  - Sai só a mesa a menos de ~5 m de uma portaria de moradia ou de um lugar especial. As outras continuam dos dois lados.

## 2.27.2 — 2026-11-29
- **fix(town): o guia mandava para uma Sede que não existe mais.** Desde que o home office foi para a casa, a Sede não é mais um prédio, mas o passo 2 do guia ainda levava o jogador até um ponto vazio. Um usuário ficou preso nesse passo.
  - Passo 2: "Vá para a sua casa", com rota até a portaria. Entrar no prédio conclui o passo.
  - Passo 3: o primeiro freela é no notebook de casa. O texto muda conforme o lugar: na rua, no saguão ("pegue o elevador") ou no apartamento.
  - Passo 5: os freelas seguintes também são em casa.
- **fix(town): o marcador do guia não some mais ao chegar perto.** Ele mostra "Você chegou · toque no botão dourado" e fica até o passo ser cumprido. Antes, quem chegava a 4,5 m perdia o marcador sem ter achado a porta.
  - Quem abre o jogo no meio do guia ganha a rota do passo atual de novo.
  - Corrigido um erro quando a rota era criada já em cima do destino.
- **textos:** a meta, a dica da fase 1, Empresas vazio e o README apontam o notebook de casa no lugar da Sede.

## 2.27.1 — 2026-11-29
- **fix(town): braços junto ao corpo ao andar.** A animação vem de um esqueleto com os braços abertos. O braço inteiro (ombro, cotovelo, mão e dedos) agora gira para perto do tronco (`MOCAP_ARM_IN`), com valores separados para parado, andando e correndo.
  - Medidos no corpo padrão: andando, o braço abre ~10° (antes ~19°) e a mão fica ~11 cm para fora da coxa (antes ~20 cm). Correndo, o cotovelo abre ~30° (antes ~48°).
  - Ombros largos abriam mais o braço e agora são compensados. Corpos com mais massa ou quadril largo recebem um pouco menos de fechamento, para a mão não entrar no quadril.
- **test hooks:** `__game` expõe telas para a varredura visual (empresa, concorrente, evento, loja, obra, painel da sede e contato).

## 2.27.0 — 2026-11-29
- **feat(town): empresa viva.**
  - **Clientes de verdade na calçada:** chegam a pé, entram pela porta da sua empresa, ficam de 5 a 15 s dentro (somem da rua) e saem por outro lado.
    - Quantos aparecem ao mesmo tempo depende da receita e do horário: lojas até 7, das 8h às 21h, mais cheias no almoço e no fim da tarde; escritórios até 3 visitas, das 9h às 18h.
    - Só aparecem a até ~130 m do jogador e não vão para o save.
  - **Fechamento do dia no 📱:** cada empresa informa clientes atendidos (estimados pelo tíquete médio do setor), vendas e lucro, mais os alertas de operação abaixo de 50%, funcionário insatisfeito e empresa sem equipe. Só o fechamento mais recente fica na caixa, para não lotar as mensagens.
- **fix(town): barra ▦ com nomes sobrepostos.** Com o texto mínimo de 12 px, "Construir" e "Empresas" passavam da largura fixa de 58 px do botão. Agora o botão cresce com o nome.
- **fix(town): celular do jogo em telas mais baixas.** No iPhone com o jogo girado, a grade de apps não cabia e rolava por dentro, e a barrinha branca ficava no meio dos ícones.
  - A grade agora divide a altura disponível em 4 linhas e os ícones encolhem se for preciso.
  - A barrinha fica fixa embaixo, e nada rola.
  - Conferido na horizontal (844×390), em pé girado (390×844) e numa tela baixa (740×340).

## 2.26.0 — 2026-11-29
- **feat(town): primeiro mês guiado.** Depois dos primeiros passos, o mesmo cartão 🎓 continua com 7 metas até a fase 2. Elas seguem o caminho que o simulador mostra que funciona e se cumprem sozinhas; as já cumpridas são puladas.
  1. Conhecer o gerente do banco na praça, com rota até ele.
  2. Otimizar a operação da loja: +$150.
  3. Fechar um contrato com o cliente corporativo. Pede relação 25, e o cartão mostra o andamento.
  4. Ampliar a loja: +$400.
  5. Ter 3 funcionários: +$300.
  6. Chegar a $10k de patrimônio: +$500.
  7. Fase 2: +$1.000 e a tela "Primeiro mês concluído".
  - Cada meta vem com uma mensagem do mentor explicando o porquê.
  - **Cartão:** mostra "Primeiro mês"; "Pular" e recolher continuam funcionando.
  - **Saves:** os que já estão na fase 2 não veem o primeiro mês; quem pula o guia com empresa aberta começa direto nele.
  - **Pagamentos:** os bônus ficam fora do bloco de economia simulado, cerca de $2,35k ao longo do mês.
- **fix(town): contatos na praça.** Num jogo novo, a praça em frente à Bolsa estava vazia, embora o "Como jogar" prometesse os contatos.
  - **Os 5 contatos voltaram:** investidora, gerente do banco, mentor, cliente corporativo e headhunter. O mentor da praça é o próprio Graham Ashby do celular.
  - **Saves antigos:** também recebem os contatos que faltam.
  - **Anel dourado:** aparece no chão embaixo de cada contato. Antes o marcador existia no código, mas nunca era desenhado.
- **fix(town):** o guia só avança e só mostra o encerramento depois que a janela aberta fecha. Assim não engole a tela de nova fase nem uma conversa.

## 2.25.0 — 2026-11-29
- **feat(town): Natal em Wall Street.** Fica ativo de 1º de dezembro a 6 de janeiro pela data do jogo; no menu, antes de jogar, vale a data real. Tudo é montado uma vez e só liga e desliga.
  - **Árvore em frente à Bolsa:** cerca de 17 m, 5 camadas, 360 luzes que piscam, estrela girando, presentes e cerca dourada. Ela é sólida (não dá para atravessar).
  - **Ruas:** cordões de luz atravessando as ruas a cada ~32 m, com até 3.400 lâmpadas quentes, vermelhas e verdes, e guirlandas com laço vermelho em todos os postes.
  - **Neve em ~38% dos dias:** flocos caindo em volta da câmera, só na rua.
  - **Sinos perto da árvore:** o refrão de "Jingle Bells" (1857, domínio público), baixinho e posicionado no espaço, a cada 40 a 60 segundos.
  - **Mentor:** avisa quando as luzes acendem e escreve na véspera de Natal. As notícias registram os dias de neve.
  - **Vendas de fim de ano:** cada loja de Varejo aberta rende um extra diário (cerca de $50 a $100 no começo) que aparece no extrato. O bônus fica fora do bloco de economia simulado.

## 2.24.0 — 2026-11-29
- **feat(town): novo visual, com três formatos de tela.** Implementa o antes e depois aprovado.
  - **Celular na mão:** o 📱 virou um aparelho no lado direito da tela, com hora, bateria (a sua energia), data por extenso, a última mensagem não lida e os 12 apps com ícones de traço dourado no lugar dos emoji. A rua continua visível; toca fora para guardar.
  - **Painel lateral:** apps do celular, Empresas, Patrimônio, Mercado, Banco, Investir, Contatos, Amigos, Online e Metas abrem à direita, com ✕ para fechar e ‹ para voltar ao celular. Os botões "Fechar" saíram desses painéis.
  - **Patrimônio:** o patrimônio aparece grande em dourado, com o ganho desde o início e a posição no ranking. Abaixo vêm 4 números sem caixas, o gráfico em área com início e hoje marcados e as empresas em linhas tocáveis que abrem a empresa. Empresas (▦) usa a mesma linha.
  - **Entrevista como cartão de decisão:** quem é, os 4 dados com o estado ("✓ confirmada", "falta perguntar"), só as perguntas que ainda dá para fazer e 4 botões. Só "Contratar por $X/dia" é dourado. Antes eram 8 botões grandes.
  - **Regras visuais:** títulos de janela em sans e creme (o dourado fica para dinheiro e para a ação principal); números sem borda; texto mínimo de 12 px nos rótulos, legendas, etiquetas e barra de ações.

## 2.23.0 — 2026-11-29
- **feat(town): interface mais limpa, com o celular como central única.**
  - **Botão 📱 direto no topo**, ao lado do mapa, com o contador de novidades: mensagens, conversas, ofertas de empresa e chat.
  - **Barra ▦ só com o que é do mundo:** Construir, Empresas, Casa e Carro, em vez de 8 itens. Mercado, Banco, Amigos e Celular, que duplicavam o celular, saíram.
  - **Celular com 12 apps**, cada um abrindo sozinho, sem a faixa de 10 abas do AuvraOS. O **‹** no título de qualquer app volta para a tela do celular. Os botões "↩ Celular", que caíam na Agenda, saíram.
  - **Apps novos no celular:** 🌐 Online (quem está jogando, chat e ranking), 📊 Patrimônio (o antigo "Indicadores") e 🦈 Mercado.
  - **Ofertas de compra e venda de empresas** foram para o Mercado. O app Online só avisa que há ofertas.
  - **Menu principal sem "Indicadores":** o conteúdo virou o app Patrimônio, dentro do jogo.
- **Guia dos primeiros passos:** o passo "Leia a mensagem" agora aponta o 📱 do topo.

## 2.22.0 — 2026-11-29
- **feat(town): primeiros 10 minutos guiados.** Num jogo novo, o mentor fictício Graham Ashby escreve no celular e um cartão pequeno 🎓 no canto (recolhível, com "Pular guia") mostra o passo atual.
  - **9 passos que se completam sozinhos** quando a ação acontece de verdade no mundo, sem botão "próximo"; passos já cumpridos são pulados:
    1. Dar uma volta (12 m).
    2. Entrar na Sede.
    3. Fazer o 1º freela. O mentor indica um cliente: +$400.
    4. Ler a mensagem no 📱.
    5. Juntar $3,8k: a loja de $3,5k mais uma reserva para os primeiros dias.
    6. Puxar conversa com alguém na rua.
    7. Fundar a empresa. A obra da 1ª empresa fica pronta no dia seguinte.
    8. Dormir em casa.
    9. Contratar o 1º funcionário. Ao final, presente de $500 e a meta da fase 2 no 🎯.
  - **Rota e brilho:** cada passo traça a rota no GPS uma vez (botão 📍 Caminho para refazer) e faz brilhar em dourado o botão certo (▦ → Celular → Mensagens; ▦ → Construir → Varejo).
  - **Save:** o estado vai no save, por servidor. Saves antigos que já passaram do começo não veem o guia.
- **docs:** "Como jogar" e `town/README.md` explicam o guia.

## 2.21.1 — 2026-11-29
- **fix(town): som discreto no celular.**
  - O ronco grave contínuo (trânsito e zumbido em ruído marrom) distorcia no alto-falante do celular e soava como vento. Agora um filtro corta tudo abaixo de 140 Hz, e o trânsito é um chiado leve que só aparece com carros por perto.
  - Ambiente de 4 a 7 vezes mais baixo; passos ~5× mais baixos e macios; buzinas, sirenes e pássaros mais raros; sem som de toque na interface; volume padrão em 60%.
- **fix(town): pés em linha ao andar.** A correção de pernas abertas usava o mesmo ângulo parado e em movimento, e os pés pisavam um na frente do outro (2 cm de distância lateral). Agora o fechamento varia com o movimento (`MOCAP_LEG_IN`): ~20 cm parado, ~10 cm andando e correndo.
- **fix(town): trava do analógico invisível.** A trava continua (passe da borda e solte), mas sem o ícone de cadeado.

## 2.21.0 — 2026-11-29
- **feat(town): som da cidade.** O jogo deixa de ser mudo. Tudo é sintetizado em tempo real com a Web Audio API, sem arquivos de áudio (`sndUpdate`, `sfx*`).
  - **Ambiente que segue o lugar e a hora:**
    - Trânsito (mais alto com carros por perto) e zumbido da cidade.
    - Multidão (mais pessoas, mais murmúrio; à noite diminui).
    - Vento no alto, nos terraços e no helicóptero.
    - Água e gaivotas na orla; pássaros nos parques de dia.
    - Tom de cada interior: conversa e talheres no restaurante, pregão na Bolsa, escritório, igreja, museu e casa.
  - **Vozes posicionadas** (esquerda/direita e distância pela câmera):
    - Motor do carro mais próximo, com rotação pela velocidade.
    - Buzinas, incluindo quando você para no meio da rua com um carro chegando.
    - Sirenes à noite.
  - **Sinos:** abertura (9:30) e fechamento (16:00) da Bolsa vindo do prédio, e a Trinity ao meio-dia e às 18h.
  - **Passos no ritmo da passada:** pedra na rua, grama no parque, madeira em casa e no restaurante, mármore nos saguões.
  - **Efeitos:** portas deslizando, "ding" do elevador, sino de abertura ao tocar, caixa registradora ao pagar, moedas ao receber, notificação de mensagem, toques na interface.
  - **Passeios:** motor do Rydr e do seu carro, rotor do helicóptero e motor e apito da balsa.
  - **Música gerada:** acordes de jazz suaves no menu, na cobertura, no lounge, no restaurante e nas lojas.
- **Ajustes:** Som (liga/desliga), Volume e Música. No iPhone o áudio libera no primeiro toque e silencia com o app em segundo plano.

## 2.20.1 — 2026-11-28
- **fix(town): postura natural ao andar e correr.**
  - **Causa:** o alinhamento por osso usava a direção "osso → filho". Na coluna do MakeHuman essa direção é inclinada mesmo com o tronco reto, o que jogava o peito à frente e os ombros para trás.
  - **Correção:** coluna, pescoço, cabeça e clavículas passam a ser "neutro = neutro" (`MOCAP_NEUTRAL`), mais uma leve correção de postura ereta (`MOCAP_UPRIGHT`, menor na corrida).
- **fix(town): corpo masculino com aspecto feminino.** O controle "ombros" só afastava os braços. Agora alarga o tórax inteiro (escala do peito com compensação em pescoço e clavículas).
- **fix(town): sombra sob o cabelo.** O couro cabeludo usa uma máscara exata, calculada pela distância da pele até a malha do cabelo (`scalpMask`). Só escurece onde há fio por cima, com textura de raiz curta. A testa fica limpa.
- **feat(town): olhos realistas.** Texturas CC0 do MakeHuman: esclera branca, íris com detalhe e pupila. O branco não muda mais de cor. Íris novas: **mel** e **cinza**.
- **chore:** `sw.js` v38 com cache de modelos v5; `models/eyes/*.jpg` (~20 KB cada).

## 2.20.0 — 2026-11-28
- **feat(town): movimento de captura real (mocap).** Andar, andar formal (com terno), trotar, correr, parado, conversando e sentado vêm da **Universal Animation Library**, de Quaternius (CC0), transferidos osso a osso para os personagens realistas (`realMocap`, `models/anim.json`).
  - Andar, trotar e correr são misturados pela velocidade, com a cadência sincronizada à passada (o pé não patina).
  - Quem está sentado (restaurante, escritórios) usa a animação de sentado.
  - **Pernas abertas corrigidas:** o esqueleto de origem tem base larga (pés a ~47 cm). Coxa e canela giram ~7,5° para dentro (`MOCAP_LEG_IN`), o que deixa os pés a ~25 cm parado e os passos sob o quadril, sem inclinar a sola.
  - A animação procedural continua no modelo de longe e como reserva enquanto o arquivo carrega.
- **fix(town): validação item a item do editor.** Uma varredura automática tirou foto de cada opção (12 cortes × 2 gêneros, 7 cores de cabelo, 6 tons de pele, 3 íris, 10 pessoas, rosto e corpo nos extremos, 10 estilos e as cores de roupa, 12 acessórios e joias). Corrigido:
  - **Cabelo:**
    - Couro cabeludo na cor do fio (shader), o que acaba com os "buracos" em raspado, degradê, preso e longo.
    - "Médio" com a franja aparada para não cobrir o olho.
    - "Coque" refeito: cabelo puxado mais o coque na nuca.
    - Cores claras (loiro, grisalho, ruivo) com o tom certo.
  - **Pele:** os 6 tons agora ficam distintos (a textura é levada à cor média escolhida).
  - **Íris:** verde e azul agora aparecem.
  - **Rosto:** maxilar e nariz mais visíveis. Olhos, cílios e sobrancelhas acompanham a largura do rosto e o tamanho dos olhos.
  - **Corpo:** massa, ombros e quadril com efeito visível, sem deformar o pescoço.
  - **Terno:** as cores agora aparecem (antes só a gravata mudava).
  - **Acessórios e joias no realista:** óculos, aviador, boné, chapéu, cachecol, colar de pérolas, brincos, relógios, abotoaduras, anel, bolsa, pasta, bolsa exótica, celular, café e crachá, presos aos ossos.
  - **Prévia do editor:** o rosto passa a ser enquadrado pela cabeça animada.
- **chore:** `sw.js` v37 com cache de modelos v4. Ferramenta em `tools/mocap/` e licença atualizada.

## 2.19.0 — 2026-11-27
- **feat(town): tela Personagem em tela cheia.** Abre sem o menu lateral, com o botão "‹ Voltar".
- **feat(town): editor funciona no modelo realista.** Antes os controles só mexiam no personagem de longe. Agora mexem no realista também:
  - **Pessoa:** automática pelo tom de pele ou uma das 5.
  - **Tom de pele:** ajusta a textura da pele.
  - **Cabelo:** 12 cortes trocáveis (`models/hair/`, CC0) e qualquer cor.
  - **Íris:** castanho, verde ou azul.
  - **Cores da roupa:** camiseta, calça e terno.
  - **Rosto:** largura, maxilar, nariz e olhos viram *morphs* gerados dos targets do MakeHuman.
  - **Corpo:** massa, ombros e quadril.
- **Editor mais enxuto no modo realista:** barba, silhueta, cintura, sobrancelhas e calçado só valiam para o modelo de longe e foram ocultados. Em Acessórios há um aviso de que ainda não aparecem no realista.
- **fix(town): manchas brancas na cintura.** A camiseta atravessava a calça; agora a calça é desenhada por cima (polygon offset).
- **chore:** modelos regenerados com morphs (+~160 KB cada) e 20 malhas de cabelo (~0,3–0,6 MB, baixadas só se usadas). `sw.js` v36, cache de modelos v3. O coque usa a trança (o coque `rehmanpolanski` é AGPL e não foi usado).

## 2.18.1 — 2026-11-27
- **fix(town): pernas dos personagens realistas.** Os modelos vêm em pose "A" (pés afastados), e o andar ficava com as pernas abertas em "V". Agora coxa, canela e pé são alinhados na vertical sob o quadril.
- **fix(town): passada mais curta nos modelos realistas.** A animação foi feita para pernas mais curtas. Os ângulos de perna e braço passam a ser escalados (`realPose`), o que acaba com a "passada de espacate" ao correr.
- **feat(town): roupa padrão de início.** Cada uma das 10 pessoas ganhou a versão **casual** (camiseta, calça de lã e tênis), que é a roupa de início, além da **social** (terno ou tailleur com sapato social ou salto). A versão segue o que você veste: camiseta/casual → casual; terno/tailleur → social. Os NPCs seguem a própria roupa. "Casual" virou "Moderno/Moderna" na lista de modelos.
- **chore:** 20 modelos (~37 MB no total, baixados só quando usados). `sw.js` v35 com cache de modelos v2.

## 2.18.0 — 2026-11-27
- **feat(town): personagens realistas.** 10 modelos 3D (5 homens e 5 mulheres de etnias e idades variadas, com ternos e tailleurs e 2 casuais), gerados com MakeHuman/MPFB a partir de **assets CC0**. Pele com textura, olhos, sobrancelhas, cílios, cabelo, roupa e mãos com dedos.
- **Integração:** modelos em `town/models/`, carregados sob demanda com GLTFLoader e clonados com SkeletonUtils.
  - **Animação:** o esqueleto procedural continua animado e as rotações são transferidas ao rig do modelo (`realPose`). Os braços saem da pose em T alinhando cada segmento ao braço procedural em repouso.
  - **Limite de desempenho:** só as N pessoas mais próximas recebem o modelo (3/6/10 conforme a qualidade). As de longe mantêm o procedural. Medição na Wall St: ~190 draw calls e ~510 mil triângulos na cena inteira, igual a antes.
  - **Variedade de NPCs:** respeita gênero, tom de pele e cabelo grisalho, e prefere terno em Wall Street.
- **feat(town): opções novas.** "Modelo realista" no editor (Automático ou um dos 5) e **Ajustes → Personagens realistas**.
- **chore:** `sw.js` v34 guarda os modelos num cache próprio (não é apagado a cada versão). Ferramenta de geração em `tools/mh/` e licenças em `town/models/LICENSE.md`. CLAUDE.md ganhou a exceção de assets CC0.

## 2.17.0 — 2026-11-27
- **feat(town): rosto procedural novo.** A cabeça deixa de ser uma malha empacotada esticada e passa a ser gerada por seções (`headForm`/`headRows`/`headTint`), lisa e com mais vértices na frente do rosto.
  - **Relevo:** crânio, testa, arco das sobrancelhas, órbitas, maçãs do rosto, nariz (ponte, ponta e asas), lábios, filtro, queixo, mandíbula, pomo de adão e orelhas.
  - **Olhos:** a pele abraça o globo e abre em amêndoa, então aparecem o branco, a íris e os cílios.
  - **Boca e narinas:** traço fino da boca e narinas de perto.
  - **Sombras pintadas:** sob o nariz, sob o lábio, sulcos nasolabiais, cantos dos olhos e sob a sobrancelha.
  - **Gênero e sliders:** masculino e feminino têm formas próprias (mandíbula, pescoço, arco, lábios), e os controles do editor atuam na forma.
- **feat(town): mãos** (palma, dedos e polegar). Braços um pouco mais cheios e alinhados ao ombro; cintura e quadril femininos mais marcados.
- **feat(town): NPCs mais variados:** grisalhos, ombros, olhos e sobrancelhas.
- **fix(town): mancha preta no pescoço.**
  - **Causa:** a gola careca (e o cachecol) estava girada no eixo errado e aparecia em pé, como uma lâmina preta.
  - **Correção:** gola deitada em volta do pescoço, decote fechado com pele e base do pescoço alargada. Óculos e aviador também giravam no eixo errado.
- **fix(town):** linha do cabelo sem dente de serra; sobrancelhas mais finas.

## 2.16.1 — 2026-11-27
- **fix(town): passeios jogáveis.**
  - **Barra compacta:** o cartão grande no topo virou uma barra pequena embaixo, com botões de ícone (💬 conversar, 👁️/🎥 dentro/fora, ⏩ pular). As falas aparecem como legenda e somem sozinhas.
  - **Câmera livre:** dá para arrastar em qualquer direção (inclusive olhar para cima na visão de dentro) e dar zoom com pinça. Ela só volta para a frente depois de 4 s sem mexer.
  - **Balsa:** você anda pelo deque superior aberto com o joystick, entre os passageiros (antes eles ficavam dentro da cabine). Com 💬 você conversa com o mais perto, e a visão de dentro agora é do deque, não de uma parede.
  - **Rydr e helicóptero:** 💬 puxa conversa com o motorista ou o piloto. Sentado, o joystick e o botão de correr somem da tela.

## 2.16.0 — 2026-11-27
- **feat(town): mapa ampliado (98 → 114 linhas).** O grid gerado é esticado por `stretchWorld()`, que insere linhas (`ROW_INS`) e remapeia ruas, marcos, prédios e decoração.
  - **Norte:** 8 linhas novas para a **Vesey St** e a **Ann St**. O **One World Trade Center** foi para o lugar real, entre a Vesey e a Fulton (antes ficava ao sul da Fulton). Onde ele ficava virou a praça do **Memorial 9/11**, com carvalhos.
  - **Entre a Fulton e a Maiden Ln:** 8 linhas novas para a **John St**, que vai da Broadway ao East River.
  - A proporção do trecho norte ficou mais próxima da real: Fulton → Maiden passou de 9 para 17 linhas.
- **Dados reais recalibrados:** thin-plate spline com 70 cruzamentos (incluindo Vesey, Ann e John), 484 prédios do NYC Open Data no grid novo.
- **Saves:** o formato do mapa passa a ser `fidi2`. Saves `fidi` (e os antigos `wallstreet`) são migrados ao carregar: empresas, concorrentes, posição do herói e locais da agenda descem junto com as linhas inseridas.
- **Coordenadas fixas ajustadas:** heliporto, faixas da FDR, Estátua da Liberdade, caminhos do cemitério da Trinity e do Bowling Green. Esses caminhos também estavam desenhados no lugar errado desde a ampliação anterior.

## 2.15.0 — 2026-11-27
- **feat(town): Wall Street com volumetria real.**
  - **Altura e época de cada prédio** vêm do NYC Open Data (581 pegadas, com altura do telhado e ano de construção).
  - **Posição no grid:** uma deformação thin-plate spline, calibrada em 57 cruzamentos reais do OpenStreetMap (ODbL), coloca cada pegada no lugar certo. Os marcos já existentes caem a ~1–3 tiles da posição real.
  - **Estilo pela época:** pré-guerra, art déco, vidro ou sobrado.
  - **Números:** a mediana passou de 23 para 25 andares, e o máximo de 49 para 72 (perto de One Liberty Plaza e 28 Liberty).
- **feat(town): ruas reais que faltavam.**
  - **New St:** calçadão nos fundos da Bolsa; o 1 Wall ficou com 4 tiles de largura.
  - **Stone St:** calçadão de pedras com sobrados do séc. XIX, mesas e guarda-sóis. O restaurante do jogo mudou para lá.
- **feat(town): estátua de bronze da menina** em frente à Bolsa, olhando para a fachada (lá desde 2018).
- **feat(town): distrito mais denso.** Longe do centro, a chance de prédio por lote subiu, e os terrenos vazios caíram de 1214 para 769 tiles. Os terrenos da fase 1 perto da Bolsa ficaram iguais.
- **docs:** atribuição dos dados em "Como jogar" e no README.
- **Ficou para as próximas etapas** (pede ampliar o grid e migrar os saves): John St, Hanover St e a posição exata do 1 WTC ao norte da Fulton.

## 2.14.0 — 2026-11-27
- **feat(town): menu de servidores.** A tela inicial passa a ser a escolha de cidade, com o fundo 3D atrás e 1 cartão por servidor.
  - **Wall Street · Nova York:** aberto; mostra quantos jogadores estão online, data, caixa, fase e o próximo compromisso, com o botão Jogar/Continuar.
  - **Balneário Camboriú · SC:** visível e bloqueado ("🔒 EM BREVE"), com o botão "🔔 Avise-me quando abrir".
  - Atalhos em barra no rodapé: Novo jogo, Personagem, Amigos, Indicadores, Ajustes e Como jogar. Nas páginas internas, a lateral ganhou o botão "Servidores".
- **feat(backend): um save por servidor.** `saves` ganhou a coluna `server` (padrão `wallstreet`), e a chave primária passa a ser `(user_id, server)`.
  - O personagem (visual, nome, roupas) é o mesmo em todas as cidades, mas cada servidor tem uma vida própria que começa do zero.
  - Os saves existentes foram marcados como Wall Street.

## 2.13.0 — 2026-11-27
- **feat(town): câmera de dentro nos passeios** (`insideCam`). Painel e volante no Rydr, console na cabine do helicóptero e olhar do convés na balsa. Dá para olhar em volta arrastando.
- **feat(town): vida nos trajetos.**
  - O motorista do Rydr fala a cada 10–15 s: a rua atual, a ação que mais sobe e a que mais cai, os juros e o ciclo da economia.
  - O piloto anuncia os marcos ao passar perto, de que lado estão e o primeiro fato do texto de cada um.
  - A balsa leva 9 passageiros no convés, com falas.
- **feat(town): pôr do sol.**
  - **Voo ao pôr do sol:** rota a oeste sobre o Hudson, das 17:20 às 19:45.
  - **Balsa ao entardecer:** recompensa maior.
- **feat(town): portas que abrem de verdade.**
  - **Entrada:** o herói caminha até a porta, as folhas de vidro deslizam e ele entra.
  - **Saída:** a porta abre, o herói sai para a calçada e a porta fecha.

## 2.12.0 — 2026-11-27
- **feat(town): passeios em 3D.** O motor `RIDE` percorre o trajeto com aceleração e frenagem, e a câmera segue o veículo (`CAMFOLLOW`). O tempo do jogo passa proporcionalmente, e dá para pular.
  - **Rydr:** rota pelas faixas; reduz nas curvas e freia para carros à frente.
  - **Helicóptero:** curva Catmull-Rom com inclinação nas curvas e rotor girando. Voo panorâmico com volta à plataforma ou voo particular com pouso em outro heliponto.
  - **Balsa:** laranja, com o herói no convés, passando perto da Estátua da Liberdade (modelo novo na baía).
  - **Elevador:** cabine de aço com espelho, corrimão, portas que abrem e fecham, painel com contagem de andares e "ding".
  - **Portas:** transição escura ao entrar da rua e ao sair.
- **feat(town): logos originais** das 21 ações e do fundo, no home broker e na carteira do banco.
- **fix(town):** o botão Heliponto do elevador era confundido com "seu apartamento" (código começando com "h"). Agora funciona.

## 2.11.0 — 2026-11-27
- **feat(town): datas de calendário** em vez de "Dia N": HUD, celular, agenda, mensagens, notícias, contatos, propostas, extrato e menu. O dia 1 é a data em que o jogador começou; saves antigos contam para trás a partir de hoje.
- **feat(town): celular como central de apps.**
  - **Banco J.P. Halloway & Co.:** fictício, decisão do dono do projeto para manter as marcas fictícias do CLAUDE.md. Tem aba de investimentos e corretora própria (0,05% por ordem).
  - **Rydr no lugar do táxi:** categorias, tarifa dinâmica, motorista e avaliação.
- **feat(town): 9 novas ações** fictícias inspiradas em empresas famosas. Saves antigos recebem o histórico de preços das novas.
- **feat(town): trava do analógico** em qualquer direção, invisível até o dedo passar da borda.
- **fix(town): fachadas livres.** As escadas de incêndio foram para os fundos, e postes, árvores de calçada e placas saíram da frente das entradas.

## 2.10.0 — 2026-11-27
- **feat(town): app do banco.**
  - **Abas:** Saldo, Extrato, Futuros e Crédito.
  - **Extrato automático (`S.ledger`):** o caixa passa a ser observado e cada mudança vira lançamento. O rótulo vem de `tx()` nos pontos principais (freela, salário, empréstimo, táxi, presentes, fundação de empresa, comida) ou do título da janela aberta na compra.
  - **Fechamento do dia detalhado (`bankDay`):** mesmo total que a economia (`sim-town` igual). Fora do jogo, a simulação usa o caminho original.
  - **Lançamentos futuros:** com projeção de 7 dias.

## 2.9.0 — 2026-11-27
- **feat(town): interiores vivos.**
  - **Acabamento comum (`roomTrim`):** rodapé, sanca, quadros procedurais e relógio que marca a hora do jogo.
  - **Janelas:** skyline noturno com janelas acesas depois das 19h.
  - **Sentar (`sitSpots`):** pose sentada do herói e descanso de cerca de ⚡+6 por minuto real, até 100.
  - **Telas vivas:** fita de cotações reaproveitada fora da Bolsa e TV com as manchetes do feed.
  - **Horário de funcionamento (`HOURS`):** com aviso de "Fechado agora".
  - **Movimento por hora (`busy`):** no restaurante, lounge, comércio, Bolsa, andares de escritório, museu e igreja.
  - **Interações novas:**
    - Em casa: TV, cozinha, banho (+5 de estilo no dia) e janela.
    - Empresa: painel de KPIs.
    - Restaurante: almoço com contato (relação +8, $45).
    - Banco: caixa eletrônico.
    - Museu: 4 exposições com fatos verificados.
    - Igreja: vela.
    - Loja de roupas: espelho.
    - Comércio: prateleiras.

## 2.8.0 — 2026-11-27
- **feat(town): moradia por prédio e andar; fim da "sede".**
  - **Sede:** o prédio de sede saiu do mapa (vira só um ponto de referência interno). Freelas, cursos e metas foram para o home office da casa.
  - **Prédios:** cada nível de casa tem um prédio residencial (`RESID`).
  - **Andares:** cada jogador recebe um andar exclusivo. A tabela `residences` tem `unique(tier,floor)` e a RPC `claim_residence` dá o menor andar livre da faixa do prédio. Testado com PGlite.
  - **Elevador:** mostra o seu apartamento e o dos amigos (visita, com espaço compartilhado por andar). Os outros moradores ficam como "particulares".
  - "Loft em Tribeca" passa a se chamar "Loft de tijolinho".
- **feat(town): caminhada no celular.**
  - Velocidade de 0,95–1,85 m/s (antes 0,75–1,55).
  - Trava do analógico 🔒: arrastar para cima além da borda.
  - Desvio por ângulos laterais. A multidão dá um passo para o lado e, se só houver gente bloqueando, o personagem passa após 0,3 s.
- **balance:** o dia de jogo passa a durar 15 min reais (antes 10).

## 2.7.1 — 2026-11-27
- **feat(town): avisos de amigos e "onde está".** Aviso quando um amigo entra ou sai, com "📍 Ir até lá" (GPS até a rua ou a porta do prédio) e 💬, e resumo ao abrir o jogo. A posição em tempo real passa a levar o nome do lugar e a porta do prédio.
- **feat(town): Contatos e Amigos separados no celular.** 📇 Contatos é a rede de network (NPCs): relação, último encontro, ligar e onde está. 👥 Amigos são os jogadores: onde estão, "visto por último" (coluna `players.last_seen`, atualizada a cada 60 s e ao sair) e conversas.

## 2.7.0 — 2026-11-27
- **feat(town): jogadores se encontram no mapa.** Antes o jogo só sabia quem estava online, sem posição nem avatar.
  - **Encontro:** posição por broadcast (até 4/s e só quando há movimento, mais um sinal de vida a cada 4 s). Visual pela presença. Os outros jogadores são desenhados com interpolação, animação, placa de nome e "espaço" (a rua ou o mesmo interior e andar). Quem está dirigindo aparece como carro.
  - **Interações:** acenar, pagar café/drink, dar dinheiro ou roupa e adicionar aos contatos.
  - **Celular:** aba Contatos e chat privado persistente, com não lidas e aviso na hora.
  - **Backend:** tabelas `dms` e `gifts` com RLS, RPCs `send_gift` (limite de $10 mil por envio e $25 mil por dia, sem autopresente) e `claim_gifts` (resgate atômico). Testado com PGlite e com dois navegadores simultâneos.

## 2.6.0 — 2026-11-27
- **feat(town): Distrito Financeiro ampliado (etapa 1).** O mapa passa de 72×48 para 104×98. O núcleo original foi deslocado (OX=30, OY=36) sem mudar nenhum quarteirão.
  - **Ruas reais:** West St, Greenwich, Church St/Trinity Pl, Fulton (calçadão do Seaport), Maiden Ln, Liberty, Cedar, Rector e State St. Rio Hudson, Upper Bay e Battery Park.
  - **Novos marcos** (fatos verificados): One World Trade Center (torre com elevador), Memorial 9/11, Oculus, St. Paul's Chapel (interior de igreja), Zuccotti Park, Castle Clinton, terminal da balsa (passeio grátis) e Pier 17 (salão).
  - **Quarteirões:** cerca de 60 novos prédios de enchimento, todos com interior (comércios, torres e residenciais).
  - **Desbloqueio:** novas áreas na fase 4 (raio 30) e na fase 5.
  - **Entorno:** Manhattan ao norte, Brooklyn e Jersey City ao fundo. A torre de vidro fictícia do entorno saiu (agora é o 1 WTC de verdade).
  - **Save:** saves `wallstreet` são migrados (sede, empresas, concorrentes, herói e compromissos deslocados). O novo formato é `fidi`.
  - **Trânsito:** cruzamentos em T com a vez de quem chegou antes. A conversão à esquerda bloqueia o cruzamento enquanto acontece, e ninguém para dentro do cruzamento. Teste com 50 veículos: 0 batidas e 0 presos.

## 2.5.0 — 2026-11-27
- **feat(town): entrar nos prédios (etapa 3).** Todos os marcos têm interior.
  - **Torres:** saguão, elevador com painel e animação de andares, escritórios e lajes por andar, Sky Lounge na cobertura com código de vestimenta (estilo 30+).
  - **Residencial (70 Pine):** apartamento modelo e cobertura à venda, com hora marcada a partir de $1M de patrimônio.
  - **Salões:** de eventos (55 Wall), do banco (23 Wall), museu (Federal Hall) e igreja (Trinity).
  - **Comércios de rua:** 6 no térreo dos marcos, com atendentes e itens que mexem em energia, habilidades e reputação.
  - **Helipontos:** no topo real do 1 Wall St (heliponto fictício) e no píer do East River. Voo panorâmico ($450) e voo particular ($2.500).
  - **Mapa:** nova camada "Comércios e helipontos".
- **fix(town):** "Novo jogo" voltou a zerar empresas, concorrentes e contatos. Um comentário engolia essa linha.

## 2.4.0 — 2026-11-27
- **feat(town): trânsito com regras.** Rede de faixas por sentido, com a mão direita corrigida nas ruas horizontais de mão dupla (estava invertida) e cruzamentos detectados também onde a rua termina na outra.
  - **Veículos:** curvas suaves (Bézier) em vez de pulo de faixa; os longos abrem mais a curva. Semáforo com **amarelo** e regra de decisão no amarelo. Parada antes da faixa. Distância do veículo da frente, inclusive de quem cruza. Não bloqueiam o cruzamento. Conversão à esquerda espera quem vem de frente, e na curva dupla cada um vai para a sua faixa. **Setas** piscando. **Motos** com piloto.
  - **Pedestres:** atravessam na faixa, só com o sinal.
  - **Táxi, corrida e GPS de carro:** rota pelas faixas (fim do zigue-zague em escadinha).
  - **Teste:** 50 veículos por 5 minutos de jogo, com 0 batidas, 0 sinais vermelhos furados, 0 contramão e 0 carros presos.

## 2.3.2 — 2026-11-27
- **feat(town):** mapa mais limpo. O painel lateral virou duas listas em abas, **Ir para** (atalhos, incluindo sua corretora e a Bolsa) e **Mostrar** (camadas com cor, contagem e interruptor, que também servem de legenda). Tudo cabe na tela sem rolar.
- Pinos próximos da mesma categoria viram **um pino com número**, e tocar nele aproxima o mapa. Concorrentes começam ocultos. Nomes dos pontos turísticos só aparecem com mais zoom.

## 2.3.1 — 2026-11-27
- **fix(town):** o herói voltou a andar na rua. Um comentário de uma linha engolia o código de colisão ao ar livre (`heroFree`), e o joystick não movia o boneco. Mesmo defeito corrigido no ajuste do trench coat.

## [2.3.0] — 2026-11-28 — *Do básico ao bilionário*
- 5 lojas em escada: Bowling Green Basics (básicos), Front Street (casual/couro), Maiden Lane (social/alfaiataria),
  Maison Verlaine (luxo) e Atelier Ravelle (alta-costura, só com patrimônio a partir de $1M ou fase 4).
- Peças novas: regata, cardigã, colete e gravata, trench coat, terno três peças, dinner jacket, terno bespoke,
  alta-costura; mocassim, sapatilha, sapato artesanal; óculos aviador, pasta italiana, bolsa de couro exótico.
- Novo espaço de joias/relógio (usado junto com o acessório): relógio clássico, suíço ($45k) e de bilionário ($380k),
  colar de pérolas, brincos de diamante, abotoaduras, anel de sinete.
- Estilo 0–100 com 6 níveis (Básico → Bilionário) somando roupa, calçado, acessório e joia; visual Magnata/Bilionário
  rende reputação pública todo dia.

## [2.2.0] — 2026-11-28 — *Personagens semi-realistas (1ª etapa)*
- Materiais físicos separados nos personagens próximos: pele (brilho e luz "por baixo"), lã/algodão (veludo da
  trama), couro (verniz) e cabelo (brilho de fio); malha mais suave de perto. Distantes seguem leves.
- Rosto: delineado/cílios, sombras do nariz e sob as maçãs, ponta do nariz, lábios e blush; sobrancelhas mais
  naturais; traços femininos (mandíbula, nariz, olhos, lábios). Cabelo assentado sem serrilhado na borda.
- Visual dos exemplos: "Blazer e camisa aberta" (camisa até o cinto, cinto com fivela), botas de couro, jeans na
  paleta, cor da camisa/blusa escolhível (blusa escura no blazer feminino); cabelos degradê e liso com franja.

## [2.1.1] — 2026-11-28 — *Lojas por gênero*
- Gênero do personagem (Masculino/Feminino) na aba Corpo. Lojas mostram só a coleção do seu gênero, com manequins do
  mesmo gênero; o editor esconde as peças do outro. No feminino, ternos viram tailleurs.
- Peças femininas novas: vestido de gala, scarpin stiletto e colar de pérolas.
- NPCs coerentes: homens sem vestido/saia/salto, mulheres sem barba; cortes de cabelo por gênero.

## [2.1.0] — 2026-11-28 — *Guarda-roupa e estilo*
- Começa com o básico (camiseta, jeans e tênis). Roupas, calçados e acessórios são comprados em três lojas fictícias
  com interior (araras, manequins vestindo a coleção, espelho, consultor(a) de estilo): Front Street Outfitters
  (casual/couro), Maiden Lane Tailors (social/alfaiataria) e Maison Verlaine (luxo/gala).
- Peças novas: camiseta básica, polo, suéter de tricô, jaqueta de couro, blazer, smoking; oxford italiano; boné,
  chapéu fedora e cachecol. Detalhes: golas, botões, zíper, punhos, gravata-borboleta, solado branco e cadarço,
  biqueira do oxford, relógio com mostrador.
- Estilo (0–100): pesa na troca de contatos, no pitch para investidores, na negociação de carros e na relação com
  atendentes; dress code executivo para tocar o sino da Bolsa; pessoas comentam o seu visual. No editor, peças não
  compradas aparecem com 🔒 e preço — tocar marca a loja no mapa.

## [2.0.1] — 2026-11-28 — *Correções: progresso, travamento, tela cheia*
- Login baixa o save da nuvem e usa o mais recente (aparelho × nuvem); nuvem salva a cada minuto e ao sair do app —
  antes, ao entrar em outro armazenamento, o jogo recomeçava.
- Travamento ao entrar na cidade: com destino sem rota possível o GPS recalculava a rota a cada quadro; agora tenta
  a cada 4 s, e o suavizador de rota é limitado.
- iPhone (app instalado): mede a tela real (o iOS informa a altura sem a barra de status) e usa a área inteira.
- Missão recolhida num botão 🎯 (ponto dourado quando muda). Mapa e diálogos cabem sem rolar (✕ no topo, filtros
  recolhidos, botões em duas colunas).

## [2.0.0] — 2026-11-28 — *Wall Street de verdade: Bolsa, corretoras e investimentos*
- **Bolsa de Nova York por dentro:** pregão gigante (colunas, galeria, bandeira, 6 postos de negociação com telas,
  fita de cotações ao vivo nas paredes, traders circulando), especialista do pregão e o sino de abertura (9:30,
  reputação de mercado 10+).
- **Mercado de ações:** 11 grandes empresas americanas fictícias + um fundo índice (regra do projeto: marcas
  fictícias), preços diários com tendência por setor, ciclo da economia e juros; cotação anda durante o dia.
- **Corretoras concorrentes:** Liberty Square (corretagem zero, spread), Hudson & Pell (taxa fixa + relatórios de
  analistas, escritório na Pine St) e Bowline Capital (0,1% e saldo rende 4% a.a.). Conta, depósito, saque, compra e
  venda pelo **AuvraOS → Investir** ou no balcão das corretoras. A carteira entra no patrimônio.
- **Contatos:** sem emoji na cabeça; ninguém começa como contato — qualquer pessoa pode virar ("Trocar contato" na
  conversa). Contatos agem sozinhos: dicas de ações que mexem de verdade nos preços, pedidos para suas empresas,
  matérias no jornal, mentorias e recados.
- Menu: voo de câmera mais lento e sem cintilação.

## [1.9.0] — 2026-11-28 — *Animações de verdade*
- Dormir: o personagem deita na cama, a janela escurece, a madrugada passa e amanhece (o dia vira no meio).
- Táxi: destino escolhido no mapa (com rota e preço), o táxi vem dirigindo pela rua até você e a corrida é
  acompanhada no mapa, com o relógio andando até a chegada.
- Cabelo moldado ao crânio real de cada personagem (sem vãos nas laterais e na nuca).
- Casa: não nasce mais dentro de móveis; em qualquer interior dá para sair de um ponto preso. Botão de correr discreto
  (silhueta monocromática).

## [1.8.0] — 2026-11-28 — *Gente de verdade e frota variada*
- Frota com silhuetas próprias: sedã, SUV, hatch, cupê, picape, van, limusine, caminhão-baú, ônibus e táxis (sedã e
  minivan), com faróis, lanternas, para-choques, rodas com aro e retrovisores; tráfego respeita o tamanho de cada um.
- Atendente com nome e personalidade fixos em cada estabelecimento (vendedor, garçom, barista, recepções, secretária),
  relação que cresce com a convivência e várias interações. Concessionária: tour, test drive, negociação de desconto
  (habilidade + relação + jeito do vendedor) e contrato à vista ou financiado — não se compra mais sozinho.
- Pedestres com 13 arquétipos (turista, trader, golpista, investidora, recrutadora, jornalista, estudante, vendedor de
  cachorro-quente, recém-demitido, fofoqueira de concorrente, executivo rival, músico, veterano) × 7 personalidades,
  falas que mudam com hora, mercado, concorrentes, fama e sua situação, escolhas com consequências.

## [1.7.0] — 2026-11-28 — *Obras, táxi, ritmo de cidade e menu novo*
- Dia de 10 min reais. Analógico só anda; botão de correr; câmera no lado direito (corrigido o arrasto com o celular em pé).
- Táxi pelo AuvraOS com preço/rota/chegada; canteiro de obras com prazo por porte e hora extra (economia: empresa em
  obra não fatura nem contrata). Noite mais clara com luz dos postes. NPCs sentados de frente para a mesa e sempre em
  cadeira.
- Menu e editor de personagem redesenhados (rail com logo, painel de início com dia/caixa/fase/patrimônio e próximo
  compromisso; editor em duas colunas com abas, opções roláveis e sliders com − / +). Sem avisos de instrução na tela.
- Tela inteira no app instalado (mede a tela real) e rolagem/sliders funcionando com o celular em pé.

## [1.6.0] — 2026-11-27 — *Tela limpa, mundo sólido e GPS*
- HUD mínimo (caixa/energia, relógio, mapa, ações, menu, minimapa redondo); ferramentas sob demanda; missão temporária.
- Sem acelerar o tempo. Energia só para esforço (trabalho/estudo); networking, reuniões, mercado e banco são livres;
  exausto anda devagar.
- Colisão em tudo: prédios, mobiliário urbano, pessoas e carros (multidão desvia, carros param para pedestres).
- GPS com A* (a pé/de carro), setas no chão e instruções de curva; mapa redesenhado com zoom, arraste e atalhos.
- Celular em pé: abertura já deitada desde o 1º quadro e teclado próprio deitado (o do sistema fica em pé).

## [1.5.0] — 2026-11-27 — *Contas, abertura e dias que pesam*
- Jogo (`town/`): abertura com a nova logo (a mesma do Instagram) → **login/cadastro obrigatório** (uma conta por
  e-mail, nome de usuário único garantido no banco, sem login anônimo); save por conta.
- Celular em pé não bloqueia mais: o jogo abre **sempre deitado** (tela girada + toques convertidos).
- **Dias longos:** 1 dia ≈ 4,8 min reais (antes 5,5 s), velocidade máx. 2×, sol segue o relógio. Energia cheia só
  dormindo em casa (+35 se virar a noite fora). `supabase/schema.sql`: trigger de novo usuário, `username_available`,
  nome imutável.

## [1.4.0] — 2026-11-27 — *Vida em Wall Street: carreira, agenda e mundo aberto*
- Jogo (`town/`): interiores 3D, casa, carro e garagem, pedestres abordáveis, relógio + agenda + AuvraOS, empregos com
  turnos e mini-jogos, entrevistas no RH, assédio de concorrentes, reuniões com contatos, fama visível, mapa com destinos,
  colisão com carros e trânsito que vira nas esquinas. Detalhes em `town/README.md`.

## [1.3.1] — 2026-11-26 — *Repositório = o que está rodando*
- **Removidos** (ficam só no histórico do git): o protótipo 3D `world/` (cidade fictícia antiga), o simulador de sistemas `game/` e o scaffold Unreal `ue5/`. O distrito 2D já tinha sido substituído pelo `town/` 3D.
- O repositório passa a ter só: `town/` (o jogo), `supabase/`, `tools/`, `docs/`, `index.html`, `CLAUDE.md`, `CONTRIBUTING.md`.
- `README` (status, versão jogável atual, mapa do repositório), `CLAUDE.md`, `CONTRIBUTING`, template de PR (prefixo `feat(town):`, validação do jogo 3D), `GLOSSARY` e `13-ART-DIRECTION` alinhados.
- A Unreal Engine 5.6 continua como **plano** de produção AAA (docs 10/11), não como código no repositório.
- No jogo: título e telas de carregamento/erro dizem "Wall Street" (o último "Meridian" saiu).

## [1.3.0] — 2026-11-26 — *O mundo é Nova York, a partir de Wall Street*
### Decisões
- **Mundo:** sai a cidade fictícia **Meridian**; entra **Nova York real**, começando em **Wall Street (Lower Manhattan)**. Subtítulo: *Construa seu império em Wall Street*.
- **Regra de autenticidade:** lugares, ruas e marcos fiéis; **empresas e marcas 100% fictícias** (nenhum logo real em fachadas, letreiros ou na economia); revisão jurídica de uso de imagem antes do lançamento comercial.
- **Regiões (mesmos papéis de jogo):** Sterling Heights → **Financial District/Wall Street** · The Grid → **Silicon Alley** · Ironside Docklands → **Brooklyn Waterfront** · The Boroughs → **The Boroughs (Queens · Bronx · Brooklyn)** · Goldhaven → **Upper East Side · Hudson Yards** · MER → **JFK** · MerEx → **a Bolsa** · MeridianOS → **AuvraOS**. Apex Club permanece (fictício).
- **Expansões:** outras capitais reais do dinheiro (Londres, Tóquio, São Paulo, Dubai), com a mesma regra.
### Alterações
- `04-WORLD-DESIGN` reescrito (§1 filosofia, §3 geografia e marcos, §8 expansões); `00, 05, 06, 07, 08, 09, 10, 11, 12, 13`, `GLOSSARY` e `README` alinhados.
- O jogo (`town/`) já é Wall Street em 3D, terceira pessoa. `world/` e `ue5/` ainda usam o nome Meridian no código (protótipo/scaffold) — registrado no glossário como aposentado.

## [1.2.0] — 2026-11-26 — *Nome oficial*
### Decisões
- **Título oficial: Auvra Club.** Subtítulo: *Construa seu império em Meridian*. Slogan mantido: *"Você não administra um império. Você vive um."*
- **Meridian** continua como o mundo/cidade. **Project ATLAS** fica como codinome interno.
- **Aposentados:** "MOGUL" (palavra saturada no gênero) e "Business Simulator" (conflito com jogo homônimo na Steam, lançado em nov/2025). `MOGUL` permanece só como identificador técnico do módulo C++ em `ue5/`.
- Pendências antes do lançamento: busca de marca (INPI/USPTO), domínio (ex.: auvra.club / auvraclub.com) e handles sociais.

## [1.1.0] — 2026-11-26 — *Protótipo principal + multiplayer*
### Decisões
- **`town/` vira o jogo principal** (2D top-down, mais viável); `world/` e `game/` ficam como referência.
- **Deploy:** site estático na **Vercel** (raiz `index.html`), sem build.
- **Multiplayer (alinhado à docs/10):** mundo compartilhado **assíncrono** (ranking, save na nuvem, ofertas e aquisição hostil entre jogadores) + camada **em tempo real** (presença, chat, notícias) sobre **Supabase**. Fallback offline obrigatório.
### Alterado no `town/`
- Começo falido ($3k), freelas/cursos/banco na Sede, energia diária, habilidades que evoluem com o uso.
- Economia rebalanceada por simulação (`tools/sim-town.js`): saturação de escala, juros sensíveis à alavancagem, IPO com diluição real, otimização de operação com custo e recarga, limite de equipe aplicado.
- Concorrentes com prédio no mapa (roubo de talento, guerra de preço, falência, ex-funcionários abrindo concorrentes); contatos de networking na praça com memória; eventos com escolhas e consequência persistente; distrito que expande por fase; tela de Legado; save local; pausa/velocidade/zoom/pinça.

## [1.0.0] — 2026-06-23 — *Concept Complete / Pré-Produção*
### Adicionado
- **Estrutura completa da bíblia** (13 documentos + glossário + changelog).
- **README** master com índice, fatos canônicos (single source of truth), pilares e guia de leitura por stakeholder.
- **00 — Executive Summary:** pitch, problema de mercado, USP, 5 fases, números-chave, projeções e riscos (resumo).
- **01 — Product Vision & Core Pillars:** visão fundamental, 7 emoções-alvo, 5 fases emocionais detalhadas, 3 pilares, Pillar Gate (princípio mestre), tom, bússola de design.
- **02 — Market, Audience & Competition:** personas, motivações (Bartle), TAM/SAM/SOM, mapa competitivo, SWOT, USP/trifecta, posicionamento.
- **03 — Gameplay Design:** 5 loops aninhados, 5 fases (gating de mecânicas), progressão de personagem, estilos de vitória, endgame, New Game+ geracional, economia da atenção.
- **04 — World Design:** Meridian City, 6 distritos + aeroporto, verticalidade/camadas sociais, cidade viva, eventos, escala/pipeline, expansibilidade.
- **05 — Economy & Financial Systems:** arquitetura em 4 camadas, macroeconomia viva, mercados setoriais, agentes econômicos, finanças corporativas e pessoais, mercado de capitais, alavancas de influência, crime econômico, balanceamento.
- **06 — Business & Corporate Growth:** ciclo de vida da empresa, setores/nichos + template de mecânica, operações, funcionários como agentes, liderança/cultura, M&A completo, sinergias/conglomerados, concorrência por IA, marca.
- **07 — NPC & Agent AI Architecture:** tese de agentes, LOD de cognição (Tier 0–3), anatomia do agente (perfil/Big Five/memória/comportamento), knowledge graph, diálogo híbrido + guard-rails, networking, grafo social, reputação multidimensional, emergência.
- **08 — Real Estate, Offices & Vehicles:** ativos como linguagem de status, imóveis (4 papéis), escritórios físicos como narrativa visual, veículos como sinal social, Status como sistema unificado.
- **09 — UX/UI Design:** interface diegética em 3 camadas, MeridianOS, consultores-IA, UX flows principais, HUD, legibilidade causal, acessibilidade AAA, direção de arte de UI.
- **10 — Technical Architecture:** stack UE5.6, Simulation Core + LOD de simulação, EDA, Economy Engine, Agent AI técnico, diálogo híbrido, backend/online/multiplayer assíncrono, save system, database, content pipeline, escalabilidade, segurança/conformidade.
- **11 — Production Plan:** roadmap ~6 anos/6 fases, gates, definição de Vertical Slice e MVP, full production, estrutura de equipe (strike teams), budget (~USD 195M) por ano e categoria, riscos de produção.
- **12 — Business Plan & Live Ops:** revenue model em camadas, projeções (3 cenários), break-even/ROI, unit economics de IA, GTM/marketing, matriz de riscos completa (15 riscos), post-launch/Live Ops, DLC/expansões, KPIs, visão de 5 anos.
- **Glossário** e **Changelog**.

### Decisões canônicas estabelecidas nesta versão
- Título **MOGUL**; codinome **Project ATLAS**; cidade **Meridian City** (6 distritos + MER).
- Engine **UE5.6**; plataformas PC (lead) + PS5/Series; modelo **premium + serviço não-predatório**.
- Modelo de IA **híbrido** (on-device + cloud + fallback determinístico); IA como *enhancement*, não dependência crítica.
- Multiplayer **assíncrono persistente** (não MMO de tempo real).
- Orçamento de produção **~USD 195M**; marketing **~USD 90M**; lançamento-alvo **T4 2032**.

---

### Como evoluir este documento
- Mudanças nos **fatos canônicos** começam no [README](../README.md) e propagam.
- Cada alteração relevante incrementa a versão e registra aqui (data, seções afetadas, racional).
- Versões: **Major** = mudança de visão/pilar/escopo; **Minor** = detalhamento/ajuste dentro da visão.
