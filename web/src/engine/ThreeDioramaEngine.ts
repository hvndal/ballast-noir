import * as THREE from 'three';
import { buildTenementDiorama, type TenementSceneHandles } from './CutawayBuilder';
import {
  ClutPaletteController,
  createNoirCompositeMaterial,
  createNormalDepthOverrideMaterial,
} from './NoirInkPass';
import {
  HOTSPOTS,
  NAV_MAX_DIST,
  NAV_MIN_DIST,
  findNearestSplineDist,
  sampleNavSpline,
  type HotspotDef,
  type SplineSample,
} from './tenementLayout';
import type { AccessibilitySettings } from '../state/gameReducer';
import type { NoirAudioEngine } from '../audio/NoirAudioEngine';

export interface SoundRingEvent {
  id: number;
  screenX: number;
  screenY: number;
  label: string;
  oxblood: boolean;
  progress: number; // 0..1
}

export type HermanGait = 'idle' | 'creep' | 'crouch' | 'walk' | 'hurry' | 'stairs';
export type HermanContextPose = 'none' | 'ledger' | 'phone' | 'revolver' | 'reach';

interface HermanPoseMeta {
  url: string;
  aspect: number;
  worldH: number;
  baseFacing: 1 | -1;
}

const HERMAN_POSE_META: Record<string, HermanPoseMeta> = {
  f0: { url: './assets/cooked/herman_f0.webp', aspect: 0.246, worldH: 1.82, baseFacing: 1 },
  f1: { url: './assets/cooked/herman_f1.webp', aspect: 0.515, worldH: 1.82, baseFacing: 1 },
  f2: { url: './assets/cooked/herman_f2.webp', aspect: 0.278, worldH: 1.82, baseFacing: 1 },
  f3: { url: './assets/cooked/herman_f3.webp', aspect: 0.519, worldH: 1.82, baseFacing: 1 },
  f4: { url: './assets/cooked/herman_f4.webp', aspect: 0.433, worldH: 1.82, baseFacing: 1 },
  f5: { url: './assets/cooked/herman_f5.webp', aspect: 0.337, worldH: 1.82, baseFacing: 1 },
  stair_down: { url: './assets/cooked/herman_stair_down.webp', aspect: 0.346, worldH: 1.82, baseFacing: 1 },
  stair_up: { url: './assets/cooked/herman_stair_up.webp', aspect: 0.435, worldH: 1.82, baseFacing: 1 },
  creep: { url: './assets/cooked/herman_creep.webp', aspect: 0.541, worldH: 1.82, baseFacing: 1 },
  watch: { url: './assets/cooked/herman_watch.webp', aspect: 0.333, worldH: 1.82, baseFacing: 1 },
  reach: { url: './assets/cooked/herman_reach.webp', aspect: 0.444, worldH: 1.82, baseFacing: 1 },
  back: { url: './assets/cooked/herman_back.webp', aspect: 0.380, worldH: 1.82, baseFacing: 1 },
  // Batch 01 Nano Banana 3 Herman sprites
  idle_coat: { url: './assets/cooked/sprites/herman_idle_coat.webp', aspect: 0.314, worldH: 1.84, baseFacing: 1 },
  crouch: { url: './assets/cooked/sprites/herman_boxcar_crouch.webp', aspect: 0.814, worldH: 1.30, baseFacing: 1 },
  flashlight: { url: './assets/cooked/sprites/herman_flashlight_stairs.webp', aspect: 0.561, worldH: 1.82, baseFacing: -1 },
  ledger: { url: './assets/cooked/sprites/herman_ledger_notes.webp', aspect: 0.329, worldH: 1.84, baseFacing: 1 },
  phone: { url: './assets/cooked/sprites/herman_bakelite_receiver.webp', aspect: 0.305, worldH: 1.84, baseFacing: 1 },
  revolver: { url: './assets/cooked/sprites/herman_revolver_hip.webp', aspect: 0.314, worldH: 1.84, baseFacing: 1 },
  gale: { url: './assets/cooked/sprites/herman_gale_brace.webp', aspect: 0.530, worldH: 1.80, baseFacing: 1 },
};

const HOTSWAP_HERMAN_IDS = [
  'herman_walk_contact_a',
  'herman_walk_pass_a',
  'herman_walk_contact_b',
  'herman_walk_pass_b',
  'herman_hurry_stride',
  'herman_turn_pivot',
  'herman_stair_descend_a',
  'herman_stair_descend_b',
  'herman_stair_ascend_a',
  'herman_stair_ascend_b',
  'herman_crouch_walk',
  'herman_wall_lean',
  'herman_collar_snow',
] as const;

export interface EngineHudSnapshot {
  sample: SplineSample;
  nearestHotspot: HotspotDef | null;
  hotspotsProjected: Array<{ id: string; label: string; sx: number; sy: number; near: boolean; oxblood: boolean }>;
  soundRings: SoundRingEvent[];
  exposedInHeadlights: boolean;
  sedanAlertActive: boolean;
  gait: HermanGait;
  flashlightOn: boolean;
  drawCalls: number;
}

export interface EngineInputState {
  moveAxis: number; // -1..+1
  creepHeld: boolean;
  hurryHeld: boolean;
  crouchHeld: boolean;
  flashlightOn: boolean;
  contextPose: HermanContextPose;
  locked: boolean;
  door4AUnlocked: boolean;
  nadiaCompleted: boolean;
  berth14Route: 'coal_steps' | 'lighted_quay';
  forceSweepAudit: boolean;
  forceSpliceAudit: boolean;
  settings: AccessibilitySettings;
}

export class ThreeDioramaEngine {
  private readonly container: HTMLElement;
  private readonly audio: NoirAudioEngine;
  private readonly renderer: THREE.WebGLRenderer;
  private readonly scene = new THREE.Scene();
  private readonly camera: THREE.PerspectiveCamera;
  private readonly handles: TenementSceneHandles;

  // Dual Render Targets for Sobel + Laplacian Ink Pass
  private rtLit: THREE.WebGLRenderTarget;
  private rtNormalDepth: THREE.WebGLRenderTarget;
  private readonly ndOverride = createNormalDepthOverrideMaterial();
  private readonly clut = new ClutPaletteController();
  private compositeScene = new THREE.Scene();
  private compositeCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  private compositeMat: THREE.ShaderMaterial;

  // Half-billboarded 2D ink cutout sprites & per-pose metadata
  private readonly hermanTextures: Record<string, THREE.Texture> = {};
  private readonly hermanPoseMeta: Record<string, HermanPoseMeta> = { ...HERMAN_POSE_META };
  private readonly hermanSprite: THREE.Mesh;
  private readonly hermanMat: THREE.MeshStandardMaterial;
  private readonly hermanSilhouetteMat: THREE.MeshBasicMaterial;
  private readonly kowalBootsSprite: THREE.Mesh;
  private readonly dogCutout: THREE.Mesh;
  private readonly sedanCutout: THREE.Mesh;

  // Brass Harbor Flashlight (castShadow = false, 0 extra draw calls) & Floor Target Reticle
  private readonly flashlightSpot: THREE.SpotLight;
  private readonly flashlightTarget: THREE.Object3D;
  private flashlightIntensity = 0;
  private readonly walkReticle: THREE.Mesh;

  // Winter bootprints & breath puffs
  private readonly bootprints: Array<{ x: number; y: number; z: number; alpha: number; mesh: THREE.Mesh }> = [];
  private readonly breathPuffs: Array<{ x: number; y: number; z: number; vx: number; vy: number; age: number; mesh: THREE.Mesh }> = [];
  private dogBreathTimer = 0;
  private hermanBreathTimer = 0;

  // Reusable projection scratch vector (zero per-frame allocations)
  private readonly tempV = new THREE.Vector3();

  // Locomotion & Camera state
  public pathDist = 3.6;
  private clickTargetDist: number | null = null;
  private clickTargetHurry = false;
  private facing: 1 | -1 = 1;
  private turnVisualScaleX = 1;
  private stepSquash = 0;
  private idleSeconds = 0;
  private interactPoseTimer = 0;
  private velocity = 0;
  private strideAccum = 0;
  private lastStepIndex = -1;
  private camX = 3.6;
  private camY = 13.1;
  private camZ = 11.4;
  private camFov = 34.0;
  private spliceTimer = 0; // >0 while 0.88s film splice runs
  private sedanCycleTime = 0; // 0..14s patrol loop
  private exposureAccumMs = 0;
  private cameraRecoil = 0;
  private door4AAngle = 0;
  private lastTime = performance.now();
  private rafId = 0;
  private ringCounter = 0;
  private activeRings: Array<{ id: number; worldPos: THREE.Vector3; label: string; oxblood: boolean; age: number; life: number }> = [];

  private inputState: EngineInputState;
  private onHudSync: (snap: EngineHudSnapshot) => void;
  private onSplineMoved: (dist: number) => void;
  private onCaughtByHeadlights: () => void;
  private onReachedCurbExit: () => void;
  private onAutoTriggerNadia: () => void;
  private lastUiSyncTs = 0;
  private exitTriggered = false;
  private nadiaAutoTriggered = false;

  constructor(
    container: HTMLElement,
    audio: NoirAudioEngine,
    initialDist: number,
    initialInput: EngineInputState,
    callbacks: {
      onHudSync: (snap: EngineHudSnapshot) => void;
      onSplineMoved: (dist: number) => void;
      onCaughtByHeadlights: () => void;
      onReachedCurbExit: () => void;
      onAutoTriggerNadia: () => void;
    }
  ) {
    this.container = container;
    this.audio = audio;
    this.pathDist = initialDist;
    this.inputState = initialInput;
    this.onHudSync = callbacks.onHudSync;
    this.onSplineMoved = callbacks.onSplineMoved;
    this.onCaughtByHeadlights = callbacks.onCaughtByHeadlights;
    this.onReachedCurbExit = callbacks.onReachedCurbExit;
    this.onAutoTriggerNadia = callbacks.onAutoTriggerNadia;

    const w = Math.max(320, container.clientWidth);
    const h = Math.max(240, container.clientHeight);
    const dpr = Math.min(window.devicePixelRatio || 1, 2.0);

    this.renderer = new THREE.WebGLRenderer({ antialias: false, powerPreference: 'high-performance' });
    this.renderer.setSize(w, h, false);
    this.renderer.setPixelRatio(dpr);
    this.renderer.shadowMap.enabled = true;
    this.renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    this.renderer.domElement.style.width = '100%';
    this.renderer.domElement.style.height = '100%';
    this.renderer.domElement.style.display = 'block';
    container.appendChild(this.renderer.domElement);

    this.camera = new THREE.PerspectiveCamera(34, w / h, 0.5, 110);
    this.scene.background = new THREE.Color(0x0b0b0e);
    this.scene.fog = new THREE.FogExp2(0x0b0b0e, 0.014);

    this.handles = buildTenementDiorama(this.scene);

    // Dual WebGL render targets
    const rtW = Math.max(320, Math.floor(w * dpr));
    const rtH = Math.max(240, Math.floor(h * dpr));
    this.rtLit = new THREE.WebGLRenderTarget(rtW, rtH, { minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter });
    this.rtNormalDepth = new THREE.WebGLRenderTarget(rtW, rtH, {
      type: THREE.HalfFloatType,
      minFilter: THREE.NearestFilter,
      magFilter: THREE.NearestFilter,
    });

    const texLoader = new THREE.TextureLoader();
    const hatchTex = texLoader.load('./assets/cooked/noir_hatch_rgb.png');
    hatchTex.wrapS = THREE.RepeatWrapping;
    hatchTex.wrapT = THREE.RepeatWrapping;
    hatchTex.minFilter = THREE.LinearMipmapLinearFilter;

    this.compositeMat = createNoirCompositeMaterial(
      this.rtLit.texture,
      this.rtNormalDepth.texture,
      hatchTex,
      this.clut.texture
    );
    this.compositeMat.uniforms.uResolution.value.set(rtW, rtH);
    const fsQuad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.compositeMat);
    this.compositeScene.add(fsQuad);

    // Load all 2D Hand-Inked Herman Cutout Textures (anchored strictly at boot soles!)
    for (const [k, meta] of Object.entries(this.hermanPoseMeta)) {
      const t = texLoader.load(meta.url);
      t.colorSpace = THREE.SRGBColorSpace;
      this.hermanTextures[k] = t;
    }

    // Zero-404 progressive hot-swap loader for Priority-1 Herman sprites (#106-#120)
    void this.loadHotSwapHermanSprites(texLoader);

    // Bottom-anchored unit quad so each pose scales to its exact natural aspect ratio!
    const quadGeom = new THREE.PlaneGeometry(1.0, 1.0);
    quadGeom.translate(0, 0.5, 0);
    this.hermanMat = new THREE.MeshStandardMaterial({
      map: this.hermanTextures.idle_coat ?? this.hermanTextures.f0,
      transparent: true,
      alphaTest: 0.42,
      roughness: 0.85,
      side: THREE.DoubleSide,
    });
    this.hermanSilhouetteMat = new THREE.MeshBasicMaterial({
      map: this.hermanTextures.crouch ?? this.hermanTextures.creep,
      color: 0x070709,
      transparent: true,
      alphaTest: 0.42,
      side: THREE.DoubleSide,
    });
    this.hermanSprite = new THREE.Mesh(quadGeom, this.hermanMat);
    const initMeta = this.hermanPoseMeta.idle_coat;
    this.hermanSprite.scale.set(initMeta.worldH * initMeta.aspect, initMeta.worldH, 1);
    this.hermanSprite.rotation.x = -0.19; // Half-billboard toward 22-deg camera!
    this.hermanSprite.castShadow = true;
    this.handles.cutoutGroup.add(this.hermanSprite);

    // Brass Harbor Flashlight (neutral silver-white, castShadow = false -> 0 extra draw calls)
    this.flashlightSpot = new THREE.SpotLight(0xe8eef6, 0, 14, Math.PI * 0.24, 0.58, 1.3);
    this.flashlightSpot.castShadow = false;
    this.flashlightTarget = new THREE.Object3D();
    this.scene.add(this.flashlightSpot);
    this.scene.add(this.flashlightTarget);
    this.flashlightSpot.target = this.flashlightTarget;

    // Diegetic Click-to-Walk Floor Reticle (1 thin monochrome ring, visible only while walking to click)
    const reticleGeom = new THREE.RingGeometry(0.15, 0.21, 20);
    reticleGeom.rotateX(-Math.PI * 0.5);
    this.walkReticle = new THREE.Mesh(
      reticleGeom,
      new THREE.MeshBasicMaterial({
        color: 0xece6d8,
        transparent: true,
        opacity: 0.72,
        side: THREE.DoubleSide,
      })
    );
    this.walkReticle.visible = false;
    this.handles.fxGroup.add(this.walkReticle);

    // Mr. Kowal Door 4A Boots Cutout (subtly behind Door 4A crack)
    const kowalTex = texLoader.load('./assets/cooked/portrait_kowal.webp');
    kowalTex.colorSpace = THREE.SRGBColorSpace;
    const kowalGeom = new THREE.PlaneGeometry(1.1, 1.1);
    kowalGeom.translate(0, 0.55, 0);
    this.kowalBootsSprite = new THREE.Mesh(
      kowalGeom,
      new THREE.MeshStandardMaterial({ map: kowalTex, transparent: true, alphaTest: 0.25, side: THREE.DoubleSide })
    );
    this.kowalBootsSprite.position.set(9.45, 12.0, 0.0);
    this.kowalBootsSprite.rotation.x = -0.18;
    this.handles.cutoutGroup.add(this.kowalBootsSprite);

    // Curb Seated Stray Dog Cutout (X=34.5, Y=-0.35)
    const dogTex = texLoader.load('./assets/cooked/curb_dog.webp');
    dogTex.colorSpace = THREE.SRGBColorSpace;
    const dogGeom = new THREE.PlaneGeometry(1.18, 1.05);
    dogGeom.translate(0, 0.46, 0);
    this.dogCutout = new THREE.Mesh(
      dogGeom,
      new THREE.MeshStandardMaterial({ map: dogTex, transparent: true, alphaTest: 0.42, side: THREE.DoubleSide })
    );
    this.dogCutout.position.set(34.5, -0.35, -0.12);
    this.dogCutout.rotation.x = -0.19;
    this.dogCutout.castShadow = true;
    this.handles.cutoutGroup.add(this.dogCutout);

    // Port Authority Sedan 2D Cutout anchored inside SedanGroup at Z=+2.7
    const sedanTex = texLoader.load('./assets/cooked/port_sedan.webp');
    sedanTex.colorSpace = THREE.SRGBColorSpace;
    const sedanGeom = new THREE.PlaneGeometry(4.4, 1.68);
    sedanGeom.translate(0, 0.22, 0);
    this.sedanCutout = new THREE.Mesh(
      sedanGeom,
      new THREE.MeshStandardMaterial({ map: sedanTex, transparent: true, alphaTest: 0.42, side: THREE.DoubleSide })
    );
    this.sedanCutout.rotation.x = -0.14;
    this.handles.sedanGroup.add(this.sedanCutout);

    // Pool 12 fading curb snow bootprints & 18 breath puffs
    const printGeom = new THREE.PlaneGeometry(0.24, 0.14);
    printGeom.rotateX(-Math.PI * 0.5);
    for (let i = 0; i < 12; i++) {
      const m = new THREE.Mesh(printGeom, new THREE.MeshBasicMaterial({ color: 0x16171a, transparent: true, opacity: 0 }));
      m.position.set(0, -10, 0);
      this.handles.fxGroup.add(m);
      this.bootprints.push({ x: 0, y: 0, z: 0, alpha: 0, mesh: m });
    }
    const puffGeom = new THREE.SphereGeometry(0.08, 6, 6);
    for (let i = 0; i < 18; i++) {
      const m = new THREE.Mesh(puffGeom, new THREE.MeshBasicMaterial({ color: 0xebeff4, transparent: true, opacity: 0 }));
      m.position.set(0, -10, 0);
      this.handles.fxGroup.add(m);
      this.breathPuffs.push({ x: 0, y: 0, z: 0, vx: 0, vy: 0, age: 99, mesh: m });
    }

    // Snap initial camera cleanly
    const initSample = sampleNavSpline(this.pathDist);
    this.camX = initSample.x;
    this.camY = initSample.y + 1.15;

    if (initialInput.forceSweepAudit) {
      this.sedanCycleTime = 6.2; // Mid-headlight sweep across vestibule for audit state!
    }
    if (initialInput.forceSpliceAudit) {
      this.spliceTimer = 0.44;
    }

    window.addEventListener('resize', this.handleResize);
    this.rafId = requestAnimationFrame(this.tick);
  }

  private async loadHotSwapHermanSprites(texLoader: THREE.TextureLoader): Promise<void> {
    try {
      const resp = await fetch('./assets/art_pack/manifest.json');
      if (!resp.ok) return;
      const data = (await resp.json()) as {
        assets?: Array<{ id?: string; cooked?: Array<{ path?: string; w?: number; h?: number }> }>;
      };
      if (!Array.isArray(data.assets)) return;
      const hotSet = new Set<string>(HOTSWAP_HERMAN_IDS);
      for (const asset of data.assets) {
        if (!asset.id || !hotSet.has(asset.id)) continue;
        const cookedEntry = asset.cooked?.[0];
        if (!cookedEntry?.path) continue;
        const relUrl = cookedEntry.path.startsWith('./') ? cookedEntry.path : `./${cookedEntry.path}`;
        const aspect = cookedEntry.w && cookedEntry.h ? cookedEntry.w / cookedEntry.h : 0.42;
        const worldH = asset.id === 'herman_crouch_walk' ? 1.45 : asset.id === 'herman_kneel_inspect' ? 1.38 : 1.84;
        const t = texLoader.load(relUrl);
        t.colorSpace = THREE.SRGBColorSpace;
        this.hermanPoseMeta[asset.id] = { url: relUrl, aspect, worldH, baseFacing: 1 };
        this.hermanTextures[asset.id] = t;
      }
    } catch {
      // Silently ignore manifest absence so offline/dev modes never log console errors
    }
  }

  public syncInputState(next: EngineInputState): void {
    this.inputState = next;
  }

  public teleportDist(dist: number): void {
    this.pathDist = Math.max(NAV_MIN_DIST, Math.min(NAV_MAX_DIST, dist));
    this.clickTargetDist = null;
    this.clickTargetHurry = false;
    this.walkReticle.visible = false;
    this.velocity = 0;
    const s = sampleNavSpline(this.pathDist);
    this.camX = s.x;
    this.camY = s.y + 1.15;
  }

  public triggerInteractPose(duration = 0.65): void {
    this.interactPoseTimer = Math.max(this.interactPoseTimer, duration);
  }

  public setWalkTargetAtClientPoint(clientX: number, clientY: number, hurry = false): void {
    const rect = this.renderer.domElement.getBoundingClientRect();
    const ndc = new THREE.Vector2(
      ((clientX - rect.left) / rect.width) * 2 - 1,
      -((clientY - rect.top) / rect.height) * 2 + 1
    );
    const raycaster = new THREE.Raycaster();
    raycaster.setFromCamera(ndc, this.camera);
    // Intersect plane Z = 0.0 to map 3D floor/stairs click directly onto nav-spline
    const plane = new THREE.Plane(new THREE.Vector3(0, 0, 1), 0);
    const hit = new THREE.Vector3();
    if (raycaster.ray.intersectPlane(plane, hit)) {
      const target = findNearestSplineDist(hit.x, hit.y);
      this.clickTargetDist = target;
      this.clickTargetHurry = hurry;
      const targetSample = sampleNavSpline(target);
      this.walkReticle.position.set(targetSample.x, targetSample.y + 0.03, targetSample.z);
      this.walkReticle.visible = true;
      this.audio.unlock();
    }
  }

  public triggerRecoil(mag = 0.08): void {
    if (!this.inputState.settings.reducedMotion) {
      this.cameraRecoil = mag;
    }
  }

  public emitSoundRing(x: number, y: number, z: number, label: string, oxblood = false): void {
    this.activeRings.push({
      id: ++this.ringCounter,
      worldPos: new THREE.Vector3(x, y, z),
      label,
      oxblood,
      age: 0,
      life: 1.65,
    });
  }

  private spawnBreath(x: number, y: number, z: number, vx = 0.14): void {
    const slot = this.breathPuffs.find((p) => p.age > 1.8) || this.breathPuffs[0];
    slot.x = x;
    slot.y = y;
    slot.z = z;
    slot.vx = vx + (Math.random() - 0.5) * 0.05;
    slot.vy = 0.24 + Math.random() * 0.08;
    slot.age = 0;
  }

  private spawnBootprint(x: number, y: number, z: number): void {
    const slot = this.bootprints.reduce((a, b) => (a.alpha < b.alpha ? a : b));
    slot.x = x;
    slot.y = y + 0.02;
    slot.z = z + (Math.random() - 0.5) * 0.12;
    slot.alpha = 0.65;
    slot.mesh.position.set(slot.x, slot.y, slot.z);
  }

  private handleResize = (): void => {
    const w = Math.max(320, this.container.clientWidth);
    const h = Math.max(240, this.container.clientHeight);
    const dpr = Math.min(window.devicePixelRatio || 1, 2.0);
    this.renderer.setSize(w, h, false);
    this.renderer.setPixelRatio(dpr);
    this.camera.aspect = w / h;
    this.camera.updateProjectionMatrix();

    const rtW = Math.max(320, Math.floor(w * dpr));
    const rtH = Math.max(240, Math.floor(h * dpr));
    this.rtLit.setSize(rtW, rtH);
    this.rtNormalDepth.setSize(rtW, rtH);
    this.compositeMat.uniforms.uResolution.value.set(rtW, rtH);
  };

  private tick = (now: number): void => {
    this.rafId = requestAnimationFrame(this.tick);
    const dt = Math.min(0.05, Math.max(0.001, (now - this.lastTime) / 1000));
    this.lastTime = now;
    const sec = now * 0.001;

    const {
      moveAxis,
      creepHeld,
      hurryHeld,
      crouchHeld,
      flashlightOn,
      contextPose,
      locked,
      door4AUnlocked,
      nadiaCompleted,
      forceSweepAudit,
      settings,
    } = this.inputState;
    const reduced = settings.reducedMotion;

    if (this.interactPoseTimer > 0) {
      this.interactPoseTimer = Math.max(0, this.interactPoseTimer - dt);
    }

    // 1. Movement along Continuous 54-Step 3D Nav-Spline
    let desiredDir = moveAxis;
    if (desiredDir !== 0) {
      this.clickTargetDist = null;
      this.clickTargetHurry = false;
      this.walkReticle.visible = false;
    } else if (this.clickTargetDist !== null && !locked) {
      const diff = this.clickTargetDist - this.pathDist;
      if (Math.abs(diff) < 0.14) {
        this.clickTargetDist = null;
        this.clickTargetHurry = false;
        this.walkReticle.visible = false;
      } else {
        desiredDir = Math.sign(diff);
      }
    }

    if (locked) desiredDir = 0;

    const curSample = sampleNavSpline(this.pathDist);
    const crouchingNow = curSample.inPillarShadow || (crouchHeld && !hurryHeld && !this.clickTargetHurry);
    const hurryingNow = !crouchingNow && !creepHeld && (hurryHeld || (this.clickTargetDist !== null && this.clickTargetHurry));
    const maxSpeed = crouchingNow
      ? 1.25
      : creepHeld
        ? 1.65
        : hurryingNow
          ? curSample.onStairs
            ? 3.25
            : 4.45
          : curSample.onStairs
            ? 2.45
            : 3.25;
    const targetVel = desiredDir * maxSpeed;
    const accel = desiredDir !== 0 ? (hurryingNow ? 17.0 : 14.0) : 18.0;
    this.velocity += (targetVel - this.velocity) * (1 - Math.exp(-accel * dt));
    if (Math.abs(this.velocity) < 0.02 && desiredDir === 0) this.velocity = 0;

    let nextDist = this.pathDist + this.velocity * dt;

    // Soft lock before Door 4A unlocks (~8.7m)
    if (!door4AUnlocked && nextDist > 8.7) {
      nextDist = 8.7;
      this.velocity = 0;
      this.clickTargetDist = null;
      this.clickTargetHurry = false;
      this.walkReticle.visible = false;
    }
    nextDist = Math.max(NAV_MIN_DIST, Math.min(NAV_MAX_DIST, nextDist));
    const movedDist = Math.abs(nextDist - this.pathDist);
    this.pathDist = nextDist;

    const sample = sampleNavSpline(this.pathDist);
    const isMoving = Math.abs(this.velocity) > 0.08;

    if (this.walkReticle.visible && !reduced) {
      const rPulse = 1.0 + 0.16 * Math.sin(sec * 5.2);
      this.walkReticle.scale.set(rPulse, rPulse, 1);
    }

    if (Math.abs(this.velocity) < 0.04 && !locked) {
      this.idleSeconds += dt;
    } else {
      this.idleSeconds = 0;
    }

    // Visual facing switches naturally on Flight 3 rear stairs (which run right->left!)
    if (Math.abs(this.velocity) > 0.15) {
      if (sample.stairSlopeDir !== 0) {
        this.facing = this.velocity >= 0 ? sample.stairSlopeDir : ((sample.stairSlopeDir * -1) as 1 | -1);
      } else {
        this.facing = this.velocity >= 0 ? 1 : -1;
      }
    } else if (this.idleSeconds < 0.35) {
      this.facing = sample.defaultFacing;
    }

    // Foot-locked stride cadence synced to real meters moved (ZERO skating!)
    this.strideAccum += movedDist;
    const strideUnit = sample.onStairs ? 0.34 : crouchingNow ? 0.42 : creepHeld ? 0.44 : hurryingNow ? 0.72 : 0.62;
    const stepIndex = Math.floor(this.strideAccum / strideUnit);
    if (stepIndex !== this.lastStepIndex && movedDist > 0.002) {
      this.lastStepIndex = stepIndex;
      this.stepSquash = reduced ? 0.0 : 0.032;
      this.audio.playStep(sample.surface, creepHeld || crouchingNow, hurryingNow);
      if (sample.surface === 'slush') {
        this.spawnBootprint(sample.x, sample.y, sample.z);
      }
    }
    this.stepSquash = Math.max(0, this.stepSquash - dt * 0.24);

    // Auto-check Berth 14 events on Curb
    if (this.pathDist >= 50.2 && !nadiaCompleted && !this.nadiaAutoTriggered && !locked) {
      this.nadiaAutoTriggered = true;
      this.onAutoTriggerNadia();
    }
    if (this.pathDist >= 54.4 && nadiaCompleted && !this.exitTriggered) {
      this.exitTriggered = true;
      this.onReachedCurbExit();
    }

    const activeGait: HermanGait = sample.inPillarShadow || (crouchHeld && !hurryingNow)
      ? 'crouch'
      : sample.onStairs && isMoving
        ? 'stairs'
        : !isMoving
          ? 'idle'
          : creepHeld
            ? 'creep'
            : hurryingNow
              ? 'hurry'
              : 'walk';

    // Contextual 11-tier Herman Pose State Machine (Batch 01 + progressive #106-#120 hot-swap!)
    const hasWalkHotSwap =
      Boolean(this.hermanTextures.herman_walk_contact_a) &&
      Boolean(this.hermanTextures.herman_walk_pass_a) &&
      Boolean(this.hermanTextures.herman_walk_contact_b) &&
      Boolean(this.hermanTextures.herman_walk_pass_b);

    let texKey = 'idle_coat';
    if (contextPose === 'ledger') {
      texKey = 'ledger';
    } else if (contextPose === 'phone') {
      texKey = 'phone';
    } else if (contextPose === 'revolver') {
      texKey = 'revolver';
    } else if (this.interactPoseTimer > 0) {
      texKey = 'reach';
    } else if (sample.inPillarShadow || (crouchHeld && !hurryingNow)) {
      if (isMoving) {
        texKey = this.hermanTextures.herman_crouch_walk ? 'herman_crouch_walk' : 'creep';
      } else {
        texKey = 'crouch';
      }
    } else if ((sample.zoneLabel.includes('TURN') || sample.zoneLabel.includes('2F LANDING')) && Math.abs(this.velocity) > 0.12) {
      texKey = 'back';
    } else if (flashlightOn && (sample.onStairs || !isMoving)) {
      texKey = 'flashlight';
    } else if (sample.onStairs) {
      if (isMoving && this.velocity < 0) {
        if (this.hermanTextures.herman_stair_ascend_a && this.hermanTextures.herman_stair_ascend_b) {
          texKey = stepIndex % 2 === 0 ? 'herman_stair_ascend_a' : 'herman_stair_ascend_b';
        } else {
          texKey = 'stair_up';
        }
      } else if (this.hermanTextures.herman_stair_descend_a && this.hermanTextures.herman_stair_descend_b) {
        texKey = stepIndex % 2 === 0 ? 'herman_stair_descend_a' : 'herman_stair_descend_b';
      } else {
        texKey = 'stair_down';
      }
    } else if (creepHeld && Math.abs(this.velocity) > 0.05) {
      texKey = 'creep';
    } else if (isMoving) {
      if (hurryingNow && this.hermanTextures.herman_hurry_stride && stepIndex % 2 === 0) {
        texKey = 'herman_hurry_stride';
      } else if (hasWalkHotSwap) {
        const hotWalk = [
          'herman_walk_contact_a',
          'herman_walk_pass_a',
          'herman_walk_contact_b',
          'herman_walk_pass_b',
        ];
        texKey = hotWalk[Math.abs(stepIndex) % hotWalk.length];
      } else {
        const walkFrames = ['f1', 'f2', 'f3', 'f4', 'f5', 'idle_coat'];
        texKey = walkFrames[Math.abs(stepIndex) % walkFrames.length];
      }
    } else if (sample.isOutdoor && this.idleSeconds > 1.8) {
      texKey = this.hermanTextures.herman_collar_snow ? 'herman_collar_snow' : 'gale';
    } else {
      const cycle = this.idleSeconds % 16.5;
      if (cycle < 4.5) {
        texKey = 'idle_coat';
      } else if (cycle < 8.5) {
        texKey = 'watch';
      } else if (cycle < 12.5) {
        texKey = 'ledger';
      } else {
        texKey = this.hermanTextures.herman_wall_lean ? 'herman_wall_lean' : 'idle_coat';
      }
    }

    const poseMeta = this.hermanPoseMeta[texKey] || this.hermanPoseMeta.idle_coat || this.hermanPoseMeta.f0;
    const targetTex = this.hermanTextures[texKey] || this.hermanTextures.idle_coat || this.hermanTextures.f0;
    if (this.hermanMat.map !== targetTex) {
      this.hermanMat.map = targetTex;
      this.hermanMat.needsUpdate = true;
    }

    // Concealment shader switch: crisp solid black ink silhouette synced to exact current pose!
    const useSil = sample.inPillarShadow;
    if (this.hermanSilhouetteMat.map !== targetTex) {
      this.hermanSilhouetteMat.map = targetTex;
      this.hermanSilhouetteMat.needsUpdate = true;
    }
    if (useSil && this.hermanSprite.material !== this.hermanSilhouetteMat) {
      this.hermanSprite.material = this.hermanSilhouetteMat;
    } else if (!useSil && this.hermanSprite.material !== this.hermanMat) {
      this.hermanSprite.material = this.hermanMat;
    }

    // Dynamic true aspect-ratio sizing + smooth turn-pivot squash + crisp step-plant compression
    const imgObj = targetTex.image as { naturalWidth?: number; naturalHeight?: number } | undefined;
    const liveAspect =
      imgObj && imgObj.naturalWidth && imgObj.naturalHeight
        ? imgObj.naturalWidth / imgObj.naturalHeight
        : poseMeta.aspect;
    const targetSign = this.facing * poseMeta.baseFacing;
    if (reduced) {
      this.turnVisualScaleX = targetSign;
    } else {
      this.turnVisualScaleX += (targetSign - this.turnVisualScaleX) * (1 - Math.exp(-24 * dt));
      if (Math.abs(this.turnVisualScaleX) < 0.24) {
        this.turnVisualScaleX = Math.sign(targetSign || 1) * 0.24;
      }
    }
    const worldH = poseMeta.worldH;
    const bobAmp = hurryingNow ? 0.044 : 0.032;
    const bob = isMoving ? Math.abs(Math.sin((this.strideAccum / strideUnit) * Math.PI)) * bobAmp : Math.sin(sec * 1.8) * 0.008;
    this.hermanSprite.position.set(sample.x, sample.y + bob, sample.z);
    this.hermanSprite.scale.set(this.turnVisualScaleX * worldH * liveAspect, worldH * (1 - this.stepSquash), 1);
    const leanFactor = hurryingNow ? 0.022 : 0.015;
    this.hermanSprite.rotation.z = Math.max(-0.095, Math.min(0.095, -this.velocity * leanFactor));

    // Brass Harbor Flashlight (castShadow = false, neutral silver-white 0xe8eef6, 0 extra draw calls)
    const targetFlash = flashlightOn && !useSil ? (sample.isOutdoor ? 28 : 46) : 0;
    this.flashlightIntensity += (targetFlash - this.flashlightIntensity) * (1 - Math.exp(-14 * dt));
    this.flashlightSpot.intensity = this.flashlightIntensity;
    this.flashlightSpot.position.set(sample.x + this.facing * 0.35, sample.y + 1.25, sample.z + 0.15);
    this.flashlightTarget.position.set(
      sample.x + this.facing * 4.5,
      sample.y + (sample.onStairs ? -1.4 : 0.4),
      sample.z - 0.35
    );

    // Hinged Door 4A swing + Mr. Kowal boots shift
    const targetDoorAngle = door4AUnlocked ? -1.32 : 0.0;
    this.door4AAngle += (targetDoorAngle - this.door4AAngle) * (1 - Math.exp(-8 * dt));
    this.handles.door4APivot.rotation.y = this.door4AAngle;
    this.kowalBootsSprite.visible = !door4AUnlocked;
    this.kowalBootsSprite.position.x = 9.45 + (Math.sin(sec * 1.4) > 0.65 ? 0.04 : 0);

    // 4F Swinging Bulb Cord Pendulum
    const swing = reduced ? Math.sin(sec * 0.5) * 0.015 : Math.sin(sec * 1.35) * 0.085;
    this.handles.swingCordPivot.rotation.z = swing;

    // Pager & Crane Oxblood Beacon pulse
    const pulse = 0.62 + 0.38 * Math.sin(sec * 3.2);
    this.handles.craneBeaconMat.color.setRGB(0.65 * pulse + 0.25, 0.12, 0.12);
    this.handles.pagerLedMat.color.setRGB(0.65 + 0.35 * Math.sin(sec * 4.5), 0.1, 0.1);

    // Zone 3 Port Authority Sedan 14-Second Patrol & Headlight Stealth
    if (forceSweepAudit) {
      this.sedanCycleTime = 6.2;
    } else {
      this.sedanCycleTime = (this.sedanCycleTime + dt) % 14.0;
    }
    // 0..4s silent | 4.0..7.5s red-bulb surge warning | 7.5..11.7s volumetric headlight sweep | 11.7..14s clear
    const inWarning = this.sedanCycleTime >= 4.0 && this.sedanCycleTime < 7.5;
    const inSweep = this.sedanCycleTime >= 7.5 && this.sedanCycleTime < 11.7;
    const sedanAlertActive = inWarning || inSweep;

    if (inSweep || forceSweepAudit) {
      const sweepT = forceSweepAudit ? 0.45 : (this.sedanCycleTime - 7.5) / 4.2;
      const sx = 37.5 - sweepT * 11.2;
      this.handles.sedanGroup.position.set(sx, 0.55, 2.7);
      this.handles.sedanGroup.visible = true;
      const coneShader = this.handles.headlightConeMat as unknown as THREE.ShaderMaterial;
      if (coneShader.uniforms?.uOpacity) {
        coneShader.uniforms.uOpacity.value = reduced ? 0.2 : 0.34;
      }
      this.handles.headlightSpotL.intensity = 95;
      this.handles.headlightSpotR.intensity = 95;
    } else {
      this.handles.sedanGroup.visible = false;
      this.handles.headlightSpotL.intensity = 0;
      this.handles.headlightSpotR.intensity = 0;
    }

    // Surging Vestibule Red Exit Bulb + 120Hz Buzz + Headlight Exposure Detection
    const surgeFlicker = sedanAlertActive
      ? 0.55 + 0.45 * Math.sin(sec * (reduced ? 12 : 48))
      : 0.8 + 0.2 * Math.sin(sec * 2.5);
    this.handles.exitBulbLight.intensity = 24 * surgeFlicker;
    this.handles.exitBulbMat.color.setRGB(0.6 + 0.38 * surgeFlicker, 0.14, 0.14);

    let exposed = false;
    if ((inSweep || forceSweepAudit) && sample.zone === 'Z3A_VESTIBULE' && !sample.inPillarShadow) {
      const sweepX = this.handles.sedanGroup.position.x - 5.2;
      if (Math.abs(sample.x - sweepX) < 3.4) {
        exposed = true;
      }
    }

    if (exposed && !forceSweepAudit && this.spliceTimer <= 0 && !locked) {
      this.exposureAccumMs += dt * 1000;
      if (this.exposureAccumMs > 180) {
        this.exposureAccumMs = 0;
        this.spliceTimer = 0.88;
        this.audio.playSpliceRewind();
        this.emitSoundRing(sample.x, sample.y + 1.4, sample.z, 'screech!', true);
        this.onCaughtByHeadlights();
      }
    } else {
      this.exposureAccumMs = 0;
    }

    if (this.spliceTimer > 0) {
      this.spliceTimer = Math.max(0, this.spliceTimer - dt);
    }

    // Active Light Shadow Map Handoff (keep only <= 2 shadow-casters updating near camera)
    this.handles.bulb4FLight.castShadow = sample.y > 5.0;
    this.handles.curbLampLight.castShadow = sample.y <= 5.5;

    // Snowfall drift (600 particles)
    const sPos = this.handles.snowPositions;
    const snowSpeed = reduced ? 0.55 : 2.1;
    for (let i = 0; i < sPos.length; i += 3) {
      sPos[i] -= dt * 1.15 * (reduced ? 0.3 : 1.0);
      sPos[i + 1] -= dt * snowSpeed;
      const isWin = i < 540;
      if (isWin && sPos[i + 1] < 11.2) {
        sPos[i + 1] = 16.5;
        sPos[i] = 0.5 + Math.random() * 14.0;
      } else if (!isWin && sPos[i + 1] < -0.4) {
        sPos[i + 1] = 10.5;
        sPos[i] = 28.5 + Math.random() * 24.0;
      }
    }
    this.handles.snowMesh.geometry.attributes.position.needsUpdate = true;

    // Winter breath puffs from Herman outdoors & Curb Stray Dog
    this.dogBreathTimer += dt;
    if (this.dogBreathTimer > 2.8) {
      this.dogBreathTimer = 0;
      this.spawnBreath(34.72, 0.38, -0.08, 0.12);
    }
    this.hermanBreathTimer += dt;
    if (sample.isOutdoor && this.hermanBreathTimer > 3.2) {
      this.hermanBreathTimer = 0;
      this.spawnBreath(sample.x + this.facing * 0.25, sample.y + 1.56, sample.z, this.facing * 0.18);
    }
    for (const p of this.breathPuffs) {
      if (p.age < 1.8) {
        p.age += dt;
        p.x += p.vx * dt;
        p.y += p.vy * dt;
        const lifeT = p.age / 1.8;
        p.mesh.position.set(p.x, p.y, p.z);
        p.mesh.scale.setScalar(0.6 + lifeT * 1.8);
        (p.mesh.material as THREE.MeshBasicMaterial).opacity = (1 - lifeT) * 0.34;
      } else {
        (p.mesh.material as THREE.MeshBasicMaterial).opacity = 0;
      }
    }
    for (const bp of this.bootprints) {
      if (bp.alpha > 0) {
        bp.alpha = Math.max(0, bp.alpha - dt * 0.09);
        (bp.mesh.material as THREE.MeshBasicMaterial).opacity = bp.alpha;
      }
    }

    // =========================================================================
    // 35MM CINEMA CAMERA DIRECTOR (Tilted Cutaway + Stair Glide + Dialogue Push-In)
    // =========================================================================
    this.cameraRecoil = Math.max(0, this.cameraRecoil - dt * 0.45);
    const lookAhead = this.velocity * (hurryingNow ? 0.50 : 0.42);
    let targetCamX = Math.max(2.6, Math.min(43.5, sample.x + lookAhead));
    let targetCamY = sample.y + 1.25;
    let targetCamZ = sample.zone === 'Z2B_STAIRWELL' ? 13.4 : nadiaCompleted && this.pathDist > 51.5 ? 15.8 : 11.4;
    let targetFov = locked
      ? 26.5
      : nadiaCompleted && this.pathDist > 51.5
        ? 39.0
        : hurryingNow && isMoving
          ? 35.6
          : 34.0;

    if (nadiaCompleted && this.pathDist > 51.5) {
      targetCamX += 2.4;
      targetCamY += 1.6;
    }

    const camEase = 1 - Math.exp(-5.2 * dt);
    this.camX += (targetCamX - this.camX) * camEase;
    this.camY += (targetCamY - this.camY) * camEase;
    this.camZ += (targetCamZ - this.camZ) * camEase;
    this.camFov += (targetFov - this.camFov) * camEase;

    if (Math.abs(this.camera.fov - this.camFov) > 0.02) {
      this.camera.fov = this.camFov;
      this.camera.updateProjectionMatrix();
    }

    const recY = this.cameraRecoil * Math.sin(sec * 55);
    // 22-degree downward tilt cutaway diorama vantage point
    this.camera.position.set(this.camX, this.camY + 4.35 + recY, this.camZ);
    this.camera.lookAt(this.camX, this.camY - 0.15, 0.0);

    // Acoustic & Shader Uniform Sync
    const reverbMix =
      sample.zone === 'Z2B_STAIRWELL'
        ? 0.56
        : sample.zone === 'Z2A_LANDING_4F' || sample.zone === 'Z3A_VESTIBULE'
          ? 0.34
          : 0.06;
    const outdoorMix = sample.isOutdoor ? 1.0 : Math.max(0, (sample.x - 27.5) / 2.5);
    const alertLevel = sample.zone === 'Z3A_VESTIBULE' && sedanAlertActive ? 1.0 : 0.0;
    this.audio.updateSpatialMix(reverbMix, Math.min(1, outdoorMix), alertLevel);

    this.clut.update(dt, sedanAlertActive, reduced);
    this.compositeMat.uniforms.uTime.value = sec;
    this.compositeMat.uniforms.uCamOffset.value.set(this.camX, this.camY);
    this.compositeMat.uniforms.uOutdoorMix.value = Math.min(1, outdoorMix);
    this.compositeMat.uniforms.uSpliceProgress.value = this.spliceTimer > 0 ? 1 - this.spliceTimer / 0.88 : 0.0;
    this.compositeMat.uniforms.uReducedMotion.value = reduced ? 1.0 : 0.0;
    this.compositeMat.uniforms.uHighContrast.value = settings.highContrast ? 1.0 : 0.0;
    this.compositeMat.uniforms.uBulbSwing.value = swing * 12.0;
    this.compositeMat.uniforms.uSedanAlert.value = sample.zone === 'Z3A_VESTIBULE' && sedanAlertActive ? 1.0 : 0.0;

    // Pass 1: Normal+Depth G-Buffer on architecture ONLY (hide sprites/FX so snow/cutouts stay pure crisp ink!)
    this.handles.cutoutGroup.visible = false;
    this.handles.fxGroup.visible = false;
    this.scene.overrideMaterial = this.ndOverride;
    this.renderer.setRenderTarget(this.rtNormalDepth);
    this.renderer.render(this.scene, this.camera);
    this.scene.overrideMaterial = null;
    this.handles.cutoutGroup.visible = true;
    this.handles.fxGroup.visible = true;

    // Pass 2: Full Lit 3D Cutaway + Cutouts + Real Shadows
    this.renderer.setRenderTarget(this.rtLit);
    this.renderer.render(this.scene, this.camera);

    // Pass 3: Screen-space Noir Ink + Crosshatch + Mark Ferrari CLUT + 35mm Film Splice
    this.renderer.setRenderTarget(null);
    this.renderer.render(this.compositeScene, this.compositeCam);

    // Age Comic Sound Rings & Project HUD Markers (~20Hz React throttle or on move so DOM never slows GPU)
    for (let i = this.activeRings.length - 1; i >= 0; i--) {
      this.activeRings[i].age += dt;
      if (this.activeRings[i].age >= this.activeRings[i].life) {
        this.activeRings.splice(i, 1);
      }
    }

    if (now - this.lastUiSyncTs > 45) {
      this.lastUiSyncTs = now;
      this.onSplineMoved(this.pathDist);
      const cw = this.container.clientWidth;
      const ch = this.container.clientHeight;
      const tempV = this.tempV;

      let nearest: HotspotDef | null = null;
      let bestDist = Infinity;
      const projected = HOTSPOTS.filter((h) => {
        if (h.id === 'door4a' && door4AUnlocked) return false;
        if (h.id === 'nadia' && nadiaCompleted) return false;
        return Math.abs(h.x - this.camX) < 12 && Math.abs(h.y - (this.camY - 1.2)) < 5.5;
      }).map((h) => {
        const d = Math.abs(this.pathDist - h.pathDist);
        const near = d <= h.radius;
        if (near && d < bestDist) {
          bestDist = d;
          nearest = h;
        }
        tempV.set(h.x, h.y + 1.85, h.z).project(this.camera);
        return {
          id: h.id,
          label: near ? h.verb : h.label,
          sx: (tempV.x * 0.5 + 0.5) * cw,
          sy: (-tempV.y * 0.5 + 0.5) * ch,
          near,
          oxblood: Boolean(h.isHighlightRed),
        };
      });

      const ringsProj: SoundRingEvent[] = this.activeRings.map((r) => {
        tempV.copy(r.worldPos).project(this.camera);
        return {
          id: r.id,
          screenX: (tempV.x * 0.5 + 0.5) * cw,
          screenY: (-tempV.y * 0.5 + 0.5) * ch,
          label: r.label,
          oxblood: r.oxblood,
          progress: r.age / r.life,
        };
      });

      this.onHudSync({
        sample,
        nearestHotspot: nearest,
        hotspotsProjected: projected,
        soundRings: ringsProj,
        exposedInHeadlights: exposed,
        sedanAlertActive: sample.zone === 'Z3A_VESTIBULE' && sedanAlertActive,
        gait: activeGait,
        flashlightOn,
        drawCalls: this.renderer.info.render.calls,
      });
    }
  };

  public dispose(): void {
    cancelAnimationFrame(this.rafId);
    window.removeEventListener('resize', this.handleResize);
    this.rtLit.dispose();
    this.rtNormalDepth.dispose();
    this.renderer.dispose();
    this.renderer.domElement.remove();
  }
}
