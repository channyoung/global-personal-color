# ---- policy pages
from privacy_text import T as PT, G as GU, A as AU, M as ML
from info_text import I as INFO, X, DATE
def doc(path,title,desc,h1,parts,upd=''):
    b=f'    <main class="wrap"><div class="article-header"><h1 class="serif">{h1}</h1>{f"<div class=article-meta>{upd}</div>" if upd else ""}</div><div class="article-body">'+''.join(f'<h2>{a}</h2><p>{x}</p>' if a else f'<p class="lead">{x}</p>' for a,x in parts)+'</div></main>'
    wr(path[1:],shell(path,title,desc,b,kind='website',ld={"@type":"WebPage","name":h1,"url":B+path,"inLanguage":"en"},crumb=h1))
doc('/en/about.html','About Us | Find Your Personal Color','Who runs Find Your Personal Color, how the free quizzes work, how the palettes are made, and how the site is paid for.','About this site',[
 ('','Find Your Personal Color is an independent website that helps you work out which colors suit you, without booking an appointment first.'),
 ('What you can do here','Take the <a href="/en/precision/">12-season quiz</a> or the shorter four-question version, then read the palette for your result. Each of the <a href="/en/seasons/">12 season pages</a> lists named colors with hex codes, colors to be careful with, wardrobe swaps, outfit combinations and notes on makeup, hair and jewelry.'),
 ('How the quiz works','The 12-season quiz scores three things: warm or cool, light or deep, and bright or soft. Your scores become a point on a map of the seasons, and the closest season is your result. It is simple arithmetic, and it only knows what you tell it.'),
 ('How the photo tool works','The photo tool averages the color in the middle of your picture and suggests one of four seasons. Lighting changes the result a lot, so treat it as a hint. The picture is processed on your own device and is never uploaded.'),
 ('How the palettes are made','We choose the colors for each season by hand and check them against each other for warmth, depth and clarity, so that a Soft palette really is softer than a Bright one. Screens differ, so compare with real fabric before you buy anything expensive.'),
 ('What we do not claim','Color analysis is a styling tradition with several competing systems. It is not a science, and no quiz can replace a mirror and daylight. If you love a color that is not on your list, wear it.'),
 ('How the site is paid for','The quizzes and guides are free. We plan to cover the costs with advertising. Advertisers have no say in the palettes or the guides.'),
 ('Corrections','If something is wrong or unclear, write to <a href="mailto:%s">%s</a> and we will look at it.'%(ML,ML))])
doc('/en/contact.html','Contact Us | Find Your Personal Color','How to reach Find Your Personal Color with questions, corrections, privacy requests or ideas for new color guides.','Contact',[
 ('','Write to <a href="mailto:%s">%s</a>. A real person reads the messages.'%(ML,ML)),
 ('Questions about your season','Tell us your quiz result, the season you were expecting, and two or three colors that people compliment you on. That is usually enough to point you to the right palette. Please do not send photos of your face. We do not need them.'),
 ('Corrections','If a color, translation or explanation looks wrong, send the page address and a short note about what you noticed.'),
 ('Privacy','For privacy requests, please read the <a href="/en/privacy.html">privacy policy</a> first, since most answers are there.')])
doc('/en/terms.html','Terms of Service | Find Your Personal Color','The rules for using Find Your Personal Color: what the results mean, what you may reuse, and what we are not responsible for.','Terms of service',[
 ('What the results are','Quiz results, photo results and palettes are styling suggestions for general information. They are not professional, medical or cosmetic advice. Please patch-test makeup and hair products and follow their instructions.'),
 ('Using the site','You may use the quizzes and guides for yourself, free of charge. Please do not try to break the site, overload it, or copy it as a whole.'),
 ('Saving and sharing','You are welcome to download palette cards for personal use and to share them on social media with a link back to the page. Selling them, or removing our name from them, is not allowed.'),
 ('Links and ads','Some pages link to other websites or may show advertising. We do not control those sites and are not responsible for what they offer.'),
 ('No guarantee','We try to keep everything accurate and online, but we cannot promise that the site is free of mistakes or always available. As far as the law allows, we are not liable for decisions you make based on a result, such as clothing or hair color purchases.'),
 ('Changes','We may update these terms when the site changes. The date at the top shows the latest version.'),
 ('Contact','Questions about these terms: <a href="mailto:%s">%s</a>'%(ML,ML))],'Last updated: December 26, 2026')
doc('/en/privacy.html','Privacy Policy | Find Your Personal Color','What Find Your Personal Color collects, what stays on your device, and how analytics, advertising and cookies work on this site.','Privacy policy',[
 ('What we do not collect','There is no account, and we never ask for your name or email to use the site. Your quiz answers are worked out inside your browser and are not sent to us.'),
 ('Photos and camera','If you use the photo tool, the picture is processed on your own device. We do not upload it, store it or see it.'),
 ('What stays in your browser','We save your cookie choice in your browser so that we do not have to ask on every page.'),
 ('Analytics','If you accept cookies, we use Google Analytics to count visits, see which pages are read, and see how often each quiz result comes up. Google Analytics collects information such as your approximate location, device and pages visited. If you reject cookies, or have not chosen yet, no analytics cookies are set and Google only receives basic signals without cookies, such as that a page was opened. See <a href="%s">how Google uses information from sites that use its services</a>.'%GU),
 ('Advertising','We use or plan to use Google AdSense. Google and its partners may use cookies to show ads based on your visits to this and other websites. You can turn off personalized advertising in <a href="%s">Google Ads Settings</a>. Visitors in the European Economic Area, the UK and Switzerland are asked for consent before such cookies are used.'%AU),
 ('Fonts','Our fonts load from Google Fonts, so your browser connects to Google servers to fetch them.'),
 ('Changing your mind','Clear this site\'s data in your browser and the cookie banner will come back. You can also block cookies in your browser settings, and the quizzes will still work.'),
 ('Children','This site is for a general audience. We do not knowingly collect personal information from children under 13.'),
 ('Contact','Privacy questions: <a href="mailto:%s">%s</a>'%(ML,ML))],'Last updated: December 26, 2026')
for l,(h1,upd,parts) in PT.items(): # other languages: keep their page shell, replace the one-line text
    b1,b2,eea,c1,c2=X[l]; parts=list(parts); assert 'adssettings' in parts[3][1]; parts[3]=(parts[3][0],parts[3][1]+eea); parts.insert(2,(b1,b2)); parts.insert(len(parts)-1,(c1,c2))
    s=rd(f'{l}/privacy.html'); m=re.search(r'<main class="wrap card-panel">\s*<h2>.*?</h2>\s*<p>.*?</p>',s,re.S); assert m,l
    wr(f'{l}/privacy.html',s.replace(m.group(0),f'<main class="wrap card-panel" style="text-align:left">\n        <h1 class="serif" style="font-weight:700;font-size:1.7rem;line-height:1.25;margin:0 0 10px">{h1}</h1>\n        <p>{upd}</p>\n'+''.join(f'        <h2 style="font-size:1.05rem;margin:26px 0 8px">{a}</h2>\n        <p>{x}</p>\n' for a,x in parts)))
for l,pg in INFO.items(): # about, contact and terms were one or two sentences long
    for name,(desc,h1,parts) in pg.items():
        q=f'{l}/{name}.html'; s=rd(q); m=re.search(r'<main class="wrap card-panel">\s*<h2>.*?</h2>.*?(?=\s*<a href="/%s/" class="btn")'%l,s,re.S); assert m,q
        s=s.replace(m.group(0),f'<main class="wrap card-panel" style="text-align:left">\n        <h1 class="serif" style="font-weight:700;font-size:1.7rem;line-height:1.25;margin:0 0 10px">{h1}</h1>\n'+(f'        <p>{DATE[l]}</p>\n' if name=='terms' else '')+''.join((f'        <h2 style="font-size:1.05rem;margin:26px 0 8px">{a}</h2>\n' if a else '')+f'        <p>{x}</p>\n' for a,x in parts))
        s,n=re.subn(r'(<meta name="description" content=").*?(">)',lambda m:m.group(1)+E(desc)+m.group(2),s,count=1); assert n==1,q; wr(q,s)
# ---- English home and guides: point to the new pages
for p in glob.glob(P+'/en/index.html')+glob.glob(P+'/en/guide/*.html'):
    p=os.path.relpath(p,P); s=rd(p); a='<a href="/en/guide/">Guide</a>\n            <a href="/en/about.html">'; assert s.count(a)==1,p; wr(p,s.replace(a,'<a href="/en/seasons/">12 Seasons</a>\n            '+a))
L=lambda ks:', '.join(f'<a href="/en/seasons/{k}.html">{S[k]["name"]}</a>' for k in ks)
for a,ks in (('Taylor Swift, Blake Lively &middot; Bright peach, coral',ORDER[0:3]),('Margot Robbie, Elle Fanning &middot; Soft lavender, sky blue',FAM[1][2]),('Zendaya, Jennifer Lopez &middot; Rich khaki, burgundy',FAM[2][2]),('Anne Hathaway, Dua Lipa &middot; Crisp black, navy',FAM[3][2])): sub('en/index.html',a,L(ks))
sub('en/index.html','4 Seasons at a glance','4 seasons, 12 palettes')
sub('en/index.html','<p><a href="/en/guide/" style="color:var(--brand);font-weight:600;text-decoration:none;">','<p><a href="/en/precision/" style="color:var(--brand);font-weight:600;text-decoration:none;">Take the detailed 12-season quiz &rarr;</a></p>\n            <p><a href="/en/guide/" style="color:var(--brand);font-weight:600;text-decoration:none;">')
sub('en/guide/index.html','<div class="wrap article-grid">\n','''<div class="wrap article-grid">
            <a class="article-card" href="/en/seasons/">
                <span class="tag tag-basic">12 Seasons</span>
                <h3>The 12 Color Seasons, With a Palette for Each</h3>
                <p>From Light Spring to Bright Winter: named colors, wardrobe swaps, outfit formulas and makeup for all twelve seasons.</p>
            </a>
            <a class="article-card" href="/en/precision/">
                <span class="tag tag-basic">Free quiz</span>
                <h3>Which of the 12 Seasons Are You?</h3>
                <p>17 short questions about your skin, eyes, hair and clothes. The result comes with a full palette.</p>
            </a>
''')
exec(open(H+'/compare.py').read()); VS=compare_pages()
import guides; guides.run(P,rd,wr,art,TODAY)
import guides_ko; guides_ko.run(P,rd,wr,art,TODAY)
import guides_ja; guides_ja.run(P,rd,wr,art,TODAY)
# ---- other languages: no celebrities sorted into seasons, only the colors
LABEL={'ko':'네 계절 한눈에 보기','ja':'4つの季節','es':'Las 4 estaciones','zh':'四个季节','de':'Die vier Jahreszeiten','pt':'As 4 estações'}
for l,t in LABEL.items():
    q=f'{l}/index.html'; s=rd(q); s,n=re.subn(r'(<div class="srow">.*?<strong>[^<]*</strong><span>)[^<]*? (?:&middot;|·) ([^<]+</span>)',lambda m:m.group(1)+m.group(2),s); assert n==4,(l,n); assert s.count('4 Seasons at a glance')==1; wr(q,s.replace('4 Seasons at a glance',t))
# ---- reading times: the old labels said 4 to 7 minutes for articles that take about two
FMT={'en':('{} min read',220,0),'ko':('읽는 시간 {}분',500,1),'ja':('読了時間 {}分',500,1),'es':('{} min de lectura',220,0),'zh':('阅读时间 {}分钟',400,1),'de':('Lesezeit {} Min.',220,0),'pt':('{} min de leitura',220,0)}; times=0
for l,(f,rate,cjk) in FMT.items():
    pat=re.escape(f).replace(r'\{\}',r'\d+'); mins={}
    for p in glob.glob(f'{P}/{l}/guide/*.html'):
        if p.endswith('index.html'): continue
        q=os.path.relpath(p,P); s=rd(q); b=html.unescape(re.sub(r'<[^>]+>',' ',s[s.index('article-body'):s.index('cta-card">')])); n=len(re.sub(r'\s','',b)) if cjk else len(b.split()); mins[os.path.basename(p)]=m=max(1,round(n/rate)); s2,c=re.subn(r'(article-meta">)'+pat,lambda x:x.group(1)+f.format(m),s); assert c==1,q; wr(q,s2); times+=1
    s=rd(f'{l}/guide/index.html')
    for fn,m in mins.items(): s,c=re.subn(r'(href="%s">(?:(?!</a>).)*?class="meta">)%s'%(re.escape(fn),pat),lambda x:x.group(1)+f.format(m),s,flags=re.S); assert c>=1,(l,fn,c)
    wr(f'{l}/guide/index.html',s)
s=rd('ko/guide/index.html'); seen=set() # three cards were listed twice
def once(m): h=re.search(r'href="([^"]+)"',m.group(0)).group(1); d=h in seen; seen.add(h); return '' if d else m.group(0)
wr('ko/guide/index.html',re.sub(r'[ \t]*<a class="article-card".*?</a>\n?',once,s,flags=re.S))
# two Korean tools had no visit counting and no cookie banner
K=rd('ko/index.html'); GA=re.search(r'    <!-- Google tag \(gtag\.js\) with Consent Mode v2 -->.*?</script>\s*<script>.*?</script>\n',K,re.S).group(0); CB=K[K.index('    <div id="consent-banner"'):K.index('</body>')]
if '<script src=' in CB: CB=re.sub(r'\s*<script src=.*?</script>','',CB,flags=re.S)
for q in ('ko/precision/index.html','ko/draping/index.html'): sub(q,'</head>',GA+'</head>'); sub(q,'</body>',CB+'</body>')
# ---- phones: section padding wiped out the side margins, so text touched the screen edge
for l in FMT:
    q=f'{l}/index.html'; h=rd(q); assert h.count('</style>')>=1; i=h.index('</style>'); wr(q,h[:i]+'    @media (max-width:1128px){.wrap.hero,.wrap.block,.wrap.section,section.wrap,div.wrap.guide-grid{padding-left:24px;padding-right:24px;}}\n    '+h[i:])
    q=f'{l}/guide/guide.css'; wr(q,rd(q)+'\n/* keep side margins on phones, line the breadcrumb up with the page */\n.wrap.crumb{margin:28px auto 0;}\n@media (max-width:1128px){.wrap.article-header,.wrap.article-body,.wrap.guide-hero,.wrap.article-grid,.related,.cta-card{padding-left:24px;padding-right:24px;}}\nhtml[lang=de] h1{hyphens:auto;overflow-wrap:break-word;}\n.related .article-card h3{text-align:left;margin:0 0 10px;font-size:1.08rem;}\n')
for q in ('ko/precision/index.html','ko/draping/index.html'): h=rd(q); i=h.index('</style>'); wr(q,h[:i]+'    @media (max-width:700px){.intro{padding-left:24px;padding-right:24px;}}\n    '+h[i:])
# ---- files for search engines and ads
new=['/en/seasons/','/en/precision/','/ja/precision/','/zh/precision/']+VS+[f'/en/seasons/{k}.html' for k in ORDER]; s=rd('sitemap.xml'); assert not any(B+u in s for u in new)
add='\n  <!-- 12-season palettes and quiz (English) -->\n'+''.join(f'  <url>\n    <loc>{B}{u}</loc>\n    <lastmod>{TODAY}</lastmod>\n  </url>\n' for u in new)
for u in ['/en/','/en/guide/','/en/about.html','/en/contact.html','/en/terms.html']+[f'/{l}/privacy.html' for l in FMT]+[f'/{l}/{n}.html' for l in INFO for n in ('about','contact','terms')]+[f'/{l}/guide/'+os.path.basename(x) for l in ('en','ko') for x in glob.glob(f'{P}/{l}/guide/*.html') if not x.endswith('index.html')]+[f'/{l}/' for l in LABEL]+['/ko/guide/']:
    s,c=re.subn(r'(<loc>%s</loc>\s*<lastmod>)[^<]+'%re.escape(B+u),r'\g<1>'+TODAY,s); assert c==1,u
wr('sitemap.xml',s.replace('</urlset>',add+'\n</urlset>')); wr('ads.txt','google.com, pub-7132160140100058, DIRECT, f08c47fec0942fa0\n')
# ---- pins used on the pages
os.makedirs(P+'/images/pins',exist_ok=True)
from PIL import Image
for f in [f'{k}-palette' for k in ORDER]+[c['a']+'-or-'+c['b'] for c in CMP]: Image.open(f'/home/claude/fypc/pins2/{f}.png').convert('RGB').save(f'{P}/images/pins/{f}.jpg',quality=88,subsampling=0,optimize=True)
exec(open(H+'/wording.py').read())
exec(open(H+'/home_en.py').read())
exec(open(H+'/quizpage.py').read())
exec(open(H+'/ja_pages.py').read())
exec(open(H+'/zh_pages.py').read())
for l in ('ko','en','ja','es','de','pt','zh'): sub(f'{l}/index.html','overflow-x:auto;}','overflow-x:auto;overflow-y:hidden;}')  # no stray scroll bar beside the tabs
# ---- language links: every page that exists in all seven languages lists all seven (de and pt were missing, guides had none)
LG=['ko','en','ja','es','zh','de','pt']; every=[f for f in sorted(os.path.relpath(x,P+'/en') for x in glob.glob(P+'/en/**/*.html',recursive=True)) if all(os.path.exists(f'{P}/{l}/{f}') for l in LG) and f!='precision/index.html']; assert len(every)==20,every
for f in every:
    u=re.sub(r'index\.html$','',f); block=''.join(f'\n    <link rel="alternate" hreflang="{h}" href="{B}/{l}/{u}">' for h,l in [(l,l) for l in LG]+[('x-default','en')])
    for l in LG:
        q=f'{l}/{f}'; s=re.sub(r'\n[ \t]*<link rel="alternate" hreflang=[^>]*>','',rd(q)); s,n=re.subn(r'<link rel="canonical"[^>]*>',lambda m:m.group(0)+block,s); assert n==1,q; wr(q,s)
print('pages with all seven language links',len(every)*7)
# ---- Cloudflare project
nf=shell('/404.html','Page not found | Find Your Personal Color','This page does not exist or has moved. Start again from the color quiz, the 12 season palettes or the guides on this site.','    <main class="wrap"><div class="article-header"><h1 class="serif">We could not find that page</h1></div><div class="article-body"><p>It may have moved. Try the <a href="/en/precision/">12-season quiz</a>, the <a href="/en/seasons/">season palettes</a> or the <a href="/en/guide/">guides</a>.</p></div></main>',crumb='Not found')
wr('404.html',re.sub(r'\s*<link rel="canonical"[^>]*>','',nf).replace('content="index, follow, max-image-preview:large"','content="noindex"'))
exec(open(H+'/theme.py').read(),{'DST':P})
# ---- menus and Korean text break between words, not inside them
fl=0
for f in glob.glob(P+'/**/*',recursive=True):
    if not f.endswith(('.html','.css')): continue
    s=o=open(f,encoding='utf-8').read()
    s=s.replace('footer .flinks a{color:var(--ink-soft);','footer .flinks a{display:inline-block;white-space:nowrap;color:var(--ink-soft);')
    if f.startswith(P+'/ko/') and f.endswith('.html'): s=s.replace('</head>','    <style>body{word-break:keep-all;overflow-wrap:break-word;}</style>\n</head>',1)
    if s!=o: open(f,'w',encoding='utf-8').write(s); fl+=1
print('line breaks fixed in',fl)
dirs=sorted('/'+os.path.relpath(os.path.dirname(f),P) for f in glob.glob(P+'/*/**/index.html',recursive=True))
wr('_redirects',''.join(f'{d} {d}/ 301\n{d}/ {d}/index.html 200\n' for d in dirs))
wr('_headers','/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n/images/*\n  Cache-Control: public, max-age=604800\n')
os.makedirs(O+'/worker',exist_ok=True)
open(O+'/worker/index.mjs','w').write('''// Runs for "/" only: sends each visitor to the home page in their language. Every other address is a plain file.
const LANGS = ['ko', 'en', 'ja', 'es', 'zh', 'de', 'pt'];
export function pick(header) {
  return (header || '').split(',').map(p => { const [t, q] = p.trim().split(';q='); return [t.slice(0, 2).toLowerCase(), q === undefined ? 1 : +q || 0]; }).sort((a, b) => b[1] - a[1]).map(p => p[0]).find(l => LANGS.includes(l)) || 'en';
}
export default {
  async fetch(req, env) {
    const u = new URL(req.url);
    if (u.pathname !== '/') return env.ASSETS.fetch(req);
    return new Response(null, {status: 302, headers: {location: `/${pick(req.headers.get('accept-language'))}/${u.search}`, vary: 'Accept-Language', 'cache-control': 'private, no-store'}});
  }
};
''')
open(O+'/wrangler.jsonc','w').write(json.dumps({'name':'findyourpersonalcolor','main':'worker/index.mjs','compatibility_date':'2026-12-01','assets':{'directory':'./public','binding':'ASSETS','html_handling':'none','not_found_handling':'404-page','run_worker_first':['/']},'workers_dev':False,'preview_urls':False,'observability':{'enabled':False}},indent=2)+'\n')
open(O+'/vercel.json','w').write('{"git":{"deploymentEnabled":false}}\n'); open(O+'/package.json','w').write(json.dumps({'name':'findyourpersonalcolor','private':True,'scripts':{'deploy':'wrangler deploy'},'devDependencies':{'wrangler':'4.177.0'}},indent=2)+'\n'); open(O+'/.gitignore','w').write('node_modules\n.wrangler\n')
n=[f for f in glob.glob(P+'/**/*',recursive=True) if os.path.isfile(f)]; print('files',len(n),'MB',round(sum(map(os.path.getsize,n))/1e6,1),'new pages',len(new),'reading times fixed',times)
