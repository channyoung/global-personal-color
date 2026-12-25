// 12-season quiz. Three scores (warm/cool, light/deep, bright/soft) are placed on the season map and the nearest season wins.
// Japanese version. Same axes, order and map as /en/precision/quiz.js.
const Q = [
 [
  "w",
  "明るい窓辺で手首の内側を見ると、血管は何色に見えますか？",
  "緑っぽい",
  "青か紫っぽい"
 ],
 [
  "v",
  "子どものころの髪はどちらに近かったですか？",
  "茶色っぽくて明るめだった",
  "黒に近かった"
 ],
 [
  "c",
  "はっきりした赤や青の服を着ると、どう見えますか？",
  "顔がいきいきして見える",
  "服だけが目立ってしまう"
 ],
 [
  "w",
  "肌がきれいに見えるアクセサリーはどちらですか？",
  "ゴールド",
  "シルバー"
 ],
 [
  "v",
  "今の地毛の明るさはどちらに近いですか？",
  "明るめで、日に当たると茶色く見える",
  "暗めで、日に当たっても黒っぽい"
 ],
 [
  "c",
  "黒目と白目の境目はどう見えますか？",
  "くっきりしている",
  "やわらかくなじんでいる"
 ],
 [
  "w",
  "顔色がよく見える白いシャツはどちらですか？",
  "アイボリーや生成り",
  "真っ白や青みのある白"
 ],
 [
  "v",
  "すっぴんのとき、顔のパーツはどう見えますか？",
  "眉や唇の色が薄く、ふんわりしている",
  "眉やまつ毛が濃く、はっきりしている"
 ],
 [
  "c",
  "カーキやグレージュなどのくすみカラーを着ると？",
  "地味で疲れて見える",
  "自然で上品に見える"
 ],
 [
  "w",
  "日ざしの強いところに長くいると、肌はどうなりますか？",
  "小麦色に焼けやすい",
  "焼けるより先に赤くなりやすい"
 ],
 [
  "v",
  "瞳の色はどちらに近いですか？",
  "明るい茶色やヘーゼル",
  "濃いこげ茶や黒に近い色"
 ],
 [
  "c",
  "肌、髪、瞳の色の差は大きいほうですか？",
  "差が大きく、くっきりした印象",
  "差が小さく、やわらかい印象"
 ],
 [
  "w",
  "自然光で見ると、肌はどんな色みですか？",
  "黄みやピーチっぽい",
  "ピンクや青みがある"
 ],
 [
  "v",
  "肌の明るさはどちらに近いですか？",
  "明るめ",
  "中間から濃いめ"
 ],
 [
  "c",
  "大きな柄や派手な配色の服を着ると？",
  "似合うと言われる",
  "柄に負けてしまう"
 ],
 [
  "v",
  "紺やチャコールの服を顔のそばに置くと？",
  "顔が重く見える",
  "顔が引き締まって見える"
 ],
 [
  "c",
  "ラベンダーやベビーピンクなど、淡い色を着ると？",
  "少しぼんやりする",
  "やさしくなじむ"
 ]
];
const MAP = {'light-spring': [.55, 1, .35], 'true-spring': [.65, .5, .6], 'bright-spring': [.45, .35, 1], 'light-summer': [-.45, 1, -.35], 'true-summer': [-.65, .5, -.6], 'soft-summer': [-.45, .35, -1], 'soft-autumn': [.45, -.35, -1], 'true-autumn': [.65, -.5, -.6], 'deep-autumn': [.45, -1, -.35], 'deep-winter': [-.45, -1, .35], 'true-winter': [-.65, -.5, .6], 'bright-winter': [-.45, -.35, 1]};
function classify(ans) {
  const s = {w: 0, v: 0, c: 0}; Q.forEach(([k], i) => { s[k] += ans[i] || 0; });
  const p = [s.w / 5, s.v / 6, s.c / 6];
  return Object.entries(MAP).map(([k, m]) => [k, m.reduce((d, x, i) => d + (x - p[i]) ** 2, 0)]).sort((a, b) => a[1] - b[1]).map(x => x[0]);
}
if (typeof document !== 'undefined') {
  const $ = id => document.getElementById(id), D = JSON.parse($('season-data').textContent); let i = 0, ans = [];
  const ev = (n, p) => { try { gtag('event', n, p); } catch (e) {} };
  const show = id => ['q-start', 'q-ask', 'q-res'].forEach(x => { $(x).hidden = x !== id; });
  const ask = () => {
    const [, t, a, b] = Q[i]; $('q-t').textContent = t; $('q-c').textContent = `${i + 1} / ${Q.length}問目`; $('q-b').style.width = i / Q.length * 100 + '%'; $('q-back').hidden = !i;
    $('q-a').replaceChildren(...[[a, 1], [b, -1], ['どちらとも言えない', 0]].map(([l, v]) => { const e = document.createElement('button'); e.textContent = l; if (!v) e.className = 'mid'; e.onclick = () => { ans[i] = v; if (++i < Q.length) ask(); else done(); }; return e; }));
  };
  const done = () => {
    const [k, n] = classify(ans), s = D[k]; show('q-res'); $('r-n').textContent = s.name; $('r-t').textContent = s.tag; $('r-i').textContent = s.intro; $('r-d').innerHTML = document.querySelector('#' + k + ' .drape').innerHTML;
    $('r-go').href = '#' + k; $('r-go').textContent = s.name + 'の似合う色を見る'; $('r-x').innerHTML = `2番目に近いのは<a href="#${n}">${D[n].name}</a>です。しっくりこないときは、両方の色を見比べてみてください。`;
    ev('quiz_complete', {season: k}); $('quiz').scrollIntoView({block: 'start'});
  };
  const start = () => { i = 0; ans = []; show('q-ask'); ask(); ev('quiz_start'); };
  $('q-go').onclick = start; $('r-again').onclick = start; $('q-back').onclick = () => { i--; ask(); };
}
