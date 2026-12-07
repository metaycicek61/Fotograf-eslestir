exec(open('ciz.py').read().split('# 1) LO')[0])
def yol(pivotlar,adimlar,gurultu=0.25):
    c=[pivotlar[0]]
    for (a,b),n in zip(zip(pivotlar,pivotlar[1:]),adimlar):
        for k in range(1,n+1):
            v=a+(b-a)*k/n
            if k<n: v+=gurultu*(1 if k%2 else -1)
            c.append(round(v,2))
    return c
F={}
# SH Omuz-Baş-Omuz: sol omuz → boyun → baş → boyun → sağ omuz → boyun kırılımı → geri test → düşüş +2
F['SH_OBO']=(yol([22,26,24,28.5,24,26,22.6,24,22.8],[4,3,4,4,3,3,2,2]),{})
# LO Ters Omuz-Baş-Omuz
F['LO_ters_OBO']=(yol([28,24,26,21.5,26,24,27.4,26,27.2],[4,3,4,4,3,3,2,2]),{})
# LO Kelebek (harmonik, boğa): X → A → B(%78,6 XA) → C → D (XA'nın %127 uzantısı, X'in altında) → dönüş +2
X,A=22,28;B=A-0.786*(A-X);C=B+0.7*(A-B);D=A-1.27*(A-X)
F['LO_kelebek']=(yol([X,A,B,C,D,D+1.6],[5,4,3,6,2],0.2),{})
# SH Kelebek (harmonik, ayı)
X,A=28,22;B=A+0.786*(X-A);C=B-0.7*(B-A);D=A+1.27*(X-A)
F['SH_kelebek']=(yol([X,A,B,C,D,D-1.6],[5,4,3,6,2],0.2),{})
for ad,(c,sp) in F.items(): render(seq(c,special=sp),ad+'.png')
