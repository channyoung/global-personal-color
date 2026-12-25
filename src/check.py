import seasons_a as a, seasons_b as b, math, re, sys
S={**a.S,**b.S}; ORDER=['light-spring','true-spring','bright-spring','light-summer','true-summer','soft-summer','soft-autumn','true-autumn','deep-autumn','deep-winter','true-winter','bright-winter']
def lch(h):
    r,g,bl=[int(h[i:i+2],16)/255 for i in (0,2,4)]; f=lambda c:c/12.92 if c<=.04045 else((c+.055)/1.055)**2.4; r,g,bl=map(f,(r,g,bl))
    X=(.4124*r+.3576*g+.1805*bl)/.95047; Y=.2126*r+.7152*g+.0722*bl; Z=(.0193*r+.1192*g+.9505*bl)/1.08883; k=lambda t:t**(1/3) if t>.008856 else 7.787*t+16/116; x,y,z=map(k,(X,Y,Z)); L,A,B=116*y-16,500*(x-y),200*(y-z); return L,math.hypot(A,B),math.degrees(math.atan2(B,A))%360,A,B
if __name__=='__main__':
    assert set(S)==set(ORDER)
    print(f"{'season':14} light chroma  warmth(b*) of the ten colors + neutrals")
    for k in ORDER:
        s=S[k]; hx=[c.split('#')[1] for c in s['colors']]; v=[lch(h) for h in hx]; n=[lch(c.split('#')[1]) for c in s['neutrals']]
        print(f"{k:14} {sum(x[0] for x in v)/10:5.0f} {sum(x[1] for x in v)/10:5.0f}  {sum(x[4] for x in v)/10:6.0f}  neutrals b* {sum(x[4] for x in n)/5:5.1f}")
        names=[c.split('#')[0] for c in s['neutrals']+s['colors']+s['accents']]; assert len(set(names))==len(names),(k,names)
        assert len(s['colors'])==10 and len(s['neutrals'])==5 and len(s['swaps'])==4 and len(s['outfits'])==4 and len(s['faq'])==3
        pal={c for c in s['neutrals']+s['colors']+s['accents']}
        for t,cs,_ in s['outfits']:
            for c in cs: assert c in pal,(k,t,c)
        for x,y,_ in s['swaps']: assert y in pal,(k,y)
        txt=' '.join([*s['intro'],*s['signs'],s['why'],s['makeup'],s['hair'],s['metals'],s['shop'],*[o[2] for o in s['outfits']],*[c[1] for c in s['confuse']],*[x[2] for x in s['swaps']],*[q+' '+z for q,z in s['faq']]]); s['words']=len(txt.split()); print('   words',s['words'], 'dash' if '—' in txt else '')
        for c in s['confuse']: assert c[0] in S
    # repeated sentences across pages
    seen={}
    for k in ORDER:
        s=S[k]
        for f in [*s['intro'],*s['signs'],s['why'],s['makeup'],s['hair'],s['metals'],s['shop'],*[o[2] for o in s['outfits']],*[x[2] for x in s['swaps']],*[z for q,z in s['faq']]]:
            for q in re.split(r'(?<=[.?!])\s',f):
                if len(q.split())>4 and q in seen and seen[q]!=k: print('REPEATED',seen[q],k,q)
                seen[q]=k
