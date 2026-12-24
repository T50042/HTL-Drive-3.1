# Low Poly City Kit: 207 free CC0 low poly 3D models for city builders

🇬🇧 English · 🇧🇷 [Português](README.pt-BR.md) · 🇪🇸 [Español](README.es.md)

![Low poly neighborhood built with the Low Poly City Kit: houses, modular roads, trees and vehicles](previews/capa.jpg)

https://github.com/user-attachments/assets/9e1bd911-9ffb-4aa4-b0b1-4a5edbcdbd48

▶️ **[Watch the video on YouTube](https://www.youtube.com/watch?v=o9hur_gAZ-k)** · **[Download on itch.io](https://kkyqr.itch.io/low-poly-city-kit)** (free, optional donation)

> **Short answer:** the Low Poly City Kit (*Kit Cidade Low Poly*) is a **free, public domain (CC0 1.0)** pack of
> **207 low poly 3D models in glTF/GLB** for building cities in games and visualizations: houses, shops, public
> services, leisure and sports, transport (bus and train stations, airport, railway tiles), industry and
> construction sites, farming and extraction, water and sanitation, renewable energy, waste and recycling, parks,
> modular road and terrain tiles (2 × 2), lot extras (garages, pools, barbecue kiosks), vehicles, street furniture,
> Brazilian native trees (yellow ipê, araucaria, buriti palm) and riverside props. Houses come in five building
> standards (economy to high-end) and some in worn and run-down versions; every building carries its CNAE
> economic activity code and sector. Flat colors, no textures, at most 1,500 triangles per model. Works in Godot, Unity, Unreal, three.js,
> Babylon.js and Blender. Commercial use is allowed and attribution is optional.

Free **low poly 3D models** for building cities: houses, commercial buildings, public services, leisure and
sports, transport, industry, farming, water and sanitation, energy, waste, parks, modular roads, railways and
terrain, lot extras, vehicles, street furniture, Brazilian native vegetation and riverside props. Everything is **binary glTF (`.glb`)** with flat colors and no textures, ready for
Godot, Unity, Unreal Engine, Babylon.js, three.js, Blender and more. Great for **city builders, tycoon and
simulation games, educational games, isometric game prototypes, game jams and architectural mockups**.

**Public domain ([CC0 1.0](LICENSE)).** Use it however you like, in personal, educational or commercial
projects; modify and redistribute it. Attribution is optional (see [CITATION.cff](CITATION.cff)). No warranty.

**Contents:** [How to use](#how-to-use) · [Catalog](#catalog) · [Build or modify](#build-or-modify-the-models) ·
[FAQ](#faq) · [Origin and credits](#origin-and-credits)

> File and folder names are in Portuguese (for example `residencial/casa_simples.glb` = small house). The catalog
> below lists every file with its English name.

## How to use

- Download the repository (**Code → Download ZIP**) or just the `.glb` files you need from [`models/`](models).
- **Scale and grid:** 1 lot = 2 × 2 units. Buildings take N × N lots; road and terrain pieces are exactly
  2 × 2 tiles that snap side by side; vehicles, props and street furniture use a "toy" scale that matches the lots.
- **Orientation:** Y up, model front facing **-Z** (glTF convention).
- **Materials:** one material per color (PBR, base color only, roughness 0.85). To batch everything into a
  single draw call, convert material colors into vertex colors in your engine.
- **Animatable parts:** objects named `pas_N` (rotors, spin around the hub axis) and `gira_N` (spin upright)
  are kept separate from the body, with the pivot in place.
  Some importers add a suffix such as `.001` to these names, so match them by prefix.
- **Budget:** at most 1,500 triangles and 150 KB per model.
- **Building data:** [`models/catalogo.json`](models/catalogo.json) lists every model with its triangles, size,
  description and, for buildings, `cnae` (the activity class in Brazil's CNAE 2.0 economic classification, e.g.
  `47.31-8` for the gas station), `setor` (economic sector derived from the CNAE: `primario`, `secundario` or
  `terciario`), `padrao` (building standard: `economico`, `simples`, `medio`, `medio_alto`, `alto`) and
  `conservacao` (`regular` = worn, `precario` = run-down). Use them to drive jobs, taxes, land value or decay in
  simulation games.
- **Variants:** `_regular` and `_precario` files are worn and run-down versions of the same house; `_b` and `_c`
  are color variants. `industrial/canteiro_obras*` are construction sites for an "under construction" state.

### Modular roads and terrain

Pieces in `ruas/` (roads) and `terreno/` (terrain) cover exactly x, z ∈ [-1, 1] and snap to a 2-unit grid,
rotating in 90° steps around Y. Measurements in glTF space (Y up):

| Element | Measurement |
|---|---|
| Terrain block | y -0.3 to 0 (grass top at 0); road tiles already include the block below and **replace** the terrain tile |
| Asphalt | 1.3 wide, centered (\|x\| ≤ 0.65), top at y 0.04, dashed yellow center line |
| Curb and sidewalk | curb top at 0.075; sidewalk from \|x\| 0.65 to 1.0, top at 0.07 |
| Dirt road | same width as asphalt, top at y 0.02, no sidewalk |
| Water | surface at y -0.12; sand bank step at y -0.06 |
| Hill | top at y 0.6; `rampa` (ramp) rises from 0 (-Z edge) to 0.6 (+Z edge) |
| Railway track | ballast \|x\| ≤ 0.40 (y 0 to 0.02) and \|x\| ≤ 0.30 (to 0.04); sleepers 0.56 × 0.07 every 0.2 (first one 0.1 from the edge), top at 0.065; two rails centered at \|x\| = 0.17 (gauge 0.34), 0.035 wide, top at y 0.10 — identical in every rail piece |
| Bike lane | red lane at sidewalk height (0.07) from x -0.93 to -0.69 behind the curb, grass strip from -1.0 to -0.93 |
| Median | \|x\| ≤ 0.10, curb top at 0.08, grass top at 0.085; lanes 0.55 wide on each side |

Connections without rotation: `asfalto_reta`, `asfalto_faixa_pedestre`, `terra_reta` and `ponte` connect -Z and
+Z; `asfalto_curva` and `terra_curva` connect -Z and -X; `asfalto_t` connects -Z, +Z and -X; `asfalto_ponta`
only -Z; `estacionamento` (parking lot) opens to -Z; `margem_reta` (riverbank) has water on the -Z half;
`margem_canto` has water in a quarter circle at the (+X, -Z) corner. See a sample neighborhood in
[`src/cena_cidade.py`](src/cena_cidade.py).

More pieces: `rotatoria` (roundabout) connects all four edges (asphalt cross like `asfalto_cruzamento`, ring
around a 0.4-radius grass island, corner sidewalks unchanged); `avenida_canteiro` (avenue with median),
`ciclovia` (bike lane), `praca_pedagio` (toll plaza) and `ponte_terra` (wooden bridge) connect -Z and +Z with the
same edge profile as `asfalto_reta` (the wooden bridge matches `terra_reta` instead: deck \|x\| ≤ 0.72, top at
y 0.02, water like `agua`); the median runs edge to edge, so chained `avenida_canteiro` tiles give a continuous
median and next to an `asfalto_reta` it simply ends at the edge; the bike lane also ends at the edges (chain
`ciclovia` tiles for a longer one). `transicao_asfalto_terra` has asphalt with sidewalks at -Z and a dirt road at
+Z (the asphalt ends in a ragged edge around z 0, sidewalks end at z -0.4). Railway: `trilho_reta` connects -Z
and +Z; `trilho_curva` connects -Z and -X (radius 1 around the (-X, -Z) corner, like `asfalto_curva`);
`passagem_nivel` (level crossing) is a straight track along Z crossed by an asphalt road along X, so it connects
track at -Z/+Z and road at -X/+X (the crossing panel between the rails tops at y 0.094). In the `transporte/`
category, `estacao_trem` (train station, 2×2 lots = 4 × 4 units) has its own track with the same profile along Z
at x = +1, from z -2 to +2: place it like any 2×2 building (center on a tile corner) and its track lines up with
the `trilho_reta` tiles of the +X column, connecting at z = ±2 (platform top at y 0.16).

`residencial/casa_encosta` (hillside house with an open basement) is also a 2 × 2 tile: it has the same ground
profile as `rampa` and replaces it.

## Catalog

<!-- catalogo:inicio -->
**207 models** in 18 categories.

### Residential · Residencial (27)

![Low poly residential 3D models](previews/residencial.jpg)

| | Model | Description | Data | Tris |
|---|---|---|---|---:|
| <img src="previews/residencial/casa_alto_padrao.jpg" width="120" alt="Luxury house with pool (2×2)"> | [`casa_alto_padrao`](models/residencial/casa_alto_padrao.glb) | Luxury house with pool (2×2) | high-end standard | 1402 |
| <img src="previews/residencial/casa_economica.jpg" width="120" alt="Low-income house (1×1)"> | [`casa_economica`](models/residencial/casa_economica.glb) | Low-income house (1×1) | economy standard | 888 |
| <img src="previews/residencial/casa_encosta.jpg" width="120" alt="Hillside house with open basement (2×2 tile)"> | [`casa_encosta`](models/residencial/casa_encosta.glb) | Hillside house with open basement (2×2 tile) | basic standard | 968 |
| <img src="previews/residencial/casa_madeira_sul.jpg" width="120" alt="Southern Brazil wooden house (1×1)"> | [`casa_madeira_sul`](models/residencial/casa_madeira_sul.glb) | Southern Brazil wooden house (1×1) | basic standard | 1404 |
| <img src="previews/residencial/casa_media.jpg" width="120" alt="Mid-range house (1×1)"> | [`casa_media`](models/residencial/casa_media.glb) | Mid-range house (1×1) | mid-range standard | 1088 |
| <img src="previews/residencial/casa_medio_alta.jpg" width="120" alt="Upper-middle house (1×1)"> | [`casa_medio_alta`](models/residencial/casa_medio_alta.glb) | Upper-middle house (1×1) | upper-mid standard | 1112 |
| <img src="previews/residencial/casa_simples.jpg" width="120" alt="Small house (1×1)"> | [`casa_simples`](models/residencial/casa_simples.glb) | Small house (1×1) | basic standard | 584 |
| <img src="previews/residencial/casa_simples_b.jpg" width="120" alt="Small house, light blue (1×1)"> | [`casa_simples_b`](models/residencial/casa_simples_b.glb) | Small house, light blue (1×1) | basic standard | 584 |
| <img src="previews/residencial/casa_simples_c.jpg" width="120" alt="Small house, peach (1×1)"> | [`casa_simples_c`](models/residencial/casa_simples_c.glb) | Small house, peach (1×1) | basic standard | 584 |
| <img src="previews/residencial/casa_simples_precario.jpg" width="120" alt="Small house, abandoned (1×1)"> | [`casa_simples_precario`](models/residencial/casa_simples_precario.glb) | Small house, abandoned (1×1) | basic standard · condition: run-down | 1048 |
| <img src="previews/residencial/casa_simples_regular.jpg" width="120" alt="Small house, worn (1×1)"> | [`casa_simples_regular`](models/residencial/casa_simples_regular.glb) | Small house, worn (1×1) | basic standard · condition: worn | 646 |
| <img src="previews/residencial/casa_sobrado.jpg" width="120" alt="Two-story house (1×1)"> | [`casa_sobrado`](models/residencial/casa_sobrado.glb) | Two-story house (1×1) | upper-mid standard | 1332 |
| <img src="previews/residencial/casa_sotao.jpg" width="120" alt="House with attic and dormer (1×1)"> | [`casa_sotao`](models/residencial/casa_sotao.glb) | House with attic and dormer (1×1) | mid-range standard | 1362 |
| <img src="previews/residencial/casa_terraco.jpg" width="120" alt="House with rooftop terrace (1×1)"> | [`casa_terraco`](models/residencial/casa_terraco.glb) | House with rooftop terrace (1×1) | mid-range standard | 1376 |
| <img src="previews/residencial/casas_comunidade.jpg" width="120" alt="Self-built community houses (1×1)"> | [`casas_comunidade`](models/residencial/casas_comunidade.glb) | Self-built community houses (1×1) | economy standard | 1264 |
| <img src="previews/residencial/casas_geminadas.jpg" width="120" alt="Semi-detached houses (1×1)"> | [`casas_geminadas`](models/residencial/casas_geminadas.glb) | Semi-detached houses (1×1) | basic standard | 588 |
| <img src="previews/residencial/casas_geminadas_b.jpg" width="120" alt="Semi-detached houses, green and blue (1×1)"> | [`casas_geminadas_b`](models/residencial/casas_geminadas_b.glb) | Semi-detached houses, green and blue (1×1) | basic standard | 588 |
| <img src="previews/residencial/casas_geminadas_precario.jpg" width="120" alt="Semi-detached houses, abandoned (1×1)"> | [`casas_geminadas_precario`](models/residencial/casas_geminadas_precario.glb) | Semi-detached houses, abandoned (1×1) | basic standard · condition: run-down | 1094 |
| <img src="previews/residencial/casas_geminadas_regular.jpg" width="120" alt="Semi-detached houses, worn (1×1)"> | [`casas_geminadas_regular`](models/residencial/casas_geminadas_regular.glb) | Semi-detached houses, worn (1×1) | basic standard · condition: worn | 674 |
| <img src="previews/residencial/condominio_guarita.jpg" width="120" alt="Gated condominium tower (2×2)"> | [`condominio_guarita`](models/residencial/condominio_guarita.glb) | Gated condominium tower (2×2) | upper-mid standard | 1430 |
| <img src="previews/residencial/conjunto_habitacional.jpg" width="120" alt="Social housing blocks (2×2)"> | [`conjunto_habitacional`](models/residencial/conjunto_habitacional.glb) | Social housing blocks (2×2) | economy standard | 1324 |
| <img src="previews/residencial/palafitas.jpg" width="120" alt="Stilt houses over water (1×1)"> | [`palafitas`](models/residencial/palafitas.glb) | Stilt houses over water (1×1) | economy standard | 1378 |
| <img src="previews/residencial/predio_alto.jpg" width="120" alt="Residential high-rise (1×1)"> | [`predio_alto`](models/residencial/predio_alto.glb) | Residential high-rise (1×1) | mid-range standard | 1240 |
| <img src="previews/residencial/predio_apartamentos.jpg" width="120" alt="Apartment building (1×1)"> | [`predio_apartamentos`](models/residencial/predio_apartamentos.glb) | Apartment building (1×1) | mid-range standard | 1208 |
| <img src="previews/residencial/predio_apartamentos_precario.jpg" width="120" alt="Apartment building, abandoned (1×1)"> | [`predio_apartamentos_precario`](models/residencial/predio_apartamentos_precario.glb) | Apartment building, abandoned (1×1) | mid-range standard · condition: run-down | 1454 |
| <img src="previews/residencial/predio_apartamentos_regular.jpg" width="120" alt="Apartment building, worn (1×1)"> | [`predio_apartamentos_regular`](models/residencial/predio_apartamentos_regular.glb) | Apartment building, worn (1×1) | mid-range standard · condition: worn | 1276 |
| <img src="previews/residencial/predio_economico.jpg" width="120" alt="Low-income walk-up apartment building (1×1)"> | [`predio_economico`](models/residencial/predio_economico.glb) | Low-income walk-up apartment building (1×1) | economy standard | 1248 |

### Commercial · Comércio (13)

![Low poly commercial 3D models](previews/comercial.jpg)

| | Model | Description | Data | Tris |
|---|---|---|---|---:|
| <img src="previews/comercial/banco.jpg" width="120" alt="Bank branch (1×1)"> | [`banco`](models/comercial/banco.glb) | Bank branch (1×1) | CNAE 64.22-1 | 662 |
| <img src="previews/comercial/escritorio.jpg" width="120" alt="Office tower (1×1)"> | [`escritorio`](models/comercial/escritorio.glb) | Office tower (1×1) | CNAE 70.10-7 | 840 |
| <img src="previews/comercial/feira_livre.jpg" width="120" alt="Street market (2×2)"> | [`feira_livre`](models/comercial/feira_livre.glb) | Street market (2×2) | CNAE 47.24-5 | 1444 |
| <img src="previews/comercial/galeria_salas.jpg" width="120" alt="Shop and office arcade (1×1)"> | [`galeria_salas`](models/comercial/galeria_salas.glb) | Shop and office arcade (1×1) | mid-range standard | 1176 |
| <img src="previews/comercial/hotel.jpg" width="120" alt="Hotel (1×1)"> | [`hotel`](models/comercial/hotel.glb) | Hotel (1×1) | CNAE 55.10-8 | 962 |
| <img src="previews/comercial/loja_esquina.jpg" width="120" alt="Corner shop (1×1)"> | [`loja_esquina`](models/comercial/loja_esquina.glb) | Corner shop (1×1) | CNAE 47.89-0 | 652 |
| <img src="previews/comercial/loja_simples.jpg" width="120" alt="Simple shop (1×1)"> | [`loja_simples`](models/comercial/loja_simples.glb) | Simple shop (1×1) | basic standard | 1100 |
| <img src="previews/comercial/mercado.jpg" width="120" alt="Neighborhood grocery store (1×1)"> | [`mercado`](models/comercial/mercado.glb) | Neighborhood grocery store (1×1) | CNAE 47.12-1 | 512 |
| <img src="previews/comercial/posto_combustivel.jpg" width="120" alt="Gas station (1×1)"> | [`posto_combustivel`](models/comercial/posto_combustivel.glb) | Gas station (1×1) | CNAE 47.31-8 | 1360 |
| <img src="previews/comercial/posto_recarga.jpg" width="120" alt="Electric car charging station (1×1)"> | [`posto_recarga`](models/comercial/posto_recarga.glb) | Electric car charging station (1×1) | CNAE 47.31-8 | 636 |
| <img src="previews/comercial/predio_misto.jpg" width="120" alt="Mixed-use building (1×1)"> | [`predio_misto`](models/comercial/predio_misto.glb) | Mixed-use building (1×1) | basic standard | 1368 |
| <img src="previews/comercial/restaurante.jpg" width="120" alt="Restaurant (1×1)"> | [`restaurante`](models/comercial/restaurante.glb) | Restaurant (1×1) | CNAE 56.11-2 | 738 |
| <img src="previews/comercial/shopping.jpg" width="120" alt="Shopping mall (2×2)"> | [`shopping`](models/comercial/shopping.glb) | Shopping mall (2×2) | CNAE 68.10-2 | 796 |

### Public services · Serviços públicos (14)

![Low poly public services 3D models](previews/publicos.jpg)

| | Model | Description | Data | Tris |
|---|---|---|---|---:|
| <img src="previews/publicos/biblioteca.jpg" width="120" alt="Public library (1×1)"> | [`biblioteca`](models/publicos/biblioteca.glb) | Public library (1×1) | CNAE 91.01-5 | 812 |
| <img src="previews/publicos/bombeiros.jpg" width="120" alt="Fire station (1×1)"> | [`bombeiros`](models/publicos/bombeiros.glb) | Fire station (1×1) | CNAE 84.24-8 | 670 |
| <img src="previews/publicos/cemiterio.jpg" width="120" alt="Cemetery (2×2)"> | [`cemiterio`](models/publicos/cemiterio.glb) | Cemetery (2×2) | CNAE 96.03-3 | 1446 |
| <img src="previews/publicos/centro_pesquisa.jpg" width="120" alt="Research center with observatory (2×2)"> | [`centro_pesquisa`](models/publicos/centro_pesquisa.glb) | Research center with observatory (2×2) | CNAE 72.10-0 | 1322 |
| <img src="previews/publicos/centro_tecnologia.jpg" width="120" alt="Technology center (1×1)"> | [`centro_tecnologia`](models/publicos/centro_tecnologia.glb) | Technology center (1×1) | CNAE 72.10-0 | 794 |
| <img src="previews/publicos/escola.jpg" width="120" alt="School (2×2)"> | [`escola`](models/publicos/escola.glb) | School (2×2) | CNAE 85.13-9 | 1328 |
| <img src="previews/publicos/hospital.jpg" width="120" alt="Hospital (2×2)"> | [`hospital`](models/publicos/hospital.glb) | Hospital (2×2) | CNAE 86.10-1 | 1224 |
| <img src="previews/publicos/igreja_matriz.jpg" width="120" alt="Main parish church (2×2)"> | [`igreja_matriz`](models/publicos/igreja_matriz.glb) | Main parish church (2×2) | CNAE 94.91-0 | 1200 |
| <img src="previews/publicos/monumento.jpg" width="120" alt="Historic monument (2×2)"> | [`monumento`](models/publicos/monumento.glb) | Historic monument (2×2) | CNAE 91.02-3 | 1154 |
| <img src="previews/publicos/museu.jpg" width="120" alt="Museum (3×3)"> | [`museu`](models/publicos/museu.glb) | Museum (3×3) | CNAE 91.02-3 | 1238 |
| <img src="previews/publicos/policia.jpg" width="120" alt="Police station (1×1)"> | [`policia`](models/publicos/policia.glb) | Police station (1×1) | CNAE 84.24-8 | 772 |
| <img src="previews/publicos/posto_saude.jpg" width="120" alt="Health clinic (1×1)"> | [`posto_saude`](models/publicos/posto_saude.glb) | Health clinic (1×1) | CNAE 86.30-5 | 724 |
| <img src="previews/publicos/prefeitura.jpg" width="120" alt="City hall (2×2)"> | [`prefeitura`](models/publicos/prefeitura.glb) | City hall (2×2) | CNAE 84.11-6 | 1146 |
| <img src="previews/publicos/universidade.jpg" width="120" alt="University (3×3)"> | [`universidade`](models/publicos/universidade.glb) | University (3×3) | CNAE 85.31-7 | 1352 |

### Leisure and sports · Lazer e esporte (5)

![Low poly leisure and sports 3D models](previews/lazer.jpg)

| | Model | Description | Data | Tris |
|---|---|---|---|---:|
| <img src="previews/lazer/camping.jpg" width="120" alt="Campground (2×2)"> | [`camping`](models/lazer/camping.glb) | Campground (2×2) | CNAE 55.90-6 | 1148 |
| <img src="previews/lazer/campo_varzea.jpg" width="120" alt="Amateur football field (2×2)"> | [`campo_varzea`](models/lazer/campo_varzea.glb) | Amateur football field (2×2) | CNAE 93.11-5 | 1032 |
| <img src="previews/lazer/clube.jpg" width="120" alt="Social and sports club (2×2)"> | [`clube`](models/lazer/clube.glb) | Social and sports club (2×2) | CNAE 93.12-3 | 1472 |
| <img src="previews/lazer/estadio.jpg" width="120" alt="Stadium (4×4)"> | [`estadio`](models/lazer/estadio.glb) | Stadium (4×4) | CNAE 93.11-5 | 1396 |
| <img src="previews/lazer/parque_diversoes.jpg" width="120" alt="Amusement park (3×3)"> | [`parque_diversoes`](models/lazer/parque_diversoes.glb) | Amusement park (3×3) | CNAE 93.21-2 | 1438 |

### Transport · Transporte (3)

![Low poly transport 3D models](previews/transporte.jpg)

| | Model | Description | Data | Tris |
|---|---|---|---|---:|
| <img src="previews/transporte/aeroporto.jpg" width="120" alt="Regional airport (4×4)"> | [`aeroporto`](models/transporte/aeroporto.glb) | Regional airport (4×4) | CNAE 52.40-1 | 1464 |
| <img src="previews/transporte/estacao_trem.jpg" width="120" alt="Train station (2×2)"> | [`estacao_trem`](models/transporte/estacao_trem.glb) | Train station (2×2) | CNAE 52.22-2 | 1438 |
| <img src="previews/transporte/rodoviaria.jpg" width="120" alt="Bus terminal (2×2)"> | [`rodoviaria`](models/transporte/rodoviaria.glb) | Bus terminal (2×2) | CNAE 52.22-2 | 1388 |

### Industry · Indústria (14)

![Low poly industry 3D models](previews/industrial.jpg)

| | Model | Description | Data | Tris |
|---|---|---|---|---:|
| <img src="previews/industrial/alambique.jpg" width="120" alt="Cachaça distillery (2×2)"> | [`alambique`](models/industrial/alambique.glb) | Cachaça distillery (2×2) | CNAE 11.11-9 | 1408 |
| <img src="previews/industrial/canteiro_obras.jpg" width="120" alt="Construction site (1×1)"> | [`canteiro_obras`](models/industrial/canteiro_obras.glb) | Construction site (1×1) | CNAE 41.20-4 | 934 |
| <img src="previews/industrial/canteiro_obras_grande.jpg" width="120" alt="Large construction site with tower crane (2×2)"> | [`canteiro_obras_grande`](models/industrial/canteiro_obras_grande.glb) | Large construction site with tower crane (2×2) | CNAE 41.20-4 | 1410 |
| <img src="previews/industrial/fabrica.jpg" width="120" alt="Factory (2×2)"> | [`fabrica`](models/industrial/fabrica.glb) | Factory (2×2) |  | 1372 |
| <img src="previews/industrial/galpao.jpg" width="120" alt="Warehouse (1×1)"> | [`galpao`](models/industrial/galpao.glb) | Warehouse (1×1) | CNAE 52.11-7 | 748 |
| <img src="previews/industrial/galpao_chapa.jpg" width="120" alt="Corrugated metal shed (1×1)"> | [`galpao_chapa`](models/industrial/galpao_chapa.glb) | Corrugated metal shed (1×1) | economy standard | 1348 |
| <img src="previews/industrial/marmoraria.jpg" width="120" alt="Granite and marble yard (2×2)"> | [`marmoraria`](models/industrial/marmoraria.glb) | Granite and marble yard (2×2) | CNAE 23.91-5 | 1448 |
| <img src="previews/industrial/oficina.jpg" width="120" alt="Car repair shop (1×1)"> | [`oficina`](models/industrial/oficina.glb) | Car repair shop (1×1) | CNAE 45.20-0 | 1164 |
| <img src="previews/industrial/olaria.jpg" width="120" alt="Brickworks (2×2)"> | [`olaria`](models/industrial/olaria.glb) | Brickworks (2×2) | CNAE 23.42-7 | 1288 |
| <img src="previews/industrial/pavilhao_arco.jpg" width="120" alt="Arched-roof pavilion (2×2)"> | [`pavilhao_arco`](models/industrial/pavilhao_arco.glb) | Arched-roof pavilion (2×2) | basic standard | 1444 |
| <img src="previews/industrial/pavilhao_vidro.jpg" width="120" alt="Precast pavilion with glass offices (2×2)"> | [`pavilhao_vidro`](models/industrial/pavilhao_vidro.glb) | Precast pavilion with glass offices (2×2) | mid-range standard | 1464 |
| <img src="previews/industrial/porto.jpg" width="120" alt="Port (2×2, on water)"> | [`porto`](models/industrial/porto.glb) | Port (2×2, on water) | CNAE 52.31-1 | 1020 |
| <img src="previews/industrial/serraria.jpg" width="120" alt="Sawmill (2×2)"> | [`serraria`](models/industrial/serraria.glb) | Sawmill (2×2) | CNAE 16.10-2 | 1178 |
| <img src="previews/industrial/torrefacao_cafe.jpg" width="120" alt="Coffee roastery (2×2)"> | [`torrefacao_cafe`](models/industrial/torrefacao_cafe.glb) | Coffee roastery (2×2) | CNAE 10.81-3 | 1204 |

### Farming and extraction · Agro e extração (8)

![Low poly farming and extraction 3D models](previews/agro.jpg)

| | Model | Description | Data | Tris |
|---|---|---|---|---:|
| <img src="previews/agro/areal_rio.jpg" width="120" alt="Riverside sand mining (2×2, half river)"> | [`areal_rio`](models/agro/areal_rio.glb) | Riverside sand mining (2×2, half river) | CNAE 08.10-0 | 1168 |
| <img src="previews/agro/curral_leiteria.jpg" width="120" alt="Dairy corral and milking shed (2×2)"> | [`curral_leiteria`](models/agro/curral_leiteria.glb) | Dairy corral and milking shed (2×2) | CNAE 01.51-2 | 1392 |
| <img src="previews/agro/granja_aves.jpg" width="120" alt="Poultry farm (2×2)"> | [`granja_aves`](models/agro/granja_aves.glb) | Poultry farm (2×2) | CNAE 01.55-5 | 1144 |
| <img src="previews/agro/pedreira.jpg" width="120" alt="Stone quarry (3×3)"> | [`pedreira`](models/agro/pedreira.glb) | Stone quarry (3×3) | CNAE 08.10-0 | 1452 |
| <img src="previews/agro/piscicultura.jpg" width="120" alt="Fish farm ponds (2×2)"> | [`piscicultura`](models/agro/piscicultura.glb) | Fish farm ponds (2×2) | CNAE 03.22-1 | 1008 |
| <img src="previews/agro/sede_sitio.jpg" width="120" alt="Small farmhouse (2×2)"> | [`sede_sitio`](models/agro/sede_sitio.glb) | Small farmhouse (2×2) | basic standard | 1420 |
| <img src="previews/agro/silos_graos.jpg" width="120" alt="Grain silos (2×2)"> | [`silos_graos`](models/agro/silos_graos.glb) | Grain silos (2×2) | CNAE 52.11-7 | 1344 |
| <img src="previews/agro/viveiro_mudas.jpg" width="120" alt="Seedling nursery (1×1)"> | [`viveiro_mudas`](models/agro/viveiro_mudas.glb) | Seedling nursery (1×1) | CNAE 01.42-3 | 1120 |

### Water and sanitation · Água e saneamento (18)

![Low poly water and sanitation 3D models](previews/agua.jpg)

| | Model | Description | Data | Tris |
|---|---|---|---|---:|
| <img src="previews/agua/barragem_subterranea.jpg" width="120" alt="Underground dam (2×2)"> | [`barragem_subterranea`](models/agua/barragem_subterranea.glb) | Underground dam (2×2) | CNAE 36.00-6 | 592 |
| <img src="previews/agua/bomba_agua.jpg" width="120" alt="Water pump station (1×1)"> | [`bomba_agua`](models/agua/bomba_agua.glb) | Water pump station (1×1) | CNAE 36.00-6 | 440 |
| <img src="previews/agua/caixa_dagua.jpg" width="120" alt="Elevated water tower (1×1)"> | [`caixa_dagua`](models/agua/caixa_dagua.glb) | Elevated water tower (1×1) | CNAE 36.00-6 | 1232 |
| <img src="previews/agua/centro_controle_perdas.jpg" width="120" alt="Water loss control center (2×2)"> | [`centro_controle_perdas`](models/agua/centro_controle_perdas.glb) | Water loss control center (2×2) | CNAE 36.00-6 | 964 |
| <img src="previews/agua/centro_pesquisa_agua.jpg" width="120" alt="Water research center (3×3)"> | [`centro_pesquisa_agua`](models/agua/centro_pesquisa_agua.glb) | Water research center (3×3) | CNAE 72.10-0 | 1378 |
| <img src="previews/agua/estacao_elevatoria.jpg" width="120" alt="Sewage pumping station (1×1)"> | [`estacao_elevatoria`](models/agua/estacao_elevatoria.glb) | Sewage pumping station (1×1) | CNAE 37.01-1 | 980 |
| <img src="previews/agua/estacao_filtragem.jpg" width="120" alt="Filtration station (1×1)"> | [`estacao_filtragem`](models/agua/estacao_filtragem.glb) | Filtration station (1×1) | CNAE 36.00-6 | 984 |
| <img src="previews/agua/estacao_monitoramento.jpg" width="120" alt="Monitoring station (1×1)"> | [`estacao_monitoramento`](models/agua/estacao_monitoramento.glb) | Monitoring station (1×1) | CNAE 36.00-6 | 684 |
| <img src="previews/agua/eta.jpg" width="120" alt="Water treatment plant (2×2)"> | [`eta`](models/agua/eta.glb) | Water treatment plant (2×2) | CNAE 36.00-6 | 1268 |
| <img src="previews/agua/ete.jpg" width="120" alt="Sewage treatment plant (2×2)"> | [`ete`](models/agua/ete.glb) | Sewage treatment plant (2×2) | CNAE 37.01-1 | 1232 |
| <img src="previews/agua/jardim_chuva.jpg" width="120" alt="Rain garden (2×2)"> | [`jardim_chuva`](models/agua/jardim_chuva.glb) | Rain garden (2×2) |  | 776 |
| <img src="previews/agua/jardim_flutuante.jpg" width="120" alt="Floating garden (3×3, on water)"> | [`jardim_flutuante`](models/agua/jardim_flutuante.glb) | Floating garden (3×3, on water) |  | 1376 |
| <img src="previews/agua/monitor_qualidade_agua.jpg" width="120" alt="Water quality monitor (1×1)"> | [`monitor_qualidade_agua`](models/agua/monitor_qualidade_agua.glb) | Water quality monitor (1×1) | CNAE 36.00-6 | 508 |
| <img src="previews/agua/piscinao.jpg" width="120" alt="Stormwater detention basin (2×2)"> | [`piscinao`](models/agua/piscinao.glb) | Stormwater detention basin (2×2) | CNAE 37.01-1 | 1160 |
| <img src="previews/agua/poco_artesiano.jpg" width="120" alt="Artesian well (1×1)"> | [`poco_artesiano`](models/agua/poco_artesiano.glb) | Artesian well (1×1) | CNAE 36.00-6 | 656 |
| <img src="previews/agua/reservatorio.jpg" width="120" alt="Water reservoir (1×1)"> | [`reservatorio`](models/agua/reservatorio.glb) | Water reservoir (1×1) | CNAE 36.00-6 | 868 |
| <img src="previews/agua/usina_dessalinizacao.jpg" width="120" alt="Desalination plant (3×3)"> | [`usina_dessalinizacao`](models/agua/usina_dessalinizacao.glb) | Desalination plant (3×3) | CNAE 36.00-6 | 1468 |
| <img src="previews/agua/usina_reuso_agua.jpg" width="120" alt="Water reuse plant (3×3)"> | [`usina_reuso_agua`](models/agua/usina_reuso_agua.glb) | Water reuse plant (3×3) | CNAE 36.00-6 | 938 |

### Energy and telecom · Energia e telecomunicações (14)

![Low poly energy and telecom 3D models](previews/energia.jpg)

| | Model | Description | Data | Tris |
|---|---|---|---|---:|
| <img src="previews/energia/biodigestor.jpg" width="120" alt="Biodigester (2×2)"> | [`biodigestor`](models/energia/biodigestor.glb) | Biodigester (2×2) | CNAE 35.11-5 | 1408 |
| <img src="previews/energia/estacao_gas.jpg" width="120" alt="Gas storage and distribution base (2×2)"> | [`estacao_gas`](models/energia/estacao_gas.glb) | Gas storage and distribution base (2×2) | CNAE 35.20-4 | 1484 |
| <img src="previews/energia/hidreletrica.jpg" width="120" alt="Hydroelectric dam (3×3, on water)"> | [`hidreletrica`](models/energia/hidreletrica.glb) | Hydroelectric dam (3×3, on water) | CNAE 35.11-5 | 972 |
| <img src="previews/energia/parque_eolico.jpg" width="120" alt="Wind farm (2×2)"> | [`parque_eolico`](models/energia/parque_eolico.glb) | Wind farm (2×2) | CNAE 35.11-5 | 846 |
| <img src="previews/energia/subestacao.jpg" width="120" alt="Electrical substation (2×2)"> | [`subestacao`](models/energia/subestacao.glb) | Electrical substation (2×2) | CNAE 35.14-0 | 1484 |
| <img src="previews/energia/termeletrica.jpg" width="120" alt="Thermal power plant (2×2)"> | [`termeletrica`](models/energia/termeletrica.glb) | Thermal power plant (2×2) | CNAE 35.11-5 | 844 |
| <img src="previews/energia/torre_celular.jpg" width="120" alt="Cell tower (1×1)"> | [`torre_celular`](models/energia/torre_celular.glb) | Cell tower (1×1) | CNAE 61.20-5 | 1104 |
| <img src="previews/energia/torre_transmissao.jpg" width="120" alt="Transmission tower"> | [`torre_transmissao`](models/energia/torre_transmissao.glb) | Transmission tower | CNAE 35.12-3 | 948 |
| <img src="previews/energia/usina_biomassa.jpg" width="120" alt="Biomass power plant (2×2)"> | [`usina_biomassa`](models/energia/usina_biomassa.glb) | Biomass power plant (2×2) | CNAE 35.11-5 | 1088 |
| <img src="previews/energia/usina_cana.jpg" width="120" alt="Sugarcane ethanol and bioenergy mill (3×3)"> | [`usina_cana`](models/energia/usina_cana.glb) | Sugarcane ethanol and bioenergy mill (3×3) | CNAE 19.31-4 | 1460 |
| <img src="previews/energia/usina_carvao.jpg" width="120" alt="Coal power plant (2×2)"> | [`usina_carvao`](models/energia/usina_carvao.glb) | Coal power plant (2×2) | CNAE 35.11-5 | 1332 |
| <img src="previews/energia/usina_mare.jpg" width="120" alt="Tidal power plant (2×2, on water)"> | [`usina_mare`](models/energia/usina_mare.glb) | Tidal power plant (2×2, on water) | CNAE 35.11-5 | 640 |
| <img src="previews/energia/usina_nuclear.jpg" width="120" alt="Nuclear power plant (4×4)"> | [`usina_nuclear`](models/energia/usina_nuclear.glb) | Nuclear power plant (4×4) | CNAE 35.11-5 | 1488 |
| <img src="previews/energia/usina_solar.jpg" width="120" alt="Solar farm (3×3)"> | [`usina_solar`](models/energia/usina_solar.glb) | Solar farm (3×3) | CNAE 35.11-5 | 944 |

### Waste and recycling · Resíduos (6)

![Low poly waste and recycling 3D models](previews/residuos.jpg)

| | Model | Description | Data | Tris |
|---|---|---|---|---:|
| <img src="previews/residuos/aterro_sanitario.jpg" width="120" alt="Sanitary landfill (3×3)"> | [`aterro_sanitario`](models/residuos/aterro_sanitario.glb) | Sanitary landfill (3×3) | CNAE 38.21-1 | 1482 |
| <img src="previews/residuos/cooperativa_reciclagem.jpg" width="120" alt="Recycling cooperative (2×2)"> | [`cooperativa_reciclagem`](models/residuos/cooperativa_reciclagem.glb) | Recycling cooperative (2×2) | CNAE 38.39-4 | 1302 |
| <img src="previews/residuos/ferro_velho.jpg" width="120" alt="Scrapyard (2×2)"> | [`ferro_velho`](models/residuos/ferro_velho.glb) | Scrapyard (2×2) | CNAE 38.31-9 | 1324 |
| <img src="previews/residuos/lixao.jpg" width="120" alt="Open-air dump (2×2)"> | [`lixao`](models/residuos/lixao.glb) | Open-air dump (2×2) | CNAE 38.21-1 · condition: run-down | 1496 |
| <img src="previews/residuos/patio_compostagem.jpg" width="120" alt="Composting yard (2×2)"> | [`patio_compostagem`](models/residuos/patio_compostagem.glb) | Composting yard (2×2) | CNAE 38.39-4 | 1158 |
| <img src="previews/residuos/ponto_coleta.jpg" width="120" alt="Recycling drop-off point (1×1)"> | [`ponto_coleta`](models/residuos/ponto_coleta.glb) | Recycling drop-off point (1×1) | CNAE 38.11-4 | 832 |

### Parks · Parques (5)

![Low poly parks 3D models](previews/parques.jpg)

| | Model | Description | Data | Tris |
|---|---|---|---|---:|
| <img src="previews/parques/ecoparque.jpg" width="120" alt="Eco park (3×3)"> | [`ecoparque`](models/parques/ecoparque.glb) | Eco park (3×3) |  | 1480 |
| <img src="previews/parques/parede_verde.jpg" width="120" alt="Green wall (1×1)"> | [`parede_verde`](models/parques/parede_verde.glb) | Green wall (1×1) |  | 876 |
| <img src="previews/parques/parque.jpg" width="120" alt="Tourist park (4×4)"> | [`parque`](models/parques/parque.glb) | Tourist park (4×4) |  | 1484 |
| <img src="previews/parques/parque_linear.jpg" width="120" alt="Linear park (3×3)"> | [`parque_linear`](models/parques/parque_linear.glb) | Linear park (3×3) |  | 900 |
| <img src="previews/parques/telhado_verde.jpg" width="120" alt="Green roof building (2×2)"> | [`telhado_verde`](models/parques/telhado_verde.glb) | Green roof building (2×2) |  | 1332 |

### Roads (modular 2 × 2 tiles) · Ruas (peças modulares 2 × 2) (21)

![Low poly roads 3D models](previews/ruas.jpg)

| | Model | Description | Data | Tris |
|---|---|---|---|---:|
| <img src="previews/ruas/asfalto_cruzamento.jpg" width="120" alt="Asphalt crossroads (2×2 tile)"> | [`asfalto_cruzamento`](models/ruas/asfalto_cruzamento.glb) | Asphalt crossroads (2×2 tile) |  | 492 |
| <img src="previews/ruas/asfalto_curva.jpg" width="120" alt="Curved asphalt road (2×2 tile)"> | [`asfalto_curva`](models/ruas/asfalto_curva.glb) | Curved asphalt road (2×2 tile) |  | 548 |
| <img src="previews/ruas/asfalto_faixa_pedestre.jpg" width="120" alt="Straight asphalt road with crosswalk (2×2 tile)"> | [`asfalto_faixa_pedestre`](models/ruas/asfalto_faixa_pedestre.glb) | Straight asphalt road with crosswalk (2×2 tile) |  | 228 |
| <img src="previews/ruas/asfalto_ponta.jpg" width="120" alt="Dead end with turnaround (2×2 tile)"> | [`asfalto_ponta`](models/ruas/asfalto_ponta.glb) | Dead end with turnaround (2×2 tile) |  | 524 |
| <img src="previews/ruas/asfalto_reta.jpg" width="120" alt="Straight asphalt road (2×2 tile)"> | [`asfalto_reta`](models/ruas/asfalto_reta.glb) | Straight asphalt road (2×2 tile) |  | 132 |
| <img src="previews/ruas/asfalto_t.jpg" width="120" alt="Asphalt T-junction (2×2 tile)"> | [`asfalto_t`](models/ruas/asfalto_t.glb) | Asphalt T-junction (2×2 tile) |  | 264 |
| <img src="previews/ruas/avenida_canteiro.jpg" width="120" alt="Avenue with median (2×2 tile)"> | [`avenida_canteiro`](models/ruas/avenida_canteiro.glb) | Avenue with median (2×2 tile) |  | 320 |
| <img src="previews/ruas/calcada.jpg" width="120" alt="Sidewalk (2×2 tile)"> | [`calcada`](models/ruas/calcada.glb) | Sidewalk (2×2 tile) |  | 108 |
| <img src="previews/ruas/ciclovia.jpg" width="120" alt="Street with bike lane (2×2 tile)"> | [`ciclovia`](models/ruas/ciclovia.glb) | Street with bike lane (2×2 tile) |  | 500 |
| <img src="previews/ruas/estacionamento.jpg" width="120" alt="Parking lot (2×2 tile)"> | [`estacionamento`](models/ruas/estacionamento.glb) | Parking lot (2×2 tile) |  | 320 |
| <img src="previews/ruas/passagem_nivel.jpg" width="120" alt="Railway level crossing (2×2 tile)"> | [`passagem_nivel`](models/ruas/passagem_nivel.glb) | Railway level crossing (2×2 tile) |  | 936 |
| <img src="previews/ruas/ponte.jpg" width="120" alt="Concrete bridge (2×2 tile, replaces a water tile)"> | [`ponte`](models/ruas/ponte.glb) | Concrete bridge (2×2 tile, replaces a water tile) |  | 428 |
| <img src="previews/ruas/ponte_terra.jpg" width="120" alt="Wooden bridge (2×2 tile, replaces a water tile)"> | [`ponte_terra`](models/ruas/ponte_terra.glb) | Wooden bridge (2×2 tile, replaces a water tile) |  | 824 |
| <img src="previews/ruas/praca.jpg" width="120" alt="Town square (2×2 tile)"> | [`praca`](models/ruas/praca.glb) | Town square (2×2 tile) |  | 496 |
| <img src="previews/ruas/praca_pedagio.jpg" width="120" alt="Toll plaza (2×2 tile)"> | [`praca_pedagio`](models/ruas/praca_pedagio.glb) | Toll plaza (2×2 tile) | CNAE 52.21-4 | 924 |
| <img src="previews/ruas/rotatoria.jpg" width="120" alt="Roundabout (2×2 tile)"> | [`rotatoria`](models/ruas/rotatoria.glb) | Roundabout (2×2 tile) |  | 1048 |
| <img src="previews/ruas/terra_curva.jpg" width="120" alt="Curved dirt road (2×2 tile)"> | [`terra_curva`](models/ruas/terra_curva.glb) | Curved dirt road (2×2 tile) |  | 484 |
| <img src="previews/ruas/terra_reta.jpg" width="120" alt="Straight dirt road (2×2 tile)"> | [`terra_reta`](models/ruas/terra_reta.glb) | Straight dirt road (2×2 tile) |  | 160 |
| <img src="previews/ruas/transicao_asfalto_terra.jpg" width="120" alt="Asphalt to dirt road transition (2×2 tile)"> | [`transicao_asfalto_terra`](models/ruas/transicao_asfalto_terra.glb) | Asphalt to dirt road transition (2×2 tile) |  | 524 |
| <img src="previews/ruas/trilho_curva.jpg" width="120" alt="Curved railway track (2×2 tile)"> | [`trilho_curva`](models/ruas/trilho_curva.glb) | Curved railway track (2×2 tile) |  | 596 |
| <img src="previews/ruas/trilho_reta.jpg" width="120" alt="Straight railway track (2×2 tile)"> | [`trilho_reta`](models/ruas/trilho_reta.glb) | Straight railway track (2×2 tile) |  | 316 |

### Terrain (modular 2 × 2 tiles) · Terreno (peças modulares 2 × 2) (9)

![Low poly terrain 3D models](previews/terreno.jpg)

| | Model | Description | Data | Tris |
|---|---|---|---|---:|
| <img src="previews/terreno/agua.jpg" width="120" alt="Water (2×2 tile)"> | [`agua`](models/terreno/agua.glb) | Water (2×2 tile) |  | 48 |
| <img src="previews/terreno/areia.jpg" width="120" alt="Sand (2×2 tile)"> | [`areia`](models/terreno/areia.glb) | Sand (2×2 tile) |  | 90 |
| <img src="previews/terreno/arvores_mata.jpg" width="120" alt="Forest (2×2 tile)"> | [`arvores_mata`](models/terreno/arvores_mata.glb) | Forest (2×2 tile) |  | 208 |
| <img src="previews/terreno/grama.jpg" width="120" alt="Grass (2×2 tile)"> | [`grama`](models/terreno/grama.glb) | Grass (2×2 tile) |  | 24 |
| <img src="previews/terreno/margem_canto.jpg" width="120" alt="Riverbank corner (2×2 tile)"> | [`margem_canto`](models/terreno/margem_canto.glb) | Riverbank corner (2×2 tile) |  | 320 |
| <img src="previews/terreno/margem_reta.jpg" width="120" alt="Straight riverbank (2×2 tile)"> | [`margem_reta`](models/terreno/margem_reta.glb) | Straight riverbank (2×2 tile) |  | 148 |
| <img src="previews/terreno/morro.jpg" width="120" alt="Hill (2×2 tile)"> | [`morro`](models/terreno/morro.glb) | Hill (2×2 tile) |  | 108 |
| <img src="previews/terreno/rampa.jpg" width="120" alt="Terrain ramp (2×2 tile)"> | [`rampa`](models/terreno/rampa.glb) | Terrain ramp (2×2 tile) |  | 56 |
| <img src="previews/terreno/terra.jpg" width="120" alt="Packed dirt (2×2 tile)"> | [`terra`](models/terreno/terra.glb) | Packed dirt (2×2 tile) |  | 144 |

### Lot extras · Anexos de lote (6)

![Low poly lot extras 3D models](previews/anexos.jpg)

| | Model | Description | Data | Tris |
|---|---|---|---|---:|
| <img src="previews/anexos/garagem_economica.jpg" width="120" alt="Economy carport"> | [`garagem_economica`](models/anexos/garagem_economica.glb) | Economy carport | economy standard | 420 |
| <img src="previews/anexos/piscina_grande.jpg" width="120" alt="Large lap pool"> | [`piscina_grande`](models/anexos/piscina_grande.glb) | Large lap pool | high-end standard | 1116 |
| <img src="previews/anexos/piscina_media.jpg" width="120" alt="Medium kidney-shaped pool"> | [`piscina_media`](models/anexos/piscina_media.glb) | Medium kidney-shaped pool | upper-mid standard | 764 |
| <img src="previews/anexos/piscina_pequena.jpg" width="120" alt="Small pool"> | [`piscina_pequena`](models/anexos/piscina_pequena.glb) | Small pool | mid-range standard | 480 |
| <img src="previews/anexos/quiosque_churrasqueira.jpg" width="120" alt="Barbecue gazebo"> | [`quiosque_churrasqueira`](models/anexos/quiosque_churrasqueira.glb) | Barbecue gazebo | mid-range standard | 796 |
| <img src="previews/anexos/telheiro_madeira.jpg" width="120" alt="Rustic wooden shelter"> | [`telheiro_madeira`](models/anexos/telheiro_madeira.glb) | Rustic wooden shelter | basic standard | 672 |

### Vehicles · Veículos (10)

![Low poly vehicles 3D models](previews/veiculos.jpg)

| | Model | Description | Data | Tris |
|---|---|---|---|---:|
| <img src="previews/veiculos/ambulancia.jpg" width="120" alt="Ambulance (van)"> | [`ambulancia`](models/veiculos/ambulancia.glb) | Ambulance (van) |  | 624 |
| <img src="previews/veiculos/bicicleta.jpg" width="120" alt="Bicycle"> | [`bicicleta`](models/veiculos/bicicleta.glb) | Bicycle |  | 332 |
| <img src="previews/veiculos/caminhao.jpg" width="120" alt="Box truck"> | [`caminhao`](models/veiculos/caminhao.glb) | Box truck |  | 676 |
| <img src="previews/veiculos/caminhao_bombeiros.jpg" width="120" alt="Fire truck"> | [`caminhao_bombeiros`](models/veiculos/caminhao_bombeiros.glb) | Fire truck |  | 1028 |
| <img src="previews/veiculos/caminhao_lixo.jpg" width="120" alt="Garbage truck (compactor)"> | [`caminhao_lixo`](models/veiculos/caminhao_lixo.glb) | Garbage truck (compactor) |  | 616 |
| <img src="previews/veiculos/caminhao_pipa.jpg" width="120" alt="Water tanker truck"> | [`caminhao_pipa`](models/veiculos/caminhao_pipa.glb) | Water tanker truck |  | 856 |
| <img src="previews/veiculos/carro.jpg" width="120" alt="Red hatchback car"> | [`carro`](models/veiculos/carro.glb) | Red hatchback car |  | 464 |
| <img src="previews/veiculos/carro_eletrico.jpg" width="120" alt="Electric car"> | [`carro_eletrico`](models/veiculos/carro_eletrico.glb) | Electric car |  | 488 |
| <img src="previews/veiculos/onibus.jpg" width="120" alt="City bus"> | [`onibus`](models/veiculos/onibus.glb) | City bus |  | 616 |
| <img src="previews/veiculos/taxi.jpg" width="120" alt="Taxi"> | [`taxi`](models/veiculos/taxi.glb) | Taxi |  | 520 |

### Street furniture · Mobiliário urbano (21)

![Low poly street furniture 3D models](previews/mobiliario.jpg)

| | Model | Description | Data | Tris |
|---|---|---|---|---:|
| <img src="previews/mobiliario/banco_praca.jpg" width="120" alt="Park bench"> | [`banco_praca`](models/mobiliario/banco_praca.glb) | Park bench |  | 420 |
| <img src="previews/mobiliario/barril_chuva.jpg" width="120" alt="Rain barrel"> | [`barril_chuva`](models/mobiliario/barril_chuva.glb) | Rain barrel |  | 672 |
| <img src="previews/mobiliario/bebedouro.jpg" width="120" alt="Public drinking fountain"> | [`bebedouro`](models/mobiliario/bebedouro.glb) | Public drinking fountain |  | 472 |
| <img src="previews/mobiliario/bicicletario.jpg" width="120" alt="Bike rack"> | [`bicicletario`](models/mobiliario/bicicletario.glb) | Bike rack |  | 476 |
| <img src="previews/mobiliario/cerca_madeira.jpg" width="120" alt="Wooden fence (2-unit section along X)"> | [`cerca_madeira`](models/mobiliario/cerca_madeira.glb) | Wooden fence (2-unit section along X) |  | 348 |
| <img src="previews/mobiliario/cisterna.jpg" width="120" alt="Precast concrete rainwater cistern (semi-arid)"> | [`cisterna`](models/mobiliario/cisterna.glb) | Precast concrete rainwater cistern (semi-arid) |  | 600 |
| <img src="previews/mobiliario/hidrante.jpg" width="120" alt="Fire hydrant"> | [`hidrante`](models/mobiliario/hidrante.glb) | Fire hydrant |  | 422 |
| <img src="previews/mobiliario/lixeira.jpg" width="120" alt="Sidewalk trash bin"> | [`lixeira`](models/mobiliario/lixeira.glb) | Sidewalk trash bin |  | 284 |
| <img src="previews/mobiliario/lixeira_seletiva.jpg" width="120" alt="Recycling bins"> | [`lixeira_seletiva`](models/mobiliario/lixeira_seletiva.glb) | Recycling bins |  | 936 |
| <img src="previews/mobiliario/orelhao.jpg" width="120" alt="Brazilian public phone booth (orelhão)"> | [`orelhao`](models/mobiliario/orelhao.glb) | Brazilian public phone booth (orelhão) |  | 276 |
| <img src="previews/mobiliario/parquinho.jpg" width="120" alt="Playground"> | [`parquinho`](models/mobiliario/parquinho.glb) | Playground |  | 596 |
| <img src="previews/mobiliario/placa_educativa.jpg" width="120" alt="Riverside educational sign"> | [`placa_educativa`](models/mobiliario/placa_educativa.glb) | Riverside educational sign |  | 274 |
| <img src="previews/mobiliario/placa_pare.jpg" width="120" alt="Stop sign"> | [`placa_pare`](models/mobiliario/placa_pare.glb) | Stop sign |  | 136 |
| <img src="previews/mobiliario/ponto_onibus.jpg" width="120" alt="Bus stop with green roof"> | [`ponto_onibus`](models/mobiliario/ponto_onibus.glb) | Bus stop with green roof |  | 480 |
| <img src="previews/mobiliario/poste_energia.jpg" width="120" alt="Power line pole"> | [`poste_energia`](models/mobiliario/poste_energia.glb) | Power line pole |  | 368 |
| <img src="previews/mobiliario/poste_luz.jpg" width="120" alt="Street light"> | [`poste_luz`](models/mobiliario/poste_luz.glb) | Street light |  | 236 |
| <img src="previews/mobiliario/poste_solar.jpg" width="120" alt="Solar street light"> | [`poste_solar`](models/mobiliario/poste_solar.glb) | Solar street light |  | 320 |
| <img src="previews/mobiliario/quiosque.jpg" width="120" alt="Park kiosk"> | [`quiosque`](models/mobiliario/quiosque.glb) | Park kiosk |  | 462 |
| <img src="previews/mobiliario/semaforo.jpg" width="120" alt="Traffic light"> | [`semaforo`](models/mobiliario/semaforo.glb) | Traffic light |  | 480 |
| <img src="previews/mobiliario/semaforo_pedestre.jpg" width="120" alt="Pedestrian traffic light"> | [`semaforo_pedestre`](models/mobiliario/semaforo_pedestre.glb) | Pedestrian traffic light |  | 212 |
| <img src="previews/mobiliario/vaso_planta.jpg" width="120" alt="Concrete sidewalk planter"> | [`vaso_planta`](models/mobiliario/vaso_planta.glb) | Concrete sidewalk planter |  | 328 |

### Vegetation · Vegetação (7)

![Low poly vegetation 3D models](previews/vegetacao.jpg)

| | Model | Description | Data | Tris |
|---|---|---|---|---:|
| <img src="previews/vegetacao/araucaria.jpg" width="120" alt="Araucaria (Paraná pine)"> | [`araucaria`](models/vegetacao/araucaria.glb) | Araucaria (Paraná pine) |  | 548 |
| <img src="previews/vegetacao/arbustos.jpg" width="120" alt="Shrub cluster for flower beds"> | [`arbustos`](models/vegetacao/arbustos.glb) | Shrub cluster for flower beds |  | 200 |
| <img src="previews/vegetacao/buriti.jpg" width="120" alt="Buriti palm (moriche palm)"> | [`buriti`](models/vegetacao/buriti.glb) | Buriti palm (moriche palm) |  | 636 |
| <img src="previews/vegetacao/composteira.jpg" width="120" alt="Two-bay wooden slat compost bin"> | [`composteira`](models/vegetacao/composteira.glb) | Two-bay wooden slat compost bin |  | 1332 |
| <img src="previews/vegetacao/horta.jpg" width="120" alt="Community vegetable garden bed"> | [`horta`](models/vegetacao/horta.glb) | Community vegetable garden bed |  | 494 |
| <img src="previews/vegetacao/ipe_amarelo.jpg" width="120" alt="Yellow ipê (Brazilian trumpet tree)"> | [`ipe_amarelo`](models/vegetacao/ipe_amarelo.glb) | Yellow ipê (Brazilian trumpet tree) |  | 388 |
| <img src="previews/vegetacao/pedras.jpg" width="120" alt="Riverside rock cluster"> | [`pedras`](models/vegetacao/pedras.glb) | Riverside rock cluster |  | 108 |

### Riverside · Beira-rio (6)

![Low poly riverside 3D models](previews/beira_rio.jpg)

| | Model | Description | Data | Tris |
|---|---|---|---|---:|
| <img src="previews/beira_rio/barco_pesca.jpg" width="120" alt="Small motor fishing boat on a patch of water"> | [`barco_pesca`](models/beira_rio/barco_pesca.glb) | Small motor fishing boat on a patch of water |  | 412 |
| <img src="previews/beira_rio/boia_rio.jpg" width="120" alt="River monitoring buoy"> | [`boia_rio`](models/beira_rio/boia_rio.glb) | River monitoring buoy |  | 364 |
| <img src="previews/beira_rio/canoa.jpg" width="120" alt="Wooden fishing canoe in a river backwater"> | [`canoa`](models/beira_rio/canoa.glb) | Wooden fishing canoe in a river backwater |  | 296 |
| <img src="previews/beira_rio/capivara.jpg" width="120" alt="Stylized capybara on a patch of riverbank grass"> | [`capivara`](models/beira_rio/capivara.glb) | Stylized capybara on a patch of riverbank grass |  | 300 |
| <img src="previews/beira_rio/garca.jpg" width="120" alt="Great egret standing on a riverside rock"> | [`garca`](models/beira_rio/garca.glb) | Great egret standing on a riverside rock |  | 222 |
| <img src="previews/beira_rio/trapiche.jpg" width="120" alt="Short wooden pier (jetty)"> | [`trapiche`](models/beira_rio/trapiche.glb) | Short wooden pier (jetty) |  | 570 |

<!-- catalogo:fim -->

## Build or modify the models

Every model is a short Python script in `src/<category>/<id>.py` that uses the building blocks in
[`src/lib.py`](src/lib.py) (boxes, cylinders, pipes, roofs, windows, trees…) and a single shared color palette.
Requires Blender 4.5 LTS.

```bash
blender -b --factory-startup --python src/agua/eta.py                 # one model → models/agua/eta.glb
blender -b --factory-startup --python src/gerar_todos.py              # all models (+ models/catalogo.json)
blender -b --factory-startup --python src/gerar_todos.py -- ruas      # a single category
blender -b --factory-startup --python src/vitrine.py -- tudo --cada   # preview images in previews/
blender -b --factory-startup --python src/cena_cidade.py              # previews/capa.jpg (sample neighborhood)
py -3 tools/atualizar_readme.py                                       # rebuilds the catalog in both READMEs
```

To create a new model: copy a similar script, build the piece with its **front facing Blender -Y** (`exportar`
rotates it 180° so the front ends up at -Z in glTF), use only colors from `PALETA`, and add its English name to
[`tools/nomes_en.json`](tools/nomes_en.json) and its CNAE, standard and condition to
[`tools/metadados.json`](tools/metadados.json).

## FAQ

**Can I use these models in a commercial game?**
Yes. Everything is public domain (CC0 1.0): commercial use, modification and redistribution are allowed, with no
permission or payment needed.

**Do I need to give credit?**
No, attribution is optional. If you want to cite the kit, the data is in [CITATION.cff](CITATION.cff).

**What format are the models in?**
Binary glTF (`.glb`), Y up, front facing -Z, one PBR material per color (base color only, no textures or UVs).

**Do they work in Godot, Unity, Unreal and three.js?**
Yes. The `.glb` files open directly in Godot 4, three.js (`GLTFLoader`), Babylon.js, Blender and Unreal Engine 5
(Interchange). In Unity, use the glTFast package.

**What is the scale?**
1 lot = 2 × 2 units. Buildings take N × N lots, and road and terrain pieces are exactly 2 × 2 so they snap to a
grid.

**Are they light enough for mobile and the web?**
Yes. Each model has at most 1,500 triangles and 150 KB, with no textures. With materials converted to vertex
colors, a whole neighborhood fits in a handful of draw calls.

**What do the CNAE, sector, standard and condition fields mean?**
CNAE is Brazil's official classification of economic activities (IBGE, CNAE 2.0); each building lists the class
of the activity it houses, and the sector (primary, secondary, tertiary) follows from it. The building standard
(economy, basic, mid-range, upper-mid, high-end) follows the property typology used by Brazilian city halls, and
the condition marks worn or run-down variants. Homes, roads and props have no CNAE.

**Why are the file names in Portuguese?**
The kit was born from a Brazilian educational game. The English name of every file is in the catalog above and in
[`tools/nomes_en.json`](tools/nomes_en.json).

**Can I request or create a new model?**
Yes. Each model is a short Blender Python script (see [Build or modify](#build-or-modify-the-models)). To request
a model, open an issue.

## Origin and credits

The kit was born from the original models of the educational game
[Guardião da Água](https://github.com/kayquer/guardiao_da_agua_js) (*Water Guardian*), a product of Cláudia Dias
Roxinol's master's research (Unesp, Presidente Prudente, Brazil), developed with Kayque Rotondo. The models and
scripts were made with Blender, with Claude (Anthropic) as an assistant. No third-party models are included in
this repository.
