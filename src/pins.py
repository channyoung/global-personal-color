# Pinterest images, 1000 x 1500. Four kinds per season.
import html, json, os, sys
sys.path.insert(0,os.path.dirname(__file__)); from check import S,ORDER; from art import *
E=html.escape; F='/home/claude/fypc/fonts'
FR=f'{F}/fontsource-variable-fraunces-6.0.0/package/files/fraunces-latin-opsz-normal.woff2'; FI=FR.replace('normal','italic'); IN=f'{F}/fontsource-variable-inter-6.0.0/package/files/inter-latin-wght-normal.woff2'
CSS=f'''@font-face{{font-family:Fr;src:url(file://{FR});font-weight:100 900}}@font-face{{font-family:Fr;src:url(file://{FI});font-weight:100 900;font-style:italic}}@font-face{{font-family:In;src:url(file://{IN});font-weight:100 900}}
*{{box-sizing:border-box;margin:0}}body{{width:1000px;height:1500px;background:#F3EFE6;color:#2B2420;font-family:In;position:relative;overflow:hidden}}h1{{font-family:Fr;font-weight:500;letter-spacing:-.025em;line-height:.98}}.u{{position:absolute;left:0;right:0;bottom:0;height:84px;display:flex;align-items:center;justify-content:center;font-size:27px;font-weight:600;letter-spacing:.01em}}svg{{display:block}}'''
def page(b): return f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body>{b}'
def nm(c): return c.split('#')[0]
def hx(c): return '#'+c.split('#')[1]
def order(cs): return sorted(cs,key=lambda c:lum(hx(c)))
def palette(k):
    s=S[k]; sw=s['neutrals']+s['colors']; dr=[hx(c) for c in order(s['colors'])]; dark=hx(order(s['neutrals'])[0]); inner=[dark]+dr
    g=''.join(f'<div style="background:{hx(c)};color:{ink(hx(c))};height:104px;padding:0 0 13px 15px;display:flex;align-items:flex-end;font-size:23px;font-weight:600;line-height:1.12;{"box-shadow:inset 0 0 0 1.5px rgba(43,36,32,.16);" if lum(hx(c))>.88 else ""}">{E(nm(c))}</div>' for c in sw)
    return page(f'<div style="position:absolute;inset:0 0 auto 0;height:1020px">{drape(inner,1000,1020,uid="p")}</div><div style="position:absolute;top:44px;left:0;right:0;text-align:center"><div style="font-size:25px;font-weight:700;letter-spacing:.02em;color:#6E6156">color palette</div></div><div style="position:absolute;left:0;right:0;top:838px;bottom:0;background:#F3EFE6;padding:46px 52px 0"><h1 style="font-size:{128 if len(s["name"])<12 else 112}px;white-space:nowrap">{E(s["name"])}</h1><div style="font-size:30px;margin:18px 0 30px;color:#6E6156;font-weight:500">{E(s["tag"])}</div><div style="display:grid;grid-template-columns:repeat(5,1fr);gap:9px">{g}</div></div><div class="u" style="height:70px;color:#6B3F4D">findyourpersonalcolor.com</div>')
def swaps(k):
    s=S[k]; r=''
    for a,b,_ in s['swaps']:
        r+=f'<div style="display:grid;grid-template-columns:1fr 1fr;height:252px;margin-bottom:12px"><div style="background:{hx(a)};color:{ink(hx(a))};padding:26px 30px;position:relative;{"box-shadow:inset 0 0 0 2px rgba(43,36,32,.16);" if lum(hx(a))>.88 else ""}"><div style="font-size:38px;font-weight:600"><s style="text-decoration-thickness:3px">{E(nm(a))}</s></div></div><div style="background:{hx(b)};color:{ink(hx(b))};padding:26px 30px;display:flex;align-items:flex-end"><div style="font-family:Fr;font-size:54px;font-weight:500;letter-spacing:-.02em;line-height:1">{E(nm(b))}</div></div></div>'
    return page(f'<div style="padding:64px 52px 0"><h1 style="font-size:96px">{E(s["name"])}:<br>wear this instead</h1><div style="font-size:30px;margin:22px 0 34px;color:#6E6156;font-weight:500">Four easy swaps for your wardrobe</div>{r}</div><div class="u" style="color:#6B3F4D">findyourpersonalcolor.com</div>')
def outfits(k):
    s=S[k]; r=''
    for t,cs,_ in s['outfits']:
        W=(46,31,23); bl=''.join(f'<div style="flex:{W[i]};background:{hx(c)};color:{ink(hx(c))};padding:0 0 16px 18px;display:flex;align-items:flex-end;font-size:25px;font-weight:600;line-height:1.1;{"box-shadow:inset 0 0 0 1.5px rgba(43,36,32,.16);" if lum(hx(c))>.88 else ""}">{E(nm(c))}</div>' for i,c in enumerate(cs))
        r+=f'<div style="margin-bottom:30px"><div style="font-family:Fr;font-size:44px;font-weight:500;margin-bottom:11px;letter-spacing:-.01em">{E(t)}</div><div style="display:flex;height:196px">{bl}</div></div>'
    return page(f'<div style="padding:62px 52px 0"><h1 style="font-size:92px">{E(s["name"])} outfits</h1><div style="font-size:30px;margin:20px 0 34px;color:#6E6156;font-weight:500">Color combinations to copy</div>{r}</div><div class="u" style="color:#6B3F4D">findyourpersonalcolor.com</div>')
def versus(a,b):
    A,B=S[a],S[b]
    def half(s,top): 
        dr=[hx(c) for c in order(s['colors'])]; return f'<div style="position:absolute;left:0;right:0;{"top:0" if top else "top:750px"};height:750px;overflow:hidden">{drape(dr,1000,750,uid="v"+str(top))}</div>'
    def lab(s,y): return f'<div style="position:absolute;left:52px;right:52px;top:{y}px;background:#F3EFE6;padding:24px 34px 28px"><h1 style="font-size:92px;white-space:nowrap">{E(s["name"])}</h1><div style="font-size:29px;margin-top:14px;color:#6E6156;font-weight:500">{E(s["tag"])}</div></div>'
    return page(half(A,1)+half(B,0)+lab(A,470)+lab(B,1176)+f'<div style="position:absolute;top:676px;left:50%;transform:translateX(-50%);background:#2B2420;color:#F3EFE6;font-family:Fr;font-style:italic;font-size:58px;padding:16px 46px 24px;border-radius:99px">or</div><div class="u" style="background:#2B2420;color:#F3EFE6;font-size:26px">Free 12-season quiz · findyourpersonalcolor.com</div>')
KIND={'palette':palette,'swaps':swaps,'outfits':outfits}
if __name__=='__main__':
    from playwright.sync_api import sync_playwright
    out='/home/claude/fypc/pins'; os.makedirs(out,exist_ok=True); want=sys.argv[1:]
    jobs=[(f'{k}-{t}',f(k)) for k in ORDER for t,f in KIND.items()]+[(f'{a}-or-{b}',versus(a,b)) for a,b in [('soft-autumn','soft-summer'),('deep-autumn','deep-winter'),('light-spring','light-summer'),('bright-spring','bright-winter'),('true-spring','true-autumn'),('true-summer','true-winter')]]
    with sync_playwright() as p:
        b=p.chromium.launch(); g=b.new_page(viewport={'width':1000,'height':1500})
        for n,(name,h) in enumerate(jobs):
            if want and not any(w in name for w in want): continue
            f=f'/tmp/pin_{n}.html'; open(f,'w').write(h); g.goto('file://'+f); g.evaluate('document.fonts.ready'); g.wait_for_timeout(60)
            over=g.evaluate("[...document.querySelectorAll('h1,div')].filter(e=>e.scrollWidth>e.clientWidth+1&&!e.querySelector('svg')).map(e=>e.textContent.slice(0,40))")
            if over: print('OVERFLOW',name,over[:3])
            g.screenshot(path=f'{out}/{name}.png')
        b.close(); print(len(jobs))
