const VS = {'soft-autumn': 'soft-summer', 'deep-autumn': 'deep-winter', 'light-spring': 'light-summer', 'bright-spring': 'bright-winter'};
// 12-season quiz. Three scores (warm/cool, light/deep, bright/soft) are placed on the season map and the nearest season wins.
// Same questions and map as the Korean version, plus an "in between" answer that scores nothing.
const Q = [
  ['w', 'Look at the veins on your inner wrist in daylight. What color are they?', 'Greenish', 'Blue or purple'],
  ['v', 'What was your hair like as a small child?', 'Blonde or light brown', 'Dark brown or black'],
  ['c', 'You put on a clear, bright red or blue. What do people say?', 'You look lively', 'The color is wearing you'],
  ['w', 'Which jewelry makes your skin look healthier?', 'Gold', 'Silver'],
  ['v', 'How dark is your natural hair now?', 'On the light side', 'On the dark side'],
  ['c', 'How strong is the contrast between your iris and the white of your eye?', 'Strong and sharp', 'Soft and blended'],
  ['w', 'Which white shirt is kinder to your face?', 'Ivory or cream', 'Pure or bluish white'],
  ['v', 'With no makeup on, how do your features look?', 'Light brows and lips, a little faint', 'Dark and clearly defined'],
  ['c', 'How do you look in khaki, gray-beige and other muted colors?', 'Dull and tired', 'Natural and put together'],
  ['w', 'What happens after a long time in the sun?', 'I tan to a golden brown', 'I turn pink or red first'],
  ['v', 'What color are your eyes?', 'Blue, gray, green, hazel or light brown', 'Dark brown or nearly black'],
  ['c', 'Bare-faced, how much contrast is there between your skin, hair and eyes?', 'A lot', 'Not much'],
  ['w', 'In natural light, which cast does your skin have?', 'Golden, peach or olive-yellow', 'Pink, rosy or bluish'],
  ['v', 'How deep is your skin tone overall?', 'Light', 'Medium-deep to deep'],
  ['c', 'What happens when you wear a bold pattern?', 'It suits me', 'It is too much'],
  ['v', 'You wear navy or charcoal near your face. What happens?', 'My face looks heavier', 'My face looks sharper'],
  ['c', 'How do you look in lavender, baby pink and other pastels?', 'A little bland', 'Soft and flattering']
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
    const [, t, a, b] = Q[i]; $('q-t').textContent = t; $('q-c').textContent = `Question ${i + 1} of ${Q.length}`; $('q-b').style.width = i / Q.length * 100 + '%'; $('q-back').hidden = !i;
    $('q-a').replaceChildren(...[[a, 1], [b, -1], ['Somewhere in between', 0]].map(([l, v]) => { const e = document.createElement('button'); e.textContent = l; if (!v) e.className = 'mid'; e.onclick = () => { ans[i] = v; if (++i < Q.length) ask(); else done(); }; return e; }));
  };
  const done = () => {
    const [k, n] = classify(ans), s = D[k]; show('q-res'); $('r-n').textContent = s.name; $('r-t').textContent = s.tag; $('r-i').textContent = s.intro; $('r-d').innerHTML = s.art;
    $('r-go').href = '/en/seasons/' + k + '.html'; $('r-go').textContent = `See your ${s.name} palette`; $('r-x').innerHTML = `Your second-closest season is <a href="/en/seasons/${n}.html">${D[n].name}</a>. If the first palette feels almost right, ${VS[k] === n || VS[n] === k ? `<a href="/en/seasons/${VS[k] === n ? k + '-vs-' + n : n + '-vs-' + k}.html">compare the two side by side</a>` : 'compare the two'}.`;
    ev('quiz_complete', {season: k}); $('quiz').scrollIntoView({block: 'start'});
  };
  const start = () => { i = 0; ans = []; show('q-ask'); ask(); ev('quiz_start'); };
  $('q-go').onclick = start; $('r-again').onclick = start; $('q-back').onclick = () => { i--; ask(); };
}
