exec(open('ciz.py').read().split('# 1) LO')[0])
F={}
# SH likidite süpürmesi (eğitim kaynağı: likidite tepesi → süpürme → CHoCH/BOS → FVG geri çekilme → giriş)
F['SH_likidite_supurmesi']=([24,24.8,24.3,25.6,26.4,25.9,27.2,28,27.5,28.8,   # çıkan kanal
   29.6,28.7,29.5,28.6,29.6,28.8,29.4,                                       # eşit tepeler (likidite ~30)
   28.6,                                                                     # süpürme: yukarı fitil, kırmızı kapanış (ters çekiç)
   27.2,25.6,24.2,                                                           # sert düşüş / CHoCH
   25.0,25.7,                                                                # FVG'ye geri çekilme
   24.8,23.9], {17:(3.4,0.25)})                                              # dönüş + 2 (kesim)
# LO QM: L → H → LL (baş, süpürme) → HH (kırılım) → QML (sol omuz) retest → dönüş +2
F['LO_QM']=([30,29,28.2,27.1,26.2,25.4,      # düşüş
   24.6,                                     # L (sol omuz dibi)
   25.6,26.7,27.6,                           # H
   26.5,25.2,23.9,22.8,                      # LL'ye iniş
   22.9,                                     # baş: çekiç
   24.4,26.0,27.4,28.6,                      # HH (H'yi gövdeyle kırar)
   27.6,26.5,25.4,                           # QML'ye (L seviyesi) geri dönüş
   26.3,27.2], {14:(0.3,2.2)})               # dönüş + 2
# SH QM: H → L → HH (baş, süpürme) → LL (kırılım) → QML (sol omuz) retest → dönüş +2
F['SH_QM']=([22,23,23.8,24.9,25.8,26.6,
   27.4,
   26.4,25.3,24.4,
   25.5,26.8,28.1,29.2,
   29.1,
   27.6,26.0,24.6,23.4,
   24.4,25.5,26.6,
   25.7,24.8], {14:(2.2,0.3)})
# LO BOS + Order Block retest: yükselen yapı → son düşüş mumu (OB) → güçlü kırılım (BOS) → OB'ye dönüş → dönüş +2
F['LO_BOS_OB']=([22,22.9,22.4,23.6,24.4,23.8,24.9,25.6,25.0,    # yükselen yapı (HL'ler)
   26.0,25.3,24.6,                                                # geri çekilme, son kırmızı mum = OB
   25.9,27.4,28.9,29.8,                                           # güçlü yükseliş, önceki tepeyi kırar (BOS)
   29.0,27.9,26.8,25.6,                                           # OB'ye dönüş
   26.6,27.5], {})
# SH BOS + Order Block retest
F['SH_BOS_OB']=([30,29.1,29.6,28.4,27.6,28.2,27.1,26.4,27.0,
   26.0,26.7,27.4,
   26.1,24.6,23.1,22.2,
   23.0,24.1,25.2,26.4,
   25.4,24.5], {})
for ad,(c,sp) in F.items(): render(seq(c,special=sp),ad+'.png')
