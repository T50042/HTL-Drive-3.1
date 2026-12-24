const $ = (id) => document.getElementById(id);

const CITY_ROOT = 'models/kit-cidade-lowpoly-main/models';
const DOWNTOWN_MAP = 'models/downtown-houston.glb';
const CITY_SCALE = 5;
const CITY_WIDTH = 12;
const CITY_HEIGHT = 14;
const modelLoader = new THREE.GLTFLoader();
const modelCache = new Map();
const cityPieces = [];
const occupied = new Set();
const cityTiles = Array.from({ length: CITY_HEIGHT }, () => Array(CITY_WIDTH).fill('grass'));
const obstacles = [];
const keys = new Set();
let mapBounds = null;
let groundHeight = 16.135;
const streetMeshes = [];
const mapMeshes = [];
const SPAWN_X = -185;
const SPAWN_Z = 50;

const renderer = new THREE.WebGLRenderer({
  canvas: $('world'),
  antialias: (devicePixelRatio || 1) < 1.5,
  powerPreference: 'high-performance',
});
renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 1.5));
renderer.outputEncoding = THREE.sRGBEncoding;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.12;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x9cc8e2);
scene.fog = new THREE.Fog(0x9cc8e2, 180, 420);
const camera = new THREE.PerspectiveCamera(62, 1, 0.1, 650);
const hemisphere = new THREE.HemisphereLight(0xeaf5ff, 0x61724f, 1.25);
const sun = new THREE.DirectionalLight(0xfff0d7, 2.1);
sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048);
Object.assign(sun.shadow.camera, { left: -100, right: 100, top: 100, bottom: -100, far: 350 });
sun.shadow.camera.updateProjectionMatrix();
scene.add(hemisphere, sun, sun.target);

const ground = new THREE.Mesh(
  new THREE.PlaneGeometry(1200, 1200),
  new THREE.MeshStandardMaterial({ color: 0x79a85c, roughness: 1 }),
);
ground.rotation.x = -Math.PI / 2;
ground.visible = false;
ground.receiveShadow = true;
scene.add(ground);

const player = {
  x: SPAWN_X,
  z: SPAWN_Z,
  heading: 0,
  speed: 0,
  steer: 0,
  handbrake: false,
  engineOn: true,
  night: false,
  paused: false,
  cameraMode: 0,
  lookYaw: 0,
  lookPitch: 0,
};
const carRoot = new THREE.Group();
scene.add(carRoot);

function cellX(cx, dx = 0) {
  return (2 * cx + dx - (CITY_WIDTH - 1)) * CITY_SCALE;
}

function cellZ(cy, dy = 0) {
  return ((CITY_HEIGHT - 1) - (2 * cy + dy)) * CITY_SCALE;
}

function cellKey(cx, cy) {
  return `${cx},${cy}`;
}

function addPiece(name, cx, cy, rotation = 0, dx = 0, dy = 0, blocking = false) {
  cityPieces.push({
    name,
    x: cellX(cx, dx),
    z: cellZ(cy, dy),
    rotation: Math.PI + rotation * Math.PI / 180,
    blocking,
  });
}

function addBuilding(name, cx, cy, cells = 1, rotation = 0) {
  addPiece(name, cx + (cells - 1) / 2, cy + (cells - 1) / 2, rotation, 0, 0, true);
  for (let x = 0; x < cells; x += 1) {
    for (let y = 0; y < cells; y += 1) {
      occupied.add(cellKey(cx + x, cy + y));
      cityTiles[cy + y][cx + x] = 'building';
    }
  }
}

function addBuildingRow(names, x, y, cells = 1) {
  names.forEach((name, index) => addBuilding(name, x + index, y, cells));
}

function buildCityLayout() {
  const horizontalRoads = new Set([1, 4, 7]);
  const verticalRoads = new Set([4, 8]);

  for (let cy = 0; cy < CITY_HEIGHT; cy += 1) {
    for (let cx = 0; cx < CITY_WIDTH; cx += 1) {
      const horizontal = horizontalRoads.has(cy);
      const vertical = verticalRoads.has(cx) && !(cx === 8 && cy > 7);
      let tile = '';
      let rotation = 0;

      if (cx === 4 && cy === 9) tile = 'ruas/ponte';
      else if (cx === 4 && cy === CITY_HEIGHT - 1) tile = 'ruas/asfalto_ponta';
      else if (horizontal && vertical) {
        tile = cx === 8 && cy === 7 ? 'ruas/asfalto_t' : 'ruas/asfalto_cruzamento';
        if (cx === 8 && cy === 7) rotation = -90;
      } else if (vertical && cy !== 9) {
        const crosswalk = cx === 8 && [2, 5].includes(cy);
        tile = crosswalk ? 'ruas/asfalto_faixa_pedestre' : 'ruas/asfalto_reta';
      } else if (horizontal) {
        const crosswalk = [3, 5].includes(cx) && cy === 4;
        tile = crosswalk ? 'ruas/asfalto_faixa_pedestre' : 'ruas/asfalto_reta';
        rotation = 90;
      } else if (cy === 9) tile = 'terreno/agua';
      else if (cy === 8) { tile = 'terreno/margem_reta'; rotation = 180; }
      else if (cy === 10) tile = 'terreno/margem_reta';

      if (tile) {
        cityTiles[cy][cx] = tile.startsWith('ruas/') ? 'road' : tile === 'terreno/agua' ? 'water' : 'bank';
        addPiece(tile, cx, cy, rotation);
      }

      if (tile) occupied.add(cellKey(cx, cy));
    }
  }

  addBuildingRow(['residencial/casa_simples', 'residencial/casa_sobrado', 'residencial/casas_geminadas', 'residencial/predio_apartamentos'], 0, 2);
  addBuildingRow(['residencial/casas_geminadas', 'residencial/predio_alto', 'comercial/hotel', 'comercial/escritorio'], 0, 3);
  addBuildingRow(['comercial/loja_esquina', 'comercial/mercado', 'comercial/restaurante'], 5, 2);
  addBuildingRow(['comercial/banco', 'publicos/posto_saude', 'publicos/policia'], 5, 3);
  addBuildingRow(['publicos/bombeiros', 'comercial/posto_recarga', 'publicos/centro_tecnologia'], 9, 2);
  addBuildingRow(['publicos/biblioteca', 'industrial/galpao', 'industrial/oficina'], 9, 3);
  addBuilding('publicos/escola', 0, 5, 2);
  addBuilding('publicos/prefeitura', 2, 5, 2);
  addBuilding('comercial/shopping', 5, 5, 2);
  addBuilding('agua/caixa_dagua', 7, 5);
  addBuilding('residuos/ponto_coleta', 7, 6);
  addBuilding('publicos/hospital', 9, 5, 2);
  addBuilding('residencial/predio_apartamentos', 11, 5);
  addBuilding('residencial/casa_sobrado', 11, 6);
  addBuilding('agua/eta', 0, 11, 2);
  addBuilding('agua/ete', 2, 11, 2);
  addBuilding('energia/usina_solar', 5, 11, 3);
  addBuilding('energia/parque_eolico', 9, 11, 2);

  const decorations = [
    [0, 0, 'terreno/arvores_mata'], [1, 0, 'vegetacao/ipe_amarelo'],
    [2, 0, 'ruas/praca'], [3, 0, 'mobiliario/parquinho'],
    [5, 0, 'mobiliario/quiosque', -0.4, 0, 0],
    [5, 0, 'mobiliario/banco_praca', 0.5, -0.3, 0],
    [6, 0, 'vegetacao/horta', -0.3, 0.2, 0],
    [6, 0, 'vegetacao/composteira', 0.4, -0.5, 0],
    [7, 0, 'vegetacao/araucaria', 0, 0.2, 0],
    [7, 0, 'vegetacao/arbustos', 0.5, -0.5, 0],
    [9, 0, 'mobiliario/ponto_onibus', 0, 0.45, 0],
    [9, 0, 'mobiliario/lixeira_seletiva', -0.5, -0.4, 0],
    [10, 0, 'terreno/arvores_mata'], [11, 0, 'vegetacao/ipe_amarelo'],
    [11, 12, 'terreno/arvores_mata'], [11, 11, 'vegetacao/araucaria'],
    [0, 13, 'terreno/arvores_mata'], [1, 13, 'vegetacao/araucaria'],
    [2, 13, 'terreno/arvores_mata'], [3, 13, 'vegetacao/ipe_amarelo'],
    [8, 13, 'terreno/arvores_mata'], [9, 13, 'terreno/arvores_mata'],
    [10, 13, 'vegetacao/araucaria'], [11, 13, 'terreno/arvores_mata'],
    [8, 11, 'vegetacao/arbustos'], [8, 12, 'vegetacao/pedras'],
  ];

  for (let cy = 0; cy < CITY_HEIGHT; cy += 1) {
    for (let cx = 0; cx < CITY_WIDTH; cx += 1) {
      if (!occupied.has(cellKey(cx, cy))) addPiece('terreno/grama', cx, cy);
    }
  }
  for (const [cx, cy, name, dx = 0, dy = 0, rotation = 0] of decorations) {
    addPiece(name, cx, cy, rotation, dx, dy);
  }

  addPiece('beira_rio/canoa', 1, 9, 80);
  addPiece('beira_rio/boia_rio', 6, 9);
  addPiece('beira_rio/barco_pesca', 9, 9, -70, 0.2);
  addPiece('beira_rio/trapiche', 10, 10, 0, 0, -0.6);
  addPiece('beira_rio/garca', 2, 8, 30, 0.3, 0.3);
  addPiece('beira_rio/capivara', 7, 10, -30, 0, -0.3);
  addPiece('vegetacao/buriti', 11, 8, 0, 0.3, 0.2);
  addPiece('vegetacao/pedras', 0, 10, 0, 0.2, 0.2);
  addPiece('mobiliario/placa_educativa', 3, 10, 0, 0.3, 0.45);

  addPiece('veiculos/carro', 2, 1, 90, 0, -0.33, true);
  addPiece('veiculos/taxi', 6, 1, -90, 0, 0.33, true);
  addPiece('veiculos/onibus', 10, 4, 90, 0, -0.33, true);
  addPiece('veiculos/caminhao_lixo', 1, 4, -90, 0, 0.33, true);
  addPiece('veiculos/ambulancia', 8, 3, 180, 0.33, 0, true);
  addPiece('veiculos/carro_eletrico', 4, 5, 0, -0.33, 0, true);
  addPiece('veiculos/caminhao_pipa', 4, 10, 0, -0.33, 0, true);
  addPiece('veiculos/caminhao_bombeiros', 6, 7, 90, 0, -0.33, true);
  addPiece('veiculos/carro', 10, 7, -90, 0, 0.33, true);

  for (const cx of [1, 6, 10]) {
    addPiece('mobiliario/poste_luz', cx, 1, 0, 0, 0.83);
    addPiece('mobiliario/poste_luz', cx, 4, 0, 0, -0.83);
  }
  addPiece('mobiliario/semaforo', 4, 1, 0, 0.83, -0.83);
  addPiece('mobiliario/semaforo', 8, 4, 180, -0.83, 0.83);
  addPiece('mobiliario/hidrante', 2, 4, 0, 0.5, 0.83);
  addPiece('mobiliario/lixeira', 6, 4, 0, 0.4, 0.83);
  addPiece('mobiliario/orelhao', 10, 1, 0, 0.5, 0.83);
  addPiece('mobiliario/placa_pare', 8, 7, 0, 0.83, -0.83);
  addPiece('mobiliario/poste_solar', 2, 7, 0, 0, 0.83);
  addPiece('mobiliario/poste_solar', 6, 7, 0, 0, 0.83);
}

function loadModel(name) {
  if (!modelCache.has(name)) {
    modelCache.set(name, new Promise((resolve, reject) => {
      modelLoader.load(`${CITY_ROOT}/${name}.glb`, (gltf) => resolve(gltf.scene), undefined, reject);
    }));
  }
  return modelCache.get(name);
}

function updateLoading(loaded, total, name) {
  const percent = total ? Math.round((loaded / total) * 100) : 0;
  $('loading-fill').style.width = `${percent}%`;
  $('loading-count').textContent = `${percent} %`;
  $('loading-message').textContent = `Lade Downtown Houston (${loaded}/${total}) · ${name}`;
  $('load-status').textContent = `Karte wird geladen ${loaded}/${total}`;
}

async function loadCity() {
  updateLoading(0, 2, 'Downtown Houston');
  const mapModel = await new Promise((resolve, reject) => {
    modelLoader.load(DOWNTOWN_MAP, (gltf) => resolve(gltf.scene), undefined, reject);
  });
  updateLoading(1, 2, 'Downtown Houston');
  mapModel.traverse((object) => {
    if (!object.isMesh) return;
    object.castShadow = true;
    object.receiveShadow = true;
    mapMeshes.push(object);
    let nameOwner = object;
    const names = [];
    while (nameOwner) {
      if (nameOwner.name) names.push(nameOwner.name);
      nameOwner = nameOwner.parent;
    }
    if (names.some((name) => /^(Street_|Ground)/.test(name))) streetMeshes.push(object);
  });
  scene.add(mapModel);
  mapModel.updateMatrixWorld(true);
  mapBounds = new THREE.Box3().setFromObject(mapModel);
  mapModel.traverse((object) => {
    if (/^Block_\d+$/.test(object.name)) addObstacle(object);
  });
  const mapCenter = mapBounds.getCenter(new THREE.Vector3());
  player.x = SPAWN_X;
  player.z = SPAWN_Z;
  groundHeight = getStreetHeight(player.x, player.z);

  const carModel = await loadModel('veiculos/carro');
  const carVisual = carModel.clone(true);
  carVisual.rotation.y = Math.PI;
  carVisual.scale.setScalar(CITY_SCALE);
  carVisual.traverse((object) => {
    if (object.isMesh) {
      object.castShadow = true;
      object.receiveShadow = true;
    }
  });
  carRoot.add(carVisual);
  updateLoading(2, 2, 'Fahrzeug');
  $('loading').hidden = true;
  $('load-status').textContent = 'Downtown Houston bereit';
}

function addObstacle(instance) {
  instance.updateMatrixWorld(true);
  const bounds = new THREE.Box3().setFromObject(instance);
  if (bounds.isEmpty()) return;
  const center = bounds.getCenter(new THREE.Vector3());
  const size = bounds.getSize(new THREE.Vector3());
  obstacles.push({
    x: center.x,
    z: center.z,
    halfX: Math.max(size.x * 0.46, 0.6),
    halfZ: Math.max(size.z * 0.46, 0.6),
  });
}

function resize() {
  const width = window.innerWidth;
  const height = window.innerHeight;
  renderer.setSize(width, height, false);
  camera.aspect = width / height;
  camera.updateProjectionMatrix();
}

window.addEventListener('resize', resize);
resize();

function isBlocked(x, z) {
  if (mapBounds) {
    const padding = 8;
    if (x < mapBounds.min.x + padding || x > mapBounds.max.x - padding
      || z < mapBounds.min.z + padding || z > mapBounds.max.z - padding) return true;
  } else if (Math.abs(x) > 90 || Math.abs(z) > 105) {
    return true;
  }
  return obstacles.some((obstacle) =>
    Math.abs(x - obstacle.x) < obstacle.halfX + 1.15
    && Math.abs(z - obstacle.z) < obstacle.halfZ + 1.9);
}

const streetRaycaster = new THREE.Raycaster();
const streetRayOrigin = new THREE.Vector3();
const streetRayDirection = new THREE.Vector3(0, -1, 0);

function getStreetHeight(x, z) {
  if (!mapMeshes.length) return groundHeight;
  streetRayOrigin.set(x, 1000, z);
  streetRaycaster.set(streetRayOrigin, streetRayDirection);
  streetRaycaster.far = 2000;
  mapMeshes.forEach((mesh) => mesh.updateMatrixWorld(true));
  const hit = streetRaycaster.intersectObjects(mapMeshes, false)[0];
  if (!hit) {
    return groundHeight;
  }
  return hit.point.y;
}

function updateDriving(dt) {
  if (player.paused || !$('loading').hidden) return;
  const forward = keys.has('KeyW') || keys.has('ArrowUp');
  const reverse = keys.has('KeyS') || keys.has('ArrowDown');
  const steerInput = (keys.has('KeyA') || keys.has('ArrowLeft') ? 1 : 0)
    - (keys.has('KeyD') || keys.has('ArrowRight') ? 1 : 0);
  player.handbrake = keys.has('Space');

  if (!player.engineOn) {
    player.speed *= Math.max(0, 1 - dt * 1.5);
  } else if (forward) {
    player.speed = Math.min(33, player.speed + 7.2 * dt);
  } else if (reverse) {
    if (player.speed > 0.5) player.speed = Math.max(0, player.speed - 13 * dt);
    else player.speed = Math.max(-8, player.speed - 4.5 * dt);
  } else {
    player.speed *= Math.max(0, 1 - dt * (player.handbrake ? 5 : 0.35));
  }
  if (player.handbrake && Math.abs(player.speed) < 1.5) player.speed = 0;

  player.steer += (steerInput - player.steer) * Math.min(1, dt * 5);
  player.heading += player.steer * player.speed / 3.2 * dt;
  const nextX = player.x + Math.sin(player.heading) * player.speed * dt;
  const nextZ = player.z + Math.cos(player.heading) * player.speed * dt;
  if (isBlocked(nextX, nextZ)) {
    player.speed *= -0.12;
    if (Math.abs(player.speed) < 0.8) player.speed = 0;
  } else {
    player.x = nextX;
    player.z = nextZ;
  }
  groundHeight = 16.135;
}

function updateCamera(dt) {
  carRoot.position.set(player.x, groundHeight, player.z);
  carRoot.rotation.y = player.heading;
  if (player.cameraMode === 1) {
    const heading = player.heading + player.lookYaw;
    camera.position.set(
      player.x + Math.sin(heading) * 0.2,
      groundHeight + 1.2 + player.lookPitch,
      player.z + Math.cos(heading) * 0.2,
    );
    camera.lookAt(
      player.x + Math.sin(heading) * 14,
      groundHeight + 1.1 + player.lookPitch,
      player.z + Math.cos(heading) * 14,
    );
    return;
  }
  const heading = player.heading + player.lookYaw;
  const distance = 10;
  const desired = new THREE.Vector3(
    player.x - Math.sin(heading) * distance,
    groundHeight + 4 + player.lookPitch * 2,
    player.z - Math.cos(heading) * distance,
  );
  camera.position.lerp(desired, Math.min(1, dt * 5));
  camera.lookAt(
    player.x + Math.sin(heading) * 5,
    groundHeight + 1.1 + player.lookPitch,
    player.z + Math.cos(heading) * 5,
  );
}

function updateHud() {
  $('speed').textContent = Math.round(Math.abs(player.speed) * 3.6);
  $('gear').textContent = player.speed < -0.3 ? 'R' : 'D';
  $('engine-state').textContent = player.engineOn ? 'MOTOR AN' : 'MOTOR AUS';
  $('engine-state').classList.toggle('off', !player.engineOn);
}

function drawMap() {
  const canvas = $('map');
  const context = canvas.getContext('2d');
  context.fillStyle = '#172126';
  context.fillRect(0, 0, canvas.width, canvas.height);
  context.strokeStyle = 'rgba(142, 188, 180, .16)';
  context.lineWidth = 1;
  for (let radius = 48; radius < 130; radius += 48) {
    context.beginPath();
    context.arc(canvas.width / 2, canvas.height / 2, radius, 0, Math.PI * 2);
    context.stroke();
  }
  context.strokeStyle = 'rgba(142, 188, 180, .12)';
  context.beginPath();
  context.moveTo(canvas.width / 2, 14);
  context.lineTo(canvas.width / 2, canvas.height - 14);
  context.moveTo(14, canvas.height / 2);
  context.lineTo(canvas.width - 14, canvas.height / 2);
  context.stroke();
  context.fillStyle = '#61c7b4';
  context.font = '700 9px Avenir Next, Segoe UI, sans-serif';
  context.textAlign = 'left';
  context.fillText('DOWNTOWN HOUSTON', 12, 19);
  context.save();
  context.translate(canvas.width / 2, canvas.height / 2);
  context.rotate(-player.heading);
  context.fillStyle = '#fff';
  context.beginPath();
  context.moveTo(0, -8);
  context.lineTo(5, 7);
  context.lineTo(-5, 7);
  context.closePath();
  context.fill();
  context.restore();
}

let lastFrameTime = 0;
function render(timestamp) {
  requestAnimationFrame(render);
  const step = lastFrameTime ? Math.min((timestamp - lastFrameTime) / 1000, 0.05) : 0;
  lastFrameTime = timestamp;
  updateDriving(step);
  updateCamera(step);
  sun.position.set(player.x + 45, 70, player.z + 25);
  sun.target.position.set(player.x, 0, player.z);
  renderer.render(scene, camera);
  updateHud();
  drawMap();
}

function resetCar() {
  if (mapBounds) {
    player.x = SPAWN_X;
    player.z = SPAWN_Z;
    groundHeight = getStreetHeight(player.x, player.z);
  } else {
    player.x = 0;
    player.z = 0;
  }
  player.heading = 0;
  player.speed = 0;
  player.steer = 0;
}

window.addEventListener('keydown', (event) => {
  if (['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'Space'].includes(event.code)) event.preventDefault();
  if (event.code === 'Escape') {
    if (document.pointerLockElement) document.exitPointerLock();
    else player.paused = !player.paused;
    $('load-status').textContent = player.paused ? 'Pausiert · Esc zum Fortsetzen' : 'Stadt bereit · viel Spaß beim Fahren';
    return;
  }
  if (event.repeat) return;
  if (event.code === 'Enter') player.engineOn = !player.engineOn;
  if (event.code === 'KeyC') player.cameraMode = (player.cameraMode + 1) % 2;
  if (event.code === 'KeyN') {
    player.night = !player.night;
    scene.background.set(player.night ? 0x111a32 : 0x9cc8e2);
    scene.fog.color.set(player.night ? 0x111a32 : 0x9cc8e2);
    hemisphere.intensity = player.night ? 0.48 : 1.25;
    sun.intensity = player.night ? 0.32 : 2.1;
  }
  if (event.code === 'KeyR') resetCar();
  keys.add(event.code);
});

window.addEventListener('keyup', (event) => keys.delete(event.code));

let dragging = false;
let lastPointer = null;
const canvas = $('world');
canvas.addEventListener('pointerdown', (event) => {
  if (event.button !== 0) return;
  dragging = true;
  lastPointer = { x: event.clientX, y: event.clientY };
});
window.addEventListener('pointerup', () => {
  dragging = false;
  lastPointer = null;
});
window.addEventListener('pointermove', (event) => {
  if (!dragging || !lastPointer) return;
  const dx = event.clientX - lastPointer.x;
  const dy = event.clientY - lastPointer.y;
  lastPointer = { x: event.clientX, y: event.clientY };
  player.lookYaw -= dx * 0.003;
  player.lookPitch = THREE.MathUtils.clamp(player.lookPitch - dy * 0.002, -0.55, 0.55);
});

requestAnimationFrame(render);
loadCity().catch((error) => {
  console.error('HTL Drive 3 Stadt konnte nicht geladen werden:', error);
  $('loading').hidden = true;
  $('error-screen').hidden = false;
  $('error-message').textContent = error.message || 'Unbekannter Fehler beim Laden der GLB-Modelle.';
});
