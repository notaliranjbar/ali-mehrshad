document.documentElement.classList.add('js')
const $ = (q, r = document) => r.querySelector(q), $$ = (q, r = document) => [...r.querySelectorAll(q)]
const calm = matchMedia('(prefers-reduced-motion:reduce)').matches

// Everything one page needs. Each page is started once and then kept, so coming back to it costs nothing.
function start(pg) {
  // What each founder says: from the name tag or from the character itself.
  for (const box of $$('[data-says]', pg)) {
    const t = $('.talk', box), p = $('p', t), says = JSON.parse(box.dataset.says), tags = $$('.tag', box)
    const shut = () => { t.hidden = true; tags.forEach((x) => x.setAttribute('aria-expanded', false)) }
    const open = (i) => {
      const again = !t.hidden && t.dataset.who === String(i); shut(); if (again) return
      tags[i]?.setAttribute('aria-expanded', true); t.dataset.who = i; p.textContent = says[i]; t.hidden = false
      box.querySelector('canvas')?.parentElement.dispatchEvent(new CustomEvent('talk', { detail: i }))
    }
    tags.forEach((b, i) => b.addEventListener('click', () => open(i)))
    ;($('[data-scene]', box) || box).addEventListener('tap', (e) => open(e.detail))
    document.addEventListener('click', (e) => { if (!t.hidden && !box.contains(e.target)) shut() })
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') shut() })
  }

  // The agents: a sheet with everything the tapped one can do.
  const sheet = $('.sheet', pg)
  if (sheet) {
    const show = (k) => { $$('.who', sheet).forEach((x) => { x.hidden = x.dataset.a !== k }); $$('.swap button', sheet).forEach((b) => b.setAttribute('aria-pressed', b.dataset.a === k)); sheet.scrollTop = 0 }
    $$('.ag', pg).forEach((b) => b.addEventListener('click', () => { show(b.dataset.a); sheet.showModal() }))
    sheet.addEventListener('click', (e) => { const b = e.target.closest('.swap button'); if (b) show(b.dataset.a); if (e.target === sheet || e.target.closest('.x')) sheet.close() })
  }

  // Javab's recipe: the tools drop into their slots once, when they come into view. A tapped one says what it does.
  const craft = $('.craft', pg)
  if (craft) {
    new IntersectionObserver(([e], io) => { if (e.isIntersecting) { craft.classList.add('go'); io.disconnect() } }, { threshold: 0.3 }).observe(craft)
    const line = $('.say', pg), slots = $$('button', craft), pick = (b) => { slots.forEach((o) => o.setAttribute('aria-pressed', o === b)); const n = document.createElement('b'); n.textContent = b.getAttribute('aria-label'); line.replaceChildren(n, b.dataset.say) }
    slots.forEach((b) => b.addEventListener('click', () => pick(b))); pick(slots[4])
  }

  // Projects on phones: swipe, or tap an icon. The scroll itself is the browser's own.
  const show = $('.show', pg)
  if (show) {
    let back = 0
    const settle = (was) => { back = setTimeout(() => { if (show.scrollLeft === was) show.style.scrollSnapType = ''; else settle(show.scrollLeft) }, 200) } // the snap comes back once it rests
    const apps = $$('.app', show), icons = $$('.pick button', pg), on = (i) => icons.forEach((b, k) => b.setAttribute('aria-pressed', k === i))
    icons.forEach((b, i) => b.addEventListener('click', () => { const a = apps[i].getBoundingClientRect(), s = show.getBoundingClientRect()
      show.style.scrollSnapType = 'none' // the snap would stop at the one in between
      show.scrollBy({ left: a.left + a.width / 2 - s.left - s.width / 2, behavior: calm ? 'auto' : 'smooth' }); clearTimeout(back); settle(NaN) }))
    let due = 0
    const near = () => { due = 0; const s = show.getBoundingClientRect(); if (!s.width) return; const d = apps.map((a) => { const r = a.getBoundingClientRect(); return Math.abs(r.left + r.width / 2 - s.left - s.width / 2) }); on(d.indexOf(Math.min(...d))) }
    show.addEventListener('scroll', () => { due ||= requestAnimationFrame(near) }, { passive: true }); on(0)
  }

  // The climb: the scroll moves him down the ladder, hand over hand, and each year lights up as he passes.
  const tl = $('.tl', pg)
  if (tl) {
    const man = $('.man', tl), years = $$('li', tl); let due = 0
    const set = () => {
      due = 0; const r = tl.getBoundingClientRect(), way = tl.offsetHeight - 98; if (!r.height) return
      // He starts when the top of the ladder is well in view. On a tall window the page ends early, so he lands just before its end.
      const from = r.top + scrollY - innerHeight * 0.72, to = Math.min(from + r.height, document.documentElement.scrollHeight - innerHeight - 48)
      const part = calm || scrollY >= to ? 1 : Math.max(0, (scrollY - from) / (to - from)), y = Math.round(part * way), frame = y >= way ? 4 : Math.floor(y / 13) % 4
      man.classList.toggle('home', frame === 4)
      man.style.transform = `translateY(${y}px)`; man.style.backgroundPositionX = `${-50 * frame}px`
      years.forEach((l) => l.classList.toggle('on', l.offsetTop < y + 46))
    }
    addEventListener('scroll', () => { due ||= requestAnimationFrame(set) }, { passive: true }); addEventListener('resize', set); addEventListener('load', set); set()
  }
}

// The three pages are one app: a tap on another page swaps it in place. Without this script the links still work.
const FILES = ['index.html', 'ali.html', 'mehrshad.html'], fileOf = (u) => new URL(u, location.href).pathname.split('/').pop() || FILES[0]
let cur = $('.pg'), turn = 0
const wait = { [cur.dataset.page]: Promise.resolve(cur) }, seen = {}
start(cur)

const get = (file) => (wait[file] ||= fetch(file).then((r) => { if (!r.ok) throw r.status; return r.text() }).then((t) => {
  const pg = document.adoptNode($('.pg', new DOMParser().parseFromString(t, 'text/html')))
  pg.hidden = true; $$('.pg').at(-1).after(pg); start(pg); return pg
}).catch((e) => { delete wait[file]; throw e }))
const eager = (pg) => $$('img[loading=lazy]', pg).forEach((i) => { i.loading = 'eager' })
const light = (file) => $$('.dock a').forEach((a) => (fileOf(a.href) === file ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current')))

async function go(file, { y = 0, push = true } = {}) {
  const mine = ++turn; light(file)
  let pg; try { pg = await get(file) } catch { location.href = file; return }
  if (mine !== turn || pg === cur) return
  // No fade between them: the new page is there in the next frame.
  seen[cur.dataset.page] = scrollY; $('dialog[open]', cur)?.close(); cur.hidden = true; pg.hidden = false; cur = pg
  document.title = pg.dataset.title; if (push) history.pushState(null, '', file === FILES[0] ? './' : file)
  scrollTo({ top: y, behavior: 'instant' })
  dispatchEvent(new Event('scroll')); setTimeout(() => { if (cur === pg) window.people?.(pg) }, 30)
}
document.addEventListener('click', (e) => {
  const a = e.target.closest('a[href]')
  if (!a || a.origin !== location.origin || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || !FILES.includes(fileOf(a.href))) return
  e.preventDefault(); const file = fileOf(a.href)
  if (file === cur.dataset.page) scrollTo({ top: 0, behavior: calm ? 'instant' : 'smooth' }); else go(file)
})
addEventListener('popstate', () => { const f = fileOf(location.href); if (f !== cur.dataset.page) go(f, { y: seen[f] || 0, push: false }) })

// Order of loading: this page first; then the rest of its pictures, the other two pages and the 3D; their pictures last.
addEventListener('load', async () => {
  eager(cur)
  const others = FILES.filter((f) => f !== cur.dataset.page).map((f) => get(f).catch(() => null))
  await new Promise((r) => { const s = document.createElement('script'); s.src = 'people.js?v=__PEOPLE__'; s.onload = s.onerror = r; document.body.append(s) })
  if (!navigator.connection?.saveData) for (const o of others) { const pg = await o; if (pg) eager(pg) }
})
