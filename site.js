{
document.documentElement.classList.add('js')
const $ = (q, r = document) => r.querySelector(q), $$ = (q, r = document) => [...r.querySelectorAll(q)]
const calm = matchMedia('(prefers-reduced-motion:reduce)').matches

// What each founder says: from the name tag or from the character itself.
for (const box of $$('[data-says]')) {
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
const sheet = $('.sheet')
if (sheet) {
  const show = (k) => { $$('.who', sheet).forEach((x) => { x.hidden = x.dataset.a !== k }); $$('.swap button', sheet).forEach((b) => b.setAttribute('aria-pressed', b.dataset.a === k)); sheet.scrollTop = 0 }
  $$('.ag').forEach((b) => b.addEventListener('click', () => { show(b.dataset.a); sheet.showModal() }))
  sheet.addEventListener('click', (e) => { const b = e.target.closest('.swap button'); if (b) show(b.dataset.a); if (e.target === sheet || e.target.closest('.x')) sheet.close() })
}

// The conversation plays once, when it comes into view.
const chat = $('.chat')
if (chat) new IntersectionObserver(([e], io) => { if (e.isIntersecting) { chat.classList.add('go'); io.disconnect() } }, { threshold: 0.4 }).observe(chat)

// The tools: one line about the chosen one.
const hot = $('.hot')
if (hot) {
  const line = $('p', hot), pick = (b) => { $$('.inv button', hot).forEach((o) => o.setAttribute('aria-pressed', o === b)); const n = document.createElement('b'); n.textContent = b.getAttribute('aria-label'); line.replaceChildren(n, b.dataset.say) }
  $('.inv', hot).addEventListener('click', (e) => { const b = e.target.closest('button'); if (b) pick(b) }); pick($('.inv button', hot))
}

// Projects on phones: swipe, or tap an icon. The scroll itself is the browser's own.
const show = $('.show')
if (show) {
  let back = 0
  const settle = (was) => { back = setTimeout(() => { if (show.scrollLeft === was) show.style.scrollSnapType = ''; else settle(show.scrollLeft) }, 200) } // the snap comes back once it rests
  const apps = $$('.app', show), icons = $$('.pick button'), on = (i) => icons.forEach((b, k) => b.setAttribute('aria-pressed', k === i))
  icons.forEach((b, i) => b.addEventListener('click', () => { const a = apps[i].getBoundingClientRect(), s = show.getBoundingClientRect()
    show.style.scrollSnapType = 'none' // the snap would stop at the one in between
    show.scrollBy({ left: a.left + a.width / 2 - s.left - s.width / 2, behavior: calm ? 'auto' : 'smooth' }); clearTimeout(back); settle(NaN) }))
  let due = 0
  const near = () => { due = 0; const s = show.getBoundingClientRect(), d = apps.map((a) => { const r = a.getBoundingClientRect(); return Math.abs(r.left + r.width / 2 - s.left - s.width / 2) }); on(d.indexOf(Math.min(...d))) }
  show.addEventListener('scroll', () => { due ||= requestAnimationFrame(near) }, { passive: true }); on(0)
}

// The climb: the scroll moves him down the ladder, hand over hand, and each year lights up as he passes.
const tl = $('.tl')
if (tl) {
  const man = $('.man', tl), years = $$('li', tl); let due = 0
  const set = () => {
    due = 0; const r = tl.getBoundingClientRect(), way = tl.offsetHeight - 98
    const y = calm ? way : Math.round(Math.max(0, Math.min(1, (innerHeight * 0.72 - r.top) / r.height)) * way), frame = y >= way ? 4 : Math.floor(y / 13) % 4
    man.style.transform = `translateY(${y}px)`; man.style.backgroundPositionX = `${-50 * frame}px`
    years.forEach((l) => l.classList.toggle('on', l.offsetTop < y + 46))
  }
  addEventListener('scroll', () => { due ||= requestAnimationFrame(set) }, { passive: true }); addEventListener('resize', set); addEventListener('load', set); set()
}
}
