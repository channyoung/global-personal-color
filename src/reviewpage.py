import sys,html,datetime as D; sys.path.insert(0,'/home/claude/fypc/src'); from plan import rows
E=html.escape; W='월화수목금토일'; K={'palette':'색 조합표','outfits':'코디','swaps':'바꿔 입기','versus':'비교'}
pins=''.join(f'''<li><img src="img/{r['file']}.jpg" width="600" height="900" loading="lazy" alt="{E(r['title'])}"><p class="d"><b>{r['date'].month}월 {r['date'].day}일 {W[r['date'].weekday()]}</b><span>{K[r['kind']]}</span></p><h3 lang="en">{E(r['title'])}</h3><p lang="en">{E(r['desc'])}</p></li>''' for r in rows())
def ba(a,b,alt,cap,cls=''): return f'<figure class="ba {cls}"><div><span>전</span><img src="img/{a}.jpg" alt="{alt} 이전"></div><div><span>후</span><img src="img/{b}.jpg" alt="{alt} 이후"></div><figcaption>{cap}</figcaption></figure>'
P=f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>디자인 검토와 핀 21장</title>
<meta name="claude:search" content="Design review for findyourpersonalcolor.com and StanMap. Before and after of redrawn Pinterest pins, the 21-pin schedule with English titles and descriptions, a whole-site look proposal, and StanMap findings.">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#19181b);--ink:light-dark(#17161a,#f2f1f4);--soft:light-dark(#55535b,#b5b2bc);--line:light-dark(#dddbe0,#3a383f);--panel:light-dark(#f4f4f2,#242227)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 Pretendard,"Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR",system-ui,sans-serif;overflow-x:clip;word-break:keep-all;overflow-wrap:break-word}}
main{{max-width:1180px;margin:0 auto;padding:44px 20px 80px}}img{{max-width:100%;height:auto;display:block}}h1,h2,h3,p,ul,ol,figure{{margin:0;padding:0}}
h1{{font-size:clamp(28px,4.6vw,42px);line-height:1.18;letter-spacing:-.03em;font-weight:800}}h2{{font-size:clamp(22px,3vw,29px);line-height:1.3;letter-spacing:-.02em;font-weight:800;margin:72px 0 12px}}h2+p{{max-width:64ch}}
.why{{list-style:none;margin:22px 0 30px;display:grid;gap:12px;max-width:70ch}}.why li{{padding-left:14px;border-left:3px solid var(--line)}}.why b{{font-weight:700}}
.ba{{display:grid;grid-template-columns:1fr 1fr;gap:14px}}.ba div{{position:relative}}.ba span{{display:block;font-size:14px;font-weight:700;margin-bottom:6px}}.ba img{{box-shadow:0 0 0 1px var(--line)}}.ba figcaption{{grid-column:1/-1;color:var(--soft);font-size:15px;margin-top:2px}}
.two{{display:grid;grid-template-columns:repeat(2,1fr);gap:40px 34px}}.site .ba{{margin-top:26px}}.phones{{max-width:560px}}
.g{{list-style:none;margin:26px 0 0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,200px),1fr));gap:34px 20px}}.g img{{box-shadow:0 0 0 1px var(--line)}}.d{{display:flex;justify-content:space-between;gap:8px;margin-top:10px;font-size:14px}}.d span{{color:var(--soft)}}.g h3{{font-size:16px;line-height:1.35;margin-top:5px}}.g h3+p{{font-size:14px;line-height:1.5;color:var(--soft);margin-top:5px}}
.sm{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;max-width:760px;margin-top:22px}}.wide{{margin:26px 0 0}}.wide figcaption,.sm+p{{color:var(--soft);font-size:15px;margin-top:8px}}
@media(max-width:760px){{.two{{grid-template-columns:1fr}}.g{{grid-template-columns:1fr 1fr;gap:28px 14px}}.d{{flex-wrap:wrap;gap:0 8px}}h2{{margin-top:56px}}.site .stack{{grid-template-columns:1fr}}}}
</style></head><body><main>
<h1>디자인 검토와 핀 21장</h1>
<h2>핀을 다시 그린 이유</h2>
<p>핀터레스트에서 "soft autumn color palette"를 검색해 제 핀과 나란히 놓고 봤습니다. 고칠 점이 세 가지였습니다.</p>
<ul class="why">
<li><b>크림색 바탕에 명조체 제목.</b> 검색 결과에 베이지 바탕과 명조체 제목이 많아서, 섞이면 구분되지 않습니다. 겨울·여름처럼 차가운 색은 크림색 위에서 실제와 다르게 보이기도 합니다.</li>
<li><b>천 그림이 무지개로 보임.</b> 화면의 절반 이상을 차지하는데 알려 주는 것이 없었습니다.</li>
<li><b>"outfits" 핀에 옷이 없음.</b> "soft autumn outfits" 검색 첫 화면의 핀에는 모두 옷이 나옵니다.</li>
</ul>
<div class="two">{ba('old-soft-autumn-palette','soft-autumn-palette','소프트 어텀 색 조합 핀','옷 10벌과 신발·가방 5개가 그대로 색 견본입니다. "color palette"도 제목 크기로 키웠습니다.')}{ba('old-soft-autumn-outfits','soft-autumn-outfits','소프트 어텀 코디 핀','칸 아래 문장에 적힌 옷을 그대로 그렸습니다. 사진이나 인물은 쓰지 않았습니다.')}</div>
<h2>새 핀 21장</h2>
<p>매일 오전 10시(미국 동부 저녁 8시)에 한 장씩입니다. 제목과 설명에서 반복되던 문구를 빼고, 핀마다 실제 색 이름을 넣었습니다. 아직 예약하지 않았습니다.</p>
<ol class="g">{pins}</ol>
<section class="site"><h2>사이트 전체 디자인 제안</h2>
<p>크림색 바탕, 명조체, 기울인 강조 단어, 겹친 카드가 모두 AI로 만든 사이트에서 자주 보이는 조합입니다. 색을 보여 주는 사이트이니 바탕을 흰색으로 바꾸고, 색은 옷에만 쓰는 안입니다. 7개 언어에 같은 방식으로 적용됩니다. 아직 실제 사이트에는 넣지 않았습니다.</p>
{ba('site-old-home','site-new-home','첫 화면','첫 화면. 겹친 카드 자리에 12계절 색의 옷장을 넣었습니다.','stack')}{ba('site-old-soft','site-new-soft','계절 페이지','계절 페이지','stack')}<div class="phones">{ba('site-old-m','site-new-m','휴대폰 첫 화면','휴대폰')}</div></section>
<h2>StanMap</h2>
<p>게임 화면은 그대로 두는 것을 추천합니다. 색이 그날의 팬덤을 따라 바뀌고, 공연장 좌석표 모양의 결과 티켓도 기억에 남습니다. 사이트 문구와 정답 해설에서도 고칠 만한 상투적인 표현이 거의 나오지 않았습니다.</p>
<div class="sm"><img src="img/sm-start.jpg" alt="StanMap 시작 화면"><img src="img/sm-a1.jpg" alt="StanMap 정답 확인 화면"><img src="img/sm-result.jpg" alt="StanMap 결과 티켓"></div>
<ul class="why" style="margin-top:30px">
<li><b>틱톡 설명 19개가 모두 같은 틀입니다.</b> "Not A. Not B. Not C. So…"로 시작합니다. 하나씩 보면 괜찮지만 프로필에서 연달아 보면 자동으로 만든 티가 납니다.</li>
<li><b>홍보 이미지 20장의 구도가 같습니다.</b> 색만 바뀌고, 지도 위 하트도 비슷한 자리에 반복됩니다. 하트를 정답 위치로 오해할 수도 있습니다.</li>
<li><b>시작 화면의 두 문장이 겹칩니다.</b> "Today is all about Stray Kids"와 "Five places from the Stray Kids story"가 같은 말입니다.</li>
</ul>
<figure class="wide"><img src="img/sm-pins.jpg" alt="예약된 StanMap 핀터레스트 이미지 20장"><figcaption>이미 예약된 글은 그대로 두고, 1월 17일 이후 분량부터 문장 틀과 구도를 3~4가지로 나누는 것을 추천합니다.</figcaption></figure>
</main></body></html>'''
open('/home/claude/fypc/review2/index.html','w').write(P); print(len(P))
