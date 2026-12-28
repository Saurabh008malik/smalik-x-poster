// Drawing kit for the voiced story reels (28 Dec 2026). Skia canvas, no browser. Everything is drawn here: no photos, no clips.
const { createCanvas, GlobalFonts } = require('@napi-rs/canvas');
const path = require('path');
const W = 1080, H = 1920, TAU = Math.PI * 2;
const FD = path.join(__dirname, '..', 'fonts');
for (const [k, f] of [['Anton', 'Anton-Regular'], ['Brico', 'BricolageGrotesque-Bold'], ['Outfit', 'Outfit-Bold'], ['OutfitR', 'Outfit-Regular']])
  if (!GlobalFonts.registerFromPath(path.join(FD, f + '.ttf'), k)) throw Error('font missing: ' + f);
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, u) => a + (b - a) * u;
const io = x => { x = cl(x); return x * x * (3 - 2 * x) }, out = x => 1 - (1 - cl(x)) ** 3;
const back = x => { x = cl(x); const c = 1.6; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2 };
const hash = n => { const v = Math.sin(n * 127.1 + 311.7) * 43758.5453; return v - Math.floor(v) };
const rgba = (h, a) => { const n = parseInt(h.slice(1), 16); return `rgba(${n >> 16},${n >> 8 & 255},${n & 255},${a})` };
const mix = (a, b, u) => { const p = parseInt(a.slice(1), 16), q = parseInt(b.slice(1), 16), f = s => Math.round(lerp(p >> s & 255, q >> s & 255, cl(u))); return '#' + [16, 8, 0].map(s => f(s).toString(16).padStart(2, '0')).join('') };
const box = (x, c, a, b, w, h, r = 0) => { x.fillStyle = c; x.beginPath(); x.roundRect(a, b, w, h, r); x.fill() };
const disc = (x, c, a, b, r) => { x.fillStyle = c; x.beginPath(); x.arc(a, b, r, 0, TAU); x.fill() };
const poly = (x, c, p) => { x.fillStyle = c; x.beginPath(); p.forEach((q, i) => i ? x.lineTo(q[0], q[1]) : x.moveTo(q[0], q[1])); x.closePath(); x.fill() };
const line = (x, c, w, p, cap = 'round') => { x.strokeStyle = c; x.lineWidth = w; x.lineCap = cap; x.lineJoin = 'round'; x.beginPath(); p.forEach((q, i) => i ? x.lineTo(q[0], q[1]) : x.moveTo(q[0], q[1])); x.stroke() };
const vg = (x, stops, y0 = 0, y1 = H, a = 0, w = W) => { const g = x.createLinearGradient(0, y0, 0, y1); stops.forEach(([p, c]) => g.addColorStop(p, c)); x.fillStyle = g; x.fillRect(a, y0, w, y1 - y0) };
const glow = (x, a, b, r, c, al = 1, op = 'screen') => { x.save(); x.globalCompositeOperation = op; const g = x.createRadialGradient(a, b, 0, a, b, r); g.addColorStop(0, rgba(c, al)); g.addColorStop(.35, rgba(c, al * .42)); g.addColorStop(1, rgba(c, 0)); x.fillStyle = g; x.fillRect(a - r, b - r, 2 * r, 2 * r); x.restore() };
const txt = (x, s, a, b, size, c, font = 'Outfit', al = 'center', o = {}) => { x.save(); x.font = `${size}px ${font}`; x.textAlign = al; x.textBaseline = o.base || 'middle'; if (o.ls) x.letterSpacing = o.ls + 'px'; if (o.stroke) { x.lineJoin = 'round'; x.strokeStyle = o.sc || '#000'; x.lineWidth = o.stroke; x.strokeText(s, a, b) } x.fillStyle = c; x.fillText(s, a, b); x.restore() };
const fit = (x, s, w, size, font) => { x.save(); do { x.font = `${size}px ${font}`; size -= 4 } while (x.measureText(s).width > w && size > 24); x.restore(); return size + 4 };
const _c = {}; const cache = (k, w, h, fn) => { if (!_c[k]) { const c = createCanvas(w, h); fn(c.getContext('2d'), w, h); _c[k] = c } return _c[k] };
function grain(x, f, a = .07) { const n = cache('grain' + f % 4, 360, 640, (g, w, h) => { const d = g.createImageData(w, h); let s = 9 + f % 4 * 77; for (let i = 0; i < d.data.length; i += 4) { s = (s * 16807) % 2147483647; const v = s % 255; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255 } g.putImageData(d, 0, 0) }); x.save(); x.globalCompositeOperation = 'overlay'; x.globalAlpha = a; x.drawImage(n, 0, 0, W, H); x.restore() }
const shade = (x, top = .62, bot = .72) => { vg(x, [[0, `rgba(5,7,12,${top})`], [1, 'rgba(5,7,12,0)']], 0, 760); vg(x, [[0, 'rgba(5,7,12,0)'], [1, `rgba(5,7,12,${bot})`]], 1050, H) };
// moods for the sky
const SKY = { dawn: ['#2b3a67', '#e58e6b', '#ffd9a0'], day: ['#3f8fd6', '#8cc7ee', '#e9f5f7'], dusk: ['#2a1f4e', '#c2496a', '#ffb25e'], night: ['#060a1c', '#101c40', '#25386b'], rain: ['#26313f', '#4c5b6b', '#8796a0'] };
const sky = (x, m, y1 = 1300) => { const s = SKY[m] || SKY.dusk; vg(x, [[0, s[0]], [.6, s[1]], [1, s[2]]], 0, y1); x.fillStyle = s[2]; x.fillRect(0, y1, W, H - y1) };
const stars = (x, t, n, y1, seed = 1) => { for (let i = 0; i < n; i++) disc(x, `rgba(255,244,220,${.25 + .6 * hash(seed + i) * (.7 + .3 * Math.sin(t * 2 + i))})`, hash(seed + i * 1.7) * W, hash(seed + i * 2.3) * y1, 1 + 2.2 * hash(seed + i * 3.1)) };
// people as clean silhouettes. pose = joint angles in degrees, 0 = down; h = body height; dir = 1 faces right
const POSE = {
  stand: { lean: 0, al: [12, 6], ar: [-12, -4], ll: [6, 0], lr: [-6, 0] },
  bat: { lean: 14, al: [52, 74], ar: [60, 66], ll: [24, -8], lr: [-22, 10], bat: 20 },
  hit: { lean: -8, al: [128, 150], ar: [138, 146], ll: [34, 4], lr: [-26, -30], bat: 200 },
  bowl: { lean: 22, al: [176, 186], ar: [58, 96], ll: [46, 10], lr: [-46, -84] },
  cheer: { lean: 0, al: [158, 176], ar: [-158, -176], ll: [10, 0], lr: [-10, 0] },
  field: { lean: 40, al: [34, 24], ar: [16, 34], ll: [42, -30], lr: [-10, -52] },
  walk: { lean: 5, al: [24, 34], ar: [-26, -10], ll: [24, 6], lr: [-24, -34] },
  sit: { lean: 6, al: [36, 80], ar: [28, 86], ll: [84, 4], lr: [78, -4] },
  phone: { lean: 8, al: [30, 118], ar: [10, 20], ll: [6, 0], lr: [-6, 0] },
  headin: { lean: 24, al: [36, 174], ar: [26, 170], ll: [86, 2], lr: [78, -2] }
};
const lerpPose = (a, b, u) => { const o = {}; for (const k in a) o[k] = Array.isArray(a[k]) ? a[k].map((v, i) => lerp(v, (b[k] || a[k])[i], u)) : lerp(a[k], b[k] === undefined ? a[k] : b[k], u); return o };
function person(x, pose, px, py, h, c, o = {}) {
  const p = typeof pose === 'string' ? POSE[pose] : pose, d = o.dir || 1, s = h / 100, R = a => a * Math.PI / 180;
  x.save(); x.translate(px, py); x.scale(d * s, s);
  const hip = [0, -50], top = [Math.sin(R(p.lean)) * 32, -50 - Math.cos(R(p.lean)) * 32];
  const limb = (from, [a, b], l1, l2, w) => { const k = [from[0] + Math.sin(R(a)) * l1, from[1] + Math.cos(R(a)) * l1], e = [k[0] + Math.sin(R(b)) * l2, k[1] + Math.cos(R(b)) * l2]; line(x, w.c || c, w.w, [from, k]); line(x, w.c || c, w.w * .86, [k, e]); return e };
  const legC = o.pants || c;
  const f1 = limb([hip[0] - 2, hip[1]], p.lr, 25, 24, { w: 8.4, c: legC }); line(x, o.shoe || legC, 6, [f1, [f1[0] + 5, f1[1] + 1]]);
  const e1 = limb([top[0], top[1] + 4], p.ar, 17, 17, { w: 6, c: o.arm || c });
  // torso
  x.lineCap = 'round'; line(x, c, 14, [[top[0], top[1] + 5], [hip[0], hip[1] - 3]]); line(x, c, 17, [[top[0], top[1] + 7], [top[0] * .55, hip[1] - 14]]);
  const f2 = limb([hip[0] + 2, hip[1]], p.ll, 25, 24, { w: 8.8, c: legC }); line(x, o.shoe || legC, 6, [f2, [f2[0] + 5, f2[1] + 1]]);
  const e2 = limb([top[0], top[1] + 4], p.al, 17, 17, { w: 6.2, c: o.arm || c });
  const hx = top[0] + Math.sin(R(p.lean)) * 9 + 1, hy = top[1] - 10; line(x, o.skin || c, 6, [[top[0], top[1]], [hx, hy]]); x.fillStyle = o.skin || c; x.beginPath(); x.ellipse(hx, hy - 1, 7.4, 8.8, 0, 0, TAU); x.fill();
  if (o.cap) { x.fillStyle = o.cap; x.beginPath(); x.arc(hx, hy - 3, 8.2, Math.PI, 0); x.fill(); line(x, o.cap, 2.6, [[hx, hy - 3], [hx + 13, hy - 2.4]]) }
  if (o.hair) { x.fillStyle = o.hair; x.beginPath(); x.arc(hx - .6, hy - 3, 8.4, Math.PI * .92, -.1); x.fill() }
  if (p.bat !== undefined) { const a = R(p.bat), n = [e2[0] + Math.sin(a) * 9, e2[1] + Math.cos(a) * 9], z = [e2[0] + Math.sin(a) * 40, e2[1] + Math.cos(a) * 40]; line(x, o.bat || c, 2.6, [e2, n]); line(x, o.bat || c, 6.8, [n, z], 'butt') }
  x.restore(); return { hand: [px + d * s * e2[0], py + s * e2[1]], head: [px + d * s * hx, py + s * hy] };
}
const stumps = (x, a, b, h, c, w = 7) => { for (let i = -1; i < 2; i++) line(x, c, w, [[a + i * h * .16, b], [a + i * h * .16, b - h]]); line(x, c, w * .7, [[a - h * .17, b - h - w * .5], [a + h * .17, b - h - w * .5]]) };
const seam = (x, a, b, r, rot, c1 = '#c0261f', c2 = '#5f0d0d') => { x.save(); x.translate(a, b); const g = x.createRadialGradient(-r * .35, -r * .4, r * .1, 0, 0, r); g.addColorStop(0, '#f0604f'); g.addColorStop(.4, c1); g.addColorStop(1, c2); x.fillStyle = g; x.beginPath(); x.arc(0, 0, r, 0, TAU); x.fill(); x.clip(); x.rotate(rot); x.strokeStyle = '#f7ead2'; x.lineWidth = r * .03; for (const k of [-.09, .09]) { x.beginPath(); x.ellipse(k * r, 0, r * .16, r, 0, 0, TAU); x.stroke() } x.lineWidth = r * .035; for (let i = -9; i < 10; i++) { const y = i * r * .105, q = Math.sqrt(Math.max(0, 1 - (y / r) ** 2)) * r * .16; for (const s of [-1, 1]) line(x, '#f7ead2', r * .032, [[s * q, y], [s * (q + r * .11), y + r * .03]]) } x.restore() };
module.exports = { createCanvas, W, H, TAU, cl, lerp, io, out, back, hash, rgba, mix, box, disc, poly, line, vg, glow, txt, fit, cache, grain, shade, sky, SKY, stars, POSE, lerpPose, person, stumps, seam };
