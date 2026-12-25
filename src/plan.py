# First 21 pins. (kind, season or pair, title, description). Links carry a tag so Google Analytics can tell Pinterest visits apart, also from the app.
import datetime as D
B='https://findyourpersonalcolor.com/en/'; U='?utm_source=pinterest&utm_medium=social&utm_campaign=12-seasons'
P=[
('palette', 'soft-autumn', 'Soft Autumn Color Palette: 15 Muted Warm Colors', 'Sage, terracotta, faded teal and wheat on one clothes rail, with oatmeal and cocoa for shoes and bags. Hex codes and outfits are on the Soft Autumn page.'),
('palette', 'soft-summer', 'Soft Summer Color Palette: 15 Cool Muted Colors', 'Dusty rose, heather, sea glass and denim, with pearl gray and soft charcoal as the neutrals. The full Soft Summer palette includes hex codes and lipstick shades.'),
('versus', 'soft-autumn-or-soft-summer', 'Soft Autumn or Soft Summer? Same Clothes, Two Palettes', 'Sage or eucalyptus? Camel or rose taupe? Hold the two versions under your chin in daylight, then check with the free 12-season color analysis quiz.'),
('palette', 'deep-autumn', 'Deep Autumn Color Palette: Oxblood, Forest, Copper', 'Deep Autumn, also called Dark Autumn, wears oxblood, forest, copper and deep teal. Espresso is easier than black. Hex codes, makeup and hair notes on the page.'),
('palette', 'deep-winter', 'Deep Winter Color Palette: Burgundy, Pine, True Black', 'Deep Winter, also called Dark Winter: burgundy, pine, royal purple and petrol next to clean white and true black. See the outfits and the colors to skip.'),
('outfits', 'soft-autumn', 'Soft Autumn Outfits: 4 Looks for Work, Weekend, Dinner, Weddings', 'Oat knit with olive trousers, a teal overshirt, a rosewood slip dress and a sage wedding guest dress. Every piece comes from the Soft Autumn palette.'),
('palette', 'true-summer', 'True Summer Color Palette: Rose, Lavender, French Navy', 'True Summer is also called Cool Summer. Rose, periwinkle, raspberry and sky, with French navy where others wear black. Hex codes and jewelry notes inside.'),
('palette', 'true-autumn', 'True Autumn Color Palette: Pumpkin, Olive, Teal Green', 'True Autumn, or Warm Autumn, can wear pumpkin, mustard, rust and olive at full strength. Swap black for dark chocolate. Hex codes and lip colors on the page.'),
('swaps', 'soft-summer', 'What Soft Summer Can Wear Instead of Camel and Black', 'Rose taupe for camel, soft charcoal for black, dusty rose for coral and smoky teal for bright teal. Four swaps to take shopping.'),
('versus', 'deep-autumn-or-deep-winter', 'Deep Autumn or Deep Winter? Same Clothes, Two Palettes', 'Oxblood or burgundy? Warm ivory or clean white? Compare five pieces in both palettes and take the free 12-season quiz if you are still unsure.'),
('palette', 'light-summer', 'Light Summer Color Palette: Baby Blue, Lilac, Seafoam', 'Baby blue, shell pink, lilac and seafoam, with dusty navy as the darkest color you need. Hex codes, outfits and makeup for Light Summer.'),
('palette', 'light-spring', 'Light Spring Color Palette: Peach, Mint, Butter', 'Peach, melon, butter and mint with warm white and soft navy. The Light Spring page has the hex codes and what to wear in place of black.'),
('outfits', 'deep-winter', 'Deep Winter Outfits: 4 High Contrast Looks', 'A midnight suit with a white shirt, black denim with a graphite coat, emerald satin for dinner and royal purple for a wedding.'),
('palette', 'true-spring', 'True Spring Color Palette: Coral, Marigold, Turquoise', 'True Spring, or Warm Spring, wears coral, marigold, leaf green and warm turquoise. Clear navy is the dark neutral. Hex codes and coral lipsticks on the page.'),
('palette', 'true-winter', 'True Winter Color Palette: Royal Blue, Emerald, Icy Violet', 'True Winter is also called Cool Winter. Royal blue, blue red, emerald and icy pastels, all next to pure white. Hex codes and outfits on the page.'),
('swaps', 'deep-autumn', 'What Deep Autumn Can Wear Instead of Gray', 'Dark olive for cool gray, copper for baby pink, tomato for blue-red and warm ivory for bright white. Save it before you shop.'),
('versus', 'light-spring-or-light-summer', 'Light Spring or Light Summer? Same Clothes, Two Palettes', 'Peach or shell pink? Light sand or dove gray? Both palettes are pale, and warmth decides. Compare them, then take the free 12-season quiz.'),
('palette', 'bright-spring', 'Bright Spring Color Palette: Lime, Turquoise, Hot Coral', 'Bright Spring, or Clear Spring, can wear lime, turquoise, clear yellow and poppy without looking overdressed. Hex codes and swaps for taupe on the page.'),
('palette', 'bright-winter', 'Bright Winter Color Palette: Hot Pink, Electric Blue, Lemon', 'Bright Winter, or Clear Winter: hot pink, electric blue, lemon and clear violet beside pure white and true black. Hex codes and outfits on the page.'),
('outfits', 'soft-summer', 'Soft Summer Outfits: 4 Muted Looks', 'A slate suit with a dusty rose scarf, washed denim with a sea glass sweatshirt, plum with mauve, and a mist blue dress for weddings.'),
('swaps', 'soft-autumn', 'What Soft Autumn Can Wear Instead of Black and White', 'Cocoa for black, oatmeal for optic white, sage for kelly green and brick rose for fire red. Four swaps for a softer wardrobe.')]
START=D.date(2026,12,30)
def rows():
    for i,(k,s,t,d) in enumerate(P): yield dict(n=i+1,date=START+D.timedelta(days=i),file=s if k=='versus' else f'{s}-{k}',title=t,desc=d,link=B+('precision/' if k=='versus' else f'seasons/{s}.html')+U,kind=k)
if __name__=='__main__':
    import os
    R=list(rows()); assert len({r['file'] for r in R})==21 and all(len(r['title'])<=100 and len(r['desc'])<=500 for r in R); print(max(len(r['title']) for r in R),max(len(r['desc']) for r in R),R[-1]['date'])
    for r in R: assert os.path.exists(f"/home/claude/fypc/pins2/{r['file']}.png"); p=r['link'].split('?')[0].replace('https://findyourpersonalcolor.com','/home/claude/fypc/out/public'); assert os.path.exists(p+('index.html' if p.endswith('/') else '')),p
