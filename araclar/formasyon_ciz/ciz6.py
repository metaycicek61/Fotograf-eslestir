import random
exec(open('ciz5.py').read().split('F={')[0])
def yol_d(pv,ad,seed,g=0.2):
    rnd=random.Random(seed);c=[pv[0]];idx=[0]
    for (a,b),n in zip(zip(pv,pv[1:]),ad):
        for k in range(1,n+1):
            v=a+(b-a)*k/n
            if k<n:v+=rnd.uniform(-g,g)
            c.append(round(v,2))
        idx.append(len(c)-1)
    return c,idx,rnd
def seq_d(closes,rnd,special={}):
    out=[];o=closes[0]+0.3
    for i,c in enumerate(closes):
        b=abs(c-o);h=max(o,c)+max(0.1,b*rnd.uniform(0.1,0.7));l=min(o,c)-max(0.1,b*rnd.uniform(0.1,0.7))
        if i in special:h=max(o,c)+special[i][0];l=min(o,c)-special[i][1]
        out.append((o,h,l,c));o=c
    return out
# LO BOS devam: düzensiz dalgalar (farklı boy ve süre), son tepe gövdeyle kırılır, +2
pv=[20,22.4,21.5,24.8,22.9,25.6,24.8,26.6];ad=[5,3,6,4,6,4,4]
c,i,r=yol_d(pv,ad,7);render(seq_d(c,r),'LO_BOS_devam.png')
# SH BOS devam: düzensiz, düşüşler hızlı, son dip gövdeyle kırılır, +2
pv=[29.5,30.2,27.4,28.9,25.9,26.8,24.4,25.9,22.6];ad=[3,3,6,3,4,2,7,4]
c,i,r=yol_d(pv,ad,11);sp=tepe(i,pv);render(seq_d(c,r,sp),'SH_BOS_devam.png')
