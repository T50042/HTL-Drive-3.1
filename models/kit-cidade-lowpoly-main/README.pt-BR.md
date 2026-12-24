# Kit Cidade Low Poly: 207 modelos 3D low poly grátis (CC0) para montar cidades

🇬🇧 [English](README.md) · 🇧🇷 Português · 🇪🇸 [Español](README.es.md)

![Bairro low poly montado com o Kit Cidade Low Poly: casas, ruas modulares, árvores e veículos](previews/capa.jpg)

https://github.com/user-attachments/assets/9e1bd911-9ffb-4aa4-b0b1-4a5edbcdbd48

▶️ **[Assista ao vídeo no YouTube](https://www.youtube.com/watch?v=o9hur_gAZ-k)** · **[Baixe no itch.io](https://kkyqr.itch.io/low-poly-city-kit)** (grátis, doação opcional)

> **Resposta curta:** o Kit Cidade Low Poly é um pacote **gratuito e em domínio público (CC0 1.0)** com
> **207 modelos 3D low poly em glTF/GLB** para montar cidades em jogos e visualizações. Tem casas, comércio,
> serviços públicos, lazer e esporte, transporte (rodoviária, estação de trem, aeroporto, trilhos), indústria e
> canteiros de obra, agro e extração, água e saneamento, energia renovável, resíduos, parques, ruas e terreno
> modulares (tiles 2 × 2), anexos de lote (garagens, piscinas, quiosques), veículos, mobiliário urbano, árvores
> nativas brasileiras (ipê-amarelo, araucária, buriti) e beira de rio. As casas vêm em cinco padrões
> construtivos (do econômico ao alto) e algumas em versões desgastada e precária; cada construção traz o código
> CNAE da atividade e o setor da economia. Cores chapadas, sem texturas, até 1.500 triângulos por modelo. Funciona em Godot, Unity,
> Unreal, three.js, Babylon.js e Blender. Pode usar em projeto comercial, e dar crédito é opcional.

Modelos 3D low poly **livres** para montar cidades: casas, comércio, serviços públicos, lazer e esporte,
transporte, indústria, agro, água e saneamento, energia, resíduos, parques, ruas, trilhos e terreno modulares,
anexos de lote, veículos, mobiliário urbano, vegetação nativa brasileira e beira de rio. Tudo em **glTF binário (`.glb`)**, com cores chapadas e sem texturas, pronto para Godot, Unity,
Unreal, Babylon.js, three.js, Blender e afins.

**Domínio público ([CC0 1.0](LICENSE)).** Use como quiser, em projetos pessoais, educativos ou comerciais,
modifique e redistribua. Dar crédito é opcional (veja [CITATION.cff](CITATION.cff)). Sem nenhuma garantia.

**Conteúdo:** [Como usar](#como-usar) · [Catálogo](#catálogo) · [Como gerar ou modificar](#como-gerar-ou-modificar) ·
[Perguntas frequentes](#perguntas-frequentes) · [Origem e créditos](#origem-e-créditos)

## Como usar

- Baixe o repositório (botão **Code → Download ZIP**) ou só os `.glb` de que precisar em [`models/`](models).
- **Escala e grade:** 1 lote = 2 × 2 unidades. Prédios ocupam N × N lotes; ruas e terreno são peças de
  exatamente 2 × 2 que se encaixam lado a lado; veículos, props e mobiliário estão numa escala "de brinquedo"
  que conversa com esses lotes.
- **Orientação:** Y para cima, frente dos modelos voltada para **-Z** (convenção glTF).
- **Materiais:** um material por cor (PBR, só cor base, rugosidade 0,85). Para juntar tudo num draw call,
  converta as cores dos materiais em cor de vértice na sua engine.
- **Partes animáveis:** objetos chamados `pas_N` (rotores, giram no eixo do cubo) e `gira_N` (giram em pé)
  ficam separados do corpo, com o pivô no lugar.
  Alguns importadores acrescentam um sufixo como `.001` a esses nomes; procure pelo prefixo.
- **Orçamento:** no máximo 1.500 triângulos e 150 KB por modelo.
- **Dados das construções:** [`models/catalogo.json`](models/catalogo.json) lista cada modelo com triângulos,
  tamanho, descrição e, nas construções, `cnae` (classe da atividade na CNAE 2.0 do IBGE, ex.: `47.31-8` no
  posto de combustível), `setor` (setor da economia derivado da CNAE: `primario`, `secundario` ou `terciario`),
  `padrao` (padrão construtivo: `economico`, `simples`, `medio`, `medio_alto`, `alto`) e `conservacao`
  (`regular` ou `precario`). Servem para ligar empregos, impostos, valor do terreno ou degradação em jogos de
  simulação.
- **Variações:** arquivos `_regular` e `_precario` são a mesma casa desgastada e em estado precário; `_b` e `_c`
  são variações de cor. `industrial/canteiro_obras*` são obras para o estado "em construção".

### Ruas e terreno modulares

As peças de `ruas/` e `terreno/` ocupam exatamente x, z ∈ [-1, 1] e se encaixam numa grade de 2 unidades,
girando em múltiplos de 90° em Y. Medidas em glTF (Y para cima):

| Elemento | Medida |
|---|---|
| Bloco de terreno | de y -0,3 a 0 (topo da grama em 0); as ruas já trazem o bloco embaixo e **substituem** o tile de terreno |
| Asfalto | 1,3 de largura centrada (\|x\| ≤ 0,65), topo em y 0,04, faixa amarela tracejada no eixo |
| Meio-fio e calçada | meio-fio com topo em 0,075; calçada de \|x\| 0,65 a 1,0 com topo em 0,07 |
| Estrada de terra | mesma largura do asfalto, topo em y 0,02, sem calçada |
| Água | superfície em y -0,12; margem de areia em degrau a y -0,06 |
| Morro | topo em y 0,6; `rampa` sobe de 0 (borda -Z) a 0,6 (borda +Z) |
| Via férrea | lastro \|x\| ≤ 0,40 (y 0 a 0,02) e \|x\| ≤ 0,30 (até 0,04); dormentes de 0,56 × 0,07 a cada 0,2 (o primeiro a 0,1 da borda), topo em 0,065; dois trilhos com o centro em \|x\| = 0,17 (bitola 0,34), 0,035 de largura, topo em y 0,10 — iguais em todas as peças de trilho |
| Ciclovia | faixa vermelha na altura da calçada (0,07) de x -0,93 a -0,69, atrás do meio-fio; faixa de grama de -1,0 a -0,93 |
| Canteiro central | \|x\| ≤ 0,10, meio-fio com topo em 0,08 e grama em 0,085; pistas de 0,55 de cada lado |

Conexões sem rotação: `asfalto_reta`, `asfalto_faixa_pedestre`, `terra_reta` e `ponte` ligam -Z e +Z;
`asfalto_curva` e `terra_curva` ligam -Z e -X; `asfalto_t` liga -Z, +Z e -X; `asfalto_ponta` só -Z;
`estacionamento` abre para -Z; `margem_reta` tem a água na metade -Z; `margem_canto` tem a água num quarto de
círculo no canto (+X, -Z). Veja um bairro montado em [`src/cena_cidade.py`](src/cena_cidade.py).

Outras peças: `rotatoria` liga as quatro bordas (asfalto em cruz como o de `asfalto_cruzamento`, anel em volta de
uma ilha gramada de raio 0,4, cantos de calçada iguais); `avenida_canteiro`, `ciclovia`, `praca_pedagio` e
`ponte_terra` ligam -Z e +Z com o mesmo perfil de borda do `asfalto_reta` (a ponte de madeira casa com a
`terra_reta`: tabuleiro \|x\| ≤ 0,72, topo em y 0,02, água igual à do tile `agua`); o canteiro central vai de
borda a borda, então várias `avenida_canteiro` seguidas formam um canteiro contínuo e, ao lado de um
`asfalto_reta`, ele termina na borda; a ciclovia também termina nas bordas (emende várias `ciclovia` para uma mais
longa). `transicao_asfalto_terra` tem asfalto com calçadas em -Z e estrada de terra em +Z (o asfalto acaba numa
beirada irregular por volta de z 0; as calçadas terminam em z -0,4). Trilhos: `trilho_reta` liga -Z e +Z;
`trilho_curva` liga -Z e -X (raio 1 em volta do canto (-X, -Z), como `asfalto_curva`); `passagem_nivel` é uma via
reta ao longo de Z cruzada por uma rua de asfalto ao longo de X, então liga trilho em -Z/+Z e rua em -X/+X (a
placa da travessia entre os trilhos tem topo em y 0,094). Na categoria `transporte/`, a `estacao_trem`
(2×2 lotes = 4 × 4 unidades) traz a própria via com o mesmo perfil, ao longo de Z em x = +1, de z -2 a +2:
posicione-a como qualquer prédio 2×2 (centro num canto de tile) e a via fica alinhada com os `trilho_reta` da
coluna +X, encaixando em z = ±2 (plataforma com topo em y 0,16).

A `residencial/casa_encosta` (casa de encosta com porão aberto) também é uma peça 2 × 2: tem o mesmo perfil de
terreno da `rampa` e entra no lugar dela.

## Catálogo

<!-- catalogo:inicio -->
**207 modelos** em 18 categorias.

### Residencial · Residential (27)

![Modelos 3D low poly: Residencial](previews/residencial.jpg)

| | Modelo | Descrição | Dados | Tris |
|---|---|---|---|---:|
| <img src="previews/residencial/casa_alto_padrao.jpg" width="120" alt="Casa de alto padrão (2×2)"> | [`casa_alto_padrao`](models/residencial/casa_alto_padrao.glb) | Casa de alto padrão (2×2) | padrão alto | 1402 |
| <img src="previews/residencial/casa_economica.jpg" width="120" alt="Casa econômica (1×1)"> | [`casa_economica`](models/residencial/casa_economica.glb) | Casa econômica (1×1) | padrão econômico | 888 |
| <img src="previews/residencial/casa_encosta.jpg" width="120" alt="Casa na encosta (peça 2×2)"> | [`casa_encosta`](models/residencial/casa_encosta.glb) | Casa na encosta (peça 2×2) | padrão simples | 968 |
| <img src="previews/residencial/casa_madeira_sul.jpg" width="120" alt="Casa de madeira do Sul (1×1)"> | [`casa_madeira_sul`](models/residencial/casa_madeira_sul.glb) | Casa de madeira do Sul (1×1) | padrão simples | 1404 |
| <img src="previews/residencial/casa_media.jpg" width="120" alt="Casa de padrão médio (1×1)"> | [`casa_media`](models/residencial/casa_media.glb) | Casa de padrão médio (1×1) | padrão médio | 1088 |
| <img src="previews/residencial/casa_medio_alta.jpg" width="120" alt="Casa médio-alto padrão (1×1)"> | [`casa_medio_alta`](models/residencial/casa_medio_alta.glb) | Casa médio-alto padrão (1×1) | padrão médio-alto | 1112 |
| <img src="previews/residencial/casa_simples.jpg" width="120" alt="Casa simples (1×1)"> | [`casa_simples`](models/residencial/casa_simples.glb) | Casa simples (1×1) | padrão simples | 584 |
| <img src="previews/residencial/casa_simples_b.jpg" width="120" alt="Casa simples azul (1×1)"> | [`casa_simples_b`](models/residencial/casa_simples_b.glb) | Casa simples azul (1×1) | padrão simples | 584 |
| <img src="previews/residencial/casa_simples_c.jpg" width="120" alt="Casa simples pêssego (1×1)"> | [`casa_simples_c`](models/residencial/casa_simples_c.glb) | Casa simples pêssego (1×1) | padrão simples | 584 |
| <img src="previews/residencial/casa_simples_precario.jpg" width="120" alt="Casa simples abandonada (1×1)"> | [`casa_simples_precario`](models/residencial/casa_simples_precario.glb) | Casa simples abandonada (1×1) | padrão simples · conservação: precário | 1048 |
| <img src="previews/residencial/casa_simples_regular.jpg" width="120" alt="Casa simples, conservação regular (1×1)"> | [`casa_simples_regular`](models/residencial/casa_simples_regular.glb) | Casa simples, conservação regular (1×1) | padrão simples · conservação: regular | 646 |
| <img src="previews/residencial/casa_sobrado.jpg" width="120" alt="Sobrado (1×1)"> | [`casa_sobrado`](models/residencial/casa_sobrado.glb) | Sobrado (1×1) | padrão médio-alto | 1332 |
| <img src="previews/residencial/casa_sotao.jpg" width="120" alt="Casa com sótão (1×1)"> | [`casa_sotao`](models/residencial/casa_sotao.glb) | Casa com sótão (1×1) | padrão médio | 1362 |
| <img src="previews/residencial/casa_terraco.jpg" width="120" alt="Casa com terraço (1×1)"> | [`casa_terraco`](models/residencial/casa_terraco.glb) | Casa com terraço (1×1) | padrão médio | 1376 |
| <img src="previews/residencial/casas_comunidade.jpg" width="120" alt="Casas de comunidade (1×1)"> | [`casas_comunidade`](models/residencial/casas_comunidade.glb) | Casas de comunidade (1×1) | padrão econômico | 1264 |
| <img src="previews/residencial/casas_geminadas.jpg" width="120" alt="Casas geminadas (1×1)"> | [`casas_geminadas`](models/residencial/casas_geminadas.glb) | Casas geminadas (1×1) | padrão simples | 588 |
| <img src="previews/residencial/casas_geminadas_b.jpg" width="120" alt="Casas geminadas verde e azul (1×1)"> | [`casas_geminadas_b`](models/residencial/casas_geminadas_b.glb) | Casas geminadas verde e azul (1×1) | padrão simples | 588 |
| <img src="previews/residencial/casas_geminadas_precario.jpg" width="120" alt="Casas geminadas abandonadas (1×1)"> | [`casas_geminadas_precario`](models/residencial/casas_geminadas_precario.glb) | Casas geminadas abandonadas (1×1) | padrão simples · conservação: precário | 1094 |
| <img src="previews/residencial/casas_geminadas_regular.jpg" width="120" alt="Casas geminadas, conservação regular (1×1)"> | [`casas_geminadas_regular`](models/residencial/casas_geminadas_regular.glb) | Casas geminadas, conservação regular (1×1) | padrão simples · conservação: regular | 674 |
| <img src="previews/residencial/condominio_guarita.jpg" width="120" alt="Condomínio com guarita (2×2)"> | [`condominio_guarita`](models/residencial/condominio_guarita.glb) | Condomínio com guarita (2×2) | padrão médio-alto | 1430 |
| <img src="previews/residencial/conjunto_habitacional.jpg" width="120" alt="Conjunto habitacional (2×2)"> | [`conjunto_habitacional`](models/residencial/conjunto_habitacional.glb) | Conjunto habitacional (2×2) | padrão econômico | 1324 |
| <img src="previews/residencial/palafitas.jpg" width="120" alt="Palafitas (1×1, sobre a água)"> | [`palafitas`](models/residencial/palafitas.glb) | Palafitas (1×1, sobre a água) | padrão econômico | 1378 |
| <img src="previews/residencial/predio_alto.jpg" width="120" alt="Prédio alto residencial (1×1)"> | [`predio_alto`](models/residencial/predio_alto.glb) | Prédio alto residencial (1×1) | padrão médio | 1240 |
| <img src="previews/residencial/predio_apartamentos.jpg" width="120" alt="Prédio de apartamentos (1×1)"> | [`predio_apartamentos`](models/residencial/predio_apartamentos.glb) | Prédio de apartamentos (1×1) | padrão médio | 1208 |
| <img src="previews/residencial/predio_apartamentos_precario.jpg" width="120" alt="Prédio de apartamentos abandonado (1×1)"> | [`predio_apartamentos_precario`](models/residencial/predio_apartamentos_precario.glb) | Prédio de apartamentos abandonado (1×1) | padrão médio · conservação: precário | 1454 |
| <img src="previews/residencial/predio_apartamentos_regular.jpg" width="120" alt="Prédio de apartamentos, conservação regular (1×1)"> | [`predio_apartamentos_regular`](models/residencial/predio_apartamentos_regular.glb) | Prédio de apartamentos, conservação regular (1×1) | padrão médio · conservação: regular | 1276 |
| <img src="previews/residencial/predio_economico.jpg" width="120" alt="Prédio econômico (1×1)"> | [`predio_economico`](models/residencial/predio_economico.glb) | Prédio econômico (1×1) | padrão econômico | 1248 |

### Comércio · Commercial (13)

![Modelos 3D low poly: Comércio](previews/comercial.jpg)

| | Modelo | Descrição | Dados | Tris |
|---|---|---|---|---:|
| <img src="previews/comercial/banco.jpg" width="120" alt="Agência bancária (1×1)"> | [`banco`](models/comercial/banco.glb) | Agência bancária (1×1) | CNAE 64.22-1 | 662 |
| <img src="previews/comercial/escritorio.jpg" width="120" alt="Prédio de escritórios (1×1)"> | [`escritorio`](models/comercial/escritorio.glb) | Prédio de escritórios (1×1) | CNAE 70.10-7 | 840 |
| <img src="previews/comercial/feira_livre.jpg" width="120" alt="Feira livre (2×2)"> | [`feira_livre`](models/comercial/feira_livre.glb) | Feira livre (2×2) | CNAE 47.24-5 | 1444 |
| <img src="previews/comercial/galeria_salas.jpg" width="120" alt="Galeria de salas (1×1)"> | [`galeria_salas`](models/comercial/galeria_salas.glb) | Galeria de salas (1×1) | padrão médio | 1176 |
| <img src="previews/comercial/hotel.jpg" width="120" alt="Hotel (1×1)"> | [`hotel`](models/comercial/hotel.glb) | Hotel (1×1) | CNAE 55.10-8 | 962 |
| <img src="previews/comercial/loja_esquina.jpg" width="120" alt="Loja de esquina (1×1)"> | [`loja_esquina`](models/comercial/loja_esquina.glb) | Loja de esquina (1×1) | CNAE 47.89-0 | 652 |
| <img src="previews/comercial/loja_simples.jpg" width="120" alt="Loja simples (1×1)"> | [`loja_simples`](models/comercial/loja_simples.glb) | Loja simples (1×1) | padrão simples | 1100 |
| <img src="previews/comercial/mercado.jpg" width="120" alt="Mercado de bairro (1×1)"> | [`mercado`](models/comercial/mercado.glb) | Mercado de bairro (1×1) | CNAE 47.12-1 | 512 |
| <img src="previews/comercial/posto_combustivel.jpg" width="120" alt="Posto de combustível (1×1)"> | [`posto_combustivel`](models/comercial/posto_combustivel.glb) | Posto de combustível (1×1) | CNAE 47.31-8 | 1360 |
| <img src="previews/comercial/posto_recarga.jpg" width="120" alt="Posto de recarga de carros elétricos (1×1)"> | [`posto_recarga`](models/comercial/posto_recarga.glb) | Posto de recarga de carros elétricos (1×1) | CNAE 47.31-8 | 636 |
| <img src="previews/comercial/predio_misto.jpg" width="120" alt="Prédio misto (1×1)"> | [`predio_misto`](models/comercial/predio_misto.glb) | Prédio misto (1×1) | padrão simples | 1368 |
| <img src="previews/comercial/restaurante.jpg" width="120" alt="Restaurante (1×1)"> | [`restaurante`](models/comercial/restaurante.glb) | Restaurante (1×1) | CNAE 56.11-2 | 738 |
| <img src="previews/comercial/shopping.jpg" width="120" alt="Shopping (2×2)"> | [`shopping`](models/comercial/shopping.glb) | Shopping (2×2) | CNAE 68.10-2 | 796 |

### Serviços públicos · Public services (14)

![Modelos 3D low poly: Serviços públicos](previews/publicos.jpg)

| | Modelo | Descrição | Dados | Tris |
|---|---|---|---|---:|
| <img src="previews/publicos/biblioteca.jpg" width="120" alt="Biblioteca Pública (1×1)"> | [`biblioteca`](models/publicos/biblioteca.glb) | Biblioteca Pública (1×1) | CNAE 91.01-5 | 812 |
| <img src="previews/publicos/bombeiros.jpg" width="120" alt="Corpo de Bombeiros (1×1)"> | [`bombeiros`](models/publicos/bombeiros.glb) | Corpo de Bombeiros (1×1) | CNAE 84.24-8 | 670 |
| <img src="previews/publicos/cemiterio.jpg" width="120" alt="Cemitério (2×2)"> | [`cemiterio`](models/publicos/cemiterio.glb) | Cemitério (2×2) | CNAE 96.03-3 | 1446 |
| <img src="previews/publicos/centro_pesquisa.jpg" width="120" alt="Centro de Pesquisa (2×2)"> | [`centro_pesquisa`](models/publicos/centro_pesquisa.glb) | Centro de Pesquisa (2×2) | CNAE 72.10-0 | 1322 |
| <img src="previews/publicos/centro_tecnologia.jpg" width="120" alt="Centro de Tecnologia (1×1)"> | [`centro_tecnologia`](models/publicos/centro_tecnologia.glb) | Centro de Tecnologia (1×1) | CNAE 72.10-0 | 794 |
| <img src="previews/publicos/escola.jpg" width="120" alt="Escola (2×2)"> | [`escola`](models/publicos/escola.glb) | Escola (2×2) | CNAE 85.13-9 | 1328 |
| <img src="previews/publicos/hospital.jpg" width="120" alt="Hospital (2×2)"> | [`hospital`](models/publicos/hospital.glb) | Hospital (2×2) | CNAE 86.10-1 | 1224 |
| <img src="previews/publicos/igreja_matriz.jpg" width="120" alt="Igreja Matriz (2×2)"> | [`igreja_matriz`](models/publicos/igreja_matriz.glb) | Igreja Matriz (2×2) | CNAE 94.91-0 | 1200 |
| <img src="previews/publicos/monumento.jpg" width="120" alt="Monumento Histórico (2×2)"> | [`monumento`](models/publicos/monumento.glb) | Monumento Histórico (2×2) | CNAE 91.02-3 | 1154 |
| <img src="previews/publicos/museu.jpg" width="120" alt="Museu (3×3)"> | [`museu`](models/publicos/museu.glb) | Museu (3×3) | CNAE 91.02-3 | 1238 |
| <img src="previews/publicos/policia.jpg" width="120" alt="Delegacia / Base da Polícia (1×1)"> | [`policia`](models/publicos/policia.glb) | Delegacia / Base da Polícia (1×1) | CNAE 84.24-8 | 772 |
| <img src="previews/publicos/posto_saude.jpg" width="120" alt="Posto de Saúde / UBS (1×1)"> | [`posto_saude`](models/publicos/posto_saude.glb) | Posto de Saúde / UBS (1×1) | CNAE 86.30-5 | 724 |
| <img src="previews/publicos/prefeitura.jpg" width="120" alt="Prefeitura Municipal (2×2)"> | [`prefeitura`](models/publicos/prefeitura.glb) | Prefeitura Municipal (2×2) | CNAE 84.11-6 | 1146 |
| <img src="previews/publicos/universidade.jpg" width="120" alt="Universidade (3×3)"> | [`universidade`](models/publicos/universidade.glb) | Universidade (3×3) | CNAE 85.31-7 | 1352 |

### Lazer e esporte · Leisure and sports (5)

![Modelos 3D low poly: Lazer e esporte](previews/lazer.jpg)

| | Modelo | Descrição | Dados | Tris |
|---|---|---|---|---:|
| <img src="previews/lazer/camping.jpg" width="120" alt="Camping (2×2)"> | [`camping`](models/lazer/camping.glb) | Camping (2×2) | CNAE 55.90-6 | 1148 |
| <img src="previews/lazer/campo_varzea.jpg" width="120" alt="Campo de Várzea (2×2)"> | [`campo_varzea`](models/lazer/campo_varzea.glb) | Campo de Várzea (2×2) | CNAE 93.11-5 | 1032 |
| <img src="previews/lazer/clube.jpg" width="120" alt="Clube (2×2)"> | [`clube`](models/lazer/clube.glb) | Clube (2×2) | CNAE 93.12-3 | 1472 |
| <img src="previews/lazer/estadio.jpg" width="120" alt="Estádio (4×4)"> | [`estadio`](models/lazer/estadio.glb) | Estádio (4×4) | CNAE 93.11-5 | 1396 |
| <img src="previews/lazer/parque_diversoes.jpg" width="120" alt="Parque de Diversões (3×3)"> | [`parque_diversoes`](models/lazer/parque_diversoes.glb) | Parque de Diversões (3×3) | CNAE 93.21-2 | 1438 |

### Transporte · Transport (3)

![Modelos 3D low poly: Transporte](previews/transporte.jpg)

| | Modelo | Descrição | Dados | Tris |
|---|---|---|---|---:|
| <img src="previews/transporte/aeroporto.jpg" width="120" alt="Aeroporto regional (4×4)"> | [`aeroporto`](models/transporte/aeroporto.glb) | Aeroporto regional (4×4) | CNAE 52.40-1 | 1464 |
| <img src="previews/transporte/estacao_trem.jpg" width="120" alt="Estação de trem (2×2)"> | [`estacao_trem`](models/transporte/estacao_trem.glb) | Estação de trem (2×2) | CNAE 52.22-2 | 1438 |
| <img src="previews/transporte/rodoviaria.jpg" width="120" alt="Rodoviária (2×2)"> | [`rodoviaria`](models/transporte/rodoviaria.glb) | Rodoviária (2×2) | CNAE 52.22-2 | 1388 |

### Indústria · Industry (14)

![Modelos 3D low poly: Indústria](previews/industrial.jpg)

| | Modelo | Descrição | Dados | Tris |
|---|---|---|---|---:|
| <img src="previews/industrial/alambique.jpg" width="120" alt="Alambique (2×2)"> | [`alambique`](models/industrial/alambique.glb) | Alambique (2×2) | CNAE 11.11-9 | 1408 |
| <img src="previews/industrial/canteiro_obras.jpg" width="120" alt="Canteiro de Obras (1×1)"> | [`canteiro_obras`](models/industrial/canteiro_obras.glb) | Canteiro de Obras (1×1) | CNAE 41.20-4 | 934 |
| <img src="previews/industrial/canteiro_obras_grande.jpg" width="120" alt="Canteiro de Obras Grande (2×2)"> | [`canteiro_obras_grande`](models/industrial/canteiro_obras_grande.glb) | Canteiro de Obras Grande (2×2) | CNAE 41.20-4 | 1410 |
| <img src="previews/industrial/fabrica.jpg" width="120" alt="Fábrica (2×2)"> | [`fabrica`](models/industrial/fabrica.glb) | Fábrica (2×2) |  | 1372 |
| <img src="previews/industrial/galpao.jpg" width="120" alt="Galpão / Armazém (1×1)"> | [`galpao`](models/industrial/galpao.glb) | Galpão / Armazém (1×1) | CNAE 52.11-7 | 748 |
| <img src="previews/industrial/galpao_chapa.jpg" width="120" alt="Galpão de Chapa (1×1)"> | [`galpao_chapa`](models/industrial/galpao_chapa.glb) | Galpão de Chapa (1×1) | padrão econômico | 1348 |
| <img src="previews/industrial/marmoraria.jpg" width="120" alt="Marmoraria (2×2)"> | [`marmoraria`](models/industrial/marmoraria.glb) | Marmoraria (2×2) | CNAE 23.91-5 | 1448 |
| <img src="previews/industrial/oficina.jpg" width="120" alt="Oficina Mecânica (1×1)"> | [`oficina`](models/industrial/oficina.glb) | Oficina Mecânica (1×1) | CNAE 45.20-0 | 1164 |
| <img src="previews/industrial/olaria.jpg" width="120" alt="Olaria (2×2)"> | [`olaria`](models/industrial/olaria.glb) | Olaria (2×2) | CNAE 23.42-7 | 1288 |
| <img src="previews/industrial/pavilhao_arco.jpg" width="120" alt="Pavilhão em Arco (2×2)"> | [`pavilhao_arco`](models/industrial/pavilhao_arco.glb) | Pavilhão em Arco (2×2) | padrão simples | 1444 |
| <img src="previews/industrial/pavilhao_vidro.jpg" width="120" alt="Pavilhão Pré-Moldado (2×2)"> | [`pavilhao_vidro`](models/industrial/pavilhao_vidro.glb) | Pavilhão Pré-Moldado (2×2) | padrão médio | 1464 |
| <img src="previews/industrial/porto.jpg" width="120" alt="Porto (2×2, sobre a água)"> | [`porto`](models/industrial/porto.glb) | Porto (2×2, sobre a água) | CNAE 52.31-1 | 1020 |
| <img src="previews/industrial/serraria.jpg" width="120" alt="Serraria (2×2)"> | [`serraria`](models/industrial/serraria.glb) | Serraria (2×2) | CNAE 16.10-2 | 1178 |
| <img src="previews/industrial/torrefacao_cafe.jpg" width="120" alt="Torrefação de Café (2×2)"> | [`torrefacao_cafe`](models/industrial/torrefacao_cafe.glb) | Torrefação de Café (2×2) | CNAE 10.81-3 | 1204 |

### Agro e extração · Farming and extraction (8)

![Modelos 3D low poly: Agro e extração](previews/agro.jpg)

| | Modelo | Descrição | Dados | Tris |
|---|---|---|---|---:|
| <img src="previews/agro/areal_rio.jpg" width="120" alt="Areal na Beira do Rio (2×2, meia peça de rio)"> | [`areal_rio`](models/agro/areal_rio.glb) | Areal na Beira do Rio (2×2, meia peça de rio) | CNAE 08.10-0 | 1168 |
| <img src="previews/agro/curral_leiteria.jpg" width="120" alt="Curral e Leiteria (2×2)"> | [`curral_leiteria`](models/agro/curral_leiteria.glb) | Curral e Leiteria (2×2) | CNAE 01.51-2 | 1392 |
| <img src="previews/agro/granja_aves.jpg" width="120" alt="Granja de Aves (2×2)"> | [`granja_aves`](models/agro/granja_aves.glb) | Granja de Aves (2×2) | CNAE 01.55-5 | 1144 |
| <img src="previews/agro/pedreira.jpg" width="120" alt="Pedreira (3×3)"> | [`pedreira`](models/agro/pedreira.glb) | Pedreira (3×3) | CNAE 08.10-0 | 1452 |
| <img src="previews/agro/piscicultura.jpg" width="120" alt="Piscicultura (2×2)"> | [`piscicultura`](models/agro/piscicultura.glb) | Piscicultura (2×2) | CNAE 03.22-1 | 1008 |
| <img src="previews/agro/sede_sitio.jpg" width="120" alt="Sede de Sítio (2×2)"> | [`sede_sitio`](models/agro/sede_sitio.glb) | Sede de Sítio (2×2) | padrão simples | 1420 |
| <img src="previews/agro/silos_graos.jpg" width="120" alt="Armazém de Grãos (2×2)"> | [`silos_graos`](models/agro/silos_graos.glb) | Armazém de Grãos (2×2) | CNAE 52.11-7 | 1344 |
| <img src="previews/agro/viveiro_mudas.jpg" width="120" alt="Viveiro de Mudas (1×1)"> | [`viveiro_mudas`](models/agro/viveiro_mudas.glb) | Viveiro de Mudas (1×1) | CNAE 01.42-3 | 1120 |

### Água e saneamento · Water and sanitation (18)

![Modelos 3D low poly: Água e saneamento](previews/agua.jpg)

| | Modelo | Descrição | Dados | Tris |
|---|---|---|---|---:|
| <img src="previews/agua/barragem_subterranea.jpg" width="120" alt="Barragem Subterrânea (2×2)"> | [`barragem_subterranea`](models/agua/barragem_subterranea.glb) | Barragem Subterrânea (2×2) | CNAE 36.00-6 | 592 |
| <img src="previews/agua/bomba_agua.jpg" width="120" alt="Bomba de Água (1×1)"> | [`bomba_agua`](models/agua/bomba_agua.glb) | Bomba de Água (1×1) | CNAE 36.00-6 | 440 |
| <img src="previews/agua/caixa_dagua.jpg" width="120" alt="Caixa-d'Água Elevada (1×1)"> | [`caixa_dagua`](models/agua/caixa_dagua.glb) | Caixa-d'Água Elevada (1×1) | CNAE 36.00-6 | 1232 |
| <img src="previews/agua/centro_controle_perdas.jpg" width="120" alt="Centro de Controle de Perdas (2×2)"> | [`centro_controle_perdas`](models/agua/centro_controle_perdas.glb) | Centro de Controle de Perdas (2×2) | CNAE 36.00-6 | 964 |
| <img src="previews/agua/centro_pesquisa_agua.jpg" width="120" alt="Centro de Pesquisas Hídricas (3×3)"> | [`centro_pesquisa_agua`](models/agua/centro_pesquisa_agua.glb) | Centro de Pesquisas Hídricas (3×3) | CNAE 72.10-0 | 1378 |
| <img src="previews/agua/estacao_elevatoria.jpg" width="120" alt="Estação Elevatória de Esgoto (1×1)"> | [`estacao_elevatoria`](models/agua/estacao_elevatoria.glb) | Estação Elevatória de Esgoto (1×1) | CNAE 37.01-1 | 980 |
| <img src="previews/agua/estacao_filtragem.jpg" width="120" alt="Estação de Filtros (1×1)"> | [`estacao_filtragem`](models/agua/estacao_filtragem.glb) | Estação de Filtros (1×1) | CNAE 36.00-6 | 984 |
| <img src="previews/agua/estacao_monitoramento.jpg" width="120" alt="Estação de Monitoramento (1×1)"> | [`estacao_monitoramento`](models/agua/estacao_monitoramento.glb) | Estação de Monitoramento (1×1) | CNAE 36.00-6 | 684 |
| <img src="previews/agua/eta.jpg" width="120" alt="Estação de Tratamento de Água — ETA (2×2)"> | [`eta`](models/agua/eta.glb) | Estação de Tratamento de Água — ETA (2×2) | CNAE 36.00-6 | 1268 |
| <img src="previews/agua/ete.jpg" width="120" alt="Estação de Tratamento de Esgoto — ETE (2×2)"> | [`ete`](models/agua/ete.glb) | Estação de Tratamento de Esgoto — ETE (2×2) | CNAE 37.01-1 | 1232 |
| <img src="previews/agua/jardim_chuva.jpg" width="120" alt="Jardim de Chuva (2×2)"> | [`jardim_chuva`](models/agua/jardim_chuva.glb) | Jardim de Chuva (2×2) |  | 776 |
| <img src="previews/agua/jardim_flutuante.jpg" width="120" alt="Jardim Flutuante (3×3, sobre a água)"> | [`jardim_flutuante`](models/agua/jardim_flutuante.glb) | Jardim Flutuante (3×3, sobre a água) |  | 1376 |
| <img src="previews/agua/monitor_qualidade_agua.jpg" width="120" alt="Monitor de Qualidade (1×1)"> | [`monitor_qualidade_agua`](models/agua/monitor_qualidade_agua.glb) | Monitor de Qualidade (1×1) | CNAE 36.00-6 | 508 |
| <img src="previews/agua/piscinao.jpg" width="120" alt="Piscinão (2×2)"> | [`piscinao`](models/agua/piscinao.glb) | Piscinão (2×2) | CNAE 37.01-1 | 1160 |
| <img src="previews/agua/poco_artesiano.jpg" width="120" alt="Poço Artesiano (1×1)"> | [`poco_artesiano`](models/agua/poco_artesiano.glb) | Poço Artesiano (1×1) | CNAE 36.00-6 | 656 |
| <img src="previews/agua/reservatorio.jpg" width="120" alt="Reservatório (1×1)"> | [`reservatorio`](models/agua/reservatorio.glb) | Reservatório (1×1) | CNAE 36.00-6 | 868 |
| <img src="previews/agua/usina_dessalinizacao.jpg" width="120" alt="Usina de Dessalinização (3×3)"> | [`usina_dessalinizacao`](models/agua/usina_dessalinizacao.glb) | Usina de Dessalinização (3×3) | CNAE 36.00-6 | 1468 |
| <img src="previews/agua/usina_reuso_agua.jpg" width="120" alt="Estação de Água de Reúso (3×3)"> | [`usina_reuso_agua`](models/agua/usina_reuso_agua.glb) | Estação de Água de Reúso (3×3) | CNAE 36.00-6 | 938 |

### Energia e telecomunicações · Energy and telecom (14)

![Modelos 3D low poly: Energia e telecomunicações](previews/energia.jpg)

| | Modelo | Descrição | Dados | Tris |
|---|---|---|---|---:|
| <img src="previews/energia/biodigestor.jpg" width="120" alt="Biodigestor (2×2)"> | [`biodigestor`](models/energia/biodigestor.glb) | Biodigestor (2×2) | CNAE 35.11-5 | 1408 |
| <img src="previews/energia/estacao_gas.jpg" width="120" alt="Base de Gás (2×2)"> | [`estacao_gas`](models/energia/estacao_gas.glb) | Base de Gás (2×2) | CNAE 35.20-4 | 1484 |
| <img src="previews/energia/hidreletrica.jpg" width="120" alt="Hidrelétrica (3×3, sobre a água)"> | [`hidreletrica`](models/energia/hidreletrica.glb) | Hidrelétrica (3×3, sobre a água) | CNAE 35.11-5 | 972 |
| <img src="previews/energia/parque_eolico.jpg" width="120" alt="Campo Eólico (2×2)"> | [`parque_eolico`](models/energia/parque_eolico.glb) | Campo Eólico (2×2) | CNAE 35.11-5 | 846 |
| <img src="previews/energia/subestacao.jpg" width="120" alt="Subestação Elétrica (2×2)"> | [`subestacao`](models/energia/subestacao.glb) | Subestação Elétrica (2×2) | CNAE 35.14-0 | 1484 |
| <img src="previews/energia/termeletrica.jpg" width="120" alt="Termelétrica (2×2)"> | [`termeletrica`](models/energia/termeletrica.glb) | Termelétrica (2×2) | CNAE 35.11-5 | 844 |
| <img src="previews/energia/torre_celular.jpg" width="120" alt="Torre de Celular (1×1)"> | [`torre_celular`](models/energia/torre_celular.glb) | Torre de Celular (1×1) | CNAE 61.20-5 | 1104 |
| <img src="previews/energia/torre_transmissao.jpg" width="120" alt="Torre de transmissão"> | [`torre_transmissao`](models/energia/torre_transmissao.glb) | Torre de transmissão | CNAE 35.12-3 | 948 |
| <img src="previews/energia/usina_biomassa.jpg" width="120" alt="Usina de Biomassa (2×2)"> | [`usina_biomassa`](models/energia/usina_biomassa.glb) | Usina de Biomassa (2×2) | CNAE 35.11-5 | 1088 |
| <img src="previews/energia/usina_cana.jpg" width="120" alt="Usina Sucroenergética (3×3)"> | [`usina_cana`](models/energia/usina_cana.glb) | Usina Sucroenergética (3×3) | CNAE 19.31-4 | 1460 |
| <img src="previews/energia/usina_carvao.jpg" width="120" alt="Usina a Carvão (2×2)"> | [`usina_carvao`](models/energia/usina_carvao.glb) | Usina a Carvão (2×2) | CNAE 35.11-5 | 1332 |
| <img src="previews/energia/usina_mare.jpg" width="120" alt="Usina Maremotriz (2×2, sobre a água)"> | [`usina_mare`](models/energia/usina_mare.glb) | Usina Maremotriz (2×2, sobre a água) | CNAE 35.11-5 | 640 |
| <img src="previews/energia/usina_nuclear.jpg" width="120" alt="Usina Nuclear (4×4)"> | [`usina_nuclear`](models/energia/usina_nuclear.glb) | Usina Nuclear (4×4) | CNAE 35.11-5 | 1488 |
| <img src="previews/energia/usina_solar.jpg" width="120" alt="Usina Solar (3×3)"> | [`usina_solar`](models/energia/usina_solar.glb) | Usina Solar (3×3) | CNAE 35.11-5 | 944 |

### Resíduos · Waste and recycling (6)

![Modelos 3D low poly: Resíduos](previews/residuos.jpg)

| | Modelo | Descrição | Dados | Tris |
|---|---|---|---|---:|
| <img src="previews/residuos/aterro_sanitario.jpg" width="120" alt="Aterro Sanitário (3×3)"> | [`aterro_sanitario`](models/residuos/aterro_sanitario.glb) | Aterro Sanitário (3×3) | CNAE 38.21-1 | 1482 |
| <img src="previews/residuos/cooperativa_reciclagem.jpg" width="120" alt="Cooperativa de Reciclagem (2×2)"> | [`cooperativa_reciclagem`](models/residuos/cooperativa_reciclagem.glb) | Cooperativa de Reciclagem (2×2) | CNAE 38.39-4 | 1302 |
| <img src="previews/residuos/ferro_velho.jpg" width="120" alt="Ferro-Velho (2×2)"> | [`ferro_velho`](models/residuos/ferro_velho.glb) | Ferro-Velho (2×2) | CNAE 38.31-9 | 1324 |
| <img src="previews/residuos/lixao.jpg" width="120" alt="Lixão (2×2)"> | [`lixao`](models/residuos/lixao.glb) | Lixão (2×2) | CNAE 38.21-1 · conservação: precário | 1496 |
| <img src="previews/residuos/patio_compostagem.jpg" width="120" alt="Pátio de Compostagem (2×2)"> | [`patio_compostagem`](models/residuos/patio_compostagem.glb) | Pátio de Compostagem (2×2) | CNAE 38.39-4 | 1158 |
| <img src="previews/residuos/ponto_coleta.jpg" width="120" alt="Ponto de Coleta Reciclável / PEV (1×1)"> | [`ponto_coleta`](models/residuos/ponto_coleta.glb) | Ponto de Coleta Reciclável / PEV (1×1) | CNAE 38.11-4 | 832 |

### Parques · Parks (5)

![Modelos 3D low poly: Parques](previews/parques.jpg)

| | Modelo | Descrição | Dados | Tris |
|---|---|---|---|---:|
| <img src="previews/parques/ecoparque.jpg" width="120" alt="Ecoparque (3×3)"> | [`ecoparque`](models/parques/ecoparque.glb) | Ecoparque (3×3) |  | 1480 |
| <img src="previews/parques/parede_verde.jpg" width="120" alt="Parede Verde (1×1)"> | [`parede_verde`](models/parques/parede_verde.glb) | Parede Verde (1×1) |  | 876 |
| <img src="previews/parques/parque.jpg" width="120" alt="Parque Turístico (4×4)"> | [`parque`](models/parques/parque.glb) | Parque Turístico (4×4) |  | 1484 |
| <img src="previews/parques/parque_linear.jpg" width="120" alt="Parque Linear (3×3)"> | [`parque_linear`](models/parques/parque_linear.glb) | Parque Linear (3×3) |  | 900 |
| <img src="previews/parques/telhado_verde.jpg" width="120" alt="Teto Verde (2×2)"> | [`telhado_verde`](models/parques/telhado_verde.glb) | Teto Verde (2×2) |  | 1332 |

### Ruas (peças modulares 2 × 2) · Roads (modular 2 × 2 tiles) (21)

![Modelos 3D low poly: Ruas (peças modulares 2 × 2)](previews/ruas.jpg)

| | Modelo | Descrição | Dados | Tris |
|---|---|---|---|---:|
| <img src="previews/ruas/asfalto_cruzamento.jpg" width="120" alt="Cruzamento de asfalto (tile 2×2)"> | [`asfalto_cruzamento`](models/ruas/asfalto_cruzamento.glb) | Cruzamento de asfalto (tile 2×2) |  | 492 |
| <img src="previews/ruas/asfalto_curva.jpg" width="120" alt="Rua de asfalto em curva (tile 2×2)"> | [`asfalto_curva`](models/ruas/asfalto_curva.glb) | Rua de asfalto em curva (tile 2×2) |  | 548 |
| <img src="previews/ruas/asfalto_faixa_pedestre.jpg" width="120" alt="Rua de asfalto reta com faixa de pedestres (tile 2×2)"> | [`asfalto_faixa_pedestre`](models/ruas/asfalto_faixa_pedestre.glb) | Rua de asfalto reta com faixa de pedestres (tile 2×2) |  | 228 |
| <img src="previews/ruas/asfalto_ponta.jpg" width="120" alt="Fim de rua com balão de retorno (tile 2×2)"> | [`asfalto_ponta`](models/ruas/asfalto_ponta.glb) | Fim de rua com balão de retorno (tile 2×2) |  | 524 |
| <img src="previews/ruas/asfalto_reta.jpg" width="120" alt="Rua de asfalto reta (tile 2×2)"> | [`asfalto_reta`](models/ruas/asfalto_reta.glb) | Rua de asfalto reta (tile 2×2) |  | 132 |
| <img src="previews/ruas/asfalto_t.jpg" width="120" alt="Entroncamento em T de asfalto (tile 2×2)"> | [`asfalto_t`](models/ruas/asfalto_t.glb) | Entroncamento em T de asfalto (tile 2×2) |  | 264 |
| <img src="previews/ruas/avenida_canteiro.jpg" width="120" alt="Avenida com canteiro central (tile 2×2)"> | [`avenida_canteiro`](models/ruas/avenida_canteiro.glb) | Avenida com canteiro central (tile 2×2) |  | 320 |
| <img src="previews/ruas/calcada.jpg" width="120" alt="Calçada (tile 2×2)"> | [`calcada`](models/ruas/calcada.glb) | Calçada (tile 2×2) |  | 108 |
| <img src="previews/ruas/ciclovia.jpg" width="120" alt="Rua com ciclovia (tile 2×2)"> | [`ciclovia`](models/ruas/ciclovia.glb) | Rua com ciclovia (tile 2×2) |  | 500 |
| <img src="previews/ruas/estacionamento.jpg" width="120" alt="Estacionamento (tile 2×2)"> | [`estacionamento`](models/ruas/estacionamento.glb) | Estacionamento (tile 2×2) |  | 320 |
| <img src="previews/ruas/passagem_nivel.jpg" width="120" alt="Passagem de nível (tile 2×2)"> | [`passagem_nivel`](models/ruas/passagem_nivel.glb) | Passagem de nível (tile 2×2) |  | 936 |
| <img src="previews/ruas/ponte.jpg" width="120" alt="Ponte de concreto (tile 2×2, substitui um tile de água)"> | [`ponte`](models/ruas/ponte.glb) | Ponte de concreto (tile 2×2, substitui um tile de água) |  | 428 |
| <img src="previews/ruas/ponte_terra.jpg" width="120" alt="Ponte de madeira (tile 2×2, substitui um tile de água)"> | [`ponte_terra`](models/ruas/ponte_terra.glb) | Ponte de madeira (tile 2×2, substitui um tile de água) |  | 824 |
| <img src="previews/ruas/praca.jpg" width="120" alt="Praça (tile 2×2)"> | [`praca`](models/ruas/praca.glb) | Praça (tile 2×2) |  | 496 |
| <img src="previews/ruas/praca_pedagio.jpg" width="120" alt="Praça de pedágio (tile 2×2)"> | [`praca_pedagio`](models/ruas/praca_pedagio.glb) | Praça de pedágio (tile 2×2) | CNAE 52.21-4 | 924 |
| <img src="previews/ruas/rotatoria.jpg" width="120" alt="Rotatória (tile 2×2)"> | [`rotatoria`](models/ruas/rotatoria.glb) | Rotatória (tile 2×2) |  | 1048 |
| <img src="previews/ruas/terra_curva.jpg" width="120" alt="Estrada de terra em curva (tile 2×2)"> | [`terra_curva`](models/ruas/terra_curva.glb) | Estrada de terra em curva (tile 2×2) |  | 484 |
| <img src="previews/ruas/terra_reta.jpg" width="120" alt="Estrada de terra reta (tile 2×2)"> | [`terra_reta`](models/ruas/terra_reta.glb) | Estrada de terra reta (tile 2×2) |  | 160 |
| <img src="previews/ruas/transicao_asfalto_terra.jpg" width="120" alt="Transição de asfalto para terra (tile 2×2)"> | [`transicao_asfalto_terra`](models/ruas/transicao_asfalto_terra.glb) | Transição de asfalto para terra (tile 2×2) |  | 524 |
| <img src="previews/ruas/trilho_curva.jpg" width="120" alt="Trilho de trem em curva (tile 2×2)"> | [`trilho_curva`](models/ruas/trilho_curva.glb) | Trilho de trem em curva (tile 2×2) |  | 596 |
| <img src="previews/ruas/trilho_reta.jpg" width="120" alt="Trilho de trem reto (tile 2×2)"> | [`trilho_reta`](models/ruas/trilho_reta.glb) | Trilho de trem reto (tile 2×2) |  | 316 |

### Terreno (peças modulares 2 × 2) · Terrain (modular 2 × 2 tiles) (9)

![Modelos 3D low poly: Terreno (peças modulares 2 × 2)](previews/terreno.jpg)

| | Modelo | Descrição | Dados | Tris |
|---|---|---|---|---:|
| <img src="previews/terreno/agua.jpg" width="120" alt="Água (tile 2×2)"> | [`agua`](models/terreno/agua.glb) | Água (tile 2×2) |  | 48 |
| <img src="previews/terreno/areia.jpg" width="120" alt="Terreno de areia (tile 2×2)"> | [`areia`](models/terreno/areia.glb) | Terreno de areia (tile 2×2) |  | 90 |
| <img src="previews/terreno/arvores_mata.jpg" width="120" alt="Mata (tile 2×2)"> | [`arvores_mata`](models/terreno/arvores_mata.glb) | Mata (tile 2×2) |  | 208 |
| <img src="previews/terreno/grama.jpg" width="120" alt="Terreno de grama (tile 2×2)"> | [`grama`](models/terreno/grama.glb) | Terreno de grama (tile 2×2) |  | 24 |
| <img src="previews/terreno/margem_canto.jpg" width="120" alt="Margem em canto (tile 2×2)"> | [`margem_canto`](models/terreno/margem_canto.glb) | Margem em canto (tile 2×2) |  | 320 |
| <img src="previews/terreno/margem_reta.jpg" width="120" alt="Margem reta de rio (tile 2×2)"> | [`margem_reta`](models/terreno/margem_reta.glb) | Margem reta de rio (tile 2×2) |  | 148 |
| <img src="previews/terreno/morro.jpg" width="120" alt="Morro (tile 2×2)"> | [`morro`](models/terreno/morro.glb) | Morro (tile 2×2) |  | 108 |
| <img src="previews/terreno/rampa.jpg" width="120" alt="Rampa de terreno (tile 2×2)"> | [`rampa`](models/terreno/rampa.glb) | Rampa de terreno (tile 2×2) |  | 56 |
| <img src="previews/terreno/terra.jpg" width="120" alt="Terreno de terra batida (tile 2×2)"> | [`terra`](models/terreno/terra.glb) | Terreno de terra batida (tile 2×2) |  | 144 |

### Anexos de lote · Lot extras (6)

![Modelos 3D low poly: Anexos de lote](previews/anexos.jpg)

| | Modelo | Descrição | Dados | Tris |
|---|---|---|---|---:|
| <img src="previews/anexos/garagem_economica.jpg" width="120" alt="Garagem econômica"> | [`garagem_economica`](models/anexos/garagem_economica.glb) | Garagem econômica | padrão econômico | 420 |
| <img src="previews/anexos/piscina_grande.jpg" width="120" alt="Piscina grande"> | [`piscina_grande`](models/anexos/piscina_grande.glb) | Piscina grande | padrão alto | 1116 |
| <img src="previews/anexos/piscina_media.jpg" width="120" alt="Piscina média"> | [`piscina_media`](models/anexos/piscina_media.glb) | Piscina média | padrão médio-alto | 764 |
| <img src="previews/anexos/piscina_pequena.jpg" width="120" alt="Piscina pequena"> | [`piscina_pequena`](models/anexos/piscina_pequena.glb) | Piscina pequena | padrão médio | 480 |
| <img src="previews/anexos/quiosque_churrasqueira.jpg" width="120" alt="Quiosque com churrasqueira"> | [`quiosque_churrasqueira`](models/anexos/quiosque_churrasqueira.glb) | Quiosque com churrasqueira | padrão médio | 796 |
| <img src="previews/anexos/telheiro_madeira.jpg" width="120" alt="Telheiro de madeira"> | [`telheiro_madeira`](models/anexos/telheiro_madeira.glb) | Telheiro de madeira | padrão simples | 672 |

### Veículos · Vehicles (10)

![Modelos 3D low poly: Veículos](previews/veiculos.jpg)

| | Modelo | Descrição | Dados | Tris |
|---|---|---|---|---:|
| <img src="previews/veiculos/ambulancia.jpg" width="120" alt="Ambulância (furgão)"> | [`ambulancia`](models/veiculos/ambulancia.glb) | Ambulância (furgão) |  | 624 |
| <img src="previews/veiculos/bicicleta.jpg" width="120" alt="Bicicleta solta"> | [`bicicleta`](models/veiculos/bicicleta.glb) | Bicicleta solta |  | 332 |
| <img src="previews/veiculos/caminhao.jpg" width="120" alt="Caminhão baú"> | [`caminhao`](models/veiculos/caminhao.glb) | Caminhão baú |  | 676 |
| <img src="previews/veiculos/caminhao_bombeiros.jpg" width="120" alt="Caminhão de bombeiros"> | [`caminhao_bombeiros`](models/veiculos/caminhao_bombeiros.glb) | Caminhão de bombeiros |  | 1028 |
| <img src="previews/veiculos/caminhao_lixo.jpg" width="120" alt="Caminhão de lixo (coletor compactador)"> | [`caminhao_lixo`](models/veiculos/caminhao_lixo.glb) | Caminhão de lixo (coletor compactador) |  | 616 |
| <img src="previews/veiculos/caminhao_pipa.jpg" width="120" alt="Caminhão-pipa"> | [`caminhao_pipa`](models/veiculos/caminhao_pipa.glb) | Caminhão-pipa |  | 856 |
| <img src="previews/veiculos/carro.jpg" width="120" alt="Carro hatch vermelho"> | [`carro`](models/veiculos/carro.glb) | Carro hatch vermelho |  | 464 |
| <img src="previews/veiculos/carro_eletrico.jpg" width="120" alt="Carro elétrico"> | [`carro_eletrico`](models/veiculos/carro_eletrico.glb) | Carro elétrico |  | 488 |
| <img src="previews/veiculos/onibus.jpg" width="120" alt="Ônibus urbano"> | [`onibus`](models/veiculos/onibus.glb) | Ônibus urbano |  | 616 |
| <img src="previews/veiculos/taxi.jpg" width="120" alt="Táxi"> | [`taxi`](models/veiculos/taxi.glb) | Táxi |  | 520 |

### Mobiliário urbano · Street furniture (21)

![Modelos 3D low poly: Mobiliário urbano](previews/mobiliario.jpg)

| | Modelo | Descrição | Dados | Tris |
|---|---|---|---|---:|
| <img src="previews/mobiliario/banco_praca.jpg" width="120" alt="Banco de praça"> | [`banco_praca`](models/mobiliario/banco_praca.glb) | Banco de praça |  | 420 |
| <img src="previews/mobiliario/barril_chuva.jpg" width="120" alt="Barril de captação de chuva"> | [`barril_chuva`](models/mobiliario/barril_chuva.glb) | Barril de captação de chuva |  | 672 |
| <img src="previews/mobiliario/bebedouro.jpg" width="120" alt="Bebedouro público"> | [`bebedouro`](models/mobiliario/bebedouro.glb) | Bebedouro público |  | 472 |
| <img src="previews/mobiliario/bicicletario.jpg" width="120" alt="Bicicletário"> | [`bicicletario`](models/mobiliario/bicicletario.glb) | Bicicletário |  | 476 |
| <img src="previews/mobiliario/cerca_madeira.jpg" width="120" alt="Cerca de madeira (trecho de 2 unidades ao longo de X)"> | [`cerca_madeira`](models/mobiliario/cerca_madeira.glb) | Cerca de madeira (trecho de 2 unidades ao longo de X) |  | 348 |
| <img src="previews/mobiliario/cisterna.jpg" width="120" alt="Cisterna de placas (semiárido)"> | [`cisterna`](models/mobiliario/cisterna.glb) | Cisterna de placas (semiárido) |  | 600 |
| <img src="previews/mobiliario/hidrante.jpg" width="120" alt="Hidrante de rua"> | [`hidrante`](models/mobiliario/hidrante.glb) | Hidrante de rua |  | 422 |
| <img src="previews/mobiliario/lixeira.jpg" width="120" alt="Lixeira comum de calçada (papeleira)"> | [`lixeira`](models/mobiliario/lixeira.glb) | Lixeira comum de calçada (papeleira) |  | 284 |
| <img src="previews/mobiliario/lixeira_seletiva.jpg" width="120" alt="Lixeira seletiva de rua"> | [`lixeira_seletiva`](models/mobiliario/lixeira_seletiva.glb) | Lixeira seletiva de rua |  | 936 |
| <img src="previews/mobiliario/orelhao.jpg" width="120" alt="Orelhão (telefone público brasileiro)"> | [`orelhao`](models/mobiliario/orelhao.glb) | Orelhão (telefone público brasileiro) |  | 276 |
| <img src="previews/mobiliario/parquinho.jpg" width="120" alt="Parquinho"> | [`parquinho`](models/mobiliario/parquinho.glb) | Parquinho |  | 596 |
| <img src="previews/mobiliario/placa_educativa.jpg" width="120" alt="Placa educativa de beira de rio"> | [`placa_educativa`](models/mobiliario/placa_educativa.glb) | Placa educativa de beira de rio |  | 274 |
| <img src="previews/mobiliario/placa_pare.jpg" width="120" alt="Placa de parada obrigatória"> | [`placa_pare`](models/mobiliario/placa_pare.glb) | Placa de parada obrigatória |  | 136 |
| <img src="previews/mobiliario/ponto_onibus.jpg" width="120" alt="Ponto de ônibus com telhado verde"> | [`ponto_onibus`](models/mobiliario/ponto_onibus.glb) | Ponto de ônibus com telhado verde |  | 480 |
| <img src="previews/mobiliario/poste_energia.jpg" width="120" alt="Poste de energia"> | [`poste_energia`](models/mobiliario/poste_energia.glb) | Poste de energia |  | 368 |
| <img src="previews/mobiliario/poste_luz.jpg" width="120" alt="Poste de iluminação comum"> | [`poste_luz`](models/mobiliario/poste_luz.glb) | Poste de iluminação comum |  | 236 |
| <img src="previews/mobiliario/poste_solar.jpg" width="120" alt="Poste solar"> | [`poste_solar`](models/mobiliario/poste_solar.glb) | Poste solar |  | 320 |
| <img src="previews/mobiliario/quiosque.jpg" width="120" alt="Quiosque de praça"> | [`quiosque`](models/mobiliario/quiosque.glb) | Quiosque de praça |  | 462 |
| <img src="previews/mobiliario/semaforo.jpg" width="120" alt="Semáforo veicular de esquina"> | [`semaforo`](models/mobiliario/semaforo.glb) | Semáforo veicular de esquina |  | 480 |
| <img src="previews/mobiliario/semaforo_pedestre.jpg" width="120" alt="Semáforo de pedestre"> | [`semaforo_pedestre`](models/mobiliario/semaforo_pedestre.glb) | Semáforo de pedestre |  | 212 |
| <img src="previews/mobiliario/vaso_planta.jpg" width="120" alt="Floreira de concreto de calçada"> | [`vaso_planta`](models/mobiliario/vaso_planta.glb) | Floreira de concreto de calçada |  | 328 |

### Vegetação · Vegetation (7)

![Modelos 3D low poly: Vegetação](previews/vegetacao.jpg)

| | Modelo | Descrição | Dados | Tris |
|---|---|---|---|---:|
| <img src="previews/vegetacao/araucaria.jpg" width="120" alt="Araucária (pinheiro-do-paraná)"> | [`araucaria`](models/vegetacao/araucaria.glb) | Araucária (pinheiro-do-paraná) |  | 548 |
| <img src="previews/vegetacao/arbustos.jpg" width="120" alt="Conjunto de arbustos para canteiro"> | [`arbustos`](models/vegetacao/arbustos.glb) | Conjunto de arbustos para canteiro |  | 200 |
| <img src="previews/vegetacao/buriti.jpg" width="120" alt="Buriti (palmeira das veredas)"> | [`buriti`](models/vegetacao/buriti.glb) | Buriti (palmeira das veredas) |  | 636 |
| <img src="previews/vegetacao/composteira.jpg" width="120" alt="Composteira de dois módulos de ripas de madeira"> | [`composteira`](models/vegetacao/composteira.glb) | Composteira de dois módulos de ripas de madeira |  | 1332 |
| <img src="previews/vegetacao/horta.jpg" width="120" alt="Canteiro de horta comunitária"> | [`horta`](models/vegetacao/horta.glb) | Canteiro de horta comunitária |  | 494 |
| <img src="previews/vegetacao/ipe_amarelo.jpg" width="120" alt="Ipê-amarelo (árvore nativa)"> | [`ipe_amarelo`](models/vegetacao/ipe_amarelo.glb) | Ipê-amarelo (árvore nativa) |  | 388 |
| <img src="previews/vegetacao/pedras.jpg" width="120" alt="Conjunto de pedras de beira de rio"> | [`pedras`](models/vegetacao/pedras.glb) | Conjunto de pedras de beira de rio |  | 108 |

### Beira-rio · Riverside (6)

![Modelos 3D low poly: Beira-rio](previews/beira_rio.jpg)

| | Modelo | Descrição | Dados | Tris |
|---|---|---|---|---:|
| <img src="previews/beira_rio/barco_pesca.jpg" width="120" alt="Barco de pesca pequeno a motor sobre um pedaço de água"> | [`barco_pesca`](models/beira_rio/barco_pesca.glb) | Barco de pesca pequeno a motor sobre um pedaço de água |  | 412 |
| <img src="previews/beira_rio/boia_rio.jpg" width="120" alt="Boia de monitoramento do rio"> | [`boia_rio`](models/beira_rio/boia_rio.glb) | Boia de monitoramento do rio |  | 364 |
| <img src="previews/beira_rio/canoa.jpg" width="120" alt="Canoa de madeira de pescador num remanso do rio"> | [`canoa`](models/beira_rio/canoa.glb) | Canoa de madeira de pescador num remanso do rio |  | 296 |
| <img src="previews/beira_rio/capivara.jpg" width="120" alt="Capivara estilizada num pedaço de grama da margem"> | [`capivara`](models/beira_rio/capivara.glb) | Capivara estilizada num pedaço de grama da margem |  | 300 |
| <img src="previews/beira_rio/garca.jpg" width="120" alt="Garça-branca em pé numa pedra da beira do rio"> | [`garca`](models/beira_rio/garca.glb) | Garça-branca em pé numa pedra da beira do rio |  | 222 |
| <img src="previews/beira_rio/trapiche.jpg" width="120" alt="Trapiche (píer curto de madeira)"> | [`trapiche`](models/beira_rio/trapiche.glb) | Trapiche (píer curto de madeira) |  | 570 |

<!-- catalogo:fim -->

## Como gerar ou modificar

Cada modelo é um script Python em `src/<categoria>/<id>.py` que usa as peças da biblioteca [`src/lib.py`](src/lib.py)
(caixas, cilindros, canos, telhados, janelas, árvores…) e a paleta de cores única. Precisa do Blender 4.5 LTS.

```bash
blender -b --factory-startup --python src/agua/eta.py                 # um modelo → models/agua/eta.glb
blender -b --factory-startup --python src/gerar_todos.py              # todos (+ models/catalogo.json)
blender -b --factory-startup --python src/gerar_todos.py -- ruas      # só uma categoria
blender -b --factory-startup --python src/vitrine.py -- tudo --cada   # imagens em previews/
blender -b --factory-startup --python src/cena_cidade.py              # previews/capa.jpg (bairro de exemplo)
py -3 tools/atualizar_readme.py                                       # refaz o catálogo acima
```

Para criar um modelo novo: copie um script parecido, monte a peça com a **frente para -Y do Blender** (o
`exportar` gira 180° para a frente ficar em -Z no glTF), use só cores de `PALETA` e acrescente o nome em
inglês em [`tools/nomes_en.json`](tools/nomes_en.json) e a CNAE, o padrão e a conservação em
[`tools/metadados.json`](tools/metadados.json).

## Perguntas frequentes

**Posso usar os modelos num jogo comercial?**
Pode. Tudo está em domínio público (CC0 1.0): uso comercial, modificação e redistribuição liberados, sem pedir
autorização e sem pagar nada.

**Preciso dar crédito?**
Não. A atribuição é opcional. Se quiser citar, os dados estão em [CITATION.cff](CITATION.cff).

**Em que formato estão os modelos?**
glTF binário (`.glb`), com Y para cima, frente para -Z e um material PBR por cor (só cor base, sem texturas
nem UV).

**Funciona no Godot, no Unity, no Unreal e no three.js?**
Funciona. O `.glb` abre direto no Godot 4, no three.js (`GLTFLoader`), no Babylon.js, no Blender e no Unreal 5
(Interchange). No Unity, use o pacote glTFast.

**Qual é a escala?**
1 lote = 2 × 2 unidades. Os prédios ocupam N × N lotes, e as peças de rua e de terreno têm exatamente 2 × 2
para encaixar numa grade.

**Os modelos são leves para celular e web?**
São. Cada modelo tem no máximo 1.500 triângulos e 150 KB, sem texturas. Juntando os materiais em cor de
vértice, um bairro inteiro cabe em poucas chamadas de desenho.

**O que são os campos CNAE, setor, padrão e conservação?**
A CNAE é a Classificação Nacional de Atividades Econômicas do IBGE (versão 2.0); cada construção traz a classe
da atividade que abriga, e o setor (primário, secundário, terciário) sai dela. O padrão construtivo (econômico,
simples, médio, médio-alto, alto) segue a tipologia usada nos cadastros imobiliários das prefeituras, e a
conservação marca as versões desgastada e precária. Casas, ruas e objetos não têm CNAE.

**Posso pedir ou criar um modelo novo?**
Pode. Cada modelo é um script Python curto no Blender (veja [Como gerar ou modificar](#como-gerar-ou-modificar)).
Para pedir um modelo, abra uma issue.

## Origem e créditos

O kit nasceu dos modelos próprios do jogo educativo [Guardião da Água](https://github.com/kayquer/guardiao_da_agua_js),
produto da pesquisa de mestrado de Cláudia Dias Roxinol (Unesp, Presidente Prudente), desenvolvido com Kayque
Rotondo. Os modelos e scripts foram feitos com o Blender e com o Claude (Anthropic) como assistente. Nenhum modelo
de terceiros faz parte deste repositório.
