import asyncio, pathlib, functools, threading, http.server, re
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from playwright.async_api import async_playwright
root = pathlib.Path(__file__).parent; out = root.parent/"site"

# temporary favicon: "WM" outlined from Manrope 800 (swap when the logo arrives)
f = instantiateVariableFont(TTFont(out/"fonts"/"manrope.woff2"), {"wght": 800})
gs, cmap = f.getGlyphSet(), f.getBestCmap()
x, parts = 0, []
for ch in "WM":
    g = cmap[ord(ch)]; p = SVGPathPen(gs); gs[g].draw(p)
    parts.append(f'<path transform="translate({x} 0)" d="{p.getCommands()}"/>'); x += gs[g].width
cap = f["OS/2"].sCapHeight; s = 52/x
(out/"favicon.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#26382E"/><g fill="#F0ECE2" transform="translate(6 {32+cap*s/2:.2f}) scale({s:.5f} -{s:.5f})">{"".join(parts)}</g></svg>')

class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
    def translate_path(self, p):
        t = super().translate_path(p)
        if not pathlib.Path(t).exists() and pathlib.Path(t+".html").exists(): return t+".html"
        return t
srv = http.server.ThreadingHTTPServer(("127.0.0.1",8765), functools.partial(Q, directory=str(out)))
threading.Thread(target=srv.serve_forever, daemon=True).start()

def lum(h):
    c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    c=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in c]
    return .2126*c[0]+.7152*c[1]+.0722*c[2]
def cr(a,b):
    l=sorted([lum(a),lum(b)],reverse=True); return (l[0]+.05)/(l[1]+.05)
for n,a,b in [("sage/canvas","53634F","F0ECE2"),("sage/soft","53634F","E5E0D5"),("clay/canvas","9D5038","F0ECE2"),("lightsage/pine","C6CEBC","26382E"),("canvas/clay","F0ECE2","9D5038"),("ink/canvas","252A2B","F0ECE2")]:
    print(n, round(cr(a,b),2))

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        # icons and share image
        pg = await b.new_page(viewport={"width":180,"height":180})
        await pg.goto("http://127.0.0.1:8765/404"); await pg.set_content('<style>body{margin:0}</style><img src="/favicon.svg" width=180 height=180>'); await pg.wait_for_timeout(500)
        await pg.screenshot(path=str(out/"apple-touch-icon.png"))
        pg = await b.new_page(viewport={"width":1200,"height":630})
        await pg.goto("http://127.0.0.1:8765/")
        await pg.add_style_tag(content=".header{display:none}.hero{height:630px;min-height:0;grid-template-columns:1.25fr .75fr}.actions,.lead{display:none}h1{font-size:104px!important}.hero-art{min-height:0}")
        await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(300)
        await pg.screenshot(path=str(out/"og.png"))
        errs=[]
        for name,w,h in [("desk",1440,900),("mob",390,844),("tiny",320,640)]:
            pg = await b.new_page(viewport={"width":w,"height":h})
            pg.on("console", lambda m: errs.append(m.text) if m.type=="error" else None)
            for path in ["","privacy","terms"]:
                r = await pg.goto("http://127.0.0.1:8765/"+path); await pg.evaluate("document.fonts.ready")
                await pg.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')"); await pg.wait_for_timeout(400)
                ov = await pg.evaluate("document.documentElement.scrollWidth-innerWidth")
                broken = await pg.evaluate("[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src)")
                print(name, "/"+path, r.status, "overflow",ov, "broken",broken)
                if path=="" and name!="tiny": await pg.screenshot(path=str(root/f"{name}.png"), full_page=True)
        print("console errors", errs)
        await b.close()
asyncio.run(main())

for f_ in out.glob("*.html"):
    for href in re.findall(r'(?:href|src)="(/[^"#]*)', f_.read_text()):
        t = out/href.lstrip("/")
        if not (t.exists() or t.with_suffix(".html").exists() or href=="/"): print("missing", f_.name, href)
srv.shutdown()
