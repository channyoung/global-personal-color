# Korean guides: color names, tables, and installation into the page shells. Texts are in guides_ko_a.py and guides_ko_b.py.
import re, html, json
from check import S, ORDER
from guides import _hex, _ink, _chip, CSS
from guides_ko_a import basics; from guides_ko_b import styling
TYPE={'light-spring':('라이트 스프링','봄 라이트','연하고 따뜻한 과일 셔벗 색'),'true-spring':('트루 스프링','봄 트루, 봄 웜','금빛이 도는 맑은 색'),'bright-spring':('브라이트 스프링','봄 브라이트','따뜻하고 쨍한 색'),
 'light-summer':('라이트 서머','여름 라이트','옅고 시원한 파스텔'),'true-summer':('트루 서머','여름 트루, 여름 쿨','장밋빛이 도는 시원한 색'),'soft-summer':('소프트 서머','여름 뮤트','회색이 살짝 섞인 시원한 색'),
 'soft-autumn':('소프트 오텀','가을 뮤트','한 톤 가라앉은 따뜻한 색'),'true-autumn':('트루 오텀','가을 트루, 가을 웜','흙과 단풍을 닮은 색'),'deep-autumn':('딥 오텀','가을 딥, 가을 다크','짙고 따뜻한 색'),
 'deep-winter':('딥 윈터','겨울 딥, 겨울 다크','검정에 가까운 짙은 색'),'true-winter':('트루 윈터','겨울 트루, 겨울 쿨','대비가 뚜렷한 차가운 색'),'bright-winter':('브라이트 윈터','겨울 브라이트','차갑고 쨍한 색')}
K=dict(p.split(':') for p in '''Peach Pink:피치 핑크|Light Coral:연한 코랄|Warm Rose:따뜻한 로즈|Coral Red:코랄 레드|Warm Peach:따뜻한 피치|Apricot Rose:살구 로즈|Poppy Red:양귀비 빨강|Hot Coral Lip:핫 코랄|Bright Rose:쨍한 로즈|Baby Rose:베이비 로즈|Petal Pink:꽃잎 핑크|Sheer Berry:맑은 베리|Cool Rose:쿨 로즈|Soft Raspberry:연한 라즈베리|Pink Mauve:핑크 모브|Rose Beige:로즈 베이지|Dusty Berry:차분한 베리|Mauve Nude:모브 누드|Nude Rose:누드 로즈|Warm Mauve:따뜻한 모브|Soft Brick:연한 벽돌색|Terracotta:테라코타|Burnt Sienna:적갈색|Warm Brick:따뜻한 벽돌색|Brick:벽돌색|Mahogany Red:마호가니 레드|Spiced Plum:짙은 자두색|Black Cherry:블랙 체리|Deep Berry:짙은 베리|Blue Red:푸른 빨강|True Red:정통 빨강|Cool Fuchsia:쿨 푸시아|Wine:와인색|Hot Pink Lip:핫핑크|Clear Red:맑은 빨강|Bright Berry:쨍한 베리
Soft Navy:연한 네이비|Warm White:따뜻한 흰색|Peach:복숭아색|Clear Navy:맑은 네이비|Ivory:아이보리|Coral:코랄|Bright Navy:쨍한 네이비|Bright Ivory:밝은 아이보리|Hot Coral:핫 코랄|Light Slate:연한 청회색|Milk:우유색|Baby Blue:연하늘색|French Navy:프렌치 네이비|Powder Blue:파우더 블루|Soft White:부드러운 흰색|Pearl Gray:진주 회색|Slate:청회색|Dusty Rose:더스티 로즈|Oatmeal:오트밀색|Soft Olive:연한 올리브|Cocoa:코코아색|Camel:카멜|Cream:크림색|Dark Chocolate:다크초콜릿|Espresso:에스프레소|Warm Ivory:따뜻한 아이보리|Tobacco:토바코 브라운|Midnight:미드나이트|Clean White:깨끗한 흰색|Burgundy:버건디|True Black:새까만 검정|Pure White:순백색|Electric Blue:일렉트릭 블루
Mint:민트|Butter:버터색|Honey Beige:허니 베이지|Warm Pink:따뜻한 핑크|Golden Sand:금빛 모래색|Daffodil:수선화 노랑|Azure:맑은 파랑|Bright Pink:쨍한 핑크|Clear Beige:맑은 베이지|Peony:작약 핑크|Shell Pink:쉘 핑크|Sand Rose:샌드 로즈|Periwinkle:페리윙클|Lavender:라벤더|Mist Blue:안개 블루|Pewter:퓨터 그레이|Sage:세이지|Dusty Peach:차분한 복숭아색|Honey:꿀색|Teal Green:청록|Butterscotch:버터스카치|Deep Teal:짙은 청록|Copper:카퍼|Royal Purple:로열 퍼플|Cool Taupe:쿨 토프|Violet:바이올렛|Ice Blue:얼음빛 파랑|Steel:스틸 그레이|Emerald:에메랄드|Icy Pink:얼음빛 핑크|Silver Gray:은회색
Marigold:금잔화 노랑|Leaf Green:새잎 초록|Warm Turquoise:따뜻한 터키석색|Rose:장미색|Raspberry:라즈베리|Pumpkin:호박색|Rust:러스트|Mustard:머스터드|Olive:올리브|Royal Blue:로열 블루|Icy Violet:얼음빛 보라|Navy:네이비|Denim:데님 블루|Faded Teal:물 빠진 청록
Light Sand:밝은 모래색|Light Camel:밝은 카멜|Warm Gray:따뜻한 회색|Dark Cocoa:짙은 코코아색|Dove:비둘기 회색|Dusty Navy:차분한 네이비|Blue Gray:블루 그레이|Soft Charcoal:부드러운 차콜|Khaki:카키|Dark Olive:짙은 올리브|Warm Black:갈색빛 검정|Graphite:흑연색|Charcoal:차콜|Cool Graphite:쿨 그래파이트
Clear Turquoise:맑은 터키석색|Aqua:아쿠아|Light Periwinkle:연한 페리윙클|Light Teal:밝은 청록|Bright Aqua:쨍한 아쿠아|Emerald Pop:쨍한 에메랄드|Turquoise:터키석색|Lagoon:라군 블루|Pale Aqua:옅은 아쿠아|Hydrangea:수국 블루|Blue Spruce:스프루스 청록|Wedgwood:웨지우드 블루|Smoky Teal:스모키 청록|Sea Glass:씨글라스 민트|Blue Slate:슬레이트 블루|Old Teal:빛바랜 청록|Peacock:공작 청록|Petrol:페트롤 블루|Cobalt:코발트|Pine Green:솔잎 초록|Icy Aqua:얼음빛 아쿠아
Black:검정|Dark Gray:짙은 회색|Cool Gray:차가운 회색|Taupe:토프|Optic White:형광빛 흰색|Beige:베이지|Brown:갈색|Clear Yellow:맑은 노랑|Kelly Green:켈리 그린|Strawberry:딸기색|Cocoa Rose:장밋빛 갈색|Watermelon:수박색|Rose Taupe:로즈 토프|Geranium:제라늄 빨강|Poppy:양귀비 빨강|Bright White:순백색|Baby Pink:연분홍|Icy Gray:얼음빛 회색|Tomato:토마토색|Ink Blue:잉크 블루|Warm Orange:따뜻한 주황|Hot Pink:핫핑크|Magenta:마젠타|Cranberry:크랜베리|Light Dove:연한 웜그레이|Scarlet:스칼렛'''.replace('\n','|').split('|'))
def T(n):
    if n not in K: raise KeyError('no Korean name: '+n)
    return K[n]
chip=lambda n,h:_chip(T(n),h)
chips=lambda cs:' '.join(chip(n,_hex(k,n)) for k,n in cs)
strip=lambda cs:'<div class="swatch-strip">'+''.join(f'<div class="sw" style="background:{_hex(k,n)}"><span style="color:{_ink(_hex(k,n))}">{T(n)}</span></div>' for k,n in cs)+'</div>'
names=''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a,b,_ in (TYPE[k] for k in ORDER))
from guides_b import TREND
def table(kind,head):
    sp=lambda c:c.split('#'); out=[]
    if kind=='trend':
        L=('부드러운 흰색','청록','아쿠아','선명한 파랑')
        return '<table class="cmp trend"><thead><tr><td></td>'+''.join(f'<th scope="col">{x}</th>' for x in L)+'</tr></thead>'+''.join(f'<tr><th scope="row">{TYPE[k][0]}</th>'+''.join(f'<td data-l="{l}">{chips([c]) if c else "소품으로"}</td>' for l,c in zip(L,TREND[k]))+'</tr>' for k in ORDER)+'</table>'
    for k in ORDER:
        if kind=='swap': cell=''.join(f'<span class="pair">{chip(sp(a)[0],"#"+sp(a)[1])} <i>→</i> {chip(sp(b)[0],"#"+sp(b)[1])}</span>' for a,b,_ in S[k]['swaps'][:2])
        else:
            cs={'lips':S[k]['lips'],'work':S[k]['outfits'][0][1],'wedding':S[k]['outfits'][3][1],'base':[S[k]['neutrals'][i] for i in (0,2,4)]}[kind]; cell=' '.join(chip(sp(c)[0],'#'+sp(c)[1]) for c in cs)
        out.append(f'<tr><th scope="row">{TYPE[k][0]}</th><td>{cell}</td></tr>')
    return f'<table class="cmp chips"><thead><tr><th scope="col">타입</th><th scope="col">{head}</th></tr></thead>'+''.join(out)+'</table>'
def run(P,rd,wr,art,today):
    import glob, os
    trio=lambda ks:'<div class="trio">'+''.join(f'<a href="/ko/precision/"><div class="drape">{art(k,"k"+k).replace(S[k]["name"]+" colors as clothes on a rail",TYPE[k][0]+" 색 옷이 걸린 행거")}</div><strong>{TYPE[k][0]}</strong><span>{TYPE[k][2]}</span></a>' for k in ks)+'</div>'
    G={**basics(table,chips,strip,trio,names),**styling(table,chips,strip,trio)}; assert len(G)==15; E=html.escape
    for g,(t,d,b) in G.items():
        q=f'ko/guide/{g}.html'; s=rd(q); assert len(t)<=45 and 40<=len(d)<=110,(g,len(t),len(d)); assert '\u2014' not in b+t+d,g
        ot=re.search(r'<title>(.*?) \| Find Your',s).group(1); od=re.search(r'name="description" content="(.*?)"',s).group(1)
        assert s.count(ot)>=4,(g,s.count(ot)); s=s.replace(ot,E(t,quote=False)).replace(f'content="{od}"',f'content="{E(d)}"')
        s,n=re.subn(r'"description": ".*?",\n',lambda m:'"description": '+json.dumps(d,ensure_ascii=False)+f',\n        "dateModified": "{today}",\n',s,count=1); assert n==1,g
        i=s.index('<div class="wrap article-body">')+len('<div class="wrap article-body">'); j=re.search(r'\n    </div>\s*<div class="wrap">\s*<div class="cta-card">',s).start(); wr(q,s[:i]+'\n'+b+s[j:])
    for p in glob.glob(P+'/ko/**/*.html',recursive=True):
        q=os.path.relpath(p,P); s=o=rd(q)
        for g,(t,d,b) in G.items(): s=re.sub(r'(<a class="article-card" href="(?:/ko/guide/)?%s\.html">(?:(?!</a>).)*?<h3>).*?(</h3>\s*<p>).*?(</p>)'%g,lambda m:m.group(1)+E(t,quote=False)+m.group(2)+E(d,quote=False)+m.group(3),s,flags=re.S)
        if s!=o: wr(q,s)
    q='ko/guide/index.html'; s=rd(q)
    for a,c in (('기초 이론부터 계절별 완벽 가이드, 메이크업과 스타일링 팁까지 — 전문적인 퍼스널 컬러 아티클을 만나보세요.','내 타입을 찾는 법과 옷, 화장, 머리색에 활용하는 법을 정리한 글 모음입니다.'),('퍼스널 컬러의 기초부터 계절별 완벽 가이드, 메이크업과 스타일링 팁까지. 전문적인 퍼스널 컬러 아티클 모음입니다.','웜톤·쿨톤 구별법과 4계절 타입 설명, 타입별 립·머리색·옷 색, 면접과 하객룩 색까지 정리한 퍼스널 컬러 글 모음입니다.'),('내 톤에 맞는 헤어·립·의상 컬러를 바로 확인해보세요','내 타입에 맞는 머리색, 립, 옷 색을 바로 찾아보세요'),('카테고리별 스타일링 가이드','머리색, 립, 옷 색 고르기'),('전체 아티클','전체 글')): assert s.count(a)>=1,a; s=s.replace(a,c)
    wr(q,s); wr('ko/guide/guide.css',rd('ko/guide/guide.css')+CSS+'.pair{display:inline-block;white-space:nowrap;margin-right:14px;} .pair i{font-style:normal;color:var(--ink-faint);}\n.article-body blockquote{font-style:normal;}\n')
    n={g:len(re.sub(r'\s','',re.sub(r'<[^>]+>','',re.sub(r'<svg.*?</svg>','',b,flags=re.S)))) for g,(t,d,b) in G.items()}; print('Korean guides',len(G),n)
