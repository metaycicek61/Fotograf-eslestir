from PIL import Image, ImageDraw
G=(38,166,154);R=(239,83,80)
def render(ohlc,ad):
    n=len(ohlc);sp=22;bw=13;mx=30;W=mx*2+sp*n;H=420;pad=30
    lo=min(c[2] for c in ohlc);hi=max(c[1] for c in ohlc)
    Y=lambda v:pad+(hi-v)/(hi-lo)*(H-2*pad)
    im=Image.new('RGB',(W,H),'white');d=ImageDraw.Draw(im)
    for i,(o,h,l,c) in enumerate(ohlc):
        x=mx+i*sp+sp//2;col=G if c>=o else R
        d.line([(x,Y(h)),(x,Y(l))],fill=col,width=2)
        t,b=Y(max(o,c)),Y(min(o,c))
        if b-t<3:b=t+3
        d.rectangle([x-bw//2,t,x+bw//2,b],fill=col)
    im.save(ad);print(ad,n,'mum')
def seq(closes,wick=0.35,special={}):
    out=[];o=closes[0]+0.6
    for i,c in enumerate(closes):
        body=abs(c-o);w=max(0.4,body*wick)
        h=max(o,c)+w;l=min(o,c)-w
        if i in special:
            h=max(o,c)+special[i][0];l=min(o,c)-special[i][1]
        out.append((o,h,l,c));o=c
    return out
# 1) LO likidite süpürmesi: inen kanal -> eşit dipler -> süpürme çekici -> CHoCH -> OB geri çekilme -> dönüş +2
c=[30,29.2,29.8,28.4,27.6,28.2,26.8,26,26.6,25.2,   # inen kanal
   24.4,25.4,24.6,25.6,24.5,25.3,24.6,25.2,         # eşit dipler (likidite ~24)
   25.6,                                            # süpürme çekici (aşağı fitil)
   25.8,27.4,28.8,                                  # sert yükseliş / CHoCH
   28.0,27.3,                                       # OB'ye geri çekilme
   28.2,29.1]                                       # dönüş + 2 (kesim)
sp={18:(0.25,3.4)}
render(seq(c,special=sp),'LO_likidite_supurmesi.png')
# 2) LO kahve fincanı: sol kenar -> yuvarlak dip -> sağ kenar -> kulp -> kırılım +2
import math
cup=[30-6*math.sin(math.pi*i/20) for i in range(21)]
noise=[0,.4,-.3,.3,-.2,.3,-.3,.2,-.2,.2,0,-.2,.2,-.2,.3,-.2,.3,-.3,.2,-.3,0]
cup=[round(a+b,2) for a,b in zip(cup,noise)]
handle=[29.2,28.6,28.9,28.1,28.5]
breakout=[29.6,30.8,31.9]
render(seq(cup+handle+breakout),'LO_kahve_fincani.png')
