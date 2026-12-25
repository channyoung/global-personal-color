# English guides, part 1: basics. {slug: (title, description, body)}. Helpers (row, table, strip) come from guides.py.
def basics(table, chips, strip, trio):
    G = {}
    G['what-is-personal-color'] = ("What Is Seasonal Color Analysis? A Beginner's Guide",
"What color analysis means, how the four and twelve season systems work, what undertone is, and how to find your own season without paying first.",
'''<p class="lead">Color analysis is a way of sorting clothes, makeup and hair colors by how well they sit next to your own skin, eyes and hair. In Korea and Japan it is called personal color, and that is the name we use for this site. People use it mainly to choose what goes near the face.</p>
<h2>Why one color looks different on two people</h2>
<p>We never see a color alone. Put a gray square on a red background and it looks slightly green. Put the same gray on green and it looks slightly red. Your face is surrounded by color too, from your collar to your hair, and the eye compares all of it at once.</p>
<p>Fabric also reflects light. A bright orange scarf throws a little orange onto the chin. On some faces that looks healthy, and on others it brings out redness or yellow patches that were hardly visible before.</p>
<h2>The three questions behind every season</h2>
<ul>
<li><strong>Temperature.</strong> Do you look better in colors that lean yellow, such as cream and coral, or in colors that lean blue, such as soft white and rose?</li>
<li><strong>Depth.</strong> Is your overall coloring light or dark? Hair counts here as much as skin.</li>
<li><strong>Clarity.</strong> Do clear, bright colors suit you, or do you look calmer in dusty ones?</li>
</ul>
<h2>Four seasons, then twelve</h2>
<p>The four-season version combines the answers into broad groups. <a href="spring-warm-guide.html">Spring</a> is warm, light and clear. <a href="summer-cool-guide.html">Summer</a> is cool, light and soft. <a href="autumn-warm-guide.html">Autumn</a> is warm, deep and soft. <a href="winter-cool-guide.html">Winter</a> is cool, deep and clear.</p>
<p>Plenty of people fit one of these only loosely, so the twelve-season version also asks which trait stands out most. A Winter whose main feature is darkness becomes Deep Winter. One whose main feature is brightness becomes Bright Winter. You can compare all twelve on the <a href="/en/seasons/">season pages</a>.</p>
<h2>What undertone means</h2>
<p>Undertone is the cast that is left when you ignore how light or dark the skin is. It can be golden, pink, olive or close to neutral. Very pale skin can be warm and very deep skin can be cool, so depth tells you nothing about temperature. A tan makes the surface darker, but most people keep the same undertone all year.</p>
<h2>Where the idea came from</h2>
<p>The Swiss painter and teacher Johannes Itten noticed that his students preferred color combinations that echoed their own hair and skin, and wrote about it in <em>The Art of Color</em> in 1961. Carole Jackson's book <em>Color Me Beautiful</em> made the four seasons popular with shoppers in 1980. Later consultants split the seasons further, and that is why names and borders vary a little from one system to the next.</p>
<h2>What it can and cannot do</h2>
<p>A palette makes shopping quicker, and it helps the clothes you own go together. It is a styling method, though, and there is no laboratory test for a season. Two consultants can place the same person in neighboring seasons. If a color on your "avoid" list makes you happy, wear it.</p>
<h2>How to find your season</h2>
<ol>
<li>Try the <a href="warm-vs-cool-tone.html">five checks for undertone</a> by a window. They take about ten minutes.</li>
<li>Take the <a href="/en/precision/">12-season quiz</a> and write down your result and the season next to it.</li>
<li>Hold up clothes from both palettes near your face in daylight and compare.</li>
<li>If two seasons still look equally good, consider a <a href="draping-vs-online-quiz.html">draping session</a> with a consultant.</li>
</ol>''')

    G['warm-vs-cool-tone'] = ("Warm or Cool Undertone? 5 Checks to Try at Home",
"Five undertone checks you can do by a window, how much to trust each one, and what to do when the answers disagree.",
'''<p class="lead">No single check settles whether you are warm or cool. Do all five in daylight, write the answers down, and see which side comes up more often.</p>
<h2>Before you start</h2>
<p>Take off your makeup and tie back colored hair. Stand near a window, out of direct sun, and switch the room lights off. Wear a white or gray top, because a bright one reflects onto your neck and changes what you see.</p>
<h2>1. Gold and silver</h2>
<p>Hold a gold piece and a silver piece of about the same size against your jaw, one after the other. Look at the skin and ignore the metal. If the skin looks even next to gold, note "warm". If silver does that, note "cool". If both look fine, note "neutral", which is a real answer.</p>
<h2>2. White paper</h2>
<p>Hold a sheet of plain white printer paper beside your bare face. Next to a true white, most skin shows a cast. Golden, peach or yellowish counts as warm. Pink, rosy or bluish counts as cool. Greenish skin is olive, and olive can go either way.</p>
<h2>3. Bare lips and cheeks</h2>
<p>Lips that lean peach or coral point to warm. Lips that lean rose or mauve point to cool. Judge the cheeks after you have been sitting quietly for a while, since heat, exercise and a glass of wine all add pink.</p>
<h2>4. Wrist veins</h2>
<p>The usual rule says green veins mean warm and blue or purple veins mean cool. Treat this one as half a vote. A <a href="https://opg.optica.org/abstract.cfm?URI=ao-35-7-1151" rel="noopener">1996 study in Applied Optics</a> found that the color of a vein depends on how skin scatters and absorbs light and on the blood inside, so you are seeing much more than undertone. On deep skin the veins may not show at all.</p>
<h2>5. Your history in the sun</h2>
<p>People who tan easily are often told they are warm, and people who burn are told they are cool. How you react to the sun mostly depends on how much melanin your skin makes, so this is the weakest clue of the five. Answer from memory and do not go out and test it.</p>
<h2>Reading your answers</h2>
<table class="cmp"><tr><th scope="row">Mostly warm</th><td>Look at <a href="spring-warm-guide.html">Spring</a> if light, clear colors suit you, and at <a href="autumn-warm-guide.html">Autumn</a> if deeper, earthy ones do.</td></tr>
<tr><th scope="row">Mostly cool</th><td>Look at <a href="summer-cool-guide.html">Summer</a> if soft colors suit you, and at <a href="winter-cool-guide.html">Winter</a> if strong contrast does.</td></tr>
<tr><th scope="row">Split down the middle</th><td>You are probably neutral. Seasons whose names start with Light, Soft, Bright or Deep sit closer to the border than the True ones.</td></tr></table>
<h2>A tie-breaker from your own wardrobe</h2>
<p>Pull out pairs of tops that differ mainly in temperature: cream and bright white, camel and cool gray, coral and rose, tomato red and raspberry. Hold each pair under your chin and swap quickly. Watch the shadows under your eyes and around your mouth. With the less flattering color of the pair, those shadows usually look darker.</p>
<h2>Mistakes that flip the result</h2>
<ul>
<li>Checking in a bathroom with yellow bulbs. Everybody looks warm there.</li>
<li>Judging a face that is red from sunburn, heat or a skin condition. Compare the side of your neck instead.</li>
<li>Confusing deep with warm, or pale with cool. Depth is a separate question.</li>
</ul>''')

    G['draping-vs-online-quiz'] = ("Color Draping or an Online Quiz: Which Should You Choose?",
"What happens in a professional color draping session, what a free quiz can and cannot tell you, and which questions to ask before you book.",
'''<p class="lead">A draping session costs more and shows you more. A quiz is free and takes minutes. The better choice depends on what you plan to do with the answer.</p>
<h2>A draping session, step by step</h2>
<p>You sit in front of a mirror without makeup, in daylight or under daylight lamps, with colored hair covered. The consultant lays fabrics under your chin in pairs. The first pairs compare warm with cool. Later ones compare light with dark and clear with muted. You watch your own face change, which is the part no website can copy. Most people leave with a season and a small fan of color swatches for shopping.</p>
<h2>What an online quiz does</h2>
<p>A quiz asks about your hair, eyes, skin and the clothes that already earn compliments, then adds up the answers. <a href="/en/precision/">Our 12-season quiz</a> has 17 questions and shows the season closest to your score. It cannot see you, so it is only as accurate as your answers. If you have dyed your hair for ten years and forgotten the original color, the result will show it.</p>
<h2>Side by side</h2>
<table class="cmp"><thead><tr><td></td><th scope="col">Draping</th><th scope="col">Online quiz</th></tr></thead>
<tr><th scope="row">Cost</th><td>A fee that varies a lot by city and consultant</td><td>Free here</td></tr>
<tr><th scope="row">Time</th><td>An appointment, plus travel</td><td>One to three minutes</td></tr>
<tr><th scope="row">Based on</th><td>Real fabric next to your face</td><td>Your own description</td></tr>
<tr><th scope="row">Weak point</th><td>Depends on the consultant's eye and training</td><td>Depends on honest, careful answers</td></tr>
<tr><th scope="row">You keep</th><td>Usually a swatch fan</td><td>A palette page with hex codes</td></tr></table>
<h2>When a session is worth the money</h2>
<ul>
<li>You are about to replace a large part of your wardrobe, or change your hair color.</li>
<li>Quizzes and home checks keep landing on two neighboring seasons.</li>
<li>You want to learn to see the difference yourself, and you would enjoy the appointment.</li>
</ul>
<p>If you only want to know which white T-shirt to buy, a quiz and ten minutes by the window will do.</p>
<h2>Questions to ask before you book</h2>
<ul>
<li>Which system do you use, and how many seasons does it have?</li>
<li>What is the light source in the room?</li>
<li>Will you show me my second-best season as well?</li>
<li>Do I take home swatches, and are they included in the price?</li>
<li>Do you also sell makeup or clothes, and is buying optional?</li>
</ul>
<h2>Using both</h2>
<p>Take the quiz first and write down the top two seasons. Bring three tops you wear all the time to the appointment and ask where each one falls. If the quiz and the consultant disagree, go with the one you can see in the mirror.</p>''')

    G['how-accurate-is-ai-diagnosis'] = ("How Accurate Is AI Color Analysis?",
"What photo-based color tools measure, why the same face gets different results, and a simple test to see whether you can trust a tool.",
'''<p class="lead">A photo tool can only judge the photo. If the light in the picture is wrong, the season will be wrong too, however clever the software is.</p>
<h2>What these tools measure</h2>
<p>There are roughly three kinds. The simplest averages the color in the middle of the picture and matches it to a season. A more advanced one finds the face first and samples skin, eyes and hair separately. The newest are general AI assistants that look at a selfie and describe what they see.</p>
<p>The <a href="/en/#analysis-card-zone">photo check on this site</a> is the first kind. It is plain arithmetic with no AI in it, and it suggests one of four seasons. We treat its answer as a hint, and so should you.</p>
<h2>Why the same face gets two answers</h2>
<ul>
<li><strong>White balance.</strong> Phone cameras correct color automatically. The same cheek can look golden in one shot and pink in the next because something else in the frame changed.</li>
<li><strong>Light bulbs.</strong> Warm bulbs add yellow, and a screen in a dark room adds blue.</li>
<li><strong>Surroundings.</strong> A red wall or a bright shirt reflects onto the skin.</li>
<li><strong>Beauty modes.</strong> Many phones smooth and brighten faces by default. The tool then measures the filter.</li>
</ul>
<h2>Test the tool before you believe it</h2>
<p>Take three photos within a few minutes: one by a window, one a step further into the room, and one by the window while you hold a sheet of white paper next to your face. Run all three. If the season stays the same, the tool is at least consistent. If it jumps from warm to cool, it is reading the light in your room.</p>
<h2>AI assistants that name your season</h2>
<p>A chatbot will usually give you a confident answer from one selfie. Ask it which features led to that season, and then show it a second photo taken in different light. A changed answer tells you how much weight to give the first one. It is also reasonable to ask where the picture goes. Our photo check runs on your own device and uploads nothing, but many services process images on their servers.</p>
<h2>What no photo shows</h2>
<p>Color analysis asks how your face reacts when the color next to it changes. One picture holds only one moment with one set of clothes. A person holding up two scarves in front of a mirror gets information that the camera never records.</p>
<h2>A sensible order</h2>
<ol>
<li>Take a careful photo using these <a href="photo-tips-for-diagnosis.html">photo tips</a> and note the result.</li>
<li>Answer the <a href="/en/precision/">12-season quiz</a>, which does not depend on a camera.</li>
<li>If the two agree on warm or cool, start with that half of the seasons. If they disagree, do the <a href="warm-vs-cool-tone.html">undertone checks</a> before you decide.</li>
</ol>''')

    G['photo-tips-for-diagnosis'] = ("How to Take a Photo for Color Analysis",
"Light, background, camera settings and a one-minute checklist for a photo that shows your real skin color, whatever color tool you use.",
'''<p class="lead">For a color check, the light matters more than the camera. A cheap phone by a window beats an expensive one under a kitchen lamp.</p>
<h2>Get the light right</h2>
<p>Stand facing a window during the day, about a step away from it, and switch off every lamp in the room. A bright but cloudy day is ideal because the light is soft and even. Direct sun creates hard shadows and yellow highlights, and early morning or sunset light turns everybody golden.</p>
<h2>Clear the background and your collar</h2>
<p>Stand in front of a white, gray or beige wall if you have one. Wear a plain white or gray top, or tuck a white towel around your neck. Colored walls and bright shirts reflect onto the skin, and they also influence the camera's automatic color correction.</p>
<h2>Set up the camera</h2>
<ol>
<li>Wipe the lens. A greasy lens softens the color of everything.</li>
<li>Turn off beauty mode, portrait lighting and any filter that switches on by itself.</li>
<li>Hold the phone at eye level and at arm's length, or lean it on a shelf and use the timer.</li>
<li>Tap on your face so that the camera sets the brightness for your skin and not for the wall.</li>
<li>Keep your face in the center. <a href="/en/#analysis-card-zone">Our photo check</a> reads the middle of the picture, so hair or background in the center will confuse it.</li>
</ol>
<h2>If your skin is very fair or very deep</h2>
<p>Automatic exposure aims for a middle brightness. It tends to darken very fair faces and lighten very deep ones. After you tap on your face, use the brightness slider until the picture matches what you see in the mirror. If you cannot get a match, trust the quiz more than the photo.</p>
<h2>Bare face or makeup</h2>
<p>Take the photo without foundation, blush, tinted sunscreen or tone-up cream, since these replace the color you want to measure. Clear moisturizer is fine once it has sunk in. If your hair is dyed, pull it back so that it stays out of the frame.</p>
<h2>One-minute checklist</h2>
<ul>
<li>Facing a window, with lamps off</li>
<li>Plain wall and a white or gray top</li>
<li>No filter, no beauty mode, clean lens</li>
<li>No base makeup</li>
<li>Face in the center, looking straight ahead</li>
</ul>
<h2>Take more than one</h2>
<p>Take three photos and compare them. If one has a clearly different color, delete it and shoot again. When the results still vary, do the <a href="warm-vs-cool-tone.html">undertone checks</a> by the same window, where you can watch your skin directly.</p>''')

    G['color-psychology-confidence'] = ("How Color Affects Confidence and First Impressions",
"What research says about color and emotion, what it does not prove, and how to use color for interviews, presentations and ordinary days.",
'''<p class="lead">Color does carry meaning, though less reliably than most articles claim. Here is what the research supports and how you might use it when you get dressed.</p>
<h2>What people around the world agree on</h2>
<p>In a <a href="https://doi.org/10.1177/0956797620948810" rel="noopener">2020 study in Psychological Science</a>, 4,598 people from 30 countries matched color words with emotions. The patterns were strikingly similar from one country to the next. Yellow went with joy, black with sadness and fear, and red with both love and anger.</p>
<p>There were local differences as well. Participants from China linked white with sadness as well as relief, for example. People from countries that share a language or a border gave more similar answers.</p>
<h2>What the research does not prove</h2>
<p>Linking a word with a feeling is one thing. Changing how an interviewer sees you is another. In a <a href="https://doi.org/10.3389/fpsyg.2015.00368" rel="noopener">2015 review</a>, the psychologist Andrew Elliot described research on color and behavior as still at an early stage and asked for patience and caution before anyone applies it to real life. So be skeptical when an article promises that a blue shirt will get you the job.</p>
<h2>Where your season fits in</h2>
<p>Seasonal color works on a different question. It is about which shades make your skin look even and rested. We do not know of solid studies showing that a palette raises confidence. The practical argument is simpler: when you have already decided what works near your face, you spend less of the morning doubting it.</p>
<h2>Choosing a color for the day</h2>
<p>If you like to dress for a mood, pick the message first and then find the shade inside your own palette.</p>
<ul>
<li><strong>Presentation or negotiation:</strong> a dark, clear base such as '''+chips([('true-summer','French Navy'),('deep-autumn','Espresso'),('true-winter','Navy')])+''' with one lighter color near the face.</li>
<li><strong>First meeting with a client:</strong> a mid-tone that looks friendly, such as '''+chips([('soft-summer','Denim'),('light-spring','Soft Navy'),('soft-autumn','Faded Teal')])+'''.</li>
<li><strong>A day when you feel flat:</strong> the liveliest color in your palette, worn where you will see it, on a sleeve or a scarf.</li>
<li><strong>A difficult conversation:</strong> something quiet and familiar. New clothes are a distraction.</li>
</ul>
<h2>Mind the setting</h2>
<p>Meanings change with place and occasion. White is a wedding color in many countries and a mourning color in others. Red is festive at a Chinese or Indian wedding and may look like a statement at a small office meeting. When you are a guest somewhere new, ask.</p>
<h2>Run your own test</h2>
<p>For two weeks, write down what you wore near your face and how the day felt, in one line. By the end you will have a short list of colors that work for you. That is better evidence for your own wardrobe than any general rule.</p>''')
    return G
