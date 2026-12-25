// 12-season quiz. Three scores (warm/cool, light/deep, bright/soft) are placed on the season map and the nearest season wins.
// Chinese version. Same axes, order and map as /en/precision/quiz.js.
const Q = [
 [
  "w",
  "在明亮的窗边看手腕内侧，血管是什么颜色？",
  "偏绿",
  "偏蓝或偏紫"
 ],
 [
  "v",
  "小时候的头发更接近哪一种？",
  "偏棕色，比较浅",
  "接近黑色"
 ],
 [
  "c",
  "穿上很正的红色或蓝色衣服，看起来怎么样？",
  "人很有精神",
  "只看得到衣服"
 ],
 [
  "w",
  "戴哪一种首饰，皮肤看起来更好？",
  "黄金",
  "银饰"
 ],
 [
  "v",
  "现在的天生发色有多深？",
  "偏浅，阳光下看得出棕色",
  "偏深，阳光下也接近黑色"
 ],
 [
  "c",
  "黑眼珠和眼白的边界看起来怎么样？",
  "很清楚",
  "比较柔和"
 ],
 [
  "w",
  "哪一种白衬衫更显气色？",
  "象牙白、米白",
  "纯白、偏蓝的白"
 ],
 [
  "v",
  "素颜的时候，五官看起来怎么样？",
  "眉毛和嘴唇颜色浅，比较淡",
  "眉毛和睫毛颜色深，很清楚"
 ],
 [
  "c",
  "穿卡其色、灰米色这类低饱和颜色时？",
  "显得没精神",
  "自然又得体"
 ],
 [
  "w",
  "在大太阳下待久了，皮肤会怎么样？",
  "容易晒成小麦色",
  "还没晒黑就先发红"
 ],
 [
  "v",
  "瞳孔的颜色更接近哪一种？",
  "浅棕色、琥珀色",
  "深棕色、接近黑色"
 ],
 [
  "c",
  "皮肤、头发和眼睛的颜色差别大吗？",
  "差别大，对比明显",
  "差别小，看起来柔和"
 ],
 [
  "w",
  "在自然光下，皮肤偏什么颜色？",
  "偏黄、偏桃色",
  "偏粉、偏青"
 ],
 [
  "v",
  "整体肤色更接近哪一种？",
  "偏白",
  "中等到偏深"
 ],
 [
  "c",
  "穿大图案或撞色的衣服时？",
  "撑得住，常被夸",
  "人被图案盖过去"
 ],
 [
  "v",
  "把藏青或炭灰色衣服放在脸旁边，会怎么样？",
  "脸显得沉重",
  "脸显得更清楚"
 ],
 [
  "c",
  "穿薰衣草紫、婴儿粉这类浅色时？",
  "有点寡淡",
  "柔和好看"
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
    const [, t, a, b] = Q[i]; $('q-t').textContent = t; $('q-c').textContent = `第 ${i + 1} 题，共 ${Q.length} 题`; $('q-b').style.width = i / Q.length * 100 + '%'; $('q-back').hidden = !i;
    $('q-a').replaceChildren(...[[a, 1], [b, -1], ['说不准', 0]].map(([l, v]) => { const e = document.createElement('button'); e.textContent = l; if (!v) e.className = 'mid'; e.onclick = () => { ans[i] = v; if (++i < Q.length) ask(); else done(); }; return e; }));
  };
  const done = () => {
    const [k, n] = classify(ans), s = D[k]; show('q-res'); $('r-n').textContent = s.name; $('r-t').textContent = s.tag; $('r-i').textContent = s.intro; $('r-d').innerHTML = document.querySelector('#' + k + ' .drape').innerHTML;
    $('r-go').href = '#' + k; $('r-go').textContent = '查看' + s.name + '适合的颜色'; $('r-x').innerHTML = `第二接近的是<a href="#${n}">${D[n].name}</a>。如果觉得结果不太像自己，可以把两组颜色放在一起比较。`;
    ev('quiz_complete', {season: k}); $('quiz').scrollIntoView({block: 'start'});
  };
  const start = () => { i = 0; ans = []; show('q-ask'); ask(); ev('quiz_start'); };
  $('q-go').onclick = start; $('r-again').onclick = start; $('q-back').onclick = () => { i--; ask(); };
}
