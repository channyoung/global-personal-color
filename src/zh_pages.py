# Simplified Chinese home page, quick quiz and the 12-type quiz page. Executed in build2.py after ja_pages.py.
import zh_data as Z
ZT=Z.TYPE; zl=lambda k:ZT[k][0]
# one name per season everywhere: the older articles said "春季暖色" where readers say "春季型"
OLD={'春季暖色':'春季型','夏季冷色':'夏季型','秋季暖色':'秋季型','冬季冷色':'冬季型'}
for f in _g.glob(P+'/zh/**/*.html',recursive=True):
    q=os.path.relpath(f,P); s=o=rd(q)
    for a,b in OLD.items(): s=s.replace(a,b)
    if s!=o: wr(q,s)
quiz_page('zh',Z,dict(lang='Chinese',locale='zh_CN',cur='CNY',home='首页',crumb='12季型测试',h1='12季型个人色彩测试',
 title='12季型测试（免费）｜17题测出适合你的颜色，附色卡',desc='免费的12季型个人色彩测试，共17题。看看自己最接近浅春、暖春、净春、柔夏、柔秋、深冬等12型中的哪一型，并查看适合的颜色、口红色和发色。无需注册。',
 lead='一共17题，问的是皮肤、眼睛、头发和平时穿的衣服，大约3分钟。免费，无需注册，答案只在你的设备上计算。',
 before=('开始之前','最好先卸妆，站在明亮的窗边，对着镜子回答。染过的头发请扎到后面。拿不准的题目，就选“说不准”。'),start='开始测试',back='上一题',see='查看适合的颜色',again='重新测试',
 how=('结果是怎么算的','5题看偏黄和偏蓝的颜色哪种更合适，6题看深浅，6题看鲜艳程度。三个分数对应到12季型的位置图上，离得最近的那一型就是结果。'),
 trust=('结果准不准？','测试看不到你的脸，答案不同，结果就会不同。可以找两件衣服，一件是结果里适合的颜色，一件是不适合的颜色，在窗边分别放到脸旁边比较。想了解线下诊断的区别，请看<a href="/zh/guide/draping-vs-online-quiz.html">这篇文章</a>。'),
 types=('12季型适合的颜色','点一下颜色就能复制色号。屏幕和布料的颜色会有差别，请当作参考。'),guide='阅读{}指南',
 fam={'春季型':'温暖、干净的颜色。三种类型的区别在于深浅和鲜艳程度。','夏季型':'清凉、柔和的颜色。从浅色到带烟熏感的颜色都有。','秋季型':'温暖、浓郁的颜色。从灰一点的颜色到很深的颜色都有。','冬季型':'偏冷、干脆的颜色。有很深的颜色、冰一样浅的颜色，也有很鲜艳的颜色。'},
 note='个人色彩是一种穿搭参考方法，不是科学检测。不同机构的分类和叫法会有差别。',copied='已复制',rail='{}颜色的衣服挂在衣架上',
 labels=('基础色','适合的颜色','口红色','发色','首饰','可以换掉的颜色','容易混淆的类型'),swap='用{1}代替{0}',count='第 ${i + 1} 题，共 ${Q.length} 题',mid='说不准',
 go="'查看' + s.name + '适合的颜色'",second='第二接近的是<a href="#${n}">${D[n].name}</a>。如果觉得结果不太像自己，可以把两组颜色放在一起比较。'))
# ---- home page
TZ='个人色彩测试（免费）｜测出你的四季型和12季型，冷皮还是暖皮'; T0='个人色彩测试 | 找到最适合你的四季色彩'
D0=_r.search(r'<meta name="description" content="(.*?)">',rd('zh/index.html')).group(1)
DZ='免费的个人色彩测试。回答17个问题，看看自己是冷皮还是暖皮，最接近春、夏、秋、冬12季型中的哪一型，并查看适合的颜色、口红色和发色。也可以用摄像头或照片检测颜色。无需注册。'
FAQ=[('什么是个人色彩测试？','它是一种找出适合自己颜色的方法，看的是颜色和皮肤、眼睛、头发放在一起是否协调。结果分为春季型、夏季型、秋季型和冬季型，也可以再细分成12季型。'),
 ('应该做哪一个测试？','有3分钟的话，建议做12季型测试。它会分别看冷暖、深浅和鲜艳程度，还会告诉你第二接近的类型。4题的快速测试只能大致看出偏冷还是偏暖。'),
 ('拍照检测是怎么工作的？','它会计算照片中间部分的平均颜色，然后从四个季型里推荐一个。这里没有使用AI。光线对结果影响很大，请只当作参考。照片只在你的设备上处理，不会上传。'),
 ('测试准吗？','答案和光线都会影响结果，所以不能保证一定准。建议在窗边把适合的颜色和不适合的颜色分别放到脸旁边，用眼睛确认。'),
 ('真的免费吗？','是的。不需要注册，也没有付费结果。我们计划用广告收入支付网站的费用。')]
faq=''.join(f'\n            <details>\n                <summary>{q}</summary>\n                <p>{a}</p>\n            </details>' for q,a in FAQ)
s=rd('zh/index.html')
for a,b,n in [(f'<title>{T0} | Find Your Personal Color</title>',f'<title>{TZ}</title>',1),(f'content="{T0}"',f'content="{TZ}"',2),(D0,DZ,2),('通过视觉问答和照片色彩检测，快速免费诊断你的个人色彩。','免费测试你的四季型和12季型，附适合的颜色、口红色和发色。也可以拍照检测颜色。',2),
 ('Personal Color Diagnosis','免费，无需注册',1),('<h1>你的脸也有<br>属于自己的<em>季节</em></h1>','<h1 class="zhh">个人色彩测试<br><em>找到适合你的颜色</em></h1>',1),
 ('通过四季分析你天生的肤色、瞳色与发色，为你找到最适合的专属色彩搭配。','回答几个关于皮肤、眼睛和头发的问题，看看自己是冷皮还是暖皮，最接近12季型中的哪一型。结果附有适合的颜色、口红色和发色。',1),
 ('''<button class="btn-primary" onclick="startQuiz();document.getElementById('quiz-container').scrollIntoView({behavior:'smooth'});">免费开始诊断</button>
                <span class="cta-note">4个问题 · 用时1分钟</span>''','''<a class="btn-primary" href="/zh/precision/" style="text-decoration:none">开始12季型测试</a>
                <button class="btn-primary" style="background:none;color:var(--ink);box-shadow:inset 0 0 0 1px var(--border-strong)" onclick="startQuiz();document.getElementById('quiz-container').scrollIntoView({behavior:'smooth'});">4题快速测试</button>
                <span class="cta-note" style="flex-basis:100%">12季型测试共17题，大约3分钟。</span>''',1),
 ('href="#guide">个人色彩指南<','href="#guide">四季型人<',1),('href="#quiz-container">诊断<','href="#quiz-container">4题测试<',1),('zone">照片<','zone">拍照检测<',1),('href="#faq">FAQ<','href="#faq">常见问题<',1),
 ('<h2 class="serif">个人色彩指南</h2>','<h2 class="serif">四季型人是怎么分的</h2>',1),
 ('个人色彩是与你天生的肤色、瞳色和发色最协调的核心色彩组合。找到适合自己的色调会让气色更加明亮，而不合适的色调则可能让皮肤看起来暗沉。','适合什么颜色，要看三点。偏黄的颜色和偏蓝的颜色，哪种更合适？浅色和深色，哪种更合适？鲜艳的颜色和灰一点的颜色，哪种让皮肤更好看？',1),
 ('每个人天生都拥有独特的肤色底调和瞳色。个人色彩分析将这些特征划分为春、夏、秋、冬四种季节类型。了解自己专属的色彩范围，能有效减少购物踩雷，并大幅提升妆容与穿搭的精准度。','把这三点合起来，就分成春季型、夏季型、秋季型和冬季型。很多人和这四型都不完全吻合，所以每一型又分成三种，一共是12季型。',1),
 ('<p><a href="/zh/guide/" style="color:var(--brand);font-weight:600;text-decoration:none;">查看完整的个人色彩指南 &rarr;</a></p>','<p><a href="/zh/guide/warm-vs-cool-tone.html" style="color:var(--brand);font-weight:600;text-decoration:none;">冷皮、暖皮怎么判断 &rarr;</a></p>\n            <p><a href="/zh/guide/" style="color:var(--brand);font-weight:600;text-decoration:none;">查看全部文章 &rarr;</a></p>',1),
 ('<div class="idxlabel">四个季节</div>','<div class="idxlabel">四季型和12季型</div>',1),
 ('🎨 个人色彩诊断测试','4题快速测试',1),('只需回答几个简单的视觉问题，即可立即找到你的专属季节色彩类型。','大约1分钟，看看自己更接近春、夏、秋、冬中的哪一型。',1),('开始诊断测试','开始4题测试',1),('🎉 你的个人色彩诊断结果','测试结果',1),
 ('<h4 id="match-guide-title"></h4>','<h4 id="match-guide-title"></h4>\n                <div id="next-links" style="line-height:2"></div>',1),
 ('照片色彩检测（测试版）','拍照检测颜色（测试版）',1),('为了保证分析准确，请使用光线充足、正面清晰的照片。数据绝不会保存在外部服务器上。','请使用在窗边拍的正面照片，不要开滤镜。照片只在你的设备上处理，不会上传。',1),('开启实时摄像头','使用摄像头',1),('📁 上传已有照片','选择照片',1),('拍照检测色彩','拍照并检测',1)]: assert s.count(a)==n,(s.count(a),a[:60]); s=s.replace(a,b)
for f,_,gd,ks in Z.FAM:
    s,n=_r.subn(r'<strong>%s</strong><span>.*?</span>'%f,f'<strong>{f}</strong><span>'+'、'.join(f'<a href="/zh/precision/#{k}">{zl(k)}</a>' for k in ks)+'</span>',s); assert n==1,f
i=s.index('<div class="faq-list">')+len('<div class="faq-list">'); j=s.index('\n        </div>',i); s=s[:i]+faq+s[j:]
for x in _r.findall(r'<script type="application/ld\+json">(.*?)</script>',s,_r.S):
    if '"FAQPage"' in x: s=s.replace(x,json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]},ensure_ascii=False))
s=s.replace('</head>','    <style>h1.zhh{font-size:2.6rem;line-height:1.3;} @media(max-width:860px){h1.zhh{font-size:clamp(1.8rem,8.6vw,2.3rem);}}</style>\n</head>',1); wr('zh/index.html',s)
swap('zh/script.js',[
 ('1. 金色和银色饰品，哪一种更衬你的肤色？','1. 戴在脸旁边，哪一种首饰让皮肤更好看？',1),('佩戴金色饰品时，肤色显得更加红润有光泽。','黄金，皮肤看起来健康均匀',1),('佩戴银色饰品时，肤色显得更加通透干净。','银饰，皮肤看起来干净透亮',1),
 ('2. 长时间日晒后，你的皮肤通常会有什么反应？','2. 在大太阳下待久了，皮肤会怎么样？',1),('不容易发红，但容易晒黑。','容易晒成小麦色',1),('容易晒红，甚至晒伤。','还没晒黑就先发红',1),
 ('3. 身边的人常说你给人的第一印象是？','3. 别人常说你给人的感觉是？',1),('沉稳柔和，给人温暖亲切的感觉。','温和、好相处',1),('清爽利落，给人干练精致的感觉。','利落、有点酷',1),
 ('4. 你天生的发色或瞳色更接近以下哪一种？','4. 天生的发色和瞳色更接近哪一种？',1),('柔和的棕色或偏亮的浅棕色。','偏浅或偏暖的棕色',1),('纯正的黑色或非常深的黑棕色。','黑色，或不泛红的深棕色',1),
 ('title: "Spring Warm", desc: "你拥有活力四射、温暖明媚的春季暖色气质！蜜桃色、珊瑚色和蜂蜜驼色最能衬托你的魅力。"','title: "春季型", desc: "可以先试温暖、明亮、干净的颜色。脸旁边适合放桃色、珊瑚色和浅驼色。"',1),
 ('title: "Summer Cool", desc: "你拥有清透、优雅、气质出众的夏季冷色魅力！薰衣草紫和天空蓝与你绝配。"','title: "夏季型", desc: "可以先试清凉、柔和的颜色。脸旁边适合放薰衣草紫、玫瑰色和粉蓝。"',1),
 ('title: "Autumn Warm", desc: "你拥有深邃、丰盈、高级质感的秋季暖色气场！卡其色和酒红色系能将你的魅力发挥到极致。"','title: "秋季型", desc: "可以先试温暖、浓郁的颜色。脸旁边适合放橄榄绿、陶土色和巧克力棕。"',1),
 ('title: "Winter Cool", desc: "你拥有摩登、鲜明、极具个人魅力的冬季冷色气质！纯黑、纯白与藏青色能让你的五官更加立体出众。"','title: "冬季型", desc: "可以先试偏冷、干脆的颜色。脸旁边适合放纯白、藏青和宝蓝。"',1),
 ('"为你推荐的最佳色彩搭配"','"可以先试的颜色"',1),
 ('document.getElementById(\'match-guide-title\').innerText = "推荐穿搭与配色指南";','''document.getElementById('match-guide-title').innerText = "接下来看什么";
    const L = '''+json.dumps({fk:[f,gd,[[k,zl(k)] for k in ks]] for f,fk,gd,ks in Z.FAM},ensure_ascii=False)+'''[finalTone];
    document.getElementById('next-links').innerHTML = `<a href="/zh/precision/"><strong>测一测是${L[0]}里的哪一种（12季型测试）</strong></a><br>查看色卡：` + L[2].map(x => `<a href="/zh/precision/#${x[0]}">${x[1]}</a>`).join('、') + `<br><a href="/zh/guide/${L[1]}-guide.html">阅读${L[0]}指南</a>`;''',1)])
# ---- article index: a card for the 12-type quiz
q='zh/guide/index.html'; s=rd(q); a='<a class="article-card" href="what-is-personal-color.html">'; assert s.count(a)==1
wr(q,s.replace(a,'''<a class="article-card" href="/zh/precision/">
                <span class="tag tag-basic">免费测试</span>
                <h3>12季型个人色彩测试</h3>
                <p>回答17个问题，看看自己最接近浅春型到净冬型中的哪一型。附每一型的色卡。</p>
            </a>
            '''+a))
# ---- every Chinese page: footer link, call to action, fonts for Chinese, language marks that Bing reads
n=c=0
for f in _g.glob(P+'/zh/**/*.html',recursive=True):
    q=os.path.relpath(f,P); s=rd(q); a='<a href="/zh/guide/">指南</a>\n            <a href="/zh/about.html">'; assert s.count(a)==1,q; s=s.replace(a,'<a href="/zh/precision/">12季型测试</a>\n            '+a); n+=1
    if '<a href="/zh/#quiz-container" class="btn">' in s and 'cta-card' in s:
        s,k=_r.subn(r'<div class="cta-card">\s*<h3>.*?</h3>\s*<p>.*?</p>\s*<a href="/zh/#quiz-container" class="btn">.*?</a>','<div class="cta-card">\n        <h3>测一测自己是哪一型</h3>\n        <p>免费的17题测试，看看自己最接近12季型中的哪一型，并查看适合的颜色。大约3分钟。</p>\n        <a href="/zh/precision/" class="btn">开始12季型测试</a>',s,flags=_r.S); assert k==1,q; c+=1
    s,k=_r.subn(r'<html lang="zh">','<html lang="zh-CN">',s); assert k==1,q
    s,k=_r.subn(r'(<meta charset="UTF-8">)',r'\1\n    <meta http-equiv="content-language" content="zh-cn">',s); assert k==1,q
    s,k=_r.subn(r'<link href="(https://fonts\.googleapis\.com/[^"]+)" rel="stylesheet">',r'''<link href="\1" rel="stylesheet" media="print" onload="this.media='all'">''',s); assert k==1,(q,k)  # text appears at once even where Google Fonts is slow
    s=s.replace('</head>','    <style>body,button,.serif,.logo,h1,h2,h3,.s-hero h1,.s-sec h2,.s-sec h3,.q-panel h2,.btn,.btn-primary,#question-text,h3.panel-title{font-family:"Inter","PingFang SC","Microsoft YaHei","Noto Sans SC","Noto Sans CJK SC",sans-serif;} h1,h2,h3,summary{word-break:keep-all;overflow-wrap:anywhere;} h1,h2,h3,summary,.btn,.btn-primary,.s-btn,.lede,.panel-sub,#result-description,#quiz>section:first-child p{text-wrap:balance;} p,li,dd,td{line-break:strict;text-wrap:pretty;}</style>\n</head>',1); wr(q,s)
print('Chinese pages with the 12-type link',n,'calls to action',c); assert c==14,c
# ---- the 12-type quiz exists in four languages
for l in ('en','ko','ja','zh'):
    q=f'{l}/precision/index.html'; s=rd(q); assert 'hreflang' not in s
    s,k=_r.subn(r'<link rel="canonical"[^>]*>',lambda m:m.group(0)+''.join(f'\n    <link rel="alternate" hreflang="{h}" href="{B}/{x}/precision/">' for h,x in (('ko','ko'),('en','en'),('ja','ja'),('zh','zh'),('x-default','en'))),s); assert k==1; wr(q,s)
