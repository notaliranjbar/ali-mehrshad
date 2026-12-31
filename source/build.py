"""Builds the founders' site (three static pages) into the repository root. Run: python source/build.py
The 3D parts come from model/ (shot.sh bundles them and draws the still pictures)."""
import hashlib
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
    "matlab": '<path d="M3 18c3 0 4-12 7-12s3 9 5.5 9S19 11 21 11M3 21h18"/>',
    "blocks": '<path d="M3 8h6v8H3V8Zm12 0h6v8h-6V8ZM9 12h6"/>',
    "circuit": '<path d="M2 12h4l1.5-4 3 8 3-8 3 8 1.5-4h4"/>',
    "signal": '<path d="M4 10v4m4-8v12m4-15v18m4-14v10m4-7v4"/>',
    "ledger": '<path d="M6 3h12v18H6V3Zm3 5h6m-6 4h6m-6 4h3"/>',
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a1.5 1.5 0 0 1-1.5 1.5C10.5 20 4 13.5 3.5 5.5A1.5 1.5 0 0 1 5 4Z"/>',
    "spark": '<path d="M12 3c.6 5 3.5 8.4 9 9-5.5.6-8.4 4-9 9-.6-5-3.5-8.4-9-9 5.5-.6 8.4-4 9-9Z"/>',
    "mail": '<path d="M3 5h18v14H3V5Zm0 1 9 7 9-7"/>',
}
LINKEDIN = "M4.980 3a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5ZM2.9 9.6h4.150V21H2.9V9.6Zm6.750 0h3.980v1.560h.06c.55-1.050 1.910-2.150 3.930-2.150 4.2 0 4.980 2.760 4.980 6.360V21h-4.150v-4.990c0-1.190-.02-2.720-1.660-2.720-1.660 0-1.910 1.3-1.910 2.630V21H9.650V9.6Z"


def icon(name: str) -> str:
    if name == "linkedin":
        return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{LINKEDIN}"/></svg>'
    if name in OWN:
        return f'<svg class="own" viewBox="0 0 24 24" aria-hidden="true">{OWN[name]}</svg>'
    d = re.search(r'<path d="([^"]+)"', (ICONS / f"{name}.svg").read_text(encoding="utf-8"))[1]
    return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>'


CSS = """
@font-face{font-family:Vazirmatn;src:url(a/vazirmatn-arabic-wght-normal.woff2) format("woff2");font-weight:100 900;font-display:swap;unicode-range:U+0600-06FF,U+0750-077F,U+200C-200F,U+FB50-FDFF,U+FE70-FEFF}
@font-face{font-family:Vazirmatn;src:url(a/vazirmatn-latin-wght-normal.woff2) format("woff2");font-weight:100 900;font-display:swap;unicode-range:U+0000-00FF,U+2000-200B,U+2010-206F}
:root{color-scheme:light;--ink:#1b1430;--soft:#574f6d;--v:#6b2de8;--vd:#5a20cb;--deep:#160e2b;--deep2:#231840;--edge:#3b2c63;--lilac:#c9b6ff;--bg:#f3effb;--card:#fbf9ff;--tint:#e6dcfa;--line:#d9cef0}
*{box-sizing:border-box;min-width:0;margin:0}html{background:var(--deep);scroll-behavior:smooth;scroll-padding-top:84px}
body{background:var(--bg);color:var(--ink);font:17px/1.9 Vazirmatn,Tahoma,sans-serif;overflow-x:clip}
a{color:inherit;text-decoration:none}img{display:block;max-width:100%;height:auto}ul,ol{list-style:none;padding:0}button{font:inherit;color:inherit}
:focus-visible{outline:3px solid #a985ff;outline-offset:3px;border-radius:8px}
.w{width:min(1160px,100% - 40px);margin-inline:auto}
h1{font-size:clamp(34px,4.4vw,58px);line-height:1.35;font-weight:850;text-wrap:balance}h2{font-size:clamp(26px,2.8vw,36px);line-height:1.45;font-weight:800}h3{font-size:20px;line-height:1.7;font-weight:750}
.lead{color:var(--soft);max-width:40em;margin-top:6px}.sec{padding-block:88px}.dark{background:var(--deep);color:#fff}.dark .lead{color:#cfc6e4}
.bar{position:sticky;top:0;z-index:9;background:var(--deep);color:#fff}.bar:before{content:"";position:absolute;inset:auto 0 100%;height:240px;background:inherit}.bar nav{display:flex;align-items:center;gap:4px;min-height:68px}.bar .logo{margin-inline-end:auto;padding:10px 0}.bar .logo img{height:30px;width:auto}
.bar nav a:not(.logo){padding:7px 16px;border-radius:10px;color:#cfc6e4;font-size:16px;font-weight:550;transition:background .2s,color .2s}.bar nav a:not(.logo):hover{color:#fff;background:var(--deep2)}.bar nav a[aria-current]{color:#fff!important;background:var(--edge)}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:50px;padding:8px 26px;border-radius:14px;background:var(--v);color:#fff;font-weight:700;border:0;cursor:pointer;transition:background .2s}.btn:hover{background:var(--vd)}.btn.line{background:none;box-shadow:inset 0 0 0 1.5px #5b4d80}.btn.line:hover{background:var(--deep2)}.acts{display:flex;flex-wrap:wrap;gap:12px}
/* photos sit in a frame with stepped corners, like the blocks beside them */
.photo{padding:6px;background:linear-gradient(200deg,#c9b6ff,#7a45ea);clip-path:polygon(0 16px,8px 16px,8px 8px,16px 8px,16px 0,calc(100% - 16px) 0,calc(100% - 16px) 8px,calc(100% - 8px) 8px,calc(100% - 8px) 16px,100% 16px,100% calc(100% - 16px),calc(100% - 8px) calc(100% - 16px),calc(100% - 8px) calc(100% - 8px),calc(100% - 16px) calc(100% - 8px),calc(100% - 16px) 100%,16px 100%,16px calc(100% - 8px),8px calc(100% - 8px),8px calc(100% - 16px),0 calc(100% - 16px))}.photo img{width:100%;aspect-ratio:4/5;object-fit:cover;clip-path:polygon(0 16px,8px 16px,8px 8px,16px 8px,16px 0,calc(100% - 16px) 0,calc(100% - 16px) 8px,calc(100% - 8px) 8px,calc(100% - 8px) 16px,100% 16px,100% calc(100% - 16px),calc(100% - 8px) calc(100% - 16px),calc(100% - 8px) calc(100% - 8px),calc(100% - 16px) calc(100% - 8px),calc(100% - 16px) 100%,16px 100%,16px calc(100% - 8px),8px calc(100% - 8px),8px calc(100% - 16px),0 calc(100% - 16px))}
.soc{display:flex;flex-wrap:wrap;gap:8px}.soc a{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:6px 15px;border-radius:12px;font-size:15px;font-weight:650;background:var(--tint);transition:background .2s}.soc a:hover{background:#d8c8f8}.soc svg{width:18px;height:18px}.dark .soc a{background:var(--deep2);box-shadow:inset 0 0 0 1.5px var(--edge)}.dark .soc a:hover{background:var(--edge)}.soc a.in,.dark .soc a.in{background:#0a66c2;color:#fff;box-shadow:none}.soc a.in:hover,.dark .soc a.in:hover{background:#084f97}
/* home */
.hero{display:flex;flex-direction:column;min-height:min(860px,calc(100svh - 68px));text-align:center;padding-top:clamp(20px,4.5vh,52px)}.hero p{color:#cfc6e4;font-size:clamp(17px,1.5vw,20px);max-width:36em;margin:12px auto 22px}.hero .acts{justify-content:center}
.stage{position:relative;flex:1;min-height:clamp(330px,46vh,480px);margin-top:8px}.stage>picture img,.stage canvas{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 100%}.live>picture,.live>img{display:none!important}
.tag{position:absolute;transform:translate(-50%,-100%);padding:3px 16px;border-radius:9px;background:var(--edge);font-weight:700;font-size:17px;white-space:nowrap;border:0;color:#fff;cursor:pointer;z-index:2;min-height:44px;display:flex;align-items:center;gap:8px;transition:background .2s}.tag:hover,.tag[aria-expanded=true]{background:var(--v)}.tag:after{content:"…";line-height:1;padding:0 5px 6px;border-radius:5px;background:#fff;color:var(--vd);font-weight:900}.stage:not(.live) .tag{display:none}
.talk{position:absolute;z-index:3;top:3%;left:50%;width:min(330px,34%);transform:translateX(-50%);background:#fff;color:var(--ink);border-radius:16px;padding:14px 18px 12px;text-align:right;font-size:16px;line-height:1.8;animation:pop .22s ease-out}.talk[hidden]{display:none}.talk:after{content:"";position:absolute;top:26px;width:16px;height:16px;background:#fff;rotate:45deg}.talk[data-who="0"]:after{right:-6px}.talk[data-who="1"]:after{left:-6px}.talk p{all:unset;display:block}.talk a{display:inline-block;margin-top:4px;color:var(--v);font-weight:700;border-bottom:1px solid;line-height:1.6}@keyframes pop{from{opacity:0;scale:.94}}
.why{font-size:clamp(20px,2.1vw,27px);line-height:1.85;font-weight:600;max-width:34em;margin-top:10px;text-wrap:pretty}.team{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin-top:34px}.team li{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:18px 18px 20px;line-height:1.75}.team img{width:62px;height:62px;margin-bottom:8px}.team b{display:block;font-size:18px}.team span{color:var(--soft);font-size:16px}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:36px}.pair article{background:var(--card);border:1px solid var(--line);border-radius:24px;padding:34px 36px;display:flex;flex-direction:column;align-items:flex-start}.pair b{color:var(--v)}.pair p{color:var(--soft);margin-block:18px 20px}.pair .btn{margin-top:auto}.who{display:grid;grid-template-columns:138px 1fr;gap:20px;align-items:center;width:100%}.who h3{font-size:23px}.who .soc{margin-top:12px}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:28px}.chips li{display:flex;align-items:center;gap:8px;padding:4px 13px;border-radius:10px;background:var(--tint);font-size:15px;font-weight:600}.chips svg{width:17px;height:17px}
svg{fill:currentColor}svg.own{fill:none;stroke:currentColor;stroke-width:1.9;stroke-linejoin:round;stroke-linecap:round}
.slots{display:flex;flex-wrap:wrap;gap:10px}.slot{width:98px;min-height:98px;padding:14px 4px 9px;border-radius:12px;background:var(--deep2);border:2px solid var(--edge);display:flex;flex-direction:column;align-items:center;justify-content:space-between;gap:8px;color:#e9e2fa;font-size:14px;font-weight:600;line-height:1.5;text-align:center;transition:background .18s,border-color .18s,transform .18s}.slot svg{width:32px;height:32px}
.path{display:grid;grid-template-columns:repeat(4,1fr);border-top:3px solid var(--v);margin-top:44px}.path li{padding:20px 0 0 28px;position:relative}.path li:before{content:"";position:absolute;top:-10px;right:0;width:17px;height:17px;border-radius:4px;background:var(--v);box-shadow:0 0 0 6px var(--bg)}.path b{color:var(--v)}.path p{color:var(--soft)}
.end{padding-block:44px;display:grid;grid-template-columns:150px 1fr auto;align-items:center;gap:32px}.end p{color:#cfc6e4}
footer{border-top:1px solid #33284f;color:#a79dbf;font-size:15px}footer .w{display:flex;flex-wrap:wrap;gap:6px 28px;padding-block:20px}footer a:hover{color:#fff}
/* cv */
.top{display:grid;grid-template-columns:1fr clamp(380px,41vw,500px);gap:24px 48px;align-items:end;padding-top:8px}.top>div:first-child{padding-block:36px 52px}.top strong{display:block;color:var(--lilac);font-size:20px;margin-block:2px 10px}.top p{color:#d9d1ea;max-width:36em}.top .soc{margin-block:20px 14px}.face{display:grid;grid-template-columns:54% 46%;align-items:end}.face .photo{margin-bottom:34px}.face .face3d{margin-right:-34%;width:134%;aspect-ratio:12/10;position:relative}
.face3d{aspect-ratio:9/10;align-self:end}.face3d img,.face3d canvas{display:block;width:100%;height:100%;object-fit:contain}
.sub{position:sticky;top:68px;z-index:8;background:var(--tint);border-bottom:1px solid var(--line)}.sub .w{display:flex;gap:4px;overflow-x:auto;scrollbar-width:none}.sub a{flex:none;padding:10px 14px;font-weight:600;font-size:16px;color:var(--soft);border-bottom:3px solid transparent}.sub a:hover,.sub a.on{color:var(--vd);border-color:var(--v)}
.cv .sec{padding-block:72px 0;scroll-margin-top:52px}.cv .sec:last-of-type{padding-bottom:84px}
.sub3{font-size:23px;margin-top:52px}.kit{display:grid;grid-template-columns:1fr 330px;margin-top:20px;background:var(--deep);color:#fff;border-radius:26px;overflow:hidden}.groups{padding:32px 34px;display:grid;align-content:center}.groups .slots{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.groups .slot{width:auto;font-size:13.5px}.groups h3{font-size:16px;color:var(--lilac);margin-bottom:8px}
button.slot{cursor:pointer}button.slot:hover{border-color:#8a6fd0;transform:translateY(-2px)}button.slot[aria-pressed=true]{background:var(--v);border-color:#b59bff;color:#fff}
.say{background:var(--deep2);padding:30px 28px 0;display:flex;flex-direction:column}.say .bubble{background:#fff;color:var(--ink);border-radius:18px 18px 18px 4px;padding:18px 20px;min-height:186px;display:flex;flex-direction:column;align-items:flex-start}.bubble h3{color:var(--vd)}.bubble p{line-height:1.85}.bubble a{margin-top:auto;padding-top:8px;color:var(--v);font-weight:700;border-bottom:1px solid currentColor;line-height:1.6}.say img{width:150px;margin:10px auto 14px 0;align-self:flex-end}
.jobs{margin-top:18px}.job{display:grid;grid-template-columns:180px 1fr;gap:4px 28px;padding:24px 22px;border-top:1px solid var(--line);scroll-margin-top:150px;transition:background .3s}.job.hit{background:var(--tint);border-radius:16px;border-color:transparent}.job time{color:var(--v);font-weight:650;font-size:16px;line-height:2.1}.job em{font-style:normal;color:var(--soft);display:block}.job li{padding-inline-start:20px;position:relative}.job ul{margin-top:6px}.job li:before{content:"";position:absolute;right:2px;top:.8em;width:8px;height:8px;border-radius:2px;background:#a583f3}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:16px;margin-top:22px}.cards.six{grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}.card{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:22px 26px;scroll-margin-top:150px;transition:background .3s,border-color .3s}.card.hit{background:var(--tint);border-color:#a583f3}.card small{color:var(--v);font-size:15px;font-weight:650}.card p{color:var(--soft)}.card p a{color:var(--vd);border-bottom:1px solid}
.since{color:var(--v);font-weight:650}
.proj{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:24px}.p1{background:var(--card);border:1px solid var(--line);border-radius:22px;padding:24px 26px;display:flex;flex-direction:column}.p1 header{display:flex;align-items:center;gap:14px;margin-bottom:12px}.p1 header img{width:64px;height:64px;border-radius:16px}.p1 h3{line-height:1.5}.p1 small{display:block;color:var(--v);font-size:14.5px;font-weight:650;line-height:1.6}.p1 p{color:var(--soft);margin-bottom:14px}.p1 footer{all:unset;margin-top:auto;display:flex;flex-wrap:wrap;align-items:center;gap:6px}.p1 footer span{padding:1px 10px;border-radius:8px;background:var(--tint);font-size:14px;font-weight:600}.p1 footer a{margin-right:auto;color:var(--vd);font-weight:700;border-bottom:1px solid;line-height:1.7}.proj.four{grid-template-columns:repeat(2,1fr)}
.two{display:grid;grid-template-columns:1.2fr 1fr;gap:56px}.two dl{margin-top:14px}.two dt{color:var(--v);font-weight:650;font-size:16px}.two dd{margin-bottom:14px;font-weight:600}.lang{display:flex;justify-content:space-between;gap:20px;padding-block:10px;border-bottom:1px solid var(--line);font-weight:600}.lang span{color:var(--soft);font-weight:400}.lang:first-of-type{margin-top:10px}
.next{display:flex;align-items:center;justify-content:space-between;gap:20px;padding-block:34px}
@media(prefers-reduced-motion:no-preference){.say img,.end img{animation:bob 4s ease-in-out infinite}@keyframes bob{50%{transform:translateY(-6px)}}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important}}
@media(max-width:900px){.sec{padding-block:60px}.team{grid-template-columns:repeat(2,1fr)}.team li:first-child{grid-column:1/-1}.proj,.proj.four{grid-template-columns:1fr}.top{grid-template-columns:1fr;gap:0}.top .face{order:-1;width:min(100%,430px);margin-inline:auto}.top>div:first-child{padding-block:18px 36px}.pair,.two{grid-template-columns:1fr}.two{gap:44px}.path{grid-template-columns:1fr;border-top:0;border-right:3px solid var(--v);margin-right:8px}.path li{padding:0 26px 28px 0}.path li:before{top:8px;right:-10px}.kit{grid-template-columns:1fr}.groups{grid-template-columns:1fr}.say{position:sticky;bottom:0;display:grid;grid-template-columns:1fr 84px;gap:14px;align-items:end;padding:14px 16px;border-top:1px solid var(--edge)}.say .bubble{min-height:0;padding:12px 16px;font-size:15px}.bubble h3{font-size:17px}.say img{width:84px;margin:0}.cv .sec{padding-block:56px 0}}
@media(max-width:600px){body{font-size:16px}.sub .w{width:100%;padding-inline:10px;gap:0;justify-content:space-between}.sub a{padding:10px 8px;font-size:14px}.bar nav a:not(.logo){padding:6px 10px;font-size:14px}.bar .logo img{height:26px}.hero{min-height:0}.stage{min-height:420px;flex:none;height:124vw;max-height:520px}.tag{font-size:15px;padding:2px 12px}.talk{width:min(340px,92%);top:auto;bottom:calc(100% - var(--y,38%) + 56px);padding:12px 16px}.talk:after{top:auto;bottom:-6px}.talk[data-who="0"]:after{right:19%}.talk[data-who="1"]:after{left:19%}.who{grid-template-columns:104px 1fr;gap:16px}.who h3{font-size:20px}.soc a{padding:6px 12px;font-size:14px}.team li{padding:14px 14px 16px}.p1{padding:20px 20px}.pair article{padding:26px 22px}.end{grid-template-columns:84px 1fr;gap:18px}.end .btn{grid-column:1/-1}.groups{padding:20px 14px}.groups .slots{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.slot{width:auto;min-height:88px;font-size:12.5px;padding-top:12px}.slot svg{width:27px;height:27px}.job{grid-template-columns:1fr;padding:20px 12px}.kit{overflow:clip}}
@media print{@page{size:A4;margin:9mm 11mm}*{-webkit-print-color-adjust:exact;print-color-adjust:exact}body{background:#fff;font-size:9.2pt;line-height:1.42;zoom:.9}h3{line-height:1.5!important}.bar,.sub,footer,.say,.next,.noprint,canvas{display:none!important}.w{width:100%}.dark,.kit{background:none;color:var(--ink)}.live>img{display:block!important}html{background:#fff}h2,.sub3{break-after:avoid}.top .face{display:block;order:0;width:92px;margin:0}.photo{padding:2px}.face3d{display:none}.face .photo{margin:0}.soc a,.dark .soc a,.dark .soc a.in{all:unset;font-size:9.5pt}.soc svg{display:none}.top .soc{margin:2px 0 0;gap:2px 16px}.sub3{margin-top:7px;font-size:11pt}#javab .lead{display:none}.proj{grid-template-columns:repeat(3,1fr);gap:5px;margin-top:4px}.proj.four{grid-template-columns:1fr 1fr;gap:5px;margin-top:5px}.p1 header div{flex-wrap:wrap;gap:0 8px!important}#javab .card small{display:none}.p1{padding:6px 12px;border-radius:8px;break-inside:avoid;background:none}.p1 header{margin:0;gap:8px}.p1 header img{width:22px;height:22px;border-radius:5px}.p1 header div{display:flex;gap:10px;align-items:baseline}.p1 small{font-size:8.5pt}.p1 p{margin:0}.p1 footer span{font-size:8.5pt;padding:0;background:none}.top{align-items:start;grid-template-columns:1fr 92px;padding:0 0 8px;border-bottom:2px solid var(--v)}.top>div:first-child{padding:0}.top p,.top strong{color:var(--ink);font-size:10.5pt;margin:0}h1{font-size:21pt}h2{font-size:13.5pt}h3{font-size:11pt}.cv .sec,.cv .sec:last-of-type{padding-block:12px 0}.kit{display:block;border-radius:0;margin-top:2px}.groups{padding:0;gap:3px;grid-template-columns:1fr}.groups .slots{display:flex}.slots{gap:2px 14px}.slot,button.slot[aria-pressed=true]{all:unset;font-weight:600}.slot svg{display:none}.jobs{margin-top:2px}.job,.job.hit{background:none;border-radius:0;border-top:1px solid var(--line);grid-template-columns:120px 1fr;padding:5px 0;break-inside:avoid}.job time{font-size:9.5pt}.job ul{margin:0}.cards{grid-template-columns:1fr 1fr;gap:6px;margin-top:4px}.cards.six{grid-template-columns:1fr 1fr 1fr;gap:6px;margin-top:4px}.card,.card.hit{padding:5px 12px;border-radius:8px;background:none;border-color:var(--line);break-inside:avoid}.card small{font-size:9pt}.two{grid-template-columns:1.2fr 1fr;gap:26px}.two dl{margin-top:2px}.two dt{font-size:9.5pt}.two dd{margin:0 0 2px}.lang,.lang:first-of-type{padding:0;margin:0;border:0}.job h3,.job em{display:inline}.job em{margin-inline-start:10px}#more .cards{gap:6px}#more .card{border:0;padding:0;display:flex;gap:10px;align-items:baseline}#more .card small{order:3}}
"""

JS = """
{const st=document.querySelector('.stage'),t=st&&st.querySelector('.talk')
if(t){const tags=[...st.querySelectorAll('.tag')],p=t.querySelector('p'),a=t.querySelector('a')
const shut=()=>{t.hidden=true;tags.forEach(x=>x.setAttribute('aria-expanded',false))}
tags.forEach(b=>b.addEventListener('click',()=>{const was=b.getAttribute('aria-expanded')==='true';shut();if(was)return
b.setAttribute('aria-expanded',true);t.dataset.who=b.dataset.tag;t.style.setProperty('--y',b.style.top||'38%');p.textContent=b.dataset.say;a.href=b.dataset.href;a.textContent='رزومه‌ی '+b.textContent.trim();t.hidden=false;st.dispatchEvent(new CustomEvent('talk',{detail:+b.dataset.tag}))}))
document.addEventListener('keydown',e=>{if(e.key==='Escape')shut()})}}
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


# A new address for changed styles and scripts, so nobody sees the new page with the old look.
VER = hashlib.sha1((CSS + JS).encode() + (OUT / "people.js").read_bytes()).hexdigest()[:8]


def page(file: str, title: str, desc: str, body: str) -> None:
    nav = "".join(
        f'<a href="{h}"{" aria-current=page" if h == file else ""}>{t}</a>'
        for h, t in (("index.html", "ما"), ("ali.html", "علی"), ("mehrshad.html", "مهرشاد"))
    )
    (OUT / file).write_text(f"""<!doctype html>
<html lang="fa" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><meta name="theme-color" content="#160e2b"><link rel="icon" href="a/relay-tile-192.png"><link rel="stylesheet" href="style.css?v={VER}"></head>
<body><header class="bar"><nav class="w" aria-label="صفحه‌ها"><a class="logo" href="index.html"><img src="a/relay-symbol-white.svg" width="46" height="30" alt="جواب، صفحه‌ی اول"></a>{nav}</nav></header>
{body}
<footer class="dark"><div class="w"><span>علی حسنی رنجبر و مهرشاد ارشد</span><a href="https://javab.app" dir="ltr">javab.app</a></div></footer><script src="site.js?v={VER}"></script><script src="people.js?v={VER}"></script></body></html>
""", encoding="utf-8")


def slot(key: str, name: str, ico: str, button: bool = False) -> str:
    d = ' dir="ltr"' if EN.match(name) else ' dir="rtl"'
    if button:
        return f'<button type="button" class="slot" data-k="{key}" aria-pressed="false"{d}>{icon(ico)}{name}</button>'
    return f'<li class="slot"{d}>{icon(ico)}{name}</li>'


def chips(*items) -> str:
    return '<ul class="chips">' + "".join(f"<li>{icon(i)}<bdi dir='ltr'>{n}</bdi></li>" for i, n in items) + "</ul>"


ids = iter(range(1, 999))


def job(when, title, org, *points, uses="") -> str:
    pts = f"<ul>{''.join(f'<li>{p}</li>' for p in points)}</ul>" if points else ""
    return f'<div class="job" id="w{next(ids)}" data-for="{uses}"><time>{when}</time><div><h3>{title}</h3><em>{org}</em>{pts}</div></div>'


def card(kind, title, text, uses="") -> str:
    return f'<article class="card" id="w{next(ids)}" data-for="{uses}"><small>{kind}</small><h3>{title}</h3><p>{text}</p></article>'


def repo(name, user="mehrshot") -> str:
    return f"https://github.com/{user}/{name}"


def project(name, kind, text, tech, link=None, logo=None) -> str:
    img = f'<img src="a/{logo}-192.webp" width="192" height="192" alt="لوگوی {name}">' if logo else ""
    bdi = f'<bdi dir="ltr">{name}</bdi>' if EN.match(name) else name
    a = f'<a href="{link}" dir="ltr">{"Telegram" if "t.me/" in link else "GitHub"}</a>' if link else ""
    chip = "".join(f'<span dir="{"ltr" if EN.match(x) else "rtl"}">{x}</span>' for x in tech)
    return f'<article class="p1"><header>{img}<div><h3>{bdi}</h3><small>{kind}</small></div></header><p>{text}</p><footer>{chip}{a}</footer></article>'


def social(mail, linkedin, github, short=False) -> str:
    e = "" if short else f'<a href="mailto:{mail}" dir="ltr">{icon("mail")}{mail}</a>'
    return f'<div class="soc"><a class="in" href="{linkedin}" dir="ltr">{icon("linkedin")}LinkedIn</a><a href="{github}" dir="ltr">{icon("github")}GitHub</a>{e}</div>'


def photo(who, name) -> str:
    w, h = {"ali": (304, 380), "mehrshad": (640, 800)}[who]
    return f'<div class="photo"><img src="a/{who}-photo.webp" width="{w}" height="{h}" alt="عکس {name}"></div>'


ALI = "notaliranjbar"
LINKS = {
    "ali": ("ialihranjbar@gmail.com", "https://www.linkedin.com/in/ali-hassani-ranjbar-54a21b337", "https://github.com/notaliranjbar"),
    "mehrshad": ("mehr8493@gmail.com", "https://www.linkedin.com/in/mehrshadarshad", "https://github.com/mehrshot"),
}
# What each founder says when their name is tapped on the first page.
SAY = {
    "ali": "فارسی، انگلیسی، آلمانی، عربی و یه کم چینی بلدم. ولی بیشتر با JavaScript حرف می‌زنم.",
    "mehrshad": "خوره‌ی اتوماسیونم. هر کاری تکراری بشه، می‌سپرمش به هوش مصنوعی.",
}

# Only what Javab itself is built with. The founders' other tools stay beside the project they were used in.
KIT = [
    ("py", "Python", "python", "مغز جواب با پایتونه؛ از فهمیدن پیام مشتری تا جمع و تفریق حساب‌ها."),
    ("fa", "FastAPI", "fastapi", "پنل، سایت و ربات‌ها از این راه با سرور حرف می‌زنن."),
    ("llm", "مدل زبانی", "spark", "منظور آدم رو از پیام یا ویس می‌فهمه. حساب‌وکتاب رو کد انجام می‌ده، نه مدل."),
    ("tg", "Telegram", "telegram", "مشتری توی همون تلگرام خودش سؤال می‌پرسه و سفارش می‌ده."),
    ("pg", "PostgreSQL", "postgresql", "فاکتورها، انبار، نوبت‌ها و گفت‌وگوها اینجا نگه‌داری می‌شن."),
    ("redis", "Redis", "redis", "صف کارها؛ یادآوری‌ها و پیام‌ها از اینجا سر وقت راه می‌افتن."),
    ("tel", "Asterisk", "phone", "خط تلفن رو به جواب وصل می‌کنه."),
    ("docker", "Docker", "docker", "کل جواب با یه دستور روی سرور بالا میاد و به‌روز می‌شه."),
    ("react", "React", "react", "پنلی که صاحب کسب‌وکار باهاش کار می‌کنه، و خود سایت."),
    ("ts", "TypeScript", "typescript", "زبان پنل و سایته و خیلی از خطاها رو قبل از کاربر نشون‌مون می‌ده."),
    ("tw", "Tailwind", "tailwindcss", "ظاهر پنل و سایت، از رنگ‌ها تا حالت موبایل."),
    ("git", "Git", "git", "هر تغییر ثبت می‌شه و اگه چیزی خراب شد، برمی‌گرده."),
]


def javab() -> str:
    cards = (
        card("گفت‌وگو", "جواب مشتری", "توی تلگرام، بله و سایت. جایی که جواب رو نمی‌دونه، گفت‌وگو رو می‌ده به خود صاحب کسب‌وکار.", "py fa llm tg redis")
        + card("پنل", "حساب‌وکتاب", "فروش، هزینه، چک، قسط، انبار و حقوق کارکنان، همه یک‌جا.", "react ts tw pg py")
        + card("تلفن", "اپراتور تلفنی", "به تماس‌ها جواب می‌ده، قیمت و اطلاعات رو می‌گه و پیغام می‌گیره.", "tel llm")
        + card("اتصال", "فروشگاه‌ها", "به ووکامرس، باسلام و دیجی‌کالا وصل می‌شه و محصول‌ها رو به ترب می‌ده.", "py fa pg")
        + card("سرور", "اجرا و به‌روزرسانی", "با یه دستور به‌روز می‌شه و خودش از داده‌ها پشتیبان می‌گیره.", "docker git")
        + card("طراحی", "اسم، لوگو و شخصیت‌ها", "از نشان جواب تا قیافه‌ی هر ایجنت و حرکتش.", "react tw")
    )
    kit = "".join(slot(k, n, i, True) for k, n, i, _ in KIT)
    say = json.dumps({k: x for k, _, _, x in KIT}, ensure_ascii=False)
    return f"""<section class="sec" id="javab"><h2>جواب</h2><p class="since">هم‌بنیان‌گذار، از شهریور ۱۴۰۵ تا امروز</p><p class="lead">یه تیم هوش مصنوعی برای کسب‌وکارها. این‌ها رو دوتایی ساختیم:</p>
<div class="cards six">{cards}</div>
<h3 class="sub3">با چی ساختیمش؟</h3><p class="lead noprint">روی هر کدوم بزنید تا بگه کجای جوابه.</p>
<div class="kit"><div class="groups"><div class="slots">{kit}</div></div><div class="say"><div class="bubble" aria-live="polite"><h3></h3><p></p><a href="#javab">کجای جواب؟</a></div><img src="a/javab-assistant-384.webp" width="384" height="384" alt=""></div></div><script type="application/json" id="say">{say}</script></section>"""


def cv(file, who, name, role, about, projects, work, more, edu, other, desc):
    nav = [("javab", "جواب"), ("projects", "پروژه‌ها"), ("work", "سابقه")] + ([("more", "فعالیت‌ها")] if more else []) + [("edu", "تحصیلات")]
    page(file, f"{name}، {role}", desc, f"""<div class="dark"><div class="w top"><div><h1>{name}</h1><strong>{role}</strong><p>{about}</p>{social(*LINKS[who])}<div class="acts noprint"><button class="btn" onclick="print()">ذخیره‌ی رزومه (PDF)</button></div></div>
<div class="face">{photo(who, name)}<div class="face3d" data-scene="{who}"><img src="a/{who}-3d.png" width="900" height="1000" alt="{name} به شکل شخصیت ماینکرفت"></div></div></div></div>
<nav class="sub" aria-label="بخش‌های رزومه"><div class="w">{"".join(f'<a href="#{i}"{" class=on" if i == "javab" else ""}>{x}</a>' for i, x in nav)}</div></nav>
<main class="w cv">{javab()}
<section class="sec" id="projects"><h2>پروژه‌ها</h2>{projects}</section>
<section class="sec" id="work"><h2>سابقه</h2><div class="jobs">{work}</div></section>
{f'<section class="sec" id="more"><h2>فعالیت‌ها</h2><div class="cards">{more}</div></section>' if more else ""}
<section class="sec" id="edu">{edu}</section></main>
<div class="dark next-wrap noprint"><div class="w next"><h2>{other[1]}</h2><a class="btn" href="{other[0]}">دیدن رزومه</a></div></div>""")


AGENTS = [
    ("admin", "ادمین", "جواب مشتری رو می‌ده و سفارش می‌گیره."),
    ("secretary", "منشی", "نوبت می‌ده و یادآوری می‌کنه."),
    ("phone", "اپراتور تلفنی", "تلفن رو جواب می‌ده و پیغام می‌گیره."),
    ("accountant", "حسابدار", "فروش، هزینه، چک و انبار رو نگه می‌داره."),
    ("marketer", "بازاریاب", "به مشتری‌های قدیمی پیام می‌ده."),
]


def tag(i, who, name) -> str:
    return f'<button type="button" class="tag" data-tag="{i}" data-href="{who}.html" data-say="{SAY[who]}" aria-expanded="false">{name}</button>'


def founder(who, name, role, text, *tech) -> str:
    return f'<article><div class="who">{photo(who, name)}<div><h3>{name}</h3><b>{role}</b>{social(*LINKS[who], short=True)}</div></div><p>{text}</p>{chips(*tech)}<a class="btn" href="{who}.html">رزومه‌ی {name.split()[0]}</a></article>'


page("index.html", "علی و مهرشاد، هم‌بنیان‌گذاران جواب", "علی حسنی رنجبر و مهرشاد ارشد، هم‌بنیان‌گذاران جواب، یک تیم هوش مصنوعی برای کسب‌وکارها. معرفی، پروژه‌ها و رزومه‌ی هر دو.", f"""<div class="dark hero"><div class="w"><h1>علی و مهرشاد، هم‌بنیان‌گذاران جواب</h1>
<p>جواب یه تیم هوش مصنوعی برای کسب‌وکارهاست؛ چند تا ایجنت هماهنگ که ۲۴ ساعته و سریع کارها رو انجام می‌دن.</p>
<div class="acts"><a class="btn" href="ali.html">رزومه‌ی علی</a><a class="btn" href="mehrshad.html">رزومه‌ی مهرشاد</a></div></div>
<div class="stage" data-scene="both"><picture><source media="(max-width:900px)" srcset="a/both-m.png"><img src="a/both.png" width="1600" height="640" alt="علی و مهرشاد به شکل شخصیت‌های ماینکرفت، دو طرف نشان جواب که از بلوک ساخته شده"></picture>{tag(0, "ali", "علی")}{tag(1, "mehrshad", "مهرشاد")}<div class="talk" aria-live="polite" hidden><p></p><a href="ali.html"></a></div></div></div>
<main><section class="w sec"><h2>چرا جواب رو ساختیم؟</h2><p class="why">چون می‌خواستیم هوش مصنوعی به کسب‌وکارهای سنتی ایران هم برسه؛ به مغازه‌ای که هنوز حسابش توی دفتره و صاحبش خودش جواب همه رو می‌ده.</p>
<ul class="team">{"".join(f'<li><img src="a/{i}-192.webp" width="192" height="192" alt="" loading="lazy"><b>{n}</b><span>{x}</span></li>' for i, n, x in AGENTS)}</ul></section>
<section class="w sec" style="padding-top:0"><h2>ما دو نفر</h2><div class="pair">
{founder("ali", "علی حسنی رنجبر", "برنامه‌نویس فول‌استک", "علوم کامپیوتر امیرکبیر می‌خونم. از سایت و اپ موبایل شروع کردم و الان جواب رو می‌سازم.", ("react", "React"), ("javascript", "JavaScript"), ("nodedotjs", "Node.js"), ("react", "React Native"))}
{founder("mehrshad", "مهرشاد ارشد", "برنامه‌نویس", "برق شریف می‌خونم. برای کارهای تکراری خودم ربات می‌ساختم، حالا برای کسب‌وکارها می‌سازم.", ("python", "Python"), ("cplusplus", "C++"), ("javascript", "JavaScript"), ("matlab", "MATLAB"))}</div></section>
<section class="w sec" style="padding-top:0"><h2>از اولین خط کد تا امروز</h2>
<ol class="path"><li><b>آخر شهریور ۱۴۰۵</b><h3>شروع</h3><p>اولین خط کد، و بعدش جواب به مشتری توی تلگرام و بله</p></li><li><b>آبان</b><h3>منشی و حسابدار</h3><p>نوبت‌دهی، ثبت فروش، هزینه و چک</p></li><li><b>آذر</b><h3>روی سرور</h3><p>جواب رفت روی اینترنت و به فروشگاه‌های اینترنتی وصل شد</p></li><li><b>دی</b><h3>پنج ایجنت</h3><p>تیم کامل شد، با سایت تازه</p></li></ol></section></main>
<section class="dark"><div class="w end"><img src="a/javab-assistant-384.webp" width="384" height="384" alt=""><div><h2>خود جواب رو ببینید</h2><p dir="ltr" style="text-align:right">javab.app</p></div><a class="btn" href="https://javab.app">رفتن به سایت جواب</a></div></section>""")

cv("ali.html", "ali", "علی حسنی رنجبر", "هم‌بنیان‌گذار جواب و برنامه‌نویس فول‌استک",
   "علوم کامپیوتر امیرکبیر می‌خونم. برای اینکه بفهمم محصول‌های بزرگ چطور کار می‌کنن، از چندتاشون یه نسخه‌ی کوچیک ساختم: فروشگاه، صرافی، پخش موسیقی. الان جواب رو می‌سازم.",
   '<div class="proj">'
   + project("NearMe", "اپ موبایل", "جاهای نزدیکت رو روی نقشه نشون می‌ده، با جست‌وجو و فیلتر.", ["React Native", "Expo"], repo("NearMe-application", ALI))
   + project("Alikala", "فروشگاه اینترنتی", "یه دیجی‌کالای کوچیک، با دسته‌بندی، سبد خرید و سفارش.", ["React", "JavaScript"], repo("Alikala-shop", ALI))
   + project("ALITEX", "صرافی", "قیمت لحظه‌ای ارزها، با خرید و فروش آزمایشی.", ["React", "JavaScript"], repo("ALITEX-exchange", ALI))
   + project("پخش آنلاین موسیقی", "پروژه‌ی دانشگاه", "شبیه Spotify، با کاربر عادی و ویژه و لیست پخش.", ["Java"], repo("AUT-spotify-project", ALI))
   + project("پایگاه داده‌ی کوچک", "پروژه‌ی دانشگاه", "داده رو ذخیره می‌کنه و درستیش رو می‌سنجه، بدون هیچ کتابخونه‌ی آماده.", ["Java"], repo("AUT-norooz-project", ALI))
   + project("پیستل", "سایت برند", "طراحی و ساخت سایت یه برند.", ["طراحی", "وب"]) + "</div>",
   job("از ۱۴۰۴", "توسعه‌دهنده‌ی وب و صفحه‌آرا", "مجله‌ی حلقه، دانشگاه امیرکبیر", "سایت مجله رو با React ساختم؛ مطلب‌های علمی از همون‌جا فرستاده و مدیریت می‌شن.")
   + job("۱۴۰۲ تا ۱۴۰۳", "عضو تیم برنامه‌نویسی", "سازگار، برنامه‌ی حسابداری", 'خطاهای برنامه‌ی ویندوزی رو پیدا و درست می‌کردم، با <bdi dir="ltr">.NET</bdi>.')
   + job("هم‌زمان با تحصیل", "دستیار آموزشی", "دانشگاه صنعتی امیرکبیر", "برنامه‌نویسی پیشرفته با استاد قطاری، و آنالیز ریاضی با استاد شمسی")
   + job("۱۴۰۳ تا ۱۴۰۴", "معلم خصوصی فیزیک", "دبیرستان نمونه دولتی جلال آل احمد"),
   card("دارای گواهی", "اکو", "دستیار اجرایی دبیر جوانان") + card("دارای گواهی", "انجمن صلح غرب آسیا", "عضو"),
   """<div class="two"><div><h2>تحصیلات</h2><dl><dt>از ۱۴۰۲</dt><dd>کارشناسی علوم کامپیوتر، دانشگاه صنعتی امیرکبیر</dd><dt>۱۳۹۹ تا ۱۴۰۲</dt><dd>دیپلم ریاضی فیزیک، علامه حلی ۳</dd><dt>کنکور ریاضی</dt><dd>رتبه‌ی ۸۹۲ کشوری</dd></dl></div>
<div><h2>زبان‌ها</h2><p class="lang">فارسی<span>زبان مادری</span></p><p class="lang">انگلیسی<span>روان</span></p><p class="lang">آلمانی<span>روان</span></p><p class="lang">عربی<span>روان</span></p><p class="lang">چینی<span>B1</span></p></div></div>""",
   ("mehrshad.html", "مهرشاد ارشد، هم‌بنیان‌گذار جواب"), "رزومه‌ی علی حسنی رنجبر، هم‌بنیان‌گذار جواب و برنامه‌نویس فول‌استک.")

cv("mehrshad.html", "mehrshad", "مهرشاد ارشد", "هم‌بنیان‌گذار جواب و برنامه‌نویس",
   "برق شریف می‌خونم. رزرو غذای دانشگاه، ددلاین‌ها، قطعی برق خونه: هر کاری که هی تکرار می‌شد رو دادم دست یه ربات. جواب همین کار رو برای کسب‌وکارها می‌کنه.",
   '<div class="proj">'
   + project("سمادیار", "ربات رزرو غذای شریف", "غذای دانشگاه رو خودش رزرو می‌کنه. باز شدن رزرو رو خبر می‌ده، با سلیقه و اعتبار هر نفر غذا انتخاب می‌کنه و از انتخاب‌های قبلیش یاد می‌گیره. همه‌ش توی یه مینی‌اپ یوزرفرندلی تلگرام.", ["JavaScript", "Telegram Mini App"], "https://t.me/SamadyarBot", "samadyar")
   + project("CW Autopilot", "دستیار درس‌های شریف", "فایل، تکلیف و نمره‌ی جدید رو خبر می‌ده، ددلاین‌ها رو یادآوری می‌کنه و تمرین رو از خود تلگرام تحویل می‌ده. برنامه‌ی هفتگی، امتحان‌ها و کارنامه هم توی مینی‌اپشه، که کسی مجبور نباشه با UI سایت دانشگاه سروکله بزنه.", ["Python", "JavaScript"], "https://t.me/CW_AutopilotBot", "cw-autopilot")
   + project("پاورچی", "ربات قطعی برق", "هر نیم ساعت برنامه‌ی خاموشی رو از «برق من» می‌گیره، ۶۰ و ۱۵ دقیقه قبلش توی گروه خانواده خبر می‌ده و قبل از رفتن برق، کامپیوتر رو خاموش می‌کنه که آسیب نبینه.", ["Python", "Telegram Bot API"], None, "powerchi")
   + '</div><div class="proj four">'
   + project("MorghSpicy", "شبیه‌ساز مدار، گروه سه‌نفره", "یه LTspice کوچیک که از صفر نوشتیم. مدار رو روی صفحه می‌کشی، معادله‌هاش رو حل می‌کنه و شکل موج رو نشون می‌ده.", ["C++", "SDL3"], repo("MorghSpicy"), "morghspicy")
   + project("پلیس، لای آژیر", "پردازش سیگنال", "صدای یه پلیس لای آژیر گم شده بود. فرکانس‌هاشون رو از هم جدا کردم تا حرفش فهمیده بشه.", ["MATLAB"], repo("voice-siren-separation-fft"))
   + project("تقویت‌کننده‌ی صدا", "طراحی مدار", "از صفر با ترانزیستور طراحیش کردم. اعوجاجش توی شبیه‌سازی ۰٫۰۰۷۴ درصد شد.", ["LTspice"], repo("Discrete-Audio-Amplifier"))
   + project("فیلتر فعال ۲۰ کیلوهرتز", "طراحی مدار، دونفره", "خطاش توی شبیه‌سازی کمتر از ۳ درصد شد.", ["LTspice", "Simulink"], repo("Analog-Filter-Design-and-ANC")) + "</div>",
   job("از شهریور ۱۴۰۵", "کارآموز پژوهشی", "آزمایشگاه دکتر آرش امینی، دانشگاه صنعتی شریف", "پردازش سیگنال و هوش مصنوعی؛ فعلاً دارم بهینه‌سازی محدب، یادگیری ماشین و یادگیری عمیق می‌خونم.")
   + job("از بهمن ۱۴۰۴", "دستیار آموزشی مدار و الکترونیک", "دانشگاه صنعتی شریف، دکتر فاطمی‌زاده و دکتر رجائیان", "کمک به گروه‌ها توی آزمایشگاه، و ساخت یه آزمایش مجازی برای کلاس‌های آنلاین"),
   "",
   """<div class="two"><div><h2>تحصیلات</h2><dl><dt>۱۴۰۳ تا ۱۴۰۷ (پیش‌بینی)</dt><dd>کارشناسی مهندسی برق، دانشگاه صنعتی شریف</dd><dt>معدل</dt><dd>۱۷٫۵۰ از ۲۰، و ۱۸٫۸۱ در درس‌های برق</dd><dt>کنکور ۱۴۰۳</dt><dd>رتبه‌ی ۲۹۵ کشوری ریاضی و فیزیک</dd></dl></div>
<div><h2>زبان‌ها</h2><p class="lang">فارسی<span>زبان مادری</span></p><p class="lang">انگلیسی<span>روان</span></p></div></div>""",
   ("ali.html", "علی حسنی رنجبر، هم‌بنیان‌گذار جواب"), "رزومه‌ی مهرشاد ارشد، هم‌بنیان‌گذار جواب و برنامه‌نویس.")
(OUT / "style.css").write_text(CSS, encoding="utf-8")
(OUT / "site.js").write_text(JS, encoding="utf-8")
