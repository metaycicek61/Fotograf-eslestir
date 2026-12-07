exec(open('ciz.py').read().split('# 1) LO')[0])
def yol(pv,ad,g=0.22):
    c=[pv[0]];idx=[0]
    for (a,b),n in zip(zip(pv,pv[1:]),ad):
        for k in range(1,n+1):
            v=a+(b-a)*k/n
            if k<n: v+=g*(1 if k%2 else -1)
            c.append(round(v,2))
        idx.append(len(c)-1)
    return c,idx
def tepe_fitil(c,idx,pv,boy=1.1):
    # SH'ye özgü: tepe pivotlarında uzun üst fitil (dağıtım/ret)
    sp={}
    for j,i in enumerate(idx[1:-1],1):
        if pv[j]>pv[j-1] and pv[j]>pv[j+1]: sp[i]=(boy,0.2)
    return sp
F={}
# --- LO ---
# 1) Yükseliş → aşağı zigzag düzeltme → dip yenilenemez (HL) → CHoCH yukarı → devam
pv=[20,27,24.6,25.8,23.6,24.9,24.1,25.6,26.2];ad=[7,3,2,3,2,2,2,1]
c,i=yol(pv,ad);F['LO_zigzag_duzeltme_devam']=(c,{})
# 2) Düşüş sonrası düşen kama (düşüş bacakları kısalır, çizgiler daralır) → yukarı kırılım
pv=[31,27.5,28.9,26.2,27.4,25.4,26.3,24.9,25.6,27.0];ad=[4,3,3,3,2,2,2,2,2]
c,i=yol(pv,ad);F['LO_dusen_kama_donus']=(c,{})
# 3) Yükseliş içinde düşen kama düzeltmesi → yükselişe devam
pv=[20,26,24.2,25.3,23.6,24.6,23.3,24.0,25.6];ad=[6,3,2,3,2,2,2,2]
c,i=yol(pv,ad);F['LO_dusen_kama_devam']=(c,{})
# 4) Boğa bayrağı: sert direk → hafif aşağı paralel zigzag → yukarı kırılım
pv=[20,27,25.8,26.6,25.4,26.2,25.1,26.0,27.6];ad=[5,2,2,2,2,2,2,2]
c,i=yol(pv,ad);F['LO_boga_bayragi']=(c,{})
# --- SH (SH'ye özgü: düşüş bacakları daha hızlı/az mumlu, tepelerde uzun üst fitil) ---
# 5) Sert düşüş → yukarı zigzag düzeltme (yavaş) → tepe yenilenemez (LH, uzun fitil) → CHoCH aşağı → devam
pv=[28,21,23.6,22.6,24.8,23.6,24.2,22.4,21.6];ad=[4,3,2,3,2,2,1,1]
c,i=yol(pv,ad);F['SH_zigzag_duzeltme_devam']=(c,tepe_fitil(c,i,pv))
# 6) Yükseliş sonrası yükselen kama (yükseliş bacakları kısalır, alt çizgi daha dik) → sert aşağı kırılım
pv=[19,23,22,24.6,23.8,25.6,25.0,26.2,25.7,26.6,23.4];ad=[4,2,3,2,2,2,2,1,2,2]
c,i=yol(pv,ad);F['SH_yukselen_kama_donus']=(c,tepe_fitil(c,i,pv))
# 7) Düşüş içinde yükselen kama düzeltmesi → düşüşe devam
pv=[29,22,23.4,22.9,24.4,24.0,25.0,24.7,25.4,22.2];ad=[4,3,1,3,1,2,1,1,2]
c,i=yol(pv,ad);F['SH_yukselen_kama_devam']=(c,tepe_fitil(c,i,pv))
# 8) Ayı bayrağı: hızlı direk aşağı → hafif yukarı paralel zigzag → aşağı kırılım
pv=[28,21,22.4,21.7,23.0,22.3,23.5,22.9,21.0];ad=[3,2,2,2,2,2,1,2]
c,i=yol(pv,ad);F['SH_ayi_bayragi']=(c,tepe_fitil(c,i,pv))
for a,(c,sp) in F.items(): render(seq(c,special=sp),a+'.png')
