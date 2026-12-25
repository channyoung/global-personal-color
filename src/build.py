"""build.py: live site (repo main) + new English pages -> Cloudflare project in ../out. Nothing here touches the live site."""
import glob, html, json, os, re, shutil, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from check import S,ORDER; from clothes import *; from pins import nm,hx,order,rail,WALL
R='/home/claude/global-personal-color'; O='/home/claude/fypc/out'; P=O+'/public'; B='https://findyourpersonalcolor.com'; TODAY='2026-12-26'; E=html.escape
shutil.rmtree(O,ignore_errors=True); shutil.copytree(R,P,ignore=shutil.ignore_patterns('.git','*.sh')); H=os.path.dirname(os.path.abspath(__file__))
rd=lambda p:open(f'{P}/{p}',encoding='utf-8').read()
def wr(p,s): os.makedirs(os.path.dirname(f'{P}/{p}'),exist_ok=True); open(f'{P}/{p}','w',encoding='utf-8').write(s)
def sub(p,a,b,n=1): s=rd(p); assert s.count(a)==n,(p,s.count(a),a[:70]); wr(p,s.replace(a,b))
# ---- shell taken from a live English page, so header, analytics, consent and ads code stay identical
T=rd('en/guide/spring-warm-guide.html'); HEAD_TAIL=T[T.index('    <link rel="preconnect"'):T.index('</head>')].replace('<link rel="stylesheet" href="guide.css">','<link rel="stylesheet" href="/en/guide/guide.css">\n    <link rel="stylesheet" href="/en/seasons/season.css">')
HEADER=T[T.index('    <header class="wrap">'):T.index('    <div class="wrap crumb">')]; FOOT=T[T.index('    <footer class="wrap">'):]; TOP=T[:T.index('    <meta charset')]
ICON=re.search(r'\s*<link rel="icon"[^\n]*',rd('en/index.html')).group(0).strip()
FOOT=FOOT.replace('<a href="/en/guide/">Guide</a>','<a href="/en/seasons/">12 Seasons</a>\n            <a href="/en/guide/">Guide</a>')
def shell(path,title,desc,body,img='/images/og-image.png',kind='article',ld=None,crumb=''):
    assert len(title)<=65,(len(title),title); assert 70<=len(desc)<=165,(len(desc),desc); u=B+path
    ld=ld or {}; ld={"@context":"https://schema.org",**ld}
    return f'''{TOP}    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{E(title)}</title>
    <meta name="description" content="{E(desc)}">
    <link rel="canonical" href="{u}">
    <meta name="robots" content="index, follow, max-image-preview:large">
    <meta property="og:type" content="{kind}">
    <meta property="og:title" content="{E(title)}">
    <meta property="og:description" content="{E(desc)}">
    <meta property="og:url" content="{u}">
    <meta property="og:image" content="{B}{img}">
    <meta property="og:locale" content="en_US">
    <script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
    {ICON}
{HEAD_TAIL}</head>
<body>
{HEADER}    <div class="wrap crumb"><a href="/en/">Home</a> / {crumb}</div>
{body}
{FOOT}'''
lt=lambda h:' lt' if lum(h)>.88 else ''
def tile(c): h=hx(c); return f'<button type="button" class="{lt(h).strip()}" style="background:{h};color:{ink(h)}" data-hex="{h}">{E(nm(c))}<small>{h}</small></button>'
def blk(c,x=''): h=hx(c); return f'<span class="{(x+lt(h)).strip()}" style="background:{h};color:{ink(h)}">{E(nm(c))}</span>'
def art(k,uid): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 300 1000 900" role="img" aria-label="{S[k]["name"]} colors as clothes on a rail" preserveAspectRatio="xMidYMin slice"><rect y="300" width="1000" height="1200" fill="{WALL[k][0]}"/>{rail(k,labels=False,hook="#A8A49D",bar="#C9C4BC" if lum(WALL[k][0])<.4 else "#B4AFA8")}</svg>'
def dims(d): return '<div class="dims">'+''.join(f'<div><span>{a}</span><i><b style="left:{x}%"></b></i><span>{b}</span></div>' for (a,b),x in zip((('Cool','Warm'),('Deep','Light'),('Soft','Bright')),d))+'</div>'
COPY='<script>document.querySelectorAll(".pal button").forEach(b=>b.onclick=async()=>{const s=b.querySelector("small"),h=b.dataset.hex;try{await navigator.clipboard.writeText(h);s.textContent="Copied"}catch(e){s.textContent=h}setTimeout(()=>s.textContent=h,1200)})</script>'
for k in ORDER:
    s=S[k]; n=s['name']; path=f'/en/seasons/{k}.html'; img=f'/images/pins/{k}-palette.jpg'
    title=f'{n} Color Palette: Best Colors, Outfits and Makeup'; desc=f"{n} color palette with 18 named shades and hex codes, colors to avoid, easy wardrobe swaps, outfit ideas, makeup, hair and jewelry."
    pin='https://www.pinterest.com/pin/create/button/?url='+html.escape(__import__('urllib.parse').parse.quote(B+path,safe=''))+'&amp;media='+__import__('urllib.parse').parse.quote(B+img,safe='')+'&amp;description='+__import__('urllib.parse').parse.quote(f'{n} color palette')
    body=f'''    <main class="wrap">
    <section class="s-hero">
        <div>
            <h1>{E(n)} color palette</h1>
            <p class="sub">{E(s['tag'])}. Also called {E(s['alias'])}.</p>
            {dims(s['dims'])}
            <a class="s-btn" href="/en/precision/">Take the free 12-season quiz</a>
        </div>
        <div class="drape first">{art(k,'h')}</div>
    </section>
    <section class="s-sec s-two">
        <div><h2>What {E(n)} looks like</h2>{''.join(f'<p>{E(x)}</p>' for x in s['intro'])}</div>
        <div><h2>Signs this could be you</h2><ul>{''.join(f'<li>{E(x)}</li>' for x in s['signs'])}</ul></div>
    </section>
    <section class="s-sec">
        <h2>The {E(n)} colors</h2>
        <p>Tap a color to copy its hex code. Treat the codes as a guide, since screens and fabrics never match exactly.</p>
        <div class="lab">Neutrals for coats, trousers, shoes and bags</div><div class="pal">{''.join(map(tile,s['neutrals']))}</div>
        <div class="lab">Everyday colors for tops, knits and dresses</div><div class="pal">{''.join(map(tile,s['colors']))}</div>
        <div class="lab">Accents for small, strong touches</div><div class="pal">{''.join(map(tile,s['accents']))}</div>
    </section>
    <section class="s-sec">
        <h2>Four easy swaps</h2>
        {''.join(f'<div class="swap"><div class="c">{blk(a,"no")}{blk(b)}</div><p>{E(t)}</p></div>' for a,b,t in s['swaps'])}
    </section>
    <section class="s-sec">
        <h2>Colors to be careful with</h2>
        <div class="pal" style="grid-template-columns:repeat(4,1fr)">{''.join(map(tile,s['avoid']))}</div>
        <p>{E(s['why'])} If you love one of them, wear it away from your face.</p>
    </section>
    <section class="s-sec">
        <h2>Outfit formulas</h2>
        <div class="looks">{''.join(f'<div class="look"><h3>{E(t)}</h3><div class="c">{"".join(map(blk,cs))}</div><p>{E(x)}</p></div>' for t,cs,x in s['outfits'])}</div>
    </section>
    <section class="s-sec s-two">
        <div><h2>Makeup</h2><p>{E(s['makeup'])}</p><div class="lab">Lip colors to try</div><div class="pal" style="grid-template-columns:repeat(3,1fr)">{''.join(map(tile,s['lips']))}</div></div>
        <div><h2>Hair and jewelry</h2><p>{E(s['hair'])}</p><p>{E(s['metals'])}</p></div>
    </section>
    <section class="s-sec">
        <h2>Between two seasons?</h2>
        {''.join(f'<p><a href="/en/seasons/{c}.html"><strong>{E(n)} or {E(S[c]["name"])}</strong></a><br>{E(t)}</p>' for c,t in s['confuse'])}
    </section>
    <section class="s-sec savecard">
        <img src="{img}" width="1000" height="1500" loading="lazy" alt="{E(n)} color palette card with 15 named shades">
        <div><h2>Keep the palette on your phone</h2><p>{E(s['shop'])}</p><div class="row"><a class="s-btn" href="{img}" download="{k}-palette.jpg">Download the card</a><a class="s-btn line" href="{pin}" target="_blank" rel="noopener">Save to Pinterest</a></div></div>
    </section>
    <section class="s-sec s-faq">
        <h2>Questions about {E(n)}</h2>
        {''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in s['faq'])}
        <p class="s-note" style="margin-top:24px">Color analysis is a styling tradition, not a science. Names and borders differ between systems, so use this page as a starting point and trust what you see in a mirror by daylight.</p>
    </section>
    </main>
    {COPY}'''
    wr(path[1:],shell(path,title,desc,body,img,ld={"@type":"Article","headline":f"{n} color palette","description":desc,"image":B+img,"datePublished":TODAY,"dateModified":TODAY,"author":{"@type":"Organization","name":"Find Your Personal Color","url":B+"/en/about.html"},"publisher":{"@type":"Organization","name":"Find Your Personal Color"},"mainEntityOfPage":B+path,"inLanguage":"en"},crumb=f'<a href="/en/seasons/">12 Seasons</a> / {E(n)}'))
shutil.copy(H+'/season.css',P+'/en/seasons/season.css')
# ---- overview
FAM=[('Spring','Warm and clear. The three Springs differ in how light or how vivid they are.',ORDER[0:3]),('Summer','Cool and gentle. From pale to smoky.',['light-summer','true-summer','soft-summer']),('Autumn','Warm and earthy. From faded to very dark.',['soft-autumn','true-autumn','deep-autumn']),('Winter','Cool and strong. Dark, icy or electric.',['deep-winter','true-winter','bright-winter'])]
body='''    <main class="wrap">
    <section class="s-hero" style="padding-bottom:36px"><div><h1>The 12 color seasons</h1><p class="sub">The four classic seasons split into twelve when you also ask how light, how deep and how bright your coloring is.</p><a class="s-btn" href="/en/precision/">Take the free 12-season quiz</a></div><div><p style="color:var(--ink-soft);line-height:1.8;margin:0">Each season is described by three questions. Is the coloring warm or cool? Is it light or deep? Is it soft or bright? The answer that stands out most gives the season its first name, such as Light, Deep, Soft or Bright. When temperature stands out most, the season is called True.</p></div></section>
'''+''.join(f'<section class="s-sec"><h2>{f}</h2><p>{t}</p><div class="types">{"".join(f"""<a href="/en/seasons/{k}.html"><div class="drape">{art(k,"o"+k)}</div><strong>{S[k]["name"]}</strong><span>{S[k]["tag"]}</span></a>""" for k in ks)}</div></section>' for f,t,ks in FAM)+'''
    <section class="s-sec s-two"><div><h2>How to read a palette</h2><p>Start with the neutrals. They cover most of what you buy: coats, trousers, shoes and bags. When those match, almost any everyday color on the page will go with them.</p><p>Use the accents in small amounts, and keep difficult colors below the waist. The closer a color is to your face, the more it matters.</p></div><div><h2>Seasons next to each other</h2><p>Soft Autumn and Soft Summer are neighbors, and so are Deep Autumn and Deep Winter, Bright Winter and Bright Spring, and Light Spring and Light Summer. If you are unsure between two neighbors, the colors they share are always safe.</p><p>Not sure where to begin? <a href="/en/guide/warm-vs-cool-tone.html">Check whether you are warm or cool first</a>.</p></div></section>
    </main>'''
wr('en/seasons/index.html',shell('/en/seasons/','12 Color Seasons Explained, With Every Palette','See all 12 color seasons side by side, from Light Spring to Bright Winter, with a full palette, outfit ideas and wardrobe swaps for each one.',body,'/images/pins/soft-autumn-palette.jpg','website',{"@type":"CollectionPage","name":"The 12 color seasons","url":B+"/en/seasons/","inLanguage":"en"},'12 Seasons'))
# ---- quiz
data={k:{'name':S[k]['name'],'tag':S[k]['tag'],'intro':S[k]['intro'][0],'art':art(k,'r')} for k in ORDER}
body=f'''    <main class="wrap" id="quiz">
    <section style="text-align:center;padding:26px 0 30px;max-width:640px;margin:0 auto"><h1 class="serif" style="font-weight:500;font-size:clamp(2rem,5vw,3rem);line-height:1.1;letter-spacing:-.02em;margin:0 0 14px">Which of the 12 color seasons are you?</h1><p style="color:var(--ink-soft);margin:0">17 short questions about your skin, eyes, hair and the clothes you already own. It takes about three minutes, it is free, and your answers stay in your browser.</p></section>
    <div class="q-panel" id="q-start"><h2>Before you start</h2><p style="color:var(--ink-soft);margin:0 0 22px">Stand near a window with a bare face and tie back colored hair. If a question does not fit, choose "Somewhere in between".</p><button class="s-btn" id="q-go">Start the quiz</button></div>
    <div class="q-panel" id="q-ask" hidden><div class="q-bar"><i id="q-b"></i></div><div class="q-n"><span id="q-c"></span><button id="q-back">Back</button></div><h2 id="q-t" aria-live="polite"></h2><div class="q-a" id="q-a"></div></div>
    <div class="q-panel q-res" id="q-res" hidden><div class="drape" id="r-d"></div><h2 id="r-n"></h2><p id="r-t" style="font-weight:600;color:var(--ink)"></p><p id="r-i"></p><p id="r-x"></p><div class="row"><a class="s-btn" id="r-go" href="/en/seasons/">See your palette</a><button class="s-btn line" id="r-again">Start again</button></div></div>
    <section class="s-sec s-two"><div><h2>How the quiz decides</h2><p>Five questions measure warm against cool, six measure light against deep, and six measure bright against soft. Your three scores become a point on the season map, and the nearest season is your result.</p></div><div><h2>How far to trust it</h2><p>A quiz cannot see you, so the result depends on honest answers. Test it with two pieces of clothing near a window. An in-person draping session is still the most reliable method, and <a href="/en/guide/draping-vs-online-quiz.html">this guide explains the difference</a>.</p></div></section>
    <section class="s-sec"><h2>All 12 results</h2><div class="types">{''.join(f'<a href="/en/seasons/{k}.html"><strong>{S[k]["name"]}</strong><span>{S[k]["tag"]}</span></a>' for k in ORDER)}</div></section>
    </main>
    <script type="application/json" id="season-data">{json.dumps(data).replace('</','<\\/')}</script>
    <script src="/en/precision/quiz.js"></script>'''
wr('en/precision/index.html',shell('/en/precision/','Free 12-Season Color Analysis Quiz','Find your color season with 17 quick questions. Get one of 12 results, from Soft Autumn to Bright Winter, with a full palette. Free, no sign-up.',body,'/images/pins/soft-autumn-or-soft-summer.jpg','website',{"@type":"WebApplication","name":"12-season color analysis quiz","url":B+"/en/precision/","applicationCategory":"LifestyleApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"inLanguage":"en"},'12-season quiz')); shutil.copy(H+'/quiz.js',P+'/en/precision/quiz.js')
exec(open(H+'/build2.py').read())
