// The two founders as Minecraft characters: real 64x64 skins, painted pixel by pixel,
// with the skin's second layer (hair, collar, hood) standing out as small blocks.
import * as THREE from 'three'

export const SIZE = { head: [8, 8, 8], body: [8, 12, 4], armR: [4, 12, 4], armL: [4, 12, 4], legR: [4, 12, 4], legL: [4, 12, 4] }
const FACES = ['front', 'back', 'right', 'left', 'top', 'bottom']
const dims = ([w, h, d], f) => (f === 'front' || f === 'back' ? [w, h] : f === 'right' || f === 'left' ? [d, h] : [w, d])

function rng(seed) { return () => ((seed = (seed * 16807) % 2147483647) / 2147483647) }
function shade(hex, k) {
  const n = parseInt(hex.slice(1), 16)
  return '#' + [n >> 16, (n >> 8) & 255, n & 255].map((v) => Math.max(0, Math.min(255, Math.round(v * k))).toString(16).padStart(2, '0')).join('')
}

const flip = (rows) => rows.map((r) => [...r].reverse().join(''))
const fill = (part, f, ch) => { const [w, h] = dims(SIZE[part], f); return Array(h).fill(ch.repeat(w)) }
const all = (part, ch) => Object.fromEntries(FACES.map((f) => [f, fill(part, f, ch)]))
const sleeve = (part, cloth, cuff, hand, cuffAt = 9, handAt = 10) => {
  const o = all(part, cloth)
  for (const f of ['front', 'back', 'right', 'left']) o[f] = o[f].map((r, i) => (i >= handAt ? hand : i >= cuffAt ? cuff : cloth).repeat(4))
  o.bottom = fill(part, 'bottom', hand)
  return o
}
const leg = (part, cloth, shoe, sole) => {
  const o = all(part, cloth)
  for (const f of ['front', 'back', 'right', 'left']) o[f] = o[f].map((r, i) => (i === 11 ? sole : i >= 9 ? shoe : cloth).repeat(4))
  o.bottom = fill(part, 'bottom', sole)
  return o
}

const ALI_SIDE = ['hHhhHhhH', 'HhhHhhHh', 'hhHhhhhh', 'dhhhhdhd', 'dddddSSd', 'SdddsSSb', 'SSSdSSbb', 'SSSSSbbb']
const MEH_SIDE = ['tTttTtTt', 'TtTttTtt', 'ttTtTttT', 'tTtttTtt', 'ttTttttS', 'dtttdsSS', 'ddtdSSSS', 'SdddSSSp']

export const PEOPLE = {
  ali: {
    ink: { S: '#dca983', s: '#c98e69', h: '#33221a', H: '#47322a', d: '#271913', K: '#21140f', W: '#f4eee8', E: '#4a2c1c', b: '#a4785b', m: '#7a553f', l: '#a8695a', C: '#d3cfc6', c: '#bdb8ae', G: '#e2dfd7', n: '#8f8a80', P: '#2c2e38', p: '#363946', w: '#eceae6', z: '#b9b5ad' },
    grain: 0.035,
    base: {
      head: {
        front: ['hhHhhhHh', 'hHhhHhhh', 'dSSSSSSd', 'SKKSSKKS', 'SWESSEWS', 'SSSssSSS', 'bbmmmmbb', 'bbbllbbb'],
        back: ['hHhhHhhH', 'HhhHhhHh', 'hhHhhHhh', 'hHhhhhHh', 'hhhHhhhh', 'dhhhhhhd', 'ddddhddd', 'SddddddS'],
        right: ALI_SIDE, left: flip(ALI_SIDE), top: fill('head', 'top', 'h'), bottom: fill('head', 'bottom', 'b'),
      },
      body: {
        ...all('body', 'C'),
        front: ['GSSSSSSG', 'GGSSSSGG', 'CGGSSGGC', 'CCCGcCCC', 'CCCCnCCC', 'CCCCcCCC', 'CCCCnCCC', 'CCCCcCCC', 'CCCCnCCC', 'CCCCcCCC', 'cccccccc', 'PPPPPPPP'],
        back: [...Array(10).fill('CCCCCCCC'), 'cccccccc', 'PPPPPPPP'], right: [...Array(10).fill('CCCC'), 'cccc', 'PPPP'], left: [...Array(10).fill('CCCC'), 'cccc', 'PPPP'],
      },
      armR: sleeve('armR', 'C', 'c', 'S'), armL: sleeve('armL', 'C', 'c', 'S'), legR: leg('legR', 'P', 'w', 'z'), legL: leg('legL', 'P', 'w', 'z'),
    },
    // Curls: high and uneven on top, short at the sides.
    over: {
      head: {
        front: ['hHhhHhHh', 'HhH.hHhh', '.h....h.', '........', '........', '........', '........', '........'],
        back: ['hHhhHhhH', 'HhhHhhHh', 'hhHhhHhh', 'hHhhhhHh', '.hhHhhh.', '........', '........', '........'],
        right: ['hHhhHhhH', 'HhhHhhHh', 'hhHhhhh.', '.hh.....', '........', '........', '........', '........'],
        left: ['HhhHhhHh', 'hHhhHhhH', '.hhhhHhh', '.....hh.', '........', '........', '........', '........'],
        top: ['hHhhHhhH', 'HhHhhHhh', 'hhhHhhHh', 'hHhhHhhH', 'HhhHhHhh', 'hhHhhhHh', 'hHhhHhhH', 'HhhHhhHh'],
      },
      body: { front: ['GG....GG', '.GG..GG.', '..G..G..', ...Array(9).fill('........')], back: ['GGGGGGGG', ...Array(11).fill('........')], right: ['GGGG', ...Array(11).fill('....')], left: ['GGGG', ...Array(11).fill('....')] },
    },
    depth: (part, f, x, y, r) => (part === 'body' ? 0.45 : f === 'top' ? 0.7 + r() * 1.5 - (Math.abs(x - 3.5) > 3 ? 0.4 : 0) : f === 'front' ? 0.6 + r() * 0.8 : 0.5 + r() * 0.6 - y * 0.08),
  },
  mehrshad: {
    ink: { S: '#e0ac8b', s: '#cb9071', t: '#8b6b4e', T: '#a5835f', L: '#bd9b74', d: '#5b4331', K: '#3f2b20', W: '#f4eee8', E: '#4d3a2b', p: '#cc9a7c', l: '#c08072', C: '#ece4d1', c: '#d8cfb9', G: '#f5efe0', n: '#c6bca4', P: '#24262d', w: '#eceae6', z: '#b9b5ad' },
    grain: 0.03,
    base: {
      head: {
        front: ['tTtTTtTt', 'tTSSSSTt', 'tSSSSSSt', 'SKKSSKKS', 'SWESSEWS', 'SSSssSSS', 'SSSSSSSS', 'pSSllSSp'],
        back: ['tTtLtTtT', 'TtTtTtLt', 'tLtTtTtT', 'TtTtLtTt', 'tTtTtTtT', 'tdtTtdtT', 'dtdtdtdt', 'SddddddS'],
        right: MEH_SIDE, left: flip(MEH_SIDE), top: fill('head', 'top', 'T'), bottom: fill('head', 'bottom', 'S'),
      },
      body: {
        ...all('body', 'C'),
        front: ['cccSSccc', 'CCcccCCC', 'CCnCCnCC', 'CCnCCnCC', 'CCnCCnCC', 'CCCCCCCC', 'CCccccCC', 'CcCCCCcC', 'CcCCCCcC', 'cCCCCCCc', 'cccccccc', 'PPPPPPPP'],
        back: [...Array(10).fill('CCCCCCCC'), 'cccccccc', 'PPPPPPPP'], right: [...Array(10).fill('CCCC'), 'cccc', 'PPPP'], left: [...Array(10).fill('CCCC'), 'cccc', 'PPPP'],
      },
      armR: sleeve('armR', 'C', 'c', 'S'), armL: sleeve('armL', 'C', 'c', 'S'), legR: leg('legR', 'P', 'w', 'z'), legL: leg('legL', 'P', 'w', 'z'),
    },
    // Longer hair parted in the middle, falling over the ears; the hood lies on the shoulders.
    over: {
      head: {
        front: ['tTLtTLTt', 'Lt.Tt.tL', 't...t..t', '........', '........', '........', '........', '........'],
        back: ['tTtLtTtT', 'TtLtTtLt', 'tLtTtTtT', 'TtTtLtTt', 'tTtTtTtT', 'tdtTtdtT', '.tdtdtd.', '........'],
        right: ['tTtLtTtL', 'TtLtTtLt', 'tLtTtLtT', 'TtTtLtTt', 'tTtTtt..', 'dtdt....', '.dt.....', '........'],
        left: ['LtTtLtTt', 'tLtTtLtT', 'TtLtTtLt', 'tTtLtTtT', '..ttTtTt', '....tdtd', '.....td.', '........'],
        top: ['tTtLtTtT', 'TtLTTLtT', 'tLTttTLt', 'TLtTTtLT', 'LTtLLtTL', 'TLTttTLT', 'LTLttLTL', 'TLTttTLT'],
      },
      body: { front: ['GCC..CCG', '.CGccGC.', ...Array(10).fill('........')], back: ['CCCCCCCC', 'CGCCCCGC', 'cCCGGCCc', '.cCCCCc.', '..cccc..', ...Array(7).fill('........')], right: ['CCCC', 'CC..', ...Array(10).fill('....')], left: ['CCCC', '..CC', ...Array(10).fill('....')] },
    },
    depth: (part, f, x, y, r) => (part === 'body' ? (f === 'back' ? 1.7 : 0.9) : f === 'top' ? 0.6 + r() * 0.5 + (x === 3 || x === 4 ? -0.3 : 0.35) : f === 'front' ? 1.1 + r() * 0.4 : 0.8 + r() * 0.35),
  },
}

// Each face as seen from outside: where its top-left pixel starts and which way it runs.
function frame([w, h, d], f) {
  const v = (x, y, z) => new THREE.Vector3(x, y, z)
  return {
    front: [v(-w / 2, h / 2, d / 2), v(1, 0, 0), v(0, -1, 0), v(0, 0, 1)],
    back: [v(w / 2, h / 2, -d / 2), v(-1, 0, 0), v(0, -1, 0), v(0, 0, -1)],
    right: [v(-w / 2, h / 2, -d / 2), v(0, 0, 1), v(0, -1, 0), v(-1, 0, 0)],
    left: [v(w / 2, h / 2, d / 2), v(0, 0, -1), v(0, -1, 0), v(1, 0, 0)],
    top: [v(-w / 2, h / 2, -d / 2), v(1, 0, 0), v(0, 0, 1), v(0, 1, 0)],
    bottom: [v(-w / 2, -h / 2, d / 2), v(1, 0, 0), v(0, 0, -1), v(0, -1, 0)],
  }[f]
}

export class Blocks {
  constructor() { this.p = []; this.n = []; this.c = []; this.i = [] }
  quad(o, u, v, n, hex) {
    const k = this.p.length / 3, c = new THREE.Color(hex)
    for (const q of [o, o.clone().add(v), o.clone().add(u).add(v), o.clone().add(u)]) { this.p.push(q.x, q.y, q.z); this.n.push(n.x, n.y, n.z); this.c.push(c.r, c.g, c.b) }
    this.i.push(k, k + 1, k + 2, k, k + 2, k + 3)
  }
  // A block standing on a face: o its corner, u and v its sides, n its height.
  block(o, u, v, n, hex) {
    const t = o.clone().add(n), N = (a) => a.clone().normalize()
    this.quad(t, u, v, N(n), hex)
    this.quad(t.clone().add(v), u, n.clone().negate(), N(v), hex)
    this.quad(t.clone().add(u), u.clone().negate(), n.clone().negate(), N(v).negate(), hex)
    this.quad(t, v, n.clone().negate(), N(u).negate(), hex)
    this.quad(t.clone().add(u).add(v), v.clone().negate(), n.clone().negate(), N(u), hex)
  }
  mesh(material) {
    const g = new THREE.BufferGeometry()
    g.setAttribute('position', new THREE.Float32BufferAttribute(this.p, 3))
    g.setAttribute('normal', new THREE.Float32BufferAttribute(this.n, 3))
    g.setAttribute('color', new THREE.Float32BufferAttribute(this.c, 3))
    g.setIndex(this.i)
    const m = new THREE.Mesh(g, material)
    m.castShadow = m.receiveShadow = true
    return m
  }
}

/** Calls draw(layer, part, face, x, y, colour, height) for every painted pixel. */
export function pixels(who, draw) {
  const P = PEOPLE[who], r = rng(who === 'ali' ? 77 : 191)
  for (const layer of ['base', 'over']) for (const part in P[layer]) for (const f in P[layer][part])
    P[layer][part][f].forEach((row, y) => [...row].forEach((ch, x) => {
      if (ch === '.') return
      const k = 'WEKl'.includes(ch) ? 1 : 1 + (r() - 0.5) * 2 * P.grain * ('hHdtTL'.includes(ch) ? 2.4 : 1)
      draw(layer, part, f, x, y, shade(P.ink[ch], k), layer === 'over' ? P.depth(part, f, x, y, r) : 0)
    }))
}

// Mehrshad's hair, in half-size blocks: tousled waves lifted off the forehead and pushed back and to the
// sides, ends flicking out, one loose strand falling to the brows. It is grown lock by lock from the scalp,
// each lock a curved, thinning tube. Coordinates are the head's own (+-4).
const HAIR = ['#3d2b1f', '#523b2a', '#6a4e39', '#83644a', '#9d7d5e', '#b89773']
function wavyHair(out) {
  const S = 0.5, r = rng(4242), cells = new Map(), key = (i, j, k) => i * 10000 + j * 100 + k + 505050
  const J = (n) => (r() - 0.5) * 2 * n
  const free = (x, y, z, loose) => {
    if (Math.abs(x) < 4 && Math.abs(y) < 4 && Math.abs(z) < 4) return false
    if (z >= 4 && Math.abs(x) < 4.5) return loose || y > 2.9 + (Math.abs(x + 0.4) < 1.6 ? 0.5 : 0) // open forehead
    if (Math.abs(x) >= 4) return y > (z > 2.6 ? 0.9 : z > 0.6 ? 0.1 : -1.7) // ears stay clear
    return y > -3.2
  }
  function lock(p, d, len, w, bend, flick, loose) {
    const tone = 2.1 + J(1.6) + (p.y > 3 ? 0.6 : -0.4), swirl = r() * 6, reach = 0.9 + r() * 0.2
    for (let t = 0; t <= 1; t += 0.12 / len) {
      const rad = w * (loose ? 1 : 1.05 - 0.6 * t * t)
      const at = (v) => Math.round(v / S - 0.5), R = Math.ceil(rad / S)
      const [ci, cj, ck] = [at(p.x), at(p.y), at(p.z)]
      for (let i = ci - R; i <= ci + R; i++) for (let j = cj - R; j <= cj + R; j++) for (let k = ck - R; k <= ck + R; k++) {
        const x = (i + 0.5) * S, y = (j + 0.5) * S, z = (k + 0.5) * S, q = Math.hypot(x - p.x, y - p.y, z - p.z)
        if (q > Math.max(rad, 0.3) || !free(x, y, z, loose)) continue
        // A round head of hair; every lock reaches out of it a different distance, which makes it messy.
        if (!loose && (Math.abs(x / 5.8) ** 2.3 + Math.abs((y - 1.1) / 5.9) ** 2.3 + Math.abs((z + 0.1) / 5.7) ** 2.3) ** (1 / 2.3) > reach) continue
        // The middle of a lock is lighter than its edges, and its end catches the light.
        const c = tone + 0.9 * t + 0.7 * (1 - q / rad) - 0.6, id = key(i, j, k), old = cells.get(id)
        if (!old || q < old.q) cells.set(id, { i, j, k, q, c })
      }
      p.addScaledVector(d, 0.12)
      // First over and down, then the end turns up and out again: a wave, not a curtain.
      const turn = t < 0.6 ? bend : flick
      d.x += turn[0] * 0.026 + Math.sin(t * 9 + swirl) * 0.035; d.y += turn[1] * 0.026; d.z += turn[2] * 0.026 + Math.cos(t * 8 + swirl) * 0.03
      d.normalize()
    }
  }
  const V = (x, y, z) => new THREE.Vector3(x, y, z)
  // A thin layer close to the scalp, so no skin shows between the locks.
  for (let i = -9; i < 9; i++) for (let j = -7; j < 9; j++) for (let k = -9; k < 9; k++) {
    const x = (i + 0.5) * S, y = (j + 0.5) * S, z = (k + 0.5) * S
    if (Math.max(Math.abs(x), Math.abs(z)) < 4.5 && y < 4.5 && free(x, y, z) && !(z > 4 && y < 3.4)) cells.set(key(i, j, k), { i, j, k, q: 9, c: 0.6 + J(0.5) })
  }
  for (let z = -3.6; z <= 2.4; z += 1.25) for (let x = -3.6; x <= 3.7; x += 1.2) { // crown
    const s = x < 0.7 ? -1 : 1
    lock(V(x + J(0.4), 4, z + J(0.4)), V(s * (0.2 + r() * 0.5), 1, -0.15 + J(0.5)).normalize(), 3 + r() * 1.6, 0.72 + r() * 0.2, [s * 0.8, -1.7, -0.4], [s * 0.6, 1.9, J(1)])
  }
  for (let z = -3; z <= 3.7; z += 1.1) for (const x of [0, 1.1]) // over the parting, so it stays a hint and not a gap
    lock(V(x + J(0.3), 4, z), V(-0.25 + J(0.3), 1, J(0.3)).normalize(), 2.9 + r() * 0.8, 0.75, [-0.9, -1.2, -0.5], [-0.8, 0.8, 0])
  for (let x = -3.7; x <= 3.8; x += 0.95) { // front: up first, then over to its side
    const s = x < 0.7 ? -1 : 1
    lock(V(x + J(0.25), 3.9, 3.7), V(s * (0.15 + r() * 0.35), 0.9, 0.5 + J(0.2)).normalize(), 3.4 + r() * 1.6, 0.72 + r() * 0.15, [s * 1.5, -1.9, -0.2], [s * 0.9, 1.7, 0.3])
  }
  for (const s of [-1, 1]) for (let y = 0.8; y <= 3.6; y += 1.1) for (let z = -3.4; z <= 3.2; z += 1.25) // sides: back, with the ends out
    lock(V(s * 4, y + J(0.3), z + J(0.3)), V(s * (0.55 + r() * 0.25), 0.1 + J(0.25), -0.5).normalize(), 2.6 + r() * 1.6, 0.62 + r() * 0.18, [s * -0.2, -1.8, -0.6], [s * 1.8, 1.9, -0.2])
  for (let y = -1.8; y <= 3.6; y += 1.15) for (let x = -3.5; x <= 3.6; x += 1.15) // back
    lock(V(x + J(0.3), y + J(0.3), -4), V(J(0.5), 0.1, -0.7).normalize(), 2.6 + r() * 1.3, 0.68, [x * 0.12, -1.9, 0.1], [J(1.2), 1.2, -1.2])
  // Loose strands: a long one to the brows, and a short curl beside it.
  lock(V(0.15, 4.6, 4.7), V(-0.15, -0.8, 0.2).normalize(), 3.7, 0.26, [-0.35, -0.7, -0.5], [0.5, -0.2, 0], true)
  lock(V(-1.7, 4.3, 4.7), V(-0.4, -0.7, 0.2).normalize(), 2.4, 0.26, [0.2, -0.6, -0.5], [1.6, 0.2, 0], true)
  const sides = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]]
  for (const { i, j, k, c } of cells.values()) {
    const hex = shade(HAIR[Math.max(0, Math.min(5, Math.round(c)))], 0.98 + r() * 0.05), m = V((i + 0.5) * S, (j + 0.5) * S, (k + 0.5) * S)
    for (const [a, b, e] of sides) {
      if (cells.has(key(i + a, j + b, k + e))) continue
      const n = V(a, b, e), u = a ? V(0, 0, -a) : V(b || e, 0, 0), w = n.clone().cross(u).negate() // w x u = n
      out.quad(m.clone().addScaledVector(n, S / 2).addScaledVector(u, -S / 2).addScaledVector(w, -S / 2), u.multiplyScalar(S), w.multiplyScalar(S), n, hex)
    }
  }
}

const PIVOT = { head: [0, 24, 0, 0, 4, 0], body: [0, 18, 0, 0, 0, 0], armR: [-6, 22, 0, 0, -4, 0], armL: [6, 22, 0, 0, -4, 0], legR: [-2, 12, 0, 0, -6, 0], legL: [2, 12, 0, 0, -6, 0] }

export function person(who, material) {
  const built = Object.fromEntries(Object.keys(SIZE).map((k) => [k, new Blocks()]))
  pixels(who, (layer, part, f, x, y, hex, height) => {
    if (who === 'mehrshad' && layer === 'over' && part === 'head') return // the skin's flat hair; the model has its own
    const size = SIZE[part], [w, h] = dims(size, f)
    let [o, u, v, n] = frame(size, f)
    const s = layer === 'over' ? 1 + 0.9 / Math.max(w, h) : 1 // the outer layer is a little larger, so corners close
    const mid = o.clone().addScaledVector(u, w / 2).addScaledVector(v, h / 2)
    const at = mid.addScaledVector(u, (x - w / 2) * s).addScaledVector(v, (y - h / 2) * s)
    u = u.clone().multiplyScalar(s); v = v.clone().multiplyScalar(s)
    if (layer === 'over') built[part].block(at, u, v, n.clone().multiplyScalar(height), hex)
    else built[part].quad(at, u, v, n, hex)
  })
  if (who === 'mehrshad') wavyHair(built.head)
  const root = new THREE.Group(), parts = {}
  for (const k in built) {
    const [px, py, pz, ox, oy, oz] = PIVOT[k], g = new THREE.Group(), m = built[k].mesh(material)
    g.position.set(px, py, pz); m.position.set(ox, oy, oz); g.name = k
    if (k.startsWith('leg')) m.scale.set(0.998, 1, 0.998)
    g.add(m); root.add(g); parts[k] = g
  }
  root.name = who
  return { root, parts }
}

const AT = { base: { head: [0, 0], body: [16, 16], armR: [40, 16], armL: [32, 48], legR: [0, 16], legL: [16, 48] }, over: { head: [32, 0], body: [16, 32], armR: [40, 32], armL: [48, 48], legR: [0, 32], legL: [0, 48] } }
/** The same painting as a standard Minecraft skin: 64x64 RGBA. */
export function skin(who) {
  const out = new Uint8Array(64 * 64 * 4)
  pixels(who, (layer, part, f, x, y, hex) => {
    const [w, , d] = SIZE[part], [u, v] = AT[layer][part]
    const [fx, fy] = { top: [d, 0], bottom: [d + w, 0], right: [0, d], front: [d, d], left: [d + w, d], back: [2 * d + w, d] }[f]
    const i = ((v + fy + y) * 64 + u + fx + x) * 4, n = parseInt(hex.slice(1), 16)
    out.set([n >> 16, (n >> 8) & 255, n & 255, 255], i)
  })
  return out
}
