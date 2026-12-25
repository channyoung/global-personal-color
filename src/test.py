import re,glob,os,json,subprocess,html
from urllib.parse import urlparse
P='/home/claude/fypc/out/public'; R='/home/claude/global-personal-color'; B='findyourpersonalcolor.com'
files={'/'+os.path.relpath(f,P) for f in glob.glob(P+'/**/*',recursive=True) if os.path.isfile(f)}; bad=0
def F(*a):
    global bad; bad+=1; print('FAIL',*a)
ex=lambda p:p in files or p+'index.html' in files if p.endswith('/') else p in files
ids={}
for f in sorted(files):
    if not f.endswith('.html') or 'google6' in f: continue
    s=open(P+f,encoding='utf-8').read(); base=os.path.dirname(f)
    for a in re.findall(r'(?:href|src)="([^"#][^"]*)"',s):
        a=html.unescape(a)
        if a.startswith(('mailto','data:','javascript','tel')): continue
        u=urlparse(a)
        if u.netloc and u.netloc!=B: continue
        p=u.path if u.path.startswith('/') else os.path.normpath(os.path.join(base,u.path))+('/' if u.path.endswith('/') else '')
        if p and not ex(p) and p!='/': F('link',f,a)
    t=re.findall(r'<title>(.*?)</title>',s,re.S); d=re.findall(r'name="description" content="(.*?)"',s)
    if len(t)!=1: F('title',f)
    elif t[0] in ids: F('same title',f,ids[t[0]],t[0])
    else: ids[t[0]]=f
    for j in re.findall(r'<script type="application/(?:ld\+)?json"[^>]*>(.*?)</script>',s,re.S):
        try: json.loads(j)
        except Exception as e: F('json',f,e)
    if 'G-MRBJH5C8SZ' not in s: F('no analytics',f)
    if 'consent-banner' not in s: F('no consent',f)
    if re.search(r'\{\}|\bNone\b(?! of)|undefined|\{S\[',re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S)): F('stray code',f)
    if len(re.findall(r'<h1',s))!=1 and '/en/' in f: F('h1 count',f,len(re.findall(r'<h1',s)))
HL={}
for f in files:
    if f.endswith('.html') and 'google6' not in f:
        t=open(P+f,encoding='utf-8').read(); HL[f]=dict(re.findall(r'hreflang="([^"]+)" href="https://findyourpersonalcolor.com([^"]+)"',t))
for f,h in HL.items():
    for k,u in h.items():
        g=u+'index.html' if u.endswith('/') else u
        if HL.get(g)!=h: F('hreflang not mutual',f,k,u)
    if h and len(h)!=(5 if '/precision/' in f else 8): F('hreflang count',f,len(h))
print('pages with language links',sum(map(bool,HL.values())))
for f in files:
    if f.startswith(('/en/guide/','/ko/guide/','/ja/guide/','/ja/precision/','/zh/precision/')) and f.endswith('.html'):
        t=re.sub(r'<(script|style|svg).*?</\1>','',open(P+f,encoding='utf-8').read(),flags=re.S); t=t[t.index('<body'):]
        if '\u2014' in t or '\u2015' in t or '&mdash;' in t: F('em dash',f)
if any(f.endswith('.sh') for f in files): F('shell scripts still public')
L=re.findall(r'<loc>https://[^/]+([^<]+)',open(P+'/sitemap.xml').read()); [F('sitemap',l) for l in L if not ex(l)]; print('sitemap',len(L),'unique',len(set(L)))
ch=[f for f in sorted(files) if os.path.exists(R+f) and open(P+f,'rb').read()!=open(R+f,'rb').read()]; same=sum(os.path.exists(R+f) for f in files)-len(ch); print('unchanged from live',same,'changed',len(ch),'new',sum(not os.path.exists(R+f) for f in files))
gone=[f for f in subprocess.run(['git','-C',R,'ls-files'],capture_output=True,text=True).stdout.split() if '/'+f not in files]; print('left out:',len(gone),{os.path.splitext(g)[1] for g in gone})
# quiz: every season can be reached; answers of a typical member land on that season
for lang in ('en','ja','zh'):
 js=open(P+f'/{lang}/precision/quiz.js').read()+'''
const cnt={};let n=0;for(let w=-5;w<=5;w++)for(let v=-6;v<=6;v++)for(let c=-6;c<=6;c++){const need={w,v,c},a=[],left={w:5,v:6,c:6};const o={w,v,c};for(const [k] of Q){const s=Math.sign(o[k]);a.push(s);o[k]-=s}const r=classify(a);cnt[r[0]]=(cnt[r[0]]||0)+1;n++;if(r.length!==12||r[0]===r[1])throw 1}
console.log(n,Object.keys(cnt).length,JSON.stringify(cnt));console.log(Q.length,['w','v','c'].map(k=>Q.filter(q=>q[0]===k).length).join());'''
 print(lang,subprocess.run(['node','-e',js],capture_output=True,text=True).stdout)
print('FAILED' if bad else 'ALL OK',bad); print('MB images',sum(os.path.getsize(P+f) for f in files if '/images/' in f)/1e6)
