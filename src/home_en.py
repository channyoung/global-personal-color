# English home page, quick quiz and guide index in the words English readers use. Executed in build2.py after wording.py.
def swap(q,pairs):
    s=rd(q)
    for a,b,n in pairs: assert s.count(a)==n,(q,s.count(a),a[:70]); s=s.replace(a,b)
    wr(q,s)
T='Free Color Analysis Quiz: What Color Season Are You?'; D='Find your color season for free. Take a 17-question or 4-question color analysis quiz and get your palette with hex codes, outfits and makeup. No sign-up.'
OD='Free online personal color test. Find your Spring, Summer, Autumn, or Winter tone with a visual quiz and a photo color check. Discover your best styling guide.'
Q1='What is color analysis?'; A1='It is a way of finding the colors that look good next to your own skin, eyes and hair. The result is a season, such as Soft Autumn or True Winter, and each season has its own palette.'
Q2='How does the photo check work?'; A2='It averages the color in the middle of your picture and suggests one of four seasons. Lighting changes the answer a lot, so treat it as a hint. The picture stays on your device.'
swap('en/index.html',[
 ('<title>Online Personal Color Test | Find Your Best Seasonal Color</title>',f'<title>{T}</title>',1),(f'<meta name="description" content="{OD}">',f'<meta name="description" content="{D}">',1),
 ('content="Online Personal Color Test | Find Your Seasonal Tone"',f'content="{T}"',2),
 ('Quick and easy personal color analysis with a visual quiz and a photo color check.','Take a free color analysis quiz and get your palette with hex codes, outfits and makeup.',2),
 ('Personal Color Diagnosis','Free color analysis',1),('<h1>Every face has<br>its own <em>season</em></h1>','<h1>What color season<br>are <em>you?</em></h1>',1),
 ('We diagnose your natural skin, eye, and hair color across four seasons, then find the palette that suits you best.','Answer a few questions about your skin, eyes and hair. You get a palette with named colors and hex codes, plus outfit, lipstick and hair ideas.',1),
 ('''<button class="btn-primary" onclick="startQuiz();document.getElementById('quiz-container').scrollIntoView({behavior:'smooth'});">Start your free diagnosis</button>
                <span class="cta-note">4 questions &middot; 1 minute</span>''','''<a class="btn-primary" href="/en/precision/" style="text-decoration:none">Take the 12-season quiz</a>
                <button class="btn-primary" style="background:none;color:var(--ink);box-shadow:inset 0 0 0 1px var(--border-strong)" onclick="startQuiz();document.getElementById('quiz-container').scrollIntoView({behavior:'smooth'});">Quick quiz, 4 questions</button>
                <span class="cta-note" style="flex-basis:100%">Free, no sign-up. The full quiz has 17 questions and takes about 3 minutes.</span>''',1),
 ('href="#guide">Personal Color Guide<','href="#guide">How it works<',1),('href="#quiz-container">Diagnose<','href="#quiz-container">Quick quiz<',1),
 ('<h2 class="serif">Personal Color Guide</h2>','<h2 class="serif">How color analysis works</h2>',1),
 ('Personal color is the curated palette that best complements your natural skin undertones, eyes, and hair. Discovering your tone enhances your radiance.','Color analysis asks three questions about your natural coloring. Is it warm or cool? Is it light or deep? Is it soft or bright?',1),
 ('Every individual is born with unique skin undertones and eye colors. Personal color analysis classifies these traits into four distinct seasons: Spring, Summer, Autumn, and Winter. Understanding your specific palette helps reduce shopping failures and dramatically improves your makeup and styling choices.','The answers place you in Spring, Summer, Autumn or Winter, and each of those splits into three. Once you know your season, shopping gets quicker and the clothes you own are easier to combine.',1),
 ('Take the detailed 12-season quiz &rarr;','See all 12 seasons &rarr;',1),('<p><a href="/en/precision/" style="color:var(--brand)','<p><a href="/en/seasons/" style="color:var(--brand)',1),('Browse the full Personal Color Guide &rarr;','Read the guides &rarr;',1),
 ('<strong>Spring Warm</strong>','<strong>Spring</strong>',1),('<strong>Summer Cool</strong>','<strong>Summer</strong>',1),('<strong>Autumn Warm</strong>','<strong>Autumn</strong>',1),('<strong>Winter Cool</strong>','<strong>Winter</strong>',1),
 ('🎨 Personal Color Analysis Test','Quick quiz: 4 questions',1),('Find your perfect seasonal palette through a few simple visual questions.','A first guess at Spring, Summer, Autumn or Winter in about a minute.',1),('Start Analysis Quiz','Start the quick quiz',1),
 ('🎉 Your Personal Color Result','Your quick result',1),('Restart Quiz','Start again',1),('<h4 id="match-guide-title"></h4>','<h4 id="match-guide-title"></h4>\n                <div id="next-links" style="line-height:2"></div>',1),
 ('Please use a well-lit front-facing photo for accurate analysis. No data leaves your device.','Use a clear photo of your face taken by a window. The picture stays on your device.',1),
 ('Activate Live Camera','Use the camera',1),('📁 Upload Local Photo','Choose a photo',1),('📸 Take Photo & Analyze','Take the photo',1)])
s=rd('en/index.html'); import re as _r
s,n=_r.subn(r'<summary>What is a personal color analysis\?</summary>\s*<p>.*?</p>',f'<summary>{Q1}</summary>\n                <p>{A1}</p>',s,flags=_r.S); assert n==1
s,n=_r.subn(r'<summary>How does the photo check work\?</summary>\s*<p>.*?</p>',f'<summary>{Q2}</summary>\n                <p>{A2}</p>',s,flags=_r.S); assert n==1
extra=''.join(f'\n            <details>\n                <summary>{q}</summary>\n                <p>{a}</p>\n            </details>' for q,a in (('Which quiz should I take?','Take the 12-season quiz if you have three minutes. It scores warmth, depth and brightness separately and names your second-closest season too. The quick quiz looks mainly at warm against cool.'),('Is it really free?','Yes. There is no account and no paid result. We plan to cover the costs with advertising.')))
i=s.index('</details>',s.index(A2))+len('</details>'); s=s[:i]+extra+s[i:]
for j in _r.findall(r'<script type="application/ld\+json">(.*?)</script>',s,_r.S):
    d=json.loads(j)
    if d.get('@type')=='FAQPage':
        d['mainEntity']=[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in ((Q1,A1),(Q2,A2))]; s=s.replace(j,json.dumps(d,ensure_ascii=False))
    elif d.get('description')==OD: s=s.replace(j,j.replace(OD,D))
assert 'ersonal color' not in _r.sub(r'<title>.*?</title>|Find Your Personal Color','',s[s.index('<body'):]),_r.findall(r'.{30}ersonal color.{30}',s[s.index('<body'):]); wr('en/index.html',s)
swap('en/script.js',[
 ('1. Which looks better on you, gold or silver accessories?','1. Which looks better next to your face, gold or silver?',1),('Gold items make my skin look bright and warm.','Gold. My skin looks warm and even.',1),('Silver items look sophisticated and clear.','Silver. My skin looks clear and even.',1),
 ('2. How does your skin react to prolonged sun exposure?','2. What happens to your skin after a long time in the sun?',1),('It tans easily and turns darker.','It tans easily.',1),('It gets red or sunburned easily.','It turns red or burns first.',1),
 ('3. What kind of first impression vibe do you usually get?','3. Which words do people use for your look?',1),('Calm, soft, warm, or friendly image.','Soft, warm or friendly.',1),('Clear, clean, sophisticated, or chic image.','Sharp, clean or polished.',1),
 ('4. What is your natural hair or eye color closer to?','4. Which is closer to your natural hair and eye color?',1),('Soft brown or light warm brown tone.','Golden, light or warm brown.',1),('Sharp black or very dark charcoal tone.','Black or very dark, cool brown.',1),
 ('title: "Spring Warm", desc: "You possess a vibrant and warm energy! Peach, coral, and honey camel are your absolute best colors."','title: "Spring", desc: "Warm, light and clear colors are a good place to start. Try peach, coral and light camel near your face."',1),
 ('title: "Summer Cool", desc: "You have a clear, refreshing, and elegant aura! Lavender and sky blue suit you perfectly."','title: "Summer", desc: "Cool, soft colors are a good place to start. Try lavender, rose and powder blue near your face."',1),
 ('title: "Autumn Warm", desc: "You project a deep, rich, and luxurious atmosphere! Earthy natural colors like khaki and deep burgundy maximize your charm."','title: "Autumn", desc: "Warm, earthy colors are a good place to start. Try olive, rust and chocolate brown near your face."',1),
 ('title: "Winter Cool", desc: "You carry a modern, sharp, and charismatic vibe! Pure black, crisp white, and vivid tones like deep navy make your features striking."','title: "Winter", desc: "Cool, strong colors are a good place to start. Try pure white, navy and royal blue near your face."',1),
 ('"Best Color Palette for You"','"A few colors to try first"',1),
 ('document.getElementById(\'match-guide-title\').innerText = "Styling & Matching Guide";','''document.getElementById('match-guide-title').innerText = "Where to go next";
    const L = {spring: ['spring-warm', ['light-spring','true-spring','bright-spring']], summer: ['summer-cool', ['light-summer','true-summer','soft-summer']], autumn: ['autumn-warm', ['soft-autumn','true-autumn','deep-autumn']], winter: ['winter-cool', ['deep-winter','true-winter','bright-winter']]}[finalTone];
    const T = finalTone[0].toUpperCase() + finalTone.slice(1), cap = x => x.split('-').map(w => w[0].toUpperCase() + w.slice(1)).join(' ');
    document.getElementById('next-links').innerHTML = `<a href="/en/precision/"><strong>Find out which ${T} you are</strong></a><br>Or look at the palettes: ` + L[1].map(k => `<a href="/en/seasons/${k}.html">${cap(k)}</a>`).join(', ') + `<br><a href="/en/guide/${L[0]}-guide.html">Read the ${T} guide</a>`;''',1)])
# guides: tags, index and the call to action
import glob as _g
n=0
for f in _g.glob(P+'/en/guide/*.html'):
    q=os.path.relpath(f,P); s=o=rd(q)
    for a in ('Spring Warm','Summer Cool','Autumn Warm','Winter Cool'): s=s.replace(f'">{a}</span>',f'">{a.split()[0]}</span>')
    if 'Get a free diagnosis in under a minute with 4 questions and a photo color check.' in s:
        s=s.replace('Get a free diagnosis in under a minute with 4 questions and a photo color check.','The free quiz has 17 questions, takes about three minutes and gives you one of 12 seasons with a full palette.').replace('<a href="/en/#quiz-container" class="btn">','<a href="/en/precision/" class="btn">'); n+=1
    if q.endswith('index.html'):
        for a,b in (('<h1 class="serif">Personal Color Guide</h1>','<h1 class="serif">Color analysis guides</h1>'),): assert s.count(a)==1; s=s.replace(a,b)
        s=_r.sub(r'<title>.*?</title>','<title>Color Analysis Guides: Undertone, Makeup, Hair and Clothes</title>',s,count=1); s=_r.sub(r'(property="og:title" content=")[^"]*',r'\1Color Analysis Guides',s)
        s=s.replace('Guides to personal color: finding your undertone and season,','Guides to color analysis: finding your undertone and season,')
        card=''.join(f'''
            <a class="article-card" href="{p}">
                <span class="tag tag-basic">Compare</span>
                <h3>{S[c['a']]['name']} vs {S[c['b']]['name']}</h3>
                <p>{E(c['sub'],quote=False)}</p>
            </a>''' for p,c in zip(VS,CMP))
        k='The result comes with a full palette.</p>\n            </a>'; assert s.count(k)==1; s=s.replace(k,k+card)
    if s!=o: wr(q,s)
print('guide pages pointing to the 12-season quiz',n); assert n==14
