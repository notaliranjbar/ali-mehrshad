import * as THREE from 'three'
import { Blocks, person } from './people.js'

const lerp = THREE.MathUtils.lerp
const mat = () => new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.92, metalness: 0 })

// Javab's logo, cut into blocks. Cell = a quarter of the logo's stroke.
const CELL = 0.305, U = 3.05
function hook() {
  const pts = []
  // Nudged onto the block grid, so the strokes stay an even four blocks thick.
  for (let x = -5; x >= -8; x -= 0.1) pts.push([x * CELL, -7 * CELL])
  for (let a = 0; a <= Math.PI; a += 0.04) pts.push([(-8 - 4 * Math.sin(a)) * CELL, (-3 - 4 * Math.cos(a)) * CELL])
  pts.push([-8 * CELL, CELL], [-7.5 * CELL, CELL])
  return pts
}
function logo(material) {
  const b = new Blocks(), L = hook(), R = L.map(([x, y]) => [-x, -y]), B = Array.from({ length: 35 }, (_, i) => [0, -0.85 + i * 0.05])
  const v = (x, y, z) => new THREE.Vector3(x, y, z), D = 9
  const kinds = [[L, ['#bda3f9', '#c6affa', '#b397f4']], [R, ['#7a45ea', '#8150ef', '#6f3be0']], [B, ['#ffffff', '#f3effc', '#ebe4fa']]]
  let s = 9; const r = () => ((s = (s * 16807) % 2147483647) / 2147483647)
  for (const [pts, tone] of kinds) for (let i = -16; i < 16; i++) for (let j = -12; j < 12; j++) {
    const x = (i + 0.5) * CELL, y = (j + 0.5) * CELL
    if (!pts.some(([a, c]) => Math.hypot(a - x, c - y) < 0.6)) continue
    // One block through the whole depth, in three pieces so its sides show the grain too.
    for (let k = 0; k < 3; k++) b.block(v(i * U, -j * U, -D / 2 + (k * D) / 3), v(U, 0, 0), v(0, -U, 0), v(0, 0, D / 3 + (k === 2 ? (r() < 0.12 ? 0.5 : 0) : 0)), tone[Math.floor(r() * 3)])
  }
  return b.mesh(material)
}
function ground(material) {
  const b = new Blocks(); let s = 5; const r = () => ((s = (s * 16807) % 2147483647) / 2147483647), v = (x, y, z) => new THREE.Vector3(x, y, z)
  const tones = ['#6d55ab', '#7760b6', '#634c9f', '#7159b0'], W = 110, H = 9
  for (let i = 0; i < W; i++) for (let k = 0; k < H; k++) {
    const x = (i - W / 2) * U, z = (k - 5) * U, drop = Math.abs(x) > 60 && r() < 0.18 ? -0.9 : 0
    b.block(v(x, -3 * U, z), v(U, 0, 0), v(0, 0, U), v(0, 3 * U + drop, 0), tones[Math.floor(r() * 4)])
  }
  return b.mesh(material)
}

function pose(p, t, i, look, wave) {
  const { head, armR, armL, legR, legL, body } = p.parts, a = Math.sin(t * 1.5 + i * 2)
  head.rotation.y = lerp(head.rotation.y, look.x, 0.09); head.rotation.x = lerp(head.rotation.x, look.y, 0.09)
  armR.rotation.set(a * 0.07, 0, -0.07 - 0.02 * a); armL.rotation.set(-a * 0.07, 0, 0.07 + 0.02 * a)
  legR.rotation.x = 0; legL.rotation.x = 0; body.rotation.x = 0
  // The inner arm of each one waves: they greet the visitor, not the edge of the page.
  const arm = i ? armL : armR, sgn = i ? 1 : -1
  arm.rotation.z = lerp(arm.rotation.z, sgn * (2.65 + 0.22 * Math.sin(t * 7)), wave)
}

// Frames 0 to 3 go down a ladder with the back to us; frame 4 has arrived, turns round and waves.
function climb({ root, parts: { head, armR, armL, legR, legL } }, n) {
  root.rotation.y = n === 4 ? -0.25 : Math.PI; head.rotation.set(0, 0, 0)
  if (n === 4) { armL.rotation.set(0, 0, 2.7); return }
  const a = [0.42, 0, -0.42, 0][n]
  armR.rotation.set(-2.5 - a, 0, 0); armL.rotation.set(-2.5 + a, 0, 0); legR.rotation.x = -0.45 + a; legL.rotation.x = -0.45 - a
}

function mount(box) {
  const kind = box.dataset.scene, still = box.dataset.still !== undefined, step = box.dataset.step
  const calm = matchMedia('(prefers-reduced-motion:reduce)').matches
  let gl
  try { gl = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: still }) } catch { return }
  gl.shadowMap.enabled = true; gl.shadowMap.type = THREE.PCFShadowMap
  gl.setPixelRatio(still ? 1 : Math.min(devicePixelRatio, 2))
  const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(kind === 'both' ? 23 : 20, 1, 10, 800), world = new THREE.Group(), m = mat()
  scene.add(world, new THREE.HemisphereLight('#ffffff', '#8a78b8', 1.75))
  const sun = new THREE.DirectionalLight('#fff4e4', 2.5), rim = new THREE.DirectionalLight('#a985ff', 1.5)
  sun.position.set(-40, 70, 90); rim.position.set(60, 30, -60); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0006; sun.shadow.normalBias = 0.12
  Object.assign(sun.shadow.camera, { left: -90, right: 90, top: 70, bottom: -70, near: 1, far: 260 }); scene.add(sun, rim)
  const people = []; let fit = null
  if (kind === 'both') {
    // Both stand on one long block floor, with the logo built between them.
    const mark = logo(m), floor = ground(m), ali = person('ali', m), meh = person('mehrshad', m)
    world.add(floor, mark, ali.root, meh.root); people.push(ali, meh)
    ali.root.scale.setScalar(1.15); meh.root.scale.setScalar(1.15)
    ali.root.rotation.y = -0.3; meh.root.rotation.y = 0.3
    fit = (aspect) => {
      const near = aspect < 1.5, x = near ? 22 : 37, k = near ? 0.33 : 0.46, high = Math.max(near ? 58 : 54, (near ? 68 : 108) / aspect), away = 260
      ali.root.position.set(x, 0, 6); meh.root.position.set(-x, 0, 6)
      mark.scale.setScalar(k); mark.position.set(0, 30.5 * k, -9)
      cam.fov = (2 * Math.atan(high / 2 / away) * 180) / Math.PI
      const mid = -8.2 + high / 2; cam.position.set(0, mid + 22, away); cam.lookAt(0, mid, 0)
    }
  } else {
    const p = person(kind, m); world.add(p.root); people.push(p)
    p.root.rotation.y = +(box.dataset.yaw ?? (kind === 'ali' ? -0.42 : -0.36))
    cam.position.set(0, 27, 88); cam.lookAt(0, 23.2, 0)
    if (step !== undefined) { cam.position.set(0, 21, 146); cam.lookAt(0, 20.5, 0) }
  }
  const idx = kind === 'mehrshad' ? 1 : 0
  // Name tags float above the heads, as in the game.
  const tags = () => box.querySelectorAll('[data-tag]').forEach((el) => {
    const p = people[+el.dataset.tag].root.position, at = new THREE.Vector3(p.x, 43.5, p.z); cam.updateMatrixWorld(); at.project(cam)
    box.style.setProperty(`--x${el.dataset.tag}`, `${(at.x + 1) * 50}%`); box.style.setProperty('--y', `${(1 - at.y) * 50}%`)
  })
  const size = () => {
    const w = box.clientWidth, h = box.clientHeight; if (!w || !h) return
    gl.setSize(w, h, false); cam.aspect = w / h; fit?.(cam.aspect); cam.updateProjectionMatrix(); tags()
  }
  size(); new ResizeObserver(size).observe(box)
  const mouse = { x: 0, y: 0 }
  if (!calm && !still) addEventListener('pointermove', (e) => { const r = box.getBoundingClientRect(); mouse.x = Math.max(-1, Math.min(1, (e.clientX - r.left - r.width / 2) / innerWidth * 1.6)); mouse.y = Math.max(-1, Math.min(1, (e.clientY - r.top - r.height / 3) / innerHeight * 1.4)) }, { passive: true })
  let spin = 0, drag = null
  if (kind !== 'both' && !still) {
    box.style.touchAction = 'pan-y'; box.style.cursor = 'grab'
    box.addEventListener('pointerdown', (e) => { drag = e.clientX; box.setPointerCapture(e.pointerId) })
    box.addEventListener('pointermove', (e) => { if (drag !== null) { spin += (e.clientX - drag) * 0.012; drag = e.clientX; if (calm) draw(0) } })
    for (const n of ['pointerup', 'pointercancel']) box.addEventListener(n, () => { drag = null })
  }
  const base = people[0].root.rotation.y
  // Which character is under this point? (a box from its feet to a little above its hair)
  const under = (e) => {
    const r = box.getBoundingClientRect(), v = new THREE.Vector3(), at = (p, dx, y) => { v.set(p.x + dx, y, p.z).project(cam); return [(v.x + 1) / 2 * r.width, (1 - v.y) / 2 * r.height] }
    const x = e.clientX - r.left, y = e.clientY - r.top
    return people.findIndex(({ root: { position: p, scale: s } }) => { const [l, t] = at(p, -10 * s.x, 36 * s.y), [q, b] = at(p, 10 * s.x, 0); return x > l && x < q && y > t && y < b })
  }
  if (!still) {
    let from = null
    box.addEventListener('pointerdown', (e) => { from = [e.clientX, e.clientY] })
    box.addEventListener('click', (e) => { if ((e.target !== gl.domElement && e.target !== box) || !from || Math.hypot(e.clientX - from[0], e.clientY - from[1]) > 8) return; const i = under(e); if (i >= 0) box.dispatchEvent(new CustomEvent('tap', { detail: i })) })
    if (kind === 'both') box.addEventListener('pointermove', (e) => { gl.domElement.style.cursor = e.target === gl.domElement && under(e) >= 0 ? 'pointer' : '' }, { passive: true })
  }
  // Tapping a name makes that one wave back.
  let now = 0; const called = [-9, -9]; box.addEventListener('talk', (e) => { called[e.detail] = now })
  function draw(t) {
    now = t
    // Wave hello on arrival, then now and then.
    const c = t % 9, wave = still || calm ? (kind === 'both' ? 0 : 0) : THREE.MathUtils.smoothstep(c, 0.5, 1) * (1 - THREE.MathUtils.smoothstep(c, 2.6, 3.1))
    people.forEach((p, i) => pose(p, still || calm ? 0 : t, kind === 'both' ? i : idx, { x: mouse.x * 0.6 - p.root.rotation.y * 0.55, y: mouse.y * 0.3 }, still || calm ? 0 : Math.max(wave, THREE.MathUtils.smoothstep(t - called[i], 0, 0.4) * (1 - THREE.MathUtils.smoothstep(t - called[i], 2, 2.5)))))
    if (still || calm) people.forEach((p) => { p.parts.head.rotation.set(0, -p.root.rotation.y * 0.55, 0) })
    if (kind === 'both') { world.rotation.y = still || calm ? 0 : lerp(world.rotation.y, mouse.x * 0.05, 0.06) }
    else { if (drag === null && Math.abs(spin) > 0.002 && !calm) spin = lerp(spin, Math.round(spin / (2 * Math.PI)) * 2 * Math.PI, 0.03); people[0].root.rotation.y = base + spin }
    if (step !== undefined) climb(people[0], +step)
    gl.render(scene, cam)
  }
  gl.domElement.setAttribute('aria-hidden', 'true')
  draw(0); box.append(gl.domElement); box.classList.add('live')
  if (still) { document.title = 'ready'; return }
  if (calm) { new ResizeObserver(() => draw(0)).observe(box); return }
  let on = false, id = 0
  const loop = (ms) => { draw(ms / 1000); id = on ? requestAnimationFrame(loop) : 0 }
  new IntersectionObserver(([e]) => { on = e.isIntersecting; if (on && !id) id = requestAnimationFrame(loop) }).observe(box)
}
// The pages change without a reload, so site.js asks for the characters of each page when it is first shown.
window.people = (root) => root.querySelectorAll('[data-scene]:not(.live)').forEach(mount)
window.people(document.querySelector('.pg:not([hidden])') || document)
