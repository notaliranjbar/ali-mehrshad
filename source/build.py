"""Builds the founders' site (three static pages) into the repository root. Run: python source/build.py
Texts and pages are here; the look is site.css and the behaviour is site.js, beside this file. Both are written
into the pages themselves, so the first view needs one request.
The 3D parts come from model/ (shot.sh bundles them and draws the still pictures)."""
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE.parent
ICONS = HERE / "model/node_modules/simple-icons/icons"
CSS = re.sub(r"\s*\n\s*", "\n", (HERE / "site.css").read_text(encoding="utf-8"))
JS = "{\n" + re.sub(r"\n\s*(//[^\n]*)?(?=\n)", "", (HERE / "site.js").read_text(encoding="utf-8")) + "}\n"
OWN = {  # small line icons, for things that have no brand of their own
    "sql": '<path d="M4 6c0-1.7 3.6-3 8-3s8 1.3 8 3-3.6 3-8 3-8-1.3-8-3Zm0 0v12c0 1.7 3.6 3 8 3s8-1.3 8-3V6M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
    "product": '<path d="m12 3 8 4.5v9L12 21l-8-4.5v-9L12 3Zm0 9 8-4.5M12 12v9m0-9L4 7.5"/>',
    "brand": '<path d="M4 4h8l8 8-8 8-8-8V4Zm4.5 4.5h.01"/>',
    "character": '<path d="M5 5h14v14H5V5Zm4 5v2m6-2v2m-6 4h6"/>',
    "seo": '<path d="M10.5 17a6.5 6.5 0 1 0 0-13 6.5 6.5 0 0 0 0 13Zm5-1.5L21 21"/>',
    "matlab": '<path d="M3 18c3 0 4-12 7-12s3 9 5.5 9S19 11 21 11M3 21h18"/>',
    "blocks": '<path d="M3 8h6v8H3V8Zm12 0h6v8h-6V8ZM9 12h6"/>',
    "circuit": '<path d="M2 12h4l1.5-4 3 8 3-8 3 8 1.5-4h4"/>',
    "signal": '<path d="M4 10v4m4-8v12m4-15v18m4-14v10m4-7v4"/>',
    "ledger": '<path d="M6 3h12v18H6V3Zm3 5h6m-6 4h6m-6 4h3"/>',
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a1.5 1.5 0 0 1-1.5 1.5C10.5 20 4 13.5 3.5 5.5A1.5 1.5 0 0 1 5 4Z"/>',
    "spark": '<path d="M12 3c.6 5 3.5 8.4 9 9-5.5.6-8.4 4-9 9-.6-5-3.5-8.4-9-9 5.5-.6 8.4-4 9-9Z"/>',
    "mail": '<path d="M3 5h18v14H3V5Zm0 1 9 7 9-7"/>',
    "go": '<path d="M19 12H5m6-6-6 6 6 6"/>',
    "x": '<path d="m6 6 12 12M18 6 6 18"/>',
    "out": '<path d="M8 16 17 7M9 7h8v8"/>',
    "ok": '<path d="m5 12.5 4.500 4.500L19 7.500"/>',
    "play": '<path fill="currentColor" d="M8 5v14l11-7L8 5Z"/>',
    "chat": '<path d="M4 5h16v11H11l-4 4v-4H4V5Zm4 4h8m-8 3h5"/>',
    "cart": '<path d="M3 4h2.500l2.200 11h10.500L20 7.500H6.200M9 20h.01M17 20h.01"/>',
    "pen": '<path d="m4 20 1-4.500L16.500 4 20 7.500 8.500 19 4 20Zm10-13.500 3.500 3.500"/>',
    "hand": '<path d="M4 12h11m-4-4 4 4-4 4M19 5v14"/>',
    "cal": '<path d="M4 6h16v14H4V6Zm0 5h16M8 3v5m8-5v5"/>',
    "card": '<path d="M3 6h18v12H3V6Zm0 4h18M6.500 14.500h4"/>',
    "bell": '<path d="M6 16V11a6 6 0 0 1 12 0v5l1.500 2h-15L6 16Zm4 4.500h4"/>',
    "move": '<path d="M4 8h13l-3-3m6 11H7l3 3"/>',
    "sun": '<path d="M12 8a4 4 0 1 1 0 8 4 4 0 0 1 0-8Zm0-5v1.500m0 15V21m9-9h-1.500m-15 0H3m15.400-6.400-1.100 1.100M6.700 17.300l-1.100 1.100m12.800 0-1.100-1.100M6.700 6.700 5.600 5.600"/>',
    "tag2": '<path d="M12 3h9v9l-9 9-9-9 9-9Zm4.500 4.500h.01"/>',
    "clock": '<path d="M12 3a9 9 0 1 1 0 18 9 9 0 0 1 0-18Zm0 4.500V12l3 2"/>',
    "note": '<path d="M5 4h14v12l-4 4H5V4Zm4 5h6m-6 4h3m3 7v-4h4"/>',
    "bill": '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2V3Zm3 5h6m-6 4h6"/>',
    "chart": '<path d="M4 20V4m0 16h16M8 16v-4m4 4V8m4 8v-6"/>',
    "box": '<path d="m12 3 8 4.500v9L12 21l-8-4.500v-9L12 3Zm0 9 8-4.500M12 12v9m0-9L4 7.500"/>',
    "send": '<path d="M21 3 3 10.500l6.500 3L13 20l8-17Zm0 0L9.500 13.500"/>',
    "stop": '<path d="M12 3a9 9 0 1 1 0 18 9 9 0 0 1 0-18ZM6 6l12 12"/>',
    "mic": '<path d="M9 5a3 3 0 0 1 6 0v6a3 3 0 0 1-6 0V5Zm-4 6a7 7 0 0 0 14 0m-7 7v3"/>',
    "bag": '<path d="M5 8h14l1 13H4L5 8Zm4 3V7a3 3 0 0 1 6 0v4"/>',
    "coin": '<path d="M4 15 9 9l4 4 7-8m0 0h-5m5 0v5M4 20h16"/>',
}
LINKEDIN = "M4.980 3a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5ZM2.9 9.6h4.150V21H2.9V9.6Zm6.750 0h3.980v1.560h.06c.55-1.050 1.910-2.150 3.930-2.150 4.2 0 4.980 2.760 4.980 6.360V21h-4.150v-4.990c0-1.190-.02-2.720-1.660-2.720-1.660 0-1.910 1.3-1.910 2.630V21H9.650V9.6Z"


def icon(name: str, cls="") -> str:
    if name == "linkedin":
        return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{LINKEDIN}"/></svg>'
    if name in OWN:
        return f'<svg class="own {cls}" viewBox="0 0 24 24" aria-hidden="true">{OWN[name]}</svg>'
    d = re.search(r'<path d="([^"]+)"', (ICONS / f"{name}.svg").read_text(encoding="utf-8"))[1]
    return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>'


def pixels(rows: str, **ink) -> str:
    """A small picture made of blocks: one letter for each block, a dot for none."""
    rows = rows.split()
    p = "".join(f'<path fill="{ink[c]}" d="M{x} {y}h1v1h-1z"/>' for y, r in enumerate(rows) for x, c in enumerate(r) if c != ".")
    return f'<svg viewBox="0 0 {len(rows[0])} {len(rows)}" aria-hidden="true">{p}</svg>'


ARROW = pixels("...L....... ..LL....... .LLLLLLLLLL LLLLLLLLLLL .LLLLLLLLLL ..LL....... ...L.......", L="currentColor")
EN = re.compile(r"^[A-Za-z.]")
# A new address for a changed 3D script, so nobody gets the old one from their cache.
JS = JS.replace("__PEOPLE__", hashlib.sha1((OUT / "people.js").read_bytes()).hexdigest()[:8])
GO = icon("go", "go")


def bdi(x: str) -> str:
    return f'<bdi dir="ltr">{x}</bdi>' if EN.match(x) else x


def page(file: str, title: str, desc: str, body: str) -> None:
    pages = (
        ("index.html", "ما", '<img class="sy" src="a/relay-symbol-white.svg" width="26" height="26" alt="">'),
        ("ali.html", "علی", '<img class="px" src="a/face-ali.svg" width="26" height="26" alt="">'),
        ("mehrshad.html", "مهرشاد", '<img class="px" src="a/face-mehrshad.svg" width="26" height="26" alt="">'),
    )
    nav = "".join(f'<a href="{h.replace("index.html", "./")}"{" aria-current=page" if h == file else ""}>{i}{t}</a>' for h, t, i in pages)
    (OUT / file).write_text(f"""<!doctype html>
<html lang="fa" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title><meta name="description" content="{desc}"><meta name="theme-color" content="#150d29"><link rel="icon" href="a/relay-tile-192.png"><link rel="preload" as="font" type="font/woff2" href="a/vazirmatn-arabic-wght-normal.woff2" crossorigin>
<style>{CSS}</style></head>
<body><header class="bar dark"><div class="w"><a class="logo" href="./"><img src="a/relay-symbol-white.svg" width="46" height="30" alt="جواب، صفحه‌ی اول"></a><nav class="dock" aria-label="صفحه‌ها">{nav}</nav></div></header>
<div class="pg" data-page="{file}" data-title="{title}">{body}</div>
<script>{JS}</script></body></html>
""", encoding="utf-8")


def repo(name, user="mehrshot") -> str:
    return f"https://github.com/{user}/{name}"


def contact(who, mail=True) -> str:
    m, i, g = LINKS[who]
    e = f'<a class="ib night" href="mailto:{m}" aria-label="ایمیل">{icon("mail")}</a>' if mail else ""
    return f'<a class="ib in" href="{i}" aria-label="LinkedIn">{icon("linkedin")}</a><a class="ib night" href="{g}" aria-label="GitHub">{icon("github")}</a>{e}'


def photo(who, lazy="") -> str:
    w, h = {"ali": (304, 380), "mehrshad": (480, 600)}[who]
    return f'<div class="photo"><img src="a/{who}-photo.webp" width="{w}" height="{h}" alt="عکس {NAMES[who]}"{lazy or ' decoding="sync"'}></div>'


def says(*who) -> str:
    return "data-says='" + json.dumps([SAY[w] for w in who], ensure_ascii=False) + "'"


def cv_button(who, cls="", at="") -> str:
    return f'<a class="btn {cls}" href="{who}.html"{at}><img class="px" src="a/face-{who}.svg" width="28" height="28" alt="">رزومه‌ی {NAMES[who].split()[0]}{GO}</a>'


ALI = "notaliranjbar"
LAZY = ' loading="lazy"'
NAMES = {"ali": "علی حسنی رنجبر", "mehrshad": "مهرشاد ارشد"}
LINKS = {
    "ali": ("ialihranjbar@gmail.com", "https://www.linkedin.com/in/ali-hassani-ranjbar-54a21b337", "https://github.com/notaliranjbar"),
    "mehrshad": ("mehr8493@gmail.com", "https://www.linkedin.com/in/mehrshadarshad", "https://github.com/mehrshot"),
}
# What each founder says when their name or their character is tapped.
SAY = {
    "ali": "فارسی، انگلیسی، آلمانی، عربی و یه کم چینی بلدم. ولی بیشتر با JavaScript حرف می‌زنم.",
    "mehrshad": "خوره‌ی اتوماسیونم. هر کاری تکراری بشه، می‌سپرمش به هوش مصنوعی.",
}

# Only what Javab itself is built with, as it sits on the table: what people touch, the brain, the ground it stands on.
KIT = [
    ("Telegram", "telegram", "#4cb8ef", "مشتری توی همون تلگرام خودش سؤال می‌پرسه و سفارش می‌ده."),
    ("React و TypeScript", "react", "#61dafb", "پنلی که صاحب کسب‌وکار باهاش کار می‌کنه، و خود سایت."),
    ("Asterisk", "phone", "#ff9a4d", "خط تلفن رو به جواب وصل می‌کنه."),
    ("FastAPI", "fastapi", "#2fc4ae", "پنل، سایت و ربات‌ها از این راه با سرور حرف می‌زنن."),
    ("مدل زبانی", "spark", "#c9b6ff", "منظور آدم رو از پیام یا ویس می‌فهمه. حساب‌وکتاب رو کد انجام می‌ده، نه مدل."),
    ("Python", "python", "#ffd548", "مغز جواب با پایتونه؛ از فهمیدن پیام مشتری تا جمع و تفریق حساب‌ها."),
    ("PostgreSQL", "postgresql", "#7fa6ff", "فاکتورها، انبار، نوبت‌ها و گفت‌وگوها اینجا نگه‌داری می‌شن."),
    ("Redis", "redis", "#ff6b5e", "صف کارها؛ یادآوری‌ها و پیام‌ها از اینجا سر وقت راه می‌افتن."),
    ("Docker", "docker", "#4aa8ff", "کل جواب با یه دستور روی سرور بالا میاد و به‌روز می‌شه."),
]
HINT = "روی هر ایجنت بزنید تا کارهاش رو ببینید."


def team() -> str:
    return '<ul class="team">' + "".join(f'<li><button type="button" class="ag" data-a="{a[0]}" aria-haspopup="dialog"><img src="a/{a[0]}-192.webp" width="192" height="192" alt="" loading="lazy">{a[1]}</button></li>' for a in AGENTS) + "</ul>"


def javab() -> str:
    """Javab on one card: a crafting table (nine tools make one Javab) and the five agents it gives you."""
    slots = "".join(f'<button type="button" aria-pressed="false" aria-label="{n}" data-say="{x}" style="--n:{k};--k:{c}">{icon(i)}</button>' for k, (n, i, c, x) in enumerate(KIT))
    return f"""<section class="sec"><h2>جواب</h2><p class="lead">یه تیم هوش مصنوعی برای کسب‌وکارها. از شهریور ۱۴۰۵ دوتایی می‌سازیمش.</p>
<div class="table dark"><div><div class="craft"><div class="slots">{slots}</div><span class="arrow">{ARROW}{ARROW}</span><a class="out" href="https://javab.app"><span><img src="a/relay-symbol-white.svg" width="92" height="60" alt="جواب"></span><bdi dir="ltr">javab.app</bdi></a></div><p class="say" aria-live="polite"></p></div>
<div class="crew"><p class="hint">{HINT}</p>{team()}</div></div></section>"""


# The three projects that get a look inside. frame: silver, burgundy, black, glacier (phones) or web (a browser window).
def app(name, kind, text, tech, link, logo, shot, frame, tint, ink="#1b1430") -> dict:
    return dict(name=name, kind=kind, text=text, tech=tech, link=link, logo=logo, shot=shot, frame=frame, tint=tint, ink=ink)


def small(name, kind, text, link, pic) -> dict:
    return dict(name=name, kind=kind, text=text, link=link, pic=pic)


def projects(apps, rest) -> str:
    def mark(a):
        if a["logo"].startswith("a/"):
            return f'<img src="{a["logo"]}" width="192" height="192" alt="" loading="lazy">'
        return f'<span class="ic" style="--pc:{a["tint"]};--pk:{a["ink"]}">{icon(a["logo"])}</span>'

    def one(a):
        if a["frame"] == "web":
            view = f'<div class="win"><img src="a/{a["shot"]}.webp" width="1000" height="680" alt="بخشی از سایت {a["name"]}" loading="lazy"></div>'
        else:
            view = f'<div class="ph {a["frame"]}"><img src="a/{a["shot"]}.webp" width="603" height="1311" alt="بخشی از محیط {a["name"]} روی آیفون" loading="lazy"></div>'
        way = "باز کردن" if a["link"] and "t.me/" in a["link"] else '<bdi dir="ltr">GitHub</bdi>'
        b = f'<a class="btn sm pale" href="{a["link"]}">{way}</a>' if a["link"] else ""
        tech = "".join(f"<li>{bdi(t)}</li>" for t in a["tech"])
        return f'<article class="app"><div class="pan" style="--pc:{a["tint"]}">{view}</div><header>{mark(a)}<div><h3>{bdi(a["name"])}</h3><small>{a["kind"]}</small></div>{b}</header><p>{a["text"]}</p><ul class="tech">{tech}</ul></article>'

    def two(r):
        pic = f'<img src="a/{r["pic"]}.webp" alt="" loading="lazy">' if not r["pic"].startswith("<") else r["pic"]
        inner = f'<div class="im">{pic}</div><h3>{bdi(r["name"])}{icon("out") if r["link"] else ""}</h3><small>{r["kind"]}</small><p>{r["text"]}</p>'
        return f'<a class="r" href="{r["link"]}">{inner}</a>' if r["link"] else f'<div class="r">{inner}</div>'

    pick = "".join(f'<button type="button" aria-pressed="false" aria-label="{a["name"]}">{mark(a)}</button>' for a in apps)
    return f"""<section class="sec"><h2>پروژه‌ها</h2><div class="pick">{pick}</div><div class="show">{"".join(map(one, apps))}</div>
<div class="rest" style="--c:{len(rest)}">{"".join(map(two, rest))}</div></section>"""


def cv(who, role, about, apps, rest, life, side, plain, desc):
    """life: (when, title, place, text), newest first. plain: what only the printed page says in words."""
    name, other = NAMES[who], "mehrshad" if who == "ali" else "ali"
    years = "".join(f"<li><time>{w}</time><h3>{t}</h3>{f'<em>{o}</em>' if o else ''}{f'<p>{x}</p>' if x else ''}</li>" for w, t, o, x in life)
    m, i, g = LINKS[who]
    two = re.sub("، (.+)", r"، <span>\1</span>", role)  # the second title moves to the next line in one piece
    paper = f"""<section class="paper"><header><div><h1>{name}</h1><strong>{role}</strong><p>{about}</p><p class="c"><span>{m}</span><span>{i[12:]}</span><span>{g[8:]}</span></p></div>{photo(who, LAZY)}</header>
<h2>جواب (javab.app)</h2><p>یه تیم هوش مصنوعی برای کسب‌وکارها که از شهریور ۱۴۰۵ دوتایی ساختیم: جواب مشتری توی پیام‌رسان‌ها و سایت، نوبت‌دهی، اپراتور تلفنی، حسابداری و انبار، و اتصال به فروشگاه‌های اینترنتی. ساخته‌شده با <bdi dir="ltr">Python، FastAPI، PostgreSQL، Redis، React، TypeScript، Docker</bdi>.</p>
<h2>پروژه‌ها</h2><div class="g o">{"".join(f'<div><h3>{bdi(a["name"])}</h3><small>{a["kind"]}، {"، ".join(bdi(t) for t in a["tech"])}</small><p>{a["text"]}</p></div>' for a in apps)}</div><div class="g" style="margin-top:5px">{"".join(f'<div><h3>{bdi(r["name"])}</h3><small>{r["kind"]}</small><p>{r["text"]}</p></div>' for r in rest)}</div>
<h2>سابقه و تحصیلات</h2>{"".join(f'<div class="j"><time>{w}</time><div><h3>{t}</h3>{f"، {o}" if o else ""}{f"<p>{x}</p>" if x else ""}</div></div>' for w, t, o, x in life)}{plain}</section>"""
    page(f"{who}.html", f"{name}، {role}", desc, f"""<div class="dark"><div class="w top"><div><h1>{name}</h1><strong>{two}</strong><p class="ab">{about}</p><div class="ibs">{contact(who)}<button class="btn pale" onclick="print()">رزومه (PDF)</button></div></div>
<div class="face" {says(who)}>{photo(who)}<div class="face3d" data-scene="{who}"><img src="a/{who}-3d.webp" width="900" height="1000" fetchpriority="high" decoding="sync" alt="{name} به شکل شخصیت ماینکرفت"></div><div class="talk" aria-live="polite" hidden><p></p></div></div></div></div>
<main class="w cv">{javab()}
{projects(apps, rest)}
<section class="sec"><h2>سابقه</h2><div class="life"><ol class="tl"><span class="man" style="background-image:url(a/climb-{who}.webp)" aria-hidden="true"></span>{years}</ol><aside class="side">{side}</aside></div></section></main>
<div class="dark"><div class="w doors"><a class="door night" href="{other}.html"><img class="px" src="a/face-{other}.svg" width="56" height="56" alt=""><b>{NAMES[other]}، هم‌بنیان‌گذار جواب</b>{GO}</a>{SITE}</div></div>
{agent_sheet()}{paper}""")


# key, name, one line, what it can do, where it works
AGENTS = [
    ("admin", "ادمین", "جواب مشتری رو می‌ده و سفارش می‌گیره.", [
        ("chat", "به پیام مشتری جواب می‌ده"), ("cart", "سفارش رو می‌گیره و ثبت می‌کنه"), ("pen", "متن پست و استوری رو می‌نویسه"), ("hand", "هرجا جواب رو ندونه، گفت‌وگو رو می‌ده به خود صاحب مغازه")],
        "واتساپ، تلگرام، بله، سایت و لینک بیو"),
    ("secretary", "منشی", "نوبت‌ها رو می‌چینه و حواسش به وقت‌ها هست.", [
        ("cal", "نوبت می‌ده و بیعانه می‌گیره"), ("bell", "قبل از هر نوبت یادآوری می‌کنه"), ("move", "نوبت رو جابه‌جا یا لغو می‌کنه"), ("sun", "هر صبح خلاصه‌ی روز رو می‌فرسته")],
        "واتساپ، تلگرام، بله و لینک رزرو"),
    ("phone", "اپراتور تلفنی", "گوشی رو برمی‌داره و جواب می‌ده.", [
        ("tag2", "قیمت و موجودی رو می‌گه"), ("clock", "وقت خالی و وضعیت سفارش رو می‌گه"), ("note", "پیغام می‌گیره و می‌رسونه به صاحب کار")],
        "خط تلفن اینترنتی"),
    ("accountant", "حسابدار", "حساب مغازه رو نگه می‌داره.", [
        ("mic", "خرج و فروش رو از پیام یا ویس ثبت می‌کنه"), ("bill", "فاکتور می‌زنه"), ("ledger", "چک، طلب و بدهی رو نگه می‌داره"), ("chart", "سود و زیان رو درمیاره"), ("box", "موجودی انبار رو نگه می‌داره")],
        "تلگرام و بله، و پنل جواب"),
    ("marketer", "بازاریاب", "به مشتری‌های قدیمی پیام می‌ده.", [
        ("pen", "متن تبلیغ رو می‌نویسه"), ("send", "برای هر نفر با اسم خودش می‌فرسته"), ("chat", "گفت‌وگو رو تا سفارش ادامه می‌ده"), ("stop", "فقط ۹ صبح تا ۹ شب می‌فرسته؛ با «لغو» هم قطع می‌شه")],
        "پیامک و بله"),
]


def agent_sheet() -> str:
    one = "".join(
        f'<section class="who" data-a="{k}" hidden><header><img src="a/{k}-192.webp" width="192" height="192" alt="" loading="lazy"><div><h2>{n}</h2><p>{x}</p></div></header>'
        f'<ul>{"".join(f"<li>{icon(i)}{t}</li>" for i, t in can)}</ul><p class="where"><b>کجا کار می‌کنه؟</b> {where}</p></section>' for k, n, x, can, where in AGENTS)
    swap = "".join(f'<button type="button" data-a="{a[0]}" aria-label="{a[1]}"><img src="a/{a[0]}-192.webp" width="192" height="192" alt="" loading="lazy"></button>' for a in AGENTS)
    return f'<dialog class="sheet" aria-label="کارهای هر ایجنت"><button type="button" class="x" aria-label="بستن">{icon("x")}</button>{one}<div class="swap">{swap}</div></dialog>'


SITE = f'<a class="door" href="https://javab.app"><img class="sy" src="a/relay-symbol-white.svg" width="56" height="36" alt=""><b><bdi dir="ltr">javab.app</bdi><small>سایت جواب</small></b>{icon("out", "go")}</a>'


def tongues(*langs) -> str:
    return '<h2>زبان‌ها</h2><ul class="lang">' + "".join(f'<li><b dir="ltr">{c}</b>{n}<span>{bdi(lv)}</span></li>' for c, n, lv in langs) + "</ul>"


def tag(i, who) -> str:
    return f'<button type="button" class="tag" data-tag="{i}" data-at="{i}" aria-expanded="false">{NAMES[who].split()[0]}</button>'


def founder(who, role, study) -> str:
    return f'<article class="f"><a class="pic" href="{who}.html" tabindex="-1" aria-hidden="true">{photo(who, LAZY)}</a><div><h3><a href="{who}.html">{NAMES[who]}</a></h3><p><b>{role}</b>{study}</p><div class="ibs">{contact(who, mail=False)}</div></div></article>'


page("index.html", "علی و مهرشاد، هم‌بنیان‌گذاران جواب", "علی حسنی رنجبر و مهرشاد ارشد، هم‌بنیان‌گذاران جواب، یک تیم هوش مصنوعی برای کسب‌وکارها. معرفی، پروژه‌ها و رزومه‌ی هر دو.", f"""<div class="dark hero"><div class="w"><h1>علی و مهرشاد، هم‌بنیان‌گذاران جواب</h1>
<p>جواب یه تیم هوش مصنوعی برای کسب‌وکارهاست؛ چند تا ایجنت هماهنگ که ۲۴ ساعته و سریع کارها رو انجام می‌دن.</p></div>
<div class="stage" data-scene="both" {says("ali", "mehrshad")}><picture><source media="(max-width:760px)" srcset="a/both-m.webp"><img src="a/both.webp" width="1600" height="640" fetchpriority="high" alt="علی و مهرشاد به شکل شخصیت‌های ماینکرفت، دو طرف نشان جواب که از بلوک ساخته شده"></picture>{tag(0, "ali")}{tag(1, "mehrshad")}{cv_button("ali", "pale", ' data-at="0"')}{cv_button("mehrshad", "pale", ' data-at="1"')}<div class="talk" aria-live="polite" hidden><p></p></div></div></div>
<main><section class="w sec duo" aria-label="بنیان‌گذاران">{founder("ali", "برنامه‌نویس فول‌استک", "علوم کامپیوتر امیرکبیر")}{founder("mehrshad", "برنامه‌نویس هوش مصنوعی و اتوماسیون", "مهندسی برق شریف")}</section>
<section class="w sec" style="padding-bottom:72px"><div class="why"><h2>چرا جواب رو ساختیم؟</h2><p>چون می‌خواستیم هوش مصنوعی به کسب‌وکارهای سنتی ایران هم برسه؛ به مغازه‌ای که هنوز حسابش توی دفتره و صاحبش خودش جواب همه رو می‌ده.</p></div>
<p class="hint">{HINT}</p>{team()}</section></main>
<div class="dark"><div class="w doors one">{SITE}</div></div>{agent_sheet()}""")

FILTER = '<svg viewBox="0 0 320 200" style="height:100%;shape-rendering:auto" aria-hidden="true"><path d="M0 34h320M0 74h320M0 115h320M0 156h320M40 0v200M100 0v200M160 0v200M220 0v200M280 0v200" stroke="#3b2c63" fill="none"/><path d="M0 34.3 2 34.3 4 34.3 6 34.4 8 34.4 10 34.4 12 34.4 14 34.4 16 34.5 18 34.5 20 34.5 22 34.6 24 34.6 26 34.6 28 34.7 30 34.7 32 34.8 34 34.8 36 34.8 38 34.9 40 35.0 42 35.0 44 35.1 46 35.1 48 35.2 50 35.3 52 35.4 54 35.5 56 35.5 58 35.6 60 35.7 62 35.9 64 36.0 66 36.1 68 36.2 70 36.4 72 36.5 74 36.7 76 36.9 78 37.1 80 37.3 82 37.5 84 37.7 86 37.9 88 38.2 90 38.5 92 38.8 94 39.1 96 39.5 98 39.9 100 40.3 102 40.7 104 41.2 106 41.7 108 42.3 110 42.9 112 43.6 114 44.3 116 45.1 118 46.0 120 46.9 122 48.0 124 49.1 126 50.3 128 51.7 130 53.2 132 54.9 134 56.8 136 58.9 138 61.3 140 63.9 142 67.0 144 70.5 146 74.7 148 79.7 150 85.8 152 93.7 154 104.7 156 122.7 158 156.4 160 133.7 162 110.2 164 97.3 166 88.5 168 81.8 170 76.4 172 72.0 174 68.2 176 65.0 178 62.2 180 59.7 182 57.5 184 55.6 186 53.8 188 52.3 190 50.8 192 49.5 194 48.4 196 47.3 198 46.3 200 45.4 202 44.6 204 43.9 206 43.2 208 42.5 210 41.9 212 41.4 214 40.9 216 40.5 218 40.0 220 39.6 222 39.3 224 38.9 226 38.6 228 38.3 230 38.0 232 37.8 234 37.6 236 37.3 238 37.1 240 36.9 242 36.8 244 36.6 246 36.4 248 36.3 250 36.1 252 36.0 254 35.9 256 35.8 258 35.7 260 35.6 262 35.5 264 35.4 266 35.3 268 35.2 270 35.2 272 35.1 274 35.0 276 35.0 278 34.9 280 34.9 282 34.8 284 34.8 286 34.7 288 34.7 290 34.6 292 34.6 294 34.6 296 34.5 298 34.5 300 34.5 302 34.5 304 34.4 306 34.4 308 34.4 310 34.4 312 34.3 314 34.3 316 34.3 318 34.3 320 34.3" fill="none" stroke="#c9b6ff" stroke-width="4" stroke-linejoin="round"/></svg>'  # its notch: 19.49 kHz, 36 dB
NOTE = pixels("....VVVVV ....VVVVV ....V...V ....V...V ....V...V ....V...V .LLLV.LLL LLLLVLLLL LLLL.LLLL .LL...LL.", V="#c9b6ff", L="#8148f4")
BASE = pixels(".LLLLLLL. LLLLLLLLL VLLLLLLLV VVVVVVVVV DVVVVVVGV LLLLLLLLL VVVVVVVVV DVVVVVVGV LLLLLLLLL VVVVVVVVV .VVVVVVV.", L="#c9b6ff", V="#8148f4", D="#6426df", G="#ffffff")
BLOOM = pixels("...LL.LL... ..LLLLLLL.. .LLVLLLVLL. .LLLVWVLLL. ..LLWWWLL.. .LLLVWVLLL. .LLVLLLVLL. ..LLLGLLL.. ...LLGLL... .....G..... ...GGG..... .....GGG... .....G.....", L="#c9b6ff", V="#8148f4", W="#ffffff", G="#4fae7b")

cv("ali", "هم‌بنیان‌گذار جواب و برنامه‌نویس فول‌استک",
   "علوم کامپیوتر امیرکبیر می‌خونم. برای اینکه بفهمم محصول‌های بزرگ چطور کار می‌کنن، از چندتاشون یه نسخه‌ی کوچیک ساختم: فروشگاه، صرافی، پخش موسیقی. الان جواب رو می‌سازم.",
   [app("NearMe", "اپ موبایل", "دستت رو هر جای نقشه بذاری، نزدیک‌ترین کافه، پارک یا پارکینگ رو نشونت می‌ده.", ["React Native", "Expo"], repo("NearMe-application", ALI), "a/nearme-192.webp", "nearme-screen", "glacier", "#cfe3f1"),
    app("Alikala", "فروشگاه اینترنتی", "یه فروشگاه کامل، از ویترین و دسته‌بندی تا سبد خرید و ثبت سفارش.", ["React", "JavaScript"], repo("Alikala-shop", ALI), "bag", "alikala-screen", "web", "#ffdcc4", "#9a4a12"),
    app("ALITEX", "صرافی ارز دیجیتال", "قیمت‌ها رو از بازار واقعی می‌گیره؛ خرید، فروش و تبدیلش با پول آزمایشیه.", ["React", "JavaScript"], repo("ALITEX-exchange", ALI), "coin", "alitex-screen", "web", "#c5ecdb", "#0c6b48")],
   [small("پخش آنلاین موسیقی", "برنامه‌نویسی پیشرفته با Java", "مدل‌سازی شیءگرای کاربر و لیست پخش؛ رفتار حساب عادی و ویژه با الگوی Strategy.", repo("AUT-spotify-project", ALI), NOTE),
    small("پایگاه داده‌ی درون‌حافظه‌ای", "برنامه‌نویسی پیشرفته با Java", "ذخیره و بازیابی موجودیت‌ها، با اعتبارسنجی پیش از ثبت و بدون کتابخانه‌ی آماده.", repo("AUT-norooz-project", ALI), BASE),
    small("پیستل", "وب‌سایت برند", "طراحی رابط کاربری و پیاده‌سازی کامل سایت.", None, BLOOM)],
   [("از شهریور ۱۴۰۵", "هم‌بنیان‌گذار جواب", "", ""),
    ("از ۱۴۰۴", "توسعه‌دهنده‌ی وب و صفحه‌آرا", "مجله‌ی حلقه، دانشگاه امیرکبیر", "سایت مجله رو با React ساختم؛ مطلب‌های علمی از همون‌جا فرستاده و مدیریت می‌شن."),
    ("۱۴۰۳ تا ۱۴۰۴", "معلم خصوصی فیزیک", "دبیرستان نمونه دولتی جلال آل احمد", ""),
    ("۱۴۰۲ تا ۱۴۰۳", "عضو تیم برنامه‌نویسی", "سازگار، برنامه‌ی حسابداری", 'با <bdi dir="ltr">.NET</bdi> خطاهای برنامه‌ی ویندوزی رو پیدا و درست می‌کردم.'),
    ("از ۱۴۰۲", "کارشناسی علوم کامپیوتر", "دانشگاه صنعتی امیرکبیر", "دستیار آموزشی برنامه‌نویسی پیشرفته با استاد قطاری، و آنالیز ریاضی با استاد شمسی"),
    ("۱۳۹۹ تا ۱۴۰۲", "دیپلم ریاضی فیزیک", "علامه حلی ۳", "رتبه‌ی ۸۹۲ کشوری کنکور ریاضی")],
   tongues(("FA", "فارسی", "زبان مادری"), ("EN", "انگلیسی", "روان"), ("DE", "آلمانی", "روان"), ("AR", "عربی", "روان"), ("ZH", "چینی", "B1")) + """
<h2>فعالیت‌ها</h2><ul class="act"><li>اکو<small>دستیار اجرایی دبیر جوانان، دارای گواهی</small></li><li>انجمن صلح غرب آسیا<small>عضو، دارای گواهی</small></li></ul>""",
   "<h2>زبان‌ها و فعالیت‌ها</h2><p>فارسی (زبان مادری)، انگلیسی، آلمانی و عربی (روان)، چینی (B1). دستیار اجرایی دبیر جوانان اکو، و عضو انجمن صلح غرب آسیا؛ هر دو با گواهی.</p>",
   "رزومه‌ی علی حسنی رنجبر، هم‌بنیان‌گذار جواب و برنامه‌نویس فول‌استک.")

cv("mehrshad", "هم‌بنیان‌گذار جواب، برنامه‌نویس هوش مصنوعی و اتوماسیون",
   "برق شریف می‌خونم. رزرو غذای دانشگاه، ددلاین‌ها، قطعی برق خونه: هر کاری که هی تکرار می‌شد رو دادم دست یه ربات. جواب همین کار رو برای کسب‌وکارها می‌کنه.",
   [app("سمادیار", "ربات رزرو غذای شریف", "غذای دانشگاه رو خودش رزرو می‌کنه. باز شدن رزرو رو خبر می‌ده، با سلیقه و اعتبار هر نفر غذا انتخاب می‌کنه و از انتخاب‌های قبلیش یاد می‌گیره. همه‌ش توی یه مینی‌اپ یوزرفرندلی تلگرام.", ["JavaScript", "Telegram Mini App"], "https://t.me/SamadyarBot", "a/samadyar-192.webp", "samadyar-screen", "silver", "#cfe0ff"),
    app("CW Autopilot", "دستیار درس‌های شریف", "فایل، تکلیف و نمره‌ی جدید رو خبر می‌ده، ددلاین‌ها رو یادآوری می‌کنه و تمرین رو از خود تلگرام تحویل می‌ده. برنامه‌ی هفتگی، امتحان‌ها و کارنامه هم توی مینی‌اپشه، که کسی مجبور نباشه با UI سایت دانشگاه سروکله بزنه.", ["Python", "JavaScript"], "https://t.me/CW_AutopilotBot", "a/cw-autopilot-192.webp", "cw-autopilot-screen", "burgundy", "#fbd9d0"),
    app("پاورچی", "ربات قطعی برق", "هر نیم ساعت برنامه‌ی خاموشی رو از «برق من» می‌گیره، ۶۰ و ۱۵ دقیقه قبلش توی گروه خانواده خبر می‌ده و قبل از رفتن برق، کامپیوتر رو خاموش می‌کنه که آسیب نبینه.", ["Python", "Telegram Bot API"], None, "a/powerchi-192.webp", "powerchi-screen", "black", "#ffe3a3")],
   [small("MorghSpicy", "شبیه‌ساز مدار با C++، گروه سه‌نفره", "تحلیل گره اصلاح‌شده (MNA) با حل نیوتن رافسون؛ پاسخ گذرا، DC و AC.", repo("MorghSpicy"), "ms-plot"),
    small("جداسازی طیفی گفتار از آژیر", "پردازش سیگنال با MATLAB", "تحلیل فوریه و فیلتر میان‌نگذر ۶۸۰ تا ۱۶۲۰ هرتز؛ حذف باند آژیر با حفظ گفتار.", repo("voice-siren-separation-fft"), "siren"),
    small("تقویت‌کننده‌ی صوتی کلاس AB", "طراحی و شبیه‌سازی با LTspice", "ورودی تفاضلی، کسکود تاشده و فیدبک منفی؛ اعوجاج هارمونیکی ۰٫۰۰۷۴ درصد.", repo("Discrete-Audio-Amplifier"), "amp-schematic"),
    small("فیلتر فعال متغیر حالت", "طراحی مدار آنالوگ، گروه دونفره", "از تابع تبدیل تا سنتز مدار با سه آپ‌امپ؛ خطای فرکانس ۲٫۵۵ درصد در شبیه‌سازی.", repo("Analog-Filter-Design-and-ANC"), FILTER)],
   [("از شهریور ۱۴۰۵", "هم‌بنیان‌گذار جواب", "", ""),
    ("از شهریور ۱۴۰۵", "کارآموز پژوهشی", "آزمایشگاه دکتر آرش امینی، دانشگاه صنعتی شریف", "پردازش سیگنال و هوش مصنوعی؛ فعلاً دارم بهینه‌سازی محدب، یادگیری ماشین و یادگیری عمیق می‌خونم."),
    ("از بهمن ۱۴۰۴", "دستیار آموزشی مدار و الکترونیک", "دانشگاه صنعتی شریف، دکتر فاطمی‌زاده و دکتر رجائیان", "کمک به گروه‌ها توی آزمایشگاه، و ساخت یه آزمایش مجازی برای کلاس‌های آنلاین"),
    ("از ۱۴۰۳", "دانشجوی مهندسی برق", "دانشگاه صنعتی شریف", "معدل تا امروز ۱۷٫۵۰، و در درس‌های برق ۱۸٫۸۱"),
    ("۱۴۰۳", "رتبه‌ی ۲۹۵ کشوری کنکور", "ریاضی و فیزیک", "")],
   tongues(("FA", "فارسی", "زبان مادری"), ("EN", "انگلیسی", "روان")),
   "<h2>زبان‌ها</h2><p>فارسی (زبان مادری)، انگلیسی (روان)</p>",
   "رزومه‌ی مهرشاد ارشد، هم‌بنیان‌گذار جواب، برنامه‌نویس هوش مصنوعی و اتوماسیون.")
