"""Klarsteg Social – Bildgenerator (1080x1350, Feed 4:5).
Rendert jede Vorlage aus posts.json mit Headless-Chrome (Playwright)."""
import json, sys, pathlib, base64
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).parent
F = ROOT / "node_modules/@fontsource"

def font(face, path, weight):
    return f"@font-face{{font-family:'{face}';src:url('file://{F/path}') format('woff2');font-weight:{weight};font-display:block}}"

FONTS = "\n".join([
    font("Sora", "sora/files/sora-latin-400-normal.woff2", 400),
    font("Sora", "sora/files/sora-latin-600-normal.woff2", 600),
    font("Sora", "sora/files/sora-latin-700-normal.woff2", 700),
    font("Sora", "sora/files/sora-latin-ext-400-normal.woff2", 400),
    font("Sora", "sora/files/sora-latin-ext-600-normal.woff2", 600),
    font("Sora", "sora/files/sora-latin-ext-700-normal.woff2", 700),
    font("Plex", "ibm-plex-sans/files/ibm-plex-sans-latin-400-normal.woff2", 400),
    font("Plex", "ibm-plex-sans/files/ibm-plex-sans-latin-500-normal.woff2", 500),
    font("Plex", "ibm-plex-sans/files/ibm-plex-sans-latin-600-normal.woff2", 600),
    font("Plex", "ibm-plex-sans/files/ibm-plex-sans-latin-ext-400-normal.woff2", 400),
    font("Plex", "ibm-plex-sans/files/ibm-plex-sans-latin-ext-500-normal.woff2", 500),
    font("Plex", "ibm-plex-sans/files/ibm-plex-sans-latin-ext-600-normal.woff2", 600),
])

def logo(bg="#1B4252", fg="#EEF4F5"):
    return f'''<svg viewBox="0 0 120 120" width="64" height="64"><rect width="120" height="120" rx="28" fill="{bg}"/><path d="M60 60L60 26M60 60L89.4 43M60 60L89.4 77M60 60L60 94M60 60L30.6 77M60 60L30.6 43" stroke="{fg}" stroke-width="5" stroke-linecap="round"/><circle cx="60" cy="26" r="8" fill="{fg}"/><circle cx="89.4" cy="43" r="7" fill="{fg}"/><circle cx="89.4" cy="77" r="8" fill="{fg}"/><circle cx="60" cy="94" r="7" fill="{fg}"/><circle cx="30.6" cy="77" r="7.5" fill="{fg}"/><circle cx="30.6" cy="43" r="6.5" fill="{fg}"/><circle cx="60" cy="60" r="15" fill="#6FD0C1"/></svg>'''

def img64(name):
    return "data:image/png;base64," + base64.b64encode((ROOT / "wien" / name).read_bytes()).decode()

BASE_CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden}
body{background:#F7F6F2;color:#0F2833;font-family:'Plex',sans-serif;-webkit-font-smoothing:antialiased;position:relative}
.top{position:absolute;left:84px;right:84px;top:76px;display:flex;align-items:center;justify-content:space-between;z-index:5}
.brand{display:flex;align-items:center;gap:20px;font-family:'Sora';font-weight:600;font-size:40px;letter-spacing:-.5px}
.tag{font-family:'Sora';font-weight:600;font-size:21px;letter-spacing:3px;text-transform:uppercase;padding:13px 24px;border-radius:999px;background:#E6F5F2;color:#1D7468;border:1px solid #BFE6DF}
.copy{position:absolute;left:84px;right:84px;top:218px;z-index:5}
.eyebrow{font-family:'Sora';font-weight:600;font-size:22px;letter-spacing:3.5px;text-transform:uppercase;color:#1D7468;display:flex;align-items:center;gap:16px;margin-bottom:34px}
.eyebrow:before{content:"";width:44px;height:3px;border-radius:3px;background:#6FD0C1}
h1{font-family:'Sora';font-weight:700;font-size:86px;line-height:1.04;letter-spacing:-3px}
h1 em{font-style:normal;color:#3FA89A;display:block}
.sub{margin-top:34px;font-size:32px;line-height:1.42;color:#465A63;max-width:860px}
.city{position:absolute;left:0;right:0;bottom:0;height:640px;overflow:hidden;z-index:1}
.city img{position:absolute;bottom:-20px;height:700px;width:auto}
.city:after{content:"";position:absolute;inset:0;background:linear-gradient(#F7F6F2 0%,rgba(247,246,242,.0) 34%,rgba(247,246,242,0) 70%,rgba(247,246,242,.55) 100%)}
.card{position:absolute;left:84px;bottom:92px;z-index:6;background:rgba(255,255,255,.80);backdrop-filter:blur(18px);border:1px solid rgba(255,255,255,.9);border-radius:32px;padding:30px 38px;box-shadow:0 24px 60px rgba(15,40,51,.16),0 2px 6px rgba(15,40,51,.06)}
.card .k{font-family:'Sora';font-weight:600;font-size:20px;letter-spacing:2.5px;text-transform:uppercase;color:#566970}
.card .v{font-family:'Sora';font-weight:700;font-size:58px;letter-spacing:-1.5px;margin-top:6px;color:#13303D}
.card .v small{font-size:28px;font-weight:600;color:#465A63;letter-spacing:0}
.card .n{font-size:24px;color:#465A63;margin-top:6px}
.foot{position:absolute;right:84px;bottom:110px;z-index:6;font-family:'Sora';font-weight:600;font-size:24px;color:#13303D;background:rgba(255,255,255,.80);backdrop-filter:blur(18px);padding:16px 26px;border-radius:999px;border:1px solid rgba(255,255,255,.9);box-shadow:0 12px 30px rgba(15,40,51,.12)}
/* dark */
body.dark{background:#13303D;color:#EEF4F5}
body.dark h1{color:#FFFFFF}
body.dark h1 em{color:#6FD0C1}
body.dark .sub{color:#B9CDD3}
body.dark .eyebrow{color:#6FD0C1}
body.dark .tag{background:rgba(111,208,193,.12);color:#6FD0C1;border-color:rgba(111,208,193,.35)}
body.dark .city{left:56px;right:56px;bottom:56px;height:560px;border-radius:40px}
body.dark .city:after{background:linear-gradient(rgba(19,48,61,.0) 55%,rgba(19,48,61,.35) 100%)}
body.dark .card{left:96px;bottom:96px}
body.dark .foot{right:96px;bottom:112px}
/* compare */
.bars{position:absolute;left:84px;right:84px;top:640px;z-index:6;display:flex;flex-direction:column;gap:26px}
.bar{background:#fff;border:1px solid rgba(15,40,51,.10);border-radius:28px;padding:30px 36px;box-shadow:0 12px 34px rgba(15,40,51,.08)}
.bar .row{display:flex;justify-content:space-between;align-items:baseline}
.bar .l{font-family:'Sora';font-weight:600;font-size:28px}
.bar .p{font-family:'Sora';font-weight:700;font-size:48px;letter-spacing:-1px}
.bar .track{height:22px;border-radius:999px;background:#EEF4F5;margin-top:20px;overflow:hidden}
.bar .fill{height:100%;border-radius:999px}
.bar .note{font-size:22px;color:#566970;margin-top:14px}
.fine{position:absolute;left:84px;right:84px;bottom:64px;z-index:6;font-size:19px;color:#566970;line-height:1.4}
/* list */
.list{position:absolute;left:84px;right:84px;top:700px;z-index:6;background:rgba(255,255,255,.86);backdrop-filter:blur(18px);border:1px solid rgba(255,255,255,.95);border-radius:36px;padding:38px 44px;box-shadow:0 24px 60px rgba(15,40,51,.14)}
.li{display:flex;gap:26px;align-items:flex-start;padding:18px 0;border-bottom:1px solid rgba(15,40,51,.08)}
.li:last-child{border-bottom:0}
.li b{flex:0 0 52px;height:52px;border-radius:16px;background:#13303D;color:#6FD0C1;font-family:'Sora';font-weight:700;font-size:26px;display:flex;align-items:center;justify-content:center}
.li span{font-size:30px;line-height:1.35;color:#0F2833;padding-top:6px}
"""

def page(p):
    cls = p.get("style", "light")
    dark = cls == "dark"
    city = ""
    if p.get("img"):
        pos = p.get("imgpos", "center")
        city = f'<div class="city"><img src="{img64(p["img"])}" style="{pos}"></div>'
    card = ""
    if p.get("card"):
        c = p["card"]
        card = f'<div class="card"><div class="k">{c["k"]}</div><div class="v">{c["v"]}</div>' + (f'<div class="n">{c["n"]}</div>' if c.get("n") else "") + "</div>"
    foot = f'<div class="foot">{p.get("foot","klarsteg.at")}</div>' if p.get("foot", "klarsteg.at") else ""
    extra = p.get("extra", "")
    lg = logo("#1B4252" if not dark else "#1B4252", "#EEF4F5")
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}{BASE_CSS}{p.get('css','')}</style></head>
<body class="{cls}">
<div class="top"><div class="brand">{lg}<span>klarsteg</span></div><div class="tag">{p['tag']}</div></div>
<div class="copy"><div class="eyebrow">{p['eyebrow']}</div><h1>{p['h1']}</h1>{('<p class="sub">'+p['sub']+'</p>') if p.get('sub') else ''}</div>
{city}{extra}{card}{foot}
</body></html>"""

def main(woche, out):
    """woche: Pfad zur Wochen-Datei (generator/wochen/JJJJ-MM-TT.json), out: Zielordner für die JPGs."""
    posts = json.loads(pathlib.Path(woche).read_text())
    out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True)
    tmp = ROOT / ".html"; tmp.mkdir(exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--force-color-profile=srgb"])
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        for p in posts:
            html = tmp / (p["file"] + ".html")
            html.write_text(page(p))
            pg.goto("file://" + str(html))
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(300)
            pg.screenshot(path=str(out / (p["file"] + ".jpg")), type="jpeg", quality=92)
            print("ok", p["file"])
        b.close()

if __name__ == "__main__":
    # Aufruf: cd generator && npm install && python3 render.py wochen/2026-11-17.json ../posts
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else str(ROOT.parent / "posts"))
