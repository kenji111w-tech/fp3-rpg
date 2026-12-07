// タイトル画面（3つの案）。A：炎の紋章　B：三つの国　C：勇者たち
import { el } from './util.js';
import { drawPerson } from './sprites.js';

export const TITLE_STYLES = { A: 'お金の紋章', B: 'こもれび市', C: 'なかまたち' };

const FLAME = `<svg viewBox="0 0 120 150" class="emblem"><defs>
  <linearGradient id="gc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe9b0"/><stop offset=".5" stop-color="#f2b444"/><stop offset="1" stop-color="#c47a1c"/></linearGradient>
  <linearGradient id="sh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffaf0"/><stop offset="1" stop-color="#d8c49a"/></linearGradient></defs>
  <path d="M60 4 L112 26 L104 96 Q96 128 60 146 Q24 128 16 96 L8 26 Z" fill="#2a1f14" stroke="url(#sh)" stroke-width="5"/>
  <g class="fl"><path d="M22 66 L60 34 L98 66 Z" fill="url(#gc)" stroke="#fff6e0" stroke-width="3" stroke-linejoin="round"/>
  <rect x="30" y="64" width="60" height="38" fill="url(#gc)" stroke="#fff6e0" stroke-width="3"/>
  <rect x="52" y="78" width="16" height="24" fill="#2a1f14"/><rect x="36" y="72" width="11" height="10" fill="#2a1f14"/><rect x="73" y="72" width="11" height="10" fill="#2a1f14"/>
  <circle cx="60" cy="114" r="6" fill="none" stroke="#fff6e0" stroke-width="3"/><path d="M60 120 V130 M60 125 H65 M60 129 H64" stroke="#fff6e0" stroke-width="3"/></g>
  <text x="60" y="142" text-anchor="middle" font-size="11" font-weight="800" fill="#fff6e0">宅 建</text></svg>`;

const LAND = `<svg viewBox="0 0 390 260" preserveAspectRatio="xMidYMax slice" class="land">
  <path d="M0 170 Q60 130 120 160 T250 150 T390 140 V260 H0 Z" fill="#3b2f5c"/>
  <rect x="290" y="40" width="26" height="120" fill="#2a2046"/><path d="M286 44 L303 14 L320 44 Z" fill="#2a2046"/>
  <rect x="298" y="70" width="10" height="12" fill="#ffcf6a" class="win"/><rect x="298" y="100" width="10" height="12" fill="#ffcf6a" class="win"/>
  <path d="M0 200 Q80 170 170 195 T390 185 V260 H0 Z" fill="#241d3d"/>
  <g fill="#1a1530"><rect x="40" y="180" width="34" height="26"/><path d="M36 182 L57 164 L78 182 Z"/><rect x="90" y="186" width="28" height="22"/><path d="M86 188 L104 172 L122 188 Z"/></g>
  <rect x="50" y="190" width="8" height="8" fill="#ffcf6a" class="win"/><rect x="100" y="194" width="7" height="7" fill="#ffcf6a" class="win"/></svg>`;

function crests() {
  return `<div class="crests">${[['ラ', 'ライフ', '#4a7bd6'], ['リ', 'リスク', '#d6903a'], ['金', '金融', '#2a8a5a'], ['税', 'タックス', '#b84a6a'], ['不', '不動産', '#8a5ad6'], ['相', '相続', '#5a8ab8']]
    .map(([c, n, col]) => `<div class="crest"><div class="cc" style="background:${col}">${c}</div><div class="cn">${n}</div></div>`).join('')}</div>`;
}

// 火の粉が舞う・星がまたたく背景（canvas）
function particles(cv, kind) {
  const ctx = cv.getContext('2d'); let W = 0, H = 0, raf = 0; const P = [];
  const fit = () => { const r = cv.getBoundingClientRect(); W = cv.width = r.width * devicePixelRatio; H = cv.height = r.height * devicePixelRatio; };
  fit(); const n = kind === 'star' ? 60 : 45;
  for (let i = 0; i < n; i++) P.push({ x: Math.random(), y: Math.random(), v: .0006 + Math.random() * .0016, s: 1 + Math.random() * 2.2, p: Math.random() * 6.28 });
  const step = t => {
    if (!cv.isConnected) return cancelAnimationFrame(raf);
    ctx.clearRect(0, 0, W, H);
    for (const q of P) {
      if (kind === 'star') { const a = .4 + .6 * Math.abs(Math.sin(t / 900 + q.p)); ctx.fillStyle = `rgba(255,250,220,${a})`; ctx.fillRect(q.x * W, q.y * H * .6, q.s * devicePixelRatio * .8, q.s * devicePixelRatio * .8); continue; }
      q.y -= q.v; q.x += Math.sin(t / 700 + q.p) * .0005; if (q.y < -.02) { q.y = 1.02; q.x = Math.random(); }
      const a = Math.min(1, q.y * 1.4); ctx.fillStyle = `rgba(${120 + Math.floor(q.p * 10)},255,170,${a * .8})`;
      ctx.beginPath(); ctx.arc(q.x * W, q.y * H, q.s * devicePixelRatio, 0, 6.28); ctx.fill();
    }
    raf = requestAnimationFrame(step);
  };
  raf = requestAnimationFrame(step);
}

function party(cv) {
  const ctx = cv.getContext('2d'); const r = cv.getBoundingClientRect(); cv.width = r.width * devicePixelRatio; cv.height = r.height * devicePixelRatio;
  ctx.imageSmoothingEnabled = false; const size = Math.floor(cv.height * .9), gap = size * 1.05, x0 = (cv.width - gap * 3 - size) / 2;
  ['mina', 'hero', 'ritsu', 'tsuchiya'].forEach((k, i) => drawPerson(ctx, x0 + i * gap, (i === 1 ? 0 : size * .08), size, k, 'down', 0));
}

export function makeTitle(style, verText) {
  const t = el('div', 'titlescr t' + style);
  if (style === 'A') {
    t.innerHTML = `<canvas class="fx"></canvas><div class="glow"></div>${FLAME}<div class="logo">FP3級<small>RPG</small></div><div class="ribbon">～こもれび相談所～</div><div class="exam"><div>難易度 <b>★★</b><i>☆☆☆</i><span class="sep">｜</span>勉強時間 約80時間</div><div>合格率 学科 約50〜85%<small>（実施団体で異なる）</small></div></div><div class="ver">${verText}</div>`;
    requestAnimationFrame(() => particles(t.querySelector('.fx'), 'ember'));
  } else if (style === 'B') {
    t.innerHTML = `<canvas class="fx"></canvas>${LAND}<div class="logo">FP3級RPG</div><div class="sub">～こもれび相談所～</div>${crests()}<div class="exam"><div>難易度 <b>★★</b><i>☆☆☆</i><span class="sep">｜</span>勉強時間 約80時間</div><div>合格率 学科 約50〜85%<small>（実施団体で異なる）</small></div></div><div class="ver">${verText}</div>`;
    requestAnimationFrame(() => particles(t.querySelector('.fx'), 'star'));
  } else {
    t.innerHTML = `<canvas class="fx"></canvas><div class="banner"><div class="logo">FP3級RPG</div><div class="sub">～こもれび相談所～</div></div><canvas class="party"></canvas><div class="ground"></div><div class="exam"><div>難易度 <b>★★</b><i>☆☆☆</i><span class="sep">｜</span>勉強時間 約80時間</div><div>合格率 学科 約50〜85%<small>（実施団体で異なる）</small></div></div><div class="ver">${verText}</div>`;
    requestAnimationFrame(() => { particles(t.querySelector('.fx'), 'ember'); party(t.querySelector('.party')); });
  }
  return t;
}
