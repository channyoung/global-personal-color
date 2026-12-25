# First 21 pins. (kind, season or pair, title, description). Links carry a tag so Google Analytics can tell Pinterest visits apart, also from the app.
import datetime as D
B='https://findyourpersonalcolor.com/en/'; U='?utm_source=pinterest&utm_medium=social&utm_campaign=12-seasons'
P=[('palette','soft-autumn','Soft Autumn Color Palette: 15 Muted Warm Colors','Sage, terracotta, oatmeal and dusty peach. The full Soft Autumn color palette with hex codes, outfit ideas, makeup and the colors to skip.'),
('palette','soft-summer','Soft Summer Color Palette: 15 Cool Muted Colors','Dusty rose, slate, heather and sea glass. See the whole Soft Summer color palette with hex codes, outfits, lipstick shades and easy wardrobe swaps.'),
('versus','soft-autumn-or-soft-summer','Soft Autumn or Soft Summer? How to Tell','Both are muted, but one is warm and one is cool. Compare the two palettes, then take the free 12-season color analysis quiz to find your season.'),
('palette','deep-autumn','Deep Autumn Color Palette: Rich, Dark, Warm Colors','Oxblood, espresso, forest and burnt orange. The Deep Autumn (Dark Autumn) color palette with hex codes, outfits, makeup and hair color tips.'),
('palette','deep-winter','Deep Winter Color Palette: Dark Cool Colors That Work','Burgundy, pine, midnight and royal purple. The Deep Winter (Dark Winter) color palette with outfit ideas, lipstick shades and colors to avoid.'),
('outfits','soft-autumn','Soft Autumn Outfits: 4 Color Combinations to Copy','Four Soft Autumn outfit color combinations for work, weekends, dinner and weddings. Save this for your next shopping trip.'),
('palette','true-summer','True Summer Color Palette: Cool Rose, Lavender and Navy','Also called Cool Summer. Periwinkle, raspberry, powder blue and French navy, with hex codes, outfits, makeup and jewelry tips.'),
('palette','true-autumn','True Autumn Color Palette: Pumpkin, Olive and Teal','Also called Warm Autumn. A golden, earthy color palette with hex codes, outfit formulas, lipstick shades and hair color ideas.'),
('swaps','soft-summer','What Soft Summer Should Wear Instead of Black and Camel','Four easy wardrobe swaps for Soft Summer: rose taupe for camel, soft charcoal for black, and two more. Small changes, softer face.'),
('versus','deep-autumn-or-deep-winter','Deep Autumn or Deep Winter? Compare the Palettes','Espresso or true black? Gold or silver? See both dark palettes side by side and take the free 12-season quiz to check yours.'),
('palette','light-summer','Light Summer Color Palette: Pale, Cool and Airy','Baby blue, shell pink, lilac and seafoam. The Light Summer color palette with hex codes, outfits and what to wear instead of black.'),
('palette','light-spring','Light Spring Color Palette: Fresh, Light, Warm Colors','Peach, melon, mint and butter yellow. The Light Spring color palette with hex codes, outfit ideas, makeup and hair color tips.'),
('outfits','deep-winter','Deep Winter Outfits: 4 High Contrast Combinations','Deep Winter outfit colors for the office, weekends, dinner and weddings. Emerald with black, midnight with white, and more.'),
('palette','true-spring','True Spring Color Palette: Coral, Marigold and Turquoise','Also called Warm Spring. Bright, golden colors with hex codes, outfits, coral lipstick shades and the colors that hide your glow.'),
('palette','true-winter','True Winter Color Palette: Icy, Crisp, Clear Colors','Also called Cool Winter. Royal blue, emerald, blue red and pure white, with hex codes, outfit ideas and makeup.'),
('swaps','deep-autumn','What Deep Autumn Should Wear Instead of Gray','Four easy swaps for Deep Autumn: dark olive for gray, warm ivory for bright white, and two more. Save it before you shop.'),
('versus','light-spring-or-light-summer','Light Spring or Light Summer? Spot the Difference','Peach or baby pink? Both palettes are light, but one is warm and one is cool. Compare them and take the free 12-season quiz.'),
('palette','bright-spring','Bright Spring Color Palette: Vivid Warm Colors','Also called Clear Spring. Hot coral, turquoise, lime and clear yellow, with hex codes, outfits and what to wear instead of taupe.'),
('palette','bright-winter','Bright Winter Color Palette: Electric Cool Colors','Also called Clear Winter. Hot pink, electric blue, clear violet and lemon, with hex codes, outfit ideas and makeup.'),
('outfits','soft-summer','Soft Summer Outfits: 4 Muted Color Combinations','Soft Summer outfit colors for work, weekends, dinner and weddings: slate with dusty rose, denim with sea glass, and more.'),
('swaps','soft-autumn','What Soft Autumn Should Wear Instead of Black and White','Four easy wardrobe swaps for Soft Autumn: cocoa for black, oatmeal for white, sage for bright green, brick rose for red.')]
START=D.date(2026,12,30)
def rows():
    for i,(k,s,t,d) in enumerate(P): yield dict(n=i+1,date=START+D.timedelta(days=i),file=s if k=='versus' else f'{s}-{k}',title=t,desc=d,link=B+('precision/' if k=='versus' else f'seasons/{s}.html')+U,kind=k)
if __name__=='__main__':
    import os
    R=list(rows()); assert len({r['file'] for r in R})==21 and all(len(r['title'])<=100 and len(r['desc'])<=500 for r in R); print(max(len(r['title']) for r in R),max(len(r['desc']) for r in R),R[-1]['date'])
    for r in R: assert os.path.exists(f"/home/claude/fypc/pins/{r['file']}.png"); p=r['link'].split('?')[0].replace('https://findyourpersonalcolor.com','/home/claude/fypc/out/public'); assert os.path.exists(p+('index.html' if p.endswith('/') else '')),p
