import json,numpy as np
from PIL import Image,ImageDraw,ImageFont
def zigzag(M,a,b,oran=.25,enaz=3):
    m0=[(M[i]['o']+M[i]['c'])/2 for i in range(a-1,b)];xx=np.arange(len(m0));cf=np.polyfit(xx,m0,1);m=list(np.array(m0)-np.polyval(cf,xx));R=max(m)-min(m) or 1;th=oran*R
    piv=[0];yon=0;ek=0
    for i in range(1,len(m)):
        if yon>=0 and m[i]>=m[ek]: ek=i;yon=1 if yon==0 and m[i]>m[0] else yon
        if yon<=0 and m[i]<=m[ek]: ek=i;yon=-1 if yon==0 and m[i]<m[0] else yon
        if yon==1 and m[ek]-m[i]>=th: piv.append(ek);yon=-1;ek=i
        elif yon==-1 and m[i]-m[ek]>=th: piv.append(ek);yon=1;ek=i
    piv.append(len(m)-1);P=[piv[0]]
    for p in piv[1:]:
        if p-P[-1]>=enaz-1: P.append(p)
        else: P[-1]=p if len(P)>1 else P[-1]
    if len(P)<2:return [(a,b,'D')]
    return [(a+P[j],a+P[j+1],'Y' if m0[P[j+1]]>m0[P[j]] else 'I') for j in range(len(P)-1)]

K33={f['ad']:f for f in json.load(open('/home/claude/fotograf-eslestir/araclar/sayi_kutuphane/sayi_kutuphane_33.json'))['formasyonlar']}
Y=json.load(open('/tmp/yeni35/ham.json'))
TT={'Yatay':'D','Yükselen':'Y','İnen':'I'}
OVR={'LO · Boğa flaması':[(1,7,'D'),(7,13,'Y'),(14,17,'Y'),(17,28,'T')]}
DIS={'LO · Düşen takoz','SH · Alçalan üçgen','SH · Simetrik üçgen','LO · Yükselen üçgen','LO · Simetrik üçgen'}
LIB=[]
for o in Y:
    ad=o['ad']
    if ad=='SH · QM 11-03 21:17':
        k=K33['SH · QM 11-03 21:17 kısa'];b0=42;B=[(max(1,a-b0+1),min(len(k['mumlar']),b-b0+1),TT.get(t,'Y')) for a,b,t in o['bolum'] if min(len(k['mumlar']),b-b0+1)-max(1,a-b0+1)>=1]
        LIB.append(dict(ad=k['ad'],yon=k['yon'],mumlar=k['mumlar'],B0=B,kaynak='sayısal kısa (49)'));continue
    B=OVR.get(ad) or [(a,b,TT.get(t,t)) for a,b,t in (o['bolum'] or [])]
    LIB.append(dict(ad=ad,yon=o['yon'],mumlar=o['mumlar'],B0=B,kaynak=''))
KESIM=[]
for f in LIB:
    E=max(b for a,b,t in f['B0']) if f['B0'] else len(f['mumlar'])-2
    E=min(E,len(f['mumlar'])-2) if E>=len(f['mumlar'])-1 else E
    yeni=min(len(f['mumlar']),E+2)
    yon=1 if f['ad'].startswith('LO') else -1
    renk=lambda mm:all((m['c']-m['o'])*yon>0 for m in mm)
    if yeni<len(f['mumlar']) and not renk(f['mumlar'][yeni-2:yeni]) and renk(f['mumlar'][-2:]):
        n0=len(f['mumlar']);f['B0']=[(a,(n0-2 if b==E else b),t) for a,b,t in f['B0']];yeni=n0;KESIM.append((f['ad'],'kesilmedi, kanal uzatıldı'))
    if yeni<len(f['mumlar']):KESIM.append((f['ad'],len(f['mumlar']),yeni));f['mumlar']=f['mumlar'][:yeni]
    f['B0']=[(a,min(b,yeni-2),t) for a,b,t in f['B0'] if min(b,yeni-2)-a>=1]
def bosluk(f):
    n=len(f['mumlar']);son=n-2;B=sorted([(a,min(b,son),t) for a,b,t in f['B0'] if min(b,son)-a>=1]);out=[];cur=1
    for a,b,t in B:
        if a>cur:
            e=a if a-cur>=1 else a
            if e-cur>=1:out.append((cur,e,'Y' if (f['mumlar'][e-1]['o']+f['mumlar'][e-1]['c'])>(f['mumlar'][cur-1]['o']+f['mumlar'][cur-1]['c']) else 'I'))
        out.append((a,b,t));cur=max(cur,b)
    if son>cur:out.append((cur,son,'Y' if (f['mumlar'][son-1]['o']+f['mumlar'][son-1]['c'])>(f['mumlar'][cur-1]['o']+f['mumlar'][cur-1]['c']) else 'I'))
    return out
def bol(f):
    n=len(f['mumlar']);out=[]
    for a,b,t in bosluk(f):
        b=min(b,n-2)
        if b-a<1:continue
        out+= zigzag(f['mumlar'],a,b) if b-a+1>8 else [(a,b,t)]
    return out
def zarf(xs,ys,ust,duz):
    if duz or len(xs)<2:return 0.0,(max(ys) if ust else min(ys))
    best=None
    for p in range(len(xs)):
        for q in range(p+1,len(xs)):
            s=(ys[q]-ys[p])/(xs[q]-xs[p]);k=ys[p]-s*xs[p];L=s*xs+k
            if (ust and np.all(ys<=L+1e-9)) or ((not ust) and np.all(ys>=L-1e-9)):
                g=np.sum(np.abs(L-ys))
                if best is None or g<best[0]:best=(g,s,k)
    return best[1],best[2]
M_=14
def kanal(f):
    M=f['mumlar'];n=len(M);u=[None]*n;a=[None]*n;k=[None]*n;B=bol(f)
    for si,(s,e,tr) in enumerate(B):
        idx=list(range(s-1,e));xs=np.array(idx,float);top=np.array([M[i]['h'] for i in idx]);bot=np.array([M[i]['l'] for i in idx])
        su,ku=zarf(xs,top,True,tr=='D');sl,kl=zarf(xs,bot,False,tr=='D')
        for i in idx:
            if k[i] is None or si>k[i]:u[i]=su*i+ku+M_;a[i]=sl*i+kl-M_;k[i]=si
    U=[None]*n;A=[None]*n
    if f['ad'] in DIS:
        for s,e,tr in f['B0']:
            e=min(e,n-2)
            if e-s+1<=8:continue
            idx=list(range(s-1,e));xs=np.array(idx,float);su,ku=zarf(xs,np.array([M[i]['h'] for i in idx]),True,False);sl,kl=zarf(xs,np.array([M[i]['l'] for i in idx]),False,False)
            for i in idx:U[i]=su*i+ku+M_;A[i]=sl*i+kl-M_
    return B,u,a,k,U,A
F1=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",20);F2=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",15);F3=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",12)
RENK=[(124,58,237),(217,119,6),(37,99,235),(5,150,105),(219,39,119),(14,116,144),(202,138,4),(220,38,38),(79,70,229)]
def ciz(f,no,W=590,H=330):
    B,u,a,k,U,A=kanal(f);M=f['mumlar'];n=len(M);im=Image.new('RGB',(W,H),'white');d=ImageDraw.Draw(im,'RGBA')
    lo=min(min(x for x in a if x is not None),0);hi=max(max(x for x in u if x is not None),100)
    px=(W-16)/n;Yy=lambda v:H-24-(v-lo)/(hi-lo)*(H-80);X=lambda i:8+px*(i+.5)
    seg={}
    for i in range(n):
        if k[i] is not None:seg.setdefault(k[i],[]).append(i)
    for s,I in seg.items():
        c=RENK[s%len(RENK)];P=[(X(i),Yy(u[i])) for i in I]+[(X(i),Yy(a[i])) for i in reversed(I)]
        if len(I)==1:P=[(X(I[0])-px/2,Yy(u[I[0]])),(X(I[0])+px/2,Yy(u[I[0]])),(X(I[0])+px/2,Yy(a[I[0]])),(X(I[0])-px/2,Yy(a[I[0]]))]
        d.polygon(P,fill=c+(36,));d.line([(X(i),Yy(u[i])) for i in I],fill=c+(220,),width=2);d.line([(X(i),Yy(a[i])) for i in I],fill=c+(220,),width=2)
    P2=[i for i in range(n) if U[i] is not None]
    for arr in (U,A):
        pts=[(X(i),Yy(arr[i])) for i in P2]
        for j in range(0,len(pts)-1,2):d.line([pts[j],pts[j+1]],fill=(17,24,39,255),width=2)
    for i,m in enumerate(M):
        g=m['c']>=m['o'];col=(22,163,74) if g else (220,38,38);x=X(i);hw=max(1.2,px*.32)
        d.line([x,Yy(m['h']),x,Yy(m['l'])],fill=col,width=1 if n>50 else 2);yt,yb=Yy(max(m['o'],m['c'])),Yy(min(m['o'],m['c']));d.rectangle([x-hw,yt,x+hw,max(yb,yt+1)],fill=col)
    d.text((6,4),f"{no}. {f['ad']}  ({n} mum){'  • '+f['kaynak'] if f['kaynak'] else ''}",fill='#111827',font=F1)
    d.text((6,30)," ".join(f"{s}-{e}{'▲' if t=='Y' else '▼' if t=='I' else '■' if t=='D' else '◁'}" for s,e,t in B)[:95],fill='#4b5563',font=F3)
    return im
ims=[ciz(f,i+1) for i,f in enumerate(LIB)]
per=8
for s in range(0,len(ims),per):
    G=ims[s:s+per];rows=(len(G)+1)//2;sh=Image.new('RGB',(1200,rows*340+50),'#0b1220');dd=ImageDraw.Draw(sh)
    dd.text((12,12),"Yeni kütüphane kanalları (35) • V bölümler • fitile değen çizgi + ±%14 koridor • son 2 mum kanalsız • kesikli = düz dış kanal",fill='#e5e7eb',font=F2)
    for j,im in enumerate(G):sh.paste(im,(8+(j%2)*598,44+(j//2)*340))
    sh.save(f'/tmp/kut35_{s//per+1}.png')
json.dump([dict(ad=f['ad'],n=len(f['mumlar']),bol=bol(f)) for f in LIB],open('/tmp/kut35_bol.json','w'),ensure_ascii=False)
print(len(LIB));[print(k) for k in KESIM]
json.dump([dict(ad=f['ad'],yon=f['yon'],mumlar=f['mumlar'],B0=f['B0']) for f in LIB],open('/tmp/kut35_lib.json','w'),ensure_ascii=False)
# ---- s282 dışa aktarım: sayısal kütüphane biçimi
OUT=[]
for f in LIB:
    B,u,a,k,U,A=kanal(f);n=len(f['mumlar']);bant=[]
    for i in range(n):
        if k[i] is None: bant.append([200.0,-100.0,-1,.2]);continue
        uu,aa=u[i],a[i]
        if U[i] is not None:
            u2,a2=min(uu,U[i]),max(aa,A[i])
            if u2>a2: uu,aa=u2,a2
        bant.append([round(uu,2),round(aa,2),k[i],.2])
    OUT.append({"ad":f['ad'],"yon":f['yon'],"n":n,"mumlar":f['mumlar'],"kanal":{"sbBas":B[-1][0],"elle":1,"bant":bant}})
json.dump(OUT,open('/tmp/kut35_cikti.json','w'),ensure_ascii=False)
