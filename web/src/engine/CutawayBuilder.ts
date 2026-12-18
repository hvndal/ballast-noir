import * as THREE from 'three';

export interface TenementSceneHandles {
  archGroup: THREE.Group;
  cutoutGroup: THREE.Group;
  fxGroup: THREE.Group;
  door4APivot: THREE.Group;
  swingCordPivot: THREE.Group;
  bulb4FLight: THREE.SpotLight;
  stairBulbLight: THREE.PointLight;
  deskLampLight: THREE.PointLight;
  exitBulbLight: THREE.PointLight;
  exitBulbMat: THREE.MeshBasicMaterial;
  craneBeaconMat: THREE.MeshBasicMaterial;
  curbLampLight: THREE.SpotLight;
  sedanGroup: THREE.Group;
  headlightSpotL: THREE.SpotLight;
  headlightSpotR: THREE.SpotLight;
  headlightConeMat: THREE.MeshBasicMaterial;
  pagerLedMat: THREE.MeshBasicMaterial;
  snowMesh: THREE.Points;
  snowPositions: Float32Array;
  drawCountSummary: { stairs: number; balusters: number };
}

export function buildTenementDiorama(scene: THREE.Scene): TenementSceneHandles {
  const archGroup = new THREE.Group();
  const cutoutGroup = new THREE.Group();
  const fxGroup = new THREE.Group();
  scene.add(archGroup, cutoutGroup, fxGroup);

  // Materials calibrated for our Sobel + RGB Crosshatch composite shader
  const matPlaster = new THREE.MeshStandardMaterial({ color: 0xbcb6aa, roughness: 0.92, metalness: 0.04 });
  const matWallDark = new THREE.MeshStandardMaterial({ color: 0x56534d, roughness: 0.95, metalness: 0.05 });
  const matWoodFloor = new THREE.MeshStandardMaterial({ color: 0x8d8578, roughness: 0.85, metalness: 0.06 });
  const matConcrete = new THREE.MeshStandardMaterial({ color: 0x99958c, roughness: 0.9, metalness: 0.08 });
  const matIron = new THREE.MeshStandardMaterial({ color: 0x26262a, roughness: 0.55, metalness: 0.45 });
  const matCutawayBlack = new THREE.MeshBasicMaterial({ color: 0x09090b });
  const matWetCurb = new THREE.MeshStandardMaterial({ color: 0x454a52, roughness: 0.35, metalness: 0.25 });
  const matOxbloodSolid = new THREE.MeshBasicMaterial({ color: 0x9c2626 });

  const addArchBox = (
    w: number,
    h: number,
    d: number,
    x: number,
    y: number,
    z: number,
    mat: THREE.Material = matPlaster,
    cast = true,
    recv = true
  ) => {
    const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat);
    m.position.set(x, y, z);
    m.castShadow = cast;
    m.receiveShadow = recv;
    archGroup.add(m);
    return m;
  };

  // Balanced silver-halide fill so architectural crosshatching & 2D cutouts hold clean ink detail between practical lamps
  scene.add(new THREE.AmbientLight(0xdcdde2, 0.54));
  const hemi = new THREE.HemisphereLight(0xf0f2f6, 0x26262a, 0.48);
  scene.add(hemi);
  const rimKey = new THREE.DirectionalLight(0xf4f5f8, 0.42);
  rimKey.position.set(-4, 14, 12);
  scene.add(rimKey);

  // =========================================================================
  // 1. CUTAWAY STRUCTURAL SHELL (4-Story Cross-Section Framing)
  // =========================================================================
  // Lower opaque apartment cutaway floors (1-3) under Room 4A & 4F Landing
  addArchBox(14.6, 11.75, 3.6, 7.1, 5.88, -0.05, matCutawayBlack, false, false);
  // Subtle sunken brick facade bay moldings on cutaway face so it reads as architecture
  for (let fl = 0; fl < 3; fl++) {
    for (let bay = 0; bay < 3; bay++) {
      addArchBox(1.8, 2.2, 0.12, 2.4 + bay * 4.1, 2.1 + fl * 3.7, 1.76, matWallDark, false, true);
    }
  }
  // Cutaway slab roof & left outer brick wall
  addArchBox(0.45, 16.0, 4.2, -0.25, 7.8, 0.0, matCutawayBlack, true, true);
  addArchBox(22.4, 0.45, 4.2, 10.75, 15.65, 0.0, matCutawayBlack, false, false);

  // =========================================================================
  // 2. ZONE 1 — ROOM 4A (X: 0..9m, Y: 12.0m)
  // =========================================================================
  addArchBox(9.2, 0.24, 4.2, 4.5, 11.88, 0.0, matWoodFloor, false, true);
  // Rear wall broken around the 6-pane frosted window (X 3.6..6.1, Y 13.0..14.75)
  addArchBox(3.7, 3.6, 0.3, 1.8, 13.75, -1.9, matPlaster, false, true);
  addArchBox(3.2, 3.6, 0.3, 7.6, 13.75, -1.9, matPlaster, false, true);
  addArchBox(2.7, 1.1, 0.3, 4.85, 12.45, -1.9, matPlaster, false, true);
  addArchBox(2.7, 0.85, 0.3, 4.85, 15.1, -1.9, matPlaster, false, true);

  // 6-Pane Window Frame + Mullions + Sill (opening onto outside night cranes!)
  const winGroup = new THREE.Group();
  winGroup.position.set(4.85, 13.85, -1.86);
  const frameMat = matIron;
  for (const mx of [-0.42, 0.42, -1.25, 1.25]) {
    const mullion = new THREE.Mesh(new THREE.BoxGeometry(0.06, 1.72, 0.14), frameMat);
    mullion.position.x = mx;
    winGroup.add(mullion);
  }
  for (const my of [-0.84, 0.0, 0.84]) {
    const rail = new THREE.Mesh(new THREE.BoxGeometry(2.56, 0.06, 0.14), frameMat);
    rail.position.y = my;
    winGroup.add(rail);
  }
  const sill = new THREE.Mesh(new THREE.BoxGeometry(2.76, 0.1, 0.34), matConcrete);
  sill.position.set(0, -0.88, 0.12);
  winGroup.add(sill);
  archGroup.add(winGroup);

  // Room 4A Hero Furniture Geometry (Bathroom Mirror, Radiator, Iron Bed, Desk)
  // Bathroom mirror frame + sink porcelain shelf + tiny oxblood pager LED pin
  addArchBox(0.95, 1.32, 0.1, 1.2, 13.55, -1.7, matIron, true, true);
  addArchBox(0.78, 1.14, 0.08, 1.2, 13.55, -1.66, matPlaster, false, true);
  addArchBox(1.05, 0.16, 0.48, 1.2, 12.78, -1.5, matConcrete, true, true);
  const pagerLed = new THREE.Mesh(new THREE.BoxGeometry(0.07, 0.07, 0.08), matOxbloodSolid);
  pagerLed.position.set(1.52, 12.9, -1.42);
  const pagerLedMat = matOxbloodSolid;
  archGroup.add(pagerLed);

  // Mirror/Bed Sconce Light so Bathroom Mirror, Bed, and Radiator carve crisp ink relief
  const roomLeftLight = new THREE.PointLight(0xf6f6f6, 36, 12, 0.85);
  roomLeftLight.position.set(2.3, 14.1, -0.45);
  scene.add(roomLeftLight);

  // Cast-iron radiator fins beneath window
  for (let i = 0; i < 8; i++) {
    addArchBox(0.09, 0.68, 0.36, 4.35 + i * 0.14, 12.35, -1.55, matIron, true, true);
  }
  // Unmade iron bed
  addArchBox(1.85, 0.42, 1.15, 3.2, 12.22, -1.15, matConcrete, true, true);
  addArchBox(0.08, 1.05, 1.18, 2.28, 12.52, -1.15, matIron, true, true);
  addArchBox(0.08, 0.78, 1.18, 4.12, 12.38, -1.15, matIron, true, true);
  // Writing desk + pure neutral silver-white banker lamp
  addArchBox(1.6, 0.1, 0.9, 6.8, 12.74, -1.25, matWoodFloor, true, true);
  addArchBox(0.14, 0.74, 0.85, 6.1, 12.37, -1.25, matIron, true, true);
  addArchBox(0.14, 0.74, 0.85, 7.5, 12.37, -1.25, matIron, true, true);
  addArchBox(0.28, 0.12, 0.28, 7.22, 13.05, -1.2, matPlaster, false, false);

  const deskLampLight = new THREE.PointLight(0xf6f6f6, 38, 11, 0.9);
  deskLampLight.position.set(7.1, 13.55, -0.5);
  scene.add(deskLampLight);

  // Partition Wall between Room 4A & 4F Landing + Hinged 3D Door 4A (at X=8.95)
  addArchBox(0.26, 3.6, 1.4, 8.95, 13.8, -1.3, matPlaster, true, true);
  addArchBox(0.26, 1.25, 2.7, 8.95, 14.95, 0.1, matPlaster, true, true);
  const door4APivot = new THREE.Group();
  door4APivot.position.set(8.95, 12.0, -0.62);
  const doorPanel = new THREE.Mesh(new THREE.BoxGeometry(0.12, 2.28, 1.28), matWallDark);
  doorPanel.position.set(0, 1.18, 0.64);
  doorPanel.castShadow = true;
  doorPanel.receiveShadow = true;
  const doorKnob = new THREE.Mesh(new THREE.BoxGeometry(0.18, 0.08, 0.08), matPlaster);
  doorKnob.position.set(0, 1.1, 1.12);
  door4APivot.add(doorPanel, doorKnob);
  archGroup.add(door4APivot);

  // =========================================================================
  // 3. ZONE 2A — 4TH-FLOOR LANDING & SWINGING BARE BULB (X: 9..14.5m, Y: 12m)
  // =========================================================================
  addArchBox(5.6, 0.24, 4.2, 11.75, 11.88, 0.0, matConcrete, false, true);
  addArchBox(5.6, 3.6, 0.28, 11.75, 13.75, -1.9, matPlaster, false, true);

  // Wall-Mounted Rotary Telephone + 3 tiny oxblood tally marks behind handset cradle
  addArchBox(0.36, 0.48, 0.16, 12.5, 13.45, -1.72, matIron, true, true);
  addArchBox(0.56, 0.14, 0.14, 12.5, 13.72, -1.64, matIron, true, true);
  for (let i = -1; i <= 1; i++) {
    const tally = new THREE.Mesh(new THREE.BoxGeometry(0.025, 0.18, 0.03), matOxbloodSolid);
    tally.position.set(12.5 + i * 0.06, 13.45, -1.62);
    archGroup.add(tally);
  }

  // Swinging 40W Ceiling Cord & Neutral SpotLight illuminating 4F & Flight 4 stairs
  const swingCordPivot = new THREE.Group();
  swingCordPivot.position.set(12.2, 15.35, 0.05);
  const cord = new THREE.Mesh(new THREE.BoxGeometry(0.04, 0.95, 0.04), matIron);
  cord.position.y = -0.48;
  const bulbHead = new THREE.Mesh(new THREE.SphereGeometry(0.11, 10, 10), new THREE.MeshBasicMaterial({ color: 0xf4f4f4 }));
  bulbHead.position.y = -0.98;
  swingCordPivot.add(cord, bulbHead);

  const bulb4FLight = new THREE.SpotLight(0xf6f6f6, 95, 24, 0.9, 0.65, 0.85);
  bulb4FLight.position.set(0, -0.98, 0);
  bulb4FLight.castShadow = true;
  bulb4FLight.shadow.mapSize.set(1024, 1024);
  bulb4FLight.shadow.bias = -0.0005;
  bulb4FLight.target.position.set(1.6, -4.4, 0.0);
  swingCordPivot.add(bulb4FLight, bulb4FLight.target);
  scene.add(swingCordPivot);

  // Gentle Flight 4 stair fill (low intensity so Herman's dark coat stays bold ink black)
  const stairTopLight = new THREE.PointLight(0xf4f4f4, 16, 15, 1.1);
  stairTopLight.position.set(16.8, 12.2, 1.8);
  scene.add(stairTopLight);

  // =========================================================================
  // 4. ZONE 2B — 4-FLIGHT ZIGZAG CONCRETE STAIRWELL (Y: 12.0m -> 0.0m, 54 INSTANCED STEPS!)
  // =========================================================================
  // Rear stairwell tower wall (with 2F storm window opening at X 16..18, Y 6.8..8.2)
  addArchBox(7.8, 16.0, 0.3, 18.2, 7.8, -1.9, matWallDark, false, true);
  // Right outer stair shaft wall (above Vestibule entry archway)
  addArchBox(0.35, 12.2, 4.2, 21.8, 9.65, 0.0, matCutawayBlack, true, true);

  // 3 Concrete Switchback Landings at Y=9m, Y=6m, Y=3m
  addArchBox(1.8, 0.24, 3.6, 20.4, 8.88, -0.1, matConcrete, true, true);
  addArchBox(1.8, 0.24, 3.6, 14.3, 5.88, -0.1, matConcrete, true, true);
  addArchBox(1.8, 0.24, 3.6, 20.4, 2.88, -0.1, matConcrete, true, true);

  // 54 Instanced Concrete Stair Treads (1 single GPU draw call!)
  const stepGeom = new THREE.BoxGeometry(0.42, 0.22, 1.38);
  const stepsInst = new THREE.InstancedMesh(stepGeom, matConcrete, 54);
  stepsInst.castShadow = true;
  stepsInst.receiveShadow = true;

  // 120 Instanced Wrought-Iron Balusters (1 single GPU draw call!)
  const balusterGeom = new THREE.BoxGeometry(0.045, 0.92, 0.045);
  const balustersInst = new THREE.InstancedMesh(balusterGeom, matIron, 120);
  balustersInst.castShadow = true;

  const dummy = new THREE.Object3D();
  let stepIdx = 0;
  let balIdx = 0;

  const populateFlight = (
    count: number,
    x0: number,
    x1: number,
    y0: number,
    y1: number,
    zCenter: number,
    railZ: number
  ) => {
    for (let i = 0; i < count; i++) {
      const t = (i + 0.5) / count;
      const sx = x0 + (x1 - x0) * t;
      const sy = y0 + (y1 - y0) * t - 0.11;
      dummy.position.set(sx, sy, zCenter);
      dummy.rotation.set(0, 0, 0);
      dummy.updateMatrix();
      if (stepIdx < 54) stepsInst.setMatrixAt(stepIdx++, dummy.matrix);

      // Place slender vertical iron balusters along foreground edge so Flight 3 walks BEHIND them!
      if (i % 1 === 0 && balIdx < 120) {
        dummy.position.set(sx, sy + 0.52, railZ);
        dummy.updateMatrix();
        balustersInst.setMatrixAt(balIdx++, dummy.matrix);
        // Add second baluster on front stairwell guard for multi-flight layering
        if (balIdx < 120 && zCenter > 0) {
          dummy.position.set(sx, sy + 0.52, -0.15);
          dummy.updateMatrix();
          balustersInst.setMatrixAt(balIdx++, dummy.matrix);
        }
      }
    }

    // Continuous sloped iron handrail beam
    const dx = x1 - x0;
    const dy = y1 - y0;
    const len = Math.sqrt(dx * dx + dy * dy);
    const angle = Math.atan2(dy, dx);
    const rail = new THREE.Mesh(new THREE.BoxGeometry(len + 0.3, 0.075, 0.085), matIron);
    rail.position.set((x0 + x1) * 0.5, (y0 + y1) * 0.5 + 0.92, railZ);
    rail.rotation.z = angle;
    rail.castShadow = true;
    archGroup.add(rail);
  };

  // Flight 4: 14 steps down from 4F Landing (X 14.5 -> 19.3, Y 12 -> 9, Z +0.62)
  populateFlight(14, 14.5, 19.3, 12.0, 9.0, 0.62, 1.24);
  // Flight 3: 13 steps down at rear wall (X 19.3 -> 14.5, Y 9 -> 6, Z -0.92 -> behind center/front rails!)
  populateFlight(13, 19.3, 14.5, 9.0, 6.0, -0.92, -0.22);
  // Flight 2: 14 steps down front cutaway (X 14.5 -> 19.3, Y 6 -> 3, Z +0.62)
  populateFlight(14, 14.5, 19.3, 6.0, 3.0, 0.62, 1.24);
  // Flight 1: 13 steps down into Vestibule (X 19.5 -> 22.5, Y 3 -> 0, Z -0.15)
  populateFlight(13, 19.5, 22.5, 3.0, 0.0, -0.15, 0.55);

  stepsInst.count = stepIdx;
  stepsInst.instanceMatrix.needsUpdate = true;
  balustersInst.count = balIdx;
  balustersInst.instanceMatrix.needsUpdate = true;
  archGroup.add(stepsInst, balustersInst);

  // Mid-Stairwell Caged Lamp at Y=7.6m (pure neutral silver-white)
  const stairCage = new THREE.Mesh(new THREE.SphereGeometry(0.12, 8, 8), new THREE.MeshBasicMaterial({ color: 0xf4f4f4 }));
  stairCage.position.set(17.1, 7.6, 0.25);
  archGroup.add(stairCage);
  const stairBulbLight = new THREE.PointLight(0xf6f6f6, 72, 20, 0.85);
  stairBulbLight.position.set(17.1, 7.5, 0.25);
  scene.add(stairBulbLight);

  // =========================================================================
  // 5. ZONE 3A — GROUND VESTIBULE, STEALTH PILLAR & OXBLOOD EXIT BULB
  // =========================================================================
  addArchBox(7.4, 0.26, 4.2, 26.0, -0.13, 0.0, matConcrete, false, true);
  addArchBox(7.4, 3.7, 0.28, 26.0, 1.85, -1.9, matWallDark, false, true);
  addArchBox(7.4, 0.4, 4.2, 26.0, 3.75, 0.0, matCutawayBlack, false, false);

  // Hero Cover Pillar at (24.3, 0, +0.88): Herman physically tucks BEHIND it (Z +0.28 < +0.88)!
  addArchBox(0.68, 3.65, 0.56, 24.3, 1.82, 0.88, matConcrete, true, true);

  // Brass Mailbox Bank + Box 4A with protruding oxblood wax envelope
  addArchBox(1.85, 1.35, 0.36, 26.6, 1.65, -1.62, matIron, true, true);
  const box4A = new THREE.Mesh(new THREE.BoxGeometry(0.32, 0.08, 0.24), matOxbloodSolid);
  box4A.position.set(26.6, 1.72, -1.36);
  archGroup.add(box4A);

  // Frosted Glass Street Door Frame at X=29.2
  addArchBox(0.18, 3.6, 1.2, 29.2, 1.85, -1.3, matIron, true, true);
  addArchBox(0.18, 1.2, 4.0, 29.2, 3.05, 0.0, matIron, true, true);
  const glassMat = new THREE.MeshStandardMaterial({ color: 0x9aa2aa, transparent: true, opacity: 0.32, roughness: 0.25 });
  const glassDoor = new THREE.Mesh(new THREE.BoxGeometry(0.08, 2.35, 1.65), glassMat);
  glassDoor.position.set(29.2, 1.18, 0.05);
  archGroup.add(glassDoor);

  // Surging Oxblood Exit Bulb Overhead (STRICTLY pure red material/light for red exit glow)
  const exitBulbMat = new THREE.MeshBasicMaterial({ color: 0xc22b2b });
  const exitBulbMesh = new THREE.Mesh(new THREE.SphereGeometry(0.15, 10, 10), exitBulbMat);
  exitBulbMesh.position.set(28.3, 3.15, 0.0);
  archGroup.add(exitBulbMesh);
  const exitBulbLight = new THREE.PointLight(0xb82222, 32, 9, 1.1);
  exitBulbLight.position.set(28.3, 3.05, 0.0);
  scene.add(exitBulbLight);

  // =========================================================================
  // 6. ZONE 3B — STOOP STEPS, SNOW CURB & FAR BERTH 14 GANTRY CRANES
  // =========================================================================
  // 2 Climbable Granite Stoop Steps (X 29.5 -> 30.3, Y 0 -> -0.35)
  addArchBox(0.55, 0.22, 2.2, 29.75, -0.11, 0.15, matConcrete, true, true);
  addArchBox(0.55, 0.22, 2.2, 30.2, -0.28, 0.15, matConcrete, true, true);
  // Icy Wet Curb Roadway & Pier Edge
  addArchBox(22.0, 0.4, 9.0, 40.5, -0.55, 0.6, matWetCurb, false, true);
  addArchBox(0.45, 0.55, 0.45, 34.0, -0.08, 0.85, matIron, true, true); // Dock Bollard 1
  addArchBox(0.45, 0.55, 0.45, 39.2, -0.08, 0.85, matIron, true, true); // Dock Bollard 2

  // Wrought-Iron Curb Streetlamp at X=35.8, Y=4.85 (Pure neutral silver-white illuminating Dog, Herman, & Curb!)
  addArchBox(0.16, 5.2, 0.16, 35.8, 2.25, -0.8, matIron, true, true);
  addArchBox(0.7, 0.12, 0.14, 35.55, 4.82, -0.6, matIron, true, true);
  const streetGlobe = new THREE.Mesh(new THREE.SphereGeometry(0.18, 10, 10), new THREE.MeshBasicMaterial({ color: 0xf4f4f4 }));
  streetGlobe.position.set(35.35, 4.65, -0.5);
  archGroup.add(streetGlobe);

  const curbLampLight = new THREE.SpotLight(0xf6f6f6, 150, 26, 1.05, 0.68, 0.85);
  curbLampLight.position.set(35.35, 4.6, -0.45);
  curbLampLight.castShadow = true;
  curbLampLight.shadow.mapSize.set(1024, 1024);
  curbLampLight.target.position.set(35.2, -0.35, 0.1);
  scene.add(curbLampLight, curbLampLight.target);

  // Far Berth 14 Gantry Cranes (visible both from Room 4A Window AND Street Curb!)
  const craneBeaconMat = new THREE.MeshBasicMaterial({ color: 0xc22828 });
  const buildCrane = (cx: number, cy: number, cz: number, scale = 1.0) => {
    const cg = new THREE.Group();
    cg.position.set(cx, cy, cz);
    cg.scale.setScalar(scale);
    const tower = new THREE.Mesh(new THREE.BoxGeometry(1.1, 14, 1.1), matCutawayBlack);
    tower.position.y = 7;
    const jib = new THREE.Mesh(new THREE.BoxGeometry(10.5, 0.65, 0.7), matCutawayBlack);
    jib.position.set(-2.5, 13.8, 0);
    jib.rotation.z = 0.24;
    const cab = new THREE.Mesh(new THREE.BoxGeometry(2.1, 1.5, 1.5), matIron);
    cab.position.set(0.3, 10.6, 0);
    const cable = new THREE.Mesh(new THREE.BoxGeometry(0.1, 5.5, 0.1), matIron);
    cable.position.set(-6.8, 9.6, 0);
    const beacon = new THREE.Mesh(new THREE.SphereGeometry(0.24, 8, 8), craneBeaconMat);
    beacon.position.set(-7.1, 14.9, 0.4);
    cg.add(tower, jib, cab, cable, beacon);
    archGroup.add(cg);
  };
  // Crane A positioned behind Room 4A's 6-pane window (X~5.2, Z=-18) + Main Berth 14 Cranes east (X~47..53, Z=-14)
  buildCrane(5.4, 3.0, -18.5, 0.92);
  buildCrane(47.5, -0.5, -13.5, 1.15);
  buildCrane(53.0, -0.5, -18.0, 0.95);

  // =========================================================================
  // 7. UNMARKED PORT AUTHORITY SEDAN + FLOOR-CLIPPED VOLUMETRIC HEADLIGHT CONES
  // =========================================================================
  const sedanGroup = new THREE.Group();
  sedanGroup.position.set(36.0, 0.55, 2.7);
  const headlightConeMat = new THREE.ShaderMaterial({
    uniforms: { uOpacity: { value: 0.26 } },
    vertexShader: /* glsl */ `
      varying vec3 vWorldPos;
      varying vec3 vNormalView;
      varying vec3 vViewDir;
      varying float vRadial;
      void main() {
        vec4 wp = modelMatrix * vec4(position, 1.0);
        vWorldPos = wp.xyz;
        vec4 mv = modelViewMatrix * vec4(position, 1.0);
        vNormalView = normalize(normalMatrix * normal);
        vViewDir = normalize(-mv.xyz);
        vRadial = uv.y;
        gl_Position = projectionMatrix * mv;
      }
    `,
    fragmentShader: /* glsl */ `
      uniform float uOpacity;
      varying vec3 vWorldPos;
      varying vec3 vNormalView;
      varying vec3 vViewDir;
      varying float vRadial;
      void main() {
        // Clip cleanly at vestibule floor level so zero cone geometry hangs over lower cutaway!
        if (vWorldPos.y < 0.02) discard;
        float fres = pow(abs(dot(normalize(vNormalView), normalize(vViewDir))), 1.75);
        float beamFade = smoothstep(0.05, 0.95, 1.0 - vRadial) * fres;
        gl_FragColor = vec4(0.95, 0.95, 0.96, beamFade * uOpacity);
      }
    `,
    transparent: true,
    blending: THREE.AdditiveBlending,
    depthWrite: false,
    side: THREE.DoubleSide,
  }) as unknown as THREE.MeshBasicMaterial;

  const buildCone = (zOff: number) => {
    const geom = new THREE.ConeGeometry(1.15, 6.8, 16, 1, true);
    geom.translate(0, -3.4, 0);
    geom.rotateZ(-Math.PI * 0.5);
    const mesh = new THREE.Mesh(geom, headlightConeMat);
    mesh.position.set(-1.6, 0.12, zOff);
    mesh.rotation.y = 0.36; // Slanted inward through vestibule frosted glass!
    return mesh;
  };
  sedanGroup.add(buildCone(-0.55), buildCone(0.55));

  const headlightSpotL = new THREE.SpotLight(0xf6f6f6, 95, 18, 0.46, 0.65, 0.95);
  headlightSpotL.position.set(-1.6, 0.4, -0.4);
  headlightSpotL.target.position.set(-8.5, 0.0, -2.5);
  const headlightSpotR = new THREE.SpotLight(0xf6f6f6, 95, 18, 0.46, 0.65, 0.95);
  headlightSpotR.position.set(-1.6, 0.4, 0.4);
  headlightSpotR.target.position.set(-8.5, 0.0, -1.8);
  sedanGroup.add(headlightSpotL, headlightSpotL.target, headlightSpotR, headlightSpotR.target);
  fxGroup.add(sedanGroup);

  // =========================================================================
  // 8. 600 INSTANCED 3D WINTER SNOWFLAKES (1 Single GPU Draw Call!)
  // =========================================================================
  const snowCount = 600;
  const snowPositions = new Float32Array(snowCount * 3);
  for (let i = 0; i < snowCount; i++) {
    // Cluster outside Room 4A window (Z -3..-14) and across Zone 3B Curb (X 28..52)
    if (i < 180) {
      snowPositions[i * 3] = 0.5 + Math.random() * 14.0;
      snowPositions[i * 3 + 1] = 11.0 + Math.random() * 6.0;
      snowPositions[i * 3 + 2] = -3.2 - Math.random() * 9.0;
    } else {
      snowPositions[i * 3] = 28.5 + Math.random() * 24.0;
      snowPositions[i * 3 + 1] = -0.3 + Math.random() * 11.0;
      snowPositions[i * 3 + 2] = -4.0 + Math.random() * 8.5;
    }
  }
  const snowGeom = new THREE.BufferGeometry();
  snowGeom.setAttribute('position', new THREE.BufferAttribute(snowPositions, 3));
  const snowMat = new THREE.PointsMaterial({ color: 0xebeef4, size: 0.095, transparent: true, opacity: 0.78 });
  const snowMesh = new THREE.Points(snowGeom, snowMat);
  fxGroup.add(snowMesh);

  return {
    archGroup,
    cutoutGroup,
    fxGroup,
    door4APivot,
    swingCordPivot,
    bulb4FLight,
    stairBulbLight,
    deskLampLight,
    exitBulbLight,
    exitBulbMat,
    craneBeaconMat,
    curbLampLight,
    sedanGroup,
    headlightSpotL,
    headlightSpotR,
    headlightConeMat,
    pagerLedMat,
    snowMesh,
    snowPositions,
    drawCountSummary: { stairs: stepIdx, balusters: balIdx },
  };
}
