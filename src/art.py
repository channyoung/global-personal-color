# Drape art: layered fabric around a neckline, the way colors are tested in person. Drawn from the palette, no photos, no faces.
import math
def hexes(l): return ['#'+c.split('#')[1] for c in l]
def lum(h):
    r,g,b=[int(h[i:i+2],16)/255 for i in (1,3,5)]; return .2126*r+.7152*g+.0722*b
def ink(h): return '#2B2420' if lum(h)>.52 else '#FFFFFF'
def mix(h,o,t):
    a=[int(h[i:i+2],16) for i in (1,3,5)]; b=[int(o[i:i+2],16) for i in (1,3,5)]; return '#%02X%02X%02X'%tuple(round(x+(y-x)*t) for x,y in zip(a,b))
def drape(cols,w=1000,h=900,bg='#F3EFE6',uid='d',label=''):
    """cols: outer to inner. U-shaped bands hanging from the two shoulders."""
    n=len(cols); cx=w/2; o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}" preserveAspectRatio="xMidYMin slice">',f'<defs><linearGradient id="{uid}s" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".20"/><stop offset=".22" stop-color="#fff" stop-opacity=".10"/><stop offset=".5" stop-color="#000" stop-opacity=".07"/><stop offset=".78" stop-color="#fff" stop-opacity=".12"/><stop offset="1" stop-color="#000" stop-opacity=".20"/></linearGradient></defs>',f'<rect width="{w}" height="{h}" fill="{cols[0]}"/>']
    R0,R1=w*.80,w*.155; V0,V1=h*1.18,h*.20
    def u(rx,ry,dx,sk): # an open U: starts above the frame, hangs to depth ry, slightly off-center
        x0,x1,xm=cx-rx+dx,cx+rx+dx,cx+dx+sk
        return f'M{x0:.0f} -20C{x0+rx*.06:.0f} {ry*.62:.0f} {xm-rx*.56:.0f} {ry:.0f} {xm:.0f} {ry:.0f}C{xm+rx*.56:.0f} {ry:.0f} {x1-rx*.06:.0f} {ry*.62:.0f} {x1:.0f} -20Z'
    for i,c in enumerate(cols[1:]+[bg]):
        t=(i+1)/n; e=t**.92; rx=R0+(R1-R0)*e; ry=V0+(V1-V0)*e; dx=math.sin(i*2.1)*w*.012; sk=math.cos(i*1.7)*w*.018; p=u(rx,ry,dx,sk); last=i==n-1
        o.append(f'<path d="{u(rx+w*.012,ry+h*.016,dx,sk)}" fill="#000" fill-opacity=".13"/>'); o.append(f'<path d="{p}" fill="{c}"/>')
        if not last:
            o.append(f'<path d="{p}" fill="url(#{uid}s)"/>')
            for k,(a,b) in enumerate(((.93,.955),(.965,.985))): o.append(f'<path d="{u(rx*a,ry*b,dx,sk*(1.6 if k else .4))[:-1]}" fill="none" stroke="{mix(c,"#000000",.22) if k else mix(c,"#FFFFFF",.35)}" stroke-opacity=".38" stroke-width="{w*.0022:.1f}"/>')
    o.append('</svg>'); return ''.join(o)
