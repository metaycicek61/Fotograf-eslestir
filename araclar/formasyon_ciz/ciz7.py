exec(open('ciz6.py').read().split('# LO BOS devam')[0])
import os
def ciz(ad,pv,adim,seed,sh=False,g=0.12):
    c,i,r=yol_d(pv,adim,seed,g);sp=tepe(i,pv) if sh else {}
    render(seq_d(c,r,sp),'klasik/'+ad+'.png')
def ayna(pv):return [50-v for v in pv]
K={
 # LO (yükseliş) — kaynak tanımları NOTLAR'da
 'LO_kahve_fincani':([20,22.2,21.6,26.0,24.9,23.6,22.7,22.9,23.9,25.1,26.0,25.3,25.0,26.9],[2,2,3,3,3,3,2,3,3,3,2,2,2],1),
 'LO_ikili_dip':([28.4,27.0,27.6,22.0,25.3,22.2,23.4,22.9,26.2],[3,2,6,5,6,2,2,4],2),
 'LO_ters_OBO':([28.6,27.6,28.0,23.4,25.6,21.0,25.5,23.5,24.3,23.7,26.7],[2,2,4,4,5,5,3,2,2,3],3),
 'LO_yukselen_ucgen':([20.5,26.0,22.4,26.0,23.8,26.0,24.9,26.0,25.4,27.0],[5,4,4,4,4,3,3,2,3],4),
 'LO_simetrik_ucgen':([20.5,27.0,22.4,26.1,23.5,25.4,24.2,24.9,26.8],[5,5,4,4,3,3,2,4],5),
 'LO_boga_flamasi':([19.6,21.0,20.2,21.2,20.6,26.6,25.1,26.3,25.4,26.0,25.6,27.7],[3,3,3,3,4,2,2,2,2,2,3],6),
 'LO_boga_dikdortgen':([20.5,25.9,24.0,25.6,24.6,26.0,24.1,24.8,24.3,25.9,25.1,26.9],[4,3,3,2,3,3,2,2,3,2,3],7),
}
for ad,(pv,adim,seed) in K.items():
    ciz(ad,pv,adim,seed)
    sh='SH_'+{'LO_kahve_fincani':'ters_kahve_fincani','LO_ikili_dip':'ikili_tepe','LO_ters_OBO':'OBO','LO_yukselen_ucgen':'alcalan_ucgen',
              'LO_simetrik_ucgen':'simetrik_ucgen','LO_boga_flamasi':'ayi_flamasi','LO_boga_dikdortgen':'ayi_dikdortgen'}[ad]
    ciz(sh,ayna(pv),adim,seed+50,sh=True)
