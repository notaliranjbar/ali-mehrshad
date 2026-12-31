"""Builds the founders' site (three static pages) into the repository root. Run: python source/build.py
The 3D parts come from model/ (shot.sh bundles them and draws the still pictures)."""
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE.parent
ICONS = HERE / "model/node_modules/simple-icons/icons"
OWN = {  # small line icons for skills that have no brand of their own
    "sql": '<path d="M4 6c0-1.7 3.6-3 8-3s8 1.3 8 3-3.6 3-8 3-8-1.3-8-3Zm0 0v12c0 1.7 3.6 3 8 3s8-1.3 8-3V6M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
    "product": '<path d="m12 3 8 4.5v9L12 21l-8-4.5v-9L12 3Zm0 9 8-4.5M12 12v9m0-9L4 7.5"/>',
    "brand": '<path d="M4 4h8l8 8-8 8-8-8V4Zm4.5 4.5h.01"/>',
    "character": '<path d="M5 5h14v14H5V5Zm4 5v2m6-2v2m-6 4h6"/>',
    "seo": '<path d="M10.5 17a6.5 6.5 0 1 0 0-13 6.5 6.5 0 0 0 0 13Zm5-1.5L21 21"/>',
    "matlab": '<path d="M3 18c3 0 4-12 7-12s3 9 5.500 9S19 11 21 11M3 21h18"/>',
    "blocks": '<path d="M3 8h6v8H3V8Zm12 0h6v8h-6V8ZM9 12h6"/>',
    "circuit": '<path d="M2 12h4l1.500-4 3 8 3-8 3 8 1.500-4h4"/>',
    "signal": '<path d="M4 10v4m4-8v12m4-15v18m4-14v10m4-7v4"/>',
    "ledger": '<path d="M6 3h12v18H6V3Zm3 5h6m-6 4h6m-6 4h3"/>',
}


def icon(name: str) -> str:
    if name in OWN:
        return f'<svg class="own" viewBox="0 0 24 24" aria-hidden="true">{OWN[name]}</svg>'
    d = re.search(r'<path d="([^"]+)"', (ICONS / f"{name}.svg").read_text(encoding="utf-8"))[1]
    return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>'


CSS = """
@font-face{font-family:Vazirmatn;src:url(a/vazirmatn-arabic-wght-normal.woff2) format("woff2");font-weight:100 900;font-display:swap;unicode-range:U+0600-06FF,U+0750-077F,U+200C-200F,U+FB50-FDFF,U+FE70-FEFF}
@font-face{font-family:Vazirmatn;src:url(a/vazirmatn-latin-wght-normal.woff2) format("woff2");font-weight:100 900;font-display:swap;unicode-range:U+0000-00FF,U+2000-200B,U+2010-206F}
:root{color-scheme:light;--ink:#1b1430;--soft:#574f6d;--v:#6b2de8;--vd:#5a20cb;--deep:#160e2b;--deep2:#231840;--edge:#3b2c63;--lilac:#c9b6ff;--bg:#f3effb;--card:#fbf9ff;--tint:#e6dcfa;--line:#d9cef0}
*{box-sizing:border-box;min-width:0;margin:0}html{scroll-behavior:smooth;scroll-padding-top:84px}
body{background:var(--bg);color:var(--ink);font:17px/1.9 Vazirmatn,Tahoma,sans-serif;overflow-x:clip}
a{color:inherit;text-decoration:none}img{display:block;max-width:100%;height:auto}ul,ol{list-style:none;padding:0}button{font:inherit;color:inherit}
:focus-visible{outline:3px solid #a985ff;outline-offset:3px;border-radius:8px}
.w{width:min(1160px,100% - 40px);margin-inline:auto}
h1{font-size:clamp(34px,4.4vw,58px);line-height:1.35;font-weight:850;text-wrap:balance}h2{font-size:clamp(26px,2.8vw,36px);line-height:1.45;font-weight:800}h3{font-size:20px;line-height:1.7;font-weight:750}
.lead{color:var(--soft);max-width:40em;margin-top:6px}.sec{padding-block:88px}.dark{background:var(--deep);color:#fff}.dark .lead{color:#cfc6e4}
.bar{position:sticky;top:0;z-index:9;background:var(--deep);color:#fff}.bar nav{display:flex;align-items:center;gap:4px;min-height:68px}.bar .logo{margin-inline-end:auto;padding:10px 0}.bar .logo img{height:30px;width:auto}
.bar nav a:not(.logo){padding:7px 16px;border-radius:10px;color:#cfc6e4;font-size:16px;font-weight:550;transition:background .2s,color .2s}.bar nav a:not(.logo):hover{color:#fff;background:var(--deep2)}.bar nav a[aria-current]{color:#fff!important;background:var(--edge)}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:50px;padding:8px 26px;border-radius:14px;background:var(--v);color:#fff;font-weight:700;border:0;cursor:pointer;transition:background .2s}.btn:hover{background:var(--vd)}.btn.line{background:none;box-shadow:inset 0 0 0 1.5px #5b4d80}.btn.line:hover{background:var(--deep2)}.acts{display:flex;flex-wrap:wrap;gap:12px}
/* home */
.hero{display:flex;flex-direction:column;min-height:min(860px,calc(100svh - 68px));text-align:center;padding-top:clamp(20px,4.5vh,52px)}.hero p{color:#cfc6e4;font-size:clamp(17px,1.5vw,20px);max-width:36em;margin:12px auto 22px}.hero .acts{justify-content:center}
.stage{position:relative;flex:1;min-height:clamp(330px,46vh,480px);margin-top:8px}.stage>picture img,.stage canvas{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 100%}.live>picture,.live>img{display:none!important}
.tag{position:absolute;transform:translate(-50%,-100%);padding:3px 16px;border-radius:9px;background:var(--edge);font-weight:700;font-size:17px;white-space:nowrap;transition:background .2s}.tag:hover{background:var(--v)}.stage:not(.live) .tag{display:none}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:36px}.pair article{background:var(--card);border:1px solid var(--line);border-radius:24px;padding:34px 36px;display:flex;flex-direction:column;align-items:flex-start}.pair b{color:var(--v)}.pair p{color:var(--soft);margin-block:12px 20px}.pair .btn{margin-top:auto}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:28px}.chips li{display:flex;align-items:center;gap:8px;padding:4px 13px;border-radius:10px;background:var(--tint);font-size:15px;font-weight:600}.chips svg{width:17px;height:17px}
svg{fill:currentColor}svg.own{fill:none;stroke:currentColor;stroke-width:1.9;stroke-linejoin:round;stroke-linecap:round}
.slots{display:flex;flex-wrap:wrap;gap:10px}.slot{width:98px;min-height:98px;padding:14px 4px 9px;border-radius:12px;background:var(--deep2);border:2px solid var(--edge);display:flex;flex-direction:column;align-items:center;justify-content:space-between;gap:8px;color:#e9e2fa;font-size:14px;font-weight:600;line-height:1.5;text-align:center;transition:background .18s,border-color .18s,transform .18s}.slot svg{width:32px;height:32px}
.path{display:grid;grid-template-columns:repeat(4,1fr);border-top:3px solid var(--v);margin-top:44px}.path li{padding:20px 0 0 28px;position:relative}.path li:before{content:"";position:absolute;top:-10px;right:0;width:17px;height:17px;border-radius:4px;background:var(--v);box-shadow:0 0 0 6px var(--bg)}.path b{color:var(--v)}.path p{color:var(--soft)}
.end{padding-block:44px;display:grid;grid-template-columns:150px 1fr auto;align-items:center;gap:32px}.end p{color:#cfc6e4}
footer{border-top:1px solid #33284f;color:#a79dbf;font-size:15px}footer .w{display:flex;flex-wrap:wrap;gap:6px 28px;padding-block:20px}footer a:hover{color:#fff}
/* cv */
.top{display:grid;grid-template-columns:1fr clamp(250px,27vw,340px);gap:24px 56px;align-items:center;padding-top:8px}.top>div:first-child{padding-block:36px 52px}.top strong{display:block;color:var(--lilac);font-size:20px;margin-block:2px 10px}.top p{color:#d9d1ea;max-width:36em}.links{display:flex;flex-wrap:wrap;gap:4px 24px;margin-block:14px 26px}.links a{border-bottom:1px solid #6d5c97;padding-block:5px;line-height:1.7}.links a:hover{border-color:#fff}
.face3d{aspect-ratio:9/10;align-self:end}.face3d img,.face3d canvas{display:block;width:100%;height:100%;object-fit:contain}
.sub{position:sticky;top:68px;z-index:8;background:var(--tint);border-bottom:1px solid var(--line)}.sub .w{display:flex;gap:4px;overflow-x:auto;scrollbar-width:none}.sub a{flex:none;padding:10px 14px;font-weight:600;font-size:16px;color:var(--soft);border-bottom:3px solid transparent}.sub a:hover,.sub a.on{color:var(--vd);border-color:var(--v)}
.cv .sec{padding-block:72px 0;scroll-margin-top:52px}.cv .sec:last-of-type{padding-bottom:84px}
.kit{display:grid;grid-template-columns:1fr 330px;margin-top:26px;background:var(--deep);color:#fff;border-radius:26px;overflow:hidden}.groups{padding:32px 34px 38px;display:grid;grid-template-columns:1fr 1fr;gap:30px 34px;align-content:center}.groups .slots{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.groups .slot{width:auto;font-size:13.5px}.groups h3{font-size:16px;color:var(--lilac);margin-bottom:8px}
button.slot{cursor:pointer}button.slot:hover{border-color:#8a6fd0;transform:translateY(-2px)}button.slot[aria-pressed=true]{background:var(--v);border-color:#b59bff;color:#fff}
.say{background:var(--deep2);padding:30px 28px 0;display:flex;flex-direction:column}.say .bubble{background:#fff;color:var(--ink);border-radius:18px 18px 18px 4px;padding:18px 20px;min-height:186px;display:flex;flex-direction:column;align-items:flex-start}.bubble h3{color:var(--vd)}.bubble p{line-height:1.85}.bubble a{margin-top:auto;padding-top:8px;color:var(--v);font-weight:700;border-bottom:1px solid currentColor;line-height:1.6}.say img{width:150px;margin:10px auto 14px 0;align-self:flex-end}
.jobs{margin-top:18px}.job{display:grid;grid-template-columns:180px 1fr;gap:4px 28px;padding:24px 22px;border-top:1px solid var(--line);scroll-margin-top:150px;transition:background .3s}.job.hit{background:var(--tint);border-radius:16px;border-color:transparent}.job time{color:var(--v);font-weight:650;font-size:16px;line-height:2.1}.job em{font-style:normal;color:var(--soft);display:block}.job li{padding-inline-start:20px;position:relative}.job ul{margin-top:6px}.job li:before{content:"";position:absolute;right:2px;top:.8em;width:8px;height:8px;border-radius:2px;background:#a583f3}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:16px;margin-top:22px}.cards.six{grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}.card{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:22px 26px;scroll-margin-top:150px;transition:background .3s,border-color .3s}.card.hit{background:var(--tint);border-color:#a583f3}.card small{color:var(--v);font-size:15px;font-weight:650}.card p{color:var(--soft)}.card p a{color:var(--vd);border-bottom:1px solid}
.two{display:grid;grid-template-columns:1.2fr 1fr;gap:56px}.two dl{margin-top:14px}.two dt{color:var(--v);font-weight:650;font-size:16px}.two dd{margin-bottom:14px;font-weight:600}.lang{display:flex;justify-content:space-between;gap:20px;padding-block:10px;border-bottom:1px solid var(--line);font-weight:600}.lang span{color:var(--soft);font-weight:400}.lang:first-of-type{margin-top:10px}
.next{display:flex;align-items:center;justify-content:space-between;gap:20px;padding-block:34px}
@media(prefers-reduced-motion:no-preference){.say img,.end img{animation:bob 4s ease-in-out infinite}@keyframes bob{50%{transform:translateY(-6px)}}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important}}
@media(max-width:900px){.sec{padding-block:60px}.pair,.two{grid-template-columns:1fr}.two{gap:44px}.path{grid-template-columns:1fr;border-top:0;border-right:3px solid var(--v);margin-right:8px}.path li{padding:0 26px 28px 0}.path li:before{top:8px;right:-10px}.kit{grid-template-columns:1fr}.groups{grid-template-columns:1fr}.say{position:sticky;bottom:0;display:grid;grid-template-columns:1fr 84px;gap:14px;align-items:end;padding:14px 16px;border-top:1px solid var(--edge)}.say .bubble{min-height:0;padding:12px 16px;font-size:15px}.bubble h3{font-size:17px}.say img{width:84px;margin:0}.cv .sec{padding-block:56px 0}}
@media(max-width:600px){body{font-size:16px}.sub .w{width:100%;padding-inline:10px;gap:0;justify-content:space-between}.sub a{padding:10px 8px;font-size:14px}.bar nav a:not(.logo){padding:6px 10px;font-size:14px}.bar .logo img{height:26px}.hero{min-height:0}.stage{min-height:340px;flex:none;height:92vw;max-height:420px}.tag{font-size:15px;padding:2px 12px}.pair article{padding:26px 22px}.end{grid-template-columns:84px 1fr;gap:18px}.end .btn{grid-column:1/-1}.top{grid-template-columns:1fr;gap:0}.top>div:first-child{padding-block:16px 4px}.face3d{width:250px;justify-self:center}.groups{padding:22px 16px 26px}.groups .slots{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.slot{width:auto;min-height:88px;font-size:12.5px;padding-top:12px}.slot svg{width:27px;height:27px}.job{grid-template-columns:1fr;padding:20px 12px}.kit{overflow:clip}}
@media print{@page{size:A4;margin:11mm}*{-webkit-print-color-adjust:exact;print-color-adjust:exact}body{background:#fff;font-size:9.5pt;line-height:1.5}.bar,.sub,footer,.say,.next,.noprint,canvas{display:none!important}.w{width:100%}.dark,.kit{background:none;color:var(--ink)}.live>img{display:block!important}.top{grid-template-columns:1fr 92px;padding:0 0 8px;border-bottom:2px solid var(--v)}.top>div:first-child{padding:0}.top p,.top strong{color:var(--ink);font-size:10.5pt;margin:0}.links{margin:2px 0 0}.links a{border:0;padding:0}.face3d{width:92px}h1{font-size:21pt}h2{font-size:13.5pt}h3{font-size:11pt}.cv .sec,.cv .sec:last-of-type{padding-block:12px 0}.kit{display:block;border-radius:0;margin-top:2px}.groups{padding:0;gap:3px;grid-template-columns:1fr}.groups .slots{display:flex}.groups>div{display:flex;gap:10px;align-items:baseline}.groups h3{color:var(--soft);font-size:9.5pt;width:96px;flex:none;margin:0}.slots{gap:2px 14px}.slot,button.slot[aria-pressed=true]{all:unset;font-weight:600}.slot svg{display:none}.jobs{margin-top:2px}.job,.job.hit{background:none;border-radius:0;border-top:1px solid var(--line);grid-template-columns:120px 1fr;padding:5px 0;break-inside:avoid}.job time{font-size:9.5pt}.job ul{margin:0}.cards{grid-template-columns:1fr 1fr;gap:6px;margin-top:4px}.cards.six{grid-template-columns:1fr 1fr 1fr;gap:6px;margin-top:4px}.card,.card.hit{padding:5px 12px;border-radius:8px;background:none;border-color:var(--line);break-inside:avoid}.card small{font-size:9pt}.two{grid-template-columns:1.2fr 1fr;gap:26px}.two dl{margin-top:2px}.two dt{font-size:9.5pt}.two dd{margin:0 0 2px}.lang,.lang:first-of-type{padding:0;margin:0;border:0}.job h3,.job em{display:inline}.job em{margin-inline-start:10px}#more .cards{gap:6px}#more .card{border:0;padding:0;display:flex;gap:10px;align-items:baseline}#more .card small{order:3}}
"""

JS = """
{const kit=document.querySelector('.kit')
if(kit){const say=JSON.parse(document.getElementById('say').textContent),b=kit.querySelector('.bubble'),h=b.querySelector('h3'),p=b.querySelector('p'),a=b.querySelector('a')
const pick=(s,mark)=>{const k=s.dataset.k;for(const o of kit.querySelectorAll('.slot'))o.setAttribute('aria-pressed',o===s)
h.textContent=s.textContent.trim();h.dir=s.dir;p.textContent=say[k]
const hits=[...document.querySelectorAll('[data-for]')].filter(e=>e.dataset.for.split(' ').includes(k))
document.querySelectorAll('.hit').forEach(e=>e.classList.remove('hit'));if(mark)hits.forEach(e=>e.classList.add('hit'))
a.hidden=!hits.length;if(hits.length)a.href='#'+hits[0].id}
kit.addEventListener('click',e=>{const s=e.target.closest('.slot');if(s)pick(s,true)});pick(kit.querySelector('.slot'),false)
a.addEventListener('click',()=>pick(kit.querySelector('[aria-pressed=true]'),true))
const links=[...document.querySelectorAll('.sub a')],io=new IntersectionObserver(es=>{for(const e of es)if(e.isIntersecting)links.forEach(l=>l.classList.toggle('on',l.hash==='#'+e.target.id))},{rootMargin:'-30% 0px -60% 0px'})
document.querySelectorAll('.cv .sec').forEach(s=>io.observe(s))}}
"""
EN = re.compile(r"^[A-Za-z]")


def page(file: str, title: str, desc: str, body: str) -> None:
    nav = "".join(
        f'<a href="{h}"{" aria-current=page" if h == file else ""}>{t}</a>'
        for h, t in (("index.html", "ما"), ("ali.html", "علی"), ("mehrshad.html", "مهرشاد"))
    )
    (OUT / file).write_text(f"""<!doctype html>
<html lang="fa" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><meta name="theme-color" content="#160e2b"><link rel="icon" href="a/relay-tile-192.png"><link rel="stylesheet" href="style.css"></head>
<body><header class="bar"><nav class="w" aria-label="صفحه‌ها"><a class="logo" href="index.html"><img src="a/relay-symbol-white.svg" width="46" height="30" alt="جواب، صفحه‌ی اول"></a>{nav}</nav></header>
{body}
<footer class="dark"><div class="w"><span>علی حسنی رنجبر و مهرشاد ارشد</span><a href="https://javab.app" dir="ltr">javab.app</a></div></footer><script src="site.js"></script><script src="people.js"></script></body></html>
""", encoding="utf-8")


def slot(key: str, name: str, ico: str, button: bool = False) -> str:
    d = ' dir="ltr"' if EN.match(name) else ' dir="rtl"'
    if button:
        return f'<button type="button" class="slot" data-k="{key}" aria-pressed="false"{d}>{icon(ico)}{name}</button>'
    return f'<li class="slot"{d}>{icon(ico)}{name}</li>'


def chips(*items) -> str:
    return '<ul class="chips">' + "".join(f"<li>{icon(i)}{n}</li>" for i, n in items) + "</ul>"


ids = iter(range(1, 999))


def job(when, title, org, *points, uses="") -> str:
    pts = f"<ul>{''.join(f'<li>{p}</li>' for p in points)}</ul>" if points else ""
    return f'<div class="job" id="w{next(ids)}" data-for="{uses}"><time>{when}</time><div><h3>{title}</h3><em>{org}</em>{pts}</div></div>'


def card(kind, title, text, uses="") -> str:
    return f'<article class="card" id="w{next(ids)}" data-for="{uses}"><small>{kind}</small><h3>{title}</h3><p>{text}</p></article>'


def repo(name, user="mehrshot") -> str:
    return f'<a href="https://github.com/{user}/{name}">GitHub</a>'


def cv(file, who, name, role, about, links, groups, work, extras, edu, other, desc):
    links = "".join(f'<a href="{h}" dir="ltr">{t}</a>' for h, t in links)
    kit = "".join(f'<div><h3>{g}</h3><div class="slots">{"".join(slot(k, n, i, True) for k, n, i, _ in items)}</div></div>' for g, items in groups)
    say = json.dumps({k: t for _, items in groups for k, _, _, t in items}, ensure_ascii=False)
    page(file, f"{name}، {role}", desc, f"""<div class="dark"><div class="w top"><div><h1>{name}</h1><strong>{role}</strong><p>{about}</p><div class="links">{links}</div><div class="acts noprint"><button class="btn" onclick="print()">ذخیره‌ی رزومه (PDF)</button><a class="btn line" href="#skills">مهارت‌ها</a></div></div>
<div class="face3d" data-scene="{who}"><img src="a/{who}-3d.png" width="900" height="1000" alt="{name} به شکل شخصیت ماینکرفت"></div></div></div>
<nav class="sub" aria-label="بخش‌های رزومه"><div class="w"><a href="#skills" class="on">مهارت‌ها</a><a href="#work">سابقه</a>{"".join(f'<a href="#{i}">{short}</a>' for i, short, _, _, _ in extras)}<a href="#edu">تحصیلات</a></div></nav>
<main class="w cv"><section class="sec" id="skills"><h2>مهارت‌ها</h2><p class="lead noprint">روی هر مهارت بزنید تا جواب بگوید کجا به کار رفته است.</p>
<div class="kit"><div class="groups">{kit}</div><div class="say"><div class="bubble" aria-live="polite"><h3></h3><p></p><a href="#work">دیدن در رزومه</a></div><img src="a/javab-assistant-384.webp" width="384" height="384" alt=""></div></div><script type="application/json" id="say">{say}</script></section>
<section class="sec" id="work"><h2>سابقه‌ی کار</h2><div class="jobs">{work}</div></section>
{"".join(f'<section class="sec{" noprint" if not paper else ""}" id="{i}"><h2>{t}</h2><div class="cards{" six" if c.count("<article") == 6 else ""}">{c}</div></section>' for i, _, t, c, paper in extras)}
<section class="sec" id="edu">{edu}</section></main>
<div class="dark next-wrap noprint"><div class="w next"><h2>{other[1]}</h2><a class="btn" href="{other[0]}">دیدن رزومه</a></div></div>""")


JAVAB_SKILLS = [("فناوری‌های جواب", [
    ("py", "Python", "python", "هسته‌ی جواب با Python نوشته شده است."),
    ("fa", "FastAPI", "fastapi", "بخش‌های جواب از راه FastAPI با هم حرف می‌زنند."),
    ("pg", "PostgreSQL", "postgresql", "دفتر حساب، انبار و سفارش‌های جواب در آن نگه‌داری می‌شود."),
    ("docker", "Docker", "docker", "جواب روی سرور با Docker اجرا و با یک دستور به‌روز می‌شود."),
    ("react", "React", "react", "{react}"),
    ("ts", "TypeScript", "typescript", "زبان پنل و سایت جواب."),
    ("tw", "Tailwind", "tailwindcss", "ظاهر پنل و سایت جواب با آن نوشته شده است."),
    ("git", "Git", "git", "کد جواب روی Git نگه‌داری می‌شود."),
]), ("محصول و طراحی", [
    ("product", "طراحی محصول", "product", "از ایده‌ی یک قابلیت جواب تا شکل نهایی آن."),
    ("brand", "برندسازی", "brand", "{brand}"),
    ("char", "لوگو و شخصیت", "character", "نشان جواب، شخصیت هر کارمند و حرکت آن‌ها."),
    ("seo", "سئو", "seo", "سئوی فارسی سایت، راهنماها و نقشه‌ی سایت جواب."),
])]


def javab_skills(react="پنل کاربران و سایت جواب با React ساخته شده است.", brand="نام، ظاهر و لحن جواب."):
    return [(g, [(k, n, i, t.format(react=react, brand=brand)) for k, n, i, t in items]) for g, items in JAVAB_SKILLS]


def javab_job():
    return job("شهریور ۱۴۰۵ تا امروز", "هم‌بنیان‌گذار", "جواب، تیم هوش مصنوعی کسب‌وکارهای کوچک", "محصولی با هفت کارمند هوش مصنوعی، از گفتگو با مشتری تا حسابداری و فروشگاه اینترنتی", uses="py fa pg docker react ts tw git product brand char seo")


def javab_cards():
    return ("javab", "جواب", "محصول جواب", card("محصول", "پنل و حسابداری", "دفتر حساب، انبار، فاکتور و قسط، حقوق کارکنان، سفارش و کد تخفیف", "react ts tw pg product")
        + card("گفتگو", "کانال‌های مشتری", "تلگرام، بله، واتس‌اپ و سایت، و سپردن گفتگو به صاحب کسب‌وکار وقتی جواب معلوم نیست", "py fa")
        + card("اتصال", "فروشگاه‌ها و پرداخت", "ووکامرس، باسلام، دیجی‌کالا و ترب، همراه درگاه پرداخت و کیف پول", "py fa pg")
        + card("زیرساخت", "سرور و به‌روزرسانی", "به‌روزرسانی با یک دستور، همراه پشتیبان‌گیری و بررسی سلامت", "docker git")
        + card("طراحی", "برند و شخصیت‌ها", "نشان جواب، شخصیت هر کارمند و حرکت آن‌ها", "char brand")
        + card("جستجو", "دیده‌شدن در گوگل", "سئوی فارسی سایت، راهنماها و نقشه‌ی سایت", "seo"))


page("index.html", "علی و مهرشاد، هم‌بنیان‌گذاران جواب", "علی حسنی رنجبر و مهرشاد ارشد، هم‌بنیان‌گذاران جواب، تیم هوش مصنوعی کسب‌وکارهای کوچک. معرفی، مهارت‌ها و رزومه‌ی هر دو.", f"""<div class="dark hero"><div class="w"><h1>علی و مهرشاد، هم‌بنیان‌گذاران جواب</h1>
<p>جواب یک تیم هوش مصنوعی برای کسب‌وکارهای کوچک ایرانی است. به مشتری جواب می‌دهد، نوبت و سفارش می‌گیرد و حساب‌وکتاب را نگه می‌دارد.</p>
<div class="acts"><a class="btn" href="ali.html">رزومه‌ی علی</a><a class="btn" href="mehrshad.html">رزومه‌ی مهرشاد</a></div></div>
<div class="stage" data-scene="both"><picture><source media="(max-width:900px)" srcset="a/both-m.png"><img src="a/both.png" width="1600" height="640" alt="علی و مهرشاد به شکل شخصیت‌های ماینکرفت، دو طرف نشان جواب که از بلوک ساخته شده"></picture><a class="tag" data-tag="0" href="ali.html">علی</a><a class="tag" data-tag="1" href="mehrshad.html">مهرشاد</a></div></div>
<main><section class="w sec"><h2>هم‌بنیان‌گذاران</h2><div class="pair">
<article><h3>علی حسنی رنجبر</h3><b>هم‌بنیان‌گذار جواب، برنامه‌نویس فول‌استک</b><p>دانشجوی علوم کامپیوتر دانشگاه صنعتی امیرکبیر، با تجربه‌ی ساخت وب‌سایت و برنامه‌ی موبایل.</p>{chips(("react", "React"), ("javascript", "JavaScript"), ("nodedotjs", "Node.js"), ("react", "React Native"))}<a class="btn" href="ali.html">رزومه‌ی علی</a></article>
<article><h3>مهرشاد ارشد</h3><b>هم‌بنیان‌گذار جواب، برنامه‌نویس</b><p>دانشجوی مهندسی برق دانشگاه صنعتی شریف، با تجربه‌ی برنامه‌نویسی، طراحی مدار و پردازش سیگنال.</p>{chips(("python", "Python"), ("cplusplus", "C++"), ("matlab", "MATLAB"), ("fastapi", "FastAPI"))}<a class="btn" href="mehrshad.html">رزومه‌ی مهرشاد</a></article></div></section>
<section class="w sec"><h2>از یک ایده تا هفت کارمند</h2><p class="lead">جواب امروز هفت کارمند هوش مصنوعی دارد: ادمین، منشی، حسابدار، انباردار، اپراتور تلفنی، دستیار سایت و بازاریاب.</p>
<ol class="path"><li><b>شهریور و مهر ۱۴۰۵</b><h3>شروع</h3><p>جواب‌دادن به مشتری در تلگرام و بله</p></li><li><b>آبان</b><h3>منشی و حسابدار</h3><p>نوبت‌دهی، ثبت فروش، هزینه و چک</p></li><li><b>آذر</b><h3>روی سرور</h3><p>انتشار جواب و اتصال به فروشگاه‌های اینترنتی</p></li><li><b>دی</b><h3>هفت کارمند</h3><p>تیم کامل روی سایت، و شروع جذب مشتری</p></li></ol></section></main>
<section class="dark"><div class="w end"><img src="a/javab-assistant-384.webp" width="384" height="384" alt=""><div><h2>جواب را از نزدیک ببینید</h2><p>محصول روی javab.app فعال است.</p></div><a class="btn" href="https://javab.app">رفتن به سایت جواب</a></div></section>""")

ALI = "notaliranjbar"
cv("ali.html", "ali", "علی حسنی رنجبر", "هم‌بنیان‌گذار جواب و برنامه‌نویس فول‌استک",
   "دانشجوی علوم کامپیوتر دانشگاه صنعتی امیرکبیر، با تجربه‌ی ساخت وب‌سایت و برنامه‌ی موبایل.",
   [("mailto:ialihranjbar@gmail.com", "ialihranjbar@gmail.com"), ("https://www.linkedin.com/in/ali-hassani-ranjbar-54a21b337", "LinkedIn"), ("https://github.com/notaliranjbar", "GitHub")],
   javab_skills("پنل و سایت جواب و سایت مجله‌ی حلقه با React ساخته شده‌اند.", "نام، ظاهر و لحن جواب، و سایت برند پیستل.") + [("مهارت‌های دیگر", [
       ("js", "JavaScript", "javascript", "زبان اصلی کارهای وب، از جمله سایت مجله‌ی حلقه و فروشگاه نمونه."),
       ("rn", "React Native", "react", "برنامه‌ی موبایل NearMe را با آن ساخته است."),
       ("node", "Node.js", "nodedotjs", "برای ساخت برنامه‌ی سمت سرور و API."),
       ("ex", "Express.js", "express", "برای ساخت API کنار Node.js."),
       ("mongo", "MongoDB", "mongodb", "برای نگه‌داری داده در برنامه‌های وب."),
       ("cs", "C# / .NET", "dotnet", "در برنامه‌ی حسابداری سازگار با آن خطاها را پیدا و رفع کرده است."),
       ("java", "Java", "openjdk", "دو پروژه‌ی دانشگاه را با آن نوشته و دستیار آموزشی برنامه‌نویسی پیشرفته بوده است."),
       ("figma", "Figma", "figma", "برای کشیدن طرح اولیه‌ی صفحه‌ها."),
   ])],
   javab_job()
   + job("از ۱۴۰۴", "توسعه‌دهنده‌ی وب و صفحه‌آرا", "مجله‌ی حلقه، دانشگاه امیرکبیر", "ساخت سایت مدیریت و ارسال مطالب علمی با React", uses="react js")
   + job("هم‌زمان با تحصیل", "دستیار آموزشی", "دانشگاه صنعتی امیرکبیر", "برنامه‌نویسی پیشرفته، با استاد قطاری", "آنالیز ریاضی، با استاد شمسی", uses="java")
   + job("۱۴۰۳ تا ۱۴۰۴", "معلم خصوصی فیزیک", "دبیرستان نمونه دولتی جلال آل احمد")
   + job("۱۴۰۲ تا ۱۴۰۳", "عضو تیم برنامه‌نویسی", "سازگار، برنامه‌ی حسابداری", 'پیداکردن و رفع خطاهای برنامه‌ی ویندوزی با <bdi dir="ltr">.NET</bdi>', uses="cs"),
   [(*javab_cards(), False), ("extra", "پروژه‌ها", "پروژه‌ها",
   card("React Native", "NearMe", f"برنامه‌ی موبایل برای پیداکردن جاهای نزدیک روی نقشه. {repo('NearMe-application', ALI)}", "rn js")
   + card("React", "فروشگاه اینترنتی", f"نمونه‌ی یک فروشگاه شبیه دیجی‌کالا، با دسته‌بندی، سبد خرید و سفارش. {repo('Alikala-shop', ALI)}", "react js")
   + card("React", "صرافی ارز دیجیتال", f"نمونه‌ی یک صرافی، با قیمت لحظه‌ای و خرید و فروش آزمایشی. {repo('ALITEX-exchange', ALI)}", "react js")
   + card("وب‌سایت", "پیستل", "طراحی و ساخت سایت برند", "brand")
   + card("Java، پروژه‌ی دانشگاه", "پخش آنلاین موسیقی", f"نمونه‌ای شبیه Spotify، با کاربر عادی و ویژه و لیست پخش. {repo('AUT-spotify-project', ALI)}", "java")
   + card("Java، پروژه‌ی دانشگاه", "پایگاه داده‌ی کوچک", f"ذخیره و بررسی درستی داده، بدون کتابخانه‌ی آماده. {repo('AUT-norooz-project', ALI)}", "java"), True),
   ("more", "فعالیت‌ها", "فعالیت‌ها",
   card("دارای گواهی", "اکو", "دستیار اجرایی دبیر جوانان") + card("دارای گواهی", "انجمن صلح غرب آسیا", "عضو"), True)],
   """<div class="two"><div><h2>تحصیلات و افتخارات</h2><dl><dt>از ۱۴۰۲</dt><dd>کارشناسی علوم کامپیوتر، دانشگاه صنعتی امیرکبیر</dd><dt>۱۳۹۹ تا ۱۴۰۲</dt><dd>دیپلم ریاضی فیزیک، علامه حلی ۳</dd><dt>کنکور ریاضی</dt><dd>رتبه‌ی ۸۹۲ کشوری</dd></dl></div>
<div><h2>زبان‌ها</h2><p class="lang">فارسی<span>زبان مادری</span></p><p class="lang">انگلیسی<span>روان</span></p><p class="lang">آلمانی<span>روان</span></p><p class="lang">عربی<span>روان</span></p><p class="lang">چینی<span>B1</span></p></div></div>""",
   ("mehrshad.html", "مهرشاد ارشد، هم‌بنیان‌گذار جواب"), "رزومه‌ی علی حسنی رنجبر، هم‌بنیان‌گذار جواب و برنامه‌نویس فول‌استک.")

cv("mehrshad.html", "mehrshad", "مهرشاد ارشد", "هم‌بنیان‌گذار جواب و برنامه‌نویس",
   "دانشجوی مهندسی برق دانشگاه صنعتی شریف، با تجربه‌ی برنامه‌نویسی، طراحی مدار و پردازش سیگنال.",
   [("mailto:mehr8493@gmail.com", "mehr8493@gmail.com"), ("https://www.linkedin.com/in/mehrshadarshad", "LinkedIn"), ("https://github.com/mehrshot", "GitHub")],
   javab_skills() + [("مهارت‌های دیگر", [
       ("cpp", "C++", "cplusplus", "شبیه‌ساز مدار MorghSpicy با آن نوشته شده است."),
       ("matlab", "MATLAB", "matlab", "برای جداکردن صدای آژیر از گفتار از آن استفاده کرده است."),
       ("lt", "LTspice", "ltspice", "تقویت‌کننده‌ی صدا و فیلترهایش را با آن شبیه‌سازی کرده است."),
       ("sim", "Simulink", "blocks", "در پروژه‌ی طراحی فیلتر از آن استفاده کرده است."),
       ("circuit", "طراحی مدار", "circuit", "از تقویت‌کننده‌ی صدا تا تدریس‌یاری مدار و الکترونیک در شریف."),
       ("signal", "پردازش سیگنال", "signal", "در آزمایشگاه دکتر آرش امینی در همین زمینه آموزش می‌بیند."),
   ])],
   javab_job()
   + job("از شهریور ۱۴۰۵", "کارآموز پژوهشی", "آزمایشگاه دکتر آرش امینی، دانشگاه صنعتی شریف", "یادگیری بهینه‌سازی محدب، یادگیری ماشین و یادگیری عمیق برای پژوهش در پردازش سیگنال و هوش مصنوعی", uses="signal")
   + job("از شهریور ۱۴۰۵", "دستیار آموزشی آزمایشگاه الکترونیک ۱", "دانشگاه صنعتی شریف، دکتر رجائیان", "راهنمایی گروه‌ها در عیب‌یابی مدار و کار با دستگاه‌ها، و تصحیح گزارش‌ها", uses="circuit")
   + job("بهمن ۱۴۰۴ تا خرداد ۱۴۰۵", "دستیار آموزشی مدار ۱ و آزمایشگاه", "دانشگاه صنعتی شریف، دکتر فاطمی‌زاده و دکتر رجائیان", "طراحی یک آزمایش مجازی برای آموزش کار با دستگاه‌ها در دوره‌ی آنلاین", uses="circuit"),
   [(*javab_cards(), False), ("extra", "پروژه‌ها", "پروژه‌ها",
   card("<bdi dir=\"ltr\">C++</bdi>، گروه سه‌نفره، بهار ۱۴۰۴", "MorghSpicy", f"شبیه‌ساز مدار شبیه LTspice، با تحلیل DC، AC و گذرا. {repo('MorghSpicy')}", "cpp circuit git")
   + card("LTspice، بهار ۱۴۰۵", "تقویت‌کننده‌ی صدا", f"طراحی کامل با ترانزیستور، با اعوجاج ۰٫۰۰۷۴ درصد در شبیه‌سازی. {repo('Discrete-Audio-Amplifier')}", "lt circuit")
   + card("LTspice و Simulink، دونفره، پاییز ۱۴۰۴", "طراحی فیلتر فعال", f"فیلتر ۲۰ کیلوهرتز با خطای کمتر از ۳ درصد در شبیه‌سازی. {repo('Analog-Filter-Design-and-ANC')}", "lt sim circuit")
   + card("MATLAB، بهار ۱۴۰۵", "کم‌کردن صدای آژیر", f"پیداکردن بازه‌ی صدای آژیر و کم‌کردن آن، طوری که گفتار قابل فهم بماند. {repo('voice-siren-separation-fft')}", "matlab signal"), True)],
   """<div class="two"><div><h2>تحصیلات و افتخارات</h2><dl><dt>۱۴۰۳ تا ۱۴۰۷ (پیش‌بینی)</dt><dd>کارشناسی مهندسی برق، دانشگاه صنعتی شریف</dd><dt>معدل</dt><dd>۱۷٫۵۰ از ۲۰، و ۱۸٫۸۱ در درس‌های برق</dd><dt>کنکور ۱۴۰۳</dt><dd>رتبه‌ی ۲۹۵ کشوری ریاضی و فیزیک</dd></dl></div>
<div><h2>زبان‌ها</h2><p class="lang">فارسی<span>زبان مادری</span></p><p class="lang">انگلیسی<span>روان</span></p></div></div>""",
   ("ali.html", "علی حسنی رنجبر، هم‌بنیان‌گذار جواب"), "رزومه‌ی مهرشاد ارشد، هم‌بنیان‌گذار جواب و برنامه‌نویس.")
(OUT / "style.css").write_text(CSS, encoding="utf-8")
(OUT / "site.js").write_text(JS, encoding="utf-8")
