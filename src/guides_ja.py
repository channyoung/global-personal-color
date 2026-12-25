# Japanese guides: color chips, tables and installation into the page shells. Texts are in guides_ja_a.py and guides_ja_b.py.
import re, html, json, glob, os
from check import S, ORDER
from guides import _hex, _ink, _chip, CSS
from guides_b import TREND
from ja_data import TYPE, T, TW
from guides_ja_a import basics; from guides_ja_b import styling
E=html.escape
# deep red-purple per season for "Will Purple" (None: wear it as an accessory)
PURPLE={'light-spring':None,'true-spring':None,'bright-spring':'Violet Pop','light-summer':'Soft Orchid','true-summer':'Plum','soft-summer':'Faded Plum','soft-autumn':None,'true-autumn':None,'deep-autumn':'Aubergine','deep-winter':'Mulberry','true-winter':'Violet','bright-winter':'Clear Violet'}
chip=lambda n,h:_chip(T(n),h)
chips=lambda cs:' '.join(chip(n,_hex(k,n)) for k,n in cs)
strip=lambda cs:'<div class="swatch-strip">'+''.join(f'<div class="sw" style="background:{_hex(k,n)}"><span style="color:{_ink(_hex(k,n))}">{TW(n)}</span></div>' for k,n in cs)+'</div>'
names=''.join(f'<tr><th scope="row"><a href="/ja/precision/#{k}">{TYPE[k][0]}</a></th><td>{TYPE[k][1]}</td></tr>' for k in ORDER)
def table(kind,head):
    sp=lambda c:c.split('#'); out=[]; row=lambda k:f'<th scope="row"><a href="/ja/precision/#{k}">{TYPE[k][0][:4]}<wbr>{TYPE[k][0][4:]}</a></th>'
    if kind=='trend':
        L=('赤みの紫','淡い青緑','鮮やかな青','深い青緑')
        def cells(k):
            w,teal,aqua,blue=TREND[k]; return ((k,PURPLE[k]) if PURPLE[k] else None,aqua,blue,teal)
        return '<table class="cmp trend"><thead><tr><td></td>'+''.join(f'<th scope="col">{x}</th>' for x in L)+'</tr></thead>'+''.join(f'<tr>{row(k)}'+''.join(f'<td data-l="{l}">{chips([c]) if c else "小物で"}</td>' for l,c in zip(L,cells(k)))+'</tr>' for k in ORDER)+'</table>'
    for k in ORDER:
        if kind=='hair': cell=TYPE[k][4]
        else: cs={'lips':S[k]['lips'],'work':S[k]['outfits'][0][1],'wedding':S[k]['outfits'][3][1]}[kind]; cell=' '.join(chip(sp(c)[0],'#'+sp(c)[1]) for c in cs)
        out.append(f'<tr>{row(k)}<td>{cell}</td></tr>')
    return f'<table class="cmp chips"><thead><tr><th scope="col">タイプ</th><th scope="col">{head}</th></tr></thead>'+''.join(out)+'</table>'
def run(P,rd,wr,art,today):
    lead=lambda t:t.split('｜')[0]; trio=lambda ks:'<div class="trio">'+''.join(f'<a href="/ja/precision/#{k}"><div class="drape">{art(k,"j"+k).replace(S[k]["name"]+" colors as clothes on a rail",TYPE[k][0]+"の色の服がかかったラック")}</div><strong>{TYPE[k][0]}</strong><span>{TYPE[k][2]}</span></a>' for k in ks)+'</div>'
    G={**basics(table,chips,strip,trio,names),**styling(table,chips,strip,trio)}; assert len(G)==14,len(G)
    for g,(t,d,b) in G.items():
        q=f'ja/guide/{g}.html'; s=rd(q); assert len(t)<=34 and 50<=len(d)<=110,(g,len(t),len(d)); assert not re.search('[\u2014\u2015]',b+t+d),g
        ot=re.search(r'<title>(.*?) \| Find Your',s).group(1); od=re.search(r'name="description" content="(.*?)"',s).group(1)
        assert s.count(ot)>=4,(g,s.count(ot)); s=s.replace(ot,E(t,quote=False)).replace(f'content="{od}"',f'content="{E(d)}"')
        s,n=re.subn(r'"description": ".*?",\n',lambda m:'"description": '+json.dumps(d,ensure_ascii=False)+f',\n        "dateModified": "{today}",\n',s,count=1); assert n==1,g
        i=s.index('<div class="wrap article-body">')+len('<div class="wrap article-body">'); j=re.search(r'\n    </div>\s*<div class="wrap">\s*<div class="cta-card">',s).start(); s=s[:i]+'\n'+b+s[j:]
        a=f'<h1 class="serif">{E(t,quote=False)}</h1>'; assert s.count(a)==1,g; s=s.replace(a,'<h1 class="serif">'+E(lead(t),quote=False)+(f'<span class="h1s">{E(t.split("｜")[1],quote=False)}</span>' if '｜' in t else '')+'</h1>'); a=f'ガイド</a> / {E(t,quote=False)}</div>'; assert s.count(a)==1,g; s=s.replace(a,f'ガイド</a> / {E(lead(t),quote=False)}</div>'); wr(q,s)
    for p in glob.glob(P+'/ja/**/*.html',recursive=True):
        q=os.path.relpath(p,P); s=o=rd(q)
        for g,(t,d,b) in G.items(): s=re.sub(r'(<a class="article-card" href="(?:/ja/guide/)?%s\.html">(?:(?!</a>).)*?<h3>).*?(</h3>\s*<p>).*?(</p>)'%g,lambda m:m.group(1)+E(lead(t),quote=False)+m.group(2)+E(d,quote=False)+m.group(3),s,flags=re.S)
        for a,c in (('スプリングウォーム','イエベ春'),('サマークール','ブルベ夏'),('オータムウォーム','イエベ秋'),('ウィンタークール','ブルベ冬')): s=s.replace(f'">{a}</span>',f'">{c}</span>')
        s=s.replace('">カラー心理学</span>','">色と心理</span>')
        if s!=o: wr(q,s)
    q='ja/guide/index.html'; s=rd(q)
    card='''<a class="article-card" href="/ja/precision/">
                <span class="tag tag-basic">無料診断</span>
                <h3>12タイプ パーソナルカラー診断</h3>
                <p>17問の質問に答えると、イエベ春ライトからブルベ冬ブライトまで12タイプのどれに近いかがわかります。色見本つきです。</p>
            </a>
            '''
    s,n=re.subn(r'<title>.*?</title>','<title>パーソナルカラーガイド｜見分け方・リップ・髪色・服の色</title>',s,count=1); assert n==1
    D='イエベとブルベの見分け方、春夏秋冬のタイプ別に似合う色、リップ、ヘアカラー、就活や結婚式の服の色まで、パーソナルカラーの記事をまとめました。'
    s,n=re.subn(r'(<meta name="description" content=")[^"]*',lambda m:m.group(1)+D,s); assert n==1
    s=re.sub(r'(<meta (?:property="og:description"|name="twitter:description") content=")[^"]*',lambda m:m.group(1)+D,s); s=re.sub(r'(<meta (?:property="og:title"|name="twitter:title") content=")[^"]*',r'\1パーソナルカラーガイド',s)
    a='基礎理論から季節タイプ別の完全ガイド、メイクやスタイリングのコツまで ― 専門的なパーソナルカラー記事をお届けします。'; assert s.count(a)==1; s=s.replace(a,'自分のタイプの調べ方と、服、メイク、髪の色への活かし方をまとめた記事です。')
    a='<h1 class="serif">パーソナルカラーガイド</h1>'; assert s.count(a)==1; s=s.replace(a,'<h1 class="serif" style="font-size:clamp(1.6rem,7.4vw,2.4rem)">パーソナルカラーガイド</h1>')
    a='<a class="article-card" href="what-is-personal-color.html">'; assert s.count(a)==1; s=s.replace(a,card+a)
    wr(q,s); wr('ja/guide/guide.css',rd('ja/guide/guide.css')+CSS+'.article-body blockquote{font-style:normal;} .article-body table.cmp th[scope=row],.swatch-strip .sw{word-break:keep-all;overflow-wrap:anywhere;} h1 .h1s{display:block;font-size:.58em;font-weight:600;line-height:1.5;margin-top:8px;color:var(--ink-soft);letter-spacing:0;}\n')
    n={g:len(re.sub(r'\s','',re.sub(r'<[^>]+>','',re.sub(r'<svg.*?</svg>','',b,flags=re.S)))) for g,(t,d,b) in G.items()}; print('Japanese guides',len(G),n)
