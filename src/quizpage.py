# The 12-type quiz page with every palette on one page. Used for Japanese and Chinese. Executed in build2.py before ja_pages.py.
import re as _r
JTCSS='''.jt{padding:34px 0 10px;border-top:1px solid var(--border);scroll-margin-top:12px;} .jt-h{display:grid;grid-template-columns:260px 1fr;gap:28px;align-items:center;margin:0 0 22px;} .jt .drape{aspect-ratio:10/8;} .jt h3{font-size:1.45rem;font-weight:700;margin:0 0 2px;} .jt p{margin:0 0 8px;} .jt .jt-a{font-size:.86rem;color:var(--ink-faint);} .jt .jt-t{font-weight:600;color:var(--ink);} .pal.sm{margin:0 0 18px;} .pal.sm button{min-height:74px;word-break:keep-all;overflow-wrap:anywhere;line-break:strict;} .jt dl{display:grid;grid-template-columns:auto 1fr;gap:6px 20px;margin:6px 0 24px;font-size:.95rem;} .jt dt{font-weight:600;} .jt dd{margin:0;color:var(--ink-soft);} .jt-nav{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin:8px 0 0;} .jt-nav strong{display:block;margin:0 0 6px;} .jt-nav a{display:block;padding:7px 0;color:var(--ink-soft);} @media(max-width:820px){.jt-h{grid-template-columns:1fr;gap:16px;} .jt .drape{aspect-ratio:10/6;} .jt-nav{grid-template-columns:1fr 1fr;} .pal.sm button{min-height:66px;font-size:.76rem;padding:9px 7px;}}'''
def quiz_page(l,J,X):
    """l: language folder, J: names, types and questions, X: every other text on the page"""
    JT=J.TYPE; jl=lambda k:JT[k][0]; name=lambda c:J.T(c.split('#')[0]); p=f'/{l}/precision/'; u=B+p
    def jtile(c):
        a=tile(c); b=a.replace(E(nm(c))+'<small>',J.TW(c.split('#')[0])+'<small>'); assert a!=b,c; return b
    jart=lambda k,i:art(k,i).replace(S[k]['name']+' colors as clothes on a rail',X['rail'].format(jl(k)))
    def jtype(k):
        n,al,tag,desc,hair,metal=JT[k]; s=S[k]; a,b,_=s['swaps'][0]; near=s['confuse'][0][0]; w=X['labels']
        return f'''<div class="jt" id="{k}"><div class="jt-h"><div class="drape">{jart(k,'q'+k)}</div><div><h3>{n}</h3><p class="jt-a">{al}</p><p class="jt-t">{tag}</p><p>{desc}</p></div></div>
        <div class="lab">{w[0]}</div><div class="pal sm">{''.join(map(jtile,s['neutrals']))}</div>
        <div class="lab">{w[1]}</div><div class="pal sm">{''.join(map(jtile,s['colors']))}</div>
        <div class="lab">{w[2]}</div><div class="pal sm">{''.join(map(jtile,s['lips']))}</div>
        <dl><dt>{w[3]}</dt><dd>{hair}</dd><dt>{w[4]}</dt><dd>{metal}</dd><dt>{w[5]}</dt><dd>{X['swap'].format(name(a),name(b))}</dd><dt>{w[6]}</dt><dd><a href="#{near}">{jl(near)}</a></dd></dl></div>'''
    body=f'''    <main class="wrap" id="quiz">
    <section style="text-align:center;padding:26px 0 30px;max-width:640px;margin:0 auto"><h1 class="serif" style="font-weight:700;font-size:clamp(1.7rem,4.6vw,2.6rem);line-height:1.3;letter-spacing:-.01em;margin:0 0 14px">{X['h1']}</h1><p style="color:var(--ink-soft);margin:0">{X['lead']}</p></section>
    <div class="q-panel" id="q-start"><h2>{X['before'][0]}</h2><p style="color:var(--ink-soft);margin:0 0 22px">{X['before'][1]}</p><button class="s-btn" id="q-go">{X['start']}</button></div>
    <div class="q-panel" id="q-ask" hidden><div class="q-bar"><i id="q-b"></i></div><div class="q-n"><span id="q-c"></span><button id="q-back">{X['back']}</button></div><h2 id="q-t" aria-live="polite"></h2><div class="q-a" id="q-a"></div></div>
    <div class="q-panel q-res" id="q-res" hidden><div class="drape" id="r-d"></div><h2 id="r-n"></h2><p id="r-t" style="font-weight:600;color:var(--ink)"></p><p id="r-i"></p><p id="r-x"></p><div class="row"><a class="s-btn" id="r-go" href="#types">{X['see']}</a><button class="s-btn line" id="r-again">{X['again']}</button></div></div>
    <section class="s-sec s-two"><div><h2>{X['how'][0]}</h2><p>{X['how'][1]}</p></div><div><h2>{X['trust'][0]}</h2><p>{X['trust'][1]}</p></div></section>
    <section class="s-sec" id="types"><h2>{X['types'][0]}</h2><p>{X['types'][1]}</p><nav class="jt-nav">{''.join(f'<div><strong>{f}</strong>'+''.join(f'<a href="#{k}">{jl(k).replace(f,"")}</a>' for k in ks)+'</div>' for f,_,_,ks in J.FAM)}</nav></section>
    {''.join(f'<section class="s-sec"><h2>{f}</h2><p>{X["fam"][f]}<br><a href="/{l}/guide/{g}-guide.html">{X["guide"].format(f)}</a></p>{"".join(map(jtype,ks))}</section>' for f,_,g,ks in J.FAM)}
    <p class="s-note" style="padding:0 0 40px">{X['note']}</p>
    </main>
    {COPY.replace('"Copied"','"'+X['copied']+'"')}
    <script type="application/json" id="season-data">{json.dumps({k:{'name':jl(k),'tag':JT[k][2],'intro':JT[k][3]} for k in ORDER},ensure_ascii=False).replace('</','<\\/')}</script>
    <script src="{p}quiz.js"></script>'''
    g=rd(f'{l}/guide/spring-warm-guide.html'); jh=g[:g.index('    <div class="wrap crumb">')]; jf=g[g.index('    <footer class="wrap">'):]; t,d=X['title'],X['desc']
    hd=jh[jh.index('    <link rel="preconnect"'):].replace('href="guide.css"',f'href="/{l}/guide/guide.css"').replace('</head>','    <link rel="stylesheet" href="/en/seasons/season.css">\n    <style>'+JTCSS+'</style>\n</head>',1)
    wr(p[1:]+'index.html',jh[:jh.index('    <meta charset')]+f'''    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{t}</title>
    <meta name="description" content="{d}">
    <link rel="canonical" href="{u}">
    <meta name="robots" content="index, follow, max-image-preview:large">
    <meta property="og:type" content="website">
    <meta property="og:title" content="{t}">
    <meta property="og:description" content="{d}">
    <meta property="og:url" content="{u}">
    <meta property="og:image" content="{B}/images/og-image.png">
    <meta property="og:locale" content="{X['locale']}">
    <script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"WebApplication","name":X['h1'],"url":u,"applicationCategory":"LifestyleApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":X['cur']},"inLanguage":l},ensure_ascii=False)}</script>
    {ICON}
'''+hd+f'    <div class="wrap crumb"><a href="/{l}/">{X["home"]}</a> / {X["crumb"]}</div>\n'+body+'\n'+jf)
    js=open(H+'/quiz.js',encoding='utf-8').read(); i,j=js.index('const Q = ['),js.index('const MAP'); js=js[:i]+'const Q = '+json.dumps(J.QUIZ,ensure_ascii=False,indent=1)+';\n'+js[j:]
    for a,b in ((js[:js.index('// 12-season quiz')],''),('// Same questions and map as the Korean version, plus an "in between" answer that scores nothing.',f'// {X["lang"]} version. Same axes, order and map as /en/precision/quiz.js.'),('`Question ${i + 1} of ${Q.length}`','`'+X['count']+'`'),("'Somewhere in between'","'"+X['mid']+"'"),(" $('r-d').innerHTML = s.art;"," $('r-d').innerHTML = document.querySelector('#' + k + ' .drape').innerHTML;")): assert js.count(a)==1 or not b,a; js=js.replace(a,b,1)
    i,j=js.index("    $('r-go').href"),js.index("    ev('quiz_complete'"); js=js[:i]+"    $('r-go').href = '#' + k; $('r-go').textContent = "+X['go']+"; $('r-x').innerHTML = `"+X['second']+"`;\n"+js[j:]; wr(p[1:]+'quiz.js',js)
