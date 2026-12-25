# Comparison pages for neighboring seasons. Executed inside build2.py (uses shell, wr, S, art, tile, E, B, TODAY, _chipc).
import urllib.parse
CMP=[
dict(a='soft-autumn',b='soft-summer',alias='Muted Autumn and Muted Summer',
 desc="Soft Autumn and Soft Summer are both muted and low in contrast. Compare their colors side by side and use a simple fabric test to find yours.",
 sub="Both are muted and low in contrast. Soft Autumn has a little gold in it, and Soft Summer has a little blue.",
 share=["These two seasons sit next to each other, so they have a lot in common. Hair, skin and eyes blend together, very bright colors wear you, and plain black looks hard next to the face. If a friend says you look good in \"washed out\" colors, you are probably in one of these two.",
        "Temperature is the only real difference, and it is a small one. That is why gold and silver tests often give no clear answer here. Fabric shows more than jewelry, because it covers more of your skin's surroundings."],
 rows=[('White','Oatmeal','Pearl Gray'),('Everyday neutral','Camel','Rose Taupe'),('Darkest neutral','Cocoa','Soft Charcoal'),('Red','Brick Rose','Raspberry Haze'),('Pink','Clay Pink','Dusty Rose'),('Green','Sage','Eucalyptus'),('Blue','Faded Teal','Denim'),('Lipstick','Soft Brick','Dusty Berry')],
 metal=('Brushed gold, antique brass','Brushed silver, pewter'),
 test=[('Camel','Rose Taupe','Start here. Camel makes Soft Autumn skin look healthy. On Soft Summer it can turn the skin sallow, while rose taupe evens it out.'),
       ('Sage','Eucalyptus','Both are gray greens. Look at the skin around your mouth. If sage adds yellow there, you are on the Summer side.'),
       ('Dusty Peach','Shell Pink','Hold these at lip level. The better one makes your bare lips look a little more colorful.'),
       ('Cocoa','Soft Charcoal','The dark pair shows shadows. Pick the one that leaves the area under your eyes lighter.')],
 both=(('soft-autumn','Faded Teal'),('soft-summer','Smoky Teal'),('soft-autumn','Rosewood'),('soft-summer','Eucalyptus')),
 bothtxt="Grayed teal, rosewood and gray green suit both seasons. Until you are sure, build outfits around them and skip pure black, bright white and anything neon.",
 wrong=["You judged by eye color. Hazel, gray green and soft brown eyes appear in both seasons.","Your hair is dyed. Golden highlights make Soft Summer look warmer than it is, and an ash toner does the opposite to Soft Autumn.","You compared bright colors. Both seasons reject them, so the test says nothing. Use muted fabrics."]),
dict(a='deep-autumn',b='deep-winter',alias='Dark Autumn and Dark Winter',
 desc="Deep Autumn and Deep Winter both wear dark, rich colors. Compare espresso with black and rust with burgundy to see which side you are on.",
 sub="Both need dark, rich colors. Deep Autumn wants brown and gold in the mix, and Deep Winter wants black and blue.",
 share=["You may also see these called Dark Autumn and Dark Winter. The names mean the same thing. In both seasons, depth is the main feature: dark hair, dark eyes, and a face that looks unfinished in pastels.",
        "Skin can be fair, olive, brown or very deep in either season, so depth of skin will not help you choose. What separates them is whether the darkness looks better warm or cool."],
 rows=[('White','Warm Ivory','Clean White'),('Everyday dark','Espresso','Midnight'),('Black','Warm Black','True Black'),('Red','Tomato','Cherry'),('Wine','Oxblood','Burgundy'),('Green','Forest','Pine'),('Blue green','Deep Teal','Petrol'),('Lipstick','Brick','Black Cherry')],
 metal=('Yellow gold, bronze, copper','Silver, platinum, white gold'),
 test=[('Espresso','True Black','The most useful pair. If black sharpens your jaw and eyes, think Winter. If it leaves a gray shadow and espresso does not, think Autumn.'),
       ('Warm Ivory','Clean White','Use shirts for this one. The wrong white looks dirty or glaring, and the right one simply looks white.'),
       ('Burnt Orange','Cherry','Deep Winter skin often looks tired in burnt orange. Deep Autumn wears it easily and finds cherry red a little cold.'),
       ('Forest','Pine','A close call, so do it last. Forest has yellow in it, and pine has blue.')],
 both=(('deep-autumn','Deep Teal'),('deep-winter','Petrol'),('deep-autumn','Aubergine'),('deep-autumn','Oxblood')),
 bothtxt="Very dark teal, aubergine and wine red work for both. They are good choices for a coat or a suit if you want to buy before you are certain.",
 wrong=["You assumed that olive skin is warm. Olive has green in it and turns up in both seasons.","You tested lipstick over foundation. If the foundation is too warm or too cool, it decides the result.","You like black, so you chose Winter. Many Deep Autumns wear black out of habit. Compare it with espresso before you decide."]),
dict(a='light-spring',b='light-summer',alias='Light Warm Spring and Light Cool Summer',
 desc="Light Spring and Light Summer are both pale and delicate. Compare peach with shell pink and sand with dove gray to see which palette is yours.",
 sub="Both are light and delicate. Light Spring leans peach and butter yellow, and Light Summer leans pink and powder blue.",
 share=["In both seasons, everything is on the light side: hair, brows, lashes and eyes. Dark colors look heavy, and most people here have been told they look tired in black.",
        "The border between them is soft, and both can borrow a few colors from the other. Look for the side that makes your skin look even. A color that is only slightly off will show up as redness or a yellow cast around the nose and mouth."],
 rows=[('White','Warm White','Milk'),('Everyday neutral','Light Sand','Dove'),('Darkest neutral','Soft Navy','Dusty Navy'),('Red','Poppy','Strawberry'),('Pink','Coral Pink','Shell Pink'),('Green','Mint','Seafoam'),('Blue','Light Periwinkle','Baby Blue'),('Lipstick','Light Coral','Petal Pink')],
 metal=('Light yellow gold, rose gold','Fine silver, white gold'),
 test=[('Peach','Shell Pink','The classic test. On Light Summer, peach looks yellow and separate from the skin. On Light Spring, shell pink brings out redness.'),
       ('Light Sand','Dove','Neutrals show the difference clearly because nothing distracts from the skin. The wrong one makes the face look flat.'),
       ('Warm White','Milk','The difference is tiny on a hanger. Put one over each shoulder and look from two steps away.'),
       ('Poppy','Strawberry','Try these last, as lip colors if you can. One will look like a lipstick, and the other like your own lips on a good day.')],
 both=(('light-spring','Aqua'),('light-summer','Pale Aqua'),('light-summer','Melon Ice'),('light-spring','Light Periwinkle')),
 bothtxt="Light aqua, soft melon and pale periwinkle suit both seasons. A light, slightly gray navy is a safe dark color for either one.",
 wrong=["You decided by hair color alone. Many Light Springs go darker or ashier with age, and the skin does not follow.","You compared a pale color with a dark one. The pale one always wins here. Compare two colors of the same lightness.","You have rosy cheeks and chose Summer. Pink cheeks are common in both. Look at the neck and the jaw."]),
dict(a='bright-spring',b='bright-winter',alias='Clear Spring and Clear Winter',
 desc="Bright Spring and Bright Winter both need vivid color. Compare coral with hot pink and ivory with pure white to find out which one is yours.",
 sub="Both need vivid, clear color. Bright Spring looks best with a hint of sunshine in it, and Bright Winter with a hint of ice.",
 share=["These seasons are also called Clear Spring and Clear Winter. Eyes are the giveaway in both: bright, sharp and easy to notice from across a room. There is usually a strong contrast between hair and skin.",
        "Muted colors fail on both, so if sage, taupe and dusty pink make you disappear, you are in the right place. From here, ask only whether the brightness should be warm or cool."],
 rows=[('White','Bright Ivory','Pure White'),('Everyday neutral','Clear Beige','Silver Gray'),('Darkest neutral','Dark Cocoa','True Black'),('Red','Poppy','Scarlet'),('Pink','Bright Pink','Hot Pink'),('Yellow','Clear Yellow','Lemon'),('Green','Kelly Green','Emerald'),('Blue','Azure','Electric Blue'),('Lipstick','Hot Coral Lip','Bright Berry')],
 metal=('Polished gold, and silver too','Mirror-polished silver, platinum'),
 test=[('Hot Coral','Hot Pink','Go straight for the strongest pair. Watch your eyes. They should look brighter while the skin stays calm.'),
       ('Bright Ivory','Pure White','Bright Winter can take a true optic white. On Bright Spring it often looks a little blue and hard.'),
       ('Clear Yellow','Lemon','Yellow is fussy, which makes it useful. Lemon has a green edge that Spring skin tends to pick up.'),
       ('Dark Cocoa','True Black','Bright Springs wear black better than other Springs do, so a tie here is normal. Let the first three pairs decide.')],
 both=(('bright-spring','Bright Navy'),('bright-spring','Turquoise'),('bright-spring','Violet Pop'),('bright-winter','Emerald')),
 bothtxt="Bright navy, turquoise, clear violet and emerald are shared territory. Bright navy is the easiest neutral for both, and it flatters more reliably than black.",
 wrong=["You tested at night. Vivid colors look almost the same under warm bulbs. Use daylight.","You ruled out bright seasons because you feel shy in color. Taste and coloring are separate questions.","You looked at the color instead of the face. Ask a friend which one makes them look at your eyes."])]
def _find(k,n):
    for f in ('neutrals','colors','accents','lips'):
        for c in S[k][f]:
            if c.split('#')[0]==n: return c
    raise KeyError((k,n))
slug=lambda c:f"{c['a']}-vs-{c['b']}"
def compare_pages():
    made=[]
    for c in CMP:
        a,b=c['a'],c['b']; A,Bn=S[a]['name'],S[b]['name']; path=f'/en/seasons/{slug(c)}.html'; img=f'/images/pins/{a}-or-{b}.jpg'
        sp=lambda n:n.replace(' Lip','')
        def cell(k,n): h=hx(_find(k,n)); return f'<td><span class="cs{lt(h)}" style="background:{h};color:{ink(h)}">{E(sp(n))}</span></td>'
        pin='https://www.pinterest.com/pin/create/button/?'+urllib.parse.urlencode({'url':B+path,'media':B+img,'description':f'{A} or {Bn}? The same clothes in both palettes.'})
        others=''.join(f'<li><a href="/en/seasons/{slug(o)}.html">{S[o["a"]]["name"]} vs {S[o["b"]]["name"]}</a></li>' for o in CMP if o is not c)
        body=f'''    <main class="wrap">
    <section class="s-sec vs-top" style="border-top:0;padding-top:26px"><h1>{A} vs {Bn}</h1><p class="vs-sub">{E(c['sub'])}</p>
        <div class="vs-pair"><a href="/en/seasons/{a}.html"><div class="drape">{art(a,'v'+a)}</div><strong>{A}</strong><span>{E(S[a]['tag'])}</span></a><a href="/en/seasons/{b}.html"><div class="drape">{art(b,'v'+b)}</div><strong>{Bn}</strong><span>{E(S[b]['tag'])}</span></a></div></section>
    <section class="s-sec"><h2>What they share</h2>{''.join(f'<p>{E(x,quote=False)}</p>' for x in c['share'])}</section>
    <section class="s-sec"><h2>The same item in each palette</h2>
        <table class="vs-table"><thead><tr><td></td><th scope="col">{A}</th><th scope="col">{Bn}</th></tr></thead>{''.join(f'<tr><th scope="row">{E(l)}</th>{cell(a,x)}{cell(b,y)}</tr>' for l,x,y in c['rows'])}<tr><th scope="row">Metal</th><td class="t">{E(c['metal'][0])}</td><td class="t">{E(c['metal'][1])}</td></tr></table></section>
    <section class="s-sec"><h2>A four-step fabric test</h2><p>Stand by a window with a bare face. Hold clothes or paper in these colors under your chin, one after the other, and look at your skin. Exact shades do not matter as long as the two are close in depth.</p>
        {''.join(f'<div class="swap"><div class="c">{blk(_find(a,x))}{blk(_find(b,y))}</div><p>{E(t,quote=False)}</p></div>' for x,y,t in c['test'])}</section>
    <section class="s-sec s-two"><div><h2>Colors that suit both</h2><p>{E(c['bothtxt'])}</p><p>{' '.join(f'<span class="cs{lt(hx(_find(k,n)))}" style="background:{hx(_find(k,n))};color:{ink(hx(_find(k,n)))}">{E(n)}</span>' for k,n in c['both'])}</p></div><div><h2>Why people pick the wrong one</h2><ul>{''.join(f'<li>{E(x,quote=False)}</li>' for x in c['wrong'])}</ul></div></section>
    <section class="s-sec savecard"><img src="{img}" width="1000" height="1500" loading="lazy" alt="The same five clothes in {A} and {Bn} colors"><div><h2>Still undecided?</h2><p>The 12-season quiz scores warmth, depth and brightness separately, and it shows your second-closest season as well. It takes about three minutes.</p><div class="row"><a class="s-btn" href="/en/precision/">Take the free quiz</a><a class="s-btn line" href="{E(pin)}" target="_blank" rel="noopener">Save to Pinterest</a></div><p style="margin-top:28px">Other close pairs:</p><ul>{others}</ul></div></section>
    </main>'''
        title=f'{A} vs {Bn}: How to Tell the Difference'
        wr(path[1:],shell(path,title,c['desc'],body,img,ld={"@type":"Article","headline":f"{A} vs {Bn}: how to tell the difference","description":c['desc'],"image":B+img,"datePublished":TODAY,"dateModified":TODAY,"author":{"@type":"Organization","name":"Find Your Personal Color","url":B+"/en/about.html"},"publisher":{"@type":"Organization","name":"Find Your Personal Color"},"mainEntityOfPage":B+path,"inLanguage":"en"},crumb=f'<a href="/en/seasons/">12 Seasons</a> / {A} vs {Bn}'))
        made.append(path)
        # links from both season pages
        for k,o in ((a,b),(b,a)):
            q=f'en/seasons/{k}.html'; s=rd(q); h=f'<p><a href="/en/seasons/{o}.html"><strong>{S[k]["name"]} or {S[o]["name"]}</strong></a><br>'; assert s.count(h)==1,(k,o)
            i=s.index(h); j=s.index('</p>',i); wr(q,s[:j]+f' <a href="{path}">Compare the two side by side</a>.'+s[j:])
    li=''.join(f'<a href="{p}"><strong>{S[c["a"]]["name"]} vs {S[c["b"]]["name"]}</strong><span>{E(c["alias"])}</span></a>' for p,c in zip(made,CMP))
    sub('en/seasons/index.html','<h2>Seasons next to each other</h2>','<h2 id="compare">Seasons next to each other</h2>')
    sub('en/seasons/index.html','    </main>',f'    <section class="s-sec"><h2>Compare close seasons</h2><div class="types vs-list">{li}</div></section>\n    </main>')
    sub('en/precision/index.html','<section class="s-sec"><h2>All 12 results</h2>',f'<section class="s-sec"><h2>Stuck between two seasons?</h2><div class="types vs-list">{li}</div></section>\n    <section class="s-sec"><h2>All 12 results</h2>')
    wr('en/seasons/season.css',rd('en/seasons/season.css')+'''
/* comparison pages */
.vs-top h1{font-family:'Fraunces',serif;font-weight:500;font-size:clamp(2.1rem,5vw,3.3rem);line-height:1.06;letter-spacing:-0.02em;margin:0 0 14px;}
.s-sec p.vs-sub{font-size:1.12rem;color:var(--ink);max-width:56ch;margin:0 0 30px;line-height:1.65;}
.vs-pair{display:grid;grid-template-columns:1fr 1fr;gap:22px;} .vs-pair a{text-decoration:none;} .vs-pair .drape{aspect-ratio:10/7;margin-bottom:12px;} .vs-pair strong{display:block;font-size:1.15rem;} .vs-pair span{color:var(--ink-soft);font-size:.92rem;}
.vs-table{width:100%;max-width:820px;border-collapse:collapse;table-layout:fixed;} .vs-table th,.vs-table td{text-align:left;padding:7px 14px 7px 0;font-size:.94rem;} .vs-table th[scope=row]{width:26%;font-weight:600;} .vs-table td.t{color:var(--ink-soft);vertical-align:top;padding-top:12px;} .vs-table tr:last-child th{vertical-align:top;padding-top:12px;}
.cs{display:inline-block;padding:10px 14px;border-radius:4px;font-size:.88rem;font-weight:600;line-height:1.3;margin:0 4px 6px 0;} .cs.lt{box-shadow:inset 0 0 0 1px var(--border-strong);} .vs-table .cs{display:block;margin:0;}
.vs-list{grid-template-columns:repeat(4,1fr);} .vs-list a{border-top:2px solid var(--ink);padding-top:14px;}
@media(max-width:860px){.vs-list{grid-template-columns:1fr 1fr;}} @media(max-width:480px){.vs-pair{gap:12px;} .vs-table th,.vs-table td{padding-right:8px;font-size:.84rem;} .cs{padding:9px 10px;font-size:.8rem;} .vs-table th[scope=row]{width:27%;}}
''')
    print('comparison pages',len(made)); return made
