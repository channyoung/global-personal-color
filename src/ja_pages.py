# Japanese home page, quick quiz and the 12-type quiz page. Executed in build2.py after home_en.py (uses swap, art, tile, B, P ...).
import re as _r, glob as _g
import ja_data as J
JT=J.TYPE; jl=lambda k:JT[k][0]
def jtile(c):
    a=tile(c); b=a.replace(E(nm(c))+'<small>',J.TW(c.split('#')[0])+'<small>'); assert a!=b,c; return b
jart=lambda k,u:art(k,u).replace(S[k]['name']+' colors as clothes on a rail',jl(k)+'の色の服がかかったラック')
# ---- 12-type quiz with every palette on the same page
FT={'イエベ春':'暖かくて澄んだ色のグループです。3タイプは、淡さと鮮やかさが違います。','ブルベ夏':'涼しげでやわらかい色のグループです。淡い色からスモーキーな色まであります。','イエベ秋':'暖かくて深みのある色のグループです。くすんだ色から、とても濃い色まであります。','ブルベ冬':'冷たくてはっきりした色のグループです。濃い色、氷のような淡い色、鮮やかな色があります。'}
def jtype(k):
    n,al,tag,desc,hair,metal=JT[k]; s=S[k]; a,b,_=s['swaps'][0]; near=s['confuse'][0][0]
    return f'''<div class="jt" id="{k}"><div class="jt-h"><div class="drape">{jart(k,'q'+k)}</div><div><h3>{n}</h3><p class="jt-a">{al}</p><p class="jt-t">{tag}</p><p>{desc}</p></div></div>
        <div class="lab">ベースカラー</div><div class="pal sm">{''.join(map(jtile,s['neutrals']))}</div>
        <div class="lab">似合う色</div><div class="pal sm">{''.join(map(jtile,s['colors']))}</div>
        <div class="lab">リップ</div><div class="pal sm">{''.join(map(jtile,s['lips']))}</div>
        <dl><dt>髪色</dt><dd>{hair}</dd><dt>アクセサリー</dt><dd>{metal}</dd><dt>替えると楽になる色</dt><dd>{J.T(a.split('#')[0])}の代わりに{J.T(b.split('#')[0])}</dd><dt>迷いやすいタイプ</dt><dd><a href="#{near}">{jl(near)}</a></dd></dl></div>'''
body=f'''    <main class="wrap" id="quiz">
    <section style="text-align:center;padding:26px 0 30px;max-width:640px;margin:0 auto"><h1 class="serif" style="font-weight:700;font-size:clamp(1.7rem,4.6vw,2.6rem);line-height:1.3;letter-spacing:-.01em;margin:0 0 14px">12タイプ パーソナルカラー診断</h1><p style="color:var(--ink-soft);margin:0">肌、瞳、髪と、いつもの服についての17問です。3分ほどで終わります。無料で、登録はいりません。答えはこの端末の中だけで計算します。</p></section>
    <div class="q-panel" id="q-start"><h2>始める前に</h2><p style="color:var(--ink-soft);margin:0 0 22px">できればメイクを落とし、明るい窓辺で鏡を見ながら答えてください。染めた髪は後ろでまとめます。迷った質問は「どちらとも言えない」を選んでください。</p><button class="s-btn" id="q-go">診断を始める</button></div>
    <div class="q-panel" id="q-ask" hidden><div class="q-bar"><i id="q-b"></i></div><div class="q-n"><span id="q-c"></span><button id="q-back">戻る</button></div><h2 id="q-t" aria-live="polite"></h2><div class="q-a" id="q-a"></div></div>
    <div class="q-panel q-res" id="q-res" hidden><div class="drape" id="r-d"></div><h2 id="r-n"></h2><p id="r-t" style="font-weight:600;color:var(--ink)"></p><p id="r-i"></p><p id="r-x"></p><div class="row"><a class="s-btn" id="r-go" href="#types">似合う色を見る</a><button class="s-btn line" id="r-again">もう一度診断する</button></div></div>
    <section class="s-sec s-two"><div><h2>結果の決め方</h2><p>5問で黄みの色と青みの色のどちらがなじむか、6問で明るさ、6問で鮮やかさを調べます。3つの点数を12タイプの地図に置き、いちばん近いタイプを結果にします。</p></div><div><h2>どのくらい当たる？</h2><p>顔を見ているわけではないので、答え方で結果が変わります。結果の色と苦手な色の服を1枚ずつ用意し、窓辺で顔に当てて確かめてください。サロンとの違いは<a href="/ja/guide/draping-vs-online-quiz.html">こちらの記事</a>で説明しています。</p></div></section>
    <section class="s-sec" id="types"><h2>12タイプの似合う色</h2><p>色をタップするとカラーコードをコピーできます。画面と布では色が少し違うので、目安として使ってください。</p><nav class="jt-nav">{''.join(f'<div><strong>{f}</strong>'+''.join(f'<a href="#{k}">{jl(k).replace(f,"")}</a>' for k in ks)+'</div>' for f,_,_,ks in J.FAM)}</nav></section>
    {''.join(f'<section class="s-sec"><h2>{f}</h2><p>{FT[f]}<br><a href="/ja/guide/{g}-guide.html">{f}のガイドを読む</a></p>{"".join(map(jtype,ks))}</section>' for f,_,g,ks in J.FAM)}
    <p class="s-note" style="padding:0 0 40px">パーソナルカラーはおしゃれの参考にするための方法で、科学的な検査ではありません。タイプの呼び名や分け方は、診断する人やサロンによって違います。</p>
    </main>
    {COPY.replace('"Copied"','"コピーしました"')}
    <script type="application/json" id="season-data">{json.dumps({k:{'name':jl(k),'tag':JT[k][2],'intro':JT[k][3]} for k in ORDER},ensure_ascii=False).replace('</','<\\/')}</script>
    <script src="/ja/precision/quiz.js"></script>'''
g=rd('ja/guide/spring-warm-guide.html'); jh=g[:g.index('    <div class="wrap crumb">')]; jf=g[g.index('    <footer class="wrap">'):]
t,d='12タイプ パーソナルカラー診断（無料）｜似合う色の色見本つき','17問に答えるだけの無料パーソナルカラー診断です。イエベ春、ブルベ夏、イエベ秋、ブルベ冬をさらに分けた12タイプから近いものがわかり、似合う色、リップ、髪色も見られます。'
u=B+'/ja/precision/'; ot=_r.search(r'<title>(.*?)</title>',jh).group(1); hd=jh[jh.index('    <link rel="preconnect"'):].replace('href="guide.css"','href="/ja/guide/guide.css"').replace('</head>','    <link rel="stylesheet" href="/en/seasons/season.css">\n    <style>'+'''.jt{padding:34px 0 10px;border-top:1px solid var(--border);scroll-margin-top:12px;} .jt-h{display:grid;grid-template-columns:260px 1fr;gap:28px;align-items:center;margin:0 0 22px;} .jt .drape{aspect-ratio:10/8;} .jt h3{font-size:1.45rem;font-weight:700;margin:0 0 2px;} .jt p{margin:0 0 8px;} .jt .jt-a{font-size:.86rem;color:var(--ink-faint);} .jt .jt-t{font-weight:600;color:var(--ink);} .pal.sm{margin:0 0 18px;} .pal.sm button{min-height:74px;word-break:keep-all;overflow-wrap:anywhere;line-break:strict;} .jt dl{display:grid;grid-template-columns:auto 1fr;gap:6px 20px;margin:6px 0 24px;font-size:.95rem;} .jt dt{font-weight:600;} .jt dd{margin:0;color:var(--ink-soft);} .jt-nav{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin:8px 0 0;} .jt-nav strong{display:block;margin:0 0 6px;} .jt-nav a{display:block;padding:7px 0;color:var(--ink-soft);} @media(max-width:820px){.jt-h{grid-template-columns:1fr;gap:16px;} .jt .drape{aspect-ratio:10/6;} .jt-nav{grid-template-columns:1fr 1fr;} .pal.sm button{min-height:66px;font-size:.76rem;padding:9px 7px;}}'''+'</style>\n</head>',1)
wr('ja/precision/index.html',jh[:jh.index('    <meta charset')]+f'''    <meta charset="UTF-8">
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
    <meta property="og:locale" content="ja_JP">
    <script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"WebApplication","name":"12タイプ パーソナルカラー診断","url":u,"applicationCategory":"LifestyleApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"JPY"},"inLanguage":"ja"},ensure_ascii=False)}</script>
    {ICON}
'''+hd+'    <div class="wrap crumb"><a href="/ja/">ホーム</a> / 12タイプ診断</div>\n'+body+'\n'+jf)
js=open(H+'/quiz.js',encoding='utf-8').read()
i,j=js.index('const Q = ['),js.index('const MAP'); js=js[:i]+'const Q = '+json.dumps(J.QUIZ,ensure_ascii=False,indent=1)+';\n'+js[j:]
for a,b in ((js[:js.index('// 12-season quiz')],''),('// Same questions and map as the Korean version, plus an "in between" answer that scores nothing.','// Japanese version. Same axes, order and map as /en/precision/quiz.js.'),('`Question ${i + 1} of ${Q.length}`','`${i + 1} / ${Q.length}問目`'),("'Somewhere in between'","'どちらとも言えない'"),(" $('r-d').innerHTML = s.art;"," $('r-d').innerHTML = document.querySelector('#' + k + ' .drape').innerHTML;")): assert js.count(a)==1 or not b,a; js=js.replace(a,b,1)
i,j=js.index("    $('r-go').href"),js.index("    ev('quiz_complete'"); js=js[:i]+"    $('r-go').href = '#' + k; $('r-go').textContent = s.name + 'の似合う色を見る'; $('r-x').innerHTML = `2番目に近いのは<a href=\"#${n}\">${D[n].name}</a>です。しっくりこないときは、両方の色を見比べてみてください。`;\n"+js[j:]
wr('ja/precision/quiz.js',js)
# ---- home page
T0='パーソナルカラー診断テスト｜自分に似合う色を見つけよう'; TJ='パーソナルカラー診断（無料）｜イエベ・ブルベと12タイプをチェック'
D0='4つの簡単な質問と写真のカラーチェックで、スプリング・サマー・オータム・ウィンターのどれに当てはまるか無料で診断。あなたに似合うカラーパレットとスタイリングガイドもご紹介します。'
DJ='無料のパーソナルカラー診断です。17問で、イエベ春、ブルベ夏、イエベ秋、ブルベ冬を細かく分けた12タイプのどれに近いかがわかります。スマホのカメラや写真でのカラーチェックもできます。登録は不要です。'
FAQ=[('パーソナルカラー診断とは何ですか？','自分の肌、瞳、髪の色となじむ色を見つける方法です。結果はイエベ春、ブルベ夏、イエベ秋、ブルベ冬の4つ、またはそれを細かく分けた12タイプで表します。'),
 ('どちらの診断を受ければいいですか？','時間が3分あるなら12タイプ診断がおすすめです。色み、明るさ、鮮やかさを別々に調べ、2番目に近いタイプも出します。4問の診断は、イエベかブルベかの目安を知りたいときに使ってください。'),
 ('写真のカラーチェックはどのような仕組みですか？','写真の中央の色を平均して、4つの季節からひとつを提案します。AIは使っていません。照明で結果が大きく変わるので、参考程度に見てください。写真は端末の中だけで処理し、送信しません。'),
 ('診断は当たりますか？','答え方や照明で結果が変わるため、必ず当たるとは言えません。結果に出た色と苦手な色の服を窓辺で顔に当て、見え方を比べて確かめるのがおすすめです。'),
 ('本当に無料ですか？','はい。登録も、有料の結果もありません。運営の費用は広告でまかなう予定です。')]
faq=''.join(f'\n            <details>\n                <summary>{q}</summary>\n                <p>{a}</p>\n            </details>' for q,a in FAQ)
JFAM={'イエベ春':'スプリングウォーム','ブルベ夏':'サマークール','イエベ秋':'オータムウォーム','ブルベ冬':'ウィンタークール'}
s=rd('ja/index.html')
for a,b,n in [(f'<title>{T0} | Find Your Personal Color</title>',f'<title>{TJ}</title>',1),(f'content="{T0}"',f'content="{TJ}"',2),(D0,DJ,2),('簡単な質問と写真のカラーチェックで、あなたのパーソナルカラーを無料で診断します。','イエベ・ブルベと12タイプがわかる無料の診断です。カメラや写真でのカラーチェックもできます。',2),
 ('Personal Color Diagnosis','無料・登録不要',1),('<h1>あなたの顔にも<br><em>季節</em>があります</h1>','<h1 class="jh">似合う色がわかる<br><em>パーソナルカラー診断</em></h1>',1),
 ('生まれ持った肌・瞳・髪の色を4つの季節で診断し、あなたに最も似合うカラーパレットをお探しします。','肌、瞳、髪についての質問に答えると、イエベ・ブルベと12タイプのどれに近いかがわかります。似合う色の見本、リップ、髪色も一緒に見られます。',1),
 ('''<button class="btn-primary" onclick="startQuiz();document.getElementById('quiz-container').scrollIntoView({behavior:'smooth'});">無料で診断を始める</button>
                <span class="cta-note">4問 · 所要時間1分</span>''','''<a class="btn-primary" href="/ja/precision/" style="text-decoration:none">12タイプ診断を始める</a>
                <button class="btn-primary" style="background:none;color:var(--ink);box-shadow:inset 0 0 0 1px var(--border-strong)" onclick="startQuiz();document.getElementById('quiz-container').scrollIntoView({behavior:'smooth'});">4問でかんたん診断</button>
                <span class="cta-note" style="flex-basis:100%">12タイプ診断は17問、3分ほどです。</span>''',1),
 ('href="#guide">パーソナルカラーガイド<','href="#guide">4つの季節<',1),('href="#quiz-container">診断<','href="#quiz-container">4問診断<',1),('zone">写真<','zone">カメラ・写真<',1),('href="#faq">FAQ<','href="#faq">よくある質問<',1),
 ('<h2 class="serif">パーソナルカラーガイド</h2>','<h2 class="serif">イエベ・ブルベと4つの季節</h2>',1),
 ('パーソナルカラーとは、生まれ持った肌・瞳・髪の色と最も調和する色のコレクションです。自分に合うトーンを見つけると顔色が明るく見えますが、合わないトーンだと肌がくすんで見えることがあります。','似合う色は、3つのことを見て決めます。黄みの色と青みの色のどちらがなじむか。明るい色と濃い色のどちらが得意か。鮮やかな色とくすんだ色のどちらで肌がきれいに見えるか。',1),
 ('誰もが生まれ持った独自の肌のアンダートーンと瞳の色を持っています。パーソナルカラー診断では、これらの特徴をスプリング・サマー・オータム・ウィンターの4つのシーズンに分類します。自分に合うパレットを知ることで、買い物の失敗を減らし、メイクやスタイリングの精度を大きく高めることができます。','その組み合わせで、イエベ春、ブルベ夏、イエベ秋、ブルベ冬の4つに分かれます。どれにもぴったり合わない人のために、それぞれを3つに分けたのが12タイプです。',1),
 ('<p><a href="/ja/guide/" style="color:var(--brand);font-weight:600;text-decoration:none;">パーソナルカラーガイドをもっと見る &rarr;</a></p>','<p><a href="/ja/guide/warm-vs-cool-tone.html" style="color:var(--brand);font-weight:600;text-decoration:none;">イエベ・ブルベの見分け方 &rarr;</a></p>\n            <p><a href="/ja/guide/" style="color:var(--brand);font-weight:600;text-decoration:none;">記事一覧を見る &rarr;</a></p>',1),
 ('<div class="idxlabel">4つの季節</div>','<div class="idxlabel">4つの季節と12タイプ</div>',1),
 ('🎨 パーソナルカラー診断テスト','4問でかんたん診断',1),('簡単なビジュアル質問に答えるだけで、あなたの季節タイプをすぐに見つけられます。','イエベ春、ブルベ夏、イエベ秋、ブルベ冬のどれに近いか、1分で目安がわかります。',1),('診断テストを始める','4問診断を始める',1),
 ('🎉 あなたのパーソナルカラー診断結果','診断結果',1),('もう一度テストする','もう一度診断する',1),('<h4 id="match-guide-title"></h4>','<h4 id="match-guide-title"></h4>\n                <div id="next-links" style="line-height:2"></div>',1),
 ('写真のカラーチェック（ベータ版）','カメラ・写真でカラーチェック（ベータ版）',1),('正確な分析のため、正面から明るく撮影された写真をご使用ください。データが外部サーバーに保存されることは一切ありません。','窓辺で正面から撮った、フィルターなしの写真を使ってください。写真は端末の中だけで処理し、送信しません。',1),('リアルタイムカメラを起動する','カメラを使う',1),('📁 写真をアップロードする','写真を選ぶ',1)]: assert s.count(a)==n,(s.count(a),a[:60]); s=s.replace(a,b)
for f,_,gd,ks in J.FAM:
    s,n=_r.subn(r'<strong>%s</strong><span>.*?</span>'%JFAM[f],f'<strong>{f}</strong><span>'+'、'.join(f'<a href="/ja/precision/#{k}">{jl(k).replace(f,"")}</a>' for k in ks)+'</span>',s); assert n==1,f
i=s.index('<div class="faq-list">')+len('<div class="faq-list">'); j=s.index('\n        </div>',i); s=s[:i]+faq+s[j:]
for x in _r.findall(r'<script type="application/ld\+json">(.*?)</script>',s,_r.S):
    if '"FAQPage"' in x: s=s.replace(x,json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]},ensure_ascii=False))
s=s.replace('</head>','    <style>h1.jh{font-size:2.5rem;line-height:1.35;} @media(max-width:860px){h1.jh{font-size:clamp(1.55rem,7.4vw,2.05rem);}}</style>\n</head>',1); wr('ja/index.html',s)
swap('ja/script.js',[
 ('1. ゴールドとシルバーのアクセサリー、どちらがより肌を引き立てますか？','1. 顔の近くに着けて、肌がきれいに見えるのはどちらですか？',1),('ゴールドを着けると肌が明るく健康的に見える。','ゴールド。肌が健康的に見える',1),('シルバーを着けると肌が澄んで見える。','シルバー。肌が澄んで見える',1),
 ('2. 長時間紫外線に当たったとき、肌はどのように反応しますか？','2. 日ざしの強いところに長くいると、肌はどうなりますか？',1),('赤くなるより先に、こんがり日焼けして色黒になる。','小麦色に焼けやすい',1),('すぐに赤くなったり、日焼けで肌が痛くなりやすい。','焼けるより先に赤くなりやすい',1),
 ('3. 周囲からよく言われる第一印象の雰囲気は？','3. まわりの人からよく言われる印象は？',1),('穏やかで柔らかく、温かみのあるイメージ。','やわらかい、親しみやすい',1),('はっきりとして清潔感のある、シックなイメージ。','きりっとしている、クール',1),
 ('4. 生まれつきの髪や瞳の色はどちらに近いですか？','4. 地毛と瞳の色はどちらに近いですか？',1),('柔らかいブラウンや明るい茶色系。','明るめの茶色、暖かみのある茶色',1),('はっきりとしたブラックや、とても暗い黒褐色系。','黒、赤みのない暗いこげ茶',1),
 ('title: "Spring Warm", desc: "あなたは生き生きとした温かいエネルギーを持つスプリングウォームです！ピーチ、コーラル、ハニーキャメルカラーが最もよく似合います。"','title: "イエベ春", desc: "暖かくて明るい、澄んだ色から試してみてください。顔の近くには、ピーチ、コーラル、明るいキャメルが向いています。"',1),
 ('title: "Summer Cool", desc: "あなたは澄んでいて爽やかで、上品なオーラを持つサマークールです！ラベンダーとスカイブルーがぴったりです。"','title: "ブルベ夏", desc: "涼しげでやわらかい色から試してみてください。顔の近くには、ラベンダー、ローズ、パウダーブルーが向いています。"',1),
 ('title: "Autumn Warm", desc: "あなたは深みがあり豊かで、上質な雰囲気を漂わせるオータムウォームです！カーキやバーガンディ系の色が魅力を最大限に引き出します。"','title: "イエベ秋", desc: "暖かくて深みのある色から試してみてください。顔の近くには、オリーブ、テラコッタ、チョコレートブラウンが向いています。"',1),
 ('title: "Winter Cool", desc: "あなたはモダンで鮮明、カリスマ性のある雰囲気を持つウィンタークールです！ピュアブラック、ホワイト、ネイビーが顔立ちを引き立てます。"','title: "ブルベ冬", desc: "冷たくてはっきりした色から試してみてください。顔の近くには、真っ白、ネイビー、ロイヤルブルーが向いています。"',1),
 ('"あなたに最適なカラーパレット"','"まず試したい色"',1),
 ('document.getElementById(\'match-guide-title\').innerText = "おすすめスタイリング＆マッチングガイド";','''document.getElementById('match-guide-title').innerText = "次に見るページ";
    const L = '''+json.dumps({fk:[f,gd,[[k,jl(k)] for k in ks]] for f,fk,gd,ks in J.FAM},ensure_ascii=False)+'''[finalTone];
    document.getElementById('next-links').innerHTML = `<a href="/ja/precision/"><strong>${L[0]}の3タイプのどれかを調べる（12タイプ診断）</strong></a><br>色見本を見る：` + L[2].map(x => `<a href="/ja/precision/#${x[0]}">${x[1]}</a>`).join('、') + `<br><a href="/ja/guide/${L[1]}-guide.html">${L[0]}のガイドを読む</a>`;''',1)])
# ---- every Japanese page: footer link, call to action, fonts and line breaks made for Japanese
n=c=0
for f in _g.glob(P+'/ja/**/*.html',recursive=True):
    q=os.path.relpath(f,P); s=rd(q); a='<a href="/ja/guide/">ガイド</a>\n            <a href="/ja/about.html">'; assert s.count(a)==1,q; s=s.replace(a,'<a href="/ja/precision/">12タイプ診断</a>\n            '+a); n+=1
    if '<a href="/ja/#quiz-container" class="btn">' in s and 'cta-card' in s:
        s,k=_r.subn(r'<div class="cta-card">\s*<h3>.*?</h3>\s*<p>.*?</p>\s*<a href="/ja/#quiz-container" class="btn">.*?</a>','<div class="cta-card">\n        <h3>自分のタイプを調べる</h3>\n        <p>17問の無料診断で、12タイプのどれに近いかと、似合う色の見本を見られます。3分ほどで終わります。</p>\n        <a href="/ja/precision/" class="btn">12タイプ診断を始める</a>',s,flags=_r.S); assert k==1,q; c+=1
    s=s.replace('</head>','    <style>body,button,.serif,.logo,h1,h2,h3,.s-hero h1,.s-sec h2,.s-sec h3,.q-panel h2,.btn,.btn-primary,#question-text,h3.panel-title{font-family:"Inter","Hiragino Sans","Hiragino Kaku Gothic ProN","Yu Gothic Medium","Yu Gothic",Meiryo,"Noto Sans JP","Noto Sans CJK JP",sans-serif;} h1,h2,h3,summary,.btn,.btn-primary,.s-btn{word-break:auto-phrase;text-wrap:balance;} p,li,dd,td{line-break:strict;text-wrap:pretty;} .lede,.panel-sub,#result-description,#quiz>section:first-child p{text-wrap:balance;}</style>\n</head>',1); wr(q,s)
print('Japanese pages with the 12-type link',n,'calls to action',c); assert c==14,c
# ---- the 12-type quiz exists in three languages
for l in ('en','ko','ja'):
    q=f'{l}/precision/index.html'; s=rd(q); assert 'hreflang' not in s
    s,k=_r.subn(r'<link rel="canonical"[^>]*>',lambda m:m.group(0)+''.join(f'\n    <link rel="alternate" hreflang="{h}" href="{B}/{x}/precision/">' for h,x in (('ko','ko'),('en','en'),('ja','ja'),('x-default','en'))),s); assert k==1; wr(q,s)
