# Puts the rewritten English guides into the page shells. Run by build2.py before reading times are counted.
import re, html
from guides_a import basics; from guides_b import styling; from check import S, ORDER
def _hex(k,n):
    for f in ('neutrals','colors','accents','lips'):
        for c in S[k][f]:
            a,b=c.split('#')
            if a==n: return '#'+b
    raise KeyError((k,n))
def _ink(h):
    r,g,b=(int(h[i:i+2],16)/255 for i in (1,3,5)); f=lambda c:c/12.92 if c<=.03928 else ((c+.055)/1.055)**2.4
    L=.2126*f(r)+.7152*f(g)+.0722*f(b); return '#FFFFFF' if (1.05)/(L+.05)>=(L+.05)/(.0561) else '#17161A'
_chip=lambda n,h:f'<span class="chip" style="background:{h};color:{_ink(h)}">{html.escape(n)}</span>'
chips=lambda cs:' '.join(_chip(n,_hex(k,n)) for k,n in cs)
strip=lambda cs:'<div class="swatch-strip">'+''.join(f'<div class="sw" style="background:{_hex(k,n)}"><span style="color:{_ink(_hex(k,n))}">{n}</span></div>' for k,n in cs)+'</div>'
def table(kind,head):
    out=[]
    for k in ORDER:
        if kind=='lips': cs=[c.split('#') for c in S[k]['lips']]
        else: i=0 if kind=='work' else 3; cs=[c.split('#') for c in S[k]['outfits'][i][1]]
        out.append(f'<tr><th scope="row"><a href="/en/seasons/{k}.html">{S[k]["name"]}</a></th><td>'+' '.join(_chip(n.replace(' Lip',''),'#'+h) for n,h in cs)+'</td></tr>')
    return f'<table class="cmp chips"><thead><tr><th scope="col">Season</th><th scope="col">{head}</th></tr></thead>'+''.join(out)+'</table>'
CSS='''
/* tables and color chips in the rewritten English guides */
.article-body table.cmp{width:100%;border-collapse:collapse;margin:4px 0 28px;font-size:.94rem;line-height:1.55;color:var(--ink-soft);}
.article-body table.cmp th,.article-body table.cmp td{text-align:left;vertical-align:top;padding:12px 14px 12px 0;border-bottom:1px solid var(--border);}
.article-body table.cmp th{color:var(--ink);font-weight:600;} .article-body table.cmp th[scope=row]{width:9.5em;} .article-body table.cmp td:last-child{padding-right:0;}
.chip{display:inline-block;padding:4px 9px;border-radius:4px;font-size:.8rem;font-weight:600;line-height:1.35;margin:2px 4px 2px 0;box-shadow:inset 0 0 0 1px rgba(23,22,26,.12);}
.article-body table.trend{font-size:.86rem;} .article-body table.trend .chip{margin:0;font-size:.76rem;}
.trio{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin:0 0 24px;} .trio a{text-decoration:none;} .trio .drape{aspect-ratio:10/7;border-radius:4px;overflow:hidden;margin-bottom:10px;} .trio svg{width:100%;height:100%;display:block;} .trio strong{display:block;font-size:1.02rem;} .trio span{color:var(--ink-soft);font-size:.86rem;line-height:1.5;display:block;}
@media(max-width:600px){.article-body table.trend,.article-body table.trend tbody{display:block;} .article-body table.trend thead{display:none;} .article-body table.trend tr{display:grid;grid-template-columns:1fr 1fr;gap:8px 14px;padding:14px 0;border-bottom:1px solid var(--border);} .article-body table.trend th[scope=row]{grid-column:1/-1;width:auto;font-size:1rem;} .article-body table.trend th,.article-body table.trend td{border:0;padding:0;} .article-body table.trend td::before{content:attr(data-l);display:block;font-size:.76rem;color:var(--ink-faint);margin-bottom:2px;} .trio{grid-template-columns:1fr;} .trio a{display:grid;grid-template-columns:128px 1fr;gap:0 14px;align-content:center;} .trio .drape{grid-row:1/3;margin:0;} .trio strong{align-self:end;} .article-body table.cmp th[scope=row]{width:7.4em;} .article-body table.cmp.trend th[scope=row]{width:auto;}}
'''
def run(P,rd,wr,art,today):
    trio=lambda ks:'<div class="trio">'+''.join(f'<a href="/en/seasons/{k}.html"><div class="drape">{art(k,"g"+k)}</div><strong>{S[k]["name"]}</strong><span>{S[k]["tag"]}</span></a>' for k in ks)+'</div>'
    G={**basics(table,chips,strip,trio),**styling(table,chips,strip,trio)}; assert len(G)==14
    E=html.escape; old={}
    for g,(t,d,b) in G.items():
        q=f'en/guide/{g}.html'; s=rd(q); assert len(t)<=62 and 70<=len(d)<=165,(g,len(t),len(d)); assert '\u2014' not in b+t+d and '&mdash;' not in b,g
        ot=re.search(r'<title>(.*?) \| Find Your',s).group(1); od=re.search(r'name="description" content="(.*?)"',s).group(1); old[g]=(ot,od)
        assert s.count(ot)>=4,(g,s.count(ot)); s=s.replace(ot,E(t,quote=False)).replace(f'content="{od}"',f'content="{E(d)}"')
        s,n=re.subn(r'"description": ".*?",\n',lambda m:'"description": '+__import__("json").dumps(d)+f',\n        "dateModified": "{today}",\n',s,count=1); assert n==1,g
        i=s.index('<div class="wrap article-body">')+len('<div class="wrap article-body">'); j=re.search(r'\n    </div>\s*<div class="wrap">\s*<div class="cta-card">',s).start()
        s=s[:i]+'\n'+b+s[j:]; wr(q,s)
    import glob,os
    for p in glob.glob(P+'/en/guide/*.html')+[P+'/en/index.html']: # cards that point at the guides
        q=os.path.relpath(p,P); s=rd(q)
        for g,(t,d,b) in G.items():
            s=re.sub(r'(<a class="article-card" href="%s\.html">.*?<h3>).*?(</h3>\s*<p>).*?(</p>)'%g,lambda m:m.group(1)+E(t,quote=False)+m.group(2)+E(d,quote=False)+m.group(3),s,flags=re.S)
        s=s.replace('<h3>Curious about your personal color?</h3>','<h3>Not sure which season you are?</h3>')
        wr(q,s)
    q='en/guide/index.html'; s=rd(q)
    for a,c in (('From foundational theory to complete seasonal guides, makeup, and styling tips — explore our full library of personal color articles.','Short articles on finding your season and using it for clothes, makeup and hair.'),
                ('From personal color basics to complete seasonal guides, makeup, and styling tips — explore our full library of personal color articles.','Guides to personal color: finding your undertone and season, plus lipstick, hair, interview and wedding colors for all 12 seasons.'),
                ('From personal color basics to complete seasonal guides, makeup, and styling tips.','Guides to finding your season and using it for clothes, makeup and hair.')): assert s.count(a)==1,(a[:40],s.count(a)); s=s.replace(a,c)
    wr(q,s); wr('en/guide/guide.css',rd('en/guide/guide.css')+CSS)
    words={g:len(re.sub(r'<[^>]+>',' ',re.sub(r'<svg.*?</svg>','',b,flags=re.S)).split()) for g,(t,d,b) in G.items()}; print('guides rewritten',len(G),'words',words)
    return G
