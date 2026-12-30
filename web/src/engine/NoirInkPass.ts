import * as THREE from 'three';

export interface NoirChapterVisuals {
  accentHex: string;
  paperIndoorHex: string;
  paperOutdoorHex: string;
  hullTiltRad?: number;
}

function hexVector(hex: string): THREE.Vector3 {
  const value = Number.parseInt(hex.replace('#', ''), 16);
  return new THREE.Vector3(((value >> 16) & 255) / 255, ((value >> 8) & 255) / 255, (value & 255) / 255);
}

/**
 * 6-Band Mark Ferrari 8-Bit Noir CLUT Palette Rotation (256 x 1 RGBA DataTexture).
 * Slots 160..255 drive cycling sleet, steam, halation, stairwell draft, surging red bulb, and curb slush.
 */
export class ClutPaletteController {
  public readonly data = new Uint8Array(256 * 4);
  public readonly texture: THREE.DataTexture;
  private readonly phases = new Float32Array(6);

  // [startIdx, count, speedHz, colorA[rgba], colorB[rgba]]
  private readonly bands: Array<{
    start: number;
    len: number;
    hz: number;
    peak: [number, number, number, number];
  }> = [
    { start: 160, len: 16, hz: 14, peak: [232, 236, 242, 220] }, // Band A: Window sleet
    { start: 176, len: 16, hz: 6, peak: [224, 220, 212, 165] },  // Band B: Radiator steam
    { start: 192, len: 16, hz: 9, peak: [242, 235, 220, 175] },  // Band C: 4F Bare-bulb halo
    { start: 208, len: 16, hz: 11, peak: [220, 226, 234, 150] }, // Band D: Stairwell frost draft
    { start: 224, len: 16, hz: 3, peak: [198, 42, 42, 235] },    // Band E: Vestibule red exit bulb
    { start: 240, len: 16, hz: 8, peak: [215, 222, 230, 185] },  // Band F: Wet curb slush glint
  ];

  constructor() {
    this.texture = new THREE.DataTexture(this.data, 256, 1, THREE.RGBAFormat);
    this.texture.minFilter = THREE.NearestFilter;
    this.texture.magFilter = THREE.NearestFilter;
    this.texture.needsUpdate = true;
    this.update(0, false, false);
  }

  public update(dt: number, sedanAlert: boolean, reducedMotion: boolean): void {
    const scale = reducedMotion ? 0.25 : 1.0;
    for (let b = 0; b < this.bands.length; b++) {
      const band = this.bands[b];
      const hz = b === 4 ? (sedanAlert ? (reducedMotion ? 4.0 : 22.0) : 3.0) : band.hz;
      this.phases[b] = (this.phases[b] + dt * hz * scale) % band.len;

      const phase = this.phases[b];
      for (let i = 0; i < band.len; i++) {
        // Dist inside cyclic gradient window with smooth sub-step fractional cosine lobe
        const wrapDist = ((i - phase) % band.len + band.len) % band.len;
        const norm = wrapDist / band.len;
        const pulse = Math.pow(Math.max(0, Math.cos((norm - 0.12) * Math.PI * 2) * 0.5 + 0.5), 2.4);
        const slot = (band.start + i) * 4;
        this.data[slot] = band.peak[0];
        this.data[slot + 1] = band.peak[1];
        this.data[slot + 2] = band.peak[2];
        this.data[slot + 3] = Math.round(band.peak[3] * pulse);
      }
    }
    this.texture.needsUpdate = true;
  }
}

export function createNormalDepthOverrideMaterial(): THREE.ShaderMaterial {
  return new THREE.ShaderMaterial({
    vertexShader: /* glsl */ `
      varying vec3 vViewNormal;
      varying float vViewDepth;
      void main() {
        #ifdef USE_INSTANCING
          vec4 mvPos = modelViewMatrix * instanceMatrix * vec4(position, 1.0);
          vViewNormal = normalize(normalMatrix * mat3(instanceMatrix) * normal);
        #else
          vec4 mvPos = modelViewMatrix * vec4(position, 1.0);
          vViewNormal = normalize(normalMatrix * normal);
        #endif
        vViewDepth = -mvPos.z;
        gl_Position = projectionMatrix * mvPos;
      }
    `,
    fragmentShader: /* glsl */ `
      varying vec3 vViewNormal;
      varying float vViewDepth;
      void main() {
        vec3 n = normalize(vViewNormal) * 0.5 + 0.5;
        float d = clamp(vViewDepth / 48.0, 0.0, 1.0);
        gl_FragColor = vec4(n, d);
      }
    `,
  });
}

export function createNoirCompositeMaterial(
  tLit: THREE.Texture,
  tNormalDepth: THREE.Texture,
  tHatch: THREE.Texture,
  tClut: THREE.Texture,
  visuals: NoirChapterVisuals = {
    accentHex: '#8A2222',
    paperIndoorHex: '#EDE6D6',
    paperOutdoorHex: '#E2E7EC',
  }
): THREE.ShaderMaterial {
  return new THREE.ShaderMaterial({
    uniforms: {
      tLit: { value: tLit },
      tNormalDepth: { value: tNormalDepth },
      tHatch: { value: tHatch },
      tClut: { value: tClut },
      uResolution: { value: new THREE.Vector2(1280, 800) },
      uCamOffset: { value: new THREE.Vector2(0, 0) },
      uTime: { value: 0 },
      uOutdoorMix: { value: 0 },
      uSpliceProgress: { value: 0 },
      uReducedMotion: { value: 0 },
      uHighContrast: { value: 0 },
      uBulbSwing: { value: 0 },
      uSedanAlert: { value: 0 },
      uAccentColor: { value: hexVector(visuals.accentHex) },
      uPaperIndoor: { value: hexVector(visuals.paperIndoorHex) },
      uPaperOutdoor: { value: hexVector(visuals.paperOutdoorHex) },
      uHullTiltRad: { value: visuals.hullTiltRad ?? 0 },
    },
    vertexShader: /* glsl */ `
      varying vec2 vUv;
      void main() {
        vUv = uv;
        gl_Position = vec4(position.xy, 0.0, 1.0);
      }
    `,
    fragmentShader: /* glsl */ `
      precision highp float;
      uniform sampler2D tLit;
      uniform sampler2D tNormalDepth;
      uniform sampler2D tHatch;
      uniform sampler2D tClut;
      uniform vec2 uResolution;
      uniform vec2 uCamOffset;
      uniform float uTime;
      uniform float uOutdoorMix;
      uniform float uSpliceProgress;
      uniform float uReducedMotion;
      uniform float uHighContrast;
      uniform float uBulbSwing;
      uniform float uSedanAlert;
      uniform vec3 uAccentColor;
      uniform vec3 uPaperIndoor;
      uniform vec3 uPaperOutdoor;
      uniform float uHullTiltRad;
      varying vec2 vUv;

      float hash2(vec2 p) {
        p = fract(p * vec2(123.34, 456.21));
        p += dot(p, p + 45.32);
        return fract(p.x * p.y);
      }

      vec4 sampleClutBand(float slotIdx) {
        return texture2D(tClut, vec2((slotIdx + 0.5) / 256.0, 0.5));
      }

      void main() {
        vec2 texel = 1.0 / uResolution;
        vec2 uv = vUv;

        // Subtle vertical gate jump during 0.88s 35mm celluloid splice rewind
        float splice = clamp(uSpliceProgress, 0.0, 1.0);
        if (splice > 0.001 && uReducedMotion < 0.5) {
          float jitter = (hash2(vec2(floor(uTime * 48.0), 3.0)) - 0.5) * 0.025 * sin(splice * 3.14159);
          uv.y = fract(uv.y + jitter + splice * 1.35);
        }

        vec4 litSample = texture2D(tLit, uv);
        vec3 rawRgb = litSample.rgb;

        vec3 rawDirection = normalize(rawRgb + vec3(0.0001));
        vec3 accentDirection = normalize(uAccentColor + vec3(0.0001));
        float accentCosine = dot(rawDirection, accentDirection);
        float accentChroma = max(rawRgb.r, max(rawRgb.g, rawRgb.b)) - min(rawRgb.r, min(rawRgb.g, rawRgb.b));
        float isAccent = smoothstep(0.91, 0.985, accentCosine) * smoothstep(0.025, 0.085, accentChroma) * step(0.075, max(rawRgb.r, max(rawRgb.g, rawRgb.b)));

        // Sobel Normal + Laplacian Depth Edge Ink Pass from G-Buffer
        vec4 ndC = texture2D(tNormalDepth, uv);
        vec4 ndL = texture2D(tNormalDepth, uv - vec2(texel.x, 0.0));
        vec4 ndR = texture2D(tNormalDepth, uv + vec2(texel.x, 0.0));
        vec4 ndU = texture2D(tNormalDepth, uv + vec2(0.0, texel.y));
        vec4 ndD = texture2D(tNormalDepth, uv - vec2(0.0, texel.y));

        vec3 gx = ndR.rgb - ndL.rgb;
        vec3 gy = ndU.rgb - ndD.rgb;
        float normEdge = sqrt(dot(gx, gx) + dot(gy, gy));

        float depthCenter = ndC.a;
        float depthLap = abs(ndL.a + ndR.a + ndU.a + ndD.a - 4.0 * depthCenter);
        // Scale sensitivity by linear depth so near stair risers ink crisply without blacking out far cranes
        float depthEdge = depthLap * (42.0 - 24.0 * depthCenter);

        float rawEdge = max(smoothstep(0.24, 0.52, normEdge), smoothstep(0.22, 0.55, depthEdge));
        // Protect ink on near stairs/walls while letting open void background stay clean
        float inkEdge = ndC.a < 0.985 ? rawEdge : 0.0;

        // Rec.709 silver-halide luminance shaped for rich 4-stop chiaroscuro crosshatching
        float lum = dot(rawRgb, vec3(0.2126, 0.7152, 0.0722));
        float shapedLum = smoothstep(0.02, 0.78, lum);

        // Screen-space anchored hand-inked RGB crosshatching (zero 3D swimming!)
        vec2 hatchUv = (gl_FragCoord.xy + uCamOffset * 18.0) / 300.0;
        vec3 hatch = texture2D(tHatch, hatchUv).rgb;

        // 4-stop woodcut / copperplate ink quantization
        float inkVal = 0.0;
        if (shapedLum > 0.68) {
          inkVal = mix(0.84, 0.97, (shapedLum - 0.68) / 0.32);
        } else if (shapedLum > 0.42) {
          float t = (shapedLum - 0.42) / 0.26;
          inkVal = mix(mix(0.42, 0.84, hatch.r), 0.88, t * 0.72);
        } else if (shapedLum > 0.16) {
          float t = (shapedLum - 0.16) / 0.26;
          inkVal = mix(mix(0.09, 0.55, hatch.g), mix(0.25, 0.72, hatch.r), t);
        } else {
          float t = shapedLum / 0.16;
          inkVal = mix(0.025, mix(0.03, 0.22, hatch.b), t);
        }

        // Blend high-contrast paper highlight cleanly for bright sprite rims & bulbs
        inkVal = mix(inkVal, shapedLum, smoothstep(0.82, 0.99, lum) * 0.65);

        // Split-tone paper base: warm tungsten indoors (#EDE6D6) -> cold silver-halide outdoors (#E2E7EC)
        vec3 paperTint = mix(uPaperIndoor, uPaperOutdoor, clamp(uOutdoorMix, 0.0, 1.0));
        vec3 inkVoid = vec3(0.027, 0.027, 0.035);

        vec3 monoColor = mix(inkVoid, paperTint, clamp(inkVal, 0.0, 1.0));

        // Ink-outline protection clamp (forces pure India ink on Sobel+Laplacian architecture contours)
        float outlineStrength = mix(0.82, 0.98, uHighContrast);
        monoColor = mix(monoColor, inkVoid, inkEdge * outlineStrength);

        vec3 accentColor = mix(uAccentColor * 0.66, min(uAccentColor * 1.42 + vec3(0.055), vec3(1.0)), clamp(lum * 1.4, 0.0, 1.0));
        vec3 finalRgb = mix(monoColor, accentColor, isAccent * (1.0 - inkEdge * 0.65));

        // Mark Ferrari 6-band CLUT micro-cycling accents in world/screen light pockets
        float dNoise = hash2(floor(gl_FragCoord.xy * 0.5));
        float radialBulb = clamp(1.0 - length((uv - vec2(0.5 + uBulbSwing * 0.04, 0.62)) * vec2(1.7, 1.1)), 0.0, 1.0);
        if (uOutdoorMix > 0.35 && uv.y < 0.34 && lum < 0.45 && dNoise < 0.42) {
          float slotF = 240.0 + floor(mod(uv.x * 48.0 + dNoise * 4.0, 16.0));
          vec4 clutF = sampleClutBand(slotF);
          finalRgb += (clutF.rgb / 255.0) * (clutF.a / 255.0) * 0.085 * uOutdoorMix;
        }
        if (uSedanAlert > 0.1) {
          float edgeAlert = pow(max(0.0, 1.0 - abs(uv.x - 0.86) * 3.0), 2.2) * (1.0 - abs(uv.y - 0.65));
          if (edgeAlert > 0.05 && dNoise < edgeAlert * 0.85) {
            float slotE = 224.0 + floor(mod(edgeAlert * 15.0 + dNoise * 3.0, 16.0));
            vec4 clutE = sampleClutBand(slotE);
            finalRgb = mix(finalRgb, clutE.rgb / 255.0, (clutE.a / 255.0) * 0.28 * uSedanAlert * (1.0 - inkEdge));
          }
        }

        // Restrained 18fps archival 35mm emulsion grain + Janus Films corner vignette
        float grainTick = uReducedMotion > 0.5 ? 1.0 : floor(uTime * 18.0);
        float grain = (hash2(gl_FragCoord.xy + grainTick * 17.3) - 0.5) * (uReducedMotion > 0.5 ? 0.015 : 0.048);
        finalRgb += grain;

        vec2 vigVec = uv - 0.5;
        float vig = 1.0 - dot(vigVec, vigVec) * 0.78;
        finalRgb *= clamp(vig, 0.55, 1.0);

        // 0.88s 35mm Celluloid Film-Splice Rewind overlay (sprocket perforations + emulsion scratches)
        if (splice > 0.001) {
          if (uReducedMotion > 0.5) {
            float dip = sin(splice * 3.14159);
            finalRgb = mix(finalRgb, inkVoid, dip * 0.9);
          } else {
            float scrollY = fract(uv.y * 8.0 + splice * 14.0);
            float sprocketX = step(uv.x, 0.055) + step(0.945, uv.x);
            float hole = sprocketX * step(0.28, scrollY) * step(scrollY, 0.72) * step(0.016, min(uv.x, 1.0 - uv.x));
            finalRgb = mix(finalRgb, vec3(0.94, 0.92, 0.88), hole * 0.95);
            // Dark frame-gate edge border
            finalRgb = mix(finalRgb, inkVoid, sprocketX * (1.0 - hole) * 0.85);
            // Vertical emulsion scratches
            float scratch = step(0.985, hash2(vec2(floor(gl_FragCoord.x * 0.5), floor(splice * 24.0))));
            finalRgb = mix(finalRgb, vec3(0.95), scratch * 0.6);
            // 2-frame negative exposure flash at start & lock-in
            if (splice < 0.14 || splice > 0.9) {
              finalRgb = mix(finalRgb, 1.0 - finalRgb, 0.75);
            }
          }
        }

        gl_FragColor = vec4(clamp(finalRgb, 0.0, 1.0), 1.0);
      }
    `,
    depthTest: false,
    depthWrite: false,
  });
}
