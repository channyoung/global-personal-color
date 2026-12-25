# Japanese names for the 12 seasons and their colors, plus the short texts used on /ja/precision/ and in the guides.
from check import S, ORDER
# key: (name readers use, other names, one-line tag, description, hair, metals)
TYPE = {
 'light-spring': ('イエベ春ライト', 'ライトスプリング', '果物のシャーベットのような、淡くて暖かい色',
  '淡くて黄みのある色がなじむタイプです。髪や瞳が明るめで、顔全体がふんわりした印象の人に多く見られます。濃い色を顔のそばに置くと、服だけが先に目に入ります。',
  '明るめのハニーブラウンやゴールドベージュ', '細めのイエローゴールド、淡いピンクゴールド'),
 'true-spring': ('イエベ春トゥルー', 'ウォームスプリング', '春の花のような、黄みのある澄んだ色',
  'イエベ春の真ん中のタイプです。コーラルや若葉色のように、暖かくて濁りのない色で顔が明るく見えます。グレーが混ざった色を着ると、疲れて見えやすくなります。',
  'ゴールドブラウン、オレンジブラウン、明るいカッパー', 'つやのあるイエローゴールド'),
 'bright-spring': ('イエベ春ブライト', 'クリアスプリング、ビビッドスプリング', '暖かくて、はっきり鮮やかな色',
  '鮮やかな色を着ても顔が負けないタイプです。瞳が輝いて見え、髪は暗めの人もいます。くすんだ色を着ると、とたんに地味に見えます。',
  'つやのある暖かいブラウン、はっきりしたカッパー', '光沢のあるゴールド。つやのあるシルバーも似合います'),
 'light-summer': ('ブルベ夏ライト', 'ライトサマー', '涼しげで淡いパステルカラー',
  '淡くて青みのある色がなじむタイプです。髪と肌の差が小さく、やさしい印象に見られることが多いようです。黒やこげ茶は重く見えやすいので、くすんだ紺に替えると楽になります。',
  '明るめのアッシュベージュ、細いハイライト', 'つやを抑えたシルバー、淡いローズゴールド'),
 'true-summer': ('ブルベ夏トゥルー', 'クールサマー', 'ローズやラベンダーのような、青みのある色',
  'ブルベ夏の真ん中のタイプです。ローズ、ラベンダー、青みの紺で肌が落ち着いて見えます。オレンジや山吹色を着ると、肌の黄みが目立ちます。',
  'アッシュブラウン、赤みを抑えた中間のブラウン、自然な白髪', 'シルバー、ホワイトゴールド、プラチナ'),
 'soft-summer': ('ブルベ夏ソフト', 'ソフトサマー、ミューテッドサマー', '少しグレーを混ぜたような、涼しいくすみカラー',
  'くすんだ青みの色が上品に見えるタイプです。顔のパーツの色の差がおだやかで、鮮やかな色を着ると色だけが浮きます。イエベ秋ソフトと迷う人が多いタイプでもあります。',
  'グレージュ、スモーキーなダークベージュ', 'つや消しのシルバー、淡いローズゴールド'),
 'soft-autumn': ('イエベ秋ソフト', 'ソフトオータム、ミューテッドオータム', '明るさを一段落とした、暖かいくすみカラー',
  '黄みのあるくすみカラーが得意なタイプです。セージ、キャメル、くすんだピーチで肌がなめらかに見えます。黒と真っ白の組み合わせは強すぎることが多く、ココアとオートミールに替えると落ち着きます。',
  'やわらかいベージュブラウン、ハニーカラーのローライト', 'つや消しのゴールド、アンティークゴールド'),
 'true-autumn': ('イエベ秋トゥルー', 'ウォームオータム', '土や紅葉のような、深みのある暖かい色',
  'イエベ秋の真ん中のタイプです。かぼちゃ色、からし色、オリーブを着ても、顔が負けません。青みのピンクや淡い水色は、顔色が悪く見えやすい色です。',
  '栗色、赤みのあるブラウン、カッパー', 'ゴールド、真ちゅう、ブロンズ'),
 'deep-autumn': ('イエベ秋ディープ', 'ディープオータム、ダークオータム', '濃くて暖かい色',
  '濃い色を着るほど顔立ちがはっきり見えるタイプです。髪と瞳が暗く、暖かみのある肌の人に多く見られます。淡いパステルカラーだけだとぼやけるので、濃いブラウンやボルドーを足してください。',
  'エスプレッソ、濃い栗色、マホガニー', '濃いゴールド、ブロンズ'),
 'deep-winter': ('ブルベ冬ディープ', 'ディープウィンター、ダークウィンター', '黒に近い、深くて冷たい色',
  '黒や濃いバーガンディを着ても重く見えないタイプです。髪と瞳がとても暗い人に多く見られます。ベージュやピーチだけの服装は、顔がぼんやりしがちです。',
  '黒に近いブラウン、ブルーブラック、濃いプラム', 'シルバー、プラチナ、ガンメタル'),
 'true-winter': ('ブルベ冬トゥルー', 'クールウィンター', '白と黒が映える、くっきりした冷たい色',
  'ブルベ冬の真ん中のタイプです。真っ白なシャツと黒いジャケットだけで決まります。キャメルやオレンジを顔のそばに置くと、肌がくすんで見えます。',
  '赤みのない暗いブラウン、黒髪、自然な白髪', '光沢のあるシルバー、プラチナ'),
 'bright-winter': ('ブルベ冬ブライト', 'クリアウィンター、ビビッドウィンター', '冷たくて、目がさめるほど鮮やかな色',
  'ネオンに近い鮮やかさでも着こなせるタイプです。白目と瞳の境目がはっきりした人に多く見られます。くすみカラーは苦手で、着ると顔まで沈んで見えます。',
  'つやのある黒髪や暗いブラウン', '鏡のように光るシルバー'),
}
FAM = [('イエベ春', 'spring', 'spring-warm', ORDER[0:3]), ('ブルベ夏', 'summer', 'summer-cool', ORDER[3:6]), ('イエベ秋', 'autumn', 'autumn-warm', ORDER[6:9]), ('ブルベ冬', 'winter', 'winter-cool', ORDER[9:12])]
NAMES = dict(p.split(':') for p in '''
Warm White:暖かい白|Light Sand:ライトサンド|Honey Beige:ハニーベージュ|Light Dove:明るいウォームグレー|Soft Navy:やわらかい紺|Peach:ピーチ|Melon:メロンオレンジ|Butter:バター|Mint:ミント|Aqua:アクア|Apricot:アプリコット|Salmon:サーモン|Light Periwinkle:淡いペリウィンクル|Apple Green:青りんご|Coral Pink:コーラルピンク|Poppy:ポピーレッド|Clear Turquoise:澄んだターコイズ|Sunflower:ひまわり|Peach Pink:ピーチピンク|Light Coral:淡いコーラル|Warm Rose:ウォームローズ
Ivory:アイボリー|Golden Sand:ゴールドサンド|Light Camel:明るいキャメル|Warm Tan:ウォームタン|Clear Navy:澄んだ紺|Coral:コーラル|Marigold:マリーゴールド|Leaf Green:若葉色|Warm Turquoise:暖かいターコイズ|Tangerine:タンジェリン|Warm Pink:ウォームピンク|Daffodil:水仙の黄色|Grass:草色|Geranium:ゼラニウムレッド|Light Teal:明るい青緑|Poppy Red:ポピーレッド|Parrot Green:パロットグリーン|Bright Aqua:ブライトアクア|Coral Red:コーラルレッド|Warm Peach:ウォームピーチ|Apricot Rose:アプリコットローズ
Bright Ivory:明るいアイボリー|Clear Beige:澄んだベージュ|Warm Gray:ウォームグレー|Bright Navy:鮮やかな紺|Dark Cocoa:濃いココア|Hot Coral:ホットコーラル|Lime:ライム|Turquoise:ターコイズ|Clear Yellow:澄んだ黄色|Bright Pink:鮮やかなピンク|Kelly Green:ケリーグリーン|Azure:アズールブルー|Violet Pop:鮮やかなすみれ色|Neon Coral:ネオンコーラル|Emerald Pop:鮮やかなエメラルド|Electric Blue:エレクトリックブルー|Hot Coral Lip:ホットコーラル|Bright Rose:ブライトローズ
Milk:ミルク|Dove:ダブグレー|Sand Rose:サンドローズ|Light Slate:明るい青グレー|Dusty Navy:くすんだ紺|Baby Blue:ベビーブルー|Shell Pink:シェルピンク|Lilac:ライラック|Seafoam:シーフォーム|Peony:ピオニーピンク|Cornflower:コーンフラワー|Melon Ice:メロンアイス|Pale Aqua:淡いアクア|Mint Milk:ミントミルク|Soft Orchid:淡いオーキッド|Strawberry:ストロベリー|Hydrangea:あじさいブルー|Lagoon:ラグーンブルー|Baby Rose:ベビーローズ|Petal Pink:花びらピンク|Sheer Berry:シアーベリー
Soft White:やわらかい白|Dove Gray:ダブグレー|Blue Gray:ブルーグレー|Cocoa Rose:ココアローズ|French Navy:フレンチネイビー|Rose:ローズ|Periwinkle:ペリウィンクル|Lavender:ラベンダー|Powder Blue:パウダーブルー|Raspberry:ラズベリー|Soft Fuchsia:淡いフューシャ|Sky:空色|Blue Spruce:青みの深緑|Orchid:オーキッド|Watermelon:すいか色|Wedgwood:ウェッジウッドブルー|Plum:プラム|Cool Red:青みの赤|Cool Rose:クールローズ|Soft Raspberry:淡いラズベリー|Pink Mauve:ピンクモーヴ
Pearl Gray:パールグレー|Rose Taupe:ローズトープ|Pewter:ピューター|Slate:スレート|Soft Charcoal:やわらかいチャコール|Dusty Rose:ダスティローズ|Heather:ヘザー|Mist Blue:ミストブルー|Sea Glass:シーグラス|Mauve:モーヴ|Smoky Teal:スモーキーな青緑|Denim:デニムブルー|Eucalyptus:ユーカリ|Faded Plum:くすんだプラム|Raspberry Haze:くすんだラズベリー|Deep Spruce:深い青緑|Blue Slate:スレートブルー|Rose Beige:ローズベージュ|Dusty Berry:ダスティベリー|Mauve Nude:モーヴヌード
Oatmeal:オートミール|Mushroom:マッシュルーム|Camel:キャメル|Soft Olive:淡いオリーブ|Cocoa:ココア|Sage:セージ|Terracotta:テラコッタ|Dusty Peach:くすみピーチ|Muted Gold:くすんだ金茶|Moss:モス|Faded Teal:色あせた青緑|Rosewood:ローズウッド|Clay Pink:クレイピンク|Wheat:小麦色|Juniper:ジュニパー|Brick Rose:ブリックローズ|Old Teal:古びた青緑|Honey:はちみつ色|Nude Rose:ヌードローズ|Warm Mauve:ウォームモーヴ|Soft Brick:淡いレンガ色
Cream:クリーム|Khaki:カーキ|Bronze Brown:ブロンズブラウン|Dark Chocolate:ダークチョコ|Pumpkin:かぼちゃ色|Mustard:からし色|Rust:サビ色|Olive:オリーブ|Teal Green:青緑|Tomato Red:トマトレッド|Butterscotch:バタースコッチ|Fern:シダ緑|Turmeric:ターメリック|Brick:レンガ色|Saffron:サフラン|Persimmon:柿色|Burnt Sienna:赤茶|Warm Brick:暖かいレンガ色
Warm Ivory:暖かいアイボリー|Tobacco:タバコブラウン|Dark Olive:濃いオリーブ|Espresso:エスプレッソ|Warm Black:茶色がかった黒|Oxblood:オックスブラッド|Burnt Orange:焦げたオレンジ|Forest:森の緑|Mahogany:マホガニー|Deep Teal:濃い青緑|Mustard Seed:濃いからし色|Aubergine:なす紺|Paprika:パプリカ|Moss Gold:モスゴールド|Copper:カッパー|Tomato:トマト|Peacock:ピーコック|Mahogany Red:マホガニーレッド|Spiced Plum:スパイスプラム
Clean White:澄んだ白|Cool Taupe:クールトープ|Graphite:グラファイト|Midnight:ミッドナイト|True Black:真っ黒|Burgundy:バーガンディ|Pine:松葉色|Royal Purple:ロイヤルパープル|Ink Blue:インクブルー|Cranberry:クランベリー|Dark Emerald:濃いエメラルド|Blackcurrant:カシス|Mulberry:桑の実|Petrol:ペトロールブルー|Cherry:チェリー|Icy Pink:アイシーピンク|Cobalt:コバルト|Fuchsia:フューシャ|Black Cherry:ブラックチェリー|Deep Berry:ディープベリー|Blue Red:青みの赤
Pure White:真っ白|Icy Gray:アイシーグレー|Steel:スチールグレー|Charcoal:チャコール|Royal Blue:ロイヤルブルー|Emerald:エメラルド|Magenta:マゼンタ|Violet:バイオレット|Ice Blue:アイスブルー|Navy:ネイビー|Hot Pink:ホットピンク|Pine Green:パイングリーン|Icy Violet:アイシーバイオレット|Sapphire:サファイア|Lemon Ice:レモンアイス|Crimson:クリムゾン|True Red:正統派の赤|Cool Fuchsia:クールフューシャ|Wine:ワイン
Silver Gray:シルバーグレー|Cool Graphite:クールグラファイト|Clear Violet:澄んだ紫|Lemon:レモン|Turquoise Ice:ターコイズアイス|Scarlet:スカーレット|Icy Aqua:アイシーアクア|Neon Fuchsia:ネオンフューシャ|Cobalt Pop:鮮やかなコバルト|Clear Green:澄んだ緑|Hot Pink Lip:ホットピンク|Clear Red:澄んだ赤|Bright Berry:ブライトベリー
Black:黒|Dark Gray:濃いグレー|Optic White:蛍光感のある白|Cool Gray:冷たいグレー|Dusty Mauve:くすんだモーヴ|Taupe:トープ|Bright Teal:鮮やかな青緑|Fire Red:真っ赤|Bubblegum:青みのピンク|Gray Marl:杢グレー|Baby Pink:ベビーピンク|Blue-Red:青みの赤|Bright White:真っ白|Beige:ベージュ|Dusty Blue:くすんだ水色|Chocolate:チョコレート'''.replace('\n', '|').strip('|').split('|'))
def T(n):
    if n not in NAMES: raise KeyError('no Japanese name: ' + n)
    return NAMES[n]
import re
WB = re.compile('(?<=[^>])(?=(?:ネイビー|ローズ|ピンク|ブルー|グレー|ベージュ|キャメル|ターコイズ|レッド|グリーン|コーラル|ピーチ|ブラウン|ペリウィンクル|ゴールド|フューシャ|ラズベリー|バイオレット|グラファイト|サンド|アイボリー|チャコール|エメラルド|パープル|モーヴ|ミルク|オレンジ|オーキッド|チェリー|ブラッド|チョコ|青緑|深緑|オリーブ|すみれ色|レンガ色|からし色)$)')
TW = lambda n: WB.sub('<wbr>', T(n))  # same name with a place to break the line
for k in ORDER:
    for f in ('neutrals', 'colors', 'accents', 'lips'):
        for c in S[k][f]: T(c.split('#')[0])
    for a, b, _ in S[k]['swaps']: T(a.split('#')[0]); T(b.split('#')[0])
# questions for the 17-question quiz: axis, question, answer that scores +1, answer that scores -1
QUIZ = [
 ['w', '明るい窓辺で手首の内側を見ると、血管は何色に見えますか？', '緑っぽい', '青か紫っぽい'],
 ['v', '子どものころの髪はどちらに近かったですか？', '茶色っぽくて明るめだった', '黒に近かった'],
 ['c', 'はっきりした赤や青の服を着ると、どう見えますか？', '顔がいきいきして見える', '服だけが目立ってしまう'],
 ['w', '肌がきれいに見えるアクセサリーはどちらですか？', 'ゴールド', 'シルバー'],
 ['v', '今の地毛の明るさはどちらに近いですか？', '明るめで、日に当たると茶色く見える', '暗めで、日に当たっても黒っぽい'],
 ['c', '黒目と白目の境目はどう見えますか？', 'くっきりしている', 'やわらかくなじんでいる'],
 ['w', '顔色がよく見える白いシャツはどちらですか？', 'アイボリーや生成り', '真っ白や青みのある白'],
 ['v', 'すっぴんのとき、顔のパーツはどう見えますか？', '眉や唇の色が薄く、ふんわりしている', '眉やまつ毛が濃く、はっきりしている'],
 ['c', 'カーキやグレージュなどのくすみカラーを着ると？', '地味で疲れて見える', '自然で上品に見える'],
 ['w', '日ざしの強いところに長くいると、肌はどうなりますか？', '小麦色に焼けやすい', '焼けるより先に赤くなりやすい'],
 ['v', '瞳の色はどちらに近いですか？', '明るい茶色やヘーゼル', '濃いこげ茶や黒に近い色'],
 ['c', '肌、髪、瞳の色の差は大きいほうですか？', '差が大きく、くっきりした印象', '差が小さく、やわらかい印象'],
 ['w', '自然光で見ると、肌はどんな色みですか？', '黄みやピーチっぽい', 'ピンクや青みがある'],
 ['v', '肌の明るさはどちらに近いですか？', '明るめ', '中間から濃いめ'],
 ['c', '大きな柄や派手な配色の服を着ると？', '似合うと言われる', '柄に負けてしまう'],
 ['v', '紺やチャコールの服を顔のそばに置くと？', '顔が重く見える', '顔が引き締まって見える'],
 ['c', 'ラベンダーやベビーピンクなど、淡い色を着ると？', '少しぼんやりする', 'やさしくなじむ'],
]
