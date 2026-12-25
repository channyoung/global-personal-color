# English guides, part 2: the four families, makeup, hair, events and trends.
# trend color versions per season: soft white, teal, aqua, vivid blue (None: wear it as an accessory)
TREND={'light-spring':[('light-spring','Warm White'),('light-spring','Clear Turquoise'),('light-spring','Aqua'),('light-spring','Light Periwinkle')],
 'true-spring':[('true-spring','Ivory'),('true-spring','Light Teal'),('true-spring','Bright Aqua'),('true-spring','Clear Navy')],
 'bright-spring':[('bright-spring','Bright Ivory'),('bright-spring','Emerald Pop'),('bright-spring','Turquoise'),('bright-spring','Azure')],
 'light-summer':[('light-summer','Milk'),('light-summer','Lagoon'),('light-summer','Pale Aqua'),('light-summer','Hydrangea')],
 'true-summer':[('true-summer','Soft White'),('true-summer','Blue Spruce'),('true-summer','Powder Blue'),('true-summer','Wedgwood')],
 'soft-summer':[('soft-summer','Pearl Gray'),('soft-summer','Smoky Teal'),('soft-summer','Sea Glass'),('soft-summer','Blue Slate')],
 'soft-autumn':[('soft-autumn','Oatmeal'),('soft-autumn','Old Teal'),('soft-autumn','Faded Teal'),None],
 'true-autumn':[('true-autumn','Cream'),('true-autumn','Teal Green'),('true-autumn','Warm Turquoise'),None],
 'deep-autumn':[('deep-autumn','Warm Ivory'),('deep-autumn','Deep Teal'),('deep-autumn','Peacock'),None],
 'deep-winter':[('deep-winter','Clean White'),('deep-winter','Petrol'),None,('deep-winter','Cobalt')],
 'true-winter':[('true-winter','Pure White'),('true-winter','Pine Green'),('true-winter','Ice Blue'),('true-winter','Royal Blue')],
 'bright-winter':[('bright-winter','Pure White'),('bright-winter','Emerald'),('bright-winter','Icy Aqua'),('bright-winter','Electric Blue')]}
def styling(table, chips, strip, trio):
    G = {}
    G['spring-warm-guide'] = ("Spring Color Season: Palette, Makeup and Clothes",
"Warm, light and clear: how to recognize Spring coloring, which colors, metals and makeup suit it, and how the three Spring palettes differ.",
'''<p class="lead">Spring is the warm, light and clear group. Its colors look like fresh fruit and new leaves: coral, peach, marigold, grass green and turquoise. If a warm color looks muddy or heavy on you, it probably belongs to Autumn.</p>
<h2>Signs of Spring coloring</h2>
<p>Hair is usually golden, from blonde and strawberry to warm light brown, though Bright Springs can be quite dark. Eyes tend to be clear: blue, green, aqua, amber or light brown. The skin has a peach or golden cast at any depth. A useful sign is what happens with gray. Most Springs look a little unwell in a cool gray sweater and recover at once in ivory.</p>
<h2>A core Spring palette</h2>
'''+strip([('true-spring',x) for x in ('Coral','Marigold','Daffodil','Leaf Green','Warm Turquoise','Clear Navy')])+'''
<p>These six come from True Spring, the middle of the group. Light Springs should go a shade paler and Bright Springs a shade stronger.</p>
<h2>Which Spring are you?</h2>
'''+trio(['light-spring','true-spring','bright-spring'])+'''
<p>Hold up a pastel peach, a full coral and a hot coral. The one that makes your eyes look brighter without drawing attention to itself shows which of the three is closest.</p>
<h2>Clothes: start with the neutrals</h2>
<p>Most wardrobes are built on black, gray and bright white, and those are the three neutrals that help Spring least. Replace them slowly, beginning with whatever sits closest to your face.</p>
<ul>
<li>Bright white shirts become ivory or warm white.</li>
<li>Gray knitwear becomes light camel or sand.</li>
<li>A black blazer becomes clear navy.</li>
</ul>
<p>One clear color per outfit is enough. Sand trousers with a coral knit look finished, while sand on sand can look flat.</p>
<h2>Makeup</h2>
<p>Look for peach, coral and salmon on the lips, and peach on the cheeks. Around the eyes, gold, warm light brown and soft bronze are easy choices. Blue-based pinks and dark burgundy lipsticks tend to float on top of the face. The <a href="lipstick-color-guide.html">lipstick guide</a> lists three shades for each Spring.</p>
<h2>Metals and hair</h2>
<p>Shiny yellow gold is the safe choice, and Bright Springs can wear polished silver as well. For hair, golden, honey and copper tones keep the warmth, while strong ash tones take it away. See the <a href="hair-color-guide.html">hair color guide</a> before you book a big change.</p>
<h2>Colors to be careful with</h2>
<p>Black, burgundy, cool gray and dusty mauve are the usual ones. You do not have to give them up. Wear them below the waist, or as shoes and bags, and keep a Spring color at the neckline.</p>''')

    G['summer-cool-guide'] = ("Summer Color Season: Palette, Makeup and Clothes",
"Cool, light to medium and soft: how to recognize Summer coloring, which colors, metals and makeup suit it, and how the three Summer palettes differ.",
'''<p class="lead">Summer is the cool and gentle group. Think of hydrangeas, sea mist and faded denim. The colors lean blue or pink and never shout, which is why black and orange, two of the loudest options in any shop, are both hard work for Summers.</p>
<h2>Signs of Summer coloring</h2>
<p>Hair is ash: blonde without gold, mouse brown, or a cool medium brown. Many Summers were blonde as children. Eyes are gray-blue, soft green, gray or a cool brown, often with a slightly cloudy pattern. The skin has a rosy or neutral-cool cast at any depth, and it may flush easily. The contrast between hair, skin and eyes is moderate or low.</p>
<h2>A core Summer palette</h2>
'''+strip([('true-summer',x) for x in ('Rose','Raspberry','Lavender','Periwinkle','Powder Blue','French Navy')])+'''
<p>These come from True Summer. Light Summers wear them paler. Soft Summers need a little gray mixed in.</p>
<h2>Which Summer are you?</h2>
'''+trio(['light-summer','true-summer','soft-summer'])+'''
<p>Compare baby blue, clear periwinkle and a grayed slate blue. If slate looks elegant and periwinkle looks slightly childish, go to Soft Summer. If slate looks heavy, go to Light.</p>
<h2>Clothes: navy in place of black</h2>
<p>Navy, blue-gray and rose-brown cover almost everything black does, from interviews to funerals, and they do not leave shadows under the eyes. Choose soft white over cream, because cream can look yellow against rosy skin.</p>
<p>Summer outfits often look best when the colors are close to each other. Try plum with mauve, or two blues of different depth. If an outfit feels dull, change the texture before you add a bright color.</p>
<h2>Makeup</h2>
<p>Rose, mauve and raspberry suit the lips, and a cool pink suits the cheeks. Lavender, taupe and soft gray are easy on the eyes. Orange-based corals and yellow-gold highlighter tend to sit on the skin like a stain. Sheer formulas are forgiving here, because a strong opaque lip can overtake quiet features.</p>
<h2>Metals and hair</h2>
<p>Silver, white gold and platinum come first. Pale rose gold also works for Light and Soft Summers. Keep hair color on the ash side, and ask for a toner if highlights turn yellow. Natural gray usually suits Summers well, so growing it out is a real option.</p>
<h2>Colors to be careful with</h2>
<p>Mustard, bright orange, golden brown and camel are the difficult ones, along with solid black near the face. If you own a camel coat you love, wear a scarf in soft blue or rose between the coat and your chin.</p>''')

    G['autumn-warm-guide'] = ("Autumn Color Season: Palette, Makeup and Clothes",
"Warm, medium to deep and earthy: how to recognize Autumn coloring, which colors, metals and makeup suit it, and how the three Autumn palettes differ.",
'''<p class="lead">Autumn, also called Fall, is the warm and earthy group. Rust, olive, mustard, teal and chocolate all belong here. The colors have brown or gold in them, and that is the main difference from Spring, which is just as warm but much clearer.</p>
<h2>Signs of Autumn coloring</h2>
<p>Hair shows gold, copper or red, or it is a deep brown with a warm glint in the sun. Eyes are brown, hazel, olive, amber or a muted green, often with flecks. The skin has a golden, peach or bronze cast at any depth. Many Autumns find that rust or olive gets them more compliments than anything they own in pink.</p>
<h2>A core Autumn palette</h2>
'''+strip([('true-autumn',x) for x in ('Pumpkin','Rust','Mustard','Olive','Teal Green','Dark Chocolate')])+'''
<p>These come from True Autumn. Soft Autumns need them faded, as if washed many times. Deep Autumns can take them darker.</p>
<h2>Which Autumn are you?</h2>
'''+trio(['soft-autumn','true-autumn','deep-autumn'])+'''
<p>Try sage, olive and forest green under your chin. Whichever one your skin seems to settle into is your side of the group.</p>
<h2>Clothes: dark brown in place of black</h2>
<p>A dark brown coat, belt and pair of boots will do more for an Autumn wardrobe than any single bright piece. Warm white, cream and oatmeal replace bright white. Denim looks best in dark or slightly green-tinted washes, and the texture of corduroy, suede, tweed and chunky wool adds depth without adding brightness.</p>
<p>To keep an all-earth outfit from looking like a uniform, include one color that moves: teal, tomato red or saffron.</p>
<h2>Makeup</h2>
<p>Brick, terracotta and warm brown suit the lips. Bronze, apricot or terracotta suits the cheeks. For eyes, use copper, moss, bronze and brown. If a foundation looks pink along the jaw, try one described as golden. Icy pink lipstick and silver shimmer are the hardest things to wear.</p>
<h2>Metals and hair</h2>
<p>Yellow gold, brass, bronze and copper blend into the skin, and wood, leather and amber keep the same mood. For hair, choose chestnut, auburn, caramel or espresso and leave the warmth in. Ash toners often make Autumn skin look tired.</p>
<h2>Colors to be careful with</h2>
<p>Pure black, cool gray, icy pastels and fuchsia. Deep Autumns can wear a soft, brownish black. The others usually look better in dark chocolate or deep olive.</p>''')

    G['winter-cool-guide'] = ("Winter Color Season: Palette, Makeup and Clothes",
"Cool, strong and high in contrast: how to recognize Winter coloring, which colors, metals and makeup suit it, and how the three Winter palettes differ.",
'''<p class="lead">Winter is the cool group with the strongest colors. It is the only one where pure black and pure white both work next to the face. Emerald, royal blue, blue-red and icy pastels fill in the rest.</p>
<h2>Signs of Winter coloring</h2>
<p>Hair is black, very dark brown without gold, or striking silver. Eyes are dark brown, black-brown, or an icy blue, gray or green with a sharp edge to the iris. The skin can be any depth, with a pink, blue, olive or neutral-cool cast. What most Winters share is contrast: the hair, skin and eyes are clearly different from one another.</p>
<h2>A core Winter palette</h2>
'''+strip([('true-winter',x) for x in ('Royal Blue','Blue Red','Emerald','Violet','Icy Violet','True Black')])+'''
<p>These come from True Winter. Deep Winters lean toward the inky versions, and Bright Winters toward the electric ones.</p>
<h2>Which Winter are you?</h2>
'''+trio(['deep-winter','true-winter','bright-winter'])+'''
<p>Compare burgundy, blue-red and hot pink. If burgundy makes you look polished, start with Deep. If hot pink wakes up your eyes, start with Bright.</p>
<h2>Clothes: light against dark</h2>
<p>Put light against dark. A white shirt under a black or navy jacket already does most of the job. Add one strong color, and leave the rest plain. Icy pastels look best as a solid block next to something dark, because on their own they can look like faded brights.</p>
<p>Winters are often told to wear black every day. It works, but it is worth rotating charcoal, navy, pine and burgundy so that black still looks like a choice.</p>
<h2>Makeup</h2>
<p>Blue-red, wine, fuchsia and berry suit the lips, with cool pink or plum on the cheeks. Around the eyes, use charcoal, gray, navy or black. One strong feature is usually enough. Peachy blush and brown-orange lipsticks look dusty on this group.</p>
<h2>Metals and hair</h2>
<p>Polished silver, platinum and white gold match the coolness. Natural dark hair and natural silver both look powerful. Caramel and copper highlights are the changes most likely to disappoint, since they add warmth right beside the face.</p>
<h2>Colors to be careful with</h2>
<p>Beige, camel, peach, mustard and anything dusty. If you need a light neutral, take icy gray or pure white. If you need brown, choose one so dark that it is almost black.</p>''')

    LIPN = {}
    G['lipstick-color-guide'] = ("How to Choose a Lipstick Color for Your Season",
"Three lipstick shades for each of the 12 color seasons, how to tell a warm red from a cool one, and how to test colors in a shop.",
'''<p class="lead">Lipstick is an easy way to test your season. It sits in the middle of the face, it covers a small area, and you can wipe it off if you were wrong.</p>
<h2>Three shades for each season</h2>
<p>The names below describe colors, not products. Use them to compare against testers and swatches. Each season name links to the full palette with hex codes.</p>
'''+table('lips','Lip colors')+'''
<h2>Telling a warm red from a cool one</h2>
<p>Two reds can look the same in the tube and behave differently on the face. Draw a line of each on white paper and smudge the end with a fingertip. The thin edge shows the base. If it turns orange or brown, the lipstick is warm. If it turns pink or purple, it is cool. Tomato and brick are warm reds. Cherry, raspberry and wine are cool ones.</p>
<h2>How finish changes the color</h2>
<ul>
<li><strong>Matte</strong> shows the color at full strength, so it suits seasons that can carry intensity, such as Deep Autumn and the Winters.</li>
<li><strong>Satin</strong> sits in between and is the easiest finish to try first.</li>
<li><strong>Sheer and gloss</strong> let your own lip color through. They are kind to Light and Soft seasons and useful when a shade is slightly too bright.</li>
</ul>
<h2>Testing in a shop</h2>
<ol>
<li>Do not put shared testers on your lips. Use a disposable applicator, and try the color on a clean fingertip, which is closer to lip color than the back of the hand.</li>
<li>Take it to daylight. Shop lighting is often warm or very bright.</li>
<li>Look at your whole face from two steps away. If you notice the mouth before the eyes, go softer or closer to your own lip color.</li>
<li>Wait ten minutes. Some formulas darken or turn pinker as they set.</li>
</ol>
<h2>When you already own the wrong shade</h2>
<p>Dab a warmer or cooler lipstick on top and blot. A little brown calms a red that is too bright, and a touch of berry cools one that is too orange. You can also use the wrong shade as a thin stain under a balm. A tube that cannot be rescued is still useful, because it tells you which direction to avoid next time.</p>''')

    G['hair-color-guide'] = ("Best Hair Colors for Every Color Season",
"Hair colors that suit each of the 12 seasons, how to read the letters and numbers on the box, and what to do before you dye.",
'''<p class="lead">Hair is the largest block of color next to your face, and you cannot take it off at night. It is worth ten minutes of comparing before you dye it.</p>
<h2>Directions for each season</h2>
<table class="cmp">
<tr><th scope="row"><a href="/en/seasons/light-spring.html">Light Spring</a></th><td>Golden or strawberry blonde, light honey brown</td></tr>
<tr><th scope="row"><a href="/en/seasons/true-spring.html">True Spring</a></th><td>Honey, copper, bright auburn, golden brown</td></tr>
<tr><th scope="row"><a href="/en/seasons/bright-spring.html">Bright Spring</a></th><td>Glossy warm brown, clear golden blonde, bright copper</td></tr>
<tr><th scope="row"><a href="/en/seasons/light-summer.html">Light Summer</a></th><td>Beige blonde, pale ash blonde, fine light highlights</td></tr>
<tr><th scope="row"><a href="/en/seasons/true-summer.html">True Summer</a></th><td>Ash blonde, cool medium brown, natural silver</td></tr>
<tr><th scope="row"><a href="/en/seasons/soft-summer.html">Soft Summer</a></th><td>Mushroom brown, smoky dark blonde</td></tr>
<tr><th scope="row"><a href="/en/seasons/soft-autumn.html">Soft Autumn</a></th><td>Soft bronde, honey lowlights in brown</td></tr>
<tr><th scope="row"><a href="/en/seasons/true-autumn.html">True Autumn</a></th><td>Chestnut, auburn, copper, golden brown</td></tr>
<tr><th scope="row"><a href="/en/seasons/deep-autumn.html">Deep Autumn</a></th><td>Espresso, dark chestnut, mahogany</td></tr>
<tr><th scope="row"><a href="/en/seasons/deep-winter.html">Deep Winter</a></th><td>Near-black brown, blue-black or deep plum gloss</td></tr>
<tr><th scope="row"><a href="/en/seasons/true-winter.html">True Winter</a></th><td>Cool dark brown, black, natural silver</td></tr>
<tr><th scope="row"><a href="/en/seasons/bright-winter.html">Bright Winter</a></th><td>Glossy dark brown or black, or a deliberate icy shade</td></tr>
</table>
<h2>Reading the box</h2>
<p>Many brands print a number such as 6.1 or 7.3. The first digit is usually the depth, from 1 for black to 10 for the lightest blonde. The digit after the point is the tone. On many charts 1 means ash, 3 means gold and 4 means copper, but brands differ, so check the chart on the shelf. Words are clearer: ash, cool and smoky for Summers and Winters, golden, honey and copper for Springs and Autumns.</p>
<h2>Compare before you commit</h2>
<p>Hold a hair swatch or a scarf in the new color next to your bare face by a window, then hold up your current color. Look at the skin around your eyes and mouth. Changing depth by one or two levels is easier to live with than changing depth and temperature together. Lighter colors also need more upkeep, because dark roots show within weeks.</p>
<h2>Patch test before you dye</h2>
<p>Do a skin test every time, even with a brand you have used before. The <a href="https://www.fda.gov/consumers/women/hair-dye-and-hair-relaxers" rel="noopener">US Food and Drug Administration</a> advises putting a small amount on the skin 48 hours ahead and not using the dye if a rash appears. Never use hair dye on eyebrows or eyelashes. Follow the times on the package, and see a doctor if you react.</p>
<h2>Smaller changes that still show</h2>
<ul>
<li>A few lighter or darker pieces around the face change the color next to your skin and leave the rest alone.</li>
<li>A gloss or toner shifts the temperature and fades over several weeks, which makes it a good trial.</li>
<li>Purple shampoo reduces yellow in blonde and gray hair. Blue shampoo does the same for orange in brown hair.</li>
</ul>
<h2>Growing out gray</h2>
<p>Gray hair is cool, so it flatters Summers and Winters with little effort. Springs and Autumns can wear it too. They usually look better if the silver has some warm lowlights, or if they bring a warm color closer to the face with a collar or scarf.</p>''')

    G['interview-wedding-styling'] = ("What Colors to Wear to Interviews, Weddings and Photos",
"Outfit colors for all 12 seasons for interviews and wedding invitations, plus simple rules for video calls and group photos.",
'''<p class="lead">Start with the dress code, then use your palette for the piece closest to your face. That order works for an office, a wedding and a family photo.</p>
<h2>Interviews</h2>
<p>Find out how people in the company dress and go one step smarter. Keep the suit, trousers or skirt in a dark or medium neutral and put your best color in the shirt, knit or blouse.</p>
'''+table('work','Three colors to combine')+'''
<p>For a very formal field such as law or banking, keep the whole outfit neutral and let the choice of white do the work: pure white for Winters, soft white for Summers, ivory or cream for Springs and Autumns.</p>
<h2>Video interviews</h2>
<ul>
<li>Avoid thin stripes and tiny checks, which can shimmer on camera.</li>
<li>Wear something clearly lighter or darker than the wall behind you.</li>
<li>Skip bright green if you use a virtual background, since parts of your top may disappear.</li>
<li>Do a test call at the same time of day, so you see the real light.</li>
</ul>
<h2>Wedding guest colors</h2>
<p>Read the invitation before you read any color guide. White is best left to the couple unless they ask for it, and some families have their own rules about red or black. After that, these combinations are festive without competing.</p>
'''+table('wedding','Main color, then accents')+'''
<h2>Portraits and group photos</h2>
<p>The camera sets its brightness for the whole picture. A large area of pure white or pure black can therefore make faces too dark or too pale. Mid-tones are easier. Put plain color near the face and keep big patterns lower down.</p>
<p>For a family picture, agree on three or four colors instead of identical outfits. Pick a neutral everybody can wear, such as navy or denim, and let each person add a shade from their own palette.</p>
<h2>The evening before</h2>
<p>Try the complete outfit on, with shoes and makeup, and look at it in daylight if you can. Take one photo. If something bothers you in the picture, it will bother you all day, so change it while there is still time.</p>''')

    G['color-trends-2026'] = ("2026 and 2027 Color Trends, Matched to Your Season",
"Cloud Dancer, Transformative Teal, Aqua Splash and Luminous Blue: what the 2026 and 2027 trend colors look like and which version suits each season.",
'''<p class="lead">Pantone and the forecasters at WGSN each name a color of the year. You do not need the exact shade, because nearly every trend color has a warm, cool, soft or bright version that fits your palette.</p>
<h2>The colors named for 2026</h2>
<ul>
<li><strong>Cloud Dancer</strong> (PANTONE 11-4201) is Pantone's choice, a soft white.</li>
<li><strong>Transformative Teal</strong> comes from the forecasters <a href="https://www.wgsn.com/en/blogs/colour-year-2026-transformative-TEAL" rel="noopener">WGSN and Coloro</a>, a dark mix of blue and green.</li>
</ul>
<h2>The colors named for 2027</h2>
<ul>
<li><strong>Aqua Splash</strong> (PANTONE 14-4812) is <a href="https://www.pantone.com/na/en-us/color-of-the-year" rel="noopener">Pantone's</a> choice, announced on December 1, 2026. It is a light, watery blue-green.</li>
<li><strong>Luminous Blue</strong> is the <a href="https://www.wgsn.com/en/blogs/colour-year-2027-luminous-blue" rel="noopener">WGSN and Coloro</a> pick, a strong and vivid blue.</li>
</ul>
<h2>Your version of each one</h2>
<table class="cmp trend"><thead><tr><td></td><th scope="col">Soft white</th><th scope="col">Teal</th><th scope="col">Aqua</th><th scope="col">Vivid blue</th></tr></thead>
'''+''.join('<tr><th scope="row">%s</th>%s</tr>'%(n,''.join('<td data-l="%s">%s</td>'%(l,chips([c]) if c else 'As an accessory') for l,c in zip(('Soft white','Teal','Aqua','Vivid blue'),cs))) for n,cs in ([(k.replace('-',' ').title(),v) for k,v in TREND.items()]))+'''</table>
<p>The Autumn palettes have no vivid blue, and Deep Winter has no pale aqua. If you want those trends anyway, wear them away from the face as shoes, a bag or a phone case.</p>
<h2>Which trend is easiest for whom</h2>
<p>Aqua Splash is close to colors that Light Spring and Light Summer already own. Luminous Blue is made for Bright and True Winter. Transformative Teal is the most flexible of the four, because teal contains both blue and green and can be pushed either way. Cloud Dancer looks simple but is the easiest to get wrong, since a white that is too cool or too creamy shows immediately next to the face.</p>
<h2>Buying a trend color without regret</h2>
<ol>
<li>Start with something small: a T-shirt, a scarf or nail polish.</li>
<li>Check that it goes with three things you already own.</li>
<li>Wait a season before buying a coat in it. If you still like it, the price may be lower too.</li>
</ol>''')
    return G
