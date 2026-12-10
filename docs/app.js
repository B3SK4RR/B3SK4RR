import { logoRows } from './logo-data.js';

const canvas = document.querySelector('#scene');
const ctx = canvas.getContext('2d', { alpha: false });
const motionButton = document.querySelector('#motion');
const pulseButton = document.querySelector('#pulse');
const densityInput = document.querySelector('#density');
const hint = document.querySelector('#hint');
const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

const W = 1280;
const H = 600;
const colors = [null, '#5e6975', '#8995a0', '#a8b2bc', '#c4ccd3', '#dce1e5', '#f4f6f7'];
const logo = document.createElement('canvas');
logo.width = logoRows[0].length;
logo.height = logoRows.length;
const logoCtx = logo.getContext('2d');
for (let y = 0; y < logoRows.length; y++) {
  for (let x = 0; x < logoRows[y].length; x++) {
    const level = Number(logoRows[y][x]);
    if (level) {
      logoCtx.fillStyle = colors[level];
      logoCtx.fillRect(x, y, 1, 1);
    }
  }
}

function randomSource(seed) {
  let state = seed >>> 0;
  return () => {
    state = (Math.imul(state, 1664525) + 1013904223) >>> 0;
    return state / 4294967296;
  };
}
const random = randomSource(1337);
const particles = Array.from({ length: 115 }, () => ({
  x: random() < 0.5 ? 73 + random() * 160 : 1055 + random() * 145,
  y: random() * 378,
  speed: 18 + random() * 31,
  glyph: ['0', '1', '.', '*'][Math.floor(random() * 4)],
  alpha: 0.28 + random() * 0.4,
  size: 10 + Math.floor(random() * 6),
}));
const drips = Array.from({ length: 105 }, () => ({
  x: 259 + random() * 761,
  y: 352 + random() * 37,
  length: 12 + random() * 77,
  width: random() < 0.62 ? 1 : 2,
  phase: random() * Math.PI * 2,
}));

let paused = reducedMotion.matches;
let elapsed = 0;
let previous = performance.now();
let pulse = 0;
let pointerX = 0;
let pointerY = 0;

function setCanvasResolution() {
  const scale = Math.min(window.devicePixelRatio || 1, 2);
  canvas.width = Math.round(W * scale);
  canvas.height = Math.round(H * scale);
  ctx.setTransform(scale, 0, 0, scale, 0, 0);
  render();
}

function line(x1, y1, x2, y2, color, width = 1) {
  ctx.strokeStyle = color;
  ctx.lineWidth = width;
  ctx.beginPath();
  ctx.moveTo(x1, y1);
  ctx.lineTo(x2, y2);
  ctx.stroke();
}

function label(value, x, y, size, color, weight = 400) {
  ctx.font = `${weight} ${size}px Consolas, monospace`;
  ctx.fillStyle = color;
  ctx.fillText(value, x, y);
}

function render() {
  const background = ctx.createLinearGradient(0, 0, W, H);
  background.addColorStop(0, '#0b1119');
  background.addColorStop(0.55, '#080d13');
  background.addColorStop(1, '#10131c');
  ctx.fillStyle = background;
  ctx.fillRect(0, 0, W, H);
  ctx.fillStyle = '#0d141e';
  ctx.fillRect(36, 31, 1208, 538);
  ctx.strokeStyle = '#728396';
  ctx.lineWidth = 2;
  ctx.strokeRect(36, 31, 1208, 538);
  ctx.fillStyle = '#151e2a';
  ctx.fillRect(37, 32, 1206, 62);
  line(37, 94, 1243, 94, '#61758a');
  line(37, 500, 1243, 500, '#728396');
  line(37, 562, 1243, 562, '#61758a');
  line(36, 31, 72, 31, '#98c6ce', 3);
  line(36, 31, 36, 61, '#98c6ce', 3);
  line(1244, 31, 1210, 31, '#c2afc9', 3);
  line(1244, 31, 1244, 61, '#c2afc9', 3);
  line(36, 569, 72, 569, '#98c6ce', 3);
  line(1244, 569, 1210, 569, '#c2afc9', 3);

  label('●  TAG://B3SK4R', 63, 69, 17, '#a8d4d7', 700);
  label('ALL CITY  ::  0x1337', 891, 69, 17, '#b9c9d8');
  [2, 4, 1, 3, 2, 5, 1, 2].forEach((width, i) => {
    ctx.fillStyle = Math.floor(elapsed * 4) % 8 === i ? '#c7e4e6' : '#9bb2c4';
    ctx.fillRect(1162 + i * 8, 49, width, 27);
  });

  ctx.save();
  ctx.beginPath();
  ctx.rect(55, 105, 1170, 389);
  ctx.clip();
  const density = Number(densityInput.value) / 100;
  const offset = pointerX * 5;
  particles.slice(0, Math.round(particles.length * density)).forEach((particle) => {
    const y = 110 + ((particle.y + elapsed * particle.speed) % 370);
    const edgeFade = Math.max(0, Math.min(1, (y - 110) / 35, (480 - y) / 35));
    ctx.globalAlpha = particle.alpha * edgeFade;
    label(particle.glyph, particle.x + offset, y + pointerY * 2, particle.size, '#b5c5d0');
  });
  ctx.globalAlpha = 1;
  ctx.restore();

  for (let y = 116; y < 482; y += 24) {
    label('│', 55, y, 16, '#536b7d');
    label('│', 1214, y, 16, '#756f83');
  }

  const bob = Math.sin(elapsed * Math.PI / 3) * 3;
  ctx.imageSmoothingEnabled = false;
  ctx.globalAlpha = 0.13;
  ctx.drawImage(logo, 237, 145 + bob, 822, 248);
  ctx.globalAlpha = 0.09;
  ctx.drawImage(logo, 222, 141 + bob, 822, 248);
  ctx.globalAlpha = 1;
  ctx.drawImage(logo, 229, 139 + bob, 822, 248);

  drips.forEach((drip) => {
    const length = drip.length * (0.78 + 0.22 * Math.sin(elapsed * 1.1 + drip.phase));
    const gradient = ctx.createLinearGradient(drip.x, drip.y + bob, drip.x, drip.y + bob + length);
    gradient.addColorStop(0, 'rgba(187,202,212,.45)');
    gradient.addColorStop(1, 'rgba(187,202,212,0)');
    ctx.fillStyle = gradient;
    ctx.fillRect(drip.x, drip.y + bob, drip.width, length);
  });

  if (pulse > 0) {
    const strength = pulse / 0.5;
    ctx.fillStyle = `rgba(171,209,218,${0.1 * strength})`;
    ctx.fillRect(37, 95, 1206, 405);
    const shift = Math.round(Math.sin(elapsed * 70) * 9 * strength);
    ctx.globalAlpha = 0.34 * strength;
    ctx.drawImage(logo, 0, 18, logo.width, 6, 229 + shift, 235 + bob, 822, 25);
    ctx.globalAlpha = 1;
  }

  label('SECURITY RESEARCH  ::  NETWORK INFRASTRUCTURE  ::  AGENTIC AI', 355, 532, 17, '#cad4e0');
  label('// building, breaking & learning', 66, 554, 14, '#9eb4c3');
  label('[ was here * ]', 1082, 554, 14, '#b6aabf');
}

function updateMotionButton() {
  motionButton.textContent = paused ? 'Resume motion' : 'Pause motion';
  motionButton.setAttribute('aria-pressed', String(paused));
  hint.textContent = paused
    ? 'Motion paused. Press Space or Resume motion to continue.'
    : 'Move your pointer across the signal. Space pauses; G sends a pulse.';
}

motionButton.addEventListener('click', () => {
  paused = !paused;
  updateMotionButton();
  render();
});
pulseButton.addEventListener('click', () => {
  pulse = 0.5;
  render();
  if (paused) window.setTimeout(() => { pulse = 0; render(); }, 500);
});
densityInput.addEventListener('input', render);
canvas.addEventListener('pointermove', (event) => {
  const rect = canvas.getBoundingClientRect();
  pointerX = ((event.clientX - rect.left) / rect.width - 0.5) * 2;
  pointerY = ((event.clientY - rect.top) / rect.height - 0.5) * 2;
  if (paused) render();
});
canvas.addEventListener('pointerleave', () => { pointerX = 0; pointerY = 0; if (paused) render(); });
window.addEventListener('keydown', (event) => {
  if (event.target instanceof HTMLElement && ['INPUT', 'BUTTON'].includes(event.target.tagName)) return;
  if (event.code === 'Space') { event.preventDefault(); motionButton.click(); }
  if (event.key.toLowerCase() === 'g') pulseButton.click();
});
reducedMotion.addEventListener('change', (event) => { paused = event.matches; updateMotionButton(); render(); });
window.addEventListener('resize', setCanvasResolution);

function frame(now) {
  const delta = Math.min((now - previous) / 1000, 0.05);
  previous = now;
  if (!paused) {
    elapsed += delta;
    pulse = Math.max(0, pulse - delta);
    render();
  }
  requestAnimationFrame(frame);
}

setCanvasResolution();
updateMotionButton();
requestAnimationFrame(frame);
