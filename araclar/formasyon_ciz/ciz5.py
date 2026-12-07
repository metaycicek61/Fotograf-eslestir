from PIL import Image, ImageDraw
G=(38,166,154);R=(239,83,80)
def render(ohlc,ad):
    n=len(ohlc);sp=13;bw=11;mx=20;W=mx*2+sp*n;H=605;pad=30
    lo=min(c[2] for c in ohlc);hi=max(c[1] for c in ohlc)
    Y=lambda v:pad+(hi-v)/(hi-lo)*(H-2*pad)
    im=Image.new('RGB',(W,H),'white');d=ImageDraw.Draw(im)
    for i,(o,h,l,c) in enumerate(ohlc):
        x=mx+i*sp+sp//2;col=G if c>=o else R
        d.line([(x,Y(h)),(x,Y(l))],fill=col,width=2)
        t,b=Y(max(o,c)),Y(min(o,c))
        if b-t<3:b=t+3
        d.rectangle([x-bw//2,t,x+bw//2-1,b],fill=col)
    im.save(ad);print(ad,n,'mum')
def seq(closes,special={},wick=0.35):
    out=[];o=closes[0]+0.3
    for i,c in enumerate(closes):
        w=max(0.15,abs(c-o)*wick);h=max(o,c)+w;l=min(o,c)-w
        if i in special:h=max(o,c)+special[i][0];l=min(o,c)-special[i][1]
        out.append((o,h,l,c));o=c
    return out
def yol(pv,ad,g=0.12):
    c=[pv[0]];idx=[0]
    for (a,b),n in zip(zip(pv,pv[1:]),ad):
        for k in range(1,n+1):
            v=a+(b-a)*k/n
            if k<n:v+=g*(1 if k%2 else -1)
            c.append(round(v,2))
        idx.append(len(c)-1)
    return c,idx
def tepe(idx,pv,boy=0.8):
    return {i:(boy,0.1) for j,i in enumerate(idx[1:-1],1) if pv[j]>pv[j-1] and pv[j]>pv[j+1]}
F={
 # LO
 'LO_dusen_takoz_donus':([30,26.5,28.2,25.0,26.4,24.0,25.1,23.3,24.2,22.9,25.0],[5,3,4,3,4,3,3,3,2,2],False),
 'LO_boga_bayragi':([20,20.6,27.6,26.4,27.1,25.6,26.3,25.0,27.8],[4,6,3,3,4,3,5,4],False),
 'LO_BOS_devam':([20,23,21.6,24.6,23.0,26.0,24.4,27.0],[5,4,5,4,5,4,5],False),
 'LO_CHoCH_donus':([30,26.8,28.2,25.0,26.6,23.4,25.0,24.0,26.2],[5,3,5,3,5,4,3,4],False),
 # SH (düşüş bacakları az mumla / hızlı, tepelerde üst fitil)
 'SH_yukselen_takoz_donus':([20,24,23,25.6,24.8,26.6,26,27.2,26.8,27.6,24.8,24.0],[5,2,4,2,4,2,4,2,3,3,1],True),
 'SH_ayi_bayragi':([30,29.5,22.5,23.7,23.1,24.4,23.8,25.0,22.0],[6,4,4,3,4,3,4,4],True),
 'SH_BOS_devam':([29,30,27,28.4,25.4,27,24,25.6,22.3],[4,3,5,3,5,3,5,4],True),
 'SH_CHoCH_donus':([20,23.4,22.2,25.4,24.0,27.0,25.6,26.6,24.6],[6,2,6,2,6,3,4,3],True),
}
for a,(pv,ad,sh) in F.items():
    c,i=yol(pv,ad);render(seq(c,tepe(i,pv) if sh else {}),a+'.png')
