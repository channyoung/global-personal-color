# Whole-site look, run by build2.py on the finished pages: neutral white ground (a tinted page shifts how colours read), one sans, no eyebrow line, no italic accent word, flat corners, clothes in the hero.
import glob,os,re; from check import S; from clothes import *; from pins import hx,LEN
V=[('#F3EFE6','#FFFFFF'),('#FBF9F4','#F5F5F3'),('#2B2420','#17161A'),('#6E6156','#53515A'),('#9A9082','#75737C'),('rgba(43,36,32,0.12)','rgba(23,22,26,0.14)'),('rgba(43,36,32,0.22)','rgba(23,22,26,0.28)'),('rgba(43,36,32,','rgba(23,22,26,'),('/* Fraunces','/* Familjen Grotesk')]
pick=[('true-spring','Coral'),('light-spring','Peach'),('bright-spring','Clear Yellow'),('light-summer','Baby Blue'),('soft-summer','Dusty Rose'),('true-summer','Lavender'),('soft-autumn','Sage'),('true-autumn','Rust'),('deep-autumn','Forest'),('deep-winter','Burgundy'),('true-winter','Royal Blue'),('bright-winter','Hot Pink')]
def col(k,n): return next(hx(c) for c in S[k]['colors']+S[k]['neutrals'] if c.split('#')[0]==n)
KN=['knit','dress','shirt','coat','knit','dress','shirt','coat','knit','dress','shirt','coat']
HERO='<svg class="rail-art" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 800" aria-hidden="true" preserveAspectRatio="xMidYMin meet"><rect y="8" width="1000" height="13" fill="#B4AFA8"/>'+''.join(side(round(66+868*i/11),58,74,round(LEN[KN[i]]*.92)-(i%3)*24,col(k,n),KN[i]) for i,(k,n) in enumerate(pick))+'</svg>'
n=0
for f in glob.glob(DST+'/**/*',recursive=True):
    if not f.endswith(('.html','.css')): continue
    s=o=open(f,encoding='utf-8').read()
    for a,b in V: s=s.replace(a,b)
    s=re.sub(r"font-family:'Fraunces',\s*serif;(\s*)font-weight:[456]00",r"font-family:'Familjen Grotesk','Inter',sans-serif;\1font-weight:700",s); s=re.sub(r"'Fraunces',\s*serif","'Familjen Grotesk','Inter',sans-serif",s)
    s=s.replace('family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600','family=Familjen+Grotesk:wght@500;600;700')
    s=s.replace('letter-spacing:0.14em;text-transform:uppercase;','').replace('.eyebrow::before{content:"";width:16px;height:1px;background:var(--brand);}','').replace('h1 em{font-style:italic;font-weight:400;color:var(--brand);}','h1 em{font-style:normal;}')
    s=re.sub(r'border-radius:(1[0246]|9|20)px','border-radius:4px',s)
    if re.search(r'class="fan"',s):
        m=re.search(r'<div class="fan"[^>]*>',s); d=0; i=m.start()
        for t in re.finditer(r'<div\b|</div>',s[i:]):
            d+=1 if t.group(0)!='</div>' else -1
            if d==0: e=i+t.end(); break
        s=s[:i]+HERO+s[e:]; s=s.replace('</style>','.rail-art{width:100%;height:auto;display:block;}h2,h3{letter-spacing:-.01em;}h2.serif{font-weight:700;}@media(max-width:480px){.tabs .tab{padding:15px 3px;letter-spacing:0;font-size:.74rem;}}</style>',1); n+=1
    if s!=o: open(f,'w',encoding='utf-8').write(s)
print('home pages with rail',n); assert n==7
# share image, 1200 x 630
from playwright.sync_api import sync_playwright
FT='/home/claude/fypc/f2/fontsource-variable-familjen-grotesk-6.0.0/package/files/familjen-grotesk-latin-wght-normal.woff2'
og='<rect y="30" width="1200" height="13" fill="#B4AFA8"/>'+''.join(side(round(70+1060*i/11),80,82,round(LEN[KN[i]]*.46)-(i%3)*16,col(k,n),KN[i]) for i,(k,n) in enumerate(pick))
open('/tmp/og.html','w').write(f'<!doctype html><meta charset=utf-8><style>@font-face{{font-family:Fa;src:url(file://{FT});font-weight:400 700}}body{{margin:0;background:#fff}}</style><svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630">{og}<text x="56" y="542" font-family="Fa" font-size="92" font-weight="700" letter-spacing="-3" fill="#17161A">Find Your Personal Color</text><text x="60" y="594" font-family="Fa" font-size="34" font-weight="500" fill="#53515A">12 season palettes and a free color quiz</text></svg>')
with sync_playwright() as p:
    b=p.chromium.launch(); q=b.new_page(viewport={'width':1200,'height':630}); q.goto('file:///tmp/og.html'); q.wait_for_timeout(150); q.screenshot(path=DST+'/images/og-image.png'); b.close()
