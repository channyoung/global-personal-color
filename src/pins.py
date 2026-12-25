# Pinterest images, 1000 x 1500. Four kinds: palette (a clothes rail), outfits, swaps, versus. Every colour is worn by a garment.
import html, os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from check import S,ORDER; from clothes import *
E=html.escape; FT='/home/claude/fypc/f2/fontsource-variable-familjen-grotesk-6.0.0/package/files/familjen-grotesk-latin-wght-normal.woff2'
nm=lambda c:c.split('#')[0]; hx=lambda c:'#'+c.split('#')[1]
def order(cs): return sorted(cs,key=lambda c:lum(hx(c)))
WALL={'light-spring':('#2F4568','#FFFFFF'),'true-spring':('#FFF6DF','#1F1A14'),'bright-spring':('#FFFFFF','#16130F'),'light-summer':('#3C4A6B','#FFFFFF'),'true-summer':('#E4EAF2','#1B2438'),'soft-summer':('#3A3C44','#F3F1EF'),'soft-autumn':('#43342C','#F6EDDF'),'true-autumn':('#F5E6C4','#2A1B10'),'deep-autumn':('#F1E6D3','#2A1712'),'deep-winter':('#DDE3EC','#0C1020'),'true-winter':('#F4F8FD','#0B0F1C'),'bright-winter':('#FFFFFF','#0B0B12')}
CSS=f"@font-face{{font-family:Fa;src:url(file://{FT});font-weight:400 700}}*{{margin:0}}svg{{display:block}}"
def tx(x,y,s,t,f,w=600,ls=0,a='start',x_=''): return f'<text x="{x}" y="{y}" font-family="Fa" font-size="{s}" font-weight="{w}" letter-spacing="{ls}" text-anchor="{a}" fill="{f}" {x_}>{E(t)}</text>'
def page(b,wall): return f'<!doctype html><meta charset=utf-8><style>{CSS}body{{background:{wall}}}</style><svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1500" viewBox="0 0 1000 1500">{b}</svg>'
def url(f): return tx(500,1462,30,'findyourpersonalcolor.com',f,600,0,'middle')
KINDS=['knit','dress','shirt','coat','knit','dress','shirt','coat','knit','dress']; LEN={'knit':540,'shirt':580,'coat':730,'dress':760}
def rail(k,y=352,w=1000,labels=True,fs=36,hook='#9A968F',bar='#B9B4AE'):
    cs=S[k]['colors']; n=len(cs); o=f'<rect x="0" y="{y}" width="{w}" height="15" fill="{bar}"/>'
    for i,c in enumerate(cs): o+=side(round(98+(w-196)*i/(n-1)),y+50,86,LEN[KINDS[i]]-(i%3)*26,hx(c),KINDS[i],nm(c) if labels else '',fs=fs,hook=hook)
    return o
FLOOR=[(lambda c:shoe(c,'sneaker'),.62,40),(bag,.50,0),(lambda c:shoe(c,'boot'),.62,22),(clutch,.52,26),(lambda c:shoe(c,'loafer'),.62,46)]
def palette(k):
    s=S[k]; wall,fg=WALL[k]; dark=lum(wall)<.4; o=tx(48,158,148,s['name'],fg,700,-5)+tx(54,240,66,'color palette',fg,600,-1)+rail(k,hook='#A8A49D' if dark else '#8D8A86',bar='#C9C4BC' if dark else '#B4AFA8')
    for i,c in enumerate(s['neutrals'][:5]):
        x=52+i*184; f,sc,dy=FLOOR[i]; h=hx(c); near=abs(lum(h)-lum(wall))<.05
        if near: h2=mix(h,'#FFFFFF' if dark else '#000000',.10)
        o+=(f'<g style="paint-order:stroke" stroke="{fg}" stroke-opacity=".28" stroke-width="2">' if near else '<g>')+g(f(h),x,1236+dy,sc)+'</g>'+tx(x,1404,26,nm(c),fg,600)
    return page(o+url(fg),wall)
# ---- outfits: each look is drawn from the sentence printed under it
def look(items): return ''.join(g(a,x,y,s,r) for a,x,y,s,r in items)
def LOOKS(k):
    c=[[hx(x) for x in o[1]] for o in S[k]['outfits']]
    if k=='soft-autumn': return [
        [(trousers(c[0][1]),196,20,.86,0),(knit(c[0][0]),0,8,.84,0),(shoe(c[0][2]),34,300,.62,0)],
        [(shirt(c[1][0],1,c[1][1]),0,6,.90,0),(shoe(c[1][2],'boot'),240,268,.66,0)],
        [(dress(c[2][0]),20,0,.80,0),(scarf(c[2][1]),232,16,.60,0),(earrings(c[2][2]),262,262,.52,0)],
        [(dress(c[3][0],'day'),10,0,.80,0),(bag(c[3][1]),240,56,.56,0),(shoe(c[3][2],'sandal'),240,282,.62,0)]]
    if k=='deep-winter': return [
        [(trousers(c[0][0]),196,20,.86,0),(blazer(c[0][0],c[0][1]),0,4,.84,0),(bag(c[0][2]),52,286,.38,0)],
        [(trousers(c[1][0],1),206,20,.86,0),(coat(c[1][1]),6,0,.80,0),(beanie(c[1][2]),168,0,.30,0)],
        [(dress(c[2][0]),24,0,.80,0),(shoe(c[2][1],'heel'),236,270,.62,0),(clutch(c[2][2]),240,70,.52,0)],
        [(dress(c[3][0]),24,0,.80,0),(earrings(c[3][2]),256,80,.56,0),(shoe(c[3][1],'heel'),236,270,.62,0)]]
    if k=='soft-summer': return [
        [(trousers(c[0][1]),196,20,.86,0),(blazer(c[0][1],c[0][0]),0,4,.84,0),(scarf(c[0][2]),44,268,.36,0)],
        [(trousers(c[1][0],1),196,20,.86,0),(knit(c[1][1]),0,8,.84,0),(shoe(c[1][2],'sneaker'),34,296,.62,0)],
        [(knit(c[2][0],0),0,8,.84,0),(skirt(c[2][1]),198,30,.84,0),(shoe(c[2][2],'heel'),36,292,.62,0)],
        [(dress(c[3][0],'day'),20,0,.80,0),(clutch(c[3][1]),236,70,.52,0),(shoe(c[3][2],'heel'),236,270,.62,0)]]
CAP={'soft-autumn':['Oat knit, olive trousers, cocoa loafers','Teal overshirt, wheat tee, camel boots','Rosewood dress, mushroom wrap','Sage dress, dusty peach bag'],
 'deep-winter':['Midnight suit, white shirt, burgundy bag','Black denim, graphite coat, cobalt hat','Emerald satin, black heels, icy clutch','Royal purple with clear stones'],
 'soft-summer':['Slate suit, pearl knit, rose scarf','Washed denim, sea glass sweatshirt','Plum and mauve, charcoal shoes','Mist blue dress, pewter heels']}
def outfits(k):
    s=S[k]; wall,fg=WALL[k]; o=tx(48,150,128,s['name'],fg,700,-4)+tx(54,236,74,'outfits',fg,600,-1)
    panel=mix(wall,'#FFFFFF',.88) if lum(wall)<.4 else '#FFFFFF'
    for i,(it,cap) in enumerate(zip(LOOKS(k),CAP[k])):
        x=36+(i%2)*470; y=286+(i//2)*566; o+=f'<rect x="{x}" y="{y}" width="458" height="554" fill="{panel}"/>'+g(look(it),x+24,y+74)+tx(x+24,y+48,32,s['outfits'][i][0],'#1C1A19',700,-.3)+tx(x+24,y+528,23,cap,'#1C1A19',600,-.2)
    return page(o+url(fg),wall)
# ---- swaps: the same garment, first in the colour to skip and then in the one to wear
SW=[lambda c:coat(c),lambda c:knit(c),lambda c:tee(c),lambda c:shirt(c)]
def swaps(k):
    s=S[k]; wall,fg=WALL[k]; a0,b0=nm(s['swaps'][0][0]).lower(),nm(s['swaps'][0][1]).lower()
    o=tx(50,86,44,s['name'],fg,600,-.5)+tx(48,196,104,f'Skip {a0},',fg,700,-3)+tx(48,302,104,f'wear {b0}',fg,700,-3)
    SH=[(coat,.70,480),(knit,.70,332),(dress,.70,472),(shirt,.70,328)]
    for i,(a,b,_) in enumerate(s['swaps']):
        f,sc,H=SH[i]; x=36+(i%2)*470; y=352+(i//2)*532; p='#FFFFFF' if lum(wall)>.4 else mix(wall,'#FFFFFF',.88); o+=f'<rect x="{x}" y="{y}" width="458" height="520" fill="{p}"/>'
        for h,gx in ((hx(a),x+14),(hx(b),x+234)):
            st='stroke="#1C1A19" stroke-opacity=".22" stroke-width="2.4"' if lum(h)>.85 else ''; o+=f'<g {st}>'+g(f(h),gx,y+224-H*sc/2,sc)+'</g>'
        o+=tx(x+119,y+484,30,nm(a),'#1C1A19',600,-.2,'middle','text-decoration="line-through"')+tx(x+339,y+484,33,nm(b),'#1C1A19',700,-.4,'middle')
    return page(o+url(fg),wall)
# ---- versus: the same five garments in both palettes
PAIR={('soft-autumn','soft-summer'):[('Sage','Eucalyptus'),('Dusty Peach','Shell Pink'),('Camel','Rose Taupe'),('Faded Teal','Smoky Teal'),('Cocoa','Soft Charcoal')],
 ('deep-autumn','deep-winter'):[('Oxblood','Burgundy'),('Forest','Pine'),('Warm Ivory','Clean White'),('Deep Teal','Petrol'),('Espresso','True Black')],
 ('light-spring','light-summer'):[('Peach','Shell Pink'),('Mint','Seafoam'),('Light Sand','Dove'),('Aqua','Pale Aqua'),('Soft Navy','Dusty Navy')],
 ('bright-spring','bright-winter'):[('Hot Coral','Hot Pink'),('Kelly Green','Emerald'),('Bright Ivory','Pure White'),('Azure','Electric Blue'),('Bright Navy','True Black')]}
VG=[knit,tee,shirt,trousers,coat]
def versus(a,b):
    A,B=S[a],S[b]; col=lambda s,n: next(hx(c) for c in s['neutrals']+s['colors']+s['accents'] if nm(c)==n); o=''; W={'soft-autumn':('#F3E9DA','#E3E6EA'),'deep-autumn':('#F1E3CC','#DDE3EC'),'light-spring':('#FFF3DC','#E6EDF7'),'bright-spring':('#FFE9BF','#D9E6F7')}[a]
    o+=f'<rect width="500" height="1500" fill="{W[0]}"/><rect x="500" width="500" height="1500" fill="{W[1]}"/>'; fg='#1C1A19'
    for x,s in ((34,A),(534,B)):
        p=s['name'].split(' '); o+=tx(x,112,104,p[0],fg,700,-3)+tx(x,206,104 if len(p[1])<7 else 104,p[1],fg,700,-3)
    o+=f'<circle cx="500" cy="300" r="36" fill="{fg}"/>'+tx(500,311,34,'or',W[0],700,0,'middle')
    pos=[(30,262,.66),(250,262,.66),(30,574,.70),(276,560,.66),(142,872,.80)]
    for i,(p,q) in enumerate(PAIR[(a,b)]):
        for dx,s,n in ((0,A,p),(500,B,q)):
            x,y,sc=pos[i]; h=col(s,n); H={0:222,1:214,2:236,3:270,4:386}[i]; st='stroke="#1C1A19" stroke-opacity=".2" stroke-width="2.4"' if lum(h)>.84 else ''
            o+=f'<g {st}>'+g(VG[i](h),x+dx,y,sc)+'</g>'+tx(x+dx+150*sc,y+H+30,27,n,fg,600,-.2,'middle')
    o+=f'<rect y="1360" width="1000" height="140" fill="{fg}"/>'+tx(500,1420,36,'Free 12-season quiz',W[0],700,0,'middle')+tx(500,1464,28,'findyourpersonalcolor.com',W[0],600,0,'middle')
    return page(o,W[0])
KIND={'palette':palette,'outfits':outfits,'swaps':swaps}
JOBS=[(f'{k}-palette',lambda k=k:palette(k)) for k in ORDER]+[(f'{k}-outfits',lambda k=k:outfits(k)) for k in CAP]+[(f'{k}-swaps',lambda k=k:swaps(k)) for k in ORDER]+[(f'{a}-or-{b}',lambda a=a,b=b:versus(a,b)) for a,b in PAIR]
if __name__=='__main__':
    from playwright.sync_api import sync_playwright
    out='/home/claude/fypc/pins2'; os.makedirs(out,exist_ok=True); want=sys.argv[1:]
    with sync_playwright() as p:
        b=p.chromium.launch(); q=b.new_page(viewport={'width':1000,'height':1500})
        for n,(name,f) in enumerate(JOBS):
            if want and not any(w in name for w in want): continue
            t=f'/tmp/pin_{n}.html'; open(t,'w').write(f()); q.goto('file://'+t); q.evaluate('document.fonts.ready'); q.wait_for_timeout(60)
            bad=q.evaluate("[...document.querySelectorAll('text')].filter(e=>{const r=e.getBoundingClientRect();return r.right>992||r.left<8||r.bottom>1496}).map(e=>e.textContent)")
            if bad: print('OUT OF FRAME',name,bad)
            q.screenshot(path=f'{out}/{name}.png')
        b.close()
