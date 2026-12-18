import asyncio, pathlib, functools, threading, http.server
from playwright.async_api import async_playwright
out = pathlib.Path(__file__).parent.parent/"site"
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
    def translate_path(self,p):
        t=super().translate_path(p)
        if not pathlib.Path(t).exists() and pathlib.Path(t+".html").exists(): return t+".html"
        return t
srv=http.server.ThreadingHTTPServer(("127.0.0.1",8766),functools.partial(Q,directory=str(out)))
threading.Thread(target=srv.serve_forever,daemon=True).start()
def lum(h):
    c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    c=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in c]; return .2126*c[0]+.7152*c[1]+.0722*c[2]
def cr(a,b):
    l=sorted([lum(a),lum(b)],reverse=True); return round((l[0]+.05)/(l[1]+.05),2)
for n,a,b in [("pine-text/bg","E9E5DA","141B17"),("ink/bg","D9D5CA","141B17"),("sage-label/bg","A9B7A2","141B17"),("sage/soft","A9B7A2","1A231E"),("clay/bg","E08A6E","141B17"),("clay/soft","E08A6E","1A231E"),("on-band/band","F0ECE2","22332A"),("lightsage/band","C6CEBC","22332A"),("btn dark/light","141B17","E9E5DA"),("tt/tile","A7ADA9","1C1F1E"),("amber/tile","FFB021","1C1F1E")]: print(n,cr(a,b))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for name,w,h in [("dark-desk",1440,900),("dark-mob",390,844)]:
            pg=await b.new_page(viewport={"width":w,"height":h},color_scheme="dark")
            await pg.goto("http://127.0.0.1:8766/"); await pg.evaluate("document.fonts.ready")
            await pg.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')"); await pg.wait_for_timeout(500)
            print(name,"overflow",await pg.evaluate("document.documentElement.scrollWidth-innerWidth"))
            await pg.screenshot(path=str(out.parent/f"{name}.png"),full_page=True)
        pg=await b.new_page(viewport={"width":1440,"height":900},color_scheme="light")
        await pg.goto("http://127.0.0.1:8766/"); await pg.evaluate("document.fonts.ready")
        await pg.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')"); await pg.wait_for_timeout(500)
        await pg.screenshot(path=str(out.parent/"light-desk.png"),full_page=True)
        await b.close()
asyncio.run(main()); srv.shutdown()
