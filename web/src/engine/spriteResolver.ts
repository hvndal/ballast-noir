import { useEffect, useState } from 'react';
import * as THREE from 'three';

const TRANSPARENT_PIXEL = 'data:image/gif;base64,R0lGODlhAQABAAD/ACwAAAAAAQABAAACADs=';

function hashLabel(label: string): number {
  let hash = 2166136261;
  for (let i = 0; i < label.length; i += 1) {
    hash ^= label.charCodeAt(i);
    hash = Math.imul(hash, 16777619);
  }
  return Math.abs(hash);
}

export function createInkFallbackCanvas(label: string, accentHex = '#8A2222', width = 512, height = 512): HTMLCanvasElement | null {
  if (typeof document === 'undefined') return null;
  const canvas = document.createElement('canvas');
  canvas.width = width;
  canvas.height = height;
  const ctx = canvas.getContext('2d');
  if (!ctx) return canvas;
  const seed = hashLabel(label);
  ctx.clearRect(0, 0, width, height);
  ctx.fillStyle = '#ECE6D8';
  ctx.fillRect(0, 0, width, height);
  ctx.strokeStyle = '#070709';
  ctx.fillStyle = '#070709';
  ctx.lineWidth = Math.max(3, width * 0.012);
  ctx.strokeRect(width * 0.035, height * 0.035, width * 0.93, height * 0.93);
  const cx = width * (0.47 + ((seed % 7) - 3) * 0.008);
  const headR = Math.min(width, height) * 0.105;
  ctx.beginPath();
  ctx.arc(cx, height * 0.27, headR, 0, Math.PI * 2);
  ctx.fill();
  ctx.beginPath();
  ctx.moveTo(cx - width * 0.17, height * 0.39);
  ctx.quadraticCurveTo(cx, height * 0.32, cx + width * 0.17, height * 0.39);
  ctx.lineTo(cx + width * 0.23, height * 0.75);
  ctx.lineTo(cx + width * 0.08, height * 0.75);
  ctx.lineTo(cx + width * 0.11, height * 0.9);
  ctx.lineTo(cx - width * 0.02, height * 0.9);
  ctx.lineTo(cx, height * 0.7);
  ctx.lineTo(cx - width * 0.1, height * 0.9);
  ctx.lineTo(cx - width * 0.22, height * 0.9);
  ctx.lineTo(cx - width * 0.16, height * 0.72);
  ctx.lineTo(cx - width * 0.24, height * 0.74);
  ctx.closePath();
  ctx.fill();
  ctx.strokeStyle = '#ECE6D8';
  ctx.lineWidth = Math.max(2, width * 0.006);
  for (let i = 0; i < 9; i += 1) {
    const y = height * (0.43 + i * 0.032);
    ctx.beginPath();
    ctx.moveTo(cx - width * 0.13, y);
    ctx.lineTo(cx + width * (0.04 + (i % 3) * 0.025), y + height * 0.07);
    ctx.stroke();
  }
  ctx.fillStyle = accentHex;
  ctx.fillRect(width * 0.08, height * 0.08, width * 0.12, Math.max(4, height * 0.012));
  ctx.fillStyle = '#070709';
  ctx.font = `700 ${Math.max(15, Math.floor(width * 0.035))}px monospace`;
  ctx.textAlign = 'center';
  const words = label.replace(/[_-]+/g, ' ').toUpperCase().split(' ');
  const lines: string[] = [];
  let line = '';
  for (const word of words) {
    if (`${line} ${word}`.trim().length > 22 && line) {
      lines.push(line);
      line = word;
    } else {
      line = `${line} ${word}`.trim();
    }
  }
  if (line) lines.push(line);
  lines.slice(0, 3).forEach((text, index) => ctx.fillText(text, width / 2, height * 0.82 + index * height * 0.045));
  return canvas;
}

export function createInkFallbackDataUrl(label: string, accentHex = '#8A2222'): string {
  const canvas = createInkFallbackCanvas(label, accentHex);
  return canvas ? canvas.toDataURL('image/png') : TRANSPARENT_PIXEL;
}

export function loadSpriteTextureWithFallback(url: string, label: string, accentHex = '#8A2222'): THREE.Texture {
  const canvas = createInkFallbackCanvas(label, accentHex, 256, 256);
  const texture = new THREE.Texture(canvas || document.createElement('canvas'));
  texture.colorSpace = THREE.SRGBColorSpace;
  texture.needsUpdate = true;
  if (typeof Image !== 'undefined') {
    const image = new Image();
    image.onload = () => {
      Reflect.set(texture, 'image', image);
      texture.needsUpdate = true;
    };
    image.onerror = () => undefined;
    image.src = url;
  }
  return texture;
}

export function useSafeImageSrc(url: string, label: string, accentHex = '#8A2222'): string {
  const fallback = useState(() => createInkFallbackDataUrl(label, accentHex))[0];
  const [src, setSrc] = useState(fallback);
  useEffect(() => {
    let active = true;
    setSrc(fallback);
    const image = new Image();
    image.onload = () => {
      if (active) setSrc(url);
    };
    image.onerror = () => {
      if (active) setSrc(fallback);
    };
    image.src = url;
    return () => {
      active = false;
    };
  }, [url, fallback]);
  return src;
}

