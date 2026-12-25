# Clothes drawn from a palette: a rail seen from the front, folded knits, and flat garments. Plain vector shapes, no photos, no people.
import math
def _rgb(h): return [int(h[i:i+2],16) for i in (1,3,5)]
def lum(h): r,g,b=[x/255 for x in _rgb(h)]; return .2126*r+.7152*g+.0722*b
def mix(h,o,t): return '#%02X%02X%02X'%tuple(round(x+(y-x)*t) for x,y in zip(_rgb(h),_rgb(o)))
def dk(h,t=.16): return mix(h,'#000000',t) if lum(h)>.07 else mix(h,'#FFFFFF',t*.55)
def lt(h,t=.16): return mix(h,'#FFFFFF',t)
def ink(h): return '#1C1A19' if lum(h)>.42 else '#FFFFFF'
def side(x,y,w,L,c,kind='knit',label='',fs=33,font='Fa',hook='#8D8A86'):
    """One garment on a hanger, seen edge-on: a sleeve hanging over a body. x,y = top middle of the neck."""
    d,l,e=dk(c),lt(c,.13),dk(c,.30); a=w/2; o=[]
    o.append(f'<path d="M{x} {y+2}V{y-18}Q{x} {y-25} {x+7} {y-29}A13.5 13.5 0 1 0 {x-13} {y-41}" fill="none" stroke="{hook}" stroke-width="5" stroke-linecap="round"/>')
    hem={'knit':0,'coat':10,'dress':26,'shirt':-4}[kind]; b=a+hem
    o.append(f'<path d="M{x-11} {y}Q{x-a*.95:.0f} {y+16} {x-a:.0f} {y+74}L{x-b:.0f} {y+L-14}Q{x-b*.5:.0f} {y+L+8} {x} {y+L-4}T{x+b:.0f} {y+L-12}L{x+a:.0f} {y+74}Q{x+a*.95:.0f} {y+16} {x+11} {y}Z" fill="{dk(c,.09)}"/>')
    sl={'knit':.93,'coat':.70,'dress':.30,'shirt':.90}[kind]*L; s=a*.80
    if kind=='dress': o.append(f'<path d="M{x-a*.98:.0f} {y+L*.31:.0f}H{x+a*.98:.0f}" stroke="{e}" stroke-opacity=".5" stroke-width="4"/>');o.append(f'<path d="M{x-a*.5:.0f} {y+L*.32:.0f}L{x-b*.6:.0f} {y+L-12}M{x+a*.42:.0f} {y+L*.32:.0f}L{x+b*.47:.0f} {y+L-20}M{x} {y+L*.36:.0f}V{y+L-10}" stroke="{e}" stroke-opacity=".45" stroke-width="3" fill="none"/>')
    o.append(f'<path d="M{x-9} {y+4}Q{x-s:.0f} {y+20} {x-s:.0f} {y+80}L{x-s*.90:.0f} {y+sl:.0f}H{x+s*.90:.0f}L{x+s:.0f} {y+80}Q{x+s:.0f} {y+20} {x+9} {y+4}Z" fill="{c}" stroke="{e}" stroke-opacity=".45" stroke-width="2.5"/>')
    o.append(f'<path d="M{x-s*.55:.0f} {y+34}Q{x-s*.78:.0f} {y+60} {x-s*.74:.0f} {y+sl*.86:.0f}" stroke="{l}" stroke-width="4" fill="none" stroke-linecap="round" stroke-opacity=".75"/>')
    if kind=='knit':
        o.append(f'<path d="M{x-s*.92:.0f} {y+sl-34:.0f}H{x+s*.92:.0f}L{x+s*.88:.0f} {y+sl:.0f}H{x-s*.88:.0f}Z" fill="{d}"/>'); n=7
        o.append('<path d="'+''.join(f'M{x-s*.8+i*s*1.6/(n-1):.0f} {y+sl-30:.0f}v26' for i in range(n))+f'" stroke="{e}" stroke-opacity=".5" stroke-width="2.4"/>')
    if kind=='shirt': o.append(f'<path d="M{x-s*.92:.0f} {y+sl-40:.0f}H{x+s*.92:.0f}" stroke="{e}" stroke-opacity=".6" stroke-width="3"/><circle cx="{x+s*.55:.0f}" cy="{y+sl-20:.0f}" r="4.5" fill="{e}"/>')
    if kind=='coat': o.append(f'<path d="M{x-s*.95:.0f} {y+sl-58:.0f}h{s*1.2:.0f}" stroke="{e}" stroke-opacity=".7" stroke-width="5"/><circle cx="{x-s*.2:.0f}" cy="{y+sl-58:.0f}" r="7" fill="{e}"/>')
    if label:
        ty=y+92; o.append(f'<text transform="translate({x-fs*.34:.0f} {ty}) rotate(90)" font-family="{font}" font-size="{fs}" font-weight="600" fill="{ink(c)}">{label}</text>')
    return ''.join(o)
def fold(x,y,w,h,c,label='',fs=32,font='Fa',flip=0):
    """A folded knit in a stack: a rounded fold at the front edge."""
    d,l=dk(c,.13),lt(c,.13); r=h/2-3; mx=(lambda v:2*x+w-v) if flip else (lambda v:v); sw=0 if flip else 1; q=mx(x)
    o=f'<path d="M{mx(x+r):.0f} {y+3}H{mx(x+w-6):.0f}V{y+h-3}H{mx(x+r):.0f}A{r:.0f} {r:.0f} 0 0 {sw} {mx(x+r):.0f} {y+3}Z" fill="{c}"/><path d="M{mx(x+r):.0f} {y+h/2:.0f}H{mx(x+w-6):.0f}" stroke="{d}" stroke-width="4"/><path d="M{mx(x+r):.0f} {y+h-5}H{mx(x+w-6):.0f}" stroke="{d}" stroke-width="5"/>'
    t=x+r+20 if not flip else x+30
    return o+(f'<rect x="{t-10:.0f}" y="{y+h/2-24:.0f}" width="{len(label)*fs*.56+22:.0f}" height="48" fill="{c}"/><text x="{t:.0f}" y="{y+h/2+fs*.35:.0f}" font-family="{font}" font-size="{fs}" font-weight="600" fill="{ink(c)}">{label}</text>' if label else '')

# ---- flat garments, drawn on a 300-wide grid and placed with g()
def g(inner,x,y,s=1,r=0): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{inner}</g>'
def P(d,f,**k): return f'<path d="{d}" fill="{f}"'+''.join(f' {a.replace("_","-")}="{v}"' for a,v in k.items())+'/>'
def ln(d,c,w=3,o=.55): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-opacity="{o}" stroke-linecap="round" stroke-linejoin="round"/>'
def knit(c,rib=1):
    d,e=dk(c,.12),dk(c,.34)
    o=P('M112 18Q150 44 188 18L236 40Q262 54 270 92L298 262L250 272L228 150L232 318Q150 332 68 318L72 150L50 272L2 262L30 92Q38 54 64 40Z',c)
    o+=ln('M72 150L78 104M228 150L222 104',e)+P('M112 18Q150 44 188 18L194 30Q150 62 106 30Z',d)
    if rib: o+=P('M68 292L232 292L232 318Q150 332 68 318Z',d)+P('M5 240L52 249L50 272L2 262Z',d)+P('M295 240L248 249L250 272L298 262Z',d)+ln(''.join(f'M{80+i*15.5:.0f} 296v24' for i in range(10)),e,2,.4)
    return o
def tee(c):
    e=dk(c,.34); return P('M108 18Q150 48 192 18L238 38L286 108L240 134L226 116L230 306Q150 314 70 306L74 116L60 134L14 108L62 38Z',c)+ln('M108 18Q150 48 192 18M102 24Q150 62 198 24',e)+ln('M74 116L78 84M226 116L222 84',e)
def shirt(c,open_=0,inner=None):
    d,e=dk(c,.10),dk(c,.36); o=''
    if inner: o+=P('M112 30H188V312H112Z',inner)
    if open_: o+=P('M106 20L64 40Q38 54 30 92L4 264L52 274L74 150L66 322L122 326L128 90Z',c)+P('M194 20L236 40Q262 54 270 92L296 264L248 274L226 150L234 322L178 326L172 90Z',c)+P('M106 20L128 92L96 74Z',d)+P('M194 20L172 92L204 74Z',d)+ln('M128 90L122 326M172 90L178 326M74 150L79 106M226 150L221 106',e)+ln('M84 122h30v40h-30zM186 122h30v40h-30z',e)
    else: o+=P('M112 16L64 40Q38 54 30 92L4 264L52 274L74 150L70 318Q150 328 230 318L226 150L248 274L296 264L270 92Q262 54 236 40L188 16L150 40Z',c)+P('M112 16L150 42L122 66L98 28Z',d)+P('M188 16L150 42L178 66L202 28Z',d)+ln('M150 42V322M74 150L79 106M226 150L221 106',e)+''.join(f'<circle cx="150" cy="{y}" r="4" fill="{e}"/>' for y in (92,140,188,236,284))
    return o
def blazer(c,inner):
    d,e=dk(c,.16),dk(c,.40); o=P('M116 24H184L176 190H124Z',inner)
    o+=P('M110 16L62 38Q34 52 28 92L6 286L56 294L74 160L66 334L150 342V206L112 104Z',c)+P('M190 16L238 38Q266 52 272 92L294 286L244 294L226 160L234 334L150 342V206L188 104Z',c)
    o+=P('M110 16L88 92L108 98L98 112L150 206L124 90Z',d)+P('M190 16L212 92L192 98L202 112L150 206L176 90Z',d)+ln('M150 206V342M74 160L80 110M226 160L220 110M84 252h42M174 252h42',e)+f'<circle cx="150" cy="226" r="6" fill="{e}"/>'
    return o
def coat(c,inner=None):
    d,e=dk(c,.16),dk(c,.40); o=P('M116 24H184L176 220H124Z',inner or d)
    o+=P('M108 14L58 38Q32 54 26 96L2 318L56 326L74 170L52 470L150 478V210L112 104Z',c)+P('M192 14L242 38Q268 54 274 96L298 318L244 326L226 170L248 470L150 478V210L188 104Z',c)
    o+=P('M108 14L78 96L106 104L92 120L150 210L124 92Z',d)+P('M192 14L222 96L194 104L208 120L150 210L176 92Z',d)+ln('M150 210V478M74 170L80 114M226 170L220 114M78 300l44 -8v52M222 300l-44 -8v52',e)+''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="{e}"/>' for x in (128,172) for y in (236,286))
    return o
def trousers(c,denim=0):
    d,e=dk(c,.12),dk(c,.38); o=P('M84 10H216L238 400H168L152 128H148L132 400H62Z',c)+P('M84 10H216L218 34H82Z',d)+ln('M150 34V128M106 60L98 398M194 60L202 398',e)
    if denim: o+=ln('M84 36Q90 78 122 82M216 36Q210 78 178 82',e)+ln('M66 380H134M166 380H234',lt(c,.5),3,.8)
    return o
def skirt(c):
    e=dk(c,.36); return P('M92 10H208L250 330Q150 350 50 330Z',c)+P('M92 10H208L211 32H89Z',dk(c,.14))+ln('M120 32L104 336M150 32V340M180 32L196 336',e,3,.4)
def dress(c,kind='slip'):
    d,e=dk(c,.12),dk(c,.36)
    if kind=='slip': return ln('M112 6L118 66M188 6L182 66',c,7,1)+P('M106 64Q128 84 150 70Q172 84 194 64L204 158Q206 190 218 230L252 460Q150 486 48 460L82 230Q94 190 96 158Z',c)+P('M106 64Q128 84 150 70Q172 84 194 64L196 92Q172 106 150 94Q128 106 104 92Z',d)+ln('M112 200Q104 330 88 458M150 210V470M190 200Q198 330 214 458',e,3,.4)
    return P('M112 14Q150 46 188 14L222 30Q246 44 250 76L258 132L214 140L206 122Q202 160 206 178L262 458Q150 484 38 458L94 178Q98 160 94 122L86 140L42 132L50 76Q54 44 78 30Z',c)+P('M92 176H208L210 196H90Z',d)+ln('M112 14Q150 46 188 14M94 122L98 86M206 122L202 86',e)+ln('M112 200L88 460M150 200V472M188 200L212 460',e,3,.4)
def scarf(c):
    d,e=dk(c,.13),dk(c,.36); return P('M40 26Q150 -14 260 26Q286 44 266 72Q210 104 150 104Q90 104 34 72Q14 44 40 26Z',c)+P('M66 38Q150 10 234 38Q240 54 224 62Q150 82 76 62Q60 54 66 38Z',d)+P('M150 92L222 78L236 330L160 338Z',c)+ln('M172 104L182 330M202 98L214 328',e,3,.4)+ln(''.join(f'M{164+i*9} 338v20' for i in range(9)),c,5,1)
def bag(c):
    d,e=dk(c,.16),dk(c,.40); return f'<path d="M84 104Q84 8 150 8T216 104" fill="none" stroke="{d}" stroke-width="13"/>'+P('M44 92H256Q270 92 272 108L288 250Q288 270 268 270H32Q12 270 12 250L28 108Q30 92 44 92Z',c)+P('M28 108Q30 92 44 92H256Q270 92 272 108L276 150Q150 190 24 150Z',d)+f'<rect x="138" y="156" width="24" height="30" rx="4" fill="{e}"/>'
def clutch(c):
    d,e=dk(c,.12),dk(c,.36); return P('M14 40H286V190H14Z',c)+P('M14 40H286L150 136Z',d)+f'<circle cx="150" cy="130" r="9" fill="{e}"/>'
def shoe(c,k='loafer'):
    d,e=dk(c,.18),dk(c,.45)
    one={'loafer':P('M10 92Q14 40 60 34L120 30Q132 60 190 72Q240 82 246 112L246 124H10Z',c)+P('M8 118H248V134H8Z',e)+P('M96 34L128 44Q142 62 164 68L140 88Q104 76 92 60Z',d),
     'boot':P('M22 0H112V74Q180 84 226 110Q246 124 246 146V152H16Z',c)+P('M12 148H248V166H12Z',e)+ln('M22 24H112M66 0V60',d,6,.9),
     'sneaker':P('M12 104Q8 44 40 34L64 46L104 30Q138 66 196 78Q240 88 244 116V122H12Z',c)+P('M8 116H248Q250 142 236 142H18Q6 142 8 116Z','#F7F6F3' if lum(c)<.8 else d)+ln('M104 44L86 66M122 56L104 78M140 66L124 88',e,5,.8),
     'heel':P('M8 34Q30 10 58 26Q104 96 176 108Q230 112 250 130Q250 140 232 140H170Q92 132 52 72L36 142H22L24 70Q12 56 8 34Z',c)+ln('M58 26Q104 96 176 108',e,4),
     'sandal':P('M10 122H236Q250 124 248 138H10Z',e)+P('M30 122Q34 84 52 78L70 82Q58 96 58 122ZM150 122Q160 86 196 82L214 100Q190 104 184 122Z',c)+ln('M34 60Q60 44 84 60L72 84',c,11,1)}[k]
    return one
def beanie(c):
    d,e=dk(c,.13),dk(c,.36); return P('M40 170Q36 20 150 14Q264 20 260 170Z',c)+f'<rect x="26" y="156" width="248" height="62" rx="16" fill="{d}"/>'+ln(''.join(f'M{48+i*23} 164v46' for i in range(10)),e,3,.45)+ln('M96 150Q92 70 130 26M204 150Q208 70 170 26M150 150V22',e,3,.35)
def earrings(c):
    d=dk(c,.2); return ''.join(f'<circle cx="{x}" cy="40" r="9" fill="{d}"/><circle cx="{x}" cy="92" r="38" fill="none" stroke="{c}" stroke-width="15"/>' for x in (60,176))
