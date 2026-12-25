import math, random, shutil, pathlib

root = pathlib.Path(__file__).parent
out = root.parent / "site"
nm = root / "node_modules"
for d in ["fonts", "brand"]:
    (out / d).mkdir(parents=True, exist_ok=True)

FONTS = {
    "manrope.woff2": "@fontsource-variable/manrope/files/manrope-latin-wght-normal.woff2",
    "newsreader.woff2": "@fontsource-variable/newsreader/files/newsreader-latin-wght-normal.woff2",
    "newsreader-italic.woff2": "@fontsource-variable/newsreader/files/newsreader-latin-wght-italic.woff2",
    "plexmono.woff2": "@fontsource/ibm-plex-mono/files/ibm-plex-mono-latin-400-normal.woff2",
}
for k, v in FONTS.items():
    shutil.copy(nm / v, out / "fonts" / k)

# ---------- artwork (original, generated) ----------
def smooth_closed(pts):
    n = len(pts)
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(n):
        p0, p1, p2, p3 = pts[i-1], pts[i], pts[(i+1) % n], pts[(i+2) % n]
        c1 = (p1[0]+(p2[0]-p0[0])/6, p1[1]+(p2[1]-p0[1])/6)
        c2 = (p2[0]-(p3[0]-p1[0])/6, p2[1]-(p3[1]-p1[1])/6)
        d += f"C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return d + "Z"

def topo(name, w, h, centers, rings, step, color, opacity, seed):
    rnd = random.Random(seed)
    paths = []
    for cx, cy in centers:
        ph = [rnd.uniform(0, 6.28) for _ in range(3)]
        for r in range(1, rings+1):
            R = r*step
            pts = []
            for i in range(28):
                a = i/28*2*math.pi
                k = 1 + .17*math.sin(2*a+ph[0]+r*.11) + .09*math.sin(3*a+ph[1]-r*.17) + .045*math.sin(5*a+ph[2]+r*.23)
                pts.append((cx+R*k*math.cos(a), cy+R*k*math.sin(a)*.72))
            paths.append(f'<path d="{smooth_closed(pts)}"/>')
    (out/"brand"/name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice" fill="none" stroke="{color}" stroke-opacity="{opacity}" stroke-width="1">{"".join(paths)}</svg>')

topo("topo-light.svg", 1200, 800, [(1050, 120)], 16, 34, "#53634F", .22, 4)
topo("topo-dark.svg", 1200, 600, [(160, 540), (1120, 40)], 13, 36, "#C6CEBC", .16, 9)

def ridge(base, amp, seed, peaks):
    rnd = random.Random(seed)
    pts = []
    for i in range(0, 801, 10):
        y = base
        for px, ph, pw in peaks:
            y -= ph*max(0, 1-abs(i-px)/pw)**1.25
        y += rnd.uniform(-amp, amp)
        pts.append((i, y))
    return "M0 1000 L" + " L".join(f"{x} {y:.1f}" for x, y in pts) + " L800 1000Z"

def ridge_svg(P):
    a = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 1000" preserveAspectRatio="xMidYMax slice">',
         f'<rect width="800" height="1000" fill="{P[0]}"/>', f'<circle cx="560" cy="300" r="78" fill="{P[1]}"/>']
    a.append(f'<path fill="{P[2]}" d="{ridge(640, 4, 1, [(170,190,260),(470,120,220),(700,170,240)])}"/>')
    a.append(f'<path fill="{P[3]}" d="{ridge(720, 5, 2, [(330,300,250),(520,170,190),(60,120,200)])}"/>')
    a.append(f'<path fill="{P[4]}" d="{ridge(800, 5, 3, [(110,170,260),(640,190,300)])}"/>')
    a.append(f'<path fill="{P[5]}" d="{ridge(890, 4, 5, [(360,90,330),(800,120,260)])}"/>')
    a.append(f'<path fill="{P[6]}" d="M352 1000C392 952 476 946 458 912C444 888 392 884 404 866C410 857 430 853 444 850L448 850C436 855 422 860 424 868C428 884 492 892 498 920C506 954 450 970 448 1000Z"/>')
    return "".join(a) + '</svg>'
(out/"brand"/"ridgeline-dark.svg").write_text(ridge_svg(["#1B2520","#C4694B","#2E3E35","#5E5645","#3A4B3F","#0F1612","#CFC9BA"]))

art = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 1000" preserveAspectRatio="xMidYMax slice">',
       '<rect width="800" height="1000" fill="#E5E0D5"/>',
       '<circle cx="560" cy="300" r="78" fill="#9D5038"/>']
art.append(f'<path fill="#C6CEBC" d="{ridge(640, 4, 1, [(170,190,260),(470,120,220),(700,170,240)])}"/>')
art.append(f'<path fill="#A89A80" d="{ridge(720, 5, 2, [(330,300,250),(520,170,190),(60,120,200)])}"/>')
art.append(f'<path fill="#53634F" d="{ridge(800, 5, 3, [(110,170,260),(640,190,300)])}"/>')
art.append(f'<path fill="#26382E" d="{ridge(890, 4, 5, [(360,90,330),(800,120,260)])}"/>')
# winding road
art.append('<path fill="#F0ECE2" d="M352 1000C392 952 476 946 458 912C444 888 392 884 404 866C410 857 430 853 444 850L448 850C436 855 422 860 424 868C428 884 492 892 498 920C506 954 450 970 448 1000Z"/>')
art.append('</svg>')
(out/"brand"/"ridgeline.svg").write_text("".join(art))

# First Light tile: sunrise
(out/"brand"/"first-light.svg").write_text(
 '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2E2A45"/><stop offset=".5" stop-color="#A9505A"/><stop offset=".8" stop-color="#E58B55"/><stop offset="1" stop-color="#F5C27A"/></linearGradient></defs>'
 '<rect width="800" height="500" fill="url(#s)"/><circle cx="400" cy="380" r="105" fill="#FBE3B0"/><path d="M0 385L150 355L260 378L400 400L560 362L680 380L800 358V500H0Z" fill="#3A2733"/></svg>')
# Tuner tile: needle gauge, charcoal and muted green
ticks = []
for i in range(-20, 21):
    a = math.radians(-90 + i*2.7)
    r1 = 270 if i % 5 == 0 else 288
    c = "#C6CEBC" if i == 0 else "#7D8B78"
    ticks.append(f'<line x1="{400+r1*math.cos(a):.1f}" y1="{420+r1*math.sin(a):.1f}" x2="{400+305*math.cos(a):.1f}" y2="{420+305*math.sin(a):.1f}" stroke="{c}" stroke-width="{4 if i%5==0 else 2}"/>')
(out/"brand"/"truenote.svg").write_text(
 '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" preserveAspectRatio="xMidYMid slice"><rect width="800" height="500" fill="#202423"/>' + "".join(ticks) +
 '<line x1="400" y1="420" x2="400" y2="132" stroke="#C6CEBC" stroke-width="3"/><circle cx="400" cy="420" r="14" fill="#C6CEBC"/></svg>')

(out/"brand"/"first-light.svg").unlink()  # not launching yet

(out/"brand"/"truenote.svg").unlink()

# ---------- pages ----------
EMAIL = "contact@wildmeridianusa.com"
BASE = "https://wildmeridianusa.com"

def page(path, title, desc, body, extra_head=""):
    canon = BASE + ("/" if path == "index" else f"/{path}")
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#F0ECE2" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#141B17" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{BASE}/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/manrope.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/newsreader.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/styles.css">{extra_head}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="header"><div class="wrap bar">
<a class="wordmark" href="/">Wild Meridian</a>
<nav aria-label="Main"><a href="/#apps">Apps</a><a href="/#about">About</a><a href="/#contact">Contact</a></nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="footer"><div class="wrap">
<div class="fgrid">
<div><p class="wordmark">Wild Meridian</p><p class="ftag">Independent by nature.</p><p>An independent American company.<br>Nashville, Tennessee.</p></div>
<nav aria-label="Footer"><a href="/#apps">Apps</a><a href="/#about">About</a><a href="/#contact">Contact</a><a href="/privacy">Privacy</a><a href="/terms">Terms</a></nav>
</div>
<p class="legal">© <span id="y">2026</span> Wild Meridian, LLC. All rights reserved.</p>
</div></footer>
<script src="/year.js" defer></script>
</body>
</html>
'''
    (out/f"{path}.html").write_text(html)

ORG = '<script type="application/ld+json">{"@context":"https://schema.org","@type":"Organization","name":"Wild Meridian","legalName":"Wild Meridian, LLC","url":"https://wildmeridianusa.com","email":"contact@wildmeridianusa.com","foundingDate":"2026","address":{"@type":"PostalAddress","addressLocality":"Nashville","addressRegion":"TN","addressCountry":"US"}}</script>'

# To add an app: add an entry. Set "url" once its own site exists and the link appears.
APPS = [
 {"hidden": True, "name": "First Light", "art": "first-light.svg", "cat": "Lifestyle", "status": "In development", "tag": "A better way to begin.",
  "desc": "An alarm and morning routine app that helps you wake up with intention, build better habits and make more of each day.", "url": "", "alt": "A sun rising over a dark horizon"},
 {"name": "TrueNote", "art": None, "cat": "Music", "status": "In development", "tag": "Tune. Practice. Create.",
  "desc": "A musician’s toolkit in one app: a tuner for ten instruments, an idea recorder that finds the key and chords, songwriting, Nashville number charts, a chord library, a metronome and a stage mode for the gig.", "url": "https://gettruenote.com", "alt": ""},
]
import shutil
shutil.copy('assets/truenote-icon.webp', out/'brand'/'truenote-icon.webp')
cards = ""
for a in [x for x in APPS if not x.get("hidden")]:
    link = f'<a class="more" href="{a["url"]}" rel="noopener">Visit {a["name"]} <span aria-hidden="true">→</span></a>' if a["url"] else ""
    cards += f'''<article class="app">
{('<img src="/brand/'+a["art"]+'" alt="'+a["alt"]+'" width="800" height="500" loading="lazy">') if a["art"] else '<img class="icon" src="/brand/truenote-icon.webp" alt="TrueNote app icon: a row of vertical bars forming a sound wave, with the center bar in mint green" width="440" height="440" loading="lazy">'}
<div><p class="meta"><span>{a["cat"]}</span><span class="status">{a["status"]}</span></p>
<h3>{a["name"]}</h3>
<p class="tag">{a["tag"]}</p>
<p>{a["desc"]}</p>{link}</div>
</article>'''

VALUES = [("Independence","Choose your own path."),("Curiosity","Look beyond the familiar."),("Craftsmanship","Make things worth making."),("Purpose","Move forward with intention.")]
vals = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k,v in VALUES)

home = f'''<section class="hero">
<div class="hero-copy">
<p class="label">An independent American company</p>
<h1>Built on <em>curiosity.</em></h1>
<p class="lead">We build thoughtful products, meaningful brands and independent businesses for a life well lived.</p>
<p class="actions"><a class="btn" href="#apps">Explore our apps</a><a class="more" href="#about">Our story <span aria-hidden="true">→</span></a></p>
<p class="place"><span>Nashville, Tennessee</span><span>Est. 2026</span></p>
</div>
<div class="hero-art"><picture><source media="(prefers-color-scheme: dark)" srcset="/brand/ridgeline-dark.svg"><img src="/brand/ridgeline.svg" alt="Illustration of layered mountain ridges, a red clay sun and a winding road" width="800" height="1000" fetchpriority="high"></picture></div>
</section>

<section id="apps" class="section"><div class="wrap">
<p class="label">01 / Our apps</p>
<div class="split"><h2>Good ideas.<br>Many directions.</h2><p>Different products, one shared belief in making things better. Here is what we’re building first.</p></div>
<div class="apps">{cards}</div>
</div></section>

<section id="about" class="section about"><div class="wrap">
<p class="label">02 / Our story</p>
<div class="split"><h2>Independent by nature.<br><em>Intentional by design.</em></h2>
<div><p>Wild Meridian was born from a spirit of exploration, shaped by the landscapes of Texas, Alabama and Tennessee.</p>
<p>Wild is the freedom to explore. Meridian is the purpose to move somewhere meaningful. We build with both.</p></div></div>
<dl class="values">{vals}</dl>
<ul class="coords" aria-label="Places that shaped us">
<li><b>San Antonio</b> 29.4241° N, 98.4936° W</li>
<li><b>Austin</b> 30.2672° N, 97.7431° W</li>
<li><b>Nashville</b> 36.1627° N, 86.7816° W</li>
</ul>
</div></section>

<section id="contact" class="section contact"><div class="wrap">
<p class="label">03 / Contact</p>
<h2>Good things lie ahead.</h2>
<p>For partnerships, product questions or simply a good conversation, we’d love to hear from you.</p>
<p><a class="btn light" href="mailto:{EMAIL}">Email {EMAIL}</a></p>
</div></section>'''

page("index", "Wild Meridian | An Independent American Company",
     "Wild Meridian is an independent company based in Nashville, Tennessee, building thoughtful apps, meaningful brands and businesses that challenge the ordinary.", home, ORG)

def doc(title, sections):
    s = "".join(f"<h2>{h}</h2><p>{p}</p>" for h,p in sections)
    return f'<section class="section"><div class="wrap prose"><p class="label">Draft, pending review</p><h1>{title}</h1><p>Last updated December 14, 2026.</p>{s}</div></section>'

mail = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
page("privacy", "Privacy Policy | Wild Meridian", "How the Wild Meridian website handles information.", doc("Privacy Policy", [
 ("Scope", "This policy covers wildmeridianusa.com, run by Wild Meridian, LLC in Nashville, Tennessee. Each of our apps will publish its own privacy policy describing that app."),
 ("What this site collects", "This site has no accounts, forms, advertising or analytics scripts, and we do not set cookies."),
 ("Hosting", "The site is hosted by Netlify, which processes technical request data such as IP addresses to deliver and protect it."),
 ("Email", "If you email us, we receive your address and whatever you send, and use it to respond."),
 ("Questions", f"To ask about or delete information you have sent us, email {mail}.")]))
page("terms", "Terms of Use | Wild Meridian", "Terms for using the Wild Meridian website.", doc("Terms of Use", [
 ("Using this site", "This website provides general information about Wild Meridian, LLC and its products. Please use it lawfully and do not interfere with its operation."),
 ("Ownership", "The Wild Meridian name, design, text and artwork on this site belong to Wild Meridian, LLC or its licensors."),
 ("Products in development", "Descriptions of unreleased apps may change. They are not a promise of any feature or release date."),
 ("No warranty", "The site is provided as is, without warranties, to the extent the law allows."),
 ("Contact", f"Questions about these terms can be sent to {mail}.")]))
page("404", "Page not found | Wild Meridian", "That page could not be found.",
     '<section class="section"><div class="wrap prose"><p class="label">404</p><h1>Off the map.</h1><p>That page doesn’t exist.</p><p><a class="btn" href="/">Back home</a></p></div></section>',
     '<meta name="robots" content="noindex">')

(out/"styles.css").write_text('''@font-face{font-family:Manrope;src:url(/fonts/manrope.woff2) format("woff2");font-weight:200 800;font-display:swap}
@font-face{font-family:Newsreader;src:url(/fonts/newsreader.woff2) format("woff2");font-weight:200 800;font-display:swap}
@font-face{font-family:Newsreader;src:url(/fonts/newsreader-italic.woff2) format("woff2");font-weight:200 800;font-style:italic;font-display:swap}
@font-face{font-family:"IBM Plex Mono";src:url(/fonts/plexmono.woff2) format("woff2");font-display:swap}
:root{color-scheme:light dark;--band:#26382E;--on-band:#F0ECE2;--pine:#26382E;--canvas:#F0ECE2;--sandstone:#A89A80;--clay:#9D5038;--ink:#252A2B;--sage:#53634F;--light-sage:#C6CEBC;--border:#D0CBBE;--soft:#E5E0D5;
--sans:Manrope,system-ui,sans-serif;--serif:Newsreader,Georgia,serif;--mono:"IBM Plex Mono",ui-monospace,monospace;--pad:clamp(22px,6vw,88px)}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;scroll-padding-top:72px}
body{background:var(--canvas);color:var(--ink);font:400 clamp(16px,1.2vw,18px)/1.7 var(--sans);-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%}
a{color:inherit}
:focus-visible{outline:2px solid var(--clay);outline-offset:4px}
.footer :focus-visible,.contact :focus-visible{outline-color:var(--on-band)}
.skip{position:absolute;left:-999px;background:var(--pine);color:var(--canvas);padding:12px 18px;z-index:20}
.skip:focus{left:8px;top:8px}
.wrap{max-width:1440px;margin:0 auto;padding:0 var(--pad)}
.header{position:sticky;top:0;z-index:10;background:var(--canvas);border-bottom:1px solid var(--border);color:var(--pine)}
.bar{display:flex;justify-content:space-between;align-items:center;min-height:68px;gap:12px}
.wordmark{font-weight:800;font-size:15px;letter-spacing:.2em;text-transform:uppercase;text-decoration:none;white-space:nowrap}
.header nav{display:flex;gap:clamp(4px,3vw,36px)}
.header nav a{font-size:13.5px;font-weight:600;text-decoration:none;padding:12px 4px;background:linear-gradient(currentColor,currentColor) left calc(100% - 7px)/0 1px no-repeat;transition:background-size .25s}
.header nav a:hover{background-size:100% 1px}
h1,h2,h3{font-family:var(--serif);font-weight:400;color:var(--pine);line-height:1.04;letter-spacing:-.018em}
h1{font-size:clamp(54px,8vw,112px)}
h2{font-size:clamp(38px,4.6vw,64px)}
h3{font-size:clamp(30px,2.6vw,38px)}
em{font-style:italic}
.label,.meta,.place,.coords{font-family:var(--mono);font-size:11.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--sage)}
.hero{display:grid;grid-template-columns:1.15fr .85fr;min-height:calc(100svh - 69px);max-width:1440px;margin:0 auto}
.hero-copy{display:flex;flex-direction:column;justify-content:center;padding:56px var(--pad);background:url(/brand/topo-light.svg) center/cover}
.hero h1{margin:22px 0 28px}
.lead{font-size:clamp(18px,1.6vw,22px);max-width:34ch}
.actions{display:flex;flex-wrap:wrap;gap:16px 32px;align-items:center;margin-top:36px}
.btn{display:inline-block;background:var(--pine);color:var(--canvas);text-decoration:none;font-weight:700;font-size:14px;padding:16px 26px;overflow-wrap:anywhere;transition:background .2s}
.btn:hover{background:var(--clay)}
.btn.light{background:var(--on-band);color:var(--band)}
.btn.light:hover{background:var(--light-sage)}
.more{display:inline-block;font-weight:700;font-size:14px;text-decoration:none;border-bottom:1px solid var(--clay);padding:8px 0 4px}
.place{display:flex;flex-wrap:wrap;gap:8px 36px;margin-top:64px}
.hero-art{position:relative;min-height:420px}
.hero-art img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:bottom}
.section{padding:clamp(68px,9vw,132px) 0;border-top:1px solid var(--border)}
.split{display:grid;grid-template-columns:1.3fr 1fr;gap:32px 64px;margin:22px 0 clamp(44px,5vw,72px);align-items:end}
.split p+p{margin-top:16px}
.apps{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:56px 40px}
.app img{width:100%;height:auto;aspect-ratio:8/5;object-fit:cover}
.meta{display:flex;justify-content:space-between;gap:12px;padding:16px 0;border-bottom:1px solid var(--border);margin-bottom:22px}
.status{color:var(--clay)}
.tag{font-family:var(--serif);font-style:italic;font-size:22px;margin:8px 0 12px;color:var(--pine)}
.app p:last-of-type{max-width:52ch}
.app .more{margin-top:18px}
@media(min-width:861px){.app:only-child{display:grid;grid-template-columns:1.25fr 1fr;gap:56px;align-items:center}}
.app img.icon{aspect-ratio:1;max-width:440px;width:100%;border-radius:22%;object-fit:cover;border:1px solid var(--border)}
.tile{aspect-ratio:1;max-width:440px;width:100%;border-radius:22%;background:#1C1F1E;color:#F4F1EA;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;border:1px solid var(--border)}
.tn{font-weight:800;font-size:clamp(40px,6.4vw,76px);letter-spacing:-.035em;line-height:1}
.tn i{font-style:normal;color:#FFB021}
.tt{font-family:var(--mono);font-size:clamp(9px,1.1vw,12px);letter-spacing:.16em;text-transform:uppercase;color:#A7ADA9;white-space:nowrap}
@media(min-width:861px){.app:only-child{grid-template-columns:minmax(0,440px) 1fr;gap:clamp(40px,7vw,104px)}}
@media(max-width:860px){.tile,.app img.icon{margin:0 auto;display:block}}
.about{background:var(--soft)}
.values{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid var(--sandstone)}
.values div{padding:28px 24px 28px 0}
.values div+div{padding-left:24px;border-left:1px solid var(--sandstone)}
dt{font-family:var(--serif);font-size:28px;color:var(--pine)}
.coords{list-style:none;display:flex;flex-wrap:wrap;gap:10px 44px;border-top:1px solid var(--sandstone);padding-top:24px}
.coords b{font-weight:400;color:var(--pine);margin-right:8px}
.contact{background:var(--band) url(/brand/topo-dark.svg) center/cover;color:var(--on-band);border:0}
.contact h2{color:var(--on-band);margin:22px 0 20px}
.contact .label{color:var(--light-sage)}
.contact p+p{margin-top:28px;max-width:52ch}
.footer{background:var(--band);color:var(--on-band);padding:64px 0 36px;border-top:1px solid var(--sage);font-size:15px}
.fgrid{display:flex;flex-wrap:wrap;justify-content:space-between;gap:36px}
.ftag{font-family:var(--serif);font-style:italic;font-size:24px;margin:14px 0 8px}
.footer nav{display:flex;flex-wrap:wrap;gap:4px 28px;align-self:flex-start}
.footer nav a{text-decoration:none;padding:8px 0}
.footer nav a:hover{text-decoration:underline;text-underline-offset:5px}
.legal{margin-top:48px;font-size:13px;color:var(--light-sage)}
.prose{max-width:820px;min-height:56vh}
.prose h1{font-size:clamp(46px,6vw,76px);margin:18px 0}
.prose h2{font-size:30px;margin:40px 0 10px}
.prose .btn{margin-top:24px}
@media(max-width:860px){
.hero,.split{grid-template-columns:1fr}
.hero{min-height:0}
.hero-art{min-height:0;height:100vw;max-height:520px}
.place{margin-top:40px}
.values{grid-template-columns:1fr 1fr}
.values div:nth-child(3){border-left:0;padding-left:0}
}
@media(max-width:380px){.bar{flex-wrap:wrap;padding-top:12px}.values{grid-template-columns:1fr}.values div{padding-left:0!important;border-left:0!important}.btn{max-width:100%;padding-left:16px;padding-right:16px}}
@media(max-width:420px){.wordmark{font-size:12.5px;letter-spacing:.14em}.header nav a{font-size:12.5px}}
@media(prefers-color-scheme:dark){
:root{--canvas:#141B17;--pine:#E9E5DA;--ink:#D9D5CA;--sage:#A9B7A2;--border:#2B3830;--soft:#1A231E;--sandstone:#4C5949;--clay:#E08A6E;--band:#22332A}
.hero-copy{background-image:url(/brand/topo-dark.svg)}
.hero-art img{filter:none}
.tile,.app img.icon{border-color:#33403A}
}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important}}
''')
(out/"year.js").write_text("document.getElementById('y').textContent=new Date().getFullYear();\n")
(out/"robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
(out/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{BASE}/{p}</loc></url>" for p in ["","privacy","terms","bright-and-early/","bright-and-early/privacy"]) + "</urlset>")
(out/"_headers").write_text("/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: DENY\n/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n")
(out.parent/"netlify.toml").write_text('[build]\n  publish = "site"\n')
