# Simplified Chinese names for the 12 seasons and their colors, plus the short texts used on /zh/ and /zh/precision/.
import re
from check import S, ORDER
# key: (name readers use, other names, one-line tag, description, hair, metals)
TYPE = {
 'light-spring': ('浅春型', 'Light Spring', '像水果冰沙一样，又浅又暖的颜色',
  '适合浅而偏黄的颜色。这一型的人发色和瞳色通常偏浅，整张脸看起来很柔和。深色穿在脸旁边，别人会先看到衣服。',
  '偏浅的蜂蜜棕、金米色', '细款黄金、淡玫瑰金'),
 'true-spring': ('暖春型', 'True Spring，也叫正春型', '像春天的花一样，暖而干净的颜色',
  '春季型里最典型的一型。珊瑚色、嫩叶绿这类温暖又不发灰的颜色，会让脸色明亮起来。掺了灰的颜色容易显得疲惫。',
  '金棕色、橘棕色、浅铜色', '有光泽的黄金'),
 'bright-spring': ('净春型', 'Bright Spring，也叫清春型、亮春型', '温暖而且很鲜艳的颜色',
  '能撑得起鲜艳的颜色。眼睛通常很亮，头发可以很深。穿上灰扑扑的颜色，人会一下子变得不起眼。',
  '有光泽的暖棕色、明显的铜色', '亮面黄金，亮面银饰也可以'),
 'light-summer': ('浅夏型', 'Light Summer', '清凉的浅色和粉彩色',
  '适合浅而偏蓝的颜色。头发和皮肤的深浅差别不大，给人的感觉很温和。黑色和深棕色容易显得沉重，换成灰一点的藏青会轻松很多。',
  '偏浅的亚麻灰棕、细细的挑染', '哑光银饰、淡玫瑰金'),
 'true-summer': ('冷夏型', 'True Summer，也叫正夏型', '玫瑰色、薰衣草紫这类偏蓝的颜色',
  '夏季型里最典型的一型。玫瑰色、薰衣草紫和偏蓝的藏青，会让皮肤看起来均匀。橙色和金黄色会把脸上的黄气带出来。',
  '亚麻棕、不泛红的中等棕色、自然的白发', '银饰、白金、铂金'),
 'soft-summer': ('柔夏型', 'Soft Summer，也叫浊夏型', '掺了一点灰的清凉颜色',
  '适合偏蓝的低饱和颜色。五官和肤色之间过渡柔和，鲜艳的颜色会从身上跳出来。很多人会在这一型和柔秋型之间犹豫。',
  '灰米棕、烟熏感的深米色', '哑光银饰、淡玫瑰金'),
 'soft-autumn': ('柔秋型', 'Soft Autumn，也叫浊秋型', '亮度调低了一档的暖色',
  '适合偏黄的低饱和颜色。鼠尾草绿、驼色和灰调桃色，会让皮肤看起来细腻。黑配纯白往往太硬，换成可可色和燕麦色就会舒服很多。',
  '柔和的米棕色、蜂蜜色的暗部挑染', '哑光黄金、复古金'),
 'true-autumn': ('暖秋型', 'True Autumn，也叫正秋型', '像泥土和红叶一样，温暖而浓郁的颜色',
  '秋季型里最典型的一型。南瓜色、芥末黄和橄榄绿都压得住。偏蓝的粉色和很浅的水蓝色，容易让脸色显差。',
  '栗棕色、红棕色、铜色', '黄金、黄铜、青铜色'),
 'deep-autumn': ('深秋型', 'Deep Autumn，也叫暗秋型', '又深又暖的颜色',
  '颜色越深，五官看起来越清楚。这一型的人头发和眼睛通常很深，肤色偏暖。只穿浅粉彩会显得没精神，可以加上深棕或酒红。',
  '意式浓缩咖啡色、深栗色、桃花心木红', '深一点的黄金、青铜色'),
 'deep-winter': ('深冬型', 'Deep Winter，也叫暗冬型', '接近黑色的深冷色',
  '穿黑色和深酒红也不会显得沉重。头发和眼睛通常非常深。全身都是米色或桃色时，脸容易显得模糊。',
  '接近黑色的棕、蓝黑色、深李子色', '银饰、铂金、枪灰色'),
 'true-winter': ('冷冬型', 'True Winter，也叫正冬型', '黑白分明、干脆的冷色',
  '冬季型里最典型的一型。一件纯白衬衫加黑色外套就很好看。驼色和橙色放在脸旁边，皮肤会显得暗沉。',
  '不泛红的深棕、黑发、自然的白发', '亮面银饰、铂金'),
 'bright-winter': ('净冬型', 'Bright Winter，也叫清冬型、亮冬型', '冷而且非常鲜艳的颜色',
  '接近荧光的鲜艳程度也撑得住。黑眼珠和眼白的边界通常很清楚。低饱和的颜色不太合适，穿上以后脸也会跟着暗下去。',
  '有光泽的黑发或深棕色', '镜面一样亮的银饰'),
}
FAM = [('春季型', 'spring', 'spring-warm', ORDER[0:3]), ('夏季型', 'summer', 'summer-cool', ORDER[3:6]), ('秋季型', 'autumn', 'autumn-warm', ORDER[6:9]), ('冬季型', 'winter', 'winter-cool', ORDER[9:12])]
NAMES = dict(p.split(':') for p in '''
Warm White:暖白|Light Sand:浅沙色|Honey Beige:蜂蜜米色|Light Dove:浅暖灰|Soft Navy:柔和藏青|Peach:桃色|Melon:蜜瓜橙|Butter:奶油黄|Mint:薄荷绿|Aqua:水蓝绿|Apricot:杏色|Salmon:三文鱼粉|Light Periwinkle:浅长春花蓝|Apple Green:青苹果绿|Coral Pink:珊瑚粉|Poppy:虞美人红|Clear Turquoise:清透绿松石|Sunflower:向日葵黄|Peach Pink:蜜桃粉|Light Coral:浅珊瑚|Warm Rose:暖玫瑰
Ivory:象牙白|Golden Sand:金沙色|Light Camel:浅驼色|Warm Tan:暖棕褐|Clear Navy:清透藏青|Coral:珊瑚色|Marigold:万寿菊黄|Leaf Green:嫩叶绿|Warm Turquoise:暖绿松石|Tangerine:橘子橙|Warm Pink:暖粉|Daffodil:水仙黄|Grass:草绿|Geranium:天竺葵红|Light Teal:浅青绿|Poppy Red:虞美人红|Parrot Green:鹦鹉绿|Bright Aqua:亮水蓝|Coral Red:珊瑚红|Warm Peach:暖桃色|Apricot Rose:杏玫瑰
Bright Ivory:亮象牙白|Clear Beige:清透米色|Warm Gray:暖灰|Bright Navy:亮藏青|Dark Cocoa:深可可|Hot Coral:亮珊瑚|Lime:青柠绿|Turquoise:绿松石|Clear Yellow:清透黄|Bright Pink:亮粉|Kelly Green:凯利绿|Azure:蔚蓝|Violet Pop:亮紫罗兰|Neon Coral:荧光珊瑚|Emerald Pop:亮祖母绿|Electric Blue:电光蓝|Hot Coral Lip:亮珊瑚|Bright Rose:亮玫瑰
Milk:牛奶白|Dove:鸽子灰|Sand Rose:沙玫瑰|Light Slate:浅蓝灰|Dusty Navy:灰藏青|Baby Blue:婴儿蓝|Shell Pink:贝壳粉|Lilac:丁香紫|Seafoam:海沫绿|Peony:牡丹粉|Cornflower:矢车菊蓝|Melon Ice:蜜瓜冰粉|Pale Aqua:淡水蓝|Mint Milk:薄荷奶绿|Soft Orchid:浅兰花紫|Strawberry:草莓红|Hydrangea:绣球蓝|Lagoon:潟湖蓝|Baby Rose:婴儿玫瑰|Petal Pink:花瓣粉|Sheer Berry:清透莓果
Soft White:柔白|Dove Gray:鸽子灰|Blue Gray:蓝灰|Cocoa Rose:可可玫瑰|French Navy:法式藏青|Rose:玫瑰色|Periwinkle:长春花蓝|Lavender:薰衣草紫|Powder Blue:粉蓝|Raspberry:覆盆子红|Soft Fuchsia:浅紫红|Sky:天空蓝|Blue Spruce:蓝杉绿|Orchid:兰花紫|Watermelon:西瓜红|Wedgwood:韦奇伍德蓝|Plum:李子紫|Cool Red:冷红|Cool Rose:冷玫瑰|Soft Raspberry:浅覆盆子|Pink Mauve:粉藕紫
Pearl Gray:珍珠灰|Rose Taupe:玫瑰灰褐|Pewter:锡灰|Slate:石板灰|Soft Charcoal:柔和炭灰|Dusty Rose:灰玫瑰|Heather:石楠紫|Mist Blue:雾蓝|Sea Glass:海玻璃绿|Mauve:藕紫|Smoky Teal:烟熏青绿|Denim:牛仔蓝|Eucalyptus:尤加利绿|Faded Plum:灰李子|Raspberry Haze:灰覆盆子|Deep Spruce:深杉绿|Blue Slate:石板蓝|Rose Beige:玫瑰米色|Dusty Berry:灰莓果|Mauve Nude:藕紫裸色
Oatmeal:燕麦色|Mushroom:蘑菇色|Camel:驼色|Soft Olive:浅橄榄|Cocoa:可可色|Sage:鼠尾草绿|Terracotta:陶土色|Dusty Peach:灰桃色|Muted Gold:灰调金|Moss:苔藓绿|Faded Teal:褪色青绿|Rosewood:玫瑰木|Clay Pink:陶土粉|Wheat:小麦色|Juniper:杜松绿|Brick Rose:砖玫瑰|Old Teal:旧青绿|Honey:蜂蜜色|Nude Rose:裸玫瑰|Warm Mauve:暖藕紫|Soft Brick:浅砖红
Cream:奶油白|Khaki:卡其色|Bronze Brown:青铜棕|Dark Chocolate:黑巧克力|Pumpkin:南瓜色|Mustard:芥末黄|Rust:铁锈红|Olive:橄榄绿|Teal Green:青绿|Tomato Red:番茄红|Butterscotch:奶油糖色|Fern:蕨绿|Turmeric:姜黄|Brick:砖红|Saffron:藏红花橙|Persimmon:柿子橙|Burnt Sienna:赭红|Warm Brick:暖砖红
Warm Ivory:暖象牙白|Tobacco:烟草棕|Dark Olive:深橄榄|Espresso:浓缩咖啡|Warm Black:暖黑|Oxblood:牛血红|Burnt Orange:焦橙|Forest:森林绿|Mahogany:桃花心木|Deep Teal:深青绿|Mustard Seed:深芥末|Aubergine:茄子紫|Paprika:红椒粉色|Moss Gold:苔金色|Copper:铜色|Tomato:番茄色|Peacock:孔雀绿|Mahogany Red:桃花心木红|Spiced Plum:香料李子
Clean White:净白|Cool Taupe:冷灰褐|Graphite:石墨灰|Midnight:午夜蓝|True Black:纯黑|Burgundy:勃艮第红|Pine:松针绿|Royal Purple:皇家紫|Ink Blue:墨水蓝|Cranberry:蔓越莓红|Dark Emerald:深祖母绿|Blackcurrant:黑加仑紫|Mulberry:桑葚紫|Petrol:石油蓝|Cherry:樱桃红|Icy Pink:冰粉|Cobalt:钴蓝|Fuchsia:紫红|Black Cherry:黑樱桃|Deep Berry:深莓果|Blue Red:蓝调红
Pure White:纯白|Icy Gray:冰灰|Steel:钢灰|Charcoal:炭灰|Royal Blue:宝蓝|Emerald:祖母绿|Magenta:洋红|Violet:紫罗兰|Ice Blue:冰蓝|Navy:藏青|Hot Pink:亮桃红|Pine Green:深松绿|Icy Violet:冰紫|Sapphire:蓝宝石|Lemon Ice:柠檬冰|Crimson:绯红|True Red:正红|Cool Fuchsia:冷紫红|Wine:酒红
Silver Gray:银灰|Cool Graphite:冷石墨|Clear Violet:清透紫|Lemon:柠檬黄|Turquoise Ice:冰绿松石|Scarlet:猩红|Icy Aqua:冰水蓝|Neon Fuchsia:荧光紫红|Cobalt Pop:亮钴蓝|Clear Green:清透绿|Hot Pink Lip:亮桃红|Clear Red:清透红|Bright Berry:亮莓果
Black:黑色|Dark Gray:深灰|Optic White:荧光白|Cool Gray:冷灰|Dusty Mauve:灰藕紫|Taupe:灰褐|Bright Teal:亮青绿|Fire Red:火红|Bubblegum:泡泡糖粉|Gray Marl:麻灰|Baby Pink:婴儿粉|Blue-Red:蓝调红|Bright White:亮白|Beige:米色|Dusty Blue:灰蓝|Chocolate:巧克力色'''.replace('\n', '|').strip('|').split('|'))
def T(n):
    if n not in NAMES: raise KeyError('no Chinese name: ' + n)
    return NAMES[n]
TW = T  # Chinese can break anywhere, so no break marks are needed
for k in ORDER:
    seen = set()
    for f in ('neutrals', 'colors', 'accents', 'lips'):
        for c in S[k][f]:
            t = T(c.split('#')[0])
            if f != 'lips': assert t not in seen, (k, t); seen.add(t)
    for a, b, _ in S[k]['swaps']: T(a.split('#')[0]); T(b.split('#')[0])
# questions for the 17-question quiz: axis, question, answer that scores +1, answer that scores -1
QUIZ = [
 ['w', '在明亮的窗边看手腕内侧，血管是什么颜色？', '偏绿', '偏蓝或偏紫'],
 ['v', '小时候的头发更接近哪一种？', '偏棕色，比较浅', '接近黑色'],
 ['c', '穿上很正的红色或蓝色衣服，看起来怎么样？', '人很有精神', '只看得到衣服'],
 ['w', '戴哪一种首饰，皮肤看起来更好？', '黄金', '银饰'],
 ['v', '现在的天生发色有多深？', '偏浅，阳光下看得出棕色', '偏深，阳光下也接近黑色'],
 ['c', '黑眼珠和眼白的边界看起来怎么样？', '很清楚', '比较柔和'],
 ['w', '哪一种白衬衫更显气色？', '象牙白、米白', '纯白、偏蓝的白'],
 ['v', '素颜的时候，五官看起来怎么样？', '眉毛和嘴唇颜色浅，比较淡', '眉毛和睫毛颜色深，很清楚'],
 ['c', '穿卡其色、灰米色这类低饱和颜色时？', '显得没精神', '自然又得体'],
 ['w', '在大太阳下待久了，皮肤会怎么样？', '容易晒成小麦色', '还没晒黑就先发红'],
 ['v', '瞳孔的颜色更接近哪一种？', '浅棕色、琥珀色', '深棕色、接近黑色'],
 ['c', '皮肤、头发和眼睛的颜色差别大吗？', '差别大，对比明显', '差别小，看起来柔和'],
 ['w', '在自然光下，皮肤偏什么颜色？', '偏黄、偏桃色', '偏粉、偏青'],
 ['v', '整体肤色更接近哪一种？', '偏白', '中等到偏深'],
 ['c', '穿大图案或撞色的衣服时？', '撑得住，常被夸', '人被图案盖过去'],
 ['v', '把藏青或炭灰色衣服放在脸旁边，会怎么样？', '脸显得沉重', '脸显得更清楚'],
 ['c', '穿薰衣草紫、婴儿粉这类浅色时？', '有点寡淡', '柔和好看'],
]
