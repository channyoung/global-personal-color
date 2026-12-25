# Whole-site look, as a proposal: neutral white ground (a tinted page shifts how colours read), one sans, no eyebrow line, no italic accent word, flat corners, clothes in the hero.
import glob,os,re,shutil,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from check import S; from clothes import *; from pins import hx,LEN
SRC='/home/claude/fypc/out/public'; DST='/home/claude/fypc/theme/public'; shutil.rmtree('/home/claude/fypc/theme',ignore_errors=True); shutil.copytree(SRC,DST)
V=[('--canvas:#F3EFE6','--canvas:#FFFFFF'),('--card:#FBF9F4','--card:#F5F5F3'),('--ink:#2B2420','--ink:#17161A'),('--ink-soft:#6E6156','--ink-soft:#53515A'),('--ink-faint:#9A9082','--ink-faint:#75737C'),('rgba(43,36,32,0.12)','rgba(23,22,26,0.14)'),('rgba(43,36,32,0.22)','rgba(23,22,26,0.28)')]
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
        s=s[:i]+HERO+s[e:]; s=s.replace('</style>','.rail-art{width:100%;height:auto;display:block;}h2,h3{letter-spacing:-.01em;}</style>',1); n+=1
    if s!=o: open(f,'w',encoding='utf-8').write(s)
print('home pages with rail',n)
