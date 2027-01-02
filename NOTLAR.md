# Formasyon Okuyucu AI - Proje Notları

Site: metaycicek61.github.io/Fotograf-eslestir/Okuyucu.html (canlı dosya: Okuyucu.html; tek dosyalık HTML/JS, kamerayla mum formasyonu okuma)

## Uygulama özeti
- Kamera, ekrandaki yeşil "SON HAREKET" kutusunu okur.
- Kırmızı/yeşil renk maskesiyle mumları bulur, referans formasyonlarla karşılaştırır.
- Skor: %95 şekil + %5 AI (CLIP). AI şu an %97-98 sabit verdiği için neredeyse hiç ayırt etmiyor.

## Önemli ayarlar (kodda)
- TARGET_W=502, TARGET_H=277
- SCAN_LEFT=.49, SCAN_RIGHT=.93, SCAN_TOP=.025, SCAN_BOTTOM=.975
- SHAPE_WEIGHT=.95, AI_WEIGHT=.05

## Kararlar
- Kamera girdisi: Binance grafiğinin telefonla çekilmiş fotoğrafı. Sistemin başlangıcı bu.
- Referans görselleri bu biçime uygun olmalı: beyaz fon, başlık/çerçeve/ızgara yok, fitil mum renginde.
- Hazır formasyon görselleri (siyah fitilli, çerçeveli) Binance fotoğrafıyla uyuşmuyordu. Sorun kameradan değil, formasyon görsellerindendi.
- Formasyonlar `araclar/formasyon_betik.py` ile standartlaştırılır. Sonra sağdan N mum beyaza çevrilir (--cut N).
- Mum kalınlığı şimdilik değiştirilmiyor (Binance'e yaklaştırma ileride karar verilecek).

## Betik kullanımı
python3 formasyon_betik.py girdi.png cikti_klasoru --cut 6

Çıktılar: *_temiz.png, *_numarali.png, *_rapor.json (+ --cut ile *_sagN_beyaz.png)
Rapor: mum sayısı, yeşil/kırmızı, rengi belirsiz mumlar. Referansı siteye koymadan önce raporu kontrol et.
Betik, mumlar arasına en az 2 piksel boşluk bırakır (uygulama yan yana değen mumları tek sayıyor).

## Kütüphane
1. Liquidity Sweep + Bullish Reversal (26 mum)
2. Bullish Order Block Retest (32 mum)
3. Break of Structure - BOS (30 mum)
Sağdan kesilen mumlar: F1 son 5 (22-26, kalan 21), F2 son 8 (25-32, kalan 24), F3 son 5 (26-30, kalan 25). Dosyalar: formasyonlar/kesilmis/

## Yapılacaklar
- [x] Sağdan kesilecek mum sayıları belirlendi, kesilmiş dosyalar hazır
- [ ] Kesilmiş referansları siteye ekle (eski referansları sil)
- [x] Koda iki düzeltme yapıldı (Okuyucu.html): candleFromBody (fitil uzatma, boşluk toleransı), imageToCanvas kenar temizliği. Kamerayla test bekliyor.
- [x] Mum sayısı uyuşmazlığı düzeltildi: kamera referanstan az mum görürse referansın son k mumuyla da karşılaştırılır (bestShapeMatch / referenceTail).
- [x] Sahte kutular: gövde yüksekliği tuvalin %55'inden büyükse elenir; kenara değen ve %35'ten uzun gövdeler elenir.
- [x] Canlı kullanıcı ipuçları eklendi (#hint): mum okunamıyor / az mum / çok mum / taşıyor / iyi görüntü; tarama sonrası güçlü-orta-zayıf eşleşme ve yakın skor uyarısı.
- [ ] AI skorunu düzelt (ölçekle ya da kapat)
- [x] Tarama alanı oranı düzeltildi: kutu artık referansla aynı oranda (önce sabit SCAN_LEFT .25, RIGHT .97, TOP .20, BOTTOM .795; artık otomatik, aşağıya bak), mumlar gerilmiyor. Yakalama 2x çözünürlükte.
- [ ] Tek kare yerine birkaç kareye bakıp tutarlı sonuç alma
- [ ] Düşük skorda "eşleşme yok" eşiği
- [ ] Test: referansı ekranda açıp kendi kendine taratma, sonra gerçek Binance grafiği
- [ ] Uzun formasyonlar (40–60 mum) bul, sonra 1x çalışması (bkz. "Karar 31 Ekim 04:49")
- [ ] Başka telefonda test (renk eşikleri ayarlanabilir olabilir)
- [ ] Koyu temalı Binance ekranıyla test (renk eşikleri koyu zeminde bozulabilir)
- [ ] Renk kalibrasyonu: kamera ilk karede grafiğin kırmızı/yeşil tonlarına bakıp HSV eşiklerini kendisi ayarlasın (farklı telefon kamerası ve ekran parlaklığı için)
- [ ] Odak kontrolü: dokunarak odaklama ya da bulanıklık uyarısı (yakın mesafede odak kaçabiliyor)

### SIRALI YOL HARİTASI (kullanıcı kararı, 30 Ekim 06:13)
Adımlar bu sırayla yapılacak; bir adım bitmeden sonrakine geçilmez.

**ADIM 1: Kaliteli çekim ve tüm mumları tam tanıma**
- [ ] Kullanıcıya daha net bilgi: ne yapması gerektiğini tek cümleyle söyleyen uyarılar
- [ ] Bulanıklık kontrolü: bulanık görüntüye "iyi" denmesin, "netleşmesini bekle" desin
- [x] Yeşil tarama alanı büyütüldü (30 Ekim 06:25): aynı en-boy oranında (502x277) kamera alanına sığan en büyük kutu, kenarlarda %3 pay. Ölçü telefona göre otomatik hesaplanır (updateScanBox). iPhone'da yaklaşık genişlik %72 -> %94, yükseklik %60 -> %79 (~1,7 kat alan). Sebep: grafiğin üstü/altı kutudan taşıyor, sadece ~28 mum giriyordu.
- [ ] Kütüphanedeki mum sayısına göre çekim: kutuda kütüphane formasyonları kadar mum görünsün
- [ ] Birkaç kareye bak (3-5), hepsinde aynı okunan mumları al
- [ ] Kutunun kenarında yarım kalan mumları alma

**ADIM 2: Fotoğrafı kütüphane biçimine getirme (sitenin kendi betiği)**
- [ ] Tüm mumlar okununca site, Claude'un elle yaptığı gibi temiz çizim üretsin (beyaz zemin, kırmızı/yeşil, fitil mum renginde)
- [ ] Kontrol ekranı: temiz çizim numaralı gösterilsin, kullanıcı onaylasın
- [ ] Karşılaştırma bu temiz çizim üzerinden yapılsın (amaç kameradan çekilen görüntüyü karşılaştırmaya hazırlamak; kütüphaneye ekleme değil)

**ADIM 3: Karşılaştırmada zaman ve mum etkisini çözme**
- Aşağıdaki "Aşama takibi" maddeleri (hayalet çizim en son)

### Aşama takibi (asıl hedef: zamanla oluşacak formasyonu yakalamak)
Kütüphanedeki formasyonların sağı kesildi; kesilen kısım formasyonun devamı. Canlı grafiğin sağ başı "şu an". Formasyon zamanla oluşur, canlı grafik formasyonun ortasında olabilir. Akan zaman engel değil, doğrulama.
- [ ] 1. Aşama karşılaştırması: canlı grafiğin son mumlarını formasyonun farklı aşamalarıyla karşılaştır (ilk 12, 15, 18 ... sonuna kadar mum)
- [ ] 2. Sonuçta aşamayı göster: "Fo1'e benziyor, aşama 15/21, %82"
- [ ] 3. Her yeni mum oluştuğunda tekrar tara: formasyon oluşuyorsa aşama ilerler ve skor yükselir; oluşmuyorsa skor düşer, uyarı verir
- [ ] 4. (EN SON) Hayalet çizim: kalan mumlar ve kesilen devam kısmı sağa yarı saydam çizilsin (Ghost Pattern Finder fikri)
- [ ] Kaçırılan formasyon (1 Kasım, kullanıcı fikri, değerlendirildi): Tara en sağdaki pencere uymazsa pencereyi sola kaydırarak arasın; formasyonun sağında kalan mum sayısı formasyonun mum sayısının %50'sinden AZ ise eşleşmeyi göstersin ve uyarsın ("⚠️ Formasyon N mum önce tamamlandı, hareket başlamış olabilir; işlem kararı senin"). %50 ve üstü: çok geç, gösterme. Dikkat: (1) çok pencere = şans eseri eşleşme riski → eşik en sağ pencere %80, kaydırılmışlar %85; (2) sağda oluşmuş mumlar tahminle uyumlu mu kontrol (çelişirse uyar); (3) daha çok mum gerekir (1x önerisi buna göre); (4) tahminde gerçekleşen ve kalan hareket ("beklenen ▼%58, olan ▼%20, kalan ~▼%38").

## Bilinen riskler
- Rengi belirsiz mumlar (kahverengi/zeytin doji): F1 #2, F2 #4 ve #17, F3 #2, #20, #28 kontrol edilecek.
- Referanslar localStorage'da base64: çok görselde kota dolabilir.
- Referans önbellek anahtarı index|uzunluk, silince karışabilir.

## Yedekleme ve güvenlik (yapılacaklar)
- [ ] Ayda bir yedek al: depo sayfası > yeşil Code düğmesi > Download ZIP > iCloud'a kaydet
- [ ] Önemli dosyaların (Okuyucu.html, NOTLAR.md, araclar/formasyon_betik.py) kopyasını iCloud'da da tut
- [ ] GitHub hesabında iki adımlı doğrulamayı aç
- [ ] Depo herkese açık (public) kalsın: GitHub Pages ücretsiz planda yalnızca public depolarda çalışır
- [ ] Ziyaretçi erişimi (1 Kasım): site ve depo herkese açık. Ziyaretçi siteyi kullanabilir, kodu / NOTLAR.md'yi / formasyonlar/ klasörünü okuyabilir ve "📚 Hazır Kütüphane"yi yükleyip kullanabilir; telefondaki kişisel kütüphaneyi göremez, depoyu değiştiremez. Karar verilecek: (a) depoyu private yapmak (Pages için ücretli plan gerekir), (b) notları ayrı private depoya taşımak, (c) hazır kütüphaneyi siteden kaldırıp sadece kişisel kullanım. Formasyon Hazırla ile hazırlanan formasyonlar hiçbir zaman depoya/siteye yüklenmeyecek (telif).
- [ ] Kişisel kütüphanenin korunması (1 Kasım, ileride): Safari, 7 gün girilmeyen sitenin verilerini silebilir. (1) Siteyi Ana Ekrana Ekle (uygulama gibi açılır, silme kuralı uygulanmaz). (2) Formasyon Hazırla'ya dışa aktar / içe aktar düğmesi: kütüphane tek dosya (mum verisi + kanallar + temiz çizim) olarak iCloud/Dosyalar'a; telefon değişince geri yükleme, kontrol için Claude'a gönderme. Dosya depoya/siteye girmez.

## Maliyet notu
- GitHub Free süresiz ücretsiz; çalışmalar bir ay sonra silinmez. Ödeme gerekmiyor.
- Site adresi (metaycicek61.github.io/Fotograf-eslestir) ücretsiz. Kendi domain istenirse .com yaklaşık 10-11 dolar/yıl (Cloudflare), bağlamak ücretsiz.

## Geri dönme
- Her değişiklik ayrı commit olarak kayıtlı. Bir şey bozulursa eski sürüme dönülebilir (depoda Commits sayfasından ya da Claude'dan istenerek).

## Test sonuçları (iPhone, 29 Ekim, fo2 kendi kendine test, başka telefon ekranında)
- Formasyonun tamamı kutuda (25 mum algılandı): fo2 %99 (Formasyon %99, AI %100). Doğru.
- Kısmi görünüm (13 mum algılandı, grafik yakın): Fo1 %76, fo2 %60. YANLIŞ birinci. Sebep: sadece son ~13 mum görününce Fo1 ve fo2'nin sonu (yatay taban + büyük yeşil mum) birbirine benziyor.
- Karar: kutuda en az 18 mum görünmeli (FULL_VIEW_MIN=18). Daha azsa canlı uyarı "Formasyonun tamamı görünmüyor, uzaklaş" der.
- Binance gerçek ekran testlerinde sorunlar: bulanıklık, MA çizgileri ve filigran sahte kutu üretiyor. Binance'te gösterge ve ızgara kapatılmalı.

## Mum sayısı ölçütleri (VIEW_RULES, Okuyucu.html)
Gözlem (iPhone, yakın ve paralel çekim): 17 mum ve üstü iyi, 25 mum civarı en iyi sonuç.
Eşikler kütüphaneden otomatik hesaplanır, yeni formasyon eklenince kendiliğinden güncellenir:
- iyi başlangıç = en kısa referansın %95'i (şu an 21 mum -> 20). İlk değer %80 (17) idi, test sonuçlarına göre 20'ye çekildi
- çok iyi = en uzun referansın %95'i (şu an 25 mum -> 24)
- çok fazla = en uzun referansın %125'i
- Ayar: VIEW_RULES içindeki goodRatio / bestRatio / manyRatio / minGoodFloor
- Kütüphane okunamazsa varsayılanlar: 20 / 24 / 31
Uyarı şeridi: 20'nin altı "formasyonun tamamı görünmüyor", 20-23 "iyi", 24 ve üstü "çok iyi".

## Mesafe gözlemi (iPhone, 06:41)
- Orta mesafe, grafik kutunun ortasında: 24 mum, "çok iyi görüntü". En dengeli çekim bu.
- Yakın mesafe: 15 mum, görüntü bulanık, formasyonun tamamı kutuya girmiyor. Uyarı şeridi bu durumda "formasyonun tamamı görünmüyor" demeli.
- Hata düzeltildi: uyarı şeridi önceki karelerin ortalamasına bakıp geriden geliyordu (sensör 15, şerit 18 yazıyordu). Artık son 3 kareye bakıyor ve metinde o anki mum sayısını gösteriyor.

## Mum sayısı - skor tablosu (fo2 kendi kendine test, iPhone)
| Algılanan mum | Sonuç |
|---|---|
| 13 | YANLIŞ birinci (Fo1 %76, fo2 %60) |
| 18 | doğru ama zayıf (fo2 %70, Fo1 %63, fark 7 puan) |
| 20 | doğru, fark geniş (fo2 %93, Fo1 %51) |
| 23 (orta mesafe) | fo2 %92, FO3 %38, fark 54 puan |
| 25 (çok yakın, tam) | fo2 %99 |
Sonuç: güvenilir okuma için en az 20 mum görünmeli. En iyi çekim: orta mesafe, ekrana paralel, grafik kutunun ortasında.

## Binance fotoğraf testi (30 Ekim, PARTIUSDT, açık tema)
- Sorun: üstteki kırmızı fiyat yazısı (0.05808 -2.02%) harf harf kırmızı mum sayılıyor, üstelik altındaki gerçek mumlarla birleşip boylarını bozuyordu. Kesikli fiyat çizgisi de aynı türden gürültü.
- Mobilde MA/fiyat çizgisi kapatılamadı, bu yüzden kodda süzme eklendi (removeAlignedNoise): üst ve alt hizası aynı (±2 px), fitilsiz, küçük parçalar 4 ve daha fazlaysa elenir. Birleştirmede dikey boşluk sınırı eklendi (uzaktaki parçalar tek mum olmuyor).
- Sonuç (aynı fotoğraf): 36 mumdan 30'a; sahte mumların çoğu gitti, gerçek mumlar korundu. Eksi işaretleri ve parantez gibi 2-3 parça hâlâ kalabiliyor: en iyisi fiyat yazısını kutunun dışında tutmak.
- Kütüphanedeki 3 referansın mum sayıları değişmedi (21 / 24 / 25).

## İlgisiz grafik testi (30 Ekim 04:24, iPhone, kütüphanede olmayan Binance grafiği)
- Sonuç: fo2 %33 (Formasyon %30, AI %98), FO3 %32, Fo1 %23. Algılanan 27, karşılaştırılan 23 mum.
- Bilgisayardaki aynı koşullu deneme de %29-35 verdi; telefon ve bilgisayar tutarlı.
- İlgisiz grafiklerde görülen en yüksek skor: %55. Doğru eşleşmeler (20+ mum): %92-99.
- Eşik önerisi: %70 altı "eşleşme yok". AI yine %97-99 sabit, ayırt etmiyor.
- Uyarı tutarsızlığı düzeltildi: 27 mum (çok iyi) görürken "taşıyor, uzaklaş" diyordu. Artık taşma, tek fitil değil kenarda kesilen mum gövdeleriyle ölçülüyor. Mum sayısı yeterliyse "uzaklaş" yerine "uzaklaşmana gerek yok, grafiği kutunun ortasına getir (üst/alt kenar)" diyor. Sayı azsa eskisi gibi uzaklaş der.

## Sağdan tarama (30 Ekim 04:30, kullanıcının ana kuralı)
- Kural: tarama her zaman EN SAĞDAKİ (en son) mumdan başlar, sola doğru referansın mum sayısı kadar mum alınır (F1: 21, F2: 24, F3: 25). Algılama hatası için boyut ±2 esner.
- Önceden pencere 7 mum sola kayabiliyordu (grafiğin ortasında benzer bir parça bulup yüksek skor verebiliyordu). Kaldırıldı (queryWindows).
- Test (bilgisayar, aynı fotoğraflar): referanslar kendileriyle yine %100. İlgisiz grafiklerin en yüksek skoru %55'ten %33'e düştü; doğru ile ilgisiz arasındaki fark büyüdü.
- Not: F1 ile F2 birbirine benziyor (çapraz skor %73-76).

## Yol haritası (30 Ekim)
- İlk adım ve öncelik: Binance fotoğraflarından TEMİZ ÖLÇÜM (mum sayısı ve şekli doğru okunsun).
- Farklı coinlerde test yapılacak; sonuçlar aşağıdaki tabloya yazılacak, eşik ve ayarlar bu verilere göre güncellenecek.
- İleride: daha net kamera (yeni telefon), daha iyi ekran parlaklığı, daha büyük mumlar (grafiği büyüterek). Bunlar gelince eşikler yeniden ölçülecek.
- Eşleşme yok eşiği (%70 önerisi) farklı coin testleri bitince kesinleşecek.

## Coin test tablosu
| Tarih | Coin | Algılanan mum | 1. sonuç | 2. sonuç | Görüntü notu |
|---|---|---|---|---|---|
| 30 Ekim | PARTIUSDT (ilgisiz) | 27 | fo2 %33 | FO3 %32 | eski kod (sağdan tarama öncesi) |

## Zincir testi: Binance fotoğrafı -> referans -> kamera (30 Ekim 04:57)
- formasyon_betik.py telefonla çekilmiş fotoğrafta ÇALIŞMIYOR: ~34 mumluk grafikte 45 mum buldu, ızgara çizgilerini fitil sandı (fitiller tüm yüksekliğe uzadı). Betik temiz dijital görseller için yazılmış. İleride fotoğraf modu eklenmeli.
- Bunun yerine referans, uygulamanın kendi okuma koduyla (detectCandles) üretildi: fotoğraftan 31 mum okundu, en sağdaki 25 mum temiz çizildi -> formasyonlar/test/BINANCE_TEST_temiz.png (okununca 25 mum, 13 yeşil 12 kırmızı).
- Bilgisayar sonuçları: grafiğin tamamı görününce %99 (diğer formasyonlar %32-48). Kutu grafiğin üstünü/altını kesince %47-71'e düşüyor. Ders: mumların tam boyu kutuda görünmeli.
- Zayıf nokta: bulanık fotoğrafta ince fitiller ile gövde karışıyor (doji'lerin fitili gövde sanılıyor).
- Sıradaki: kullanıcı bu referansı uygulamaya yükleyip aynı Binance ekranını canlı tarayacak.

## Canlı zincir testi sonucu (05:04) ve fitil/gövde düzeltmesi
- Telefonda BINANCE_TEST referansı BİRİNCİ çıktı ama %40 (FO3 %34). Doğru sıralama, düşük skor.
- Sebep 1: Kamera önizlemesinde kutular mumlardan çok uzundu: bulanık görüntüde fitil ile gövde tek parça okunuyor, mum gövdesi fitil boyunda sanılıyordu.
- Sebep 2: Grafik canlı (kısa zaman dilimi); fotoğraf 04:57, tarama 05:04. Yeni mumlar oluştuğu için sağ baş kaydı. Test için 4 saatlik/günlük grafik kullanılmalı.
- Düzeltme (splitWick): her parça satır satır taranıyor; en geniş satırın %60'ından geniş satırlar gövde, inceler fitil sayılıyor. Uzun fitilli doji'ler de artık kaybolmuyor.
- Bilgisayar sonucu: 3 referans kendileriyle yine %100; fotoğraf kendi referansıyla %99; kutu kesik çekimde %71 -> %79.

## Fotoğraftan referans üretme (önemli karar, 30 Ekim)
- Zincir testinin 2. adımında eski betik (formasyon_betik.py) kullanılmadı, çünkü telefonla çekilmiş fotoğrafta çalışmadı.
- Bunun yerine uygulamanın kendi okuma kodu (detectCandles) kullanıldı: fotoğraf okundu, en sağdaki 25 mum kütüphane biçiminde temiz çizildi (beyaz zemin, kırmızı/yeşil mum, fitil mum renginde).
- Amaç aynı: fotoğrafı kütüphane formasyonlarıyla aynı biçime getirmek. Yani bu yöntem fiilen FOTOĞRAF İÇİN YENİ BİR BETİK gibi çalıştı.
- Faydası: kamera ve referans aynı okuma kodundan geçtiği için iki taraf aynı dili konuşuyor.

## Karar (30 Ekim 06:23)
- Büyük tarama alanı: daha net çekim, tüm mumlar tek görüntüde; başka telefonda da en geniş alan kullanılır.
- Fotoğrafı kütüphane biçimine getirmek orijinal okumayı bozmaz.
- Karşılaştırma (zaman ve mum etkisi) en son ele alınacak.

## Not: BINANCE_TEST referansı
- formasyonlar/test/BINANCE_TEST_temiz.png sadece zincir testi için üretildi. Kütüphane formasyonu DEĞİL, kütüphaneye eklenmeyecek.
- Uygulamaya test için yüklendi; sonuç zaman aşımı (grafik akmaya devam etti) yüzünden tutarsız çıktı. Uygulamadan silinebilir.

## GEÇİCİ test bölümü (30 Ekim 06:45) — testler bitince KALDIRILACAK
- Okuyucu.html'de "🧪 Çekilen Resim (geçici test)" kartı ve "Test Görüntüsü Kaydet" düğmesi.
- Üç görüntü üretir: 1) kameranın tam karesi, 2) yeşil alanın taradığı kısım (502x277), 3) okunan mumların numaralı çizimi. Ayrıca okunan mum sayısı, kamera çözünürlüğü ve alan oranı yazılır.
- Amaç: sitenin gördüğü görüntüyü telefonun kendi kamerasıyla çekilen fotoğrafla karşılaştırmak (sorun sitede mi, sahnede mi) ve bulanıklık eşiğini gerçek görüntülerle ayarlamak.
- Kaldırmak için: HTML'deki "GEÇİCİ TEST BÖLÜMÜ" yorumu ile işaretli kart ve JS'deki "GEÇİCİ TEST BÖLÜMÜ" bloğu silinir.

## 30 Ekim gece testi (PARTIUSDT 15m) — özet
- Telefon fotoğrafı keskin, okuyucunun karesi bulanık. Gerçekte ~33 mum, okuyucu 23 buldu (önceki testte 25).
- 19. bölgede birkaç küçük mum tek kutuya birleşti (en büyük hata). 6–18 arası yapı iyi okunuyor. Eşleştirme yüzdesine dokunulmayacak.
- Sebep: bulanıklık mumlar arasındaki boşluğu siliyor. Çözüm: keskin girdi + akıllı ayırma.

## 31 Ekim: yeni büyük ekran, 1x/2x karşılaştırma, fotoğraf modu
- Artık daha büyük ve net bir ekran kullanılıyor. Binance'te MA/EMA ve VOL kapalı.
- Telefonun kendi kamerasıyla 2x çekim 1x'ten çok daha iyi: mumlar büyük, aralar açık (~36-38 mum ekranda).
- Okuyucu.html'e eklendi:
  - Canlı kamerada 1x/2x düğmeleri (yalnızca tarayıcı zoom desteği verirse görünür; desteklenmiyorsa not çıkar).
  - "📸 Fotoğraf Çek / Seç ve Oku": iPhone kamerası ya da galeriden fotoğraf. Grafik alanı otomatik bulunur (kırmızı/yeşil piksel içeren en uzun dikey bölge), sağda boşluk bırakılır, yeşil kutuya yerleştirilir; aynı okuma kodu çalışır. Test bölümü 3 görüntüyü otomatik üretir.
- Geçici test bölümü kullanıcı isteğiyle KORUNUYOR.
- Bilgisayar sonucu (aynı fotoğraflar, fotoğraf modu): 2x fotoğraf 41 mum, VOL kapalı 2x fotoğraf 34 mum. Büyük mumlar doğru ayrılıyor.
- Kalan hatalar (sıradaki iş = ayırma düzeltmesi): (1) gövdesi neredeyse olmayan çok küçük doji'ler ("+" / "T") kaçıyor; (2) yan yana iki yeşil mum bazen tek kutu oluyor. İkisi de en sağ (en önemli) bölgede görüldü.

## 31 Ekim 03:45 — Yeşil alan tam ekran + ayırma düzeltmesi
- Kamera alanı 1,2:1, yeşil alan kamera alanının tamamı (%3 pay). Karşılaştırma dikey ölçekten bağımsız olduğu için oran zorlanmıyor; okuma sıkıştırmasız (genişlik 502).
- Test (BTCUSDT 15m, büyük ekran, site test görüntüleri): kutular mumlara tam oturuyor; ekran görüntülerindeki kayma hareketten. 1x: 22 mumun hepsi doğru (yalnız küçük "T" kaçtı). 2x: 29 gerçek mumdan 25.
- 2x'te ekran piksel deseni (dikey çizgiler) belirgin; biraz uzaktan çekmek iyi. Çerçeve sık sık aşağı kayıyor: grafik alanın ortasında olmalı.
- Ayırma düzeltmesi (Okuyucu.html, "AYIRMA DÜZELTMESİ"):
  - splitWideBodies: ortanca gövde genişliğinin 1,6 katından geniş kutu bölünür (gövde kenarı sıçraması / seyrek sütun).
  - addDojis: mumlardan uzakta kalan dikey fitil izinde en dolu satır = "+" / "T" doji gövdesi.
  - mergeBodyCandidates: gövdenin üstünde/altında duran ince fitil parçası artık gövdeye eklenmiyor (gövdeler fitil boyunda uzuyordu).
  - Başka mumun gövde aralığındaki dar parça (fitil) ayrı mum sayılmıyor.
- Sonuç: 2x test 25 -> 28 (kalan tek eksik kenarda yarım doji), 1x test 22 -> 23 (hepsi doğru). Kütüphane referansları değişmedi (21/24/25).

## 31 Ekim 04:05 — Tek parmak kontrol çubuğu
- Sorun: Tara ve Test Kaydet düğmeleri aşağıdaydı; kaydırınca kamera yukarı çıkıyor, görüntü yakalanırken telefon sabit tutulamıyordu.
- Çözüm: kameranın hemen altına tek sıra kontrol çubuğu: [1x] [2x] [📸 Kaydet] [🧠 Tara]. Kaydırmadan erişilir.
- "📸 Kaydet" test görüntülerini kaydeder (sonuçlar aşağıdaki test kartında), düğmede kısa süre "✅ N mum" görünür.
- Testlerden ders: netlik mum boyutundan önemli. Keskin 2x çekim 35/35 doğru; bulanık yakın çekimde 26'dan 25 ve fitil gövde sanıldı. Sıradaki iş adayı: bulanıklık uyarısı.

## 31 Ekim 04:20 — Bulanıklıkta merdiven birleşmesi
- Sorun: el sarsıntısıyla bulanık karede ardışık aynı renk mumlar (örneğin 5 kırmızı düşüş mumu) çapraz olarak birbirine değip tek dev parça oluyordu; parça çok geniş olduğu için tamamen eleniyordu (5 mum birden kayıp).
- Çözüm: genişliği tuvalin %10–40'ı arasındaki parçalar atılmıyor, ortanca gövde genişliğine göre bölünüyor (splitWideBodies + medOverride).
- Sonuç: bulanık test 21 -> 25; diğer testler ve kütüphane referansları değişmedi.
- Denenip GERİ ALINAN: yeşil ton sınırını 178 -> 195 genişletmek (çok ince "T" camgöbeği görünüyor). Diğer testlerde hata artırdı.
- Gözlem: çerçeve sık sık sağ üste kayıyor; son mumun üstünde/sağında boşluk bırakmak gerekiyor.

## 31 Ekim 04:25 — Kayma kontrolü ve net kare seçimi
- Kullanıcı gözlemi: Tara/Kaydet'e basınca çekilen kare, önizlemeye göre hep aşağı yönde kayıyor; basınca beklemek gerekiyor.
- Kontrol (bilgisayar, sahte kamera deseni, iPhone ekran boyutu): önizleme ile kaydedilen kare arasında kod kaynaklı kayma YOK (merkez farkı ~%0,2).
- Sebep: düğmeler ekranın alt yarısında; basmak telefonu eğiyor, site tam o anki kareyi alıyordu (kayma + hareket bulanıklığı).
- Çözüm (captureBest): basınca 0,45 sn beklenir, sonra ~0,6 sn içinde 6 kare alınır, en net olan (gradyan enerjisi) kullanılır. Kaydet ve Tara ikisi de bunu kullanıyor. Test bilgisinde "Netlik" değeri yazıyor (bulanıklık eşiği ayarı için veri).

## 31 Ekim 04:32 — Dokunmadan ÖNCEKİ kareyi kullan
- 04:25 yöntemi (basınca 0,45 sn bekle, sonra çek) ters tepti: kullanıcı dokununca telefonu indiriyor, site grafiğin altını (VOL/MACD yazıları, -1,90%) çekti.
- Yeni yöntem: kamera açıkken son ~1 sn'nin kareleri sürekli tutuluyor (120 ms'de bir, 9 kare). Kaydet/Tara'ya parmak DEĞDİĞİ andan önceki karelerin en neti kullanılıyor. Sonuç anında; dokunuş ve sonrasındaki hareket etkilemiyor.
- Not: kırmızı "-1,90%" yazısı kırmızı mum sayıldı (12 sahte mum); yazıları alan dışında tutmak gerekiyor.

## 31 Ekim 04:42 — Anında önizleme
- Kaydet/Tara sonrası yakalanan kare, okunan mum kutularıyla kamera alanında 2 sn donuyor; sensör şeridinde "⏸ Yakalanan kare: N mum". Kaydırmadan kontrol için.
- 04:39 ilk deneme testi: keskin, 23 mumdan 22 doğru. Tek hata: ekrandaki fare imleci yeşil mum sayıldı -> çekimden önce imleci grafik dışına al. Çerçeve hâlâ biraz yukarıda (son mumlar üst kenara değiyor).

## Karar (31 Ekim 04:49): 1x çalışması
- Şimdilik 2x ana yöntem (25–35 mum için ideal; kütüphane formasyonları 21–25 mum).
- 1x ileride uzun formasyonlar (40–60 mum) için gerekecek. Sıra: ÖNCE uzun formasyonlar bulunacak, SONRA 1x çalışması yapılacak.
- 1x çalışmasında yapılacaklar: o mum sayısıyla 1x test, okuma doğruluğunu ölç, gerekirse ayırma kodunu küçük mumlara göre ayarla; gerekirse 1,5x düğmesi ekle.
- Bilinen sınır: 1x'te ~30 mum iyi (22/22), ~56 mumda kutular karışıyordu.

## KARAR (31 Ekim 05:08): Karşılaştırma büyük resimde, kanallarla
- Mum mum birebir eşleşme gerçekçi değil. Karşılaştırmada kanal içindeki küçük farklar yok sayılacak; formasyon büyük resimde yakalanacak: kanalların sırası, yönü/eğimi ve oranları (inen → yatay → yükselen gibi).
- Aranan formasyonlar Smart Money yapıları. Formasyonun ilk büyük kısmı (yaklaşık 2/3) büyük ölçüde tutmalı; kalan kısım hareket edilecek yönü gösterir.
- KESİM KURALI (kullanıcının yöntemi): mumlar, gerçek yukarı hareketin başladığı yerden 2 mum sonra kesildi. Amaç: formasyonun başladığından emin olmak ve harekete geçtiği anı yakalamak. Kesilen mumlar = hareket edeceğimiz alan (karşılaştırmaya girmez, sonuçta beklenen hareket olarak gösterilir). Mevcut kesimler (F1: 5, F2: 8, F3: 5) bu kurala göre yapılmış, AYNEN kalıyor.
- Kanal denemesi (tam formasyonlar, sitenin okuma koduyla, otomatik):
  - F1 Liquidity Sweep: İnen (1–10) → dik iniş/iğne (11–14) → Yükselen (15–26). Yatay taban yok.
  - F2 Order Block: İnen (1–10) → Yatay taban (11–23) → Yükselen (24–32). Kullanıcının elle çizimiyle birebir aynı.
  - F3 BOS: Yumuşak inen (1–16) → Yatay (17–24) → Yükselen (25–30).
- Sıradaki adımlar: (1) kanal bulmayı siteye ekle ve kamera görüntüsüne çiz; (2) karşılaştırmayı kanal dizisine geçir (eski mum mum karşılaştırma bir süre yanında kalsın); (3) sonuçta "aşama" ve kesilen kısmı beklenen hareket olarak göster (hayalet çizim en son).
- Not: son kısım geçmişte formasyonun nasıl tamamlandığını gösterir, her seferinde aynı yönü garanti etmez.

## 31 Ekim 05:15 — Kanal tabanlı karşılaştırma eklendi (ilk sürüm)
- Okuyucu.html "KANAL TABANLI KARŞILAŞTIRMA": findChannels (mumları en uygun kanallara böler; kanal içi küçük farklar yok sayılır), channelProfile (kanal orta çizgisi 24 noktaya örneklenir + her noktanın yönü: inen/yatay/yükselen), channelMatch (canlı pencere en sağdan, referans mum sayısının %75–130'u arasında esner; en iyi uyan alınır).
- Skor = %60 kanal çizgisinin şekli + %40 kanal yönlerinin sırası. ANA SKOR artık kanal skoru; mum mum skor yanında gösteriliyor ("Kanal X% • Mum Y%"). Sonuç kartında grafiğin ve formasyonun kanal dizisi yazıyor.
- Bilgisayar testi (kesilmiş referanslar):
  - Kendisiyle %100. F2 tabanı 4 mum uzatılınca %92, düşüşü 3 mum kısaltılınca %87 (mum sayısı serbestliği çalışıyor).
  - İlgisiz BTC grafikleri: %28–53.
  - Zayıf nokta: kesilmiş F1 ile F3 birbirine benziyor (%76–82); ikisi de kesimden sonra "inen → yükselen" görünüyor. Ayrım için ileride kanal eğimi/derinliği ağırlığı artırılabilir.
- Sıradaki: kanalları kamera görüntüsüne/test görüntüsüne çizmek (drawChannels hazır), telefonda Tara ile test, eşik belirleme.

## ▶ KALDIĞIMIZ YER (31 Ekim 05:15) — sonraki oturumda buradan başla
**Bu gece tamamlananlar**
- Yeni büyük/net ekran + Binance'te MA/EMA ve VOL kapalı.
- Canlı kamerada 1x/2x (Safari gerçek zoom destekliyor, 1–10). 2x ana yöntem.
- Yeşil alan tam ekran (kamera alanı 1,2:1). Kamera altında tek sıra: [1x][2x][📸 Kaydet][🧠 Tara]; altında [Kamerayı Aç][Fotoğraf Oku].
- Okuma düzeltmeleri: birleşen mumları bölme, "+"/"T" doji bulma, fitilin gövdeye eklenmemesi, bulanıklıkta merdiven birleşmesini bölme.
- Çekim: dokunmadan ÖNCEKİ son 1 sn'nin en net karesi kullanılıyor; yakalanan kare 2 sn donuyor ("⏸ Yakalanan kare: N mum").
- Sonuç: keskin 2x çekimde 26/26 ve 24/24 doğru okuma.
- Kanal tabanlı karşılaştırma ilk sürümü yayında (ana skor), mum mum skor yanında.

**Kararlar**
- Karşılaştırma büyük resimde, kanallarla (inen/yatay/yükselen); küçük farklar yok sayılır.
- Kesim kuralı: yükselişin başlangıcı + 2 mum; kesilen kısım = hareket edeceğimiz alan. Mevcut kesimler aynen kalıyor.
- 1x çalışması: önce uzun (40–60 mum) formasyonlar bulunacak.
- Geçici test bölümü ve Fotoğraf Oku düğmesi kalıyor.

**Sıradaki adımlar**
1. Telefonda 2x'te 🧠 Tara testi: sonuç kartındaki "Kanal %", "Grafik: …" ve "Formasyon: …" satırlarını kontrol et (ilgisiz BTC grafiğinde düşük skor bekleniyor).
2. Kanalları kamera görüntüsüne ve test görüntüsüne çiz (drawChannels hazır, bağlanmadı).
3. F1 ile F3 ayrımını güçlendir (kesilmiş hâlleri benzer: %76–82).
4. "Eşleşme yok" eşiğini kanal skoruyla belirle.
5. Sonuçta aşama + kesilen kısmı beklenen hareket olarak göster; hayalet çizim en son.

**Çekim ipuçları**: 2x, grafik ortada, son mumun üstünde/sağında boşluk, fare imleci grafik dışında, ✅ görünce telefonu indir.

## KARAR (31 Ekim 06:45): Kanal dışına taşma sınırı — TÜM kanallar için
- Kanal içi serbest: mumlar çizgiye değebilir, ortada kalabilir, aşağı yukarı oynayabilir.
- SINIR: kanal dışına taşma. Gövde taşması en fazla %20 (kullanıcı kararı). Fitil taşması daha serbest (~%35 önerisi; Spring/likidite alımı fitil taşmasıdır). Kanal genişliğinin yarısından fazla taşma = kırılım (yeni kanal başlar).
- Uygulama için kanal çizgileri uç mumlara göre değil çoğunluğa göre çizilecek (şu an uç mumlara göre, taşma hep %0 çıkıyor). HENÜZ KODA EKLENMEDİ.
- Ölçülen kanal içi sapma (gövde ortası / kanal yarı genişliği): eski F1–F3 %17–19 (fazla temiz), gerçek BTC çekimleri %26–36.

## 31 Ekim 06:50 — 6 yeni formasyon taslağı (kütüphaneye EKLENMEDİ, onay bekliyor)
- W1 Wyckoff Birikim Spring'li (31/kesim 7), W2 Spring'siz (30/6), OB Retest (26/6), CHoCH Dönüşü (25/5), BOS Devamı (26/6), W1d Dağıtım UTAD'lı (31/7, W1'in aynası). Kesim kuralı: yükselişin başı + 2 mum.
- Çizimler sitenin kamerayla okuduğu gerçek grafiklerin mum istatistiklerine göre ayarlandı (kanallardan bağımsız):
  | ölçü | gerçek çekim | yeni çizim |
  | gövde/aralık medyan | %8,8 | %8,6 |
  | doji oranı | %19 | %13 |
  | fitil medyan / p90 | %1,4 / %6,5 | %1,9 / %6,3 |
  | trend içinde ters renkli mum | %33 | %33 |
  | gövde genişliği/aralık | 0,84 | 0,76 |
  Çizim düzeni sitenin temiz çizimiyle aynı (kenar payı 30/22 px, gövde ≤15 px).
- Okuyucu her çizimde mum sayısını doğru okuyor. Benzerlik uyarıları: CHoCH ↔ F1 %91, W2 ↔ eski F2 %91, BOS ↔ Dağıtım %79.
- Üretici: scratchpad yeni/uret.py (depoya alınmadı).

## 31 Ekim 06:58 — Hazır kütüphane + LO/SH etiketleri
- Depoda formasyonlar/kutuphane/: karşılaştırmada kullanılan KESİLMİŞ hâller (hareket alanı çıkarılmış) + liste.json. Tam hâller formasyonlar/kutuphane/tam/.
- Ad kuralı: yukarı yön = LO (yeşil ▲), aşağı yön = SH (kırmızı ▼). Sonuç kartında, eşleşme listesinde ve kütüphanede renkli etiket olarak görünüyor.
- Sitede "📚 Hazır Kütüphaneyi Yükle" düğmesi: liste.json'daki formasyonları ekler (aynı adlı olanı tekrar eklemez). Telefondaki eski referanslar silinmez; istenirse "Tüm Referansları Sil" sonra yükle.
- Kütüphane (9): LO 01 Liquidity Sweep, LO 02 OB Retest (eski), LO 03 BOS (eski), LO 04 Wyckoff Birikim Spring'li, LO 05 Wyckoff Birikim Spring'siz, LO 06 OB Retest, LO 07 CHoCH Dönüşü, LO 08 BOS Devamı, SH 01 Wyckoff Dağıtım UTAD'lı.
- Bilgisayar testi: LO 04 görseli Fotoğraf Oku ile tarandı -> 1. LO Wyckoff Birikim (Spring'li) %100, 2. %67.
- Açık konu: benzer çiftler (LO 05 ↔ LO 02 %91, LO 07 ↔ LO 01 %91) kullanıcı kararı bekliyor.

## 31 Ekim 07:20 — LO 09 Kahve Fincanı (Cup and Handle) eklendi
- Tanım (William O'Neil, How to Make Money in Stocks; StockCharts ChartSchool): önce yükseliş (devam formasyonu), U şeklinde yuvarlak dip (V değil), fincan derinliği önceki yükselişin ~1/3'ü (en fazla 1/2–2/3), sağ kenar sol tepeye yakın döner, kulp: kısa, hafif aşağı eğimli geri çekilme (fincan yükselişinin ~%30–50'sinden az), kırılım kulp direncinin üstü (hacim artışıyla).
- Çizim: 34 mum, kesim 5 (kulp kırılımı + 2 mum). Kanallar: Yükselen → İnen → Yükselen. En yakın: BOS Devamı %78.
- Kullanıcı notu: daha önce görüp denedi, işe yarıyor.

## Zaman dilimi (31 Ekim 07:20)
- Kütüphane çizimleri ŞEMATİK: belirli bir zaman dilimine bağlı değiller, mum sayısıyla tanımlı. SMC/Wyckoff ve Cup and Handle tanımları her zaman diliminde kullanılıyor (fraktal kabul).
- Ancak klasik tanımlar (O'Neil Cup and Handle: fincan 1–6 ay, kulp 1–4 hafta) GÜNLÜK/HAFTALIK grafiklerden geliyor; düşük zaman diliminde gürültü daha fazla, güvenilirliği bağımsız olarak kanıtlanmış değil.
- Kullanıcı tercihi: 15 dk. Bilimsel yaklaşım: her testte zaman dilimini kaydet (coin test tablosuna sütun), ileride 5/15/30 dk ve 1 sa için sonuçları karşılaştır.

## ▶ YARIN (1 Kasım) — SH (short) formasyonları
- Kullanıcı kararı: SH formasyonları LO'dan DAHA FAZLA olacak. Gerekçe (kullanıcı): düşenin çıkması uzun sürer; çıkanın düşüşü daha net ve sert olur; manipülasyon ve volatiliteden daha uzak bir yaklaşım.
- SH formasyonları AYNALANMAYACAK; kendi tanımlarıyla araştırılıp ayrı çizilecek (düşüşler daha hızlı/sert, tepeler daha geniş/dalgalı). Mevcut SH 01 (aynalama ile yapıldı) yeniden çizilecek.
- Araştırılacak/çizilecek aday liste: Wyckoff Dağıtım (UTAD'lı, UTAD'sız), düşüş Order Block Retest, düşüş CHoCH, düşüş BOS devamı, Ters Kahve Fincanı, İkili Tepe, Omuz-Baş-Omuz, likidite alımı (tepe üstü iğne) + düşüş.
- Kesim kuralı aynı: düşüşün başladığı yer + 2 mum; kesilen kısım = hareket alanı.
- Kullanıcıdan istenen: düşüş yaşanmış 2–3 Binance grafiğinden site test görüntüleri (2x, 15 dk), düşüş mumlarının istatistiğini ölçmek için.
- Sonra: kanal dışına taşma sınırını (%20 gövde) koda eklemek; sonuçta "yön özeti" (ilk 5 eşleşmede LO/SH sayısı).

## 31 Ekim 23:30 — Çekim önerisi: 1x mi 2x mi?
- Okuyucu.html: kamera düğmelerinin altında "📐 Çekim önerisi" kutusu. SADECE öneri; kamera, mum sayımı ve çekim işlemlerinde değişiklik YOK (kullanıcı kararı).
- Kural (kullanıcı): kütüphanedeki formasyon 33 mumdan fazlaysa 1x, değilse 2x önerilir. Önerilen zoom düğmesi yeşil çerçeveli olur; seçim kullanıcıda. Kutu kaç formasyonun 2x / 1x olduğunu ve Fotoğraf Oku için iPhone lensini yazar.
- 1x için düzeltmeler ileride yapılacak.
- Bilgisayar testi: mevcut 10 formasyon → 2x (en uzun 29 mum); 77 mumluk XAUUSD QM eklenince → 1x.
- Öncelik (kullanıcı): kütüphanedeki kesme işlemi ve kanal boylarını yerleştirmek. QM ortak 9 görsel (TradingView + ForexFactory) kırılım kontrolü sürüyor.
- Kullanıcı kararı (31 Ekim 23:53): QM hızlı / yavaş (normal) retest ayrımı ya KENDİLİĞİNDEN (kütüphanede ayrı formasyonlar, karşılaştırma ayırt eder) ya da KULLANICI SEÇİMİYLE (taramadan önce "Hepsi / Hızlı retest / Normal QM") yapılacak. Kodlama sonra; kamera ve mum sayımına dokunulmayacak.

## 1 Kasım 03:30 — QM kütüphanesi: 01 tamamlandı, işlem kaydı
- Yöntem ve hata kayıtları: araclar/qm_kutuphane/ISLEM_KAYDI.md (betikler aynı klasörde). Orijinal görseller depoda yok.
- 01 (Nora GBPUSD 1G, SH): 52 mum (gizli mum eklendi), kesim kullanıcı numarasıyla 58 dahil. Kanal yöntemi kesin: en uç gövdeler + kanal genişliğinin %20'si dışarı, paralel kesikli çizgi; kanallar json'da, görselde değil.
- Kütüphane dosyası site formatında (502×277); sitenin kendi okuma koduyla 52/52 doğrulandı.
- 02 düşük çözünürlük (~200 mum / 625 px): büyük orijinal bekliyor. Sırada 03.

## 1 Kasım 03:45 — Arayüz düzeltmeleri (kullanıcı isteği)
- 1x / 2x: yeşil çerçeve artık KULLANICININ SEÇİMİNİ gösteriyor (önceden hep öneriyi, 2x'i gösteriyordu). Düğmeler her zaman seçilebilir; seçim öneri kutusunda "Seçimin: 1x (öneri 2x)" olarak yazar ve Fotoğraf Oku için iPhone lensi buna göre söylenir. Kamera zoom'u yalnızca tarayıcı canlı zoom destekliyorsa uygulanır (önceki davranış aynı).
- "🖼️ Fotoğraf Oku" düğmesi "Referans Formasyon Ekle"nin yanına taşındı; "Kamerayı Aç" tek başına tam genişlikte.
- Kamera, mum okuma ve çekim kodunda değişiklik yok.

## 1 Kasım 04:20 — Formasyon Hazırla, Adım 1: numaralama
- Okuyucu.html'de yeni kart "🛠️ Formasyon Hazırla" (kütüphane kartının üstünde). Kamera / mum okuma / Tara koduna dokunulmadı; mevcut fonksiyonlar sadece çağrılıyor.
- Yol Fotoğraf Oku ile birebir aynı: findChartBox → buildStill → tam kare (kamera kutusu oranı) → captureScanRegion → detectCandles. Ortak tuvaller (stillCanvas, SCAN_OUT_H) işlem sonrası eski hâline döner.
- Numaralı görüntü gerçek boyutta, yatay kaydırılabilir, en sağdan açılır. Muma dokununca silinir (✕), tekrar dokununca geri gelir; "Silmeleri Geri Al" düğmesi. Bilgi satırı: okunan / silinen / kalan mum, 33 üstü ise 1x notu.
- Doğrulama (bilgisayar): Hazırla ile Fotoğraf Oku aynı mum sayısını veriyor — iPhone BTC fotoğrafı 50/50, site karesi 58/58, 01 temiz 52/52.
- Sıradaki: eksik (gizli) mum ekleme, sonra Adım 2 kesim yerleri.
- 04:30 düzeltme (kullanıcı geri bildirimi: okuma sonucu ve silme düğmesi görünmüyordu): bilgi satırı büyük ve kalın ("✅ Okunan: N mum"); görüntü sadece mumların olduğu yüksekliğe kırpılıyor; numaralar iki sıra (üst üste binmiyor); muma dokununca SARI seçilir, altında "🗑️ Seçili Mumu Sil" ve "↩️ Tüm Silmeleri Geri Al" düğmeleri; dokunma en yakın muma (mum aralığının %75'i içinde) gider.

## 1 Kasım 04:50 — Formasyon Hazırla: net gösterim, çoklu silme, Adım 2
- Kullanıcı geri bildirimi: görüntü bulanık, silme tek tek ve kullanışsız, sonraki adıma geçiş yok.
- NET GÖSTERİM: okuma yine Fotoğraf Oku yolundan (502 genişlik, kamerayla aynı) yapılıyor; ama numaralar ORİJİNAL görselin üstüne çiziliyor. Tarama koordinatları buildStill / tam kare / yeşil alan geometrisiyle orijinale geri çevriliyor (hzStillGeom + hz.map). Görüntü yüksekliği en fazla ~440 px, mum başına ~20 px, yatay kaydırma, en sağdan açılır.
- Mod düğmeleri: ✂️ 1. Sahte Mum / 🟢 2. Başlangıç / 🔴 2. Kesim.
- Sahte mum: çoklu seçim (sarı), "Aralık seç" kutusu (iki muma dokun → aradakilerin hepsi), "Seçilileri Sil (n)", "Seçimi Temizle", "Silmeleri Geri Al".
- Adım 2: başlangıç mumu yeşil numara, öncesi gri; kesim mumu kırmızı numara (DAHİL), sonrası sarı + kesikli kırmızı çizgi. Özet: "Formasyon: a → b (kesim dahil) = N mum → 1x/2x • Devam: M mum". Numaralar silinen mumlar çıkarıldıktan sonraki sırayla.
- "➡️ Adım 3: Kes ve Temiz Çiz" düğmesi görünür ama henüz pasif (sıradaki iş).
- Test (bilgisayar): BTC iPhone 50 mum, 01 temiz 52 mum; aralık silme, başlangıç/kesim seçimi çalışıyor; hata yok.

## 1 Kasım 05:10 — Formasyon Hazırla: Adım 1–3 (kullanıcı geri bildirimi sonrası)
- Kaydırma sabit: tuval bir kez oluşturuluyor, dokunuşta yeniden çiziliyor (görüntü sola kaymıyor). En sağdan açılıyor.
- Numaralar altta tek şeritte (iki sıra), mumdan şeride ince kılavuz çizgi; dokunulan SÜTUNDAKİ mum seçilir (tam mumun üstüne basmak gerekmez).
- 4 mod: ✂️ Sahte Mum (tek tek) / ↔️ Aralık Sil (iki mum: ilk ve son → aradakilerin hepsi) / 🟢 Başlangıç / 🔴 Kesim. Yönerge satırı her modda ne yapılacağını söylüyor.
- Adım 3 "Kes ve Temiz Çiz" çalışıyor: başlangıç–kesim arası (silinenler hariç) kütüphane biçiminde 502×277 çizilir (gövde = mum aralığının %72'si, birleşme olmasın); site kendi okuma koduyla tekrar okur ve "N/N ✓ birebir" yazar. Mum verisi (form) ve devam kısmı bellekte tutulur (kaydetme Adım 5).
- Test: BTC iPhone fotoğrafı 21→45 = 25 mum, tekrar okuma 25/25.
- Not: üstüne çizgi/yazı eklenmiş görseller (kırılım işaretli hâller) sahte mum üretir; Hazırla'ya ORİJİNAL görsel verilmeli.
- Sırada: Adım 4 (%20 kanallar), Adım 5 (kaydet).
- 05:05: Kullanıcı ekranında görüntü çok uzundu (dar görsellerde grafik ekranı kaplıyordu, numaralar en altta kalıyordu). Gösterimde yatay ve dikey ölçek ayrıldı: grafik yüksekliği en fazla ~300 px; okuma etkilenmez. Kullanıcı: "resim çektik, numara tamam".
- 05:15: Kullanıcı kesimi seçti ama başlangıcı seçmediği için Adım 3 düğmesi çıkmadı; sahte mum modunda sarı seçtiği mumlar kesim modunda da sarı görünüp karışıklık yarattı. Düzeltme: başlangıç İSTEĞE BAĞLI (seçilmezse ilk mum); kesim seçilince Adım 3 düğmesi çıkar. Sarı seçim yalnızca silme modlarında gösterilir; silinmemiş seçim varsa uyarı yazar.
- 05:25 Kesim ÖNERİSİ (kullanıcı isteği: site önersin, karar kullanıcıda): hareket adayı = gövdesi ≥ 1,8 × ortanca gövde ve sonraki 4 mumda aynı yönde net yol ≥ 4 × ortanca gövde. En güçlü 3 aday düğme olarak sunulur ("⭐ Kesim N — ▲/▼ M'de başlıyor"), kesim = hareket başı + 2. Kullanıcı birini seçer ya da 🔴 Kesim moduyla kendisi seçer.
- Adım 3 sonrası: "✅ Kesme bitti" + kesimin sağında mum varsa "⚠️ N mum formasyona girmedi, devam olarak saklandı" uyarısı; işlem durmaz.
- Bilinen sınır: çok sıkışık formasyonlarda (ör. 73 mum / 502 px) temiz çizim tekrar okununca birkaç mum eksik çıkabiliyor (73→70). 60 mum üstü formasyonlar zaten seçim ölçütü dışında.
- 05:35 Kullanıcı: "kesimin sağında 11 mum var diye bilgi verip ilerlemiyor". Sebep: Adım 4 düğmesi yoktu ve uyarı engel gibi görünüyordu. Düzeltme: uyarı mavi bilgi notu ("Sorun değil, devam et ↓") + "➡️ Adım 4: %20 Kanallar" düğmesi.
- Adım 4: kesilmiş temiz çizim sitenin kendi okumasıyla tekrar okunur; kanal bölümleri sitenin findChannels'ı ile önerilir (Tara'daki kanal karşılaştırmasıyla aynı mantık). Her kanalda gövde ortalarına doğru, en uç gövdelere paralel üst/alt sınır + kanal genişliğinin %20'si dışarı; kesikli çizgi (mavi yükselen, mor inen, turuncu yatay). Fitil taşmaları % olarak listelenir. Kanallar hz.clean.channels verisine yazılır (görsele değil). Test: Nora 01 → 4 kanal, taşma 0.
- Sırada: kanal sınırlarını kullanıcının düzeltebilmesi, Adım 5 Kaydet.
- 06:30 Kullanıcı: Kaydet düğmesi yok; kanal adımında sağdaki mumlar görünmüyor ve uyarı yok. Düzeltme: Adım 4 görüntüsü formasyon + devamı birlikte gösterir (devam sarı, kesikli kırmızı çizgi); kesim son mum değilse "⚠️ Kesim (a) son mum (b) değil: sağda N mum var → devam olarak kaydedilir". Kanal verisi yine yalnızca formasyondan hesaplanır.
- Adım 5 Kaydet: LO/SH seçimi + ad → telefondaki kişisel kütüphaneye (localStorage). Kayıt: temiz görsel (Tara bunu okur) + hazir:{mum, kanallar, devam, tarih}. Depoya/siteye girmez. Test: BTC fotoğrafı 31 mum, 3 kanal, devam 19 → kütüphanede görünüyor.
- Sırada: kanal sınırını kullanıcının düzeltmesi; Tara'da %20 eleme kuralı (hazir.kanallar kullanılarak).
- 06:35 Kullanıcı kararı: "Aralık Sil (iki mum)" kaldırıldı. Sahte mum yalnızca tek tek; sağ tarafı ayırmak için kesim yeterli. Modlar: ✂️ Sahte Mum / 🟢 Başlangıç / 🔴 Kesim.

## 1 Kasım 06:50 — Tara'da %20 kanal elemesi
- Yalnızca Formasyon Hazırla ile kaydedilmiş formasyonlarda (ref.hazir). Kamera / mum okuma koduna dokunulmadı.
- Yöntem: algılanan mumlardan en sağdaki N (formasyonun mum sayısı) alınır → kütüphane biçiminde yeniden çizilir (hzCleanDraw) → sitenin okumasıyla okunur → her gövde kendi kanalının %20 paylı sınırları içinde mi bakılır. İçeride kalan oran < %80 (KANAL20_ESIK) ise formasyon ELENİR (skor 0). Az mum varsa "az mum (a/N)" yazar, elemez.
- Sonuç ekranı: "✅ %20 kanal 29/31" ya da "❌ ELENDİ %20 kanal 10/31".
- Test (bilgisayar): iPhone BTC fotoğrafından iki formasyon kaydedildi (son 31 mum = aynı, ilk 31 mum = farklı).
  - Aynı fotoğrafla tarama: aynı 31/31 ✅ %100; farklı 12/31 ❌ elendi.
  - Aynı grafiğin SİTE KAMERA karesiyle tarama: aynı 29/31 ✅; farklı 10/31 ❌ elendi.
- Eşik (%80) ilk değer; gerçek testlerle ayarlanacak.

## 1 Kasım 07:10 — Karşılaştırma kanal içinde + tahmin (kullanıcı isteği)
- Kanal verisi olmayan formasyonlar (Hazır Kütüphane, eski referanslar) için kanallar Tara sırasında OTOMATİK hesaplanıyor (Adım 4 ile aynı yöntem, gövde + %20); sonuçta "(kanal otomatik)" yazar.
- Skor artık kanal içinde: pencere (en sağdan N mum) ve formasyon aynı biçimde yeniden çizilip okunur → içeride oranı (%20 paylı sınırlar) + hareket uyumu (ardışık gövde ortası yukarı/aşağı aynı mı). Kanal skoru = %60 içeride + %40 hareket; içeride < %80 → elenir (skor 0). Eski mum/kanal/AI skorları detayda bilgi olarak duruyor.
- Hepsi elenirse: "Eşleşme yok — tüm formasyonlar %20 kanal kuralıyla elendi" + en yakını.
- TAHMİN: Adım 5'te devam mumlarından hesaplanıp kaydedilir (hazir.tahmin): yön ▲/▼/◆, sonraki N mumda net hareket ve en çok yukarı/aşağı, formasyon boyuna göre %. Eşleşmede "🔮 Tahmin: ▼ düşüş • sonraki 8 mumda net %20 (en çok ▲%0 / ▼%58)". Devamı olmayan formasyonda "Tahmin yok".
- Test: BTC fotoğrafının %80'i (kırpık, 42 mum) tarandı; tam fotoğraftan kırpığın son mumunda kesilen 25 mumluk formasyon: 25/25 içeride, hareket %100, tahmin ▼ (gerçekte de sonrasında düşüş vardı). Hazır kütüphanedeki 10 formasyon bu grafikte elendi.
- Not: Hazır Kütüphane formasyonlarının devam kısmı yok (formasyonlar/kutuphane/tam/ içinde tam hâlleri var; ileride tahmin için kullanılabilir).

## Yapılacaklar — 1 Kasım 07:10 önerileri (Claude, kullanıcı listeye eklenmesini istedi)
- [ ] Kanal sınırını düzeltme: Adım 4'te site yanlış bölerse kullanıcı sınır mumunu seçip kanalı böler/birleştirir.
- [ ] Kütüphane yönetimi: kayıtlı formasyonu kanallı önizlemeyle görme, yeniden adlandırma, tek tek silme, Hazırla'da yeniden açıp düzenleme.
- [ ] (ÇOK SONRA) Test arşivi: her tarama DEĞİL, yalnızca benzerliği belli oranın üstünde olan ve yakın çıkan eşleşmeler arşivlenir; sonradan "gerçekleşti / gerçekleşmedi" işaretlenip başarı oranı ve eşikler (%80, %60/%40) ayarlanır.
- [ ] Hazır Kütüphane için tahmin: formasyonlar/kutuphane/tam/ içindeki tam hâllerden devam kısmını çıkarıp tahmin üret.
- [ ] Yapay zekâ (CLIP) modeli: ana skor artık kanal skoru; ~90 MB model ilk taramayı yavaşlatıyor. Kapat/aç seçeneği (kapalıyken Tara saniyeler içinde biter).
- [ ] Çizimli görsel uyarısı: Hazırla'da çok sayıda sahte mum silinirse "görselde çizim/yazı var gibi, orijinali kullan" uyarısı.
- [ ] Kütüphaneyi gözden geçirme ve deneme planı:
  1. Hazır Kütüphane (10) + QM (6) formasyonlarını Hazırla'dan geçir (kanallar + devam/tahmin).
  2. Kendi kendine test: her formasyonun kendi görseliyle tarama → kendisi %80+ ile geçmeli.
  3. Çapraz test: her formasyon diğerlerinin görseliyle → elenmeli; elenmeyen çiftler "benzer" (eski not: LO 05 ↔ LO 02 %91, LO 07 ↔ LO 01 %91) → birleştir ya da ayırt edici hâle getir.
  4. Gerçek Binance denemeleri (15 dk, farklı coinler, 1x/2x): sonuçları test günlüğüne yaz.
- 07:20 Kanal düzeltme Adım 4'e eklendi (kullanıcı: kaydetmeden önce kanal seçeneğinde sunulmalı): grafikte bir muma dokun → o mumdan yeni kanal başlar (BÖL; her kanal en az 2 mum); listede "⤴ öncekiyle birleştir"; "↺ Sitenin önerisine dön". Kanal türü (yükselen/inen/yatay) eğime göre yeniden hesaplanır; kayıt düzeltilmiş kanallarla yapılır. Test: böl 15→6+9, birleştir, kaydet çalışıyor.
- Kullanıcı görüşü: tüm grafikler Hazırla'dan yeniden yükleneceği için kütüphane yönetimindeki kanal düzenleme ihtiyacı büyük ölçüde ortadan kalkar; yeniden adlandırma / tek tek silme yeterli olabilir.

- ÖNCELİK (1 Kasım, kullanıcı): Smart Money (SMC) formasyon grafiklerini bulup Formasyon Hazırla ile kütüphaneye eklemek.

## 1 Kasım 07:30 — Yapay zekâ kapatıldı
- Tara'da CLIP modeli KAPALI (AI_ACIK=false). Skor zaten tamamen kanal skorundan geliyordu; model katkı vermeden ~90 MB indiriliyordu. Bilgisayar testi: Fotoğraf Oku + 10 formasyonluk tarama ~0,8 sn, model hiç çağrılmıyor. Gerekirse AI_ACIK=true.
- İleride (fikir): AI'ı Tara yerine kütüphanede kullanmak — kayıtta benzer formasyon uyarısı / gruplama.

## ▶ YARIN (2 Kasım) PLANI
1. Kütüphane sıfırdan: telefondaki eski referansları sil ("Tüm Referansları Sil"); tüm formasyonlar Formasyon Hazırla'dan eklenecek (numaralama → sahte mum → kesim önerisi/seçimi → kes → %20 kanallar + düzeltme → LO/SH adıyla kaydet).
   - Önce 6 QM görseli (QM_Ortak_6), sonra diğer SMC formasyonları (öncelik).
   - Hazır Kütüphane'deki 10 formasyon da istenirse Hazırla'dan geçirilir (kanal + devam/tahmin için tam hâlleri: formasyonlar/kutuphane/tam/).
2. Bol deneme:
   - Kendi kendine: her formasyon kendi görseliyle → kendisi geçmeli.
   - Çapraz: diğer formasyonların görselleriyle → elenmeli; elenmeyen benzer çiftleri not et.
   - Gerçek Binance (15 dk, farklı coinler, 1x/2x; Fotoğraf Oku ve canlı kamera).
3. Aksaklıkları tespit et: her sorunun ekran görüntüsü + hangi adımda olduğu.
4. En son: Yapılacaklar listesi ve NOTLAR bölümleri birlikte kontrol edilip güncellenecek (biten işler işaretlenecek, gereksizler çıkarılacak).

## 2 Kasım 02:45 — Hazırla: "📚 Hazır Kütüphaneden yükle"
- Kullanıcı sırası: 1) kütüphane çizimlerini bitir → 2) test → 3) sonuçlara göre karşılaştırma → 4) eksik/hataları not al → 5) devam planı.
- Hazırla'ya açılır liste eklendi: 10 hazır formasyonun TAM hâli (devamıyla, formasyonlar/kutuphane/tam/) yüklenir; kesim, kesik kütüphane görselinin mum sayısında ÖNERİLİR (kullanıcı değiştirebilir); ad ve LO/SH Adım 5'e otomatik yazılır. Kamera / mum okuma koduna dokunulmadı.
- Test (telefon boyutu, bilgisayar): 10/10 yüklendi, Adım 3 tekrar okuma hepsinde birebir.
  | Formasyon | Tam | Kesim | Devam |
  |---|---|---|---|
  | LO 01 Liquidity Sweep | 26 | 21 | 5 |
  | LO 02 OB Retest (eski) | 32 | 24 | 8 |
  | LO 03 BOS (eski) | 30 | 25 | 5 |
  | LO 04 Wyckoff Spring'li | 31 | 24 | 7 |
  | LO 05 Wyckoff Spring'siz | 30 | 24 | 6 |
  | LO 06 OB Retest | 26 | 20 | 6 |
  | LO 07 CHoCH | 25 | 20 | 5 |
  | LO 08 BOS Devam | 26 | 20 | 6 |
  | LO 09 Kahve Fincanı | 34 | 29 | 5 |
  | SH 01 Wyckoff Dağıtım | 31 | 24 | 7 |
- QM görselleri (6) özel arşivde; onlar "Görsel Seç" ile yüklenir.
- 02:45 Kullanıcı isteğiyle eski "📚 Hazır Kütüphaneyi Yükle" düğmesi GİZLENDİ (kesik görselleri Hazırla'dan geçirmeden ekliyordu). Kod duruyor; formasyonlar artık yalnızca Hazırla → Adım 5 Kaydet ile kütüphaneye girer.
- 02:50 Telif önlemi (kullanıcı onayı): kaynağı belgelenmemiş ilk 3 formasyon (F1 Liquidity Sweep, F2 OB Retest, F3 BOS = LO 01–03) depodan ve Hazırla listesinden KALDIRILDI (kutuphane, tam, temiz, numarali, kesilmis). Listede yalnızca bizim çizdiğimiz 7 formasyon kaldı (LO 04–09, SH 01). Not: git geçmişinde eski sürümler hâlâ duruyor.
- Kullanıcı şimdi telefonundaki 9 formasyonu (31 Ekim seçilen ortak set) Görsel Seç ile Hazırla'dan geçiriyor; sorun çıkarsa bildirecek.

## 2 Kasım 03:05 — Hazırla görüntüsü: orijinal oran + büyütme (kullanıcı isteği)
- Sorun (kullanıcı ekranı, QM 01 Nora GBPUSD): görüntü yatayda esnetiliyordu (mum başına 22 px), kutular mumların üstüne biniyordu, büyütme/küçültme yoktu → formasyon orijinal hâliyle görülemiyordu.
- Düzeltme (yalnızca gösterim; okuma/kamera koduna dokunulmadı):
  - Görsel ORİJİNAL ORANIYLA açılır (esnetme yok); yatayda görselin tamamı, dikeyde mumların olduğu bant.
  - 🔍－ / 🔍＋ / ⤢ Sığdır düğmeleri + iki parmakla büyütme (1x–12x); büyütmede parmakların altındaki nokta yerinde kalır.
  - 👁 Orijinal: mum kutuları ve kılavuz çizgileri gizlenir, yalnızca numara şeridi (ve seçili/silinen/başlangıç/kesim işaretleri) kalır. 🔢 İşaretler ile geri döner.
  - Sıkışıkken numaralar seyreltilir (her 2/5/10'da bir + ilk/son + işaretliler); büyütünce hepsi görünür.
- Test (iPhone boyutu): Nora QM görseli 103 mum, sığdır/büyüt/orijinal çalışıyor; 7 hazır formasyon Adım 3 birebir.

## 2 Kasım 03:20 — Mum okuma düzeltmesi: merdiven köprüsü (ortak okuma kodu)
- Kullanıcı bulgusu (QM 01 Nora, Hazırla): 18 ile 19 arasındaki uzun yeşil mum (HH'ye çıkış) okunmadı; temiz çizimde de yok.
- Sebep: merdiven gibi dizilen aynı renk iki uzun mum, aradaki 1 px boşluk bulanınca TEK satırla birleşiyor. splitWick o 1 satırı "gövde", iki uzun gövdeyi "fitil" sanıyor → yüksekliği 1 olan parça eleniyor → İKİ mum birden kayboluyordu. Görselin boyutuna göre ortaya çıkıyor (bende 1,33 kat ölçekte tekrarlandı).
- Düzeltme: splitBridge — bileşenin içinde neredeyse boş bir sütun varsa, iki yan dikeyde az örtüşüyorsa (merdiven) ve bileşen dar-uzunsa, o sütundan ayrılır. Yatay yazı / fiyat etiketi (ör. "GBPUSD 1.27580") bölünmez.
- detectCandles ortak: kamera, Fotoğraf Oku, Hazırla ve kütüphane okuması aynı düzeltmeyi alır.
- Test (eski ↔ yeni, mum kaybı = 0 her yerde): Nora görseli 14 farklı ölçek → yalnızca kaçan merdiven mumları eklendi (1,33x: 95→97, 0,8x: 97→99, 2,2x: 102→104); BINANCE_TEST foto 34=34, temiz 25=25; 7 hazır formasyon değişmedi, Adım 3 birebir.
- 03:30 Kullanıcı: "sonraki adıma geçmiyor". Durum: kesimin sağındaki ~60 mum Sahte Mum ile silinmişti, kesim seçilmemiş görünüyordu (Adım 3 düğmesi yok). Kesim modunda silinmiş (✕) bir muma dokunulunca site sessizce hiçbir şey yapmıyordu. Düzeltme: silinmiş muma dokunulursa en yakın silinmemiş mum seçilir; hzRender'da hata olursa ekranda kırmızı uyarı çıkar. Not: kesimin sağı DEVAM'dır (tahmin bundan hesaplanır), silinmemeli; sağ tarafı ayırmak için kesim yeterli.

## 2 Kasım 03:45 — Hazırla akışı sadeleşti (kullanıcı isteği)
- Kullanıcı: "kullanıcı için zor" — orijinal görselde sahte mum seçmek zor; sahte mum TEMİZ çizimde belli olur.
- Yeni sıra: 1) görsel yükle → 2) 🔴 Kesim (görsel açılınca varsayılan mod; tek dokunuş, sağ taraf otomatik ayrılır = devam, tahmin için saklanır) → 3) Kes ve Temiz Çiz → temiz çizimde sahte mumlara dokun (sarı) → "🗑️ Sil ve Yeniden Çiz" → "↩️ Silmeleri Geri Al" ile geri dönülebilir → 4) kanallar → 5) kaydet.
- Temiz çizimin altında numaralar var. Kesim/başlangıç mumu silinirse en yakın sağlam muma kayar.
- Mod düğmeleri sırası: 🔴 Kesim / 🟢 Başlangıç / ✂️ Sahte Mum (orijinal görselde silme isteğe bağlı olarak duruyor).
- Test: Nora görseli kesim 58, temizde 3 mum seç → 55 birebir, geri al → 58, Adım 4: 3 kanal.
- 03:50 Kullanıcı kararı: 🟢 Başlangıç düğmesi KALDIRILDI (formasyonlar zaten tam hâliyle yüklenecek; mum dizilişi yüklenince görünüyor). Formasyon = ilk mum → kesim. Kullanıcının işi: kesim → (varsa) temiz çizimde sahte mum düzeltme → kanal sapma kontrolü → kaydet.

## 2 Kasım 04:00 — QM_Ortak_6 kontrolü (görseller depoda YOK, yalnızca kullanıcı arşivi)
- Kullanıcının Hazırla'ya yüklediği Nora kopyası işaretli ("KESIM" yazılı) ve kırpıktı → 69 mum, temiz çizimde "fark var" (44→40), LL'ye inen mumlar kayıp. Arşivdeki orijinal Nora (01) ile aynı işlem: 103 mum, kesim 58 → 58/58 birebir.
- Her görsel sitenin okumasıyla okundu, tüm mumlar temiz çizildi, orijinalle göz kontrolü:
  | No | Görsel | Mum | Sonuç |
  |---|---|---|---|
  | 01 | Nora GBPUSD 1G | 103 | ✅ yapı birebir; sağ kenarda 1–2 sahte (fiyat etiketi) |
  | 02 | TFlab MT5 USDCHF 15dk | 88 | ✅ iyi; sağ eksende 1 sahte kırmızı çizgi |
  | 03 | TFlab BTCUSD 1s | 96 | ⚠️ kullanılabilir: zikzak çizimi mumların üstünde, sağ kenarda fiyat etiketlerinden sahte mumlar (devam kısmına düşüyor → tahmini bozabilir) |
  | 04 | TFlab BTCUSDT 5dk | 81 | ✅ iyi |
  | 05 | TFlab MT5 GBPUSD 5dk | 55 | ❌ UYGUN DEĞİL: orijinalde ~250 küçük mum, site 55 okuyor; Reverse QM yapısı kayboluyor (dün de "şüpheli" denmişti) |
  | 06 | TFlab WTI 1s | 80 | ✅ iyi |
- Karar önerisi: 01, 02, 04, 06 kütüphaneye; 03 dikkatle (sahteler silinir, devamdaki sahteler için ileride çözüm); 05 çıkarılır. Sıfırdan başlamaya gerek yok.
- Yeni eksik (not): Adım 3'te sahte mum yalnızca formasyonda silinebiliyor; kesimin sağındaki (devam) sahte mumlar silinemiyor → tahmine girer.

## 2 Kasım 04:05 — Hazırla okuması kamera kutusundan bağımsız
- Bulgu: aynı Nora orijinali kullanıcının telefonunda 69 mum, bilgisayarda 103 mum. Sebep: Hazırla (Fotoğraf Oku yolu) görseli sayfadaki kamera kutusunun o anki en/boy oranına göre yerleştiriyor; kutu farklı boyuttaysa (telefon düzeni, kamera kapalı/açık vb.) okuma değişiyor (test: kutu 358×150 → 59 mum, kırmızı mumlar kayboluyor). "KESIM" yazısı sitenin değil, eski işaretli kopyanındı — ama 69'un asıl sebebi buydu.
- Düzeltme: Hazırla sırasında kutu ölçüsü sabit 330×275 (CSS oranı 1,20) kabul ediliyor. Kutu 150–700 px her boyda: 103 mum, öneriler 46/68/32. Kamera ve Fotoğraf Oku okumasına dokunulmadı.
- AÇIK KONU (not): Fotoğraf Oku da aynı şekilde kutu boyutuna bağlı → aynı fotoğraf farklı cihaz düzenlerinde farklı okunabilir. Kamerayla tutarlılık için şimdilik bırakıldı; test aşamasında bakılacak.
- 04:15 Kullanıcı kararı: kamera için önemli olan SAĞ taraf (son mumlar) — kameraya dokunulmadı. Kütüphane için önemli olan SOL taraf (formasyon ilk mumdan başlar) → Hazırla artık kamera çerçevesini HİÇ kullanmıyor; görselin kendi oranı kullanılıyor (grafik okuma alanını tam doldurur, sola boşluk/kesik yok). Sonuç (6 QM): 01 103, 02 89, 03 95, 04 88, 05 51, 06 84 mum; çerçeve boyutu ne olursa olsun aynı. 04'te ortadaki uzun kırmızı mum (18:30) temiz çizimde eksik görünüyor — testte bakılacak.

## 2 Kasım 04:40 — Kütüphane için grafik sınırı (hzFindChartBox)
- Teşhis satırı (sürüm • görsel • grafik • dpr) eklendi. Telefonda: sürüm doğru, görsel 625×585, ama grafik "5,0 615×585" (görselin TAMAMI) → başlık ve eksen de okunuyor, 86 mum, sahteler. Bilgisayarda "5,186 616×361".
- Bulgular: (a) eski findChartBox satırda ≥2 renkli piksel arıyor ve görseli 600 px'e küçültüyordu → Nora HH'nin 1 px fitil ucu (y 159–185) KESİLİYORDU; (b) telefondaki görselde Fotoğraflar işaretlemesi ("hareket", "KESIM" yazıları) var → boş alanı köprüleyip başlıkla grafiği birleştiriyor olabilir (bilgisayarda renk doygunluğu artırılarak tekrarlanamadı).
- Yeni hzFindChartBox (yalnızca Hazırla): küçültme yok (1200 px'e kadar), çekirdek bant = satırda ≥ max(3, %1 genişlik) renkli piksel, en büyük kütleli bant; üst/alt yalnızca çekirdeğe BAĞLI piksellerle (fitiller, 2 satır kopukluk toleransı) uzatılır. Nora: grafik 5,159 617×388 (HH ucu dahil), 106 mum.
- Kullanıcıya: telefondaki görsel işaretli kopya; Fotoğraflar → Düzenle → Geri Al (Orijinale Dön) ya da zip'ten çıkan dosya.

## 2 Kasım 05:05 — Oturum sonu: asıl engel bulundu
- Telefonda Hazırla'ya yüklenen görseller "Kırılım" klasöründen geliyordu: dün kesim yeri işaretlenmiş kopyalar (sarı alan, yeşil "hareket", kırmızı "KESIM" yazıları). Bütün 69/86 mum, "fark var", başlık/eksen sahteleri bu yüzden. Ayrıca "Kırılım" ve "QM_Ortak_6" klasörleri telefonda Son Silinenler'de görünüyor (kullanıcı silmedi; Kurtar gerekebilir).
- Temiz orijinaller (01, 02, 03, 04, 06) kullanıcıya sohbetten yeniden gönderildi → "QM_Temiz" klasörüne kaydedip Dosyayı Seç ile yüklenecek.

## ▶ SONRAKİ OTURUM (2 Kasım devamı) PLANI
1. QM_Temiz'den 02 USDCHF ile başla: teşhis satırı "grafik 1,32 619×277", 88 mum beklenir → kesim → Adım 3 "✓ birebir" → sahte sil → Adım 4 kanallar → Kaydet (SH).
2. Sonra 01 Nora (beklenen ~106 mum, kesim Entry'den sonraki düşüşün 2. mumu), 04, 06, 03 (sahteleri dikkatle). 05 çıkarıldı.
3. Hazır kütüphaneden 7 formasyon (LO 04–09, SH 01) açılır listeden.
4. Test: kendi kendine (her formasyon kendi görseliyle geçmeli), çapraz (elenmeli), gerçek Binance (15 dk, 1x/2x).
5. Açık konular: Fotoğraf Oku hâlâ kamera çerçevesine bağlı (kullanıcı onayıyla düzeltilecek); devam kısmındaki sahte mumlar silinemiyor (tahmine karışır); üst sıradaki "✂️ Sahte Mum" düğmesi kalsın mı kararı; 04'te ortadaki uzun kırmızı mum temiz çizimde eksik görünüyor.

## 2 Kasım 06:10 — Kullanıcı ilk formasyonu kaydetti + 3 düzeltme
- Kullanıcı temiz 02 USDCHF ile Hazırla'yı baştan sona geçirdi: 53 mum, 4 kanal, devam 54 → kaydedildi (ad "QM 11-02 02:54", yön LO seçilmiş — 02 aslında SH, düzeltilecek).
- Sorun 1 "Sil ve Yeniden Çiz çalışmıyor": iPhone'da temiz çizime dokunuş için click yerine pointerup; seçilenler yönerge satırında yazıyor ("🟨 Seçili: 11, 21"); düğme seçim yokken soluk.
- Sorun 2 (bulunan): temiz çizim tekrar okununca bazı mumlar kayıp ("fark var", 02'de 53→49). Sebep gövde genişliği (aralığın %72'si). %50'ye indirildi: 02 53/53, Nora 58/58, 6 QM 30/45/60 mumluk dilimlerin çoğu birebir (02 45→41, 05 60→58 kaldı), 7 hazır formasyon birebir.
- Sorun 3 "kütüphanede kanallar görünmüyor": kanallar veri olarak kaydediliyordu; artık kütüphane kartında da kesikli çizgi olarak çiziliyor (yalnızca gösterim; kayıtlı görsel ve Tara değişmedi).
- 06:20 Kullanıcı: "seçtiğim alan, kesilen alan, kanal alanı birbirinden çok farklı; her seferinde fotoğraf değişiyor". Sebep: her adım farklı ölçekte (Adım 2 görselin tamamı, Adım 3 yalnızca formasyonu çerçeveye yayar, Adım 4 formasyon+devamı birlikte sığdırır). Düzeltme: Adım 3'te üstte ORİJİNAL fotoğrafın kesilen kısmı, temiz çizimle AYNI ölçek/hizada (ilk-son mum ortası ve formasyonun en üst/en alt noktası eşlenir), aralarında ince kılavuz çizgiler; seçilen sahte mum her iki görüntüde sarı. Test: 02 kesim 38 → 38/38, Nora 58/58; görsel karşılaştırmada QM tepesi, düşüş ve dönüş birebir.
- Not: Adım 4'te devam kısmında sahte mum (fiyat etiketi "---") görünüyor → devam sahtelerini silme hâlâ eksik.

## 2 Kasım 07:05 — KURAL: orijinal fotoğrafa kesimden başka dokunulmaz (kullanıcı)
- Kullanıcı: "Orijinal üstünde kesimden başka hiçbir oynama olmasın; numaralamadan sonra orijinal foto değişmesin; sadece kesilen alan atılıp büyütme/küçültme/daraltma olmadan kanallar yerleştirilsin." (Tarama/karşılaştırmaya henüz geçilmedi.)
- Uygulama (sürüm 2Kas-07:00):
  - Adım 3: orijinal fotoğraf, yalnızca kesimin sağı atılmış hâlde (ölçek değişmez); numaralar altta; sahte mum seçimi bu görüntüde (sarı sütun). Temiz çizim artık GÖSTERİLMİYOR, yalnızca arka planda (Tara verisi + "birebir" kontrolü).
  - Adım 4: kanallar orijinal fotoğrafın ÜSTÜNE, orijinal koordinatlarda çiziliyor (hzEnv aynı yöntem, mumlar orijinal koordinata çevrilerek). Kanal bölme dokunuşu da orijinal üzerinde.
  - Kaydet: hazir.orijinal (kırpık orijinal, ≤900 px JPEG) + hazir.kanallarOrj. Kütüphane kartı orijinal + kanalları gösteriyor. Tara için src (temiz çizim) ve hazir.kanallar değişmedi.
- Bu görünüm okuma eksiklerini ortaya çıkardı → ORTAK OKUMA düzeltmesi: removeAlignedNoise grafiğin her yerindeki aynı hizadaki küçük düz mumları "yazı" sanıp siliyordu (QM 02 yatay bölgede ~1/3 kayıp). Artık yalnızca YAN YANA dizili (≤ max(10, 4×genişlik) aralıklı) ≥4 parça yazı/kesikli çizgi sayılıyor; üst %10 şeritte (başlık) eski kural. Sonuç: 02 88→100, 04 80→92, 06 79→89 (06'da yeşil zikzak çizgisi parçaları sahte olarak gelebilir — Adım 3'te silinir); Nora, 03, Binance test, 7 hazır formasyon DEĞİŞMEDİ.
- Kalan: 02'de mavi zikzak çizgisinin geçtiği yerde 2–3 küçük mum hâlâ kaçıyor; devam kısmındaki sahteler silinemiyor; Fotoğraf Oku çerçeveye bağlı.

## 3 Kasım 02:15 — Formasyonu büyük açma (kanallarla) — sürüm 3Kas-02:15
- Kullanıcı: kütüphaneye eklenen formasyon kanal çizgileriyle büyük görülebilmeli; eşleşme sonrası kullanıcı eşleşen görüntüyü elle büyütüp gerçek ekranla gözle karşılaştırmalı.
- Eklendi: tam ekran görüntüleyici (openZoom). Kütüphane kartına dokununca, En Yakın Eşleşmeler'deki küçük resme dokununca ve "🔍 Formasyonu Büyük Aç (kanallarla)" düğmesiyle açılır. İki parmakla büyütme, kaydırma, çift dokunma 2x/sığdır, Sığdır ve ✕. Telefon yan çevrilince yeniden sığdırır.
- Kart çizimi refPreview(ref) fonksiyonuna taşındı (aynı çizim kartta, eşleşme listesinde ve büyük görünümde). Eşleşme listesindeki küçük resim artık kanallı orijinal. Kayıtlı görsel ve Tara DEĞİŞMEDİ.
- 02 USDCHF testi (sürüm 2Kas-07:00 kuralları) hâlâ bekliyor.

## 3 Kasım 02:20 — "Tüm Referansları Sil" güvenliği — sürüm 3Kas-02:20
- Kullanıcı: düğme daha küçük olsun, silmeden önce iki ayrı onay: 1) sağda "Emin misin?" 2) solda "Onaylıyor musun?".
- Uygulama: küçük gri düğme (ortada). Basınca "⚠️ N formasyonun tamamı silinecek" + SAĞDA "1) Emin misin?" + Vazgeç. Ona basınca sağdaki kaybolur, SOLDA "2) Onaylıyor musun?" çıkar; ancak buna basınca silinir. 8 sn işlem yapılmazsa onay kapanır. Tek formasyonun "Sil" düğmesi değişmedi.

## 3 Kasım 02:35 — KURAL DEĞİŞTİ: orijinal, dizilim bozulmadan TEMİZLENİR — sürüm 3Kas-02:35
- Kullanıcı (büyük görünümde ok/yuvarlak/zikzak duruyordu): "Orijinal mum dizimi ve sırası bozulmadan temizlenip kanallar eklensin."
- Yeni kural (2 Kasım kuralının yerine): orijinalle AYNI boyutta beyaz zemin; her mum orijinaldeki yerinde, aynı genişlik/yükseklikte, orijinalden örneklenen rengiyle yeniden çizilir (hzTemizOrj). Ok, yuvarlak, çizgi, yazı, eksen, araç çubuğu düşer. Ölçek/kayma/sıra değişmez; Adım 3'te sahte diye silinen mumlar girmez.
- Nerede: Adım 4 (kanallar temiz orijinal üstünde), kütüphane kartı, eşleşme listesi, büyük görünüm. Adım 3 sahte mum seçimi için ORİJİNALİ göstermeye devam ediyor.
- Kayıt: hazir.temizOrj (PNG) eklendi; hazir.orijinal da saklanıyor. Büyük görünümde "👁 Orijinal ⇄ 🧹 Temiz" düğmesi (yakınlaştırma korunur).
- Eski kayıtlarda temizOrj yok → orijinal gösterilir; temiz hâl için formasyonu Hazırla'dan yeniden geçirmek gerekir.
- Tara/eşleştirme DEĞİŞMEDİ (yine arka plandaki temiz çizimi okur).

## 3 Kasım 02:45 — Tek formasyon silme de iki onaylı — sürüm 3Kas-02:45
- Kullanıcı: tek silinen formasyonlarda da 2 kez onay.
- Kartta "Sil" → SAĞDA "1) Emin misin?" + Vazgeç → SOLDA "2) Onaylıyor musun?" → silinir. 8 sn dokunulmazsa kapanır. (confirm() kaldırıldı.)
- Kullanıcı eski "QM 11-02 23:02" kaydını sildi; temiz hâlle yeniden hazırlanacak.

## 3 Kasım 02:20 — Saat düzeltmesi — sürüm 3Kas-s4
- Kayıt adındaki saat UTC'ydi (3 saat geri: "QM 11-02 23:02" aslında 3 Kasım 02:02). Artık telefonun yerel saati kullanılıyor.
- Sürüm etiketleri saat değil, sıra numarası (3Kas-s4 = 3 Kasım'ın 4. sürümü). Önceki 02:35/02:45 etiketleri yanlışlıkla ileri saat yazılmıştı.

## 3 Kasım 02:25 — İlk temiz-orijinal testi (02 USDCHF) — sürüm 3Kas-s5
- Kullanıcı testi: 47 mum, Adım 4'te 3 kanal, taşma 0; araç çubuğu, QM yuvarlağı, oklar, zikzak temizlendi; mumlar yerinde.
- Düzeltildi: temiz çizimde fitiller telefonda görünmeyecek kadar inceydi (≥ W/300, ≤ aralığın %16'sı); Adım 3 numaraları üst üste biniyordu (adım 2'de hepsi aynı sıraya düşüyordu) → sıra numarası dönüşümlü, aralık en geniş numaraya göre.
- Açık: temiz görüntüde grafiğin altındaki geniş boş beyaz alan (orijinal yükseklik korunduğu için). Kırpılsın mı → kullanıcıya soruldu.

## 3 Kasım 02:27 — Adım 4 dik çizgiler kaldırıldı — sürüm 3Kas-s6
- Kullanıcı: kanal başlangıcını gösteren dik çizgiler gereksiz; diğer formasyonlarda olmayan bir fark "site hata mı" diye güven sorunu yaratır. Kaldırıldı; kanal başlangıcı yalnızca alttaki renkli numarayla gösteriliyor.
- İlke (kullanıcı): ekranda gereksiz/tutarsız görsel öğe olmasın; formasyonlar arasında görünüm aynı olsun.
- 02:28 Karar (kullanıcı): alttaki boş beyaz alan KIRPILMAYACAK. Hâlâ çizim aşamasındayız; diğer formasyonlarda olmayan değişiklik burada da olmasın; ayrıca 02'de aşağı yönlü devam var (boş alan devamın gideceği yer).

## 3 Kasım 02:35 — Adım 3 artık TEMİZ çizimi gösterir — sürüm 3Kas-s7
- Kullanıcı: "Kes ve Temiz Çiz"den sonra sadece kesti; yuvarlak ve oklar duruyordu. (Düğme adı ile ekran çelişiyordu.)
- Adım 3 görüntüsü temiz orijinal (hzTemizOrj, aynı boyut/yer); "👁 Orijinal ⇄ 🧹 Temiz" düğmesiyle orijinale bakılarak sahte mum kontrol edilir. Seçim/numaralar her iki görünümde aynı.

## 3 Kasım (s8) — Numaralar yeniden sırayla
- Sorun: Kesim ekranında ve Adım 3 temiz çizimde numaralar seyreliyordu (25,30,35… / 2,4,6…), aradakiler ancak büyütünce çıkıyordu.
- Kesim ekranı artık ilk açılışta her mum numarası okunacak kadar büyük açılıyor (en sağdan). "Sığdır" tüm görseli gösterir, o zaman numaralar yine seyrelir.
- Adım 3 ekran çözünürlüğünde çiziliyor; mum aralığı ≥ ~15 px, gerekirse yana kaydırılıyor (soldan başlar). Numaralar 1,2,3… iki sıra dönüşümlü. Mum yeri/sırası değişmez, yalnızca orantılı büyütme.
- s9 (kullanıcı düzeltmesi): kesim sayfası ve Adım 3 yine ORİJİNAL fotoğraf hâliyle, tamamı ekran genişliğinde açılır (otomatik büyütme geri alındı). Numaralar sıkışıkta seyrelir; ＋ / iki parmakla büyütünce sırayla görünür.
- s10: 👁 Orijinal düğmesi büyütmeyi sıfırlar, fotoğrafın tamamını orijinal hâliyle gösterir.
- s11 (kullanıcı onayı): numaralar alt şeritte 2–5 sıra üst üste; orijinal (tam) görünümde bile hepsi sırayla. Yazı 11 px, gerekirse 8 px'e kadar küçülür. Kesim sayfası ve Adım 3 aynı.
- s12: Adım 3 her yeni görsel/kesimde TEMİZ çizimle açılır; önceki '👁 Orijinal' seçimi taşınmıyordu (temizlik bozuldu sanılıyordu).
- s13 (okuma, kamera dahil ortak): BOŞLUK DOLDURMA (fillGaps). Küçük gövdeli mumlar (≈3×2 px, soluk fitil) 8 px alan sınırına takılıp atılıyordu → temiz çizimde boşluk. Mum aralığı düzenli olduğu için iki mum arasındaki beklenen boşlukta duran küçük dolu gövde (≥4 px, komşuların fiyat bandında) mum sayılır; sol uçta da bir mum aranır, sağ uçta aranmaz (fiyat ekseni etiketleri). Test: USDCHF QM 100→115 mum (kayıp 11'in hepsi + sağ taraftaki 4 küçük mum); kütüphanedeki 14 görsel ve 2 Binance test görselinde sayı değişmedi.
- s14: Telefonda aynı USDCHF görseli 107 mum okudu (bilgisayar tarayıcısında 115) — iPhone görüntüyü küçültürken küçük mumları daha soluk/ince bırakıyor. Boşluk doldurma genişletildi: beklenen boşlukta 3 px'lik ince doji (3×1), fitiliyle birleşmiş gövde ve komşusuna yapışmış mumun kendi sütunları da mum sayılıyor. Kaba küçültmede (iPhone benzetimi) 111→117. Kütüphane ve Binance test görsellerinde sayı değişmedi.
- s15 (kullanıcı: "temizlik mumları küçültüyor, boyunu kısaltıyor"): Adım 3 temizliği artık mumu YENİDEN ÇİZMİYOR. Her mumun pikselleri orijinalden AYNEN kopyalanıyor (gövde sütun genişliğinde, fitil orta sütunda, gövdeye bağlı olduğu kadar; 2 px boşluk serbest). Ok/yuvarlak/yazı/zikzak atılıyor; uzun yatay çizginin sütundan geçen ince kısmı alınmıyor; mumun üstünden çizgi geçen 1–4 px'lik kesikler mumun kendi rengiyle dolduruluyor. Mum sayısı ve boyutu okumayla aynı kalır.
- s16 (kullanıcı: "dalgalanma çok, sadece 2 kanal çizdi → başarısız"): Kanal bulma (findChannels) artık DALGALARI izliyor. Zikzak dönüş noktaları (formasyon yüksekliğinin %20'si kadar geri dönüş) bulunur; kanal sınırı bir dönüş noktasındaysa ucuz (en az 3 mum), başka yerde eski ölçüt (düz taban/konsolidasyon için). USDCHF QM (55 mum): 2 kanal → 6 kanal (Yatay 1–18, Yükselen 19–29, İnen 30–36, Yükselen 37–43, İnen 44–50, Yükselen 51–55), taşma 0. Kütüphane: LO_07, LO_08, LO_09, SH_01, LO_04 aynı yapı; LO_06'da retest dalgası ayrı kanal oldu (İnen→Yükselen→İnen→Yükselen); LO_05'te ilk iniş ikiye bölündü. Aynı yöntem Tara karşılaştırmasında da kullanılıyor.
- s17 (kullanıcı: "son alan karışık; mesafeli olsun, iniş/çıkış eğilmeden, son mumlara bitişik olmadan"): (1) Aynı yöne giden ardışık kanallar (İnen+İnen, Yükselen+Yükselen) tek düz kanalda birleşir — hem kanal bulmada hem Adım 4 önerisinde; kırık/eğik çizgi yok. (2) Kanal çizgileri gövdeden değil en tepedeki/en dipteki mumun FİTİL ucundan + %20 pay. (3) Kanal genişliği en az formasyon yüksekliğinin %15'i. Kütüphane: Kahve Fincanı'nda iki yükselen kanal tek kanal oldu; LO_05 yeniden 3 kanal.

## ⭐ ASIL HEDEF (3 Kasım, kullanıcı) — karşılaştırmanın amacı
- Hedef bölgesi SON MUMUN (kesim mumunun) yönüne ve ZAMAN AKIŞINA bağlıdır; kesimden başlayan akış takip edilir.
- Son mum hangi yöne gidiyorsa (ör. kırmızı → aşağı) kanal o yönde %20 uzar; bu uzantı = beklenen hedef bölgesi.
- Karşılaştırmada (Tara) beklenen hedef bu yöndedir. Kodlama ayrıntıları kullanıcıyla netleştirilecek (uzunluk ve eğim).
- s18 ⭐ HEDEF KANALI (Adım 4): kesim mumundan başlar, yönü SON 3 MUM belirler (kesim "hareket başı + 2 mum" olduğu için; kullanıcı: "son mumlar gidilecek yönü tayin edecek şekilde kesiyorum"). Boyu formasyonun %20'si kadar mum (55 mum → 11). Eğimi formasyonda bu yöne giden en son kanalın eğimi (yoksa son 3 mumun eğimi, kanalların ortalama dikliğinin 1,5 katıyla sınırlı). Genişliği son kanal kadar. Yeşil (yukarı) / kırmızı (aşağı) taralı alan + "🎯 Hedef". Kaydedilen formasyona hazir.hedef olarak giriyor. Sıradaki iş: Tara karşılaştırmasında bu hedefi kullanmak.
- s19 (kullanıcı: "son seçilen mumlara göre yön tayini; kanallar son mum yönüne göre %20 uzasın; karşılaştırmada bu yöne göre seçim"): DENEME A. Tara karşılaştırmasında hedefi kaydedilmiş formasyonlar için grafiğin (kamera/fotoğraf) SON 3 MUMUNUN yönü, formasyonun hedef yönüyle aynı olmalı; ters ise formasyon ELENİR ("❌ Yön ters"). Uyuyorsa sonuçta "🎯 Hedef: ▲/▼ • sonraki N mum" yazar. Yön ölçütü kesimdeki ve kameradaki son 3 mum için aynı fonksiyon (sonYon). Kütüphane kartı/büyük görünümde hedef alanı da çizilir. Hedef yalnızca s18+ ile kaydedilen formasyonlarda var (eskiler yeniden kaydedilmeli). Site kesim önerisi değişmedi (hareket başı + 2), kullanıcı kararsız kalırsa alternatif.
- SONRAKİ DENEME B: sitenin kesim önerisine göre aynı test.
- s20: Adım 3 tuvali kutu genişliğine tam oturuyor. Kutu gizliyken genişlik ölçülemiyor (330 varsayılıyordu); telefonda kutu daha dar olduğu için sağdaki son mumlar (49–55) ekran dışında kalıyor, kesim bozulmuş gibi görünüyordu. Kesimin kendisi doğruydu.
- s21 (kullanıcı: "hedef çok uzun, formasyonla alakasız; kesimdeki son mumun uzunluğu kadar"): hedef alanı boyunca toplam iniş/çıkış = kesim mumunun boyu (fitil ucundan fitil ucuna). Yön yine son 3 mum, boy yine formasyonun %20'si kadar mum.
- s22 (kullanıcı: "son 2 mum belirlesin"): hedef alanının kalınlığı = son 2 mumun kapladığı yükseklik (en üst fitil ucu → en alt fitil ucu); son kanalın genişliği artık kullanılmıyor. Hedef: yön son 3 mum, eğim kesim mumu boyu, kalınlık son 2 mum, uzunluk formasyonun %20'si.
- s23 (kullanıcı): Formasyon Hazırla'da görsel seçilince ÖNCE yön sorulur (LO ▲ long / SH ▼ short; hazır kütüphanede dosya adından). Seçilen yön üstte görünür ve Adım 5'teki yön kutusuna yazılır. Kesimden sonra (Adım 3 ve 4) son 3 mumun yönü seçimle karşılaştırılır: uyuyorsa '✅ Yön uyumlu', çelişiyorsa '⚠️ Çelişki … kesimi kontrol et ya da yönü değiştir' uyarısı; yön kutusu değişince uyarı yenilenir. Engellemez, devam edilebilir.
- s24: Uyarı testi başarılı (LO seçip 55'te kesince '⚠️ Çelişki' çıktı). Adım 4'te art arda iki İnen kanal görüldü: birleştirme okuma koordinatlarına göre yapılıyordu, ekrandaki (orijinal koordinatlı) kanallar farklı yön verebiliyordu. Artık ikisine göre de birleştiriliyor.
- Kullanıcı (3 Kasım): taban/fiyat aralığı ayrıntısı şimdilik gereksiz; öncelik BİTMİŞ formasyonların eşleştirilmesi. Taban kanalı ayırma önerisi rafa kaldırıldı.

## Yol haritası (3 Kasım, kullanıcı)
1. Diğer formasyonları kütüphaneye ekle (yön sorusu → kesim → kanallar + hedef → kaydet); hata çıkarsa düzelt.
2. Hepsi hatasız yüklenince: Binance'ten çekilen orijinal resmi kütüphaneye ekle, sitenin onu bulup karşılaştırmasını dene.
3. Bu eşleşme oranı = ilk analiz yeteneği sonucu.

## Kontrol edilecek (3 Kasım) — temizlik: koyu kırmızı zikzak çizgisi
- BTC/USD 1h QM (TradingFinder, Head and Shoulders) görselinde orijinaldeki KOYU KIRMIZI zikzak çizgisi mum rengine benzediği için temizlikte tamamen silinmedi; ilk tepenin yanında ve dipte ince kahverengi çizgi parçaları kaldı. Çizim benzerliği ~%85.
- Olası çözüm: koyu/kahverengi kırmızı (düşük parlaklık) pikselleri mum kırmızısından ayırmak; mum sütununun dışındaki çapraz ince çizgileri almamak.
- Not 2 (aynı sorun): BTC/USDT 5m QM (TFlab/TradingFinder, Binance) — tepenin solunda koyu kırmızı zikzak parçası kaldı; yoğun 5 dk grafikte birkaç minik mum silik. Çizim benzerliği ~%88.
- Not 3 (aynı sorun, YEŞİL): WTI 1h QM (TFlab, LO) — yeşil zikzak parçaları ilk düşüşün üstünde ve 21 Şubat tepkisinin yanında kaldı. ~%85.
- ETKİ: kalıntılar yalnızca kütüphane GÖRÜNTÜSÜNDE (piksel kopya). Karşılaştırma mum verisinden yeniden çizilen temiz görüntüyle yapılır → kalıntı girmez. Tek risk: zikzak mumun üstünden/altından geçerse fitil uzun ölçülür → kanal (fitil ucuna göre) biraz genişler, %20 kuralı az gevşer.
- ÇÖZÜM (tüm formasyonlar yüklendikten sonra tek seferde): mum renginde (kırmızı VE yeşil) çizilmiş çapraz ince çizgileri hem okumada hem temizlikte ayıkla. Düzeltmeden sonra formasyonlar yeniden kaydedilmeli.
- 5 formasyon yüklendi. Çizim benzerlik oranları: GBPUSD QMR (LO) ~%90, USDCHF QM (SH) ~%92, BTC/USD 1h QM (SH) ~%85, BTC/USDT 5m QM (SH) ~%88, WTI 1h QM (LO) ~%85 → ortalama ~%88.
- s25 ZİKZAK AYIKLAMA (yalnızca temizlik; okuma/kamera DEĞİŞMEDİ). Yedek: dal `yedek-s24-dal` (geri dönüş için).
  Kural: mum pikseli, mumun kendi renginin zemine doğru tonları üstünde olmalı (renk uzaklığı < 48); zikzak/gösterge çizgileri (koyu kırmızı, saf yeşil) farklı tonda → alınmaz. Gövde satırlarında yalnızca gövde genişliği (+1 px). Fitil dik olmalı (aynı sütunda üst/alt komşu). İnce gövdeli mumlar için görselin genel mum rengi de kabul.
  Kontrol 1 (görsel, 5 formasyon): BTC 1s/5dk koyu kırmızı ve WTI yeşil zikzak parçaları büyük ölçüde gitti; gövdeler bozulmadı (ilk denemede küçük gövde ve doji kayboluyordu, düzeltildi; eşik 32/24 gövdeleri boşaltıyordu, 48 seçildi).
  Kontrol 2 (tam akış, 5 formasyon + 7 kütüphane + 2 Binance testi): mum sayısı, kanallar, hedef yönü 14/14 AYNI; kütüphane ve Binance temiz görselinde piksel farkı %0, Binance fotoğrafında %-2 (görsel olarak aynı); zikzaklı görsellerde %-0,1…-4,6 (silinen = zikzak).

## ▶️ KALDIĞIMIZ YER (3 Kasım 05:00) — buradan devam
- Site sürümü: 3Kas-s25. Geri dönüş yedeği: dal `yedek-s24-dal` (zikzak düzeltmesinden önceki hâl).
- Kütüphanede 5 formasyon var (GBPUSD QMR LO, USDCHF QM SH, BTC/USD 1s QM SH, BTC/USDT 5dk QM SH, WTI 1s QM LO); çizim benzerliği ort. ~%88.
- SIRADAKİ ADIMLAR:
  1. s25 temizliğini telefonda kontrol et (BTC ve WTI'de zikzak parçaları gitti mi).
  2. Beğenilirse 5 formasyonu yeniden kaydet (kartlardaki temiz görüntü kayıt anından geliyor).
  3. Binance'ten çekilen orijinal resmi kütüphaneye ekle → sitenin bulup karşılaştırmasını dene → eşleşme oranı = ilk analiz sonucu.
- Bekleyen / sonraya: kesim önerisi kullanıcının kesiminden 1–2 mum erken (öneri olduğu gibi kalacak); hedef alanının yüksekliği gerçekleşen hareketten kısa (ileride devam mumlarıyla ölçülecek); dip/taban kanalı = profesyonel aşama.
- s26: sürüm sayfanın en üstünde (başlığın altında, sarı) ve Formasyon Hazırla başlığında görünüyor — telefonda eski sürüm açılıp açılmadığı kolay kontrol edilsin. Kod değişikliği yok.

## s26 yeniden yükleme — bulunan hatalar (3 Kasım 06:43)
1. MUM BİRLEŞMESİ (asıl sorun, BTC/USDT 5dk): görselde ~153 mum var, site 97 okudu. Okuma görseli 502 px genişliğe küçültüyor; 153 mum için mum aralığı ~3 px → yan yana mumlar tek kutu oluyor (kesim ekranında 84, 87–90 kutuları 2 mumu kapsıyor). Diğer görseller (~100 mum) sorunsuz. Okuma kodu kamera ile ortak → çözüm kullanıcı kararı bekliyor (seçenekler: kütüphanede ~100 mumdan sık görselleri kırpmak / okuma çözünürlüğünü artırmak).
2. Kutular gövdeden büyük (WTI kesim ekranı): bazı kutular fitili de kapsıyor, bir doji (+) kutusuz. Aynı düşük çözünürlük etkisi; kanallar fitil ucuna göre çizildiği için eşleştirmeye etkisi küçük.
3. BTC 5dk temiz çizimde tepenin solunda koyu kırmızı zikzak parçası hâlâ var (s25 açık tonlu kenar piksellerini tam ayıklamıyor; mum birleşmesiyle de ilişkili olabilir).
4. Adım 4 numara şeridinde kanal sınırı numaraları normal numaraların üstüne biniyor ("1920", "4041", "2323"). Yalnızca görüntü.
- s27 NET TEMİZLİK (yalnızca temizlik; okuma/kamera/kanallar DEĞİŞMEDİ). Yedek: dal `yedek-s26-dal`.
  Mumun yeri ve boyu orijinal piksellerden (gövde, gövde genişliğinin %60'ı dolu satırlar boyunca; çizgi kesikleri atlanır), rengi grafiğin tam mum rengiyle DÜZ boyanır: gövde dolu dikdörtgen, fitil tek renk çizgi. Renkli kutu altındaki soluk mumlar net çıkar. Rengi grafiğin mum renginden çok farklı "mum" (zikzak/gösterge çizgisi) çizilmez. Okumada birleşmiş yan yana gövdeler boş sütundan ayrı çizilir.
  Kontrol 1 (görsel): GBPUSD pembe kutu altı mumlar net; BTC 1s/WTI zikzak parçaları gitti; USDCHF, Binance fotoğrafı, LO_09, SH_01 orijinalle aynı ve net.
  Kontrol 2 (tam akış, 14 görsel): mum sayısı, kanallar, hedef 14/14 AYNI.
  Kalan (okuma kaynaklı, temizlik değil): BTC 1s'te zikzak üstünde sahte bir kırmızı "mum" okunuyor (temizlikte çizilmiyor ama veride var; yanındaki küçük yeşil mum yerine geçmiş); BTC 5dk birleşme → kırpma kararı.
- s28 (kullanıcı: "kanallar tepe/dipte kesişiyor ve uzuyor; görselde kesişme olmasın; %20 pay yeter, uzama payı genişletiyor"). Yedek: dal `yedek-s27-dal`.
  Kanal çizgileri yalnızca kendi mumları üzerinde (±0,45 mum; eskiden ±0,6 → komşu kanalla kesişiyordu). Hedef alanı son kanal çizgisinin bittiği yerden başlar. "En az %15 genişlik" kuralı kaldırıldı: kanal = en uç fitiller + %20 pay (hem görüntü hem karşılaştırma).
  Kontrol: 4 formasyonda kanal bölümleri aynı; yalnızca BTC 1s 44–48 kanalı daraldı (49→35, %15 kuralı yalnız orada devredeydi). Kendi grafiğiyle eşleşme 55/55, 55/55, 61/61, 63/63; aynı grafiğin başka bölümleri 0 geçiş (eleme seçici).

## ▶️ YARIN (4 Kasım) — buradan başla
1. Sayfayı ?v=28 ile aç, başlık altında "sürüm 3Kas-s28" olduğunu doğrula.
2. Kütüphaneyi sil, 5 formasyonu yeniden yükle (BTC 5dk'yı 10:00–16:00 arası kırp). Her biri için çizim benzerlik skorunu değerlendir (önceki ort. ~%88).
3. Hata çıkarsa düzelt (her değişiklikten önce yedek dalı, 2 kez kontrol).
4. Binance denemesi: Binance'ten çekilen resimle karşılaştırma → eşleşme oranı = ilk analiz sonucu.
- Bekleyen (en sona): siteye giriş koruması. Kullanıcı PIN değiştirmede Gmail onayı istiyor. Seçenekler: (1) PIN + Firebase e-posta onayı, (2) Cloudflare Access — her girişte Gmail'e kod, PIN gereksiz, gerçek koruma (önerilen). Kütüphane + Binance testi bittikten sonra karar verilecek. Eski not: Seçenekler: basit PIN ekranı (kolay, ama depo herkese açıksa kod okunabilir; kütüphane zaten yalnızca telefonda) / gerçek koruma için Cloudflare Access vb. Kullanıcının kararı bekleniyor.
- Açık küçük hata: Adım 4 numara şeridinde sınır numaraları üst üste biniyor.

- s29 (kanalları iniş+yatay diye bölme + çizgi kırpma) denendi; kullanıcı beğenmedi: "s28 daha sade ve görsel, karşılaştırma için avantajlı; s29 karmaşık". Bölme GERİ ALINDI.
- s30 (kullanıcı: "s28'e dön, yalnızca kanal çizgileri üst üste kesişmesin diye boylarını kısalt"). Yedek: dal `yedek-s28-dal` (s28'in tam hâli).
  Kanal bölümleri, eğimler, %20 pay, taşma hesabı, karşılaştırma s28 ile AYNI. Tek fark çizim: kanal çizgisi kendi mumlarının en üst/en alt fitilinden %20 paydan ileri gitmez, dik kanalda o sınırda kesilir (kanalUc/kanalCizgi; Adım 4 ve kütüphane kartı). Eski kayıtlar (yUst/yAlt yok) kırpılmadan çizilir → formasyonlar yeniden kaydedilmeli.
- s30 telefonda onaylandı (3 Kasım 21:14): "şimdilik süper, karşılaştırma yapınca daha net değerlendirilecek". Kanal çizimi bu hâliyle kalıyor.
- SIRADAKİ: kalan formasyonları s30 ile yeniden kaydet → Binance resmiyle karşılaştırma → eşleşme oranı = ilk analiz sonucu.
- s31 (kullanıcı: "aynı paralelde uzanan üst/alt kanal çizgileri aynı boyda olmalı"; seçenekler: ikisi uzun / ikisi kısa / ORTALAMA → ortalama seçildi). Yedek: dal `yedek-s30-dal`.
  Her kanalda üst ve alt çizginin s30 kırpma uçları hesaplanır, ortalaması alınır; iki çizgi de bu ortak aralıkta çizilir. Kanallar, %20, karşılaştırma DEĞİŞMEDİ (yalnız çizim).

## 📋 YAPILACAKLAR — sıra (3 Kasım 21:34, kullanıcı)
1. Kamera testi + Binance testi (karşılaştırma ve eşleşme oranı).
2. ⏭️ BU TESTLERDEN SONRA İLK KONTROL: kütüphane görsellerinde MUM BİRLEŞMESİ. (Kullanıcı 21:35: "kütüphane için şimdilik büyük sorun değil" — düşük öncelik.)
   - Neden (bulundu): site resmi 502 px'e küçültüyor; sık mumlu görsellerde (~110+ mum) gövde 2 px, boşluk 0–1 px. Ayırma kodu (splitWideBodies) yalnızca gövde ≥3 px (merdiven bölme ≥4 px) iken çalışıyor → devreye girmiyor. Örnek: kesim ekranında 83, 84, 88, 90, 93 kutuları 2 mum.
   - Kullanıcı kararı: Binance/kamera okuması ve karşılaştırması yeterliyse, kütüphane görselleri için KAMERA OKUMASI DEĞİŞTİRİLMEYECEK (kütüphane düzenlemesi bir kez yapılır, kamera okuması sürekli kullanılır). O zaman çözüm kütüphane tarafında: görseli ~80–90 muma kırpmak.
   - Kamera da yetersiz kalırsa: sık mumda daha yüksek çözünürlükte okuma düşünülür (yedek + 2 kez kontrol, kullanıcının orijinal görseliyle test).
3. Bekleyen (en sona): siteye giriş koruması (PIN + Gmail onayı / Cloudflare Access).
- s32 BINANCE TELEFON FOTOĞRAFI — TEMİZLİKTE YEŞİL MUMLAR SİLİNİYORDU (3 Kasım 21:53, kullanıcı: "sorun nerede başladı, bul"). Yedek: dal `yedek-s31-dal`.
  Sorun okumada (Adım 2) DEĞİL, temizlikte (Adım 3, hzTemizOrj) başladı: s25/s27 zikzak ayıklaması gövdenin en koyu tonunu (Bb) grafiğin genel mum rengiyle karşılaştırıyordu. Fotoğraftaki moire çizgileri yeşil gövdelerin en koyu pikselini (0,50,8) genel yeşilden (23,93,67) 70+ uzaklaştırdı → tüm yeşil mumlar "zikzak" sanılıp çizilmedi. Kırmızılar koyu bordo çıktı ama kaldı.
  Düzeltme: mum ancak gövdenin ORTANCA rengi de genel renkten uzaksa atılır. Kontrol: kullanıcının fotoğrafında tüm mumlar geri geldi; BINANCE_TEST foto/temiz + 7 kütüphane görselinde temiz çizim piksel farkı 0 (değişiklik yok). Okuma, kanallar, kamera DEĞİŞMEDİ.
  Not: kanallar (Adım 4) zaten okuma verisinden hesaplanıyordu, yalnız arka plandaki temiz görüntü eksikti. "⚠️ Çelişki" uyarısı kesim 42'den (sağ kenardaki yarım mum, son mumlar ▼) geliyordu; site önerisi kesim 18.
- Kullanıcı (3 Kasım 22:03): kütüphaneye bazen formasyonları TELEFONLA ÇEKİP yükleyecek; ayrıca EKRAN GÖRÜNTÜSÜ testi de yapılacak → temizlik/okuma her iki kaynakla (telefon fotoğrafı + ekran görüntüsü) test edilmeli.
- s33: Eşleşme kartında yazılar fotoğrafın ALTINDA (yanda ekrandan taşıyordu). Yalnız görünüm. Yedek: `yedek-s32-dal`.
## İLK BİNANCE TESTİ (3 Kasım 22:10) — sonuç %84
- Kullanıcı Binance BTC fotoğrafını (36 mum) kütüphaneye ekledi, aynı grafiği kamerayla (2x) taradı: kamera 35 mum, en iyi eşleşme LO QM %84 (kanal profili), şekil aynı: Yükselen → İnen → Yükselen → Yatay. Kullanıcı: "aynı grafik, 95 üstü olmamalı mı?"
- Ölçüm (sitenin kendi koduyla): aynı fotoğraf ↔ kendisi %100; aynı grafiğin başka açıdan fotoğrafı %89; baştan/sondan 1 mum eksik %88–89; kamera (bulanık, 35 mum) %84.
- Neden: (1) %20 kanal testi ÇALIŞMADI — kamera 35 < formasyon 36 mum → "az mum", skor kanal profiline düştü. Formasyon ekranın tamamı olduğu için kamera (kenar payı) hiçbir zaman tüm mumları göremiyor. (2) Kanal profili karşılaştırması 1 mumluk kaymaya ve açı farkına hassas (her biri ~%10 düşürüyor).
- Önerilen (kullanıcı onayı bekliyor): A) kamera formasyonun en az ~%85'ini görüyorsa %20 testi sağdan hizalanarak çalışsın (eksik baş mumlar atlanır); B) kanal profili ±1 mum kaymayı tolere etsin. Sonra aynı grafik 95+ beklenir; FARKLI grafiklerin skorunun yükselmediği de kontrol edilecek.
- s34 SOLDAN EKSİLTME (kullanıcı onayı 22:34; "sağ taraf akış için gerekli, kesilmez; eşit görüntü için soldan mum düşülür"). Yedek: `yedek-s33-dal`.
  kanal20Kontrol: kamera formasyondan az mum görürse (en fazla formasyonun %15'i eksik) kameranın mumları formasyonun SON mumlarıyla sağdan hizalanır (son mum = kesim mumu); görülemeyen baş mumlar atlanır, her mum kendi %20 kanalında kontrol edilir. Temiz çizim formasyonun yerleşimiyle yapılır (hzCleanDraw(list,nTop,off)). %15'ten fazla eksikse yine "az mum". Sonuçta "(soldan N mum düşüldü)" yazar. Fotoğraf, bezik/kütüphane hazırlama, kamera okuması DEĞİŞMEDİ.
  Kontrol (Binance BTC fotoğrafı = formasyon, 36 mum): aynı %100; başka açı %98; 1 eksik %100 (önce "az mum"); başka açı 1 eksik %98; 3 eksik %100; 6 eksik → az mum; ilk fotoğraf (farklı an) %79. FARKLI grafikler (LO_04, LO_09, SH_01): %48–56 → %80 eşiğinin altında, elenir (seçicilik korunuyor).
- ⏸ Kullanıcı ara verdi; s34 telefonda sonra denenecek (aynı Binance grafiği kamerayla Tara → beklenen 95+).

## ✅ BİNANCE TESTİ 2 (4 Kasım 02:58) — s34 başarılı
- Formasyon: Binance BTC iPhone fotoğrafı (2x), 41 mum, LO QM 11-04 02:42.
- Sitede 2x tarama: 26 mum → "az mum" (%73). Neden: site kamerası video (16:9) açıyor, iPhone fotoğrafı 3:4 → sitenin 2x'i yatayda fotoğrafın ~%70'ini görüyor. iPhone 2x ≠ site 2x.
- Sitenin önerisiyle 1x (formasyon 41 > 33): 2 deneme → %97 (45 mum algılandı, %20 kanal 40/41, hareket %96) ve %90 (60 mum, 40/41, hareket %79). Hedef ▼ aşağı, son mumların yönü uyuyor. İlk analiz sonucu: aynı grafik %90–97.
- Fark: 60 mumlu karede (grafik dışı alan, tarih/gösterge yazıları kadraja girmiş) mumlar küçülüyor → hareket uyumu düşüyor. Kadraj grafiği doldurursa sonuç daha iyi.
- Karar: kamera 3:4 değişikliği ŞİMDİLİK YAPILMADI (sitenin 1x önerisi sorunu karşılıyor). Not: 33 eşiği sitenin kendi kamerasına göre; iPhone fotoğrafıyla hazırlanan formasyonlarda site önerisine uyulmalı.
- s35 (kullanıcı: "kullanıcı çektiği kareyi görmek istiyor; Tara'dan sonra kamera canlıya dönüyor"). Yedek: `yedek-s34-dal`.
  Sonuç kartında "📷 Taranan kare": Tara'nın okuduğu kare (yeşil alan, tam çözünürlük) kalıcı gösterilir. Karşılaştırmaya giren mumlar renkli kutulu, dışarıda kalanlar gri kesikli, pencere başı mavi dikey çizgi. Dokununca büyük görünümde açılır (iki parmakla büyütme). Okuma/karşılaştırma DEĞİŞMEDİ.
- s36 (kullanıcı: "Tara'ya basınca kare kamera ekranında kalsın; Tara düğmesi DEVAM olsun, basınca canlıya geçsin"). Yedek: `yedek-s35-dal`.
  Tara sonrası kare kamera alanında okunan kutularla DONUK kalır, düğme "▶️ Devam" olur; basınca canlı görüntü ve sensör devam eder, düğme yine "🧠 Tara". 1x/2x seçimi ve fotoğraf modundan çıkış da canlıya döndürür. Okuma Tara anındaki karede yapılır (değişmedi); donukken yalnız canlı sensör durur, kamera akışı ve kare tamponu çalışır. Sonuç kartındaki "📷 Taranan kare" (s35) de kalıyor.
- s36 telefonda TEST EDİLDİ (4 Kasım 03:11): donuk kare + "▶️ Devam" + sonuç kartındaki "📷 Taranan kare" (53 mum, son 41 karşılaştırıldı) çalışıyor.
- s37: iPhone'da sayfa kaydırılınca (adres çubuğu → resize) donuk karedeki mum kutuları siliniyordu; artık yeniden çiziliyor. Yedek: `yedek-s36-dal`.
## ⭐ İLK HEDEF GERÇEKLEŞMESİ (4 Kasım 03:11)
- Formasyon LO QM 11-04 02:42 (41 mum), hedef ▼ aşağı, sonraki 8 mum. 03:11'de (15 dk grafik, ~2 yeni mum) büyük kırmızı düşüş mumu geldi → hedef yönü TUTTU.
- Aynı anda skor %82'ye düştü (39/41, hareket %61; önce %90–97): yeni mumlar sağa eklendiği için son 41 mumluk pencere formasyondan 2 mum kaydı. Bu beklenen davranış: site formasyonun ŞİMDİ bitip bitmediğini ölçüyor; formasyon geçtikçe skor düşer.
- Fotoğraf Oku testi (4 Kasım 03:20): 1x 38 mum → LO %68 (soldan 3 düşüldü, hareket %43); 2x 37 mum → LO elendi, en üstte SH 21:15 %46. Neden: grafik 02:42'den sonra 4–5 mum ilerledi (hedef ▼ gerçekleşti), pencere kaydı. Okuma sağlıklı (moire'ye rağmen mumlar ayrı).
- s38: fotoğraf modunda kaydırınca (iPhone resize) mum kutuları siliniyordu, canlı sensör olmadığı için geri gelmiyordu → artık son çizilen kutular yeniden çiziliyor. Yedek: `yedek-s37-dal`.
- s39 (kullanıcı: "Tara doğrudan Fotoğraf Oku gibi iPhone kamerasına bağlansın, çerçeve yine olsun"; öncelik: canlı veride en net mum okuma). Yedek: `yedek-s38-dal`.
  Tara → iPhone'un kendi kamerası açılır (capture=environment, galeri yok; tam 3:4 sensör, iPhone odağı) → fotoğraf kamera alanında yeşil çerçeveyle gösterilir, mumlar kutulanır → otomatik karşılaştırma → düğme "▶️ Devam" → basınca canlı kameraya dönülür. Canlı görüntü nişan almak için kalır. Fotoğraf Oku (galeri seçeneğiyle) aynen duruyor; ikisi aynı işleyişi (fotoIsle) kullanır. Okuma/karşılaştırma DEĞİŞMEDİ.
  Not: Safari'de sitenin çerçevesi iPhone'un kendi kamera ekranının İÇİNE çizilemez; çerçeve çekimden sonra sitede görünür.
  Test (tarayıcı): Tara fotoğrafı → 36 mum, sonuç kartı + Taranan kare, düğme Devam, hata yok.
  Sonra: 1x/2x çekim önerisi eşiği (33) sitenin dar video kamerasına göreydi; iPhone kamerasıyla yeniden ölçülmeli.
- s39 GERİ ALINDI (kullanıcı 03:54: "bence olmadı, s38'e geri dön"). Site yeniden s38 (Okuyucu.html = 0b2ea24). s39 dalda saklı: `yedek-s39-dal`.
  s39 telefonda: Tara → iPhone kamerası → 35 mum, SH %52; fotoğraf çerçevede solda geniş beyaz alanla küçük göründü (grafik bulma kutusu alt yüzde yazılarını da alıp dikeyde uzadığı için genişlik daraldı; aynı sorun Fotoğraf Oku'da da var).
- s40 (kullanıcı: "sıra net olsun: resim çek → mum sayımı → kanal içine al ve görsel sun → karşılaştırma sonuçları alt alta oranlarıyla"). s38 üzerine (s39 yok). Yedek: `yedek-s38b-dal`.
  Sonuç ekranı üç kart: 📷 1. Çekilen Grafik (mum sayımı + taranan kare: okunan mum kutuları, grafiğin KENDİ kanalları kütüphane Adım 4 yöntemiyle — en uç fitiller + %20 pay, kesişmeyen, üst/alt aynı boy — ve kanal listesi "Yükselen (1–5) → İnen (6–8) …"); 🎯 2. En Yakın Formasyon; 📋 3. Tüm Karşılaştırmalar (artık ilk 5 değil, kütüphanedeki TÜM formasyonlar alt alta, elenenler dahil). Okuma/karşılaştırma DEĞİŞMEDİ.
- s41 (kullanıcı): "🧪 Çekilen Resim (geçici test)" bölümü ve Test Görüntüsü Kaydet sitede GİZLENDİ; kod duruyor. Geri açmak için Okuyucu.html'de TEST_GORUNUR=true. Yedek: `yedek-s40-dal`.
- s42 (kullanıcı: "Referans Formasyon Ekle'yi kaldır; ekran görüntüsü de kamera fotoğrafı da diğer düğmelerle eklenir"): düğme GİZLENDİ (kod duruyor, id=refBtn). Kütüphaneye ekleme yalnızca Formasyon Hazırla → Görsel Seç (bezik kuralına uygun). Fotoğraf Oku tam genişlik. Yedek: `yedek-s41-dal`.
  Sitede kalan iki yol: KARŞILAŞTIRMA = Tara (canlı) / Fotoğraf Oku; KÜTÜPHANEYE EKLEME = Formasyon Hazırla → Görsel Seç. (iPhone menüsü — Fotoğraf Arşivi / Fotoğraf Çek / Dosyayı Seç — tüm resim düğmelerinde aynı.)
- s43 (kullanıcı: "Kütüphane başlığı aç; basınca 2 düğme: Görsel Ekle (fotoğraf arşivi/dosya) + Fotoğraf Tara; ikisi de kütüphane için; üstteki formasyon hazırlama yazısı kalksın"). Yedek: `yedek-s42-dal`.
  Formasyon Hazırla kartı → "📚 Kütüphane ▾" düğmesi (kapalı açılır). İçinde: 🖼️ Görsel Ekle (arşiv/dosya) + 📷 Fotoğraf Tara (capture=environment, doğrudan iPhone kamerası) + hazır kütüphane listesi. İkisi aynı akış (hzGorselIsle → yön sorusu → kesim → temizlik → kanallar → kaydet). Açıklama yazısı kaldırıldı. Test: iki düğme de 52/36 mum okuyup Adım 2'yi açtı, hata yok.
  Not: iPhone, "Görsel Ekle" menüsünde "Fotoğraf Çek" seçeneğini de gösterir (Safari bunu gizlemeye izin vermiyor).
- s44 (kullanıcı): çekim önerisi metni sadeleşti: "1x: 33 ile 90 mum arası formasyonlar • 2x: kısa formasyonlar (33 mumdan az)" + kütüphanedeki en uzun formasyona göre öneri + seçimin. Eşik (33) ve 1x/2x seçimi DEĞİŞMEDİ. Yedek: `yedek-s43-dal`.
- s45 (kullanıcı): çekim önerisine "🖼️ Fotoğraf Oku: iPhone'da 1x seç" satırı eklendi. Yedek: `yedek-s44-dal`.
- s46 (kullanıcı): "3. Tüm Karşılaştırmalar" başlığı → "3. Karşılaştırma Sonuçları". Yedek: `yedek-s45-dal`.
- s47 (kullanıcı): 🖼️ Formasyon Kütüphanesi (kayıtlı formasyon kartları) ana ekranda GİZLİ, 📚 Kütüphane açılınca görünür/kapanınca gizlenir. 📋 3. Karşılaştırma Sonuçları yalnızca karşılaştırma (Tara/Fotoğraf Oku) yapınca görünür. Test: başlangıçta ikisi gizli, Kütüphane aç/kapa çalışıyor, karşılaştırma sonrası sonuçlar görünüyor. Yedek: `yedek-s46-dal`.

## ▶️ KALDIĞIMIZ YER (4 Kasım 05:36) — site sadeleşti (s47), kullanıcı memnun
- Ana ekran: kamera + 1x/2x + Kaydet + 🧠 Tara (kare donar → ▶️ Devam) + 🖼️ Fotoğraf Oku + çekim önerisi.
- Karşılaştırmadan sonra: 📷 1. Çekilen Grafik (mum sayımı + kanallar) → 🎯 2. En Yakın Formasyon → 📋 3. Karşılaştırma Sonuçları (hepsi alt alta).
- 📚 Kütüphane (kapalı): 🖼️ Görsel Ekle / 📷 Fotoğraf Tara → yön → kesim → temizlik → kanallar+hedef → kaydet; kayıtlı formasyonlar burada.
- Gizli ama kodda duran: Test Görüntüsü (TEST_GORUNUR), Referans Formasyon Ekle (refBtn).
- SIRADAKİ ADAYLAR: (1) QM yapı kontrolü (H/HH/L/LL dönüş noktaları, mum sayısı ve tempodan bağımsız) — kullanıcı onayı bekliyor; (2) fotoğrafta grafik bulma kutusunun alt yüzde yazılarını almaması; (3) kütüphaneye yeni formasyonlar ekleyip seçicilik/hedef testleri; (4) en sona: giriş koruması.
## TEST 1 — OKUMA DOĞRULUĞU (4 Kasım 05:40, BTC 15dk, 1x)
- Elle sayım (iPhone fotoğrafı): 50 mum, renk dizisi KYYYKYYKKKYYKKKYKYKKYKYYYYYYYYKKKYYKYKKKKKYKYKYKKK (K=kırmızı, Y=yeşil).
- Site, aynı fotoğraf (Fotoğraf Oku yolu): 50 mum, renk dizisi BİREBİR AYNI (50/50).
- Site, canlı Tara: 51 mum (canlı kare biraz daha geniş → sol kenarda yarım bir mum fazladan; sıra 1 kaymalı aynı). Canlı karede kutular bulanıklıktan büyük/iç içe, en riskli yer dipteki yan yana 3 büyük mum (kırmızı-yeşil-kırmızı) — yine de ayrı sayıldı.
- Karşılaştırma: en iyi LO QM 21:18 %40 "az mum (51/71)" — kütüphane formasyonu 71 mum, kadrajda 51 → %20 testi çalışmadı (en az 61 gerekir). Okuma doğru; sorun formasyon/kadraj uzunluk farkı.
- s48 (kullanıcı: "kamerada üst ve alt iki paralel kılavuz çizgi; grafik bu arasına gelsin, sadece iki çizgi"). Yedek: `yedek-s47-dal`.
  1) Kamera alanında ızgara ve yeşil dikdörtgen yerine yalnızca İKİ YATAY YEŞİL ÇİZGİ (üst %12, alt %80; SCAN_UST_CIZGI/SCAN_ALT_CIZGI). Okuma yalnızca iki çizgi arasından; tarih/gösterge düğmeleri/yüzde satırı dışarıda. Yazılar ("Grafiği iki çizgi arasına al", "ALGILANAN") üst çizginin üstünde.
  2) Fotoğraf Oku: grafik bulma (findChartBox) boş satırla ayrılmış ince şeritleri (yüzde satırı vb.) atıyor. Test: alta "-5,14% / 18,33%" yazılı fotoğrafta s47 → 58 mum (6 sahte), s48 → 52 (doğru). Diğer 6 fotoğrafta mum sayısı ve renk dizisi AYNI (50/50 dahil).
  Not: kamera alanının dikey okuma bandı daraldı (%94 → %68); canlı Tara telefonda denenecek.
- s48 telefonda (06:03, canlı Tara 1x): iki çizgi çalışıyor — alttaki tarih/gösterge/yüzde satırları dışarıda, oradan sahte mum yok. 58 mum algılandı; en iyi SH QM 21:15 %71 (karşılaştırılan son 55 → %20 testi bu kez ÇALIŞTI).
  Kalan hata: 29 numaralı "mum" sahte — orta bölgede, mumların ALTINDA BINANCE filigranı civarında küçük yeşil kutu (canlı karedeki moire yeşil lekesi). Kanalları da büktü (Yatay 19–28 → Yükselen 29–37 aşağıdan başladı). Öneri (onay bekliyor): fiyat aralığı iki komşusundan da kopuk, küçük, tek başına duran "mum"u atmak (gerçek mumlarda açılış ≈ önceki kapanış, mumlar birbirine değer).
- s49: "ALGILANAN" yazısı üst çizginin SAĞINA alındı (soldaki "Grafiği iki çizgi arasına al" ile üst üste biniyordu). Yalnız görünüm. Yedek: `yedek-s48-dal`.
- s50 (kullanıcı: "Tara eski ızgaralı hâlinde kalsın; Fotoğraf Oku seçilince iki çizgi kullanılsın — iki seçeneği de kullanalım"). Yedek: `yedek-s49-dal`.
  Canlı kamera / Tara: s47'deki ızgara + yeşil dikdörtgen + "SON HAREKET", okuma alanı tam (kenarlarda %3). Fotoğraf Oku (stillMode): iki yatay çizgi (%12–%80), "Grafiği iki çizgi arasına al", ALGILANAN sağda. stillMode artık buildStill'den ÖNCE açılıyor (fotoğraf iki çizgili alana göre yerleşir). Canlıya Dön → ızgara geri gelir.
  Test: canlı ekran ızgaralı; fotoğraf modu iki çizgili; 7 fotoğrafta mum sayısı/renk dizisi aynı (yüzde satırlı fotoğraf 52 doğru). Hata yok.

## 1x ÇALIŞMASI — DURUM (4 Kasım 06:25, 31 Ekim 04:49 kararıyla karşılaştırma)
- [x] Önce uzun formasyonlar bulunacak → kütüphanede 41, 55, 71, 76 mumluk formasyonlar var.
- [x] O mum sayısıyla 1x test → Tara 1x: 45 mum %97, 60 mum %90 (kendi formasyonu); 58 mum SH %71.
- [x] Okuma doğruluğu → Fotoğraf Oku 50/50 birebir; canlı Tara 51 (±1, sol kenar yarım mum); 58 mumda 1 sahte (moire lekesi, #29).
- [x] Eski sınır "~56 mumda kutular karışıyordu" → artık 50–60 mum sayım doğru (kutular canlıda büyük/iç içe ama ayrı sayılıyor).
- [ ] Ayırma kodunu küçük mumlara göre ayarlama → şimdilik GEREK YOK (dipteki yan yana büyük mumlar ayrı okundu).
- [ ] 1,5x düğmesi → şimdilik GEREK YOK.
- [ ] Eşik 33 iPhone/site kamerasına göre yeniden ölçülecek → ölçümler: site 2x 26–36 mum, site 1x 45–60; iPhone 2x 36–41, iPhone 1x ~50. 33 eşiği site 2x kapasitesine uyuyor (DEĞİŞMESİN). Metindeki üst sınır "90" TEST EDİLMEDİ (en çok 60); 502 px okumada 90 mum ≈ 5 px aralık → birleşme riski. Test edilmeli.
- [ ] Açık: canlıdaki moire sahte mum (#29) → "komşularından kopuk tek mumu at" (onay bekliyor).
- [ ] Açık: kütüphanedeki 71/76 mumluk formasyonlar 1x kadrajında (51–58 mum) "az mum" kalıyor → ya ekran uzaklaştırılmalı ya formasyonlar ~55 mumu geçmemeli.
- s51 (kullanıcı: "çekim sırasında mum sayısına göre geçiş önerisi; onaylarsa geçer, onaylamazsa çekime devam"). Yedek: `yedek-s50-dal`.
  Canlı kamerada (fotoğraf modu/donuk kare değilken) sensörün son 6 sayımının ortancasına göre sarı öneri kutusu: (1) 2x'te formasyon için az mum (formasyon − %15) → "1x'e geç"; (2) 1x'te de az → "🖼️ Fotoğraf Oku" (iPhone fotoğrafı daha geniş); (3) 1x'te mumlar çok küçük (aralık < 5,5 px) ve 2x'te de yetecekse → "2x'e geç". "Hayır, devam" → öneri 60 sn susar. Tara/okuma/karşılaştırma DEĞİŞMEDİ.
  Test (tarayıcı, 6 durum): 2x/51 mum/71'lik formasyon → 1x önerisi, evet → zoom 1; 1x/51 → Fotoğraf Oku önerisi; 1x/66 → öneri yok; 1x/90 küçük + 30'luk formasyon → 2x önerisi; Hayır → gizlenir; 2x/35/30'luk → öneri yok. Hata yok.
- SIRADAKİ: s52 = 🔁 Çift Çekim düğmesi (tek dokunuş: canlı kare otomatik + iPhone kamerası; iki sonuç + çift kontrol özeti).
- Kontrol (4 Kasım 07:05): Tara ekranındaki beyaz ızgaranın okumaya/dizilime/karşılaştırmaya etkisi YOK (yalnız görsel). İşlevsel olan okunan alanın sınırı (yeşil dikdörtgen / iki çizgi).
- s52 (kullanıcı: "faydası yoksa iki ekrandaki sanal çizgileri yerine koyalım; yazı ve rakamlar mum sayılmasın; sonra çift karşılaştırma"). Yedek: `yedek-s51-dal`.
  İki yatay çizgi (%12–%80) yine HEM canlı Tara HEM Fotoğraf Oku'da (s48 gibi); ızgara kaldırıldı. s51 geçiş önerisi duruyor. Düzeltme: Tara'dan (donuk kare) sonra Fotoğraf Oku yapınca "▶️ Devam" yazısı takılı kalıyordu → artık temizleniyor.
  Test: canlı ekran iki çizgili; 7 fotoğrafta mum sayısı/renk dizisi aynı; Tara→Fotoğraf akışında düğme "🧠 Tara". Hata yok.
- SIRADAKİ: s53 = 🔁 Çift Çekim (iki sonuç + çift kontrol özeti).

## ▶️ YARIN (5 Kasım) — buradan başla (son sürüm 3Kas-s52)
- Proje başlangıcı: 25 Ekim 2026 (depodaki ilk kayıt) → bugün 4 Kasım = 11. gün (11 farklı günde çalışıldı).
- Bu gece/sabah (3–4 Kasım) yapılanlar: s28→s52. Kanal çizgileri kısaltıldı/eşit boy; Binance telefon fotoğrafında yeşil mumların silinmesi düzeltildi; soldan eksiltme (%20 testi az mumda da çalışır); Tara sonrası donuk kare + Devam; sonuç ekranı sırası (1. Çekilen Grafik + kanallar, 2. En Yakın, 3. Karşılaştırma Sonuçları); test görüntüsü ve Referans Formasyon Ekle gizlendi; 📚 Kütüphane başlığı (Görsel Ekle + Fotoğraf Tara); çekim önerisi metni; kütüphane/sonuçlar yalnız gerektiğinde görünür; iki paralel çizgi (yazı/rakam mum sayılmaz) iki ekranda; mum sayısına göre geçiş önerisi (1x/2x/Fotoğraf Oku).
- Test sonuçları: okuma 50/50 birebir (Fotoğraf Oku), canlı ±1; kendi formasyonu %90–97; ilk hedef (▼) gerçekleşti; farklı grafikler düşük puan (seçici).
- YARIN SIRASI:
  0. ⭐ YENİ FORMASYONLAR (kullanıcı 07:30): SH (short) ve LO (long) formasyonlar bulunacak — DAHA KISA (mum sayısı az; ~33 ve altı → 2x ile rahat okunur, "az mum" sorunu olmaz) ve YALNIZCA BTC için geçerli (BTC/USDT, tercihen 15 dk). Kütüphaneye 📚 Kütüphane → Görsel Ekle / Fotoğraf Tara ile eklenecek (yön sorusu → kesim → kanallar + hedef → kaydet).
  1. s52'yi telefonda dene (?v=52): canlı Tara + Fotoğraf Oku, iki çizgi, geçiş önerisi.
  2. s53: 🔁 Çift Çekim düğmesi (tek dokunuş: canlı kare otomatik + iPhone kamerası; iki sonuç + çift kontrol özeti: aynı/farklı formasyon).
  3. Canlıdaki moire sahte mum (#29) → "komşularından kopuk tek mumu at" (onay bekliyor).
  4. Test 2–5: kendini bulma (yeni formasyon ekle + Tara), seçicilik (başka coin/1 saat), zaman kayması (1–2 yeni mum), hedef takibi.
  5. 1x üst sınır "90 mum" testi (70–90 mumluk grafik).
  6. Sonra: QM yapı kontrolü (H/HH/L/LL, mum sayısından bağımsız); kütüphane mum birleşmesi (düşük öncelik); giriş koruması (en son).

## ▶️ 6 Aralık — Smart Money (SMC) LO/SH dizilimi, yalnız BTC (kütüphane için)
- Ortak dizilim (TradingView kaynakları): LO = inen kanal → dibin altına süpürme (SSL) → sert yükseliş + CHoCH/BOS → OB/FVG'ye geri çekilme → giriş → hedef bir sonraki tepe (BSL). SH = çıkan kanal → tepenin üstüne süpürme (BSL) → sert düşüş + CHoCH/BOS → FVG/OB (0,50–0,618) geri çekilme → giriş → hedef alttaki likidite.
- Kesim: geri çekilmeden sonraki dönüşün 2. mumu (hareket başı + 2 kuralıyla uyumlu). Hedef ≤ ~33 mum, 15 dk.
- SH linkleri: fr.tradingview.com/chart/BTCUSDT/Pl4AbWRj · tw.tradingview.com/chart/BTCUSDT.P/mEHm1jNb · in.tradingview.com/chart/BTCUSDT.P/fc4dFzqQ · tradingview.com/chart/BTCUSD/CUoldsJI
- LO linkleri: in.tradingview.com/chart/BTCUSD/WIM7HTfu (M15 SSL) · tw.tradingview.com/chart/BTCUSDT/h51oacqK (15m OB + 5m CHoCH) · in.tradingview.com/chart/BTCUSDT/vsKPtn1N (15m) · in.tradingview.com/chart/BTCUSD/fMIRTYxe
- Orijinal görseller yalnız özel arşiv (telif); kütüphaneye 📚 Görsel Ekle ile, kesim + kanal sonrası eklenecek.
- Sıradaki: kullanıcı görselleri kaydedip sohbete gönderir → dizilim kontrolü (süpürme, CHoCH, retest) → kütüphaneye ekleme.
- 6 Aralık ek tarama (kullanıcı meşguldü, Claude seçti): EN İYİ kaynak MarketFlowResearch'ün BTCUSDT 15m fikirleri (aynı yazar, hem LO hem SH, tutarlı çizim) → tradingview.com/symbols/BTCUSDT/ideas/page-2/?sort=recent. Diğer: BTCUSDT.P ideas page-19 (15m bearish CHoCH SH + 15M bullish OB LO). Görsel aramada TV fikirleri: "Barrido de liquidez BTCUSDT", "#BTC Liquidity Sweep Sonrası Range…", "BTC: $69.000 likidite + OB". İndikatör reklam görselleri (ArisCodes, wateriskey6689, RUmbro16, DOE) ve 4H/3h grafikler elendi.
- 6 Aralık 22:35: kullanıcı ilk görsel setinden 1, 3, 4'ü onayladı (1 ve 3: "Barrido de liquidez BTCUSDT", 4: "#BTC Liquidity Sweep Sonrası Range ve Yukarıdaki FVG Hedefi"); 2 (ArisCodes indikatör reklamı) elendi. Kütüphane telefonda (localStorage) olduğu için ekleme kullanıcı tarafından 📚 Görsel Ekle ile yapılacak; yön her görselde kontrol edilecek.
- 6 Aralık 23:20 ÇEKİÇ TEŞHİSİ (BTCUSD 15m Bitstamp, OB/MSS görseli): orijinalde 51 mum; çekiç ("T", ~1–2 px gövde, uzun alt fitil) ve yanındaki "+" doji eşikte. Sebep: mumlar görselin yalnız sol yarısında (sağ yarı tahmin oku + fiyat ekseni) → okuma görüntüsünde her mum ~3 px eninde, küçük gövde 1 px'e iniyor; addDojis medW<4 olunca hiç çalışmıyor, gövde filtresi (alan<8, boy<2) eliyor. Masaüstü testte "+" kayboldu, telefonda "T" — ikisi de sınırda. TEST: sağdaki boş/tahmin alanı kırpılınca (x 0–470) okuma 51/51, çekiç dahil (gövde 92–93, fitil 104'e). Eşikleri gevşetmek tek başına işe yaramadı.
- Öneri (onay bekliyor): Görsel Ekle akışında okumadan önce son mumun sağındaki boş/tahmin alanını otomatik kırpmak (okuma kodu aynı kalır, kamera etkilenmez). Geçici çözüm: Fotoğraflar → Düzenle → Kırp ile sağ tarafı son mumdan biraz sonra kesip eklemek.
- 6 Aralık 23:22 KARAR: şimdilik öncelik bütünlük — çekiç düzeltmesi PAS GEÇİLDİ (otomatik kırpma yapılmadı). İLERİDE MUTLAKA çözülecek: yeşil ve kırmızı çekiç mumlar alıcı/satıcı için önemli uyarı verisi (kullanıcı). Yapılacaklar listesinde kalsın; çözüm adayı yukarıdaki sağ alan kırpma testi (51/51).
- 6 Aralık 23:42: "SSL Sweep" (BTCUSD Bitstamp 15m, OB/MSS) fikri 5 Ocak 2025 tarihli → devamı LONG (6 Ocak'ta BTC ~102K, Checkpoint 3 = 98.749 aşıldı). Görselin kendisi kesim öncesi (dönüş mumu yok) → kütüphaneye LO olarak, TradingView'da 5–6 Ocak 2025 grafiğinden OB dönüşü + 2 mum içeren ekran görüntüsüyle eklenecek.
- 7 Aralık 01:25: "LONG BTCUSDT" (OKX 15m, Extreme POI) = 22 Temmuz 2024 → yükseliş yönlü QM (L→H→LL çekiç→HH). Devamı: aynı gün 67K altına sarkıp geri aldı, seans sonunda 68K üstü → yön LONG (TP1 tuttu; TP2 68.491 kesin değil). 23 Temmuz'da 65,5K'ya düştü (stop bölgesi). Kütüphaneye LO / QM klasörü (hızlı değil, dönüş ~20–25 mum); ~55–60 mum → 1x sınıfı; sağdaki renkli kutular kırpılmalı.
- 7 Aralık 02:40: 22 Temmuz 2024 QM görseli düşük çözünürlüklü (230 mum / 932 px, mum ~2 px). Orijinal 44, temizlenmiş 61, Fotoğraflar'da büyütülmüş 76 mum okundu. Kullanıcı kararı: büyütülmüş ve sağ kutular/hacim kırpılmış hali (73 mum okundu) DENEME formasyonu olarak eklenecek (dosya: BTC_LO_QM_22Temmuz2024_test.png). Riskler: okunan her mum ~2 gerçek mum (ölçek ~30 dk gibi), çekiçler kayıp. İleride TradingView'dan OKX BTCUSDT 15m, 21 Tem 20:00–22 Tem 14:30 net çekimle değiştirilecek.
- 7 Aralık 02:52: Claude görseli temizledi (yazı/daire/kutu/çizgi atıldı, mumlar yerinde) → BTC_LO_QM_22Temmuz2024_temiz.png, sitenin koduyla 65 mum, son 3 mum yukarı. Kullanıcı bu görselden 2 farklı kesimle 2 LO formasyonu kütüphaneye ekledi (deneme). Karşılaştırmada hangisinin daha iyi eşleştiği izlenecek.
- 7 Aralık 03:10 ELENENLER: vsKPtn1N (2 Ağu 2024, özel renkli mumlar + devamı önce yukarı sonra çöküş), Pl4AbWRj (25 Oca 2025 SH, TP kutusu mumların üstünde + ilk hareket yukarı), fc4dFzqQ (10 Haz 2025, siyah-beyaz mum, kurulum tamamlanmamış), mEHm1jNb (24 Nis 2025, siyah-beyaz mum + yoğun çizim), CUoldsJI (eğitim infografiği, 1 saatlik, fiyat ekseni yok → yalnız kural referansı).
- İLK KONTROL KURALI: mumlar kırmızı/yeşil değilse direkt atla.
- YENİ YÖNTEM ÖNERİSİ (yarın karar): TradingView fikirleri yalnız "adres" (tarih/saat/coin) olarak kullanılacak → Claude devamını kontrol eder → kullanıcı kendi TradingView grafiğinde standart kırmızı/yeşil, çizimsiz, yakın çekim ekran görüntüsü alır. İlk deneme adayları: 24 Nis 2025 BTCUSDT.P (SH), 5 Oca 2025 BTCUSD Bitstamp (LO), 22 Tem 2024 OKX BTCUSDT (LO, net çekim).
- 7 Aralık 03:18 KULLANICI KARARI: yalnız BTC değil, TÜM coinlere bakılacak. Sitenin amacı görselleri sürekli tarayıp uygun formatı (formasyonu) yakalamak. Kütüphane formasyonları coinden bağımsız (şekil/kanal esaslı) olmalı; örnekler farklı coinlerden toplanabilir.
- 7 Aralık 03:33 HEDEF: kütüphaneye her formasyonun birkaç gerçek örneği eklenecek; site, kullanıcının göremediği formasyonları yakalayacak. İstenen örnek türleri: likidite süpürmesi, kahve fincanı (ve benzerleri).
- FORMASYON KATALOĞU (toplanacak): LO — likidite süpürmesi (SSL), QM yükseliş, kahve fincanı, çift dip, ters OBO, birikim (Wyckoff), boğa bayrağı, düşen kama kırılımı. SH — likidite süpürmesi (BSL), QM düşüş, ters fincan, çift tepe, OBO, dağıtım (Wyckoff), ayı bayrağı, yükselen kama kırılımı. Her biri için 2–3 coinden, kırmızı/yeşil, devamı doğrulanmış örnek.
- 7 Aralık 03:40: İnternet görselleri indirilemediği/telifli olduğu için Claude kendi şema çizimlerini üretti (kırmızı/yeşil, yazısız, beyaz zemin): LO_likidite_supurmesi.png (26 mum; inen kanal → eşit dipler → çekiçle süpürme → CHoCH → OB geri çekilme → dönüş+2) ve LO_kahve_fincani.png (29 mum; yuvarlak dip → sağ kenar → kulp → kırılım+2). Sitenin okuma koduyla 26/26 ve 29/29 okundu, son mumlar yukarı. Şema = ideal şekil; gerçek coin örnekleri ayrıca eklenecek.
- 7 Aralık 03:50: 9 yeni şema çizildi (araclar/formasyon_ciz/ciz2.py, ciz3.py; ciz.py çizim temeli): SH_likidite_supurmesi (25), LO_QM (24), SH_QM (24), LO_BOS_OB (22), SH_BOS_OB (22), LO_ters_OBO (26), SH_OBO (26), LO_kelebek (21, harmonik: B=%78,6 XA, D=%127 XA uzantısı), SH_kelebek (21). Hepsi sitenin okuma koduyla tam okundu, son 2 mum beklenen yönde. Kütüphanedeki şemalar toplam 11. Sıradaki: kullanıcı ekler → kanallar kontrol → sonra gerçek coin örnekleri.
- 7 Aralık 04:55 ZIGZAG FORMASYONLARI (araclar/formasyon_ciz/ciz4.py), kaynak: TradingView SMC iç yapı (CHoCH: son geçerli swing noktasının ters yönde gövdeyle kırılması; başarısız LL/HH = emilim), takoz kaynakları (Wikipedia, IG, BabyPips: yükselen takoz yükseliş sonrası düşüş, düşen takoz düşüş sonrası yükseliş; düzeltme içinde ise trende devam). LO: zigzag_duzeltme_devam (23), dusen_kama_donus (24), dusen_kama_devam (23), boga_bayragi (20). SH (ayna DEĞİL: düşüş bacakları daha az mumla/hızlı, tepelerde uzun üst fitil): zigzag_duzeltme_devam (19), yukselen_kama_donus (23), yukselen_kama_devam (19), ayi_bayragi (17). Hepsi sitenin koduyla tam okundu, son 2 mum doğru yönde.
- 7 Aralık 05:16 KULLANICI TERCİHİ: Claude'un kendi kurduğu mum dizileri değil, piyasada GENEL KABUL görmüş formasyonlar isteniyor. Görsel aramadaki takozlar (yükselen/düşen), bayraklar (boğa/ayı) ve SMC yapı zigzagı (BOS/CHoCH) "süper" bulundu. Ölçü farkı tespit edildi: Binance foto 34 mum, bitişik mumlar, uzun en-boy; şemalar 17–26 mum, aralıklı, basık.
- YARIN: (1) Takoz, bayrak, SMC zigzag için ≥3 bağımsız kaynak → ortak şekil (pivot sırası/oranları). (2) Binance ölçüsünde (~33 mum, bitişik) yeniden çizim; eski şemalar onunla değiştirilecek. (3) OBO, kelebek, kahve fincanı için de kaynak kontrolü (bu gece kaynaksız çizildi).
- 7 Aralık 05:30 GENEL FORMASYONLAR, BİNANCE ÖLÇÜSÜ (araclar/formasyon_ciz/ciz5.py): 33 mum, sitenin okumasında mum aralığı 10 (Binance foto 10), tarama 502×488 (Binance 502×481). Kaynaklar: takoz (Wikipedia, IG, BabyPips, Forex.com, CoinMarketCap, TradingView), bayrak (BabyPips, Britannica, Wikipedia, RoboForex, OANDA, Cointelegraph, AngelOne: keskin direk, direğe karşı eğimli paralel kanal, direk yönünde gövde kapanışıyla kırılım; ayı bayrağı boğa bayrağının ters hali), SMC BOS/CHoCH (TradingView Smart Money Pro: gövdeyle kırılım). Dosyalar: LO_dusen_takoz_donus, LO_boga_bayragi, LO_BOS_devam, LO_CHoCH_donus, SH_yukselen_takoz_donus, SH_ayi_bayragi, SH_BOS_devam, SH_CHoCH_donus. Hepsi 33/33 okundu, son 2 mum doğru yönde. Bunlar 04:55'teki küçük ölçekli zigzag şemalarının yerine geçebilir (aynı türden olanlar kütüphaneden silinebilir).
- 7 Aralık 05:30 KULLANICI GERİ BİLDİRİMİ: LO_BOS_devam fazla simetrik ("kopyala-yapıştır") bulundu → ciz6.py ile LO ve SH BOS yeniden çizildi: farklı bacak boyları/süreleri, rastgele (sabit tohumlu) gürültü ve fitil. KURAL: şemalar düzenli merdiven gibi olmamalı, gerçek piyasa gibi düzensiz dalgalı olmalı. 33/33 okundu, yön doğru.
- 7 Aralık 20:55 SÜRÜM 7Ara-s53 (kullanıcı onayı: "okumaya dokunmadan"): Fotoğraf Oku'da fotoğraf seçildikten sonra, okumadan ÖNCE isteğe bağlı "✂️ Okunacak alanı seç" ekranı (iki parmakla yakınlaştır, tek parmakla kaydır; "Bu Alanı Kullan" / "Olduğu Gibi Kullan"). Görünen alan orijinal çözünürlükte yeni görsel olarak kesilir (büyütme yok). Okuma, kamera, kütüphane, eşleştirme kodu DEĞİŞMEDİ. Test: aynı Binance görüntüsü "olduğu gibi" 41 mum (önceki ile aynı), sağa yakınlaştırınca 36 mum. Neden: iPhone seçim ekranındaki yakınlaştırma yalnız önizleme, siteye orijinal dosya gelir. Görsel Ekle'ye aynı adım henüz EKLENMEDİ (önce Fotoğraf Oku'da denenecek).
- 7 Aralık İLK İSABET TESTİ: 20:12 BTC/USDT 15m Binance ekran görüntüsü → en yakın LO · QM %78 (kanal %85, mum mum %33, hareket %44), hedef yukarı/sonraki 5 mum. Başlangıç 47.443. Ölçüt: 21:30'da >47.443 ✅, >47.900 ✅✅, altı ❌. Ara (20:44): 47.507 (+%0,13). Not: grafikte HH (48.766 kırılımı) yok → tam QM değil; site kural değil şekil eşleştiriyor → ileride kural kontrolü katmanı gerekebilir.

## ▶️ 7 Aralık 21:24 — YENİ BAŞLANGIÇ NOKTASI: sayısal mum verisi (kullanıcı)
- Kullanıcı: "İlerisi için adım atma zamanı." Binance mumları sayı olarak veriyor (açılış, en yüksek, en düşük, kapanış, hacim); çekiç gibi mum şekilleri birer anlam taşıyor ve bu şekiller aslında oluşmuş sayısal değerler. BAŞLANGIÇ NOKTAMIZ BU.
- Önceki tespitler (3–4 Kasım): site kendini %98–100 tanıyor, ilgisiz grafikleri %48–56 ile eliyor; ölçülmeyen tek şey İSABET (devam gerçekten o yöne gidiyor mu). 7 Aralık BTC testi isabet kaydının 1. satırı.

## İSABET KAYDI (eşleşme → 5 mum sonrası)
| # | Tarih/saat | Coin/zd | Eşleşme | Oran (kanal / mum / hareket) | Tahmin | Başlangıç | 5 mum sonra | Sonuç |
|---|---|---|---|---|---|---|---|---|
| 1 | 7 Ara 20:12 | BTCUSDT 15m | LO · QM | %78 (85 / 33 / 44), %20 kanal 26/26 | ▲ | 47.443 | 21:30 → 48.113 (+%1,41); 47.900 gövdeyle kırıldı | ✅✅ |
- Not #1: grafikte QM'nin HH'si (48.766) henüz yok; şekil benzerliğiyle eşleşti. Tek kayıt, istatistik değil.

## 7 Aralık 21:55 — SÜRÜM 7Ara-s54: 📡 Veri bölümü (deneme, kullanıcı onayı)
- Kütüphane kartının altında ayrı "📡 Veri" kartı: "BTCUSDT son 33 mumu çek" (15 dk). Binance herkese açık mum verisi (anahtar yok); sırayla data-api.binance.vision → api.binance.com → api1.binance.com denenir (8 sn zaman aşımı). Mumları kendisi çizer (son, kapanmamış mum kesikli çerçeve), son fiyat çizgisi, son 6 mumun A/Y/D/K tablosu.
- Mevcut koda HİÇ bağlı değil (ayrı script). Kamera, okuma, kütüphane, eşleştirme değişmedi.
- Test (bilgisayar, Binance yanıtı taklit edilerek): başarılı yolda 33 mum çizildi; erişim kapalıyken "❌ ulaşılamadı + her kaynağın hatası" gösterildi. Claude'un ortamı Binance'e bağlanamadığı için GERÇEK sonuç telefonda görülecek (CORS / bölge erişimi bilinmiyor).
- Sonraki adım (onay sonrası): veri geliyorsa → çizilen mumları Fotoğraf Oku yolundan AI'ya vermek (tek coin).
- ✅ 7 Aralık 21:56 TELEFON TESTİ BAŞARILI: iPhone Safari'den data-api.binance.vision çalışıyor (CORS sorunu yok, Türkiye'den erişim var). 33 mum geldi; şekil Binance uygulamasıyla aynı (46.066 dip fitili, 21:15 mumu Y 48.266, 21:30 A 48.132 ↔ Binance 21:30 ekranı 48.112). YOL AÇIK.
- Küçük not: son 6 mum tablosu telefonda sağdan taşıyor (D/K sütunları görünmüyor) → ileride sadeleştirilecek.
- Sonraki adım (onay bekliyor): çekilen mumları temiz çizip Fotoğraf Oku yolundan AI'ya vermek (tek coin, BTC).

## 7 Aralık 22:15 — SÜRÜM 7Ara-s55: 📡 Veri kameranın altında + coin listesi (kullanıcı isteği)
- 📡 Veri kartı sitenin üstüne, kamera bölümünün hemen altına taşındı (Çekim önerisi ve Fotoğraf Oku'nun üstünde).
- Kart açılınca Binance coin listesi yüklenir (/api/v3/ticker/24hr?type=MINI): yalnız USDT çiftleri, 24 saatlik hacme göre sıralı, en yüksek 100 gösterilir; arama kutusuyla tüm liste. Elenenler: stabil coinler (USDC, FDUSD, TUSD, DAI, EUR…), kaldıraçlı tokenlar (UP/DOWN/BULL/BEAR), hacmi 0 olanlar (listeden çıkmış). Satıra dokununca o coinin son 33 mumu (15 dk) çekilir ve çizilir.
- Küçük fiyatlı coinler için akıllı ondalık (ör. PEPE 0,00001135); son 6 mum tablosu telefona sığacak şekilde sütunlu (en yenisi üstte).
- Mevcut koda bağlı değil; kamera, okuma, kütüphane, eşleştirme değişmedi. Test: taklit Binance yanıtıyla liste, arama, coin değiştirme çalıştı.

## 7 Aralık 23:15 — SÜRÜM 7Ara-s56: coin seçimi + seçilenlerin grafikleri (kullanıcı onayı)
- Coin listesinde her satırın solunda ⬜/☑️ kutucuk: dokununca taramaya seçilir (en fazla 10; fazlası uyarı). Satırın geri kalanına dokunmak eskisi gibi üstte büyük grafiği açar.
- "📊 Seçilen coinler N/10" bölümü: her seçili coinin son 33 mumu (15 dk) küçük grafik olarak, fiyat ve 33 mumluk (~8 saat) değişim; "🔄 Yenile" ile hepsi tazelenir. Seçim telefonda hatırlanır (localStorage), sayfa yenilenince durur. Grafikler yalnız 📡 Veri açılınca yüklenir.
- Okuma/kamera/kütüphane/eşleştirme değişmedi. Test (taklit veri): seç/kaldır, 10 sınırı, satır tıklaması, yeniden yüklemede seçimin korunması çalıştı.
- SONRAKİ: s57 "🧠 Seçilenleri Tara" — her grafik okuyucunun en iyi okuduğu biçimde çizilip Fotoğraf Oku yolundan (fotoğraf gibi) okuyucuya verilecek, sonuçlar en yüksek orandan sıralanacak (kullanıcı fikri: "veriden gelen görsel kameradan gelen foto gibi değerlendirilsin").

## 7 Aralık 23:30 — SÜRÜM 7Ara-s57: 🧠 Seçilenleri Tara (kullanıcı fikri: veriden gelen görsel kameradan gelen foto gibi okunsun)
- Seçilen coinler (en fazla 10) sırayla: Binance'ten son 33 mum → okuyucunun en iyi okuduğu biçimde çizim (beyaz zemin, kırmızı/yeşil, kütüphane çizimleriyle aynı ölçü: aralık 13, gövde 11, yükseklik 605) → Fotoğraf Oku yolundan okuyucuya verilir (kırpma ekranı otomatik atlanır) → kütüphaneyle aynı kurallarla eşleştirme → sonuç ekranda 2,5 sn kalır → sonraki coin.
- Sonuç listesi Veri kartında: uyanlar en yüksek orandan sıralı (🥇🥈🥉, formasyon adı, %, kanal ic/n, hareket, okunan mum x/33), altında "uymayanlar" (elendi + en yakın formasyon).
- Okuyucuya dokunuş (davranış DEĞİŞMEDİ): Fotoğraf Oku gövdesi aynen fotoDosyaOku() adlı fonksiyona alındı (dışarıdan çağrılabilsin); tarama sonunda sonuç özeti salt-okunur window.__sonTarama'ya yazılıyor; kirpSor'da window.__kirpAtla bayrağı.
- Test (bilgisayar, taklit Binance verisi, 10 şema referans): boğa bayrağı şeklindeki coin → LO boğa bayrağı %100; ayı bayrağı şeklindeki → SH ayı bayrağı %99; rastgele dalga → elendi (en yakın %60). Her coinde okunan mum 33/33.

## 7 Aralık 23:40 — SÜRÜM 7Ara-s58 (kullanıcı onayı: "80 aynen")
- İlk gerçek büyük deneme (s57, 23:19, 10 coin): okunan mum 10/10 coinde 33/33. Gerçek eşleşmeler: ZEC SH·QM %84 ▼ (kanal 21/22, hareket %67, 23:15 fiyat 731,58), NEAR LO·QM %72 ▲ (24/29, %55), STRK SH·QM %68 ▼ (19/22, %40). Diğer 7 coin aslında DEĞERLENDİRİLEMEDİ (formasyonlar 41–76 mum, veri 33) ama s57 yanlışlıkla "uydu" saydı ("kanal undefined").
- Okuyucu kapasite ölçümü (temiz veri görseli): 33–85 mum hatasız; 90 → 92, 95 → 97 (sahte mum). Karar: tarama havuzu 80 mum (en uzun formasyon 76). Okuyucu her formasyon için sağdan kendi uzunluğu kadar mumu karşılaştırır.
- s58: (1) tarama 80 mum çeker (mini grafikler son 33'ü gösterir); (2) yalnız %20 kanal testi yapılabilen formasyonlar değerlendirilir: uydu / ❌ elendi (en yakın + kanal içi %) / ⚪ değerlendirilemedi; (3) her uyan sonuçta başlangıç fiyatı + saat ("5 mum sonra kontrol et"); (4) çizimde sakin mumlar: gövde ≥5 px, fitil gövdeden ≥4 px (yoksa 3 px'lik yatay mumlar kesikli çizgi sanılıp siliniyordu: 34/80 → 80/80). Okuyucu kodu değişmedi.
- Test: 47 sakin + 33 bayrak mumluk taklit veri → 80/80 okundu, LO boğa bayrağı %99; ayı bayrağı %99; rastgele → elendi.
- İSABET TAKİBİ BEKLİYOR: ZEC ▼ (731,58), NEAR ▲, STRK ▼ — 5 mum sonra (~00:35) kontrol.
- 7 Aralık 23:44 s58 BÜYÜK DENEME #2 (10 coin, 80 mum): 10/10 coinde okunan mum 80/80; hiçbiri "değerlendirilemedi" değil (80 mum havuzu yeterli). Uyanlar (başlangıç 23:30 mumu): BNB LO·QM %80 ▲ (22/26, hareket %72, 451,93) • BTC LO·QM %75 ▲ (19/22, %57, 47.702,01) • NEAR LO·QM %70 ▲ (19/22, %45, 2,872) • STRK SH·QM %68 ▼ (23/26, %38, 0,05209). Elenenler: ETH (kanal içi %77), SOL (%86), ZEC (%95), XRP (%88), PEPE (%69), NVDAB (%82).
- Gözlem 1: kanal içi ≥%80 olup elenenler (SOL, ZEC, XRP, NVDAB) YÖN kuralına takıldı (son mumların yönü formasyonun hedefiyle uyumsuz) → sonuç satırında eleme nedeni gösterilmeli.
- Gözlem 2: tüm kazananlar kullanıcının QM kayıtları (12-07 04:05/04:07/04:08/04:11); şemalar (bayrak, takoz, BOS...) hiç kazanmadı → kütüphane dengesi/çeşitliliği ileride incelenecek.
- İSABET KONTROLÜ: BNB, BTC, NEAR ▲ ve STRK ▼ için 5 mum sonrası ≈ 00:45 (23:30 + 5×15 dk).
- 8 Aralık 00:13 s59: Seçilen coin grafiklerinin başlığındaki "+%x (8 sa)" yüzde değişimi kaldırıldı (kullanıcı: kafa karıştırıyor). Başlık artık: "fiyat • 15 dk mum grafiği • son mum saati". Okuma/tarama koduna dokunulmadı. Veri Binance'ten doğrudan hazır 15m mum olarak geliyor (site bölme/hesap yapmıyor).
- 8 Aralık 01:05 s60: "Seçilenleri Tara" artık yalnız KAPANMIŞ mumları okur (81 mum çekilir, açık son mum atılır → 80 kapanmış mum). Neden: 00:55→00:58 BTC aynı açık mumda %79 ▲ uydu → elendi oldu; açık mum sonucu oynatıyordu. Başlangıç fiyatı = son kapanmış mumun kapanışı ("00:45 mumu kapanışı"). Okuma koduna dokunulmadı. Test: mock veride 79/79 okundu, bayraklar %86/%85 uydu, rastgele elendi.
- 8 Aralık 01:10 s61: 🔭 KÜTÜPHANE TARAYICI (Veri bölümünde, "Seçilen coinler"in üstünde). Hacme göre ilk 100 coin 20'li 5 kademe; kademe seç → tara (kullanıcı önerisi: kademeli, karışıklık olmasın). Her coin yalnız kapanmış son 80 mumla okunur (s60), okuyucuya aynı Fotoğraf Oku yolundan gider (ortak coinOku fonksiyonu; okuma koduna dokunulmadı). Sonuç kütüphane FORMASYONUNA göre gruplanır (🟢 LO / 🔴 SH, her grupta coinler ve başlangıç fiyatı) + 20 satırlık durum tablosu (✅ / ❌ elendi kanal içi % / ⚪). ⏹ Durdur düğmesi. Coinler arası 0,3 sn. Test (mock, 20 coin): 13 sn'de bitti, hata yok. Gözlem: mock'taki rastgele yürüyüş verilerinin bir kısmı da şemalara (özellikle SH_BOS_devam) uydu → gerçek taramada eleme gücü izlenecek.
- 8 Aralık 01:15 s62: Kütüphane Tarayıcı sadeleşti (kullanıcı: "elenmişlerle işimiz yok, uygun olanları grafik olarak ver, sonuç çok uzun"). 20 satırlık durum tablosu ve elenenler kaldırıldı. Yalnız UYAN en yüksek 5 coin gösterilir; her biri formasyon adı, oran, yön, başlangıç fiyatı ve kendi 15 dk grafiğiyle. Fazlası "+N coin daha uydu" satırı. İlerleme satırında "uyan: X" sayacı. Okuma koduna dokunulmadı; test: 20 coin 13 sn, hata yok.
- 8 Aralık 01:28 s63: Veri bölümü yeniden düzenlendi (kullanıcı isteği). Veri başlığının altındaki açıklama silindi. 5 kademe Veri'nin hemen altında alt alta açılır satırlar: dokun → o kademenin 20 coini (uyanlar yeşil) + "🔭 N. kademeyi tara" + sonuç (uyan en iyi 5, grafikli). Her kademenin sonucu AYRI saklanır: 1. kademe bitince 2. ve 3. taranabilir, kapalı satırda özet görünür ("✅ 01:27 • 11 uyan"). Aynı anda tek tarama. Okuma koduna dokunulmadı; test: 1. ve 2. kademe art arda tarandı, sonuçlar korundu, hata yok.
- 8 Aralık 02:12 s64: Sabit "Seçili: BTCUSDT" + "son 33 mumu çek" bölümü kaldırıldı (kullanıcı: listeden zaten seçilebiliyor). Büyük grafik + son 6 mum tablosu artık yalnız coin listesinde bir satıra dokununca açılır (📈 COIN • 15 dk, ✕ Kapat, 🔄 Yenile); isabet kontrolü için tablo korunuyor. Okuma koduna dokunulmadı.
- 8 Aralık 02:15 s65: Seçilen coin grafikleri ve kademe sonuç grafikleri küçültüldü (100 px; 5 grafik ≈ 630 px, telefona sığar). Grafiğe 2 kez dokununca 280 px'e büyür, tekrar 2 kez dokununca küçülür (iOS'ta çift dokunuş yakınlaştırması kapalı: touch-action manipulation). Başlık satırı tek satıra sığacak şekilde küçük yazı. Okuma koduna dokunulmadı.
- 8 Aralık 02:20 s66: (1) Eski "📊 Seçilen coinler (10)" kutusu + "Seçilenleri Tara" kaldırıldı → yerine "⭐ Benim tablolarım": 6., 7., 8. tablo (her biri en fazla 5 coin, kullanıcı: tek ekranda çıksın). Kademelerle aynı satır yapısı: aç → coinler (✕ ile çıkar), ➕ Bu tabloya coin ekle, 🔭 tara, uyan en iyi 5 grafikli. Eski seçim (veriSecim) ilk açılışta 6. ve 7. tabloya taşınır; kayıt localStorage "veriTablolar". (2) 🪙 Binance coin listesi kendi açılır başlığı altında; üstte "şu tabloya eklenir: 6/7/8" seçimi; satırda başka tablodaki coinler (6) gibi işaretli. (3) Kripto olmayanlar listeden çıktı: Binance bStocks hisse/ETF tokenleri (NVDAB, SOXLB… — bilinen hisse kodu + "B"), adında USD/EUR/GBP/TRY… geçenler (RWUSD…), altın. Liste bilinen kodlarla çalışır; kaçan olursa listeye eklenecek. (4) Liste satırlarının sağa taşması düzeltildi. Okuma koduna dokunulmadı; test hatasız.
- 8 Aralık 02:32 s67: Kripto olmayan filtresine kaçanlar eklendi: SPCXB, KORUB (bStocks) + hisse/ETF kod listesi genişletildi; U (United Stables, dolar stabil coin) STABIL listesine. GERÇEK İLK KADEME TARAMASI (02:29, 1. kademe, 20 coin 19 sn): 7 uydu — ESP SH·QM 04:08 %80 ▼ (0,1056), NEAR LO·QM 04:05 %77 ▲ (2,911), SUI LO·QM 04:05 %77 ▲ (0,5919), ZEC LO·QM 04:07 %73 ▲ (750,03), PEPE SH·QM 04:11 %72 ▼, +DOGE, LTC. Grafik yönleri formasyonla görsel olarak uyumlu (ESP düşüşte, NEAR yükselişte).
- 8 Aralık 02:36 s68: Kademe/tablo sonuçlarında formasyon adına (örn. "SH · QM 12-07 04:08") dokununca KÜTÜPHANEDEKİ görsel, coinin grafiğinin hemen altında açılır (kütüphane kartındaki görselin aynısı: orijinal + %20 kanallar; refPreview). Tekrar dokun = kapat. Kullanıcı sonucu ve formasyonu aynı anda gözle karşılaştırır. Modüle yalnız okuma-dışı bir erişim eklendi: window.__kutuphaneOnizleme(ad). Okuma/eşleştirme koduna dokunulmadı; test hatasız.
- 8 Aralık 02:50 s69: SON BÖLÜM KURALI (kullanıcı: "son mum dizilimleri aynı olsun"; NEAR LO·QM 04:05 örneği — genel trend uydu ama kütüphanedeki son geri çekilme+dönüş NEAR'da yoktu, fiyat zirvedeydi). Kural: formasyonun KENDİ SON KANALINDAKİ mumların en az %85'i kanal içinde olmalı (son kanal formasyonun yarısından uzunsa son %30, en az 3 mum). Genel %80 kanal kuralı ve yön kuralı aynen duruyor. Eleme nedeni ana sonuçta "❌ ELENDİ son bölüm x/y"; kademe kartlarında "kanal 30/33 • son bölüm 5/5". Kamera okuması da aynı kuralı kullanır (bütünlük). Test: kendini tanıma bozulmadı (bayraklar %100/%99); sonu ters çevrilmiş bayraklar artık eleniyor (s68: 6 uydu → s69: 4); mock'taki rastgele verilerin bir kısmı hâlâ geniş otomatik kanallı şemalara uyuyor — gerçek taramada izlenecek.
- 8 Aralık 02:55 s70: Kullanıcı telefonda sayfanın yana kaydığını gördü (ekran sağa/sola oynayıp sonra normale dönüyordu). Bir öğe ekrandan taşınca sayfa yatay kayabiliyordu. Düzeltme yalnız CSS: html/body yatay kaydırma kapalı, Veri kartı taşmaz, içindeki grafik/görseller en fazla ekran genişliği, uzun formasyon adları satır kırar. Hazırla ekranındaki kendi içinde yatay kayan alanlar (hzView, hzS3View) etkilenmez. Okuma koduna dokunulmadı.
- 8 Aralık 03:10 s71: Veri taramasında (kademeler + benim tablolarım) EN DÜŞÜK EŞLEŞME ORANI %75 — altındakiler gösterilmez (önceden alt sınır yoktu, ~%48'e kadar inebiliyordu). Yalnız Veri sonuçlarını süzer; eşleştirme kodu ve kamera değişmedi. Kademe panelinde "Yalnız %75 ve üstü eşleşmeler gösterilir" notu. Test: mock 1. kademe 11 → 8 uyan. Sırada (onay bekliyor): ok/hedef yönü LO/SH etiketinden + yön kuralı formasyonun kendi son mumlarına göre; kanal içi %90 (Veri için).
- 8 Aralık 03:16 s72: Ana ekrandaki uzun "Karşılaştırma Sonuçları" listesi (tüm kütüphane formasyonları, görselleri ve ELENDİ satırları) artık varsayılan KAPALI: "📋 Eşleşme Sonuçları ▾" başlığına dokununca açılır/kapanır (kullanıcı: Veri taramasında sayfa gereksizce aşağı uzuyordu). En iyi eşleşme kartı yerinde. Okuma koduna dokunulmadı; yalnız HTML sarmalayıcı + aç/kapa.
- 8 Aralık 03:26 s73: VERİ TARAMASI SIKI MOD (kullanıcı: "kanal sapma 15, kanal içi 90, yalnız eşleştirmede"): Veri taraması sırasında (window.__veriSiki) kanal payı %20 → %15 (kayıtlı kanal sınırları içeri çekilir: w=(alt-ust)/1.4, her yandan %5·w), kanal içi eşik %80 → %90. Son bölüm %85 ve oran ≥%75 sürüyor. Kamera / Fotoğraf Oku / kütüphane kayıtları değişmedi (%20, %80). Test (mock, otomatik kanallı çizim şemaları): 1. kademe 8 → 6 uyan; kendini tanıma bozulmadı (fotoğraf yolu sıkı değil). DİKKAT: veriden çizilmiş bayrak (SOL, önceden 30/33) sıkı modda elendi → gerçek eşleşmeler de düşebilir; gerçek taramada çok az sonuç çıkarsa kanal içi %85'e esnetilecek.
- 8 Aralık 03:36 s74: 🧩 DİZİLİM PUANI (yalnız gösterim, eleme yok). Eşleştirmede her mumun gövde ortası kendi grafiğinin yüksekliğine göre konumlanır (0–%100); coin mumu formasyondaki karşılığından en fazla %15 saparsa uydu sayılır; dizilim = uyan mum oranı. Kademe/tablo kartlarında "🧩 dizilim %91 (30/33 mum, sapma ≤%15)" (yeşil ≥%80, sarı ≥%60, kırmızı altı). Okuma koduna dokunulmadı. Mock test: gerçek bayrak (ETH ayı bayrağı) %91; rastgele veriler %61–%76 → ayırıcı görünüyor. Sonraki adım: kullanıcının "iyi/zayıf" dediği gerçek örneklerle eşik belirlenip Veri taramasında eleme kuralı yapılacak.
- 8 Aralık 03:42 s75: DİZİLİM KURALI devrede (kullanıcı: "oranı yükselt deneyelim"). Veri taramasında (sıkı mod) dizilim en az %80 (mum başına sapma ≤%15); altı elenir. Kamera etkilenmez. Tetik: 118,65 coini LO·QM 04:05 ile eşleşti ama gözle kahve fincanı+kulp gibiydi (kütüphanede düzgün kahve fincanı kaydı yok → en yakın kayıt seçiliyordu). Mock test: 20 coinde 6 → 1 uyan; kalan tek eşleşme gerçek ayı bayrağı (%91); rastgele veriler (%61–76) elendi; kendini tanıma bozulmadı. Öneri: kullanıcı gerçek bir "LO · Kahve fincanı" kaydı ekleyebilir.
- 8 Aralık 04:03 s76: ⚡ FUTURES bölümü (kullanıcı: Binance uygulamasındaki Futures Gainers/Losers). Kademelerin altında iki satır: "📈 Futures yükselenler • ilk 20" ve "📉 Futures düşenler • ilk 20" (24 sa değişim yüzdesine göre; Binance USDⓈ-M vadeli herkese açık veri: fapi.binance.com /fapi/v1/ticker/24hr ve /fapi/v1/klines). Liste satır açılınca ve HER taramada yeniden çekilir (hızlı değişiyor). Filtre: yalnız ...USDT perpetual, 24 sa hacim ≥1 milyon USDT, stabil/kripto olmayan + Futures'taki hisse kontratları (TSLA…) çıkar. Çiplerde % değişim. Tarama kademelerle aynı (sıkı mod, en iyi 5, grafik, kütüphane görseli). Mock test hatasız. AÇIK SORU: fapi.binance.com'un iPhone Safari'den (CORS) çalışıp çalışmadığı telefonda denenecek; çalışmazsa satırda hata nedeni yazar.
- 8 Aralık 04:06 s77: Futures listesi telefonda ÇALIŞTI (fapi.binance.com CORS tamam; yükselenler Binance uygulamasıyla aynı: BB, SKYAI, BLESS, AZTEC…). Düşenlerde hisse kontratları vardı (SNDK, DJT, GPRO, AAOI, USAR, ZHIPU…). Düzeltme: /fapi/v1/exchangeInfo'dan yalnız underlyingType "COIN" + PERPETUAL + TRADING kontratlar alınır (hisse/emtia çıkar); bilgi alınamazsa ya da alan yoksa genişletilmiş isim listesiyle süzülür (SNDK, DJT, GPRO, AAOI, USAR, MUU, FWDI, SNXX, ZHIPU, ZCSH… eklendi). Mock test hatasız. Telefonda doğrulanacak.
- 8 Aralık 04:17 s78: Dizilim eşiği %80 → %75 (kullanıcı: "biraz esnetelim"; sıkı süzgeçle tüm taramada yalnız LTC bulunmuştu — LO·QM 04:05 ▲, başlangıç 35,23 @03:30 kapanış; 03:45 kapanış 35,35, 04:00 35,32 → yön şimdilik doğru; 5 mum kontrolü 05:00). Diğer sıkı ayarlar aynı (%15 pay, %90 kanal içi, %85 son bölüm, %75 oran).
- 8 Aralık 04:25 s79: 💾 KÜTÜPHANE YEDEĞİ (📚 Kütüphane kartında). "Yedek al": tüm formasyon kayıtları (görsel, kanallar, hedef, adlar) + Benim tablolarım tek JSON dosyası (formasyon-kutuphane-YYYY-AA-GG-SSDD.json); iPhone'da paylaş menüsü açılır (Gmail / Dosyalar / iCloud), yoksa indirilir. "Yedekten yükle": dosya seçilir, aynı adlı kayıtlar atlanır, eksikler eklenir. Neden: kütüphane yalnız Safari hafızasında (localStorage); geçmiş temizleme / uzun süre açmama / telefon değişimi ile kaybolabilir. Kullanıcı yedeği Gmail'e kendine gönderecek. Okuma/eşleştirme koduna dokunulmadı. Test: yedek al → kütüphaneyi sil → geri yükle → kendini tanıma %100, ikinci yükleme tekrar eklemiyor.
- 8 Aralık 04:48 s80: ⏱️ MUM ARALIĞI seçimi (Veri'nin en üstünde): 5 dk / 15 dk / 30 dk (Binance'te 10 dk aralığı yok; kullanıcı "10, 5, 30" istedi → 5/15/30). Seçim telefonda hatırlanır; kademeler, Futures, tablolar ve büyük grafik bu aralıkla çekilir (önbellek aralığa göre ayrı); aralık değişince eski sonuçlar temizlenir. Kartlarda "⏱️ 5 dk • Başlangıç … → 5 mum sonra (SS:DD) kontrol et" (kontrol saati aralığa göre hesaplanır). Kütüphane şekle baktığı için her aralıkta aranabilir. Okuma/eşleştirme koduna dokunulmadı; test hatasız.
- 8 Aralık 05:29 İSABET: LTC (sıkı süzgeçle bulunan ilk eşleşme) LO·QM 12-07 04:05 ▲, başlangıç 35,23 (03:30 15dk kapanış) → 15dk kapanışlar 35,35 / 35,35 / 35,43 / … ; ≈05:00'te ~35,3 (başlangıcın üstünde) → ✅ TUTTU; 05:29'da 35,55 (+%0,9). Hareket küçük ama yön doğru. Not: 04:42–04:52 arası 5/15/30 dk aralıklarında tüm kademe + Futures taramalarında sıkı süzgeçte eşleşme çıkmadı; gündüz denenip gerekirse kanal içi %90 → %85 düşünülecek.
- 8 Aralık 05:40 s81: Dizilim eşiği %75 → %77 (kullanıcı). Mum aralığına 1 dk ve 3 dk eklendi → 1 / 3 / 5 / 15 / 30 dk. Diğer oranlar aynı (pay %15, kanal içi %90, son bölüm %85, oran %75).
- 8 Aralık 06:17 s82: Sonuç kartlarında coin adı başlangıç satırına ("SOL • ⏱️ 5 dk • Başlangıç…") ve kütüphane görseli başlığına ("📚 SOL ↔ Kütüphanedeki: …") da yazılır (ekran görüntülerinde kartın üstü kesildiği için ad görünmüyordu). TAKİP (06:00 civarı, sıkı ayarlar, dizilim %77): 5 eşleşme — 1 dk LO·QM 04:05 ▲ 0,06812 (06:14); 3 dk LO·QM 11-04 02:42 (çelişkili kayıt) 0,3907 (06:15); 3 dk LO·QM 04:05 ▲ 0,1242 (06:18); 5 dk LO·QM 04:05 ▲ 0,1453 (06:20); 5 dk Futures SH·QM 04:08 ▼ 0,03332 (06:20). Adlar bilinmiyor. LO·QM 12-07 04:05 kaydı çok sık eşleşiyor → kullanıcı: kütüphanede sonra kontrol edilecek.
- 8 Aralık 06:47 s83: Futures coinleri (B2 gibi, Spot'ta yok) coin listesinde bulunamıyordu → kademe/Futures/tablo satırlarındaki coin adlarına dokununca büyük grafik + son 6 mum açılır; Futures satırlarındakiler fapi'den çekilir ("📈 B2 (Futures) • 3 dk"). TAKİP: LTC ▲ ✅; DOGE (3dk SH·QM 04:11 ▼ 0,0481, 06:30 kapanış 0,04829) ❌; PROM (5dk LO·QM 04:05 ▲ 4,829) 06:40'ta 4,848 şimdilik ✅ (kontrol 06:50); B2 (3dk Futures SH·QM 04:08 ▼ 0,3867, kontrol 06:45) bekliyor.
- 8 Aralık 06:54 TAKİP SONUÇLARI (sıkı ayarlar): LTC 15dk LO·QM 04:05 ▲ ✅ • PROM 5dk LO·QM 04:05 ▲ 4,829 → 06:45 kapanış 4,846 (+%0,35) ✅ • DOGE 3dk SH·QM 04:11 ▼ 0,0481 → 0,04829 (+%0,4) ❌ • B2 3dk Futures SH·QM 04:08 ▼ 0,3867 → ~0,388 (+%0,3) ❌ (Binance'ten kontrol edildi). Toplam 2/4; LO 2/2, SH 0/2 (piyasa genel yukarı eğilimde olabilir; SH'ler dipten tekrar döndü). 04:05 kaydının iki tahmini de doğru çıktı. Örnek az; takip sürecek.
- 8 Aralık 07:00 s84: 👑 KRAL FORMASYON. Kütüphane kartlarında "👑 Kral yap" düğmesi (kullanıcı işaretler). Kral formasyon: altın çerçeve + 👑, listenin en üstünde, "Sil" düğmesi gizli (önce işaret kaldırılmalı), "Tüm referansları sil"den korunur, tarama sonuçlarında formasyon adının önünde 👑, yedek dosyasında işaretiyle saklanır. KRAL ÖLÇÜSÜ (kullanıcı): en az 7 takip ve en az %70 isabet (7'de ≥5). Sayım NOTLAR'da formasyon bazında tutulur; çıtayı geçen olunca kullanıcıya haber verilir. ŞU ANKİ SAYIM: LO·QM 12-07 04:05 → 2/2 ✅ (LTC 15dk, PROM 5dk) • SH·QM 12-07 04:08 → 0/1 (B2 3dk) • SH·QM 12-07 04:11 → 0/1 (DOGE 3dk). Aralık gözlemi: tutanlar 15/5 dk, tutmayanlar 3 dk (ama ikisi de SH; aralık mı yön mü henüz ayırt edilemiyor).
- 8 Aralık 07:10 s85: ⭐ OTOMATİK PUAN + 📒 OTOMATİK TAKİP. Kullanıcı kuralı: taramada her yakalama, kütüphanedeki formasyona O ARALIKTA +1 ⭐ puan (aynı coin+formasyon+aralık 5 mum içinde tekrar yakalanırsa sayılmaz); aynı aralıkta 10 puan → o aralık için otomatik 👑 (ör. "👑 15 dk"; silinemez). Ek olarak (bilgi amaçlı) her yakalama 📒 Otomatik takip'e kaydedilir; 5 mum dolunca site 5. mum kapanışını Binance'ten (Futures için fapi) kendisi çeker, ✅/❌ yazar ve formasyon kartına "(x/y tuttu)" olarak ekler. Kart alt bilgisi: "⭐ 15 dk: 3/10 puan (2/2 tuttu) • 5 dk: …". Kontrol sayfa açıkken dakikada bir / açılınca. Yön: kartta gösterilen hedef ▲/▼ (yoksa LO/SH). Elle takip edilen ilk 4 sonuç bir kez işlendi (04:05: 15dk 1/1, 5dk 1/1; 04:08 3dk 0/1; 04:11 3dk 0/1). Not: puan yakalama sıklığını ölçer, doğruluğu değil — "tuttu" sayısı ayrıca izlenmeli. Test (mock) hatasız. Kayıtlar ve puanlar kütüphane yedeğine dahil (takip listesi değil).
- 8 Aralık 07:20 s86: Sonuç kartında kütüphane görseli açıkken "📚 Kütüphanede göster" (kütüphaneyi açar, o formasyonun kartına kaydırır, mavi vurgular) ve "🔍 Büyük aç" (kanallarla büyük görünüm) düğmeleri. Not: kütüphane kaydında yalnız KESİME KADAR olan orijinal (kesimin sağı atılmış) saklanıyor; kesilmemiş tam fotoğraf kayıtta yok — kullanıcının Fotoğraflar'ında (QM 12-07 04:05 → 7 Aralık ~04:05 ekran görüntüsü).
- 8 Aralık 19:06 ZAMAN GÖZLEMİ: DOGE (sabah 06:15, 3dk SH·QM 04:11 ▼ 0,0481) 5 mumda ❌ (0,04829); akşam 18:00 sert düşüşle 19:04'te 0,04793 (başlangıcın %0,35 altı). Kullanıcı: "tam olarak tutmadı, zaman önemli" → kural 5 mum olarak kalıyor (sonuç ❌). WTI orijinal QM örneğindeki gibi hareket geç gelebiliyor; ileride formasyona göre kontrol süresi düşünülebilir. Akşam takip: ARB 15dk SH·QM 11-03 21:15 ▼ 0,1035 (kontrol 19:45), BLESS 3dk Futures LO·QM 04:05 ▲ 0,01653 (kontrol 19:06; gözle kahve fincanı+kulp da var).
- 8 Aralık 19:28 s87: Takip ölçüsü (kullanıcı): "site bulduğu fiyattan beklenen yöne gitti mi?" — 5 mum sonra kapanış başlangıcın doğru tarafında → ✅, ters tarafında → ❌, fark %0,05'ten az → ➖ yatay (skora sayılmaz). Tetik: BLESS 3dk LO 0,01653 → 5. mum kapanışı tam 0,01653 (sonra 0,01673'e çıktı). TAKİP DURUMU: LTC 15dk ▲ ✅, PROM 5dk ▲ ✅, DOGE 3dk ▼ ❌, B2 3dk ▼ ❌, BLESS 3dk ▲ ➖ yatay (sonra +%1), ARB 15dk ▼ bekliyor (19:45). 3 dk aralığı bu sistem için gürültülü görünüyor (3 dk'da 0 doğru).
- 8 Aralık 19:49 UZUN TAKİP (kullanıcı: "site sadece yön verir; zamanla o yöne gidiyor mu, ara ara bakıyoruz — 5/3 mum değil"): BLESS 3dk Futures LO·QM 04:05 ▲ 0,01653 → 19:46 0,01691 (+%2,3, ~19 mum; en yüksek 0,01715 +%3,8) 🟢 yön tuttu, takip sürüyor. ARB 15dk SH·QM 11-03 21:15 ▼ 0,1035 → 19:45 0,1039 (+%0,4, 6 mum) ⏳ sert düşüş sonrası yatay sıkışma; ölçü: 0,1031 altı çalışıyor, 0,1050 üstü tutmadı. 04:05 bugün LO yönünde 3/3 (LTC, PROM, BLESS). Öneri bekliyor (s88): takip süresi = formasyonun kendi devam mum sayısı, beklenen hareket = kayıtlı 🔮 tahmin, canlı 🟢/🔴.
- 8 Aralık 20:21 UZUN TAKİP SONUCU: ARB 15dk SH·QM 11-03 21:15 ▼ 0,1035 → 20:16 0,1029 (−%0,6; en düşük 0,1026 −%0,9; 8 mum; 5 mumda yatay görünüyordu, sonra kırdı) ✅. BLESS 3dk Futures LO·QM 04:05 ▲ 0,01653 → 20:17 0,01697 (+%2,7; en yüksek ~0,0172 +%4; ~29 mum; hiç başlangıcın altına inmedi) ✅. Kullanıcı: "2 formasyon da doğru yönde". Gözlem: hareket 5 mumdan sonra geliyor → s88 (formasyonun kendi devam süresiyle takip) önerisini destekliyor. Bugünkü karne: LO·QM 04:05 3/3 (LTC, PROM, BLESS), SH·QM 11-03 21:15 1/1, SH 04:08/04:11 0/2 (3dk, 5 mumla ölçülmüştü).
- 8 Aralık 20:30 s88: Kullanıcı panel değişikliği istemedi ("gerek yok, sadece formasyonlara +1 ekle"). Bir kerelik düzeltme (skorTohum2): SH·QM 11-03 21:15 → 15 dk tuttu +1 (ARB), LO·QM 12-07 04:05 → 3 dk tuttu +1 (BLESS). Otomatik takip bunları 5 mumda ❌/➖ yazdıysa "✅ (uzun takip)" olarak düzeltilir (skor sayısı iki kez artmaz); takipte kaydı yoksa skor ve ⭐ puan +1 eklenir. Takip paneli ve okuma/eşleştirme aynı. Test (mock) hatasız; ikinci açılışta tekrar eklemiyor.
- 8 Aralık 20:40 s89: ➕ ELLE SKOR (kullanıcı: "skor kütüphanedeki formasyonların altında +1 görünsün, tıklanınca +2 olup yukarı çıksın, +10'da kral"). Her kütüphane kartında büyük "+N / 10" düğmesi: N = tüm aralıklardaki "tuttu" sayısı + kullanıcının elle eklediği (ref.elleSkor). Dokun → +1; 10'a ulaşınca formasyon otomatik 👑 kral (silinemez). Küçük "−" yanlış dokunuşu geri alır (yalnız elle eklenenden düşer). Kütüphane sıralaması: önce krallar, sonra skoru yüksek olan üstte. Başlangıç: LO·QM 04:05 = +3 (LTC, PROM, BLESS), SH·QM 11-03 21:15 = +1 (ARB). Okuma/eşleştirme aynı. Test (mock) hatasız.
- 8 Aralık 21:15 s90: 🧠 SMC katmanı (kullanıcı: "çizimler genel kabul görmüş Smart Money kriterlerine göre olsun"). Veri'deki büyük grafikte "🧠 SMC" düğmesi: açılınca 120 mum çekilir ve grafiğin üstüne çizilir — salınım tepe/dip = 5+5 mum pivot (LuxAlgo internal uzunluğu 5); kırılım KAPANIŞLA (aynı yön BOS, yön dönüşü CHoCH; son 3); Order Block = kırılım bacağındaki en uç mum (talep: en düşük dipli, arz: en yüksek tepeli), ötesinde kapanış olunca silinir (yönüne göre son 2); likidite süpürme = fitil salınım seviyesini geçer, kapanış içeride (son 1); EQH/EQL ≤ 0,1×ATR(14); Premium/Discount = aralığın %50'si denge. Grafiğin altında özet: son yapı ve yön (LO/SH), bölge, talep/arz OB aralıkları, son süpürme + kurallar. Etiketler çakışmasın diye kaydırılır. Yalnız çizim; okuma/eşleştirme ve kütüphane aynı. Mock (BLESS benzeri) test hatasız.
- 8 Aralık 21:50 KLASİK FORMASYON KATALOĞU (kullanıcı: "hepsini bulalım önce, gerekirse senin çizimine güveniyorum"; önce konuşmada gösterilecek, onaydan sonra kütüphaneye). araclar/formasyon_ciz/ciz7.py → formasyonlar/klasik/ (18 şema, 30–34 mum, Binance ölçüsü, düzensiz dalga; SH'ler LO'nun aynası + SH tepe fitili). Okuyucu testi: 18/18 tüm mumlar okundu. Tanımlar (kaynaklar): Kahve fincanı — önce yükseliş, U (V değil) fincan, derinlik ≈ önceki yükselişin 1/3'ü (en fazla 1/2), kulp üst yarıda, sığ (StockCharts, CMC Markets, tastytrade, O'Neil); Ters fincan aynası. İkili dip/tepe — iki dip birkaç % içinde, aradaki tepe boyun çizgisi, kapanışla kırılım (tastytrade, Capital.com, Forex.com). OBO/Ters OBO — omuz < baş > omuz, omuzlar benzer, iki geri çekilme boyun çizgisi (TradingView, BabyPips, IG). Üçgenler — yükselen: düz tavan + yükselen dipler; alçalan: düz taban + alçalan tepeler; simetrik: alçalan tepe + yükselen dip; her kenarda ≥2 temas (BabyPips, CMC, LuxAlgo). Bayrak — direk + direğe karşı paralel kanal; Flama — direk + küçük simetrik üçgen (Wikipedia, StockCharts, CMC, OANDA). Dikdörtgen — paralel destek/direnç arası yatay, trend yönünde kırılım (CFI). Takozlar 7 Aralık ciz5 (kaynaklı). Eski LO_kahve_fincani/LO_ters_OBO/SH_OBO şemalarının yerine geçer.
- 8 Aralık 22:05 s91: 📐 KLASİK FORMASYONLAR → KÜTÜPHANE (kullanıcı: "kütüphaneyle karşılaştır; aynı olanı çıkar ama silme; farklı olanı ekle; aynı olanları ekranda göster"). 📚 Kütüphane kartında "📐 Karşılaştır ve ekle": formasyonlar/klasik/liste.json'daki 18 şema (ad "LO · Kahve fincanı" biçiminde) tek tek kütüphaneyle karşılaştırılır — aynı ad, aynı görsel ya da aynı yön (LO/SH) + aynı tür adı (Türkçe harf/alt çizgi/numara farkı yok sayılır; ör. LO_09_Kahve_Fincani = LO · Kahve fincanı, SH_OBO = SH · OBO) → "aynı": eklenmez, mevcut kayıt silinmez, ekranda yan yana (yeni şema | kütüphanedeki) gösterilir. Farklı olanlar {name,src,klasik:true} olarak eklenir (Görsel Ekle ile aynı yol). İkinci basışta hiçbir şey tekrar eklenmez. Kullanıcı sorusu: şemalar kesim yapılmayacak grafikler mi? → Evet: şemalar zaten kırılımdan ~2 mum sonra biter (kesilmiş hal); devam/tahmin bölümü yok. Test (yerel sunucu): kütüphanede LO_boga_bayragi, LO_09_Kahve_Fincani, SH_OBO varken 15 eklendi, 3 aynı gösterildi; tekrar → 0 eklendi.
- 9 Aralık 02:20 TAKİP 1 (yeni): DODO • 30 dk • LO·QM 12-07 04:05 ▲ • bulunan 0,0353 (01:30 mumu kapanışı). Grafik: 0,0339 dibinden 0,0359'a yükseliş, ardından geri çekilme — kütüphanedeki 04:05 (yükseliş kanalı → geri çekilme → yeşil devam) ile aynı sıra. Uzun takip; ölçü: 0,0359 üstü çalışıyor, 0,0345 altı bozuluyor. 04:05 bu kez 30 dk'da (ilk kez).
- 9 Aralık 02:21 TAKİP 2 (yeni): ZEST • 30 dk • LO·QM 12-07 03:41 ▲ • bulunan 0,1244 (01:30 kapanışı). Grafik: 0,1043'ten sert yükseliş (iğne ~0,1230), sert düşüş, yuvarlak toparlanma ve merdiven yükselişle yeniden tepe (fincan benzeri). 03:41 ilk kez yakalandı. Ölçü: ~0,1265 (son iğne) üstü çalışıyor, 0,1190 altı bozuluyor.
- 9 Aralık 02:27 TAKİP 3 (yeni): ZAMA • (saat ekseninden 15 dk) • LO·QM 12-06 23:52 • bulunan 0,04446. DİKKAT: bu kaydın adı LO ama kütüphane görselindeki hedef KIRMIZI aşağı (hzHedef çelişkisi, 11-04 02:42'deki gibi). Grafik de formasyonun sonu gibi: 0,0458'den düşüş, 0,0439 dip, 0,0450'ye tepki, şimdi yeniden düşüş. Ölçü: 0,0439 altı ▼ (görseldeki hedef), 0,0452 üstü ▲ (addaki LO). Sonuç hangi yön doğruymuş gösterecek.
- 9 Aralık 02:28 TAKİP 4 (yeni): BSV • 15 dk • LO·QM 12-07 04:05 ▲ • bulunan 15,56 (02:00 kapanışı). Grafik: 13,9'dan 16,4'e yükseliş kanalı, sert geri çekilme 15,2'ye, toparlanma başlangıcı — 04:05 sırasının aynısı. Ölçü: 16,4 üstü çalışıyor, 15,10 altı bozuluyor. 04:05 bu gece 2. kez (DODO 30 dk, BSV 15 dk).
- 9 Aralık 02:31 TAKİP 5 (yeni): TAKE • (saat ekseninden ~5 dk) • LO·QM 11-04 02:42 • bulunan 0,04347. Yine çelişkili kayıt: ad LO, görseldeki hedef kırmızı ▼. Grafik: 0,0429'dan 0,0445'e yükseliş, yatay tepe, son mum sert kırmızı (iğne 0,0429) → görseldeki ▼ başlamış görünüyor. Ölçü: 0,0429 altı ▼, 0,0445 üstü ▲. Bu gece 2 çelişkili kayıt (23:52 ZAMA, 02:42 TAKE) — sonuçlara göre bu kayıtların LO/SH adı düzeltilmeli mi karar verilecek.
- 9 Aralık 02:40 QM 11-04 02:42 SORUNU: kullanıcı "sorunlu; LO açılmış SH görünüyor; orijinal halini bulmamız lazım". Kökeni (4 Kasım notları): Binance BTCUSDT 15 dk, iPhone fotoğrafı (2x), 41 mum, 4 Kasım 02:42 civarı; hedef ▼ hesaplandı ve 03:11'de büyük kırmızı mumla TUTTU (o gün aşağı gitti). Orijinal: telefondaki 4 Kasım ~02:40 BTC fotoğrafı ya da Binance BTCUSDT 15 dk grafiği 4 Kasım 00:00–06:00. Ad düzeltmesi (LO→SH, s92) hazırlandı ama YAYINLANMADI (git stash) — orijinal görülüp karar verilince.
- 9 Aralık 02:54 ORİJİNAL DOĞRULAMA: kullanıcının açtığı TradingView TFlab WTI 1s orijinali (Entry/TP1/TP2 yukarıda, SL aşağıda = yükseliş QM) "LO · QM 11-03 21:18" kaydına ait → 21:18 LO doğru. (02:52'de bunu yanlışlıkla 04:05'e bağladım; düzeltildi — 04:05'in orijinali hâlâ doğrulanmadı.) Sorunlu kayıt ayrı: "LO · QM 11-04 02:42" (Binance BTC 15 dk iPhone fotoğrafı, hedef ▼).
- 9 Aralık 03:05 s92: 11-04 02:42 ORİJİNALİ BULUNDU (kütüphane kaydındaki saklı fotoğraf, "🔍 Büyük aç"): Binance BTCUSDT 15 dk, başlangıç 2026-11-03 20:30, tepe 78.063,30. Sıra: yükselen kanal → yatay bant → ikinci yükselen kanal → 78.063 tepe → geri çekilme ve tepenin altında yatay bant (daha düşük tepe) → kesim; ardından 03:11 büyük kırmızı mum (▼ tuttu). Okuma: yükselişin sonunda tepe yapan düşüş (SH) QM; ad LO yanlış. Kullanıcı: "LO açılmış SH görünüyor". → s92 yayınlandı: "LO · QM 11-04 02:42" → "SH · QM 11-04 02:42" (yalnız ad; görsel/kanallar/hedef ▼/puan-skor aynı; eski ad adEski'de; takip panelinde de yeni ad). Bir kez çalışır (adDuzelt1). Test hatasız.
- 9 Aralık 03:07 Kullanıcı 11-04 02:42'yi (Binance kamera TEST kaydı) kütüphaneden SİLDİ ("deneme yapacak durumu geçtik"). TAKE takibi (takip 5) bu kayda bağlıydı → değerlendirme dışı. Sıradaki şüpheli: LO · QM 12-06 23:52 (ad LO, hedef ▼; ZAMA takip 3) — orijinali "🔍 Büyük aç" ile kontrol edilecek.
- 9 Aralık 03:08 12-06 23:52 ORİJİNALİ (Büyük aç): TradingView Bitcoin/USD 15 dk BITSTAMP, SMC çizimli kaynak — düşüş, $$$ likidite süpürme (dip), MSS (yapı kırılımı ↑), OB (turuncu talep bölgesi), yazarın oku: fiyat OB'ye geri çekilip (küçük V) sonra YUKARI üst çizgiye. → Kaynak LO; ad DOĞRU. Sorun site hedefi: kesim OB'ye dönüşte yapıldığı için son mumlardan ▼ hesaplandı (aslında OB'ye son dokunuş). Öneri: kaydın hedefini ▲ yap (yalnız hedef/renk). ZAMA takibi LO olarak değerlendirilir; 0,0439'a iniş OB dokunuşu olabilir, asıl ölçü yukarı.
- 9 Aralık 03:15 12-06 23:52 DÜZELTME (kullanıcı: "sorun orijinalde 2 yeşil mum olmaması, çizgi ok işaret ediyor; orijinale 2 yeşil mum ekle"). Kullanıcının "Büyük aç" ekran görüntüsünden (Sığdır çalışmadı; sol kenar kayıtlı kırpımda zaten öyle) son kırmızı mumdan sonra OB içinde 2 yeşil mum çizildi (gövde/fitil oranı ve renk grafikten; aralık 13 px), sağdaki ok, kırmızı kesikli kutu ve OB'nin sağ kısmı silindi. Dosya kullanıcıya gönderildi (LO_QM_12-06_2352_2yesil.png); üçüncü taraf kaynaklı olduğu için GitHub'a konmadı. Kullanıcı Hazırla ile yeniden kaydedecek (hedef ▲ beklenir), eski 23:52'yi silecek. Not: zoom'daki "Sığdır" düğmesi bu kayıtta çalışmadı → sonra bakılacak.
- 9 Aralık 03:16 Kullanıcı 12-06 23:52'yi 2 yeşil mumlu görselle Hazırla'da yeniden kaydetti ("hallettim").
- 9 Aralık 03:20 KÜTÜPHANE KAYBI ANALİZİ: Kullanıcı 16 referans gördü (beklenen ~26). Sebep (büyük ihtimal): localStorage (~5 MB) dolu → 8 Ara 21:44 klasik ekleme saveReferences'te QuotaExceeded ile başarısız; hata yalnız küçük yazıyla gösterildi, ikinci basış bellekteki (kaydedilmemiş) kayıtları "zaten var 18" saydı; sayfa yenilenince 18 şema kayboldu. 02:42 silinince yer açıldı → yeniden basınca 17 → 35, yenileme sonrası 35 KALDI ✅. Kullanıcı 💾 yedek aldı. ÖNERİ s93 (sabah, onay bekliyor): (1) kayıt başarısızsa büyük kırmızı uyarı + eklenenler geri alınsın (tüm saveReferences çağrıları); (2) kütüphane IndexedDB'ye taşınsın (çok daha büyük alan; okuma/eşleştirme aynı).
- 9 Aralık 03:28 s93: Sonuç kartında "📚 COIN ↔ Kütüphanedeki: …" başlığının hemen altına büyük sarı satır: "⏱️ 30 dk • Başlangıç 0,1244 (01:30)" (kullanıcı: ekran görüntüsünde kartın bu kısmı görünüyor, dakika orada da yazsın). Yalnız görünüm. (Not: IndexedDB/kayıt uyarısı önerisi s94'e kaydı.) TAKİP: ZEST 30dk LO·QM 03:41 0,1244 → 03:23 0,1269 (+%2,0; en yüksek 0,1274; 0,1265 kırıldı) ✅. DODO 30dk LO·QM 04:05 0,0353 → 03:22 0,03558 (+%0,8; 0,0359 henüz kırılmadı) 🟢 sürüyor.
- 9 Aralık 03:32 TAKİP DURUMU: ZAMA 15dk LO·QM 23:52 0,04446 → 03:27 0,04429 (−%0,4, 5 mum, 0,04425–0,0445 yatay) ⏳. BSV (yalnız Futures; Spot'ta yok, Futures ilk 20'den düştü → Binance uygulamasından) 15dk LO·QM 04:05 15,56 → 03:32 15,60 (+%0,3, ~6 mum; tepe 16,37 kırılmadı, dip ~15,2) ⏳. Kullanıcı yanlışlıkla BSW açtı (verisi eski: son mum 05:45, muhtemelen işlem durmuş/kaldırılmış).
- 9 Aralık 03:47 KARNE (11 takip; biten 7: 5✅ 2❌ ≈%71). ❌'ler DOGE ve B2: ikisi de 3 dk, SH, 5 mumla ölçülmüştü (uzun takip kuralından önce; DOGE akşam yön tuttu). Kullanıcı: 'sorun 3 dk grafiği diyebilir miyiz' → şimdilik büyük ihtimal: 3 dk gürültü + erken ölçüm (BLESS 3 dk uzun takipte tuttu). Ağırlık 15/30 dk taramalara.
- 9 Aralık 04:10 FORMASYON BİTİŞ ANALİZİ (kullanıcı: "yön doğru ama formasyonun bitiş noktası önemli; bitmeden biraz önce bilgi versin — örn. fincan 2→8 ise 7,5 göstersin; her formasyon farklı biter, tek tek değerlendir"). Kaynak: kullanıcının yedeği formasyon-kutuphane-2026-12-08-2250.json (18 kayıt; klasikler o an kaydedilmemişti). Devamı olan kayıtlar (hareket = formasyon boyuna oran; c0 = ilk devam mumunun açılışı):
  21:14 LO: uç +%83, 35. mum, %80'e 28. mumda, sonra %60 geri verdi • 21:15 SH: uç −%82, 39. mum, %80'e 28., sonra sert dönüş (%164) • 21:16 SH: −%51, 8. mum, %80'e 8., sonra %85 geri • 21:17 SH: −%39, 5. mum (devam yalnız 5 mum), %80'e 4. • 21:18 LO: +%89 (tahmin), uç 5. mum, %80'e 4., %38 geri • 02:50 LO: +%79, 10. mum, %80'e 4. mumda (2. mumda %78), sonra neredeyse hepsini geri verdi.
  Gözlem: hareketler formasyon boyunun %40–90'ı; %80'e uçtan çok önce varılıyor; uçtan sonra %40–85 geri dönüş → "yaklaşan bitiş" = formasyonun KENDİ uç hareketinin ~%80'i mantıklı.
  Devamı OLMAYANLAR: 02:42 (silindi), 02:48, 03:41, 04:05, 04:06, 04:07, LO 04:08, SH 04:08, 04:09, 04:10, 04:11 → temiz çizim (kesimde bitiyor), bitiş bilgisi yok → QM kuralı (TP1 = önceki tepe/dip, TP2 = ötesi; TFlab örneğinde Entry/TP1/TP2) ya da kaynak görsel bulunursa devamı. Aynı görselli kopyalar: 03:41=04:06, LO 04:07=LO 04:08, SH 04:08=SH 04:09 (puanı bölüyor). 23:52'nin eski devamı ok çizimiydi (yeniden kaydedildi).
- 9 Aralık 04:15 YEDEK 2 (formasyon-kutuphane-2026-12-09-0318.json, 35 kayıt, s92): 17 QM + 18 klasik. 23:52 yeni adla 'LO · QM 12-09 03:15' kaydedilmiş (devam 0, hedef yukarı); eski 23:52 ve 02:42 yok. Skorlar: 04:05 15m/5m/3m 1/1 (puan 15m:2, 5m:1, 3m:1, 30m:1), 21:15 15m 1/1, SH 04:08 ve SH 04:11 3m 0/1, 03:41 puan 30m:1 (ZEST +1 henüz eklenmemiş). Devamı olan yine yalnız 21:14, 21:15, 21:16, 21:17, 21:18, 02:50.
- 9 Aralık 04:25 ÖNEMLİ BULGU — "QM 12-07" kayıtlarının asıl kimliği (kullanıcı: "son eklenenleri sen hazırladın, kontrol et"): 7 Aralık 03:40–03:50 Claude şemaları (araclar/formasyon_ciz ciz.py/ciz2.py), kullanıcı kaydederken hepsine "QM" adı verilmiş. Mum sayısı + görsel karşılaştırmayla: 03:41 = 04:06 = LO_kahve_fincani (eski, 29 mum) • 04:05 = LO_BOS_OB (22 mum; yükseliş → BOS → OB'ye geri çekilme → dönüş) • LO 04:07 = LO 04:08 = LO_ters_OBO (26) • SH 04:08 = SH 04:09 = SH_BOS_OB (22) • SH 04:10 = SH_kelebek (21, harmonik) • SH 04:11 = SH_OBO (26). 02:48/02:50 = kullanıcının BTC 22 Temmuz 2024 (OKX 15m, Extreme POI) temizlenmiş görselinden 2 kesim. 12-09 03:15 = Bitstamp 15m SMC (eski 23:52). → En çok tutan "04:05" aslında SMC BOS + OB devamı. Bitiş kuralları türüne göre: BOS+OB → önceki tepe (likidite) ve itki bacağı kadar uzantı; kahve fincanı → derinlik kadar; ters OBO/OBO → baş–boyun mesafesi; kelebek → AD bacağının %38,2 / %61,8'i; 02:50 devamı ölçüldü (+%79).
- 9 Aralık 04:40 s94: 🎯 FORMASYON BİTİŞİ eşleştirme ekranında (kullanıcı önceliği: "yakalanan formasyonun değerleri okunup formasyondaki değer ve LO/SH oranına göre bitiş değeri sunulsun"; "bitmeden önce bilgi versin" — fincan 2→8 ise 7,5). Hesap: boy = eşleşen penceredeki (formasyonun mum sayısı kadar son kapanmış mum) en yüksek − en düşük GERÇEK fiyat; bitiş = başlangıç ± oran × boy (LO +, SH −); ⚠️ Yaklaşan bitiş = hareketin %80'i. Oran kaynağı: (1) devamı kayıtlı formasyonlarda kendi devamındaki en uç hareket (hzTahmin yukari/asagi; + uç kaçıncı mumda ve %80'e kaçıncı mumda, ≈süre); (2) devamsız şemalarda kaynak ölçülü hareket kuralı, şema pivotlarından: BOS+OB .42 (04:05, SH 04:08/04:09), eski fincan .52 (03:41/04:06), ters OBO/OBO .51 (04:07/04:08/04:11), kelebek TP2 .41 (04:10), SMC 12-09 03:15 .47; klasikler: fincan .35, ikili dip/tepe .375, OBO .45, yükselen/alçalan üçgen .40, simetrik .43, bayrak .68, flama .53, dikdörtgen .17, düşen takoz .70, yükselen takoz .13. Kart: yeşil/kırmızı kutu "⚠️ Yaklaşan bitiş X (±%) • 🎯 Formasyon sonu ≈ Y • hareket = boyun %Z'i • kural". Okuma/eşleştirme aynı. Mock test (ETH ayı bayrağı) hatasız.
- 9 Aralık 04:39 TAKİP 6 (yeni, ilk KLASİK şema eşleşmesi): ZEC • 15 dk • SH · Yükselen takoz ▼ • bulunan 763,08 (04:15 kapanışı). Grafik: 731'den sert yükseliş, daralan yükselen takoz, 777 tepe, ardından kırmızı kırılım. s94 kuralı (oran .13): boy ≈ 47,7 → formasyon sonu ≈ 756,9, yaklaşan bitiş ≈ 758,1. Ölçü: 757 altı hedef ✅, 777 üstü bozuldu.
- 9 Aralık 04:39 TAKİP 7 (yeni): ANTB • 15 dk • SH·QM 12-07 04:08 (asıl: SH BOS+OB) ▼ • bulunan 115,38 (04:15 kapanışı). Grafik: 120'ye iğne, düşüş, 115–117 yatay, 113,6'ya yeni dip (BOS), şimdi 115,4–116'ya geri çekilme (OB testi) — şemadaki sıra. s94 (oran .42): boy ≈ 7 → sonu ≈ 112,5, yaklaşan ≈ 113,0. Ölçü: 113,6 altı çalışıyor, 117,2 üstü bozuldu. (SH 04:08'in 15 dk'daki ilk testi; 3 dk'da B2 ❌ erken ölçülmüştü.)
- 9 Aralık 04:42 TAKİP 8 (yeni, klasik): ZK • 15 dk • SH · Ayı flaması ▼ • bulunan 0,00611 (04:15 kapanışı). Grafik: 0,0064–0,0065 yatay, sert düşüş (direk) 0,0062'ye, küçük tepki (flama, 0,00626), aşağı kırılım. s94 (oran .53): boy ≈ 0,00042 → sonu ≈ 0,00589, yaklaşan ≈ 0,00593. Ölçü: 0,00593 altı hedef ✅, 0,0063 üstü bozuldu.
- 9 Aralık 04:43 TAKİP 9 (yeni): MMT • 15 dk • SH·QM 12-07 04:08 (SH BOS+OB) ▼ • bulunan 0,1046 (04:15). Grafik: 0,1043–0,1065 dalgalı yatay, 0,1037'ye dip, 0,1052'ye tepki, kırmızı dönüş. Şekil ANTB kadar net değil (yatay ağırlıklı). s94 (.42): boy ≈ 0,0029 → sonu ≈ 0,1034, yaklaşan ≈ 0,1036. Ölçü: 0,1037 altı çalışıyor, 0,1055 üstü bozuldu. SH 04:08 bu gece 15 dk'da 2. kez (ANTB, MMT).
- 9 Aralık 04:45 TAKİP 10 (yeni, klasik): APR • 15 dk • SH · Ayı flaması ▼ • bulunan 0,02308 (04:15). Grafik: ~0,0262 tepeden düşüş (direk) 0,0239'a, küçük flama 0,0239–0,0242, aşağı kırılım. s94 (.53): boy ≈ 0,0033 → sonu ≈ 0,0213 (−%7,6), yaklaşan ≈ 0,0217. Ölçü: 0,0217 altı hedef ✅, 0,0240 üstü bozuldu. Ayı flaması bu gece 2. kez (ZK, APR).
- 9 Aralık 04:55 s95 (kullanıcı: 'formasyonu görmek için çift tıklıyoruz ama geç açılıyor; görseller büyük, ekranı kaplıyor'): Veri kartında touch-action:manipulation (iPhone tek dokunuşta hemen tepki, çift dokunma yakınlaştırması beklenmez); sonuç kartındaki kütüphane önizlemesi en fazla 150 px (önce 300) — büyük görünüm için '🔍 Büyük aç'; önizleme önbellekte (ilk çizimden sonra JPEG olarak saklanır, sonraki açılışlar anında). Test: aç/kapa 3 kez ~0,1 sn, yükseklik 150 px. Okuma/eşleştirme aynı. Ayrıca: ZK hem tabloda (04:15) hem Futures düşenlerde (04:30) yakalandı — tek takip sayılır.
- 9 Aralık 05:03 MOLA SONRASI 1. KONTROL (3 mum, 15 dk): ZEC 763,08→764,64 (+%0,2; 04:30'da 759,15'e indi) ⏳ • ANTB 115,38→115,87 (+%0,4, dar bant) ⏳ • ZK 0,00611→0,00617 (+%1,0, 04:30'da 0,00609, sonra 3 yeşil tepki) ⏳🔴 • MMT 0,1046→0,1050 (+%0,4; bozulma 0,1055'e yakın) ⏳ • APR 0,02308→0,02307 (%0; 04:45'te 0,02301 yeni dip, yatay) ⏳. Hepsi kırılım sonrası dinlenmede; hedeflere (yaklaşan bitiş) henüz ulaşılmadı, hiçbiri bozulmadı.
- 9 Aralık 05:17 s96 (kullanıcı: "Yaklaşan bitiş yazısı aynı kalsın, detaylar üstüne tıklayınca açılsın"): bitiş kutusu <details>: "⚠️ Yaklaşan bitiş: X (±%) ▸ ayrıntı" hep görünür; dokununca 🎯 formasyon sonu, oran, süre, kural, boy açılır. s94 telefonda çalışıyor (SUI kartı ekran görüntüsü).
- 9 Aralık 05:17 TAKİP 11 (yeni): SUI • 5 dk • SH·QM 12-07 04:08 (SH BOS+OB) ▼ %95 (kanal 22/22, son bölüm 6/6, dizilim %86) • bulunan 0,589 (05:05 kapanışı). Site: yaklaşan bitiş 0,5865 (−%0,4), sonu ≈ 0,5859 (−%0,5), boy 0,0073. Ölçü: 0,5865 altı ✅, ~0,5925 üstü bozuldu. 5 dk → 10 dk'da bir bakılmalı. SH 04:08 bu gece 3. kez (ANTB, MMT, SUI).
- 9 Aralık 05:20 s97 (kullanıcı: "Yaklaşan bitiş başlangıcın altına da yazılsın, orta yazıda"): kütüphane başlığındaki "⏱️ dk • Başlangıç X (saat)" satırının altına aynı boyda sarı "⚠️ Yaklaşan bitiş Y (±%)". Ekran görüntüsünde kartın alt kısmı görünse de bitiş okunur. Test hatasız.
- 9 Aralık 05:17 TAKİP 12 (yeni): ZEC • 5 dk • SH · Ayı flaması ▼ • bulunan 759,30 (05:05). Aynı coin 15 dk'da yükselen takozla da takipte (763,08) — farklı dakika, ayrı takip. Grafik: 772'den düşüş, küçük flama, 759'a kırılım.
- 9 Aralık 05:25 s98 (kullanıcı: 'çekilen formasyon bu ekranda neden görünüyor' → Veri okumasında gizlensin): Veri taraması okuma motorunu kullandığı için son coinin okuması sayfadaki 📷 1. Çekilen Grafik / 🎯 2. En Yakın Formasyon / 📋 Eşleşme Sonuçları kartlarına yazılıyordu. Artık Veri okuması sırasında body.veriModu → bu üç kart gizli; kamera Tara ya da Fotoğraf Oku kullanılınca yeniden görünür. Durum satırı tarama sonunda '📡 Veri taraması bitti • sonuçlar Veri bölümünde.' Okuma aynı. Test: üç kart display:none, hata yok.
- 9 Aralık 05:35 s99 SON MUM KURALI (kullanıcı: 'formasyon kütüphaneye eklediğim son mumları dikkate almak zorunda; formasyon hâlâ başlamamış, bizim için son mumlar önemli'; tetik: SAGA 5 dk LO Düşen takoz — şemanın sonundaki 2 yeşil kırılım mumu SAGA'da yoktu, son mumlar kırmızıydı → erken eşleşme). kanal20Kontrol'de sıkı modda (yalnız Veri): formasyonun son 2 mumunun yönü (yeşil/kırmızı) coinin son 2 kapanmış mumuyla aynı değilse elenir (sonMum, sonMumElendi). Kamera/Fotoğraf Oku değişmedi. Kademe açıklamasına 'son 2 mum yönü formasyonla aynı' eklendi. Test: ETH ayı bayrağı aynı yön → uydu; son 2 mum ters çevrilince → elendi (0 uyan). SAGA takibi: 0,0136 üstü yeşil kapanış = formasyon tamamlandı, 0,01338 altı = takoz aşağı sürüyor.
- 9 Aralık 05:36 ZEC 15 dk Yükselen takoz ▼ 763,08 → 05:35 753,13 (−%1,3; en düşük 752,76; 5 mum). Yaklaşan bitiş ~758 ve sonu ~757 05:00 mumunda geçildi (dip 756,59, kapanış 757,05) ✅ HEDEFE VARDI. Hareket tahminin üstünde (oran .13 → gerçek ≈ .21 boy 47,7'ye göre) → yükselen takoz oranı düşük kalmış olabilir, birkaç örnek sonra güncelle. ZEC 5 dk Ayı flaması 759,30 → 753,13 (−%0,8) 🟢 yön tuttu.
- 9 Aralık 05:36 ANTB 15 dk SH 04:08 ▼ 115,38 → 114,45 (−%0,8; 05:00/05:15/05:30 üç kırmızı mum; OB testi 115,9'da bitti) 🟢 yön tuttu, yaklaşan bitiş ~113,0 henüz değil.
- 9 Aralık 05:37 ZK 15 dk Ayı flaması ▼ 0,00611 → 0,0061 (−%0,2): 0,00617'ye tepki bitti, 05:15/05:30 kırmızı, dip 0,00609 ⏳🟢 (hedef ~0,00593).
- 9 Aralık 05:37 MMT 15 dk SH 04:08 ▼ 0,1046 → 0,1039 (−%0,7); 05:30 dibi 0,1036 = yaklaşan bitiş ~0,1036 ✅ DEĞDİ (sonu ~0,1034 henüz değil). Not: 05:00'da fitil 0,1057 (bozulma sınırı 0,1055'in üstü) ama kapanış 0,1048 — kapanış esaslı ölçü doğru çıktı.
- 9 Aralık 05:38 APR 15 dk Ayı flaması ▼ 0,02308 → 0,02265 (−%1,9; 04:45–05:30 dört kırmızı, dip 0,0226) 🟢 yön tuttu, yaklaşan bitiş ~0,0217 (−%4,2 kaldı). 05:38 KARNE (mola sonrası 5): ZEC ✅ hedef, MMT ✅ yaklaşan bitişe değdi, APR 🟢 −%1,9, ANTB 🟢 −%0,8, ZK ⏳🟢 −%0,2 — 5/5 doğru yönde.
- 9 Aralık 05:45 SİTE ÖLÇÜSÜYLE (s94) BİTİŞLER — mola sonrası 5 test (bulunduklarında s94 yoktu; bulunma anındaki kart grafiklerinden formasyonun mum sayısı kadar son mumla hesaplandı, yaklaşık): ZEC (takoz, 33 mum, boy ≈45,9, oran .13): yaklaşan 758,3 / sonu 757,1 → dip 752,76 ✅✅ • ANTB (BOS+OB, 22 mum, boy ≈3,4, .42): yaklaşan 114,24 / sonu 113,95 → şu an 114,45 (dip 114,44) ⏳ 0,2 kaldı • ZK (flama, 30 mum, boy ≈0,00043, .53): yaklaşan 0,00593 / sonu 0,00588 → 0,0061 ⏳ • MMT (BOS+OB, 22 mum, boy ≈0,0025, .42): yaklaşan 0,10376 / sonu 0,10355 → dip 0,1036 ✅ yaklaşan, sonuya 0,00005 • APR (flama, 30 mum, boy ≈0,00295, .53): yaklaşan 0,02183 / sonu 0,02152 → 0,02265 ⏳. Not: ANTB/MMT için önce 33 mumla hesaplamıştım (113,0 / 0,1036); site formasyonun kendi mum sayısını (22) kullanır → ANTB hedefi daha yakın.
- 9 Aralık 06:06 ANTB 15 dk SH 04:08 ▼ 115,38: 05:30 kapanış 113,97 (yaklaşan 114,24 ✅), 05:45 kapanış 113,82 (sonu 113,95 ✅✅), dip 113,79; 06:00'da 114,16'ya yeşil tepki (hedef sonrası). ✅✅ SONUÇLANDI (6 mum ≈ 1,5 sa).
- 9 Aralık 06:07 APR 15 dk Ayı flaması ▼ 0,02308: en düşük 0,02251 (05:45, −%2,5; kapanış 0,02264–0,02266), yaklaşan 0,02183 / sonu 0,02152'ye VARMADI; 06:00 sert yeşil 0,02304'e (başlangıca geri). ⏳⚠️ — hedefin ~%45'i kadar gitti ve döndü. Oran .53 bu örnekte yüksek kalmış olabilir. Bozulma 0,0240 uzak.
- 9 Aralık 06:08 ZK 15 dk Ayı flaması ▼ 0,00611 → 0,0061 (7 mum; dip 0,00607 −%0,7; 0,00607–0,00617 yatay). Yaklaşan 0,00593 / sonu 0,00588'e varmadı, 0,0063 bozulmadı ⏳ (zayıf, yatay).
- 9 Aralık 06:09 MMT 15 dk SH 04:08 ▼ 0,1046: 05:30 kapanış 0,1037 (yaklaşan 0,10376 ✅ kapanışla), dip 0,1036; sonu 0,10355'e 0,00005 kala döndü, 06:00'da 0,1044. ✅ SONUÇLANDI.
- 9 Aralık 06:10 06:00 KONTROLÜ ÖZETİ (mola sonrası 5 test, s94 site ölçüsüyle): ZEC takoz ✅✅ (sonu geçildi, hedef oranı düşük kaldı: .13 → gerçek ≈ .21) • ANTB SH BOS+OB ✅✅ (sonu 113,95 geçildi, 113,79'dan döndü) • MMT SH BOS+OB ✅ (yaklaşan kapanışla, sonuya 0,00005) • APR ayı flaması ⚠️ (−%2,5, hedefin ~%45'i, döndü) • ZK ayı flaması ⏳ (−%0,7 yatay). SONUÇ: BOS+OB oranı .42 isabetli (ikisi de bitiş civarında döndü); yükselen takoz .13 düşük; ayı flaması .53 yüksek (iki örnekte de hareket zayıf). Ders: yaklaşan bitiş (%80) seviyesinde fiyat döndü — "bitmeden önce" uyarısı doğru çalışıyor. Oranlar daha çok örnekle güncellenecek (onay sonrası).
- 9 Aralık 06:12 ZEST LO·QM 03:41 (eski kahve fincanı) ▲ 0,1244 (30 dk, 01:30) → 06:12 0,1299 (+%4,4; 15 dk görünüm; fitil ~0,1318). Tahmini s94: yaklaşan ≈0,1311 (fitil değdi, kapanış değil), sonu ≈0,1327. 🟢 güçlü devam.
- 9 Aralık 06:25 KAHVE FİNCANI ORİJİNAL ÖLÇÜSÜ (kullanıcı: 'orijinal tam formasyonda fincandan sonraki long kaç kat çıkıyorsa, bizim çıkış biraz düşük olsun'): Kaynaklar — klasik ölçü kuralı: dip→ağız derinliği ağızdan yukarı 1 kat (StockCharts EMC: 9 puan hedef tuttu; Slope of Hope: 30+5=35 tuttu, SM Energy 4→8, hedef 12 tuttu; RoboForex, Capital.com). Bulkowski (thepatternsite, 913 örnek): tam hedefe ulaşan %61 (eski baskı %50); kendi ölçü kuralı = derinlik × %61 + kırılım (temkinli hedef); ortalama yükseliş %54 (fiyata göre). ÖNERİ: formasyon sonu = ağız + 1×derinlik; yaklaşan bitiş = ağız + 0,61×derinlik (Bulkowski) ya da %80 — kullanıcı seçecek. ZEST örneği: ağız 0,124, derinlik ≈0,015 → sonu 0,139, %61 → 0,1332, %80 → 0,136.
- 9 Aralık 06:45 İKİ KAYNAK KARŞILAŞTIRMASI (kullanıcı: "her formasyon için iki kaynağı kontrol et; ortalamasını ya da en alt kesin olanı gir; çoğu zaman likidite süpürüyor"). Kaynak 1 Bulkowski (thepatternsite measure.html, boğa piyasası, ölçü kuralı yüzdesi = hedefe ulaşma oranı, hedef = kırılım ± boy × %): fincan 61, ters fincan 62, ikili dip 65–73 (Eve&Eve 65, Adam&Adam 73), ikili tepe 43–64 (Eve&Eve 43), OBO dip 71, OBO tepe 51, yükselen üçgen 70, alçalan 50, simetrik ↑58 ↓36, bayrak 46/46, flama ↑35 ↓32, dikdörtgen ↑78–79 ↓54–55, düşen takoz ↑62, yükselen takoz ↓32. Kaynak 2 TechCharts / Aksel Kibar canlı kırılımlar 2017–2026 (2.082 formasyon, tam ölçülü hedefe ulaşma): dikdörtgen 62,4, OBO devam 60,9, yükselen üçgen 58,7, simetrik 57,2, fincan 56,9, OBO dip 56,7, alçalan 51,0, OBO tepe 47,2; bayrak/flama/takoz/ikili dip-tepe YOK (yalnız Bulkowski). Önerilen: yaklaşan bitiş = boy × EN DÜŞÜK % (likidite süpürmesi nedeniyle temkinli), formasyon sonu = boy × 1 (tam ölçülü hareket). Onay bekliyor (s100).
- 9 Aralık 06:50 s100 KAYNAKLI BİTİŞ (kullanıcı onayı 'Evet', 'Güncelle'): klasik formasyonlarda hedef formasyonun KENDİ boyundan, kaynak tanımıyla: dip (fincan, ikili dip, ters OBO): boy = sağ ağız/boyun − en dip, taban = ağız/boyun; tepe (ters fincan, ikili tepe, OBO): ayna; konsol (üçgen, dikdörtgen): son yükselişin/düşüşün %75'inden sonraki bölümün yüksekliği, taban = kırılım kenarı; bayrak/flama: direk boyu, taban = bayrak dibi (LO) / tepesi (SH); takoz: boy = takoz yüksekliği, taban = bulunan fiyat, sonu = takozun en yüksek tepesi (düşen) / en düşük dibi (yükselen). Son 2 (kırılım) mum boy hesabına katılmaz. ⚠️ yaklaşan bitiş = taban ± boy × en düşük oran (Bulkowski/TechCharts küçüğü: fincan .57, ters fincan .62, ikili dip .65, ikili tepe .43, ters OBO .57, OBO .47, yükselen üçgen .59, alçalan .50, simetrik ↑.57 ↓.36, bayrak .46, flama ↑.35 ↓.32, dikdörtgen ↑.62 ↓.54, düşen takoz .62, yükselen takoz .32); 🎯 formasyon sonu = taban ± boy × 1. QM adlı şemalar eşlendi: 03:41/04:06 → fincan, LO 04:07/04:08 → ters OBO, SH 04:11 → OBO. BOS+OB, kelebek, SMC ve devamı ölçülü QM'ler s94 oranında kalır. Ayrıntıda boy, oran, taban, kural ve kaynak yazar. Test: ETH ayı bayrağı → direk 860,45, bayrak tepesi 2.580, yaklaşan 2.184,19 (2.580 − 860,45×%46). Okuma/eşleştirme aynı.
- 9 Aralık 06:40 APR 06:15 KONTROL: 06:00 kapanış 0,0230 (0,0232 altı, flama bozulmadı), 06:15 kapanış 0,02254, YENİ DİP 0,02244 (−%2,8), 06:30 0,02262. Düşüş sürüyor 🟢. s94 hedefi 0,02183 henüz değil. s100 (Bulkowski flama: flama tepesi ~0,0242 − direk ~0,0023 × %32) ile yaklaşan ≈0,02346 → kırılımda zaten geçilmişti; sonu ≈0,0219 (yaklaşık, ekran görüntüsünden).
- 9 Aralık 06:41 ZK 06:15 KONTROL: 06:15 kapanış 0,00608, 06:30 0,00606 (yeni dip, 0,00607 altı) — yavaş düşüş sürüyor 🟢 (−%0,8). s94 hedefi 0,00593 değil. s100 (flama tepesi ~0,00626 − direk ~0,00032 × %32) yaklaşan ≈0,00616 kırılımda geçilmişti; sonu ≈0,00594 (yaklaşık).
- 9 Aralık 06:41 ZEST 06:15 KONTROL (15m, LO 03:41 kahve fincanı, başlangıç 0,1244): 06:00 kapanış 0,1302 (en yüksek kapanış, +%4,7), 06:15 0,1281, 06:30 (açık) 0,1271 (+%2,2). İğneyle tepe ~0,1318, sonra 0,1306–0,1307'de ikinci ret. Yön doğru 🟢; yaklaşan (s100 ≈0,1325) kapanışla görülmedi, en fazla iğneyle ~%0,5 yaklaştı. Sonu ≈0,139 uzak. Destek ~0,1245.
- 9 Aralık 07:15 s101: ❌ −1 TUTMADI (kullanıcı: 'çalışmayan formasyonları da tespit etmemiz lazım'). Kütüphane kartında üç düğme: '+N / 10' (✅ tuttu +1), kırmızı '❌ −1' (tutmadı, ref.eksiSkor), '↶' (son elle işlemi geri alır, ref.elleLog). Net skor = tuttu (skor.d + elleSkor) − tutmadı; eksi skor kırmızı düğme '−N / 10'; altında '✅ x tuttu • ❌ y tutmadı'. Sıralama net skora göre → çalışmayanlar alta iner. Bir kerelik skorTohum3 (9 Ara gecesi uzun takip, tuttu +1): SH·QM 04:08 15m +2 (ANTB, MMT), SH·Ayı flaması 15m +2 (ZK, APR), SH·Yükselen takoz 15m +1 (ZEC), LO·QM 03:41 30m +1 (ZEST). Otomatik takip zaten ✅ yazdıysa tekrar sayılmaz. Okuma/eşleştirme aynı. Test hatasız. Bekleyen (sonra +1/−1): DODO, BSV, ZAMA, SUI, ZEC 5dk, SAGA.
- 9 Aralık 18:58 TAKİP 13 (yeni, klasik): TRX • 30 dk • LO · Boğa flaması ▲ • bulunan 0,2709 (18:00 kapanışı). Grafik: 0,2680 dibinden direk 0,2709'a (iğne), flama ~0,2694–0,2705, 0,2709'a kırılım. HATA: kart 'Yaklaşan bitiş 0,2703 (−0,2%)' gösterdi — LO'da başlangıcın ALTINDA. Neden: bayrak tipi taban = flama dibi (Bulkowski), direk küçük (~0,0026) × .35 → yaklaşan kırılım fiyatının altında kalıyor (APR/ZK'da da 'kırılımda geçildi' durumu). Öneri s102 (onay bekliyor): yaklaşan başlangıcın yanlış tarafındaysa 'yaklaşan bitiş kırılımda geçildi' yazsın ve formasyon sonunu (taban+boy ≈ 0,2720, +%0,4) öne çıkarsın. Ölçü: 0,2720 civarı hedef, 0,2694 altı bozuldu.
- 9 Aralık 18:59 TRX 30 dk ▲ 0,2709 → 0,2717 (+%0,3; en yüksek 0,2718). Formasyon sonu ≈0,2720'ye %0,1 kaldı 🟢. Emir defterinde 0,2717–0,2722 arası satış yığını (her kademe ~230–470K TRX).
- 9 Aralık 19:05 s102: Kullanıcı (TRX): 'LO olan fiyatı SH olarak verdi, baya bi hata var'. Fiyat okuması doğruydu (Binance verisi); hata bitiş hesabında: bayrak/flama tabanı = flama dibi, direk kısa → yaklaşan başlangıcın gerisinde. Düzeltme (bitisHesap, yalnız bitiş): klasik tiplerde yaklaşan başlangıcın yanlış tarafına düşerse taban = kırılım fiyatı (başlangıç) — direk boyu kırılıma eklenir (klasik kural). Ayrıntıda not yazar. TRX benzeri test: yaklaşan 0,2719 (+%0,4), sonu 0,2737 (+%1,0); gerçek tepe şu ana dek 0,2718. Okuma/eşleştirme aynı. Sayfa testi hatasız. TRX ölçüsü güncellendi: yaklaşan ≈0,2718–0,2719 ✅ (18:59 tepe 0,2718), sonu ≈0,2735.
- 9 Aralık 19:20 s102b+s103: Kullanıcı: 'düzelttiğinden emin ol; tüm kütüphane kontrol edilmeli'. TÜM KÜTÜPHANE TESTİ (yedek 0318'deki 35 kayıt × 400 rastgele grafik, başlangıç bazen çok uzakta): s101 kodunda 1517 hata (21 formasyonda: bayrak/flama 154–191, fincan/OBO 42–58, üçgen/dikdörtgen 32–41, takoz 68–74); s102 sonrası yalnız takozlarda 142; s102b (son güvence: sonu ve yaklaşan HER ZAMAN başlangıçtan formasyon yönünde, yaklaşan sonudan önce; takoz sonu geride kalırsa başlangıç+boy) → 0 hata. Ayrıca s103: 'İkili dip (W)' ve 'İkili tepe (M)' bitiş kuralı hiç çalışmıyordu (büyük İ, /ikili/i eşleşmiyor) → [iİ] düzeltildi, artık 400/400. Bitiş kuralı olmayan tek kayıt: LO · QM 12-07 02:48 (BTC kesimi, devamı yok) → kartta bitiş satırı çıkmaz. Okuma/eşleştirme aynı. Sayfa testi hatasız.
- 9 Aralık 19:19 TAKİP 14 (yeni, klasik, s103 ile ilk): MUBARAK • 30 dk • LO · Boğa flaması ▲ • bulunan 0,02709 (18:30 kapanışı). Site: yaklaşan bitiş 0,02742 (+%1,2) — yön artık doğru (LO yukarı) ✅ s103 doğrulandı. Grafik: 0,0243–0,0250 yatay dip, sert direk ~0,0268'e (iğne), flama ~0,0258–0,0266, 0,02709'a kırılım. Ölçü: 0,02742 yaklaşan hedef, 0,0258 altı bozuldu. Kontrol: 21:30 (5 mum) ve uzun takip.
- 9 Aralık 19:24 TAKİP 15 (yeni, klasik): DRIFT • 15 dk • LO · Düşen takoz ▲ • bulunan 0,00752 (19:00 kapanışı). Site: yaklaşan 0,007904 (+%5,1) — yön doğru. Takoz kuralı: sonu = takozun en yüksek tepesi ≈0,00795 (+%5,7). Grafik: 0,00795'ten daralan düşüş, dip ~0,00737, son 2 mum yeşil kırılım (şemadaki gibi). Ölçü: 0,0079 yaklaşan hedef, 0,00737 altı bozuldu. Kontrol 20:15 (5 mum) + uzun takip.
- 9 Aralık 20:12 MUBARAK (LO Boğa flaması 30 dk, 0,02709 @18:30): tepe 0,02757 (+%1,8) → yaklaşan 0,02742 GEÇİLDİ ✅ (iğneyle; s103 hedefi isabetli), sonra geri döndü, şimdi 0,02660 (başlangıcın %1,8 altı). Bozulma 0,0258 değil. Ders: yaklaşan bitişte çıkılsaydı kâr; formasyon sonunu beklemek kayıp — 'bitmeden önce çık' kuralını bir kez daha doğruladı.
- 9 Aralık 20:15 MUBARAK BÜYÜK RESİM (15 dk, kullanıcı: 'kahve fincanına benziyor mu, mum sayısı fazla'): EVET — sol ağız ~0,0270–0,0272 (01:15), yuvarlak dip 0,02436 (~09:30), sağ ağız ~0,0268 (~14:00), kulp 0,0258–0,0266, kırılım 0,02757. ~65 mum (15 dk) ≈ 33 mum (30 dk). Sitenin yakaladığı boğa flaması = fincanın sağ kenarı + kulp (pencere = formasyonun mum sayısı, kısa). Fincan ölçüsü (derinlik ≈0,00264, %57): yaklaşan ≈0,0285, sonu ≈0,0296. Ama fiyat sol ağız bölgesinde (0,0270–0,0276) reddedildi ve ağzın altına döndü (0,02660) → fincan kırılımı şimdilik BAŞARISIZ; kulp dibi 0,0258 altı tamamen bozar. Fikir (onaysız): büyük pencereyle ikinci tarama (iç içe formasyon).
- 9 Aralık 20:16 KARAR (kullanıcı): büyük pencere / mum sayısı ŞİMDİLİK DEĞİL — mum sayısı artınca tarama süresi uzar. Başka formasyonlarda da 'küçük formasyon büyüğün parçası' durumu göze çarparsa mum okuma sayısı yeniden değerlendirilecek. Örnek 1: MUBARAK (fincan ⊃ flama).
- 9 Aralık 20:26 DRIFT (Futures, 15 dk, LO Düşen takoz, 0,00752 @19:00): 19:30 ve 19:45 kapanış 0,00759 (+%0,9; tepe ~0,00762, +%1,3), 20:00 0,00752 (başlangıç), 20:15 (açık) 0,00744 (−%1,1). Yaklaşan 0,007904 görülmedi. Bozulma 0,00737'ye %1 kaldı. ⚠️ Zayıf/başarısız olma eğiliminde; 20:15 kapanışı 0,00752 altında kalırsa 5 mumda ❌. Uzun takipte devam; 0,00737 altı kapanış = ❌ −1 adayı (LO · Düşen takoz).
- 9 Aralık 20:27 DRIFT Binance (Perp 15 dk) büyük resim: takozun gerçek tepesi 0,00804 (10:30; site penceresi 33 mumla 0,00795 gördü), dip 0,00734, yükseliş 0,00762'de takozun üst çizgisine çarpıp döndü (0,00804→~0,0077→~0,00762 alçalan tepeler) → gerçek kırılım OLMADI; 19:00'daki 2 yeşil mum takozun içindeydi. Bağlam: bugün −%7,9, 7 gün −%26, 30 gün −%37, 1 yıl −%97, Binance 'erken aşama proje' uyarısı. Ders: güçlü düşüş trendindeki LO düşen takoz zayıf; takozda kırılım = üst çizginin ÜSTÜNDE kapanış olmalı (fikir, onaysız).
- 9 Aralık 20:30 DRIFT SAPMA HESABI: başlangıç 0,00752, yön ✅ (yukarı gitti). Gerçek tepe ≈0,00763 iğne (+%1,46), en yüksek kapanış 0,00759 (+%0,93). Site: yaklaşan 0,007904 (+%5,1), sonu 0,00795 (+%5,7), boy ≈0,00062, oran %62. Gerçekleşen: iğneyle boyun %18'i (kapanış %11). Yaklaşanın %29'u (kapanış %18) → sapma %71 (kapanış %82); sonun %26'sı → sapma %74. Gerçek takoz tepesiyle (0,00804, +%6,9) sapma daha büyük. Karşılaştırma: ZEC yükselen takoz gerçek ≈%21 boy (s94 oranı %13). İki takoz örneği de boyun ~%18–21'i kadar hareket etti → takoz oranı (%62/%32) sitede yüksek olabilir; örnek birikince güncelle.
- 9 Aralık 20:30 DRIFT DÜZELTME: Binance kesin tepe 0,00764 (+%1,60) → boyun %19'u; yaklaşanın %31'i (sapma %69), sonun %28'i (sapma %72); fark 0,000264. Şimdi 0,00741 (−%1,5), dip 0,00734'e %1. Takoz örnekleri: ZEC ~%21, DRIFT ~%19 boy.
- 9 Aralık 20:47 KONTROL: TRX (30dk LO Boğa flaması 0,2709): 19:30–20:15 tepe 0,2723–0,2724 (+%0,5), kapanışlar 0,2720–0,2722 → s103 yaklaşan ≈0,2719 KAPANIŞLA GEÇİLDİ ✅; sonu ≈0,2735 yok; şimdi 0,2712 (+%0,1). MUBARAK (30dk LO Boğa flaması 0,02709): yaklaşan 0,02742 iğneyle geçilmişti (0,02757) ✅; şimdi 0,02612 (−%3,6), kulp dibi 0,0258 üstünde. DRIFT (Futures 15dk LO Düşen takoz 0,00752): 20:30 kapanış 0,00737, 20:45 (açık) 0,00732, dip 0,00727 → 0,00734 altında; 21:00'de kapanış 0,00734 altı ise BOZULDU ❌ −1. Öneri: LO · Boğa flaması +2 (TRX, MUBARAK), LO · Düşen takoz −1 (DRIFT, kapanış teyidiyle).
- 9 Aralık 20:56 KARAR (kullanıcı): s104 şimdilik yok; 1–2 saat daha uzun takip, net sonuçtan sonra formasyon formasyon yeniden değerlendirme. PUAN KURALI: −1 yön için DEĞİL, bitiş (kapanış/hedef) fiyatına ulaşılmaması için verilecek; formasyonlar bu kadar kısa sürede değerlendirilmemeli (süre tanınacak). Açık: TRX, MUBARAK, DRIFT (+ DODO, BSV, ZAMA). Kontroller 21:30 ve ~22:30.
- 9 Aralık 21:08 KARAR (kullanıcı): bitişe ulaşmayan ama yönü tutan formasyonlara (DRIFT vb.) −1 verilmeyecek — erken, ve küçük de olsa başarı var. Bu durumlar puansız (nötr) kalır; −1 yalnız açıkça başarısız/bozulan durumlara. Yeni ölçüm sistemi (s104 / geçmiş veri testi) şimdilik yok — sade kalınacak.
- 9 Aralık 21:23 BAŞLANGIÇ MUMU ANALİZİ (site dışı, Claude): MUBARAK ✅, DRIFT başlangıç ✅ (daralma yok), ZK ✅, APR ✅, ZEST ✅; TRX ❌ (önce düşüş, direk yok), MMT ❌ şüpheli (yatay). Öneri: s99 benzeri başlangıç kuralı. KULLANICI: değişiklikten önce mutlaka kontrol — doğru düzeni bozmayalım. Plan: önce 'gölge mod' (yalnız bilgi, eleme yok) ya da çevrimdışı test; sonuçlar doğruysa eleme.
- 9 Aralık 21:41 ÇALIŞMA ALANI (kullanıcı): site zinciri = tarama → bulma → eşleştirme/karşılaştırma → yön bilgisi → FİYATLANDIRMA. Sorun fiyatlandırmada; çalışma yalnız bu alanda (diğer dört alan dokunulmaz). Aday yöntem: ölçülü hareket (ilk dalga A→B, düzeltme C; hedef C ± (B−A)×%60/%43, tam = C ± (B−A); geri çekilme %38–62 iyi, >%75 tam formasyon değil). Elle deneme: TRX tam hedef 0,2723 vs gerçek 0,2724; MUBARAK %60 hedef 0,0272 geçildi; DRIFT ilk dalga yok → LO yok. Plan: önce gölge mod (yalnız bilgi satırı).
- 9 Aralık 22:22 TAKİP 16 (kullanıcı bildirdi, 19–20 arası site verdi): FF • 15 dk • SH ▼ • başlangıç 0,054 → site hedefi 0,051 (−%5,6). Sonuç: HEDEF TAM GERÇEKLEŞTİ ✅ (%100), süre 2–3 saat. Formasyon adı/dakika bilinmiyor (sorulacak) → o formasyona +1. Ders: hedefe ulaşma süresi saatler (15 dk'da ~8–12 mum) — süre tahmini gölge modda gösterilmeli.
- 9 Aralık 23:42 FF DEĞERLENDİRME (Binance 15 dk; 24s tepe 0,06483, dip 0,04675, aralık 0,01808): başlangıç 0,05421 → 24s konum %41; SH kalan oranı −%13,8 (hedef 0,04675) → GERÇEKLEŞMEDİ (dip 0,05100, −%5,9) — saf 24s yöntemi DRIFT gibi fazla büyük. Sitenin formasyon hedefi 0,051 → dip 0,05100 ✅ birebir. Ölçülü hareket (A 0,06483 → B ~0,0521 → C ~0,0565; geri çekilme ~%35): hedef C − ilk dalga×%43 ≈ 0,0510 ✅ birebir. 'Küçük olanı seç' kuralı: min(formasyon 0,051, 24s 0,04675) → 0,051 ✅. Sonuç: 24s konum tek başına değil, sınır olarak kullanılmalı.
- 9 Aralık 23:50 KARAR (kullanıcı): yeni fiyat kuralı/gölge mod (s104) YAPILMAYACAK — 3/4 başarı kripto için gerçek bir başarı sayılmaz, değişikliğin anlamı yok. LO · Düşen takoz'a −1 (DRIFT) — kullanıcı karttan ❌ −1'e basacak. Testler sürüyor. AYRI PLAN: 24 saatlik ölçü — her yeni testte Binance 24s tepe/dip ile başlangıç konumu (%) ve yön yönündeki kalan oran elle kaydedilecek, sonuçla karşılaştırılacak (site değişikliği yok). İlk kayıtlar: MUBARAK konum %97 kalan +%0,4 ✅; DRIFT %24 kalan +%7,7 ❌; FF %41 kalan −%13,8 (gerçek −%5,9); TRX %100 kalan 0 (gerçek +%0,55).
- 10 Aralık 00:20 s104 TREND ETİKETİ (kullanıcı onayı; yalnız bilgi, eleme YOK): Veri kartında (bitiş satırının üstünde) ve açık kütüphane kutusunda (yaklaşan bitişin altında) tek satır. Devam formasyonları (bayrak/flama/üçgen/dikdörtgen/QM): formasyon penceresinin ilk %20 ↔ son %20 kapanış ortalaması, fark pencere boyunun ≥%25'i → ✅ Trendle uyumlu / ⚠️ Trende ters (kısa tepki olabilir); <%25 → ➖ yatay. Dönüş formasyonları (BITIS tip dip/tepe/takoz: fincan, OBO, ikili dip/tepe, takoz): son salınım tepesi/dibi (2+2 pivot, son 2 mum hariç) başlangıç kapanışıyla geçildi mi → ✅ Dönüş teyitli / ⚠️ Dönüş teyidi yok • X üstünde/altında kapanış gerekli (CHoCH). Pencere = formasyonun kendi mum sayısı (24 saat değil — FF ayrımı). Test (bu akşamın şekilleri, 50 gürültülü varyant): TRX ✅, MUBARAK ✅, FF ✅, DRIFT ⚠️ (teyit yok), DRIFT teyitli varyant ✅, ZEST ✅ — 300/300 beklenen. Tüm kütüphane × 200 rastgele: 0 hata. Sayfa akış testi hatasız. Tarama/bulma/eşleştirme/yön/bitiş aynı. Değerlendirme: 10–15 test sonra ⚠️ etiketliler hep tutmuyorsa eleme konuşulacak.
- 10 Aralık 00:15 TAKİP 17 (s104 etiketli İLK): ZEC • 15 dk • LO · QM 11-03 21:14 (gerçek QM, kendi devamlı) ▲ • bulunan 749,64 (23:45). Site: yaklaşan 796,05 (+%6,2); etiket ⚠️ Trende ters (düşen pencere). Grafik: 765 → ~750 dip → 800 tepe (~17:00) → düşüş 731 dibi (iğne, ~23:00) → 749,6 tepki. Yaklaşık 24s konum ~%26 (tepe ~802, dip ~731), kalan ~+%7. Ölçü: 757 üstü kapanış teyit, 731 altı bozuldu. NOT: QM (quasimodo) doğası gereği DÖNÜŞ formasyonu — s104 adı 'QM' olanları devam saydı; şema penceresi de düşen+LO. Öneri (onaysız): QM kayıtlarında (gerçek QM 11-03 21:14–21:18, 12-09 03:15) CHoCH kontrolü; bu ZEC'te sonuç yine ⚠️ (teyit yok, ~757).
- 10 Aralık 01:07 TAKİP 18: ANTB • 30 dk • LO · Boğa flaması ▲ • bulunan 119,75 (00:30). Site: yaklaşan 120,22 (+%0,4); etiket ✅ Trendle uyumlu (yükselen pencere). Grafik: 114–116 taban (08:30–~17:00), sert direk ~121,4'e (iğne), flama ~117,7–121 (uzun, ~12 mum), son mumlar yeşil. Ölçü: 120,22 yaklaşan (yakın), flama tepesi ~121 üstü kapanış güç, 117,7 altı bozuldu. (Not: ANTB dün SH BOS+OB ile ✅✅ olmuştu; bugün yön dönmüş.)
- 10 Aralık 01:09 TAKİP 19: BAN • 30 dk • LO · Boğa flaması ▲ • bulunan 0,06059 (00:30, yeni tepe). Site: yaklaşan 0,06397 (+%5,6); etiket ✅ Trendle uyumlu. Grafik: 0,0495–0,051 taban, merdiven yükseliş (~16 mum, direk sert değil) 0,0598'e, kısa konsolidasyon 0,0570–0,0595, kırılım. Elle ölçülü hareket (yaklaşık): A 0,0495 B 0,0598 C 0,0570, geri çekilme ~%27 (sığ), %60 hedef ≈0,0632, tam ≈0,0673. Başlangıç: taban uyuyor, direk yavaş (TRX'e benzer ama +%20). Ölçü: 0,06397 yaklaşan, 0,0570 altı bozuldu.
- 10 Aralık 01:11 TAKİP 20: ZEC • 15 dk • LO · İkili dip (W) ▲ • bulunan 760,27 (kontrol 02:15). Aynı coinde ikinci LO: QM 21:14 (749,64) ile aynı yön; arada fiyat +%1,4. İkili dip = W: dipler ~731 ve ~738, boyun ~757 → 760,27 boyun üstü → dönüş teyidi büyük ihtimal geldi (QM için koyduğum 757 seviyesi geçildi). İkili dip s103 (İ harfi) düzeltmesinden sonra İLK kez eşleşti. Ölçü: 757 altına dönüş zayıflık, 731 altı bozuldu.
- 10 Aralık 02:06 KONTROL: ANTB (30dk LO Boğa flaması 119,75, ✅ etiket): tepe 121,04, kapanışlar 120,38/120,29 → yaklaşan 120,22 KAPANIŞLA GEÇİLDİ ✅. BAN (Futures 30dk LO Boğa flaması 0,06059, ✅ etiket): tepe 0,06168 (01:00), sonra 0,05742 iğne, şimdi 0,05881 (−%2,9); yaklaşanın %32'si; bozulma 0,0570'e yakın ⚠️. ZEC (15dk): QM 749,64 (⚠️ etiket) → 775,83 (+%3,5; tepe 777,25), yaklaşan 796,05'in %59'u, iyi gidiyor; İkili dip 760,27 → +%2,0. ETİKET ERKEN KARNE: 1/3 uyumlu (ANTB ✅✅; BAN ✅ ama zayıf; ZEC ⚠️ ama yükseliyor — QM'yi devam sayma sorunu doğrulandı; ayrıca ⚠️ 'teyit yok' = 'teyit bekle', başarısızlık değil: teyit 757 01:00'de geldi).
- 10 Aralık 02:14 KULLANICI PUANI: BAN → LO · Boğa flaması ❌ −1 (ters yöne gitti, −%2,9); ZEC → LO · QM 11-03 21:14 +1. Not: ZEC QM'nin 01:15 otomatik kontrolü (5 mum) kapanış ~771 > 749,64 → site büyük ihtimal ✅ yazıp skoru kendisi +1 yaptı; elle +1 çift sayım olur — Otomatik takip'te ZEC satırı kontrol edilecek.
- 10 Aralık 02:25 BOĞA FLAMASI KAYNAK KARŞILAŞTIRMASI (Bulkowski pennants + CMC/Capital/RoboForex): şart = çok dik direk (birkaç mum, neredeyse dik), kısa sıkı simetrik üçgen (alçalan tepe + yükselen dip, birbirine yaklaşan çizgiler), flama kısa, hacim düşer; düz taban öncesi = büyük hareket; gevşek/dağınık flama kötü; flama yarı direk: sonrası çoğu zaman direkten kısa (eşit/aşan yalnız %30). İstatistik: başabaş başarısızlık %54, ort. yükseliş %7 (günlük), hedef %35. Bizim 4 örnek: TRX ❌ (direk yavaş, önce düşüş, taban yok), BAN ❌ (merdiven direk ~16 mum), ANTB ~ (taban+dik direk var ama konsolidasyon uzun/gevşek, yakınsama yok — dikdörtgene yakın), MUBARAK ✅ en yakın (taban, dik direk, daralan). Sonuç: site direk dikliği ve flama sıkılığı/yakınsamasını ölçmüyor; boğa flaması zayıflığının bir kısmı yanlış eşleşmeden.
- 10 Aralık 02:30 s105 (kullanıcı: 'boğa flaması düşükse kaldıralım direk'): klasik liste.json'dan 'LO · Boğa flaması' çıkarıldı (PNG depoda arşiv olarak duruyor) → 'Karşılaştır ve ekle' artık geri eklemez; panel yazısı 17 şema. Kütüphanedeki kayıt kullanıcının telefonunda — kullanıcı kartın 'Sil' düğmesiyle silecek (önce yedek önerildi). Gerekçe: 4 eşleşmeden yalnız MUBARAK gerçek flama; kaynak istatistikleri zayıf (hedef %35, başabaş başarısızlık %54). SH · Ayı flaması kalıyor (3/3).
- 10 Aralık 02:35 BOĞA FLAMASI YENİ ŞEMA: kullanıcı innercircletrader görselini (gerçek mumlu, dağınık direk + alçalan üst / hafif yükselen alt çizgi + kırılım + retest) daha gerçekçi buldu; A/B taslakları 'yapay' bulundu. Değerlendirme: o görsel Bulkowski ölçüsüyle flamadan büyük (konsolidasyon uzun, ~%45 geri çekilme) — simetrik üçgene yakın ama piyasada yaygın 'boğa flaması' tanımı; gerçekçi. Bu yapıyla KENDİ çizimimiz taslak C (33 mum): taban → 2 duraklamalı dik direk → alçalan tepeler (27,4/26,5/26,0/25,55) + yükselen dipler (24,6/24,75/24,9/25,05) → 2 yeşil kırılım (s99 son mum kuralı). Kütüphaneye ekleme kullanıcı onayı bekliyor (üçüncü taraf görsel kullanılmadı).
- 10 Aralık 02:40 Kullanıcı: taslak C'de büyük yeşil mumların iğneleri çok uzun — iğneler fiyatın gittiği uç noktalar; kanal en uç mumlardan %20 payla çizilirse kanal çok yukarı/geniş çıkar. Doğru: çizici (ciz6 seq_d) iğneyi gövdenin %10–70'i yapıyor, büyük gövdede iğne çok uzuyor. Düzeltme: taslak C2 iğne üst sınırlı (gövdenin %5–25'i, en fazla 0,3). AYNI ÇİZİCİ tüm klasik şemalarda kullanıldı → diğer 17 şemada da büyük mumların iğneleri kontrol edilmeli (öneri).
- 10 Aralık 02:50 s106: YENİ 'LO · Boğa flaması' (taslak C2: gerçekçi yapı, kısa iğne, 33 mum, son 2 mum yeşil) klasik listeye eklendi (formasyonlar/klasik/LO_boga_flamasi_v2.png; eski PNG arşivde). Sayfa testi (gerçek okuma + sıkı mod): C2 şeklindeki veri → yeni şema %100 (kanal 33/33, dizilim %100), eski şema ELENDİ; yavaş merdiven (BAN/TRX tipi) → yeni şema ELENDİ (kanal 22/33, dizilim %64); eski şema şeklindeki veri → eski %81, yeni ELENDİ. Yani yeni şema seçici ve eskisinden ayrı. Kullanıcı: önce yedek → eski 'LO · Boğa flaması'yı Sil → '📐 Karşılaştır ve ekle' (eski silinmezse aynı ad yüzünden 'zaten var' gösterir, yan yana görür). Test notu: harness'te son kline 'kapanmamış' sayılır.
- 10 Aralık 02:50 TAKİP 21: DOGE • 15 dk • LO · Ters OBO ▲ • bulunan 0,04944 (02:30). Site: yaklaşan 0,05049 (+%2,1); etiket ⚠️ Dönüş teyidi yok • LO için 0,04954 üstünde kapanış gerekli (%0,2 uzakta). Grafik: ~0,0508'den düşüş, sol omuz ~0,0490, baş 0,0479 (iğne), sağ omuz ~0,0485–0,0490, boyun ~0,0495 test ediliyor. Ölçü: 0,04954 üstü kapanış = teyit, sağ omuz ~0,0485 altı zayıf, 0,0479 altı bozuldu. (ZEC'teki gibi teyit gelirse etiketin seviyesi doğrulanır.)
- 10 Aralık 02:51 TAKİP 22: ONDO • 15 dk • LO · Ters OBO ▲ • bulunan 0,233 (02:30). Site: yaklaşan 0,2379 (+%2,1); etiket ✅ Dönüş teyitli (son tepe 0,2311 üstünde kapanış). Grafik DOGE ile neredeyse aynı (piyasa geneli hareket — bağımsız örnek sayılmaz): ~0,238'den düşüş, sol omuz ~0,2290, baş ~0,2240 (iğne), sağ omuz ~0,2275–0,2300, kırılım. DOGE ⚠️ (boyun altında) ↔ ONDO ✅ (boyun üstünde): aynı formasyon aynı saatte, etiket farkı karşılaştırması. Ölçü: 0,2379 yaklaşan, 0,2290 altı zayıf, 0,2240 altı bozuldu.
- 10 Aralık 02:52 TAKİP 23: AUCTION • 15 dk • LO · QM 12-07 04:05 (BOS+OB, en iyi performanslı şema) ▲ • bulunan 2,145 (02:30). Site: yaklaşan 2,1917 (+%2,2); ✅ Trendle uyumlu. Grafik: 2,07 taban, yükseliş, 2,198 uzun iğne (likidite), 2,165 tepe, OB'ye geri çekilme ~2,128, yeşil dönüş. Yaklaşan hedef, önceki iğnenin (2,198) hemen altında. Ölçü: 2,1917 yaklaşan, ~2,128 altı bozuldu.
- 10 Aralık 02:53 TAKİP 24: HOME • 15 dk • LO · Düşen takoz ▲ • bulunan 0,00365 (02:30). Site: yaklaşan 0,003966 (+%8,7 — büyük); ⚠️ Dönüş teyidi yok • 0,00369 üstünde kapanış gerekli. Grafik: 0,00407 tepeden alçalan tepe/diplerle düşüş, dip ~0,00355, son mumlar yeşil. DRIFT'e çok benziyor (düşen takoz, trend aşağı, büyük hedef; DRIFT boyun %19'u gitmişti). Beklenti zayıf. Ölçü: 0,00369 üstü teyit, ~0,00355 altı bozuldu. Düşen takoz karnesi: otomatik 0/4, DRIFT −1.
- 10 Aralık 02:53 TAKİP 25: ICP • 15 dk • LO · Ters OBO ▲ • bulunan 1,586 (02:30). Site: yaklaşan 1,6135 (+%1,7); ✅ Dönüş teyitli (son tepe 1,585 — çok az farkla, 1,586). Grafik: 1,61'den düşüş, sol omuz ~1,570, baş ~1,537 (iğne), sağ omuz ~1,570–1,575, kırılım. Aynı saatte 3. ters OBO (DOGE ⚠️, ONDO ✅, ICP ✅ kıl payı) — piyasa geneli hareket, bağımsız değil. Ölçü: 1,6135 yaklaşan, ~1,570 altı zayıf, ~1,537 altı bozuldu.
- 10 Aralık 02:58 KULLANICI TAKİP LİSTESİ (aktif 5, hepsi 15 dk, 02:30 başlangıç): HOME düşen takoz 0,00365 (⚠️ teyit 0,00369; bozulma 0,00355; hedef 0,003966) • ICP ters OBO 1,586 (✅ kıl payı; 1,570/1,537; hedef 1,6135) • AUCTION QM 04:05 2,145 (✅; 2,128; hedef 2,1917) • ONDO ters OBO 0,233 (✅; 0,2290/0,2240; hedef 0,2379) • DOGE ters OBO 0,04944 (⚠️ teyit 0,04954; 0,0485/0,0479; hedef 0,05049). Kontrol: 03:45 (5 mum) ve uzun takip ~04:30+. ZEC×2 ve BAN listeden çıktı (BAN −1 verildi).
- 10 Aralık 03:31 KONTROL (4 mum, 02:30 başlangıç): HEPSİ AŞAĞI. DOGE 0,04944→0,04896 (−%1,0; tepe 0,04954 = teyit seviyesine iğneyle değdi, kapanış yok). ONDO 0,233→0,2293 (−%1,6; dip 0,2289 ≈ sağ omuz) — ✅ etiketliydi. AUCTION 2,145→2,118 (−%1,3; 03:00 kapanış 2,104 < 2,128 → BOZULDU) — ✅ etiketliydi. ICP 1,586→1,579 (−%0,4; tepe 1,59). HOME 0,00365→0,00361 (−%1,1; 03:00 iğne 0,00373 teyit üstü ama kapanış 0,00367; 03:15 iğne 0,00351 bozulma altı, kapanmadı). 5/5 aynı anda döndü (02:45 civarı tepe) → piyasa geneli geri dönüş; etiket (✅/⚠️) ayırt etmedi; HOME/ICP diğerlerinden farklı değil. Kontrol 03:45 (5 mum) ve uzun takip.
- 10 Aralık 03:33 BTC (15 dk) TEYİDİ: 48.504 → 51.100 tepe (~22:00), sert düşüş ~49.500 (~23:00, tek büyük kırmızı), W benzeri toparlanma → ~50.650 tepe (02:30–02:45), şimdi 50.027 (~−%1,1). 24s: 46.830–51.100, +%5,45, konum ~%75. SONUÇ: 5 altcoinin ters OBO/BOS+OB/takoz şekilleri BTC'nin aynı saatteki şeklinin kopyası; 02:45'te BTC dönünce hepsi döndü (−%0,4…−%1,6 ≈ BTC −%1,1). Fikir (onaysız): taramada BTC'nin kendi durumu/şekli de kartta gösterilsin; BTC aynı şekli çiziyorsa alt sinyal 'BTC'ye bağlı' sayılsın.
- 10 Aralık 03:40 KULLANICI DÜZELTMESİ: Gainers genelde daha başarılı DEĞİL — oynaklık, likidasyon ve bot alımları yüksek = daha çok risk (FF şans). 03:00 TR = UTC 00:00 BTC günlük mum kapanışı/yeni gün → bu gecenin 02:30 eşleşmeleri kapanış öncesi tepeye denk geldi. KRİTİK SAATLER (TR): 03:00 günlük kapanış; 03:00/11:00/19:00 futures fonlama; 4s mum kapanışları 03/07/11/15/19/23; 16:30–17:30 ABD açılışı. Bu saatlere yakın eşleşmeler güvenilmez — Claude bunu takip alırken kendiliğinden belirtecek. Fikir (onaysız): kartta '⏰ günlük kapanışa X dk' uyarısı.
- 10 Aralık 03:41 DÜZELTME (kullanıcı): kritik saatlere yakın eşleşmeler 'güvenilmez' DEĞİL — çöpe atılmaz. Bu saatler en sert hareket anları; formasyonun verdiği YÖN burada avantaj. Not: önce ters iğne/likidite süpürmesi olabilir, giriş/stop buna göre. Kart notu fikri: '⏰ günlük kapanışa X dk • sert hareket beklenir, önce ters iğne olabilir'.
- 10 Aralık 04:05 s107 (kullanıcı: 'bunu site yapacak; eşleşme ekranında BTC'nin aynı dakika grafiği ortada olsun, BTC ile aynı yöndeki formasyonu uyarsın'): açık kütüphane kutusunda trend etiketinin altında ₿ BTC bölümü — aynı aralık (bas.ar), aynı zaman (başlangıç mumuna kadar, formasyon mum sayısı kadar, Spot BTCUSDT klines endTime) mini grafik + karar: BTC son %25 mumun yönü (pencere boyunun %15'inden az = yatay) formasyon yönüyle aynı → '⚠️ BTC de AYNI YÖNDE • formasyon BTC hareketine bağlı olabilir'; ters → '🟢 BTC TERS YÖNDE • formasyon coine özgü'; yatay → '➖'. Detay: BTC pencere %, son q mum %, benzerlik % (coin ve BTC mum getirileri korelasyonu). Önbellekli (aynı aralık+zaman bir kez çekilir). Yalnız bilgi — eleme/okuma/eşleştirme/yön/bitiş aynı. Test: sayfa akışı hatasız, grafik çiziliyor; birim test: bu gecenin ONDO şekli + BTC gece şekli → ⚠️ benzerlik %96; FF + BTC akşam → ➖ benzerlik %0.
- 10 Aralık 04:02 s107 CANLI İLK GÖRÜNÜM (kullanıcı: 'bak bu süper'): EDEN • 15 dk • SH · Ayı flaması ▼ • 0,103 (03:45) • yaklaşan 0,0994 (−%3,5) • ✅ trendle uyumlu (düşen) • ₿ BTC 19:45–03:45: ⚠️ aynı yönde (▼), son 8 mum −%1,27, benzerlik %25 (düşük → şekil büyük ölçüde coine özgü). Ayı flaması şu ana kadar en güvenilir formasyon (ZK, APR, FF). Kontrol 05:15.
- 10 Aralık 04:09 TAKİP: BANANAS31 • 15 dk (Futures) • SH · Ayı flaması ▼ • 0,004877 (03:45) • yaklaşan 0,004777 (−%2,0) • ✅ trendle uyumlu. 0,005519 tepeden sert düşüş (direk) → küçük flama → kırılım. 04:09 Binance: 0,004938 (+%1,25, ters yönde tepki). Kullanıcının ekranında 25x Cross açık (bilgi; otomatik işlem yok kuralı).
- 10 Aralık 04:30 s108 CANLI TAKİP (kullanıcı onayı; '15 dk'da fiyat çok değişir, anlık çözüm lazım; kalan süre için mum çizebilecek mi'): eşleşen coinler (görünen kademe, en fazla 5) için Binance WebSocket kline akışı — Spot wss://data-stream.binance.vision/ws/<sym>@kline_<aralık>, Futures wss://fstream.binance.com/ws/... (sonuç nesnesine fut bayrağı eklendi; okuma aynı). Kartta (dizilim satırının altında) canlı kutu: 🔴 CANLI fiyat + başlangıca göre % (lehte yeşil/aleyhte kırmızı çerçeve) • 🕯️ açık mum saati, rengi, %, kapanışa kalan dk:sn, formasyon yönünde/TERS • 🎯 yaklaşan bitişe kalan % + en iyi fiyat; ulaşınca '✅ Yaklaşan bitişe ULAŞILDI' • 🕯️ başlangıçtan sonra kapanan mumlar 🟢🔴 + formasyon yönünde x/y. Mini grafik açık mumla canlı çizilir (kesikli çerçeve = oluşan mum; kapanınca normal mum, yenisi başlar). Saniyede bir yenileme; görünmeyen eşleşmelerin bağlantısı kapanır; kopunca yeniden bağlanır, sayfa öne gelince tekrar bağlanır (iOS arka planda durdurur). Eşleştirme/başlangıç/bitiş hesabı DEĞİŞMEDİ (kapanmış mumlar). Test: sahte WebSocket ile sayfa akışı hatasız, URL doğru (ethusdt@kline_15m), fiyat/%/geri sayım/hedefe kalan canlı güncelleniyor. Gerçek Binance bağlantısı telefonda denenecek.
- 10 Aralık 05:54 OTOMATİK TAKİP SONUÇLARI (5 mum): LO hepsi ❌ (03:00 günlük kapanış sonrası BTC düşüşü): AUCTION QM 04:05 −%1,96, HOME düşen takoz −%1,92 (takoz 0/5), ICP ters OBO −%0,63, ONDO ters OBO −%2,06, DOGE ters OBO −%1,46, BAN boğa flaması (eski şema) ❌. SH: EDEN ayı flaması −%2,82 ✅ (BTC benzerlik %25 idi), BANANAS31 ayı flaması +%1,85 ❌ (eski taban 0,004748 desteğine çarptı — önceden notlandı), FET yükselen takoz +%1,29 ❌ (yeni, ayrıntı görülmedi). Ayı flaması site sayacı 4/5. Öneri: aynı BTC olayındaki 3 ters OBO'yu tek olay say (−1 bir kez), düşen takoz −1 (0/5, şema yeniden çizim adayı), AUCTION QM 04:05 −1 (bozuldu), EDEN zaten site ✅ saydı.
- 10 Aralık 06:15 s109 TAKİP (kullanıcı: 'otomatik takibe gerek yok; ikinci tarama bu başlık içinde; kütüphanede değişiklik olmayacak'): 📒 Otomatik takip → 📒 Takip. 5 mumda kendiliğinden ✅/❌ ve skora işleme KALDIRILDI (takipKontrol çağrılmıyor; kütüphane kodu/verisi dokunulmadı; yakalama ⭐ puanı eskisi gibi). Yeni: '🔁 Devamı kontrol et' düğmesi — izlenenler kendi aralığıyla (Spot/Futures) başlangıçtan itibaren klines: TAM mumlar (son 2 tam mum) + anlık fiyat (yarım mum). Durum: 🎯 hedefe ulaşıldı (yaklaşan bitiş görüldü; kayda yak eklendi) • ❌ bozuldu (son 2 tam mum ters VE fiyat ters) • ✅ devam (fiyat formasyon yönünde) • ⏸ zayıf. Satırda: başlangıç → şimdi (%), hedefe kalan, tam mumlar 🟢🔴, son 2 yönünde x/2, en iyi fiyat, kontrol saati. Bitenler ayrı liste + '🧹 Bitenleri temizle'. Eski kayıtlar '(eski) 5 mumda doğru/yanlış' diye bitenlerde. Test hatasız.
- 10 Aralık 06:25 s110 SADELEŞTİRME (kullanıcı: 'tek ekrana sığmıyor, yazılardan silinmesi gerekenler var'): trend etiketi kısa ('✅ Trendle uyumlu', '⚠️ Trende ters', '➖ Trend yatay', '✅ Teyitli (X üstü)', '⚠️ Teyit yok • X üstü kapanış gerek'); BTC bölümü: başlık kaldırıldı, karar satırı tek satır ('₿ ⚠️ BTC aynı yön (▼) • benzerlik %X' vb.), grafik 110 px, alt satır '₿ saat–saat • BTC % • son q mum %'; kütüphane önizlemesi 150→110 px; 'Görsel açık' kısa yazı. MANTIK DÜZELTMESİ: BNCB'de 'BTC ters • coine özgü' + benzerlik %72 çelişkisi → benzerlik ≥%60 ise 'coine özgü' denmez ('⚠️ BTC ters (▼) ama şekil benzer'). Okuma/eşleştirme aynı.
- 10 Aralık 06:35 s111 (kullanıcı: 'izlenenlere canlı veri, kolaysa yapalım'; ALLO düşen takoz hedefi +%22 — BTC aynı yönde gördü): 📒 Takip açıkken her izlenen satırında canlı satır — 🔴 fiyat (başlangıca göre %, lehte yeşil/aleyhte kırmızı) • açık mum rengi % • kapanışa kalan; yaklaşan bitiş canlı görülürse '🎯 Yaklaşan bitiş görüldü (canlı)'. Bölüm kapanınca bağlantılar kapanır. Karar vermez (✅/⏸/❌ yine 🔁 ile). s108 altyapısı ortak (canliAc); eşleşme kartı bağlantıları ile karışmaz (kaynak etiketi). Test (sahte akış) hatasız.
- 10 Aralık 06:40 s112: Futures canlı akış düzeltildi — Binance USDⓈ-M WebSocket yönlendirme değişikliği (2026; eski URL 2026-04-23'te kapandı): kline '/market' yolunda → wss://fstream.binance.com/market/ws/<sym>@kline_<aralık> (eski /ws/ bağlanıyor ama veri göndermiyordu: ALLO 'canlı: canlı…' takılı kaldı). Spot (data-stream.binance.vision/ws) değişmedi (BNCB çalışıyordu). Takip satırındaki fazla boş satır kaldırıldı.
- 10 Aralık 06:40 s113: BNCB (Spot, az işlem) 'canlı: canlı…' takıldı — işlem olmayınca Binance kline akışı mesaj göndermez. Çözüm: bağlantıdan 3 sn sonra veri yoksa ve sonra her 20 sn sessizlikte REST'ten son mumlar çekilir (canliRest); akış gelirse yine anlık. Test: sessiz sahte akışta fiyat REST ile doldu, hatasız.
- 10 Aralık 07:10 FET İNCELEME (yan yana FET_takoz.png): SH · Yükselen takoz 04:00 0,0855 → 07:06 0,0887 (+%3,7, 24s tepe 0,0889; Gainer +%10,9). Şema: yükseliş → daralma → son 3–4 BÜYÜK kırmızı ile alt çizginin kırılması. FET: 03:00–04:00 küçük kırmızılar (~0,0855), önceki dip ~0,0845 kırılmadı → gerçek aşağı kırılım yok; yapı daralan takozdan çok merdiven/yükselen kanal; güçlü Gainer trendi. Site son 2 mum yönüne bakıyor ama mumların BÜYÜKLÜĞÜNE ve destek kırılımına bakmıyor. Takoz karnesi: düşen 0/5, yükselen ZEC ✅ / FET ❌.
- 10 Aralık 07:35 s114 KIRILIM ELEMESİ (kullanıcı: 'direk eleme olsun, uyarılar çoğaldı; formasyon tam kırılmış olmalı, oluşmadan takip edersem başa döneriz'): Veri taramasında (coinOku, okuma kodu değil) eşleşen formasyon için son TAM mumun kapanışı, son 2 mum hariç önceki q mumun (q=max(4,n/4)) gövde tepesini (LO) / gövde dibini (SH) geçmeli; geçmezse eleme. Gövde büyüklüğü şartı DENENDİ ama eklenmedi: üçgen/dikdörtgen/bayrak şemalarının kendi kırılımları 3–4 mumda yavaş (oran 0,46–1,16) → doğru eşleşmeleri elerdi. Şema öz-testi (düz seri): kahve, ikili dip, ters OBO, üçgenler, flama v2, dikdörtgen, bayrak, yükselen takoz, ayı bayrağı ve SH aynaları kırılımı GEÇİYOR; LO düşen takoz şemasının KENDİSİ geçmiyor (son kapanış 25,0 < önceki tepe 25,1 → şema gerçek kırılım göstermiyor; 0/5 karnesinin olası sebebi; yeniden çizim adayı). FET benzeri seri elendi. Sayfa testleri: SOL (flama v2) ve eski flama verisi eşleşmeye devam, merdiven elendi, ETH ayı bayrağı eşleşiyor. Sıkı mod açıklamasına 'son mum kırılımı kapanışla' eklendi.
- 10 Aralık 07:40 SH · YÜKSELEN TAKOZ YENİ TASLAK D (kullanıcı orijinal seçti: investingoal GBP/USD 1D Tem–Eki 2024 — yalnız yapı alındı, görsel kullanılmadı): yapı: düz taban → H1 → derin L1 (tabanın altına) → H2 → daha yüksek L2 → H3 (artış küçülüyor = daralma; alt çizgi daha dik) → 4 büyük kırmızı ile L2'nin altına kırılım. Dokunuş: üst 3, alt 2. Taslak: [20,6 20,2 20,8 25,0 21,5 26,8 24,2 27,8 27,2 23,0], 33 mum, kısa iğne, son 2 kırmızı, son kapanış 23,0 < önceki 8 mumun gövde dibi 24,2 → s114 kırılımını geçiyor. Eski şema: son mumlar da kırmızı ama yapı tek yükseliş + tepe (dip dokunuşu yok). Ekleme kullanıcı onayı bekliyor.
- 10 Aralık 07:50 TASLAK E (kullanıcı: 'daha iyisi mümkün'): mum mum elle kapanış dizisi — her bacakta karışık renkler (gerçekçi), yavaş L1 düşüşü (7 mum), taban altına hafif sarkma, güçlü H2 yükselişi, L2'de küçük tepki, H3 kısa, tepe sonrası 1 küçük yeşil tepki ve 2 büyük kırmızı kırılım (son kapanış 24,2 < L2 25,3). Dizi: 20,6 20,3 20,8 | 21,4 22,9 22,6 24,6 26,0 | 25,3 25,7 24,4 23,1 23,5 21,9 20,4 | 21,8 21,4 24,9 27,2 28,8 | 27,5 27,9 26,0 25,3 | 26,9 26,6 28,8 30,2 | 29,9 | 28,6 28,9 26,4 24,2. s114 geçiyor. Onay bekliyor.
- 10 Aralık 07:55 TASLAK F (kullanıcı: 'sona 2 mum daha eklersen formasyon tam çıkacak'): E + 2 kırmızı devam mumu (23,3 / 22,4) → 35 mum, son 4 mum kırmızı, s114 geçiyor. Onay bekliyor.
- 10 Aralık 08:00 TASLAK G (kullanıcı orijinalde kırılım bölgesini yakınlaştırıp 'tam bu nokta' dedi): son bölüm orijinale göre: tepede karışık küme (30,0 → 29,5 R / 30,3 G / 29,8 R), ardından kırmızı, küçük kırmızı, destek çizgisini kesen BÜYÜK kırmızı (28,6→25,9), sonra 2 küçük kırmızı (25,6 / 25,3) — kesim kuralı: hareket başı + 2 mum. 35 mum, s114 geçiyor. Onay bekliyor.
- 10 Aralık 08:05 s115: 'SH · Yükselen takoz' klasik listede YENİ şema (taslak G → formasyonlar/klasik/SH_yukselen_takoz_v2.png, 35 mum; eski SH_yukselen_takoz_donus.png arşivde). Test (gerçek okuma + sıkı mod + s114): G şeklindeki veri → yeni şema %100 (kanal 35/35, dizilim %100), eski şema eşleşmedi; FET benzeri yükselen kanal + küçük kırmızılar → ELENDİ (kanal 20/35). Kullanıcı: yedek → kütüphanede eski 'SH · Yükselen takoz' Sil → '📐 Karşılaştır ve ekle'.
- 10 Aralık 16:30 s116: Kütüphane önizlemesi — Hazırla'dan gelmeyen kayıtlar (📐 klasik, Görsel Ekle) da kanallarla gösterilir (temiz çizim + eşleştirmenin kullandığı otomatik kanallar: hazirOf/hzKanallar ile aynı). Büyütmede '👁 Orijinal' düğmesi bu kayıtlarda da var. Yalnız gösterim; okuma/kayıt değişmedi. Test: 18 klasik kayıt eklendi, takoz/flama/OBO kanallı, hata yok.
- 10 Aralık 17:40 s117: Klasik şemaların kanalları ELLE yerleştirildi (kullanıcı: 'kanallar gelişigüzel, belirgin olsun'). liste.json'a her şema için kanal bölümleri [ilk,son,tür] + boyun çizgisi eklendi; çizgiler bölümdeki iğnelere değen en sıkı çizgi (takoz/üçgen/flamada daralma görünür), D=düz yatay (dikdörtgen/taban), boyun siyah. Kırılım mumları kanal dışında bırakıldı. Görsel Ekle kayıtları s116 otomatik kanalla. Yalnız gösterim; eşleştirme (hazirOf/kanal20) DEĞİŞMEDİ — ileride elle kanallar eşleştirmeye de bağlanabilir (onay gerek).
- 10 Aralık 17:30 takip kararları: ALLO F (LO · Düşen takoz, 06:00 0,1434 → 0,1322 −7,8%, en iyi 0,1479) → −1 (kullanıcı). BNCB (LO · QM, −1,5%) → PAS (kaplumbağa coin, sayılmaz). Öneri bekliyor: fiyat formasyon dibinin/tepesinin ötesine geçince son mum renginden bağımsız 'Bozuldu'.
- 10 Aralık 17:45 s118: Takip (İzlenenler + Bitenler) satırında formasyon adı dokunulabilir (📚): kütüphane açılır, o karta kaydırılır, 4 sn mavi vurgulanır (mevcut __kutuphaneGoster). Kütüphanede yoksa satırda 'bulunamadı' notu. Test: ALLO → LO · Düşen takoz kartı açıldı/vurgulandı; olmayan ad → not, hata yok.
- 10 Aralık 17:55 s119: LQTY ekranında 'LO · Boğa flaması' kütüphane görseli ESKİ şema (30 mum, merdiven) çıktı → kullanıcının kütüphanesinde s106 yenilemesi uygulanmamış; s117 elle kanalları ad üzerinden eski görsele yanlış oturttu. Düzeltme: liste.json'a 'dizi' (mum renk dizisi) eklendi; elle kanallar yalnız mum sayısı + dizi aynıysa çizilir, değilse otomatik kanal. Test: 18 yeni şema elle kanallı, eski boğa flaması otomatik. Kullanıcıya: eski Boğa flaması (ve gerekirse Yükselen takoz) Sil → 📐 Karşılaştır ve ekle.
- 10 Aralık 17:55 s120: BAŞLANGIÇ FİYATI = tarama anındaki CANLI fiyat (açık mumun son fiyatı), son tam mumun kapanışı değil (kullanıcı, LQTY: kart 17:15 kapanışı 0,1239 gösterdi, canlı 0,1246'ydı). Eşleştirme/kırılım yine yalnız tam mumlarla. Yaklaşan bitiş, kalan %, takip giriş fiyatı canlı fiyattan; t0 (BTC kıyası, devam kontrolü) son tam mum. Kartta 'Başlangıç X • canlı HH:MM'. Açık mum yoksa eski davranış. Test: SOL son tam 0,253, canlı 0,252 → Başlangıç 0,252 • canlı; eşleşme aynı, hata yok.
- 10 Aralık 18:10 s121: Kullanıcı kuralı netleşti: 'Tarama bittiği anda canlı fiyattan işlem yapar; karşılaştırmada son 2 biten mum esas alınır.' Tarama bitince uyan coinlerin canlı fiyatı yeniden çekilir (klines limit=1, açık mumun son fiyatı) → başlangıç fiyatı, bitiş %'si ve takip girişi bu fiyat; kartta 'canlı HH:MM (tarama sonu)'. Takibe ekleme de tarama sonunda. Eşleştirme/kırılım değişmedi (tam mumlar). Klasik bitiş ölçüsü (yapıdan) aynen kaldı. Test: tarama sonu fiyatı 0,2555 → kart + takip 0,2555, hata yok.
- 10 Aralık 18:13 TAKİP: WOO 15 dk LO · Boğa flaması — başlangıç 0,01159 (canlı 18:11, tarama sonu; s121 çalıştı), yaklaşan 0,01211 (+4,5%), trendle uyumlu, BTC ters (▼ −1,96%) benzerlik %7 (coine özgü). Grafik 10:00'dan beri merdiven yükseliş (~+18%), açık mumda uzun iğneler; 19:00 fonlama + 4s kapanış yakın. Kütüphanedeki boğa flaması büyük ihtimalle hâlâ ESKİ şema. LQTY (17:15, eski boğa flaması) yaklaşan 0,1254'e ulaştı (24s tepe 0,1260) → +1 adayı, kullanıcı kararı bekliyor.
- 10 Aralık 18:15 TAKİP: O 15 dk LO · Düşen takoz — başlangıç 0,6765 (canlı 18:15), yaklaşan 0,7841 (+15,9%, takoz ölçüsü = formasyon tepesi), teyitli (0,6763 üstü), BTC ters benzerlik %11. Grafik 10:15'ten beri 0,81→~0,65 düşüş, son mumlarda tepki. (Düşen takoz şu an 0/6; şema eski.) WOO yeniden tarandı: başlangıç 0,01157 (18:14), yaklaşan 0,0121, BTC benzerlik %3.
- 10 Aralık 18:25 s122: Takip satırları LO yeşil / SH kırmızı (arka plan + çerçeve + formasyon adı; yalnız renk). Her satırın sonunda '🗑 Takipten çık' (iki dokunuş: 'Emin misin?' 3 sn → sil). Yeni kayıtlarda başlangıç saati canlı fiyatın alındığı saat ('18:15 canlı'), eskilerde mum saati. Test: renkler doğru, ETH silindi, hata yok.
- 10 Aralık 19:35 s123: '📱 Tarama boyu (bu cihaz): 20/10/5' (localStorage taramaBoyu; cihaza özel). 20 = eskisi gibi. 10/5 = kademe/futures parçalara bölünür, her parçanın kendi 🔭 düğmesi (taranan parçada ✅ saat); sonuçlar birikir, aynı parça yeniden taranınca yalnız o coinler yenilenir. Okuma/eşleştirme değişmedi. Test (10): 1–10 9 sn, 11–20 9 sn, uyanlar birikti (2), hata yok. Not: hızlandırma fikri (formasyonlar arası aynı pencere okumasını paylaşmak, sonuç aynı, ~2-3x) beklemede.
- 10 Aralık 19:45 s124: BTC kıyası da SON 2 TAM MUM kuralıyla (kullanıcı, NIL: BTC grafiğinde son mum yeşil, site '▼' diyordu — eskiden son %25 mum eğilimi). İkisi yeşil ▲, ikisi kırmızı ▼, karışık 'kararsız'. Yazı netleşti: '₿ BTC son 2 mum 🟢🔴 ▼ • LO'ya ters • coine özgü • benzerlik %X' / '… • SH ile aynı yön'. Uzun eğilim (son q mum %) ayrıntı satırında. Renk/uyarı mantığı aynı (aynı yön ⚠️, ters+coine özgü 🟢). Test: hata yok.
- 10 Aralık 19:48 TAKİP: HANA 15 dk LO · Düşen takoz — başlangıç 0,01496 (canlı 19:46), yaklaşan 0,01569 (+4,9%), teyit yok (0,01505 üstü kapanış gerek), BTC benzerlik %13 (eski yazı; sayfa yenilenmemiş). Düşen takoz test havuzu: ALLO −1, O, HANA (NIL teyitsiz, takibe alınmadı önerisi).
- 10 Aralık 20:05 s125: Kartlardaki '⚠️ Yaklaşan bitiş ▸ ayrıntı' kutusu iPhone'da açılmıyordu (kullanıcı, AAVE). Sebep (muhtemel): üstteki CANLI kutu her saniye yeniden yazılıyordu → kutu kayıyor, iOS dokunuşu düşürüyor. Düzeltme: aç/kapa parmak kalkınca (pointerup) ve durum Set'te saklanır (yenilemede kapanmaz); CANLI kutu yalnız içerik değişince yazılır. Test: açılıyor, kademe yeniden çizilince açık kalıyor, ikinci dokunuşta kapanıyor.
- 10 Aralık 20:07 TAKİP: SOMI 15 dk LO · Düşen takoz — başlangıç 0,1416 (canlı 20:07), yaklaşan 0,1498 (+5,8%), teyit yok (0,1457 üstü kapanış, +2,9% uzak), BTC son 2 mum 🔴🟢 kararsız, benzerlik %0 (s124 yazısı çalışıyor). Gözlem: düşen takoz eşleşmeleri çoğunlukla 'teyit yok' ile geliyor (NIL, HANA, SOMI).
- 10 Aralık 21:00 s126: ÜÇ AŞAMA (kullanıcı tasarımı: '1. eşleşme şimdiki gibi; 2. eşleşme sıkı modda formasyon devam ediyor mu; 3. takip sonuca vardı mı — yanlış sonuç hiç sonuçtan kötü'). Tarama eşleşmeleri değişmedi. Uyan coin Takip'te önce '🧪 2. Eşleşme (sıkı)' bölümüne girer; teyit seviyesi: dip/tepe/takozda son pivot (geçilmemişse), diğerlerinde/geçilmişse kırılım mumlarının (son 2 tam mum) ucu. 🔁 ile kontrol: başlangıçtan sonra bir TAM mum bu seviyenin ötesinde kapanırsa İzlenenler'e geçer (giriş = o anki canlı fiyat, sayım teyit sonrası; 'ilk eşleşme' fiyatı da saklanır). 8 tam mumda gelmezse ya da son 2 tam mum ters + fiyat ters → '🚫 2. eşleşmeyi geçemedi' (Bitenler). Takozda elemeyi taramaya koyma denemesi (s126 ilk hâli) G şemasını da eliyordu → geri alındı. Test: aday/teyit→izleniyor/8 mum→elendi2 doğru, hata yok.
- 10 Aralık 21:15 s127: '🤖 AI modu (bu cihaz)' — tablet için otomatik tarama (kullanıcı: 'tablet sürekli tarasın, yavaş da olsa; telefonla biz kendimiz yapıyoruz'). Başlat → her 15 dk mum kapanışından ~30 sn sonra tur: Futures yükselen/düşen → 1–5. kademe → 6–8. tablolar (boş tablo atlanır) → 🔁 devam kontrolü (2. eşleşme + izlenenler). Tur uzarsa sonraki ilk kapanışta. Elle tarama sürerken bekler. Açık/kapalı localStorage (otoMod), yenilemede devam; son 12 tur özeti (otoKayit). Wake Lock ile ekran açık tutulur (dokunuşta yeniden ister). Okuma/eşleştirme değişmedi. Test: tur çalıştı, SOL 2. eşleşmeye düştü, yenilemede AÇIK kaldı, hata yok.
- 10 Aralık 21:35 s128: (1) 2. eşleşmede YENİDEN TARAMA (kullanıcı): her yeni tam mumdan sonra aday coin aynı motorla (coinOku, sıkı mod, aynı aralık) yeniden taranır; ters yönde formasyon uyarsa elenir; İzlenenler'e geçiş = teyit kapanışı + yeniden tarama ters değil. Satırda '🔭 Yeniden tarama (HH:MM mumu): ✅ hâlâ uyuyor / ❌ ters / görünmüyor'. (2) AI modu zamanlaması: tur 15 dk kapanışından 1 dk sonra (:01/:16/:31/:46) başlar; önce 2. eşleşme + izlenenler, sonra listeler; bir sonraki kapanıştan 20 sn önce durur, kalan listeler sonraki turda kaldığı yerden. Test: aday teyit+aynı yön → izleniyor; ters formasyon → elendi2; hata yok. (Düzeltme: yeniden taramada kırpma sorusu atlanır.)
- 10 Aralık 21:40 s129: 2. eşleşmede teyit gelmeden ilk eşleşme fiyatından formasyonun TERSİNE %X giden coin OTOMATİK SİLİNİR (Bitenler'e düşmez). X cihaza özel seçim: %1 / %2 / %3 (varsayılan %2, localStorage adaySilYuzde). Son 10 silinen 'Otomatik silinenler' satırında (coin, saat, %). Devam eden (teyit + yeniden tarama uygun) coin doğrudan İzlenenler'e geçer (zaten s128). Test: C (−5%) silindi, SOL izlenenlere geçti, B ters formasyonla elendi, hata yok.
- 10 Aralık 22:00 s130: 2. eşleşme kararı KANALLA (kullanıcı: 'kanal dışı 3 mum olsun, 1 saati kapsar'). Eşleşmede formasyonun son bölümünden (kırılım mumları hariç, son ~%30) fiyat kanalı çıkarılır (kapanışa doğru + iğne zarfı + %20 pay) ve ileri uzatılır. İlk 4 tam mumda: kanalın TERS tarafında 3 tam mum kapanışı → otomatik silinir (Otomatik silinenler notu); kanal içinde 4 mum kalırsa ya da formasyon yönünde kırarsa → İzlenenler (gecis notu). Teyit kapanışı da geçiş sayılır. Yeniden taramada ters formasyon → elenir. Sabit %1/%2/%3 kaldırıldı. Satırda '📐 Kanal (%20 paylı): alt – üst • ters dışarıda x/3 • y/4 mum'. Kanalsız eski kayıtlar eski kuralla. Test: A 4 mum kanal içinde → izleniyor; C kanal dışı → silindi; B ters formasyon → elendi; hata yok.
- 10 Aralık 22:15 s131: (1) ⭐ puan artık yakalamada VERİLMEZ; yalnız İzlenenler'de 🔁 kontrolünde 🎯 hedefe ulaşınca bir kez verilir (kullanıcı: 'puanlama izlemeye göre; sadece izlemedeki başarıda'). AI modunun puan şişirmesi de böylece kapandı. (2) Yığılma olmasın: 2. eşleşmede otomatik silinen, elenen ya da İzlenenler'e geçen coin 1. eşleşme (tarama sonuç) listesinden de kalkar. Test: 1 uyan → İzlenenler'e geçince 0, hata yok. Kullanıcı tableti AI modunda başlatıp 02:00'de sonuçlara bakacak.
- 10 Aralık 23:30 s132: (1) AI modu 'liste bitince duruyor' (kullanıcı): tasarım gereği yeni mumu bekliyordu; ekranda artık '✅ Bu tur bitti • ⏸ yeni mumu bekliyor: sonraki tur HH:MM (kalan X dk)' yazıyor. Ayrıca bekçi: 20 sn'de bir, zamanlayıcı kaçtıysa (iOS) turu başlatır. (2) Takip üç başlık (kullanıcı): 🔭 1. Eşleşme • ilk bulunanlar (aday) / 🧪 2. Formasyon devam • devam eden formasyonlar (izleniyor/devam/zayıf) / 📒 3. Takip • sonuçlar (hedef/bozuldu/devam etmedi + kanal dışı silinenler notu). Başlıkta sayılar: '• 🔭 x • 🧪 y • 📒 z'. Test: üç bölüm doğru dolu, hata yok.
- 10 Aralık 23:35 s133: AI modu: sayfa yenilenince/başlatılınca kapanışa <2 dk kaldıysa '0 liste' boş tur atılmaz, doğrudan sonraki kapanışı bekler (kullanıcı ekranında 23:29 turu 0 liste görünüp 'durdu' sanıldı).
- 10 Aralık 23:55 s134: AI modu SÜREKLİ DÖNGÜ (kullanıcı: 'tarama zaten devam ediyor 1→2→3→4, sonra başa dönüyor; bekleme yazısı kafa karıştırıyor'). Listeler sırayla, bitince başa döner; tur kesme/deadline kaldırıldı. Bir liste aynı kapanmış mumla ikinci kez taranmaz: başa dönüldüğünde sıradaki liste bu mumla taranmışsa yeni kapanış +1 dk beklenir ('⏳ Tüm listeler bu mumla tarandı • yeni mumla devam: HH:MM'). Her yeni mumda (kapanış +1 dk sonrası ilk fırsatta) önce eşleşme + formasyon devam kontrolü. Kısa durum yazısı ('🔭 3. kademe (5/8)'); tam tur özetleri. Bekçi 20 sn. Test: 8 liste döndü, bekleme doğru (00:01), durdur çalıştı, hata yok.
- 11 Aralık 00:10 s135: AI kutusu sadeleşti (kullanıcı: 'sıralamayı anlamadım'): eski biçimli tur özetleri gizlendi (otoKayit2), tek cümlelik son tur özeti ('Son tam tur HH:MM'de başladı, X dk sürdü: tüm listelerde N coin bulundu'), kapalıyken sade açıklama.
- 11 Aralık 00:10 s136: Takip başlığı '• 🔭 x yeni • 🧪 y izleniyor • 📒 z bitti' (kullanıcı 5 • 15'i oran sandı).
- 11 Aralık 00:12 s137: 'bitti' sayısı gerçek toplam (önce liste sınırı yüzünden en fazla 15 görünüyordu); başlıkta '>15 ise son 15 gösteriliyor'. Eski (5 mumda doğru/yanlış, s109 öncesi) kayıtlar da sonuçlarda sayılıyor.
- 11 Aralık 00:18 s138: ACİL DÜZELTME — s135 metnindeki kesme işaretleri (Başlat'a, Takip'e) JS dizgesini bozmuştu → ana kod hiç çalışmıyor, Veri açılmıyordu (s135–s137 bozuk). Kaçış eklendi; tüm script'ler node --check ile kontrol edildi, Veri açılıyor, hata yok. DERS: her yayından önce node --check + sayfa yükleme testi şart.
- 11 Aralık 00:25 s139: AI modu kutusu Veri'nin en üstüne, Mum aralığının üstüne taşındı (kullanıcı: listelerin arasında el değiyordu; ayrı #otoKutu, kendi tıklama dinleyicisi). Takip başlığı Başlat gibi dolu turuncu hap düğme; kademe/futures/tablo başlıkları dolu düğme görünümü (#334155, açık #6d28d9). node --check + yükleme testi geçti.
- 11 Aralık 00:30 s140: Takip tek düğme yerine Başlat gibi ÜÇ AYRI DÜĞME (kullanıcı): 🔭 Eşleşme (mor) • 🧪 Devam (yeşil) • 📒 Sonuç (turuncu), altında sayı; dokunulan bölüm açılır (beyaz çerçeve), aynısına tekrar dokununca kapanır. 🔁 Devamı kontrol et her bölümde üstte. node --check + yükleme + sekme testi geçti.
- 11 Aralık 02:08 TAKİP (bekle): WLD 15 dk SH · QM 11-03 21:15 — başlangıç 0,2 (canlı 02:07), yaklaşan 0,1938 (−3,1%), trendle uyumlu, BTC son 2 mum 🔴🔴 ▼ SH ile aynı yön ⚠️ benzerlik %52 (BTC ~46.972'ye sert düştü). Grafik: 0,203→~0,1974 sert düşüş, açık mum 0,2'ye tepki. 03:00 günlük kapanış + fonlama yakın. QM geçmişi: AUCTION −1.
- 11 Aralık 02:10 TAKİP: WBTC 15 dk SH · Alçalan üçgen — başlangıç 47.075,31 (canlı 02:09), yaklaşan 46.820,46 (−0,5%), trendle uyumlu, BTC benzerlik %96 (WBTC = BTC'nin kendisi → BTC'nin formasyonu). Açık mumda 46.680'e uzun alt iğne + tepki (alıcı var). 03:00 günlük kapanış yakın. WLD (SH QM) ile aynı yön; ikisinin sonucu BTC'ye bağlı.
- 11 Aralık 02:12 TAKİP: LYN 15 dk LO · Boğa flaması — başlangıç 0,01833 (canlı 02:11), yaklaşan 0,01844 (+0,6%, çok yakın), trendle uyumlu, BTC son 2 🔴🔴 ▼ LO'ya ters, benzerlik %0 (coine özgü). Grafik: 18:00'den 0,0174→0,01845 yükseliş + tepede yatay bekleme (gerçek bayrak/flama görünümlü). Kütüphane önizlemesi hâlâ ESKİ boğa flaması şeması gibi. Aynı anda WLD (SH, BTC'ye bağlı) ve WBTC (SH) takipte → BTC düşüşünde LO'nun BTC'den bağımsız davranışı testi.
- 11 Aralık 02:22 TAKİP: ZEC 30 dk SH · Ayı flaması — başlangıç 745,65 (canlı 02:22), yaklaşan 728,09 (−2,4%), trendle uyumlu, BTC son 2 🟢🔴 kararsız, benzerlik %52 (coine özgü). NOT: dün 22:54 ZEC 15 dk LO · Düşen takoz (teyitli) 775,72'den yakalanmıştı, hedef 799,58 → fiyat şimdi 745 (−3,9%) = o LO takip başarısız olmalı (takipte ne olduğu kontrol edilecek: kanal silme/❌). Aynı coinde önce LO (15 dk) sonra SH (30 dk).
- 11 Aralık 02:23 TAKİP: HBAR 30 dk SH · Ayı flaması — başlangıç 0,04658 (canlı 02:23), yaklaşan 0,04592 (−1,4%), trendle uyumlu, BTC son 2 🟢🔴 kararsız, benzerlik %57 (sınıra yakın). Grafik 10:00'dan beri düzenli düşüş + kısa yatay + yeni kırmızı kırılım. ZEC ile aynı formasyon/aralık/saat → ayı flaması (en güçlü, 4/5) için iki örnek birden.
- 11 Aralık 02:25 TAKİP: WOO 30 dk LO · Boğa flaması — başlangıç 0,01311 (canlı 02:25), yaklaşan 0,01342 (+2,4%), trendle uyumlu, BTC kararsız, benzerlik %11. SONUÇ: dün 18:14 WOO 15 dk LO · Boğa flaması (0,01157 → hedef 0,0121) HEDEFE ULAŞTI (fiyat 0,0131, ~+13%) → +1 adayı (eski boğa flaması şeması). 10:00'dan beri ~+35% yükseliş, geç giriş riski.
- 11 Aralık 02:55 s141: Takip'te 🔭 Eşleşme ve 🧪 Devam kartlarına CANLI GRAFİK (kullanıcı; 📒 Sonuç kartlarında grafik/akış YOK — biten formasyon). Geçmiş mumlar kart açılınca bir kez REST ile çekilir (en az 40, başlangıçtan bu yana +25, en fazla 150), üstüne mevcut canlı akışın (s108/s111 WebSocket) kapanan + açık mumu eklenir; grafik yalnız açık bölümde ve veri değişince çizilir. Katman: mavi kesikli = giriş fiyatı, sarı kesikli = 🎯 hedef, dikey gri = başlangıç mumu; ölçek giriş ve hedefi de kapsar. 2 kez dokun → büyür (katman korunur). Yalnız gösterim: eşleştirme/devam/puan kararlarına dokunulmadı. node --check + sayfa yükleme + 3 sekme testi geçti, hata yok.
- 11 Aralık 03:05 s142: Canlı grafik artık '📈 Grafik ▾' düğmesiyle açılır/kapanır (kullanıcı; açık olanlar kart yenilenince açık kalır). Altında '📚 Kütüphanedeki formasyon: <ad>' — aynı formasyonun kütüphane görseli (kanallı önizleme, s95 önbelleği); dokununca kütüphanedeki büyük görünüm açılır. Sonuç kartlarında yok. Yalnız gösterim. node --check + yükleme + aç/kapa testi geçti, hata yok. Soru (cevap bekliyor): kütüphane görselinde canlı ilerleme işareti (fiyatın giriş→hedef yolunda nerede olduğu) — öneri sunuldu.
- 11 Aralık 03:15 s143: Kütüphane görselinde CANLI KESİK ÇİZGİ (kullanıcı: 'sadece kesik kesik çizgi; kütüphaneye zarar vermesin'). 📈 Grafik açıkken kütüphane önizlemesinin KOPYASI üstüne: formasyonun son mumundan (kesim) başlayan siyah kesik çizgi = girişten sonraki fiyat yolu (her kapanan mum bir adım, uç nokta canlı; uçtaki nokta yeşil = formasyon yönünde, kırmızı = ters). Ölçek her formasyonda aynı: giriş = son mumun kapanışı, 🎯 hedef (sarı kesik) = görsel yüksekliğinin %25'i kadar formasyon yönünde → çizgi sarıya değerse hedef görülmüştür. Son mum yeri görselden renkle bulunur (yeşil/kırmızı dikey koşu, kanal/hedef çizgileri sayılmaz). Kayıtlı görsel, kanallar, eşleştirme değişmedi. node --check + yükleme testi (LO düşen takoz şeması + kanal çizgileriyle) geçti, son mum doğru bulundu, hata yok.
- 11 Aralık 03:20 s144: GİRİŞ PERDESİ (kullanıcı: 'basit perdeleme, siyah ekranda 4 haneli şifre'). perde.js — Okuyucu.html, index.html, İndex.html başında; şifre girilmeden sayfa içeriği gizli (siyah ekran 🔒 Giriş şifresi). Şifre koda AÇIK yazılmadı, yalnız SHA-256 özeti (tuzlu) var; doğru girilince cihaz hatırlar (localStorage perdeGiris). Arama motorları için noindex. Gerçek güvenlik DEĞİL (depo herkese açık, kod okunabilir) — kullanıcıya anlatıldı; veriler zaten cihazlarda. Şifre değiştirmek: perde.js'teki OZET güncellenir. Test: yanlış şifre reddedildi, doğru şifre açtı, yenilemede hatırladı, hata yok. Gerçek giriş (sunucuda kontrol, Gmail onayı) ileride hosting/veritabanına taşınınca.
- 11 Aralık 04:30 s145: AI modunda EK TARAMA (kullanıcı: 'coin sayısını artıralım, non stop devam etsin; kaplumbağaları çıkar'). Bütün listeler bu mumla taranınca beklemek yerine hacim sırasında 101–200. coinler 5'erli parçalarla taranır (~20 sn/parça); yeni mum gelince önce eşleşme+devam, sonra ana listeler; ek tarama sonra kaldığı yerden. Bir mumda ek liste bitince eskisi gibi bekler. KAPLUMBAĞA = 24 sa en yüksek–en düşük aralığı %4'ten küçük → ek taramaya alınmaz (yalnız ek taramada; ana listeler aynı). Uyanlar 🔭 Eşleşme'ye düşer, ayrı kutu yok. Okuma/eşleştirme değişmedi. Test (112 sahte coin, 6 kaplumbağa): ana tur → ek 1–5, 6–6 → bekleme; hata yok.
- 11 Aralık 04:40 s146: Kütüphane TEK SÜTUN (kullanıcı: 'ekran çok karmaşık, yan yana değil alt alta'). Görsel yüksekliği 105 → 170 px, kanallı önizlemeler en fazla 230 px. Yalnız görünüm. Test: 3 kayıt alt alta, kanallar görünüyor, hata yok. Bekleyen soru: Sonuç (📒) sonuçlarının kütüphane skoruna otomatik +1/−1 işlenmesi — kural kullanıcıya soruldu.
- 11 Aralık 04:50 s147: SONUÇ → SKOR OTOMATİK (kullanıcı: '9 Aralık'ta yalnız eşleştirme vardı; bugün 2. eleme + sıkı kontrol eklendi, artık taviz yok, sonuç bölümünde ya 0 ya 1'). 🎯 Hedefe ulaşıldı → kütüphane net skoru +1, ❌ Bozuldu → −1; otomatik, her sonuç bir kez (x.skorlandi), satırda '📚 skor +1/−1'. Elle günlüğüne yazılır → kütüphanede ↶ ile geri alınır. Kural öncesi bitmiş eski sonuçlara dokunulmadı. 🚫 Formasyon devam etmedi (2. eşleşmede elenen) şimdilik skora işlenmiyor (kullanıcıya soruldu). KÜTÜPHANE SIRASI: tek sıra, yalnız net skora göre (en çok artı en üstte, puansızlar ortada, eksiler altta; kral önceliği kaldırıldı). Test: hedef +1, bozuldu −1, ikinci kontrolde tekrar sayılmadı, sıra doğru, hata yok.
- 11 Aralık 05:00 s148: 🚫 Formasyon devam etmedi (2. eşleşmede elenen) da otomatik −1 (kullanıcı: 'iki kez formasyon kontrolü yapıyoruz; sonuçta puan alan/almayan sıralamayla tespit edilecek; site çalışıp bilgi üretecek'). Böylece Sonuç bölümündeki her kayıt ya +1 (🎯) ya −1 (❌/🚫). 1. eşleşmede kanal dışına çıkıp sessizce silinenler (Sonuç'a düşmeyen) skora işlenmiyor. Test: hedef +1, bozuldu −1, devam etmedi −1, tekrar sayılmadı, sıra doğru, hata yok.
- 11 Aralık 05:10 s149: Kütüphane kartına 📊 TESPİT ORANI (kullanıcı: 'çok tespit edilmiş ama puan alamamış = zayıf formasyon; ikili karşılaştırma'). Satır: '📊 N tespit • M sonuç • başarı %X (✅a ❌b)' — yeşil ≥%60, sarı %40–59, kırmızı <%40. Tespit = her yeni takip kaydı (takipEkle); sonuç = otomatik +1/−1 (r.sonucSay). ↶ otomatik sonucu geri alırsa oran da düzelir (günlükte A+/A-). Sayım s149'dan itibaren; s147–s148 arasındaki birkaç otomatik sonuç ve elle puanlar orana girmez (net puanda durur). Sıralama yine net puana göre. Test: oranlar ve renkler doğru, hata yok.
- 11 Aralık 05:20 s150: 📒 Sonuç kartlarına da 📈 Grafik (kullanıcı: 'biten formasyonların son hâlini formasyon üstünde çizgiyle görelim'). CANLI AKIŞ YOK: mumlar düğmeye basınca bir kez çekilir (başlangıçtan 25 mum önce → bitiş kontrolü + 1 mum); başlık '📒 Son hâli (bitiş HH:MM)'. Grafikte giriş/🎯/başlangıç çizgileri; kütüphane görselindeki kesik çizgi bitiş anında durur. Yalnız gösterim. Test: hedefe ulaşmış kayıt — grafik + kütüphane çizgisi çizildi, hata yok.
- 11 Aralık 05:25 s151: DÜZELTME — üstteki sarı sürüm etiketi (#surumEtiket) s141–s150 boyunca elle güncellenmemişti, telefonda 's140' görünüyordu (site aslında günceldi). Etiket artık HZ_SURUM'dan kodla yazılıyor; her yayında yalnız HZ_SURUM değiştirilecek.
- 11 Aralık 05:40 s152: FORMASYON KARNESİ (kullanıcı: 'ilk taramada yakalanan formasyon kütüphanedeki sıralamaya göre kullanıcıya bilgi vermeli; en yüksek skorlu formasyon çıktığı anda fark edilsin'). Eşleşme kartında (formasyon adının hemen altında, büyük), kütüphane karşılaştırma kutusunda ve Takip satırlarında (Eşleşme/Devam/Sonuç) renkli şerit: '🏆 Kütüphanede 1. sıra / 18 • +6 puan • ✅8 ❌2 • başarı %80'. Renk: ilk 3 ve artı = altın 🏆, artı = yeşil ✅, sıfır = gri ⚪ (henüz sonuç yok), eksi = kırmızı ⚠️ 'zayıf formasyon'. Sıra kütüphanedeki sıralamayla aynı (net skor). window.__formasyonKarne. Test: altın/kırmızı şeritler doğru, hata yok.
- 11 Aralık 05:50 s153: SIRA ROZETİ (kullanıcı: 'yazı çok, gözden kaçar; formasyonun yanında sıralama numarası yuvarlak dairede, polis ışığı gibi yanıp sönsün'). Formasyon adının hemen solunda yuvarlak rozet = kütüphane sıra numarası (tarama kartında 38 px, takipte 30 px). İlk 3 + artı puan → kırmızı/mavi POLİS IŞIĞI (1,2 sn döngü, parlama); artı → yeşil, puansız → gri, eksi → kırmızı (sabit). s152 karne şeridi altında duruyor. Test: rozet ve animasyon çalıştı, hata yok.
- 11 Aralık 05:55 s154: Kademe kutularındaki 'Sıkı mod: kanal payı %15 • …' yazısı gizlendi (kullanıcı: 'kaldırsak ya da saklasak'); yerinde küçük gri 'ⓘ sıkı mod', dokununca açılır. Kurallar değişmedi.
## ▶️ YARIN (12 Aralık) — açık soru: hedef girişten ÖNCE geçilirse
- Bulgu (11 Ara 05:59): Hedef kontrolü yalnız Devam'da (izleniyor), açık mum dahil mum iğnelerine bakıyor (kapanış beklenmez; karar 🔁 kontrol anında). Eşleşme'de (aday) hedefe bakılmıyor. AÇIK: aday aşamasında fiyat hedefi geçerse, Devam'a geçişte giriş = o anki canlı fiyat (hedefin ötesinde) olur, hedef aynı kalır → sonraki kontrolde hemen +1 (girişte zaten geçilmiş hedef başarı sayılıyor).
- Seçenekler: A) Devam'a geçerken hedef zaten geçilmişse Sonuç'a '⏩ Hedef girişten önce görüldü', skor 0 (önerilen; 'yanlış sonuç hiç sonuçtan kötü'). B) Formasyon başarısı say, +1. Kullanıcı yarın karar verecek; kod değişmedi.
- 11 Aralık 19:45 s155: İKİ YÖNLÜ YEDEK BİRLEŞTİRME (kullanıcı: 'tablet ↔ telefon, tersi de olacak; aynı sonuç iki kez sayılmasın, üzerine yazılmasın'; tablet ana kaynak — sürekli tarıyor). Her puan değişikliği artık kimlikli OLAY (r.olaylar): otomatik sonuç S|sym|ar|t0, tespit T|…, ⭐ puan P|…, eski 5-mum skoru K|…, elle +1/−1 E|zaman. ↶ geri alınan olay r.iptal'e. 📂 Yedekten yükle: aynı isimli formasyonda görsel/kanal değişmez, yalnız yerelde olmayan olaylar uygulanır; karşı cihazda iptal edilenler burada da geri alınır; aynı yedeği tekrar yüklemek bir şey değiştirmez. Durum satırı: '🔄 N formasyonda M yeni puan kaydı birleştirildi'. s155 ÖNCESİ puanlar (olaysız sayaçlar) birleşmez → tek seferlik: iki cihazın yedeği Claude'a gönderilecek, karşılaştırılıp birleşik yedek hazırlanacak (adım 1). Test (iki ayrı tarayıcı): ortak sonuç çift sayılmadı, yeni sonuç geldi, tekrar yükleme etkisiz, ↶ iptali karşıya geçti, hata yok.
- 11 Aralık 20:15 s156: Takip kartlarında 'saat canlı • giriş → şimdi (%) • 🎯 hedef (kalan %)' satırı 📈 Grafik düğmesinin YANINA alındı ve büyük punto (17 px, kalın) (kullanıcı). Grafik kutusu bu satırın altında açılır. Eşleşme/Devam/Sonuç hepsinde. Yalnız görünüm.
- 11 Aralık 20:25 s157: 📈 Grafik düğmesinin sağında iki büyük kutucuk (kullanıcı: 'az daha büyük; grafik açılınca kayboluyor; sağda Başlangıç / rakam, Hedef / rakam'): 'Başlangıç' (mavi etiket, 21 px beyaz rakam) ve '🎯 Hedef' (sarı etiket, 21 px sarı rakam). Ayrıntı (saat canlı → şimdi % • kalan %) altta küçük satır. Grafik açık/kapalı her durumda görünür. Eşleşme/Devam/Sonuç. Test: iki durumda da görünüyor, hata yok.
- 11 Aralık 22:20 s158: TARİH + SÜRE (kullanıcı: 'bölümlere tarih; sıralama yukarıdan aşağı; biten formasyon kaç saat/dk'da bitti'). Eşleşme/Devam: en yeni üstte; kartta saat, bugün değilse tarihiyle ('10 Ara 19:57'). Sonuç: GÜN GÜN bölümler, en yeni gün üstte (bugün açık, eskiler kapalı — başlığa dokun aç/kapa); gün başlığı '📅 Bugün, 11 Aralık • N sonuç • ✅a ❌b • başarı % • ort. hedef süresi'; gün içinde en yeni bitiş üstte. Kartta '⏱ X sa Y dk'da bitti (ilk eşleşme → bitiş)' (ilk eşleşme = takibe giriş anı x.zaman; bitiş = x.bitisT, yoksa son kontrol). 'Son 15' sınırı kalktı (kayıtlı son 200 takip). Test: iki gün, süreler, aç/kapa doğru, hata yok.
- 11 Aralık 22:30 s159: Eşleşme/Devam kartlarında büyük tarih satırı (kullanıcı: 'Devam'daki tarih Sonuç gibi görünür değil'): '📅 Eşleşme: Bugün/Dün/11 Aralık 21:45 • ⏱ Takipte: 2 sa 15 dk' (1 günü geçince '1 gün 3 sa'). Sonuç kartında '⏱ Bitiş süresi: …'. Ayrıntı satırındaki 'şimdi' → 'HH:MM kontrolünde' (o fiyat son kontrolün fiyatı; canlı fiyat üstteki satırda).
- 12 Aralık 00:35 s160: Tablet yavaşladı (kullanıcı: tur 11 → 15 dk). (1) Polis ışığı rozeti artık yalnız OPAKLIK animasyonu (::before kırmızı katman aç/kapa, ekran kartında; s153'teki renk+gölge animasyonu her karede yeniden boyama yapıyordu ve tarama ile aynı iş parçacığını yoruyordu). Görünüm aynı (kırmızı/mavi, 1,2 sn). (2) AI kutusunda tur ölçümü: 'Son tam tur … X dk sürdü (N coin, coin başı Y sn)'; tur ≥14 dk ise sarı uyarı (şarj, Düşük Güç Modu, sekmeler, Safari'yi yeniden aç). Diğer olası yavaşlık sebepleri: gece yoğun saatte Binance yanıtı, ısınma, uzun süre açık Safari.
- 12 Aralık 03:15 s161: 1. EŞLEŞME NORMAL, SIKI MOD DEVAM'DA (kullanıcı: 'ilk formasyon bulma yolumuz aynı kalmalıydı; tarama formasyonları bulsun; eleme Devam modunda sıkı olacak; sonuç biten formasyonlarda'). Geçmiş: s73'ten (8 Ara) beri bütün Veri taramaları sıkıydı; s126'da '1. eşleşme şimdiki gibi' denince sıkı kalmıştı. Şimdi: coinOku(sym,fut,siki). Kademe/Futures/tablo/ek tarama/AI = NORMAL (kanal payı %20, kanal içi %80, son bölüm %85, oran ≥%75; dizilim, son 2 mum yönü, s114 kırılım YOK). Eşleşme'deki aday her yeni tam mumda kendi aralığında (ARALIK geçici x.ar) SIKI yeniden taranır; Devam'a geçmek için sıkı taramanın aynı yönde formasyonu en az bir kez doğrulaması şart (x.sikiOk). Ters formasyon → elenir; 2 sıkı tarama + 4 tam mum sonra hâlâ doğrulanmadıysa ya da 8 tam mumda doğrulama yoksa → 🚫 devam etmedi. Kartta '🔒 Sıkı mod: doğrulandı (formasyon) / doğrulama bekleniyor (N tarama)'. ⓘ 'tarama kuralları' metni güncellendi. Not: 🚫 devam etmedi hâlâ −1 (s148); 1. eşleşme gevşediği için −1'ler artabilir — kullanıcıya soruldu.
- 12 Aralık 04:15 s162: 🚫 Formasyon devam etmedi (sıkı modda elenen) artık PUAN ALMAZ (kullanıcı: 'kütüphane büyüdükçe eşleşme artar = bulma oranı yükselir; sıkı mod eler; sıkı mod eleme yapınca puan neden değişsin'). s148'deki −1 kaldırıldı. Puan yalnız Devam'daki sonuçtan: 🎯 +1, ❌ bozuldu −1. 1. Eşleşme kodu s72 (sıkı öncesi) ile birebir aynı doğrulandı (git diff); eşleşme artışının sebebi kütüphanenin 4–5 kayıttan 35'e büyümesi. Kullanıcı kararı: 1. Eşleşme böyle kalsın (dizilim eklenmesin).
- 12 Aralık 04:30 s163: Devam kontrolünde İLERLEME (kullanıcı: 'kontrol ediliyor, neyi kontrol ediyor, neden bitmiyor'): düğmede '⏳ Eşleşme 23/89 (sıkı tarama) • COIN' sonra '⏳ Devam 3/11 • COIN'. Uzun sürmesinin sebebi: Eşleşme'deki her aday her yeni mumda sıkı modda yeniden okunuyor (89 aday × okuma + veri çekme ≈ telefonda 3–5 dk, tablette daha uzun). Kullanıcıya bilgi verildi.
- 12 Aralık 04:55 s164: BOZULMA KANAL EŞİĞİ (kullanıcı: 'kanal eşiği; fiyat düz gidiyorsa hafta/ay sonu gibi piyasa etkisi; önemli olan giriş fiyatının formasyondaki yeri ve kanalın içi; fiyat girişten ve kanaldan çok yukarıda/aşağıda olacak ki bozulsun'). Tetik: 1000000MOG SH·Ayı dikdörtgeni 10 sa yatay, fiyat girişin %0,2 üstünde + 2 yeşil mum → bozuldu −1. Yeni: ❌ bozuldu = son 2 tam mum ters VE son tam mum kapanışı GİRİŞTEKİ kanalın (%20 paylı; Devam'a geçişte x.girisKanal = o anki x.kanalSon) ters tarafının dışında (SH: üst sınırın üstü, LO: alt sınırın altı). Kanal yoksa (eski kayıt): girişin %2 tersi. Kanal içindeki yatay gidiş bozulma sayılmaz. Devam kartında '🛑 bozulma X (kanal üstü/altı)'. Test: yatay (kanal içi) → zayıf kaldı; kanal dışına iki yeşil kapanış → bozuldu. Açık soru: hedefe üst sınır (ör. 15 dk'da %10) — MOG'da hedef −%18, SQD'de −%37.
- 12 Aralık 05:00 KARAR (kullanıcı): hedefe üst sınır ŞİMDİLİK YOK — 'en fazla bekler; kartta tarih/takip süresi var, dikkat edilir, en sona düşer; sonucu görelim'. Uç hedefli (MOG −%18, SQD −%37) formasyonlar izlenecek; gerekirse sonra konuşulacak.
- 12 Aralık 05:45 s165: DÜZELTME — AVAAI (LO·Boğa flaması) kârdayken (+%2,75) '❌ bozuldu −1' aldı. Sebep: s164 öncesi Devam'a geçen kayıtlarda girisKanal yoktu, kanal bilgisi Eşleşme anından (saatler önce, daha yüksek seviye) kalmıştı; giriş fiyatı bu kanalın altındaydı → fiyat 'kanal dışı' sayıldı. Düzeltme: bozulma sınırı = kanal sınırı ile girişin %2 tersinden HANGİSİ DAHA UZAKSA (kullanıcı: 'girişten VE kanaldan çok aşağıda/yukarıda'). Bir kerelik onarım: 12 Ara 04:50 sonrası 'bozuldu' olanlar Devam'a geri açıldı, −1'leri geri alındı (window.__formasyonSonucGeriAl, iptal listesine yazmaz), sonraki kontrol yeni kuralla karar verir. Gün başlığı: '✅ hedef ❌ bozuldu • başarı % (yalnız bu ikisi) • 🚫 N sıkı modda elendi' (önceden 🚫'ler ❌'e sayılıp 'başarı %2' gösteriyordu).
- 12 Aralık 06:00 s166: EŞLEŞME İÇİNDE BEKLEME ALANI (kullanıcı: 'sıkı moda geçişte bekleme alanı'). Eşleşme iki gruba ayrıldı: '🔒 Sıkı onaylı • teyit bekleniyor (N)' üstte (altın başlık; sıkı mod şekli onayladı, kanal kırılımı/teyit gelince Devam'a geçer) ve '⏳ Sıkı doğrulama bekleniyor (M)' altta (onaylanmazsa elenir, puan almaz). Eşleşme düğmesinde '80 (🔒5)'. Ayrı dördüncü düğme açılmadı (sade kalsın). Açıklama metni güncellendi.
- 12 Aralık 06:10 s167: (1) KAYIT SINIRI DÜZELTMESİ: takipKaydet 'son 200 kayıt' tutuyordu; AI non-stop çok aday üretince Devam'daki eski kayıtlar silinebilirdi. Artık Eşleşme + Devam hepsi saklanır; Sonuç'tan son 300 🎯/❌ ve son 150 🚫. (2) Sonuç günlerinde 🚫 sıkı modda elenenler ayrı, kapalı alt başlık ('🚫 Sıkı modda elenenler (N) • puan almaz', dokun aç/kapa); asıl 🎯/❌ sonuçlar üstte; gün başlığındaki 'N sonuç' yalnız 🎯/❌. Kullanıcı sorusu: 'AI non-stop tarayınca Eşleşme sürekli yığılır mı' → hayır: her aday en fazla 8 tam mumda (15 dk'da 2 sa) Devam'a geçer, elenir ya da silinir; aynı coin+formasyon 6 mum içinde tekrar eklenmez → Eşleşme kabaca sabit bir seviyede kalır.
- 12 Aralık 06:20 s168: GEÇMİŞE DÖNÜK KARAR (kullanıcı: BARD SH·İkili tepe — 'bitmemiş formasyon Sonuç'ta görünüyor'; 04:31'de eski kuralla, fiyat girişin %0,9 tersindeyken 2 yeşil mumla bozuldu −1). Devam kontrolü artık girişten sonraki mumları sırayla gezer: 🎯 hedefe ilk değdiği mum ile ilk BOZULMA mumu (2 ardışık ters tam mum + kapanış bozulma sınırının dışında; sınır = girişteki kanal ile girişin %2 tersinden uzak olanı) karşılaştırılır, hangisi önceyse o; ikisi de yoksa Devam'da kalır. bitisT = o mumun kapanışı. Bir kerelik onarım: 11 Ara 04:45'ten (otomatik puan başlangıcı) beri eski kuralla 'bozuldu' olanlar Devam'a geri açıldı, −1'leri geri alındı; sonraki kontrol yeni kuralla karar verir. Test: BARD benzeri → Devam'da (zayıf) kaldı; gerçekten kanal üstüne kapanan → yine bozuldu −1; hedefe değen → hedef +1; puanlar doğru.
- 12 Aralık 06:25 s169: Biten kartlarda yanıltıcı satır düzeltildi (kullanıcı: 'formasyon bittiyse neden devam ediyor yazıyor'): '🧪 Formasyon devam ediyor (…): 18:00 mumu' → biten kayıtta '🧪 Devam'a geçmişti (…)', sürende '🧪 Devam'a geçti (…)'; saat tarihli.
- 12 Aralık 06:30 s170: EŞLEŞME ÜÇ BAŞLIK (kullanıcı: 'yeni bulunanlar, sıkı moda gönderilecekler ve sıkı moddakiler ayrı başlık altında'): 🔒 Sıkı onaylı • teyit bekleniyor (x.sikiOk) • 🔍 Sıkı taramada • onay bekleniyor (r2N≥1, onay yok) • 🆕 Yeni bulunanlar • sıkı tarama sırası (r2N=0). Eşleşme düğmesi '44 (🔒2 🆕10)'; kontrol düğmesi '🔁 Kontrol et (Eşleşme 44 + Devam 13)' (önceden yalnız toplam 57 yazıyordu).
- 12 Aralık 06:40 s171: Eşleşme'nin altında İKİ AÇILIR BÖLÜM (kullanıcı: 'başlık altında olsun, Eşleşme'nin altında 2 bölüm; ileride puanı yüksek formasyonlar çoğalınca kullanıcı aradığı formasyonu kolay bulsun'): '🆕 Yeni bulunanlar (N) ▾' (varsayılan kapalı) ve '🔒 Sıkı mod (M) ▴' (varsayılan açık; içinde '✅ Onaylı • teyit bekleniyor' sonra '🔍 Taramada • onay bekleniyor'). Başlığa dokun = aç/kapa. Her bölümün içi KÜTÜPHANE SIRASINA göre (en yüksek puanlı formasyon üstte; eşitse en yeni üstte).
- 12 Aralık 07:20 s172: AI TARAMA MODU (kullanıcı: 'AI bir bölümde kapanıp diğerinde çalışsın; tam bir tur taradıktan sonra yeni tarama yapmadan Eşleşme/Devam'ı takip etsin — bekçi'). AI kutusunda üç düğme (bu cihaza özel, localStorage otoTaramaMod): '🔭 Sürekli tarama' (eskisi gibi) • '1️⃣ 1 tur sonra dur' (bu tur bitince kendiliğinden Sadece takip'e geçer) • '👁 Sadece takip' (bekçi: yeni coin taranmaz; her yeni mumda kapanış +1 dk'da yalnız Eşleşme sıkı kontrolü + Devam hedef/bozulma kontrolü). Bekçide durum satırı '👁 Bekçi • sıradaki Eşleşme + Devam kontrolü: HH:MM'. Test: bekçide hiç mum/tarama isteği gitmedi, hata yok.
- 12 Aralık 07:25 s173: '🔭 Sürekli tarama' düğmesi kaldırıldı (kullanıcı: 'kafa karıştırıyor, AI modu zaten o'). Yalnız '1️⃣ 1 tur sonra dur' ve '👁 Sadece takip' kaldı; seçili olana tekrar dokununca normal AI moduna (sürekli tarama) döner.
- 12 Aralık 07:30 s174: AI kapalıyken '1️⃣ 1 tur sonra dur' ya da '👁 Sadece takip' seçilirse AI modu kendiliğinden BAŞLAR (kullanıcı: 'Sadece takip'e basınca Kontrol et kendiliğinden çalışmalı'; AI kapalıydı, Başlat'a basılmamıştı). Başlayınca ilk Eşleşme + Devam kontrolü hemen yapılır, sonra her yeni mumda.
- 12 Aralık 14:15 s175: 'Sadece takip' seçiliyken AI kapalı kutusunda düğme '▶️ Takibi başlat' ve açıklama: 'yeni tarama yapılmaz; yalnız Eşleşme ve Devam her yeni mumda sürekli kontrol edilir' (kullanıcı: 'Başlat'a basarsam yeni tarama yapar, yeni formasyon bulur; sadece seçili olanları sürekli taramak istiyorum'). Davranış değişmedi; s172'den beri bekçide tarama yok (test: hiç mum isteği gitmedi).
- 12 Aralık 14:20 s176: TEK DOKUNUŞ (kullanıcı: 'hem Takibi başlat'a hem Sadece takip'e mi basacağız?'). AI kapalıyken '👁 Sadece takip' (ya da '1️⃣ 1 tur sonra dur') = o modu seç + AI'ı başlat; önceden zaten seçiliyse dokununca normal moda dönüyordu (hata). AI açıkken seçili moda tekrar dokunmak normal AI'a döner. '▶️ Takibi başlat' da aynı işi yapar.
- 12 Aralık 14:30 s177 (kullanıcı): üç görev net: '▶️ Başlat' (AI modu, eski yazı) = non-stop tarama + Eşleşme/Devam/Sonuç; '👁 Sadece takip' = yeni coin taranmaz, Eşleşme/Devam/Sonuç durmadan her yeni mumda kontrol; '1️⃣ 1 tur sonra dur' = bütün listeler bir kez taranır, tur bitince AI TAMAMEN DURUR (önceden Sadece takip'e geçiyordu) ve mod normale döner. s175'teki 'Takibi başlat' yazısı geri alındı. Test: 1 tur sonunda AI KAPALI'ya geçti, tur kaydı yazıldı, hata yok.
- 12 Aralık 15:30 s178: HATA — '▶️ Başlat'a basınca tarama yapmıyordu: 'Sadece takip' modu cihazda kayıtlı kalmıştı, Başlat o modla (bekçi) açılıyordu. Artık ▶️ Başlat her zaman NORMAL AI'ı (tarama + Eşleşme/Devam/Sonuç) başlatır; 'Sadece takip' ve '1 tur' yalnız kendi düğmeleriyle başlar. Not: sayfa yenilenince AI açıksa (otoMod=1) kayıtlı modla devam eder.
- 12 Aralık 16:05 s179: Takip kartlarının 📈 Grafik kutusuna BTC eklendi (kullanıcı: 'grafik açılınca BTC ne yönde gösteriyordu, kaldırılmış; sadece yeni değişiklik, silme yok'). Hiçbir şey silinmemişti: BTC (s107/s124) yalnız tarama kartındaki kütüphane karşılaştırma kutusundaydı, orada duruyor. Şimdi Eşleşme/Devam/Sonuç Grafik kutusunda canlı grafiğin altında '₿ BTC (aynı aralık, aynı zaman)' + 'BTC son 2 mum 🟢🔴 … LO/SH ile aynı yön / ters • coine özgü • benzerlik %' + BTC grafiği; yalnız kapanmış mumlar; her yeni mumda yenilenir. KURAL (kullanıcı): sadece yeni değişiklik yapılacak, mevcut özellikler SİLİNMEYECEK.
- 13 Aralık 20:10 İNCELEME (kullanıcı: "bu görüşmeyi yanlış pencerede açıp ilerledik, incele, hataları bulur musun"): s141–s179 farkı okundu. Bulunanlar: (1) ÖNEMLİ — Devam kontrolü 'startTime=giriş, limit=200' ile soldan 200 mum alıyordu; 200 mumdan uzun takipte (15 dk 50 sa, 5 dk ~17 sa, 1 dk 3 sa 20 dk) en yeni mumlar gelmiyor, fiyat/hedef/bozulma donuyordu. (2) ORTA — '1 tur sonra dur' AI çalışırken seçilirse tur ortadan başlıyor (oto.ptr sıfırlanmıyor) → yarım tur + yanlış süre. (3) KÜÇÜK — s165/s168 onarımında geri alınan −1'ler iptal listesine yazılmadı; onarım öncesi alınmış eski yedek yüklenirse geri gelebilir. (4) BİLGİ — 4 haneli perde şifresi özeti kodda; 10.000 deneme ile anında çözülür (zaten 'gerçek güvenlik değil').
- 13 Aralık 20:15 s180: DEVAM KONTROLÜ SAĞDAN (kullanıcı: "sağ taraftan itibaren mumları kontrol etmeli; en önemli bilgi eksikliği bu"). devamMumlar(x): önce EN YENİ mumlar (açık mum dahil) çekilir, sonra girişe varana kadar geriye doğru 1000'erli parçalarla (en çok 12) tamamlanır; aradaki mum atlanmaz; dönen dizi eskiden yeniye, girişteki mumdan başlar. Eşleşme (aday) ve Devam kontrolü bunu kullanır. Karar kuralları aynı. Test (sahte Binance): giriş 300 mum önce → 1 istek (limit 304), son 20 mumdaki yükseliş görüldü → 🎯; giriş 1500 mum önce → 2 istek (1000 + 504 endTime), 🎯, anlık = en yeni fiyat; hata yok.
- 13 Aralık 20:20 s181: '1️⃣ 1 tur sonra dur' TAM TUR (kullanıcı: 'tam tur atmıyor'). Sebep: AI çalışırken seçilince tur listelerin ortasından (oto.ptr) başlıyor, sona gelince 'bitti' deyip duruyordu; ayrıca bu mumla taranmış listeleri atlayıp yeni mum bekliyor / ek tarama yapıyordu. Artık 1 tur seçilince sıra BAŞA (Futures yükselenler) döner, süre sıfırdan ölçülür, turda her liste taranır (bu mumla taranmış olsa da), ek tarama yapılmaz; seçildiği anda taranan liste tura sayılmaz. Test: 4/9'dayken seçildi → tur kaydı 9/9 liste, sonra AI KAPALI; hata yok.
- 13 Aralık 20:25 UÇTAN UCA TEST (kullanıcı: "2 gün veri kesik kesik geldi; AI tam tur mu, Eşleşme → sıkı mod → Devam → sağdan takip → Sonuç çalışıyor mu"): sahte Binance + saat ileri sarma (15'er dk, 11 mum). AI tam tur ✅, Eşleşme ✅, her mumda sıkı tarama ✅, Devam sağdan takip ✅, Sonuç +1 ✅ — AMA sıkı moddan Devam'a geçiş ❌: s161'den beri sıkı tarama her yeni mumda SON pencereye bakıyordu; formasyon kırılıp devam ettikçe pencere kayıyor, şekil şemadan uzaklaşıyor → ideal formasyon bile 4 mum sonra 'sıkı modda doğrulanmadı' ile eleniyor, Devam'a neredeyse hiçbir şey ulaşmıyordu (iki günlük kesik verinin sebebi).
- 13 Aralık 20:35 s182: SIKI MOD EŞLEŞME ANINDAKİ PENCEREDE, BİR KEZ (kullanıcı: "daha önce 2 gün direkt sıkı modda formasyon aradık ve sıkı mod çalıştı"). coinOku(sym,fut,siki,sonT): sonT verilirse yalnız o mum dahil öncesi okunur. Aday için sıkı tarama bir kez, ilk eşleşmenin son tam mumuna kadar olan pencerede (x.ilkT0) yapılır = eski direkt sıkı arama. Onaylarsa (x.sikiOk) devam kararı kanal/teyit kurallarında (s130); onaylamazsa hemen 🚫 'sıkı modda doğrulanmadı (eşleşme anındaki formasyon)', puan yok. Sıkı eşikler DEĞİŞMEDİ. Test: sıkıyı geçen pencere → +1 mumda 🔒 onay, +2'de Devam (teyit kapanışı), 8 mum sağdan takip, +10'da 🎯 → Sonuç, kütüphane +1; sıkıyı geçmeyen pencere → ilk kontrolde 🚫; hata yok.
- 13 Aralık 20:45 s183: TAKİP DÖRT BAŞLIK (kullanıcı: 'Devam başlığı 2 iş birden yapıyor, ayırmamız lazım; 4 başlık'). Düğmeler: 🔭 Eşleşme (taramada bulunanlar, sıkı kontrol bekliyor — !sikiOk) • 🔒 Sıkı (sıkı onaylı, devamı kanal/teyit bekleniyor — sikiOk) • 🧪 Devam (hedef/bozulma takibi) • 📒 Sonuç. Bölüm başlıkları '1. Eşleşme / 2. Sıkı mod / 3. Devam / 4. Sonuç'; Eşleşme ve Sıkı listeleri kütüphane sırasına göre. Kontrol düğmesi 'Kontrol et (Eşleşme a + Sıkı b + Devam c)'. Eski Eşleşme alt açılır bölümleri (s171) yerini bu iki başlığa bıraktı. Kurallar değişmedi. Test: dört düğme doğru bölümü açtı, hata yok.
- 13 Aralık 20:55 s184: ELENENLER KAYDI (kullanıcı: 'sonuca gitmeyip elenenler ileride ayrı başlıklarda daha güçlü kütüphane için; kayıt sitenin el altında olsun, yeterli miktarda; şimdilik 4 başlık; öncelik non-stop AI'). Sıkı modda elenen (🚫 siki), kanal dışına çıkıp silinen (📐 kanal), ters formasyon (⇄ ters), süre dolan (⏳ sure) her aday localStorage 'copKayit'e küçük kayıt (coin, sym, futures, aralık, eşleşme t0, formasyon, yön, fiyat, tür, sebep, zaman); en çok 1000, eskiler düşer; mum saklanmaz. Sonuç bölümünün altında açılır '🗑 Elenenler kaydı (N) • 🚫 • 📐 • ⇄ • ⏳': formasyona göre dağılım (ilk 20) + son 30. Kurallar değişmedi, AI'ı yavaşlatmaz (yalnız ekleme anında yazar). Test: sıkı elenen kayda düştü, özet doğru, hata yok.

## 13Ara-s185 — Sıkı kontrol 2 tam mum sonra
- Sorun: Eşleşmede bulunan coin, sıkı moda gelmeden (2 mum oluşmadan) hemen eleniyordu.
- Çözüm: Eşleşmeden sonra 2 tam mum oluşana kadar coin Eşleşme'de bekler ("🔒 Sıkı kontrol için X/2 tam mum bekleniyor").
- 2 mum dolunca sıkı mod (eşik değişmedi) 3 pencereyi sırayla okur: eşleşme mumu, +1, +2. Biri aynı yönde onaylarsa Sıkı/Devam'a geçer; hiçbiri onaylamazsa 🚫 elendi2 + Elenenler kaydı ("eşleşme + 2 mum").
- Test (sahte zaman e2e): hizalama B → +1 bekliyor, +2 sıkı onay → Devam (teyit) → +10 🎯 hedef, skor +1. Hizalama A → +1 bekliyor, +2 sıkı doğrulamadı → elendi2, çöpe kaydı. Konsol hatası yok.

## 13Ara-s186 — Hedef etiketi (B): iğne mi kapanış mı
- Yalnız ETİKET; karar ve puan değişmedi.
- 🎯 hedefe ulaşan kayıtta: ✅ "Hedef kapanışla geçti" ya da 📍 "Hedefe iğneyle değdi (kapanış geçmedi)". Açık mumda değdiyse ⏳ bekler, mum kapanınca sonraki kontrolde kesinleşir.
- ⚡ Hedefe kadar fitil bozulma sınırını deldiyse en derin % (girişe göre) kaydedilir (x.igneBoz) → ileride "iğne bozulma oranı" kararı için veri.
- Sonuç başlığında özet: 🎯 ✅ kapanışla N • 📍 iğneyle N • ⚡ önce fitille sınırı delen N.
- Açık konu: iğnelerin formasyonu bozma oranı (kullanıcı: "karar vermek zor") — veri birikince karar.
- Test: e2e hedef açık mumda → "bekle", 2 mum sonra "kapanis"; özet doğru; konsol hatası yok.

## 13Ara-s187 — Grafik düğmesi yanında yön + piyasa etiketi
- Takip kartlarında 📈 Grafik düğmesinin yanında: ▲ LONG (yeşil) / ▼ SHORT (kırmızı) • FUTURES / SPOT.
- Coin adının yanındaki sarı "F" = Futures (değişmedi). Yalnız görsel; karar değişmedi.

## 13Ara-s188 — FUTURES GAIN / FUTURES LOST (s187 etiketinin yerine)
- Kullanıcı: "Sadece Future'de olanlar belirtilsin, futures Gain / futures lost olarak". Spot kartlarda etiket yok.
- Futures kartta Grafik yanında: FUTURES GAIN (yeşil) = fiyat girişe göre formasyon yönünde lehte; FUTURES LOST (kırmızı) = aleyhte.
  🎯 hedef = GAIN, ❌ bozuldu = LOST, 🚫 elendi2 = etiket yok. Canlı fiyat açıkken anlık güncellenir. Yalnız görsel.
- Test: SHORT futures, fiyat düştü → FUTURES GAIN; spot → etiket yok; konsol hatası yok.

## 13Ara-s189 — FUTURES GAINERS / FUTURES LOSERS (s188 GAIN/LOST yanlış anlaşılmıştı)
- Kullanıcı kastı: coinin geldiği Futures listesi. Takip kaydına liste alanı eklendi: FG = Futures yükselenler, FL = Futures düşenler,
  S0..S7 = spot kademe/tablo, EK = ek tarama.
- Grafik yanında: FUTURES GAINERS (yeşil) / FUTURES LOSERS (kırmızı). Spot'tan gelenlerde etiket yok (kullanıcı: "karıştırmayalım").
  s189 öncesi futures kayıtlarında liste bilinmez → gri "FUTURES". s188'in canlı GAIN/LOST etiketi kaldırıldı. Yalnız görsel.
- Bilgi: AI turu spot kademeleri (1–5), kullanıcı tabloları, Futures yükselenler/düşenler ve ek taramayı (spot 101–200) tarıyor.

## 13Ara-s190 — Rozet Grafik düğmesiyle yan yana
- FUTURES / GAINERS (LOSERS) iki satırlı dar rozet → telefonda Grafik düğmesinin yanına sığıyor (390 px ekranda denendi).

## 13Ara-s191 — Eski futures kartlarına GAINERS/LOSERS
- s189 öncesi kayıtlarda liste yoktu (gri "FUTURES"). listeTamamla(): eşleşmeden 24 sa önceki 15 dk mumun açılışı ile eşleşme anındaki
  giriş fiyatı karşılaştırılır (Binance 24 sa değişimi ile aynı tanım): + → FG, − → FL. Bir kez, sayfa açılışında ve devam kontrolünde.
  Veri gelmezse listeYok → gri "FUTURES" kalır. Yalnız etiket.

## 14Ara-s192 — Dokununca büyüt: kesik çizgili hâl / kütüphane formasyonu
- Takip kartında 📚 kütüphane önizlemesine (kesik çizgi = girişten sonraki yol) dokununca o çizgili hâl tam ekran açılır; dokununca kapanır.
  Çizgi henüz yoksa asıl görsel açılır (önceki davranış).
- Üstteki formasyon adına (📚 bağlantı) dokununca kütüphanedeki formasyon büyük görünümde (Orijinal / Sığdır) açılır. Kütüphanede
  bulunamazsa eskisi gibi listeye gider. Taramadaki "📚 Kütüphanede göster" düğmesi değişmedi. Yalnız gösterim.

## 14Ara — SMC fikri (BEKLEMEDE, kod değişmedi)
- Kullanıcı ile konuşuldu: SMC'yi eşleşme → sıkı arasında filtre olarak kullanma fikri.
- 15 dk SMC (120 mum ≈ 30 saat) tek başına net yön vermiyor. Örnek: FIGHT (Futures) site LO buldu; SMC yapı 3×BOS ↑ (LO'yu destekliyor)
  ama fiyat Premium + tepede $ süpürme (SH kurulumu) → karışık.
- Karar: ŞİMDİLİK BEKLE. Birkaç gün sonra formasyonlar net sonuç vermezse SMC'ye bakılacak.
- O zaman önerilecek yol: 15 dk formasyona aynı coinin 4 saatlik (uzun vade) SMC yönünü ETİKET olarak ekle (uyumlu / çelişkili / ters);
  filtre yapmadan önce Sonuç'ta başarı karşılaştırması. Filtre yapılırsa ters olanlar gölge (puansız) takiple izlenmeli.

## 14Ara — Devam süre sınırı: KARAR = YOK (kalsın)
- Örnek: ALT (LO · Düşen takoz) 107 mum Devam'da, fiyat +%0,27; hedef/bozulma ~%4 uzakta.
- Kullanıcı: süre sınırı konmasın; uzun süren takip "piyasa çok durgun" bilgisini veriyor (BTC ile de görülüyor), pekiştirici bilgi.
- İleride gerekirse: sonuç kartına "kaç mumda sonuçlandı" bilgisi eklenip geç gelen +1/−1'ler ayrı değerlendirilebilir (öneri, yapılmadı).

## 14Ara-s193 — Kayıt alanı dolunca sessiz kayıp + işlem görmeyen coin (FTM)
- Belirti (kullanıcı): yenileyince son taramanın eşleşmeleri kayboluyor (55 → 2), Sonuç 214 → 210, dünden kalan 2 eşleşme (FTM) duruyor.
- Sebep 1: localStorage (Safari ~5 MB; çoğu kütüphane görselleri) dolunca takipKaydet try/catch ile SESSİZCE başarısız → yenilemede son
  başarılı (eski) kayda dönülüyordu. Düzeltme: kayıt başarısızsa sırayla elenen kaydı 200'e, Sonuç 🚫 40'a, 🎯/❌ 150'ye indirilip yeniden
  yazılır; yine olmazsa Takip'te kırmızı "KAYIT YAPILAMIYOR" uyarısı. saveReferences (kütüphane/puan) hatası da işaretlenir.
  Takip üstünde "💾 Kayıt alanı: N KB (kütüphane • takip • elenen)" satırı. COP_MAX 1000 → 400.
- Sebep 2: FTM Ocak 2025'te Binance'ten kalktı (→ Sonic S); klines eski veriyi veriyor, eski mumlarda formasyon "bulunuyordu".
  Düzeltme: canlı okumada son tam mum 3 aralıktan eskiyse okunmaz ("işlem görmüyor"); Eşleşme'de 12 aralık boyunca yeni mum yoksa
  elenir (puan yok, Elenenler'e "⏳ süre"). Ağ hatasında (veri hiç gelmez) eleme YOK.
- Test: FTM okunmadı + eski FTM adayı elendi, yeni aday kaldı; kota dolu senaryoda azaltma ile kayıt başarılı (🚫 40, 🎯 200, aday korundu);
  hiç yer yoksa uyarı çıktı; e2e akışı (sıkı onay → Devam) bozulmadı; konsol hatası yok.

## 14Ara-s194 — 📉 İzleme (aşama 1: kayıt + kütüphanede liste + yedek)
- Kullanıcı: elenen/bozulan formasyonların nerede, hangi yönde kırıldığı kütüphanede formasyonun altında tutulsun; ~100 denemede doğru yön.
- Veri IndexedDB "okuyucuIzleme"/"iz" (büyük alan; localStorage'ı doldurmaz). Kayıt: id = sym|ar|ilkT0|tur; tur: hedef, bozuldu, kanal,
  ters, fiyatTers, siki, sure. p = girişten olay mumuna kapanışlar (% giriş, + = formasyon yönü, en çok 80 nokta), bi = olay mumu sırası,
  mx/mn = en iyi/en kötü fitil %, hd = hedef %, bz = bozulma sınırı %, gir = esl (eşleşme fiyatı) | devam (Devam giriş fiyatı).
- Kütüphane kartında "📉 İzleme (N)" → tür sayıları, bozulma ortanca mumu, ilk 3 mumda bozulan oranı (10'dan az örnekte uyarı), son 15 kayıt.
- 💾 Yedek al → "izler" alanı; 📂 Yedekten yükle → id ile birleştirilir (aynı iz iki kez sayılmaz). Okuma/puan değişmedi.
- Test: e2e hedef → iz (devam, 9 mum, en iyi %12,71, hedef %12,13); sıkı elenen → iz (siki); kart butonu/detay doğru; yedek al → sil → yükle ile 1 iz geri geldi.
- Aşama 2 (yapılacak): izleri büyük görünümde formasyonun üstüne çiz (yeşil hedef, kırmızı bozulma, bozulma noktası işareti).

## 14Ara-s195 — 100 izleme uyarısı
- Kullanıcı: "100 izleme olunca bilgi alalım, uyarı versin; bazı formasyonlar daha erken dolacak".
- Kütüphane düğmesi "📉 İzleme (N/100)"; 100'de altın renk "✅ incelemeye hazır". Takip üstünde altın şerit: "📉 100 izlemeye ulaşan
  formasyon: … — incelemeye hazır"; yoksa küçük satır "en çok iz: <formasyon> — N/100". Tüm tür izler sayılır. (Alert/popup yok: AI'yi durdurmasın.)

## 14Ara-s196 — Yeni akış: Eşleşme → Sıkı Adım 1 → Adım 2 → Devam (≈30 dk) + izleme çizimi
- Kullanıcı: "Eşleşmede yeni bulunanlarla bekleyenler sıkışıyor"; Eşleşme bulduğunu hemen Sıkı Adım 1'e göndersin.
- Adım 1 (1. tam mum): kanal varsa kanalın ters tarafında kapanış = elenir; kanal yoksa ters renk + girişin ters tarafında kapanış = elenir. Geçerse Adım 2.
- Adım 2 (2. tam mum): sıkı kontrol (s185, eşikler aynı). Geçerse doğrudan Devam (giriş = o anki canlı fiyat, t0 = son tam mum); geçemezse elenir.
- Erken hedef: Adım 1/2'de hedef tutarsa doğrudan Sonuç, +1, "erken hedef (sıkı öncesi)" (x.erkenHedef).
- KALDIRILDI: eski 3-mum kanal silme, teyit/8 mum bekleme (ADAY_MAX), r2N≥2 kuralı. Devam kuralları aynı.
- Başlıklar: 🔭 Eşleşme = son 1 saatte bulunanlar + şu an nerede (bilgi listesi); 🔒 Sıkı = Adım 1 + Adım 2 alt başlıkları.
- İzleme: elenen kaydın izi eleme anında yazılır, eleme + 8 mum sonra TEK istekle yol tamamlanır (izTakipTamamla, en çok 25/kontrol);
  bi = eleme mumu, sonrası "sonra". Kütüphane İzleme'de SVG çizim: yeşil hedef, kırmızı bozulan/elenen, gri sıkı elenen, ● olay, sonrası kesik.
- Test: B senaryosu +2 Adım 2 onay → Devam → +10 hedef (+1); A senaryosu +2 sıkı eleme → 8 mum sonra iz 10 mum (eleme sonrası %13 hedef yönünde gitmiş!);
  erken hedef senaryosu +1'de hedef → Sonuç +1; çizim ekran görüntüsü kontrol edildi; konsol hatası yok.

## 14Ara-s197 — Ekran kapalıyken geçen zaman (gecikmeli kontrol)
- Kullanıcı: "AI'yi telefonda açtım, ekranı kapatmak zorunda kaldım; açınca geçen zamandaki kontroller yapılacak mı?"
- Ekran kapalıyken Safari sayfayı durdurur; açılınca kontrol geçmişe dönük çalışır (tüm mumlar girişten okunur). İki düzeltme:
  1) Erken hedef yalnız Adım 2 mumuna kadar aranır (sonrası Devam kurallarıyla).
  2) Adım 2 geçişi gecikmeliyse (Adım 2 mumu 2 aralıktan eski) giriş = Adım 2 mumunun kapanışı, t0 = o mum → aradaki mumlar
     Devam'da geçmişe dönük değerlendirilir (eskiden giriş = açılış anındaki canlı fiyattı → aradaki hareket kayboluyordu). Kartta not yazılır.
- Test: +1'den +7'ye atlama → giriş 0,2505 (Adım 2 kapanışı, canlı 0,232 değil), Devam +10'da hedef (zamanında çalışmayla aynı sonuç).
- Ekran kapalıyken yeni TARAMA yapılamaz (o arada oluşan yeni formasyonlar kaçar); takip/kontroller kaybolmaz.

## 14Ara-s198 — "1 tur" bitince AI durmaz → Sadece takip (telefon için)
- Kullanıcı: telefonda tam tur yapıp bulduklarını takip etsin; ne kadar engel çıksa da bulunanlar ziyan olmasın.
- s177'nin yerine: 1 tur bitince taramaMod = "kapali" (👁 Sadece takip / bekçi), AI AÇIK kalır; her mumda yalnız Sıkı + Devam kontrolü.
  Düğme adı "1️⃣ 1 tur → sonra takip". Durdurmak için ⏹ Durdur. Ekran kapalı kalırsa açılınca s197 ile geçmişe dönük devam.
- Test: 1 tur seçildi → 9 liste tarandı, tur kaydı yazıldı, AI AÇIK + Sadece takip + sıradaki bekçi kontrolü planlandı; hata yok.

## 14Ara-s199 — Yarım kalan tur kaldığı listeden sürer
- Kullanıcı: tarama yarım kalsa bile açılınca kaldığı yerden devam etsin; yeniden "1 tur"a basılınca yeni tur başlasın, bulunanlar takipte kalsın.
- localStorage "otoIlerleme" {ptr, dongu, z}: her liste bitince yazılır; sayfa yeniden yüklense de tur o listeden sürer (6 saatten eskiyse yok sayılır).
  Tur bitince silinir. "1 tur"a basmak ptr=0 (yeni tur). Takip kayıtları her durumda korunur.
- Test: 5 liste bitmişken sayfa yenilendi → 6/9'dan devam, tur bitince Sadece takip; hata yok.

## 15Ara-s200 — Kütüphane görselleri büyük alana (IndexedDB)
- Sebep: kayıt alanı 5,5 MB (kütüphane 4,27 MB) → s193 koruması sürekli eski Sonuç kartlarını siliyordu. Kullanıcı yedek aldı, onay verdi.
- IndexedDB "okuyucuKutuphane"/"resim" {k: rk|alan, src}. Görsel alanlar: src, hazir.orijinal, hazir.temizOrj (data:, >1500 karakter).
  localStorage "chartReferences" = HAFİF kütüphane (görseller "idb:<rk>|<alan>"). Bellekteki references TAM (açılışta kutBaslat doldurur).
- Taşıma bir kez: büyük alana yaz → geri oku, boyları doğrula → hafifi yaz (yer açar) → "kutIDB"=1. Bayrak yazılamazsa "idb:" görülünce taşınmış sayılır.
- saveReferences: taşındıysa yeni/değişen görseller önce büyük alana, sonra hafif kayıt; açılış bitmeden kayıt istenirse sonra yapılır.
  imageToCanvas "idb:" görürse açılışı bekler. 💾 Yedek al açılışı bekler → yedekte görseller TAM.
- Test: 994 KB → 3 KB; yeniden açılışta 18/18 görsel geri geldi, 18 önizleme çizildi; puan kaydı ve yeni formasyon kaydı çalıştı;
  yedekte görseller tam (idb: yok); alan doluyken taşıma çalıştı; e2e (sıkı onay → Devam) bozulmadı; konsol hatası yok.
- Not: her cihaz (telefon / tablet) ilk açılışta kendi taşımasını yapar.

## 15Ara-s201 — AI kapalıyken açılışta takip kontrolü
- Kullanıcı: "AI kapalı; site açıldığı gibi takiptekileri kontrol ediyor mu?" — Önceden hayır (yalnız AI döngüsü / Kontrol et düğmesi).
- Artık AI KAPALIYKEN sayfa açılınca (5 sn sonra) ve öne gelince Sıkı + Devam bir kez kontrol edilir; yeni tarama yok; aynı 15 dk aralığında bir kez.
- Test: AI kapatıldı, 2 mum ileri, sayfa açıldı → aday kendiliğinden Adım 2 → Devam; hata yok.
- Not: s200 sonrası kütüphane IndexedDB'den doldurulmuş hâlde tarama/sıkı (e2e) doğrulandı.

## 15Ara — PLAN NOTU (kullanıcı, ileriye dönük; kod değişmedi)
- Formasyonlar ve kütüphane HAZIR olunca, takibin 2. adımında (Sıkı Adım 2) CANLI eşleştirme yapılacak
  (mum kapanışını beklemeden anlık fiyatla kontrol).
- ÖNKOŞUL: önce kütüphanenin hazır olması (📉 İzleme verileriyle formasyonların doğrulanması / düzeltilmesi). O zamana kadar
  kontroller tam (kapanmış) mumlarla yapılmaya devam eder; iğneler mumun en yüksek/en düşük değeriyle zaten yakalanıyor.

## 15Ara-s202 — Tablet yavaşlığı (coin başı 19 sn) için hız düzeltmeleri
- Sebep adayları (s194–s196 sonrası): her yeni 📉 izde tüm kütüphane yeniden çiziliyordu (40+ eleme = 40+ tam çizim); Takip kapalıyken
  bile yüzlerce kart her kontrolde yeniden çiziliyordu; Adım 2 sıkı kontrolü aynı coin için 3 ayrı mum isteği yapıyordu.
- Düzeltme (okuma/karar DEĞİŞMEDİ): kütüphane çizimi izlerde en çok 8 sn'de bir toplu; Takip bölümleri kapalıyken kartlar çizilmez
  (yalnız sayılar); sıkı pencere okuması aynı coinin mumlarını 60 sn önbellekten alır (3 pencere = 1 istek). Canlı tarama hep taze.
- Test: e2e (Adım 2 onay → Devam → +10 hedef, izler) ve izleme çizimi çalıştı; hata yok.

## 15Ara — SÜRÜM NOTU (kullanıcı isteği): cihaz yenilenirse dönülecek düzen
- s202 (commit dd9afb9) YALNIZ yavaş tablet (Doogee Tab 20, Unisoc T310) için hız ayarıdır.
- s202'den ÖNCEKİ sürüm: **15Ara-s201** (commit 3e7b16e). Sürekli tarama için daha güçlü cihaza geçilirse bu düzene dönülecek:
  her izde kütüphane anında yeniden çizilir, Takip kapalıyken de kartlar çizilir, sıkı kontrol her pencereyi taze okur.
- Geri dönüş: s202'nin üç değişikliği geri alınır (git revert dd9afb9 ya da elle); s202 sonrası eklenen başka değişiklikler korunur.
- Not: s202 okuma/eşleştirme/kararları değiştirmez; dönüş yalnız görüntünün anlık güncellenmesi için.

## 15Ara-s203 — İzleme: HEDEFE GÖRE ölçek + hedef doğruluğu + hedef/bozulma sonrası 8 mum
- Kullanıcı: kesik çizgiler formasyondan sonra tam hangi noktayı işaret ediyor; sitenin bitiş fiyatı (hedef) ne kadar doğru — hedefi net elde edelim.
- Çizim artık hedefe göre ölçekli: 0 = giriş, 1 = sitenin hedefi, ½ ve 1½ çizgileri; ● olay, ○ fiyatın en uç noktası (fitil). Eski % çizimi düğmeyle açılır (silinmedi).
- "🎯 Hedef doğruluğu" özeti (hedefe ulaşan / bozulan / elenen ayrı): en uç nokta ortancası (hedefin kaç katı), en uca kaçıncı mumda,
  hedefin %50 / %100 / %150'sine ulaşan sayısı; %1 altı (kolay) hedef sayısı.
- Hedefe ulaşan ve bozulan kayıtlar da olaydan sonra 8 mum izlenir (izTakipTamamla; taban = Devam girişi). İz alanları: ti (en uç mum), mxO (olaya kadarki en uç), tam.
- Okuma/karar/puan DEĞİŞMEDİ. Test: e2e hedef izi 9 → 14 mum (hedefin ~1,7 katı aşım görüldü), elenen izi 2 → 10 mum; çizim/özet ekran görüntüsüyle kontrol; hata yok.

## 15Ara-s204 — Devam izleri formasyon resminin ÜSTÜNDE
- Kullanıcı: yalnız devam eden formasyonların izleri kesik çizgiyle formasyonun üstünde devam etsin; formasyona koyulan fiyatın gerçek
  noktası ve formasyonun gözle görülen hatası izlensin.
- Kütüphane resmi (temiz önizleme) sağa ~16 mum uzatılır. Resimdeki mumlar renkle okunur (izMumBul: kırmızı/yeşil; kanal çizgileri hariç),
  sitenin HEDEFİ aynı formülle (bitisHesap, window.__bitisHesap) resim pikseli üzerinde hesaplanıp "site hedefi" çizgisi olarak çizilir
  (okunamazsa boyun yarısı, "hedef yaklaşık"). Yalnız 🎯 hedef / ❌ bozuldu izleri: 0 = son mum kapanışı (giriş), 1 = site hedefi;
  Devam girişi olanlar 2 mum sağdan başlar; ● olay, ○ en uç nokta.
- Açma: kütüphane büyük görünümünde "📉 İzler" düğmesi ve İzleme bölümünde "🖼 Devam izlerini formasyonun üstünde göster". Yalnız gösterim.
- Test: klasik kütüphanede Ayı flaması / Boğa flaması / Kahve fincanı için sentetik izlerle çizim doğru; hata yok.

## 15Ara akşam — GÖZLEM NOTU (kullanıcı: "erken, bekleyelim, not edelim"; kod değişmedi)
- Gerçek izler formasyon resminin üstünde (s204) ilk kez incelendi. Piyasa günlerdir aşağı yönlü → yukarı yönlü dönemle karşılaştırılınca karar verilecek.
- SH · OBO: yeşiller site hedefine iniyor, birkaçı geçiyor → hedef isabetli/temkinli.
- SH · Ayı flaması: girişin hemen yanında dikey yeşil sütun = ilk 1–2 mumda "hedef" (çok küçük hedefler); normal yeşillerin çoğu hedefi geçiyor;
  bazı yeşiller hedeften sonra sert yukarı dönüyor; kırmızılar bozulmadan sonra yukarı devam (bozulma kararı doğru).
- LO · Düşen takoz: yeşiller site hedefine hiç yaklaşmadan girişin çevresinde → "hedef" çok küçük.
- Olası sebep: Devam girişi eşleşmeden 2 mum sonra; o arada fiyat hedefe yaklaştıysa Devam'da "kalan hedef" küçülüyor → kolay hedef / şişen başarı.
- Bekleyen öneriler (yukarı yönlü dönem verisiyle birlikte değerlendirilecek):
  1) izde ilk eşleşme fiyatı + Devam giriş fiyatı + hedef fiyatı ayrı kayıt; çizimde iz gerçek giriş noktasından başlasın;
  2) özet: "Devam girişinde hedefe kalan mesafe";
  3) görsel: taşan çizgileri kırp, "%1 altı hedefleri gizle";
  4) %1 altı / kalan mesafesi küçük hedefler puanlamada ayrı ("kolay hedef") — ölçümü etkiler, kullanıcı kararı.

## 15Ara-s205 — "1 tur" düğmesi rengi
- Kullanıcı: 1 tur çalışırken kırmızı (Başlat/Durdur gibi), durunca eski renk. Çalışırken #b91c1c; tur bitince mod Sadece takip olduğundan düğme eski (gri) renge döner.
- Açıklama yazısı düzeltildi: "tur bitince AI durur" → "tur bitince 👁 Sadece takip moduna geçilir" (s198 davranışı).

## 15Ara-s206 — Sonuç kartlarında büyük durum şeridi
- Kullanıcı: Sonuç gözle fark edilmiyor; boş alana belirgin "❌ elendi / hedef OK". Kartta başlangıç/hedef satırının altına büyük şerit:
  ✅ HEDEF OK (yeşil; erken, +1) • ❌ BOZULDU (kırmızı; −1) • ❌ ELENDİ • puan yok (koyu kırmızı; Adım 1 / Adım 2). Yalnız görsel.

## BİR SONRAKİ GÜNCELLEMEDE YAPILACAK (kullanıcı, 15Ara 22:29) — YAPILDI s207
- s206 Sonuç durum şeridi biraz küçültülsün: 📈 Grafik düğmesi ölçüsünde yeterli (şu an 20px, tam genişlik). Şimdi değil, sonraki güncellemeyle birlikte.

## 15Ara-s207 — Devam durumları tek ad: "Devam ediyor" + Sonuç şeridi küçüldü
- Kullanıcı: Devam'daki "⏸ Zayıf (formasyona ters)" de "Devam ediyor" görünsün; hepsi düzeltilsin. izleniyor / bekliyor / devam / zayif
  → "✅ Devam ediyor"; zayif'e küçük not "• şu an formasyona ters". Karar kuralları aynı (yalnız etiket). Açıklama satırı güncellendi.
- s206 şeridi küçültüldü (bekleyen not): Grafik düğmesi ölçüsünde, 16px, hap biçimli.

## 15Ara-s208 — Tam veri yedeği
- Kullanıcı: "yedek alınca telefondakiler, sitedekiler, kütüphane hepsi yedeklensin; veri kaybolmasın".
- 💾 Yedek al artık: kütüphane + izler + **takip kayıtları (Eşleşme/Sıkı/Devam/Sonuç)** + **Elenenler kaydı** + **tüm ayarlar** (bu cihazdaki tüm kayıtlar; tur ilerlemesi ve depolama işareti hariç). Yedek biçimi surum:2 (eski surum:1 yedekler aynen yüklenir).
- 📂 Yedekten yükle: takip birleştirilir (kimlik = coin|formasyon|aralık|ilk eşleşme zamanı; aynı kayıt iki kez yazılmaz; yerelde aktif, yedekte bitmiş kayıt → bitmiş hâli alınır). Yedek **24 saatten eskiyse** yarım takipler sürdürülmez, 🗑 Elenenler'e "📦 eski yedek" notuyla arşivlenir (yanlış sonuç hiç sonuçtan kötü). Ayarlar yalnız cihazda yoksa yazılır; AI aç/kapa aktarılmaz.
- Test (s208.py): yedek içeriği, yeni cihaza yükleme, ikinci yükleme tekrar yazmıyor, yenileme sonrası kalıcı, 3 gün eski yedek arşivliyor, aktif→hedef güncelleme, eski biçim yükleniyor.
- Sıradaki (s209): yedek alırken TÜM SİTE zip'i (yayında otomatik üretilecek) de insin.

## 15Ara-s209 — Tüm site zip yedeği
- Kullanıcı: "yedek alınca tüm site de — okuyucu, tarayıcı hepsi — son sürüm olarak ayrı yedeklensin; başka yere yükleyince site eksiksiz gelsin".
- 💾 Yedek al artık İKİ dosya verir: veri yedeği (JSON, s208) + `TumSite-<sürüm>-<tarih>.zip` (depodaki TÜM dosyalar: Okuyucu, index/İndex, perde.js, service-worker, hazır kütüphane resimleri, araçlar, NOTLAR, .github/workflows/static.yml).
- Yöntem: dosya listesi api.github.com (git/trees/main?recursive=1) ile canlı alınır; her dosya önce sitenin kendi adresinden, olmazsa raw.githubusercontent'tan çekilir; tarayıcıda sıkıştırmasız zip (UTF-8 adlar). Alınamayan dosya → zip içinde EKSIK.txt. Liste alınamazsa (ör. depo gizliye alınırsa) site zip'i atlanır, veri yedeği yine alınır.
- Neden yayın sırasında (workflow) üretilmedi: sitede iki dağıtım (static.yml + Pages otomatik derleme) aynı anda çalışıyor; hangisi son biterse o yayında kalıyor → zip bazen kaybolurdu.
- Git kancasıyla dosya listesi üretme denendi; otomatik güvenlik kontrolü engelledi, kullanılmadı.
- NOT (Cloudflare/gizli depo planı): depo gizliye alınırsa api.github.com listesi çalışmaz → o zaman sitede bir dosya listesi tutulmalı.
- Test (s209.py, yerel sunucu): 66 dosya, zip bütünlüğü sağlam, içerik depoyla birebir; eksik dosya → EKSIK.txt; liste alınamazsa yalnız veri yedeği. Okuma/tarama/puan DEĞİŞMEDİ.

## 16Ara-s210 — 📊 Genel karne (Sonuç başlığı altında)
- Kullanıcı: "Sıkı modu geçip Devam'a düşenler artık bilgi sayılmalı; hepsinin toplamı ve başarı oranı yüzde olarak (ör. toplam 500, Devam 200, hedef 100 %50, bozuldu 100 %50)".
- Taban = Sıkı'yı geçen = şu an Devam'da (bekliyor/izleniyor/devam/zayif) + 🎯 hedef + ❌ bozuldu. 🚫 sıkı modda elenenler ve Adım 1/2'deki adaylar tabana GİRMEZ.
- Başarı % = hedef ÷ (hedef+bozuldu); başarısız % = bozuldu ÷ (hedef+bozuldu). Devam'dakiler sonuçlanmadığı için orana girmez. ⚡ erken hedef (+1 puanlı) hedefe dahil, ayrıca yazılır.
- Sınır: Sonuç listesi son 300 🎯/❌ tutar; 300'e ulaşınca satırda "(son 300 sonuç)" yazar. Kalıcı puanlar kütüphanede.
- Test (s210.py): 3 devam + 4 hedef (1 erken) + 2 bozuldu + 5 elenen + 2 aday → "Sıkı'yı geçen 9 • Devam 3 • Sonuca giden 6 • ✅4 %67 • ❌2 %33". Okuma/tarama/puan DEĞİŞMEDİ.

## 16Ara-s211 — Genel karne kalıcı sayaçtan
- Kullanıcı: "Kayıttan silinse bile skoru etkilediği için yüzdelik dilimde kalması gerekiyor".
- 📊 Genel karnede hedef/bozuldu sayıları artık kütüphanedeki KALICI sonuç sayaçlarının toplamı (her formasyonun sonucSay'ı; window.__genelSonuc). Liste 300'de kırpılsa, 🗑 Takipten çık / 🧹 temizle yapılsa da düşmez; yedek birleştirmede çift sayılmaz; ↶ geri alınan sonuç düşer.
- Devam'daki sayı canlı listeden. ⚡ erken hedef kalıcı sayaçta ayrı tutulmadığı için yalnız "listede erken: N" notu.
- Not: kalıcı sayaç s149'dan beri tutuluyor → yeni akıştan (s196) önceki otomatik sonuçlar da toplamın içinde.
- Test (s211.py): 4 hedef + 2 bozuldu işlendi (tekrar çağrı çift saymadı) → %67/%33; Sonuç listesi silindikten sonra karne aynı kaldı. Okuma/tarama/puan DEĞİŞMEDİ.

## 16Ara-s212 — Genel karne HUNİ: yakalanan → sıkı → hedef
- Kullanıcı: "Yakaladığımız toplam sayıda başarımızın ne olduğu önemli".
- Karneye eklendi: 🔭 Yakalanan (kütüphanedeki kalıcı tespit toplamı; her eşleşme bir kez, s149'dan beri), 🚫 Sıkı'da elenen (= yakalanan − Sıkı'yı geçen − şu an Adım 1/2'de bekleyen) ve oranı, 🧪 Sıkı'yı geçen + "yakalanana oranı %", ✅ hedef satırına "yakalanana oranı %" (gerçek isabet). Başarı % (hedef ÷ sonuçlanan) aynen.
- Not: tespit ve sonuç sayaçları s149'dan beri; eski akış dönemindeki kayıtlar da içinde → "elenen" bir hesap (fark) olduğundan yaklaşık.
- Test (s212.py): 16 yakalanan (çift tespit çağrısı çift saymadı) → elenen 5 (%31), bekleyen 2, geçen 9 (%56), hedef 4 (%67 başarı, yakalanana %25); liste silinince aynı. Okuma/tarama/puan DEĞİŞMEDİ.

## 16Ara gözlem notu (05:40, izler formasyon üstünde) — BEKLİYOR
- QM (SH) temiz: yeşiller hedefe iniyor/geçiyor. OBO (SH) yoğun ama yön doğru.
- Düşen takoz (LO): yeşil (hedef) izlerin HİÇBİRİ site hedefine çıkmıyor, giriş çevresinde kalıyor → kayıt hedefleri çizilen hedeften çok küçük → "kolay hedef" en net kanıt.
- Ayı/Boğa flaması: küçük hedefli izler hedefe göre ölçeklenince resmi taşıyor (dikey çizgiler) → okunmuyor.
- Kullanıcı kararı: BEKLE (erken). Yükseliş piyasası verisiyle karşılaştırınca: <%1 hedefleri ayrı göster/gizle + taşan çizgileri kırp + kolay hedef puanlaması.

## 16Ara-s213 — 📉 100 iz şeridine "✓ İncelendi"
- Kullanıcı: "izler kalsın ama inceledikten sonra uyarı vermesine gerek yok; daha çok çizgi oluşsun, sonuç gözle belirgin olsun; ileride fiyatlama için gerekebilir".
- Şeritte ✓ İncelendi → o anki formasyonlar localStorage 'izIncelendi' listesine; şeritte bir daha çıkmaz. Yeni bir formasyon 100'e ulaşırsa yalnız o görünür. İzler SİLİNMEZ, birikmeye devam eder; kütüphane kartındaki 📉 İzleme (N) ve sarı etiket aynen. Liste yedeğe girer (s208).
- Test (s213.py): 2 formasyon şeritte → bas → kayboldu; yenileme sonrası kalıcı; yeni formasyon (QM) tek başına çıktı. Okuma/tarama/puan DEĞİŞMEDİ.

## 17Ara fikir notu — Hacim ve BTC yönü etiketi — BEKLİYOR
- Kaynak: kullanıcının gösterdiği sosyal medya "4 işlem kuralı" (15 dk kırılım, hacim ≥ 30 dk ortalamasının 2,5 katı, BTC işlem yönüne ters gitmesin, %1,5 stop, 20x). Değerlendirme: ① kırılım ve ④ stop/kaldıraç bizim için değil; ② HACİM ve ③ BTC YÖNÜ bilgi olarak değerli.
- Fikir (okumaya/puana dokunmadan, yalnız etiket): her eşleşmede kaydet → (a) eşleşme mumunun hacmi / önceki ~2 mumun (30 dk) ortalaması ≥ 2,5 mı; (b) BTC aynı aralıkta formasyon yönünde mi, tersinde mi. Sonra Genel karnede etikete göre başarı % karşılaştır (hacimli/hacimsiz, BTC aynı/ters).
- Kullanıcı kararı: SMC notu gibi BEKLE; yükseliş piyasası verisiyle birlikte değerlendir. Tablet yükü (ek BTC isteği) göz önünde tutulacak — BTC mumu her tur bir kez alınıp paylaşılabilir.

## 17Ara-s214 — Site zip'ine eski Okuyucu girmesi düzeltildi
- Kullanıcının iPhone'dan aldığı TumSite-16Ara-s213 zip'i incelendi: 66 dosya, zip sağlam AMA Okuyucu.html = 11Ara-s150 (eski), index.html de eski.
- Sebep: eski sürümlerden telefonda kayıtlı kalan service-worker (fotograf-eslestir-v2) — sayfa gezinmelerini önbelleğe yazıyor, diğer GET isteklerini ÖNBELLEKTEN (cache-first) veriyor; fetch(...,{cache:"no-store"}) bunu aşmıyor. Hiçbir sayfa artık SW'yi kaydetmiyor ama eski kayıt cihazda duruyor.
- Düzeltme: siteZip her dosyaya benzersiz ?yedek=<zaman> ekler → önbellekte eşi yok → dosya sunucudan taze gelir.
- Test (sw_test.py, yerel sunucu + SW + önbelleğe konmuş "ESKİ" kopya): düz fetch eski kopyayı verdi; zip'teki Okuyucu güncel s214 ve depodakiyle birebir, 66 dosya, eksik 0.
- s213 tarihli zip'ler GEÇERSİZ (Okuyucu eski) → s214 yayına girince yeni yedek alınmalı.

## 17Ara-s215 — Eski service-worker kaldırıldı
- Kullanıcı: "site yenilenince önce 152 sonra 214'e gidiyor, zararı var mı" → onayladı ("yap").
- Risk: açılışta bir an eski sayfa (s150/s152) çalışıyordu; eski kod verileri eski kurallarla yazabilirdi.
- Okuyucu.html <head> başında: navigator.serviceWorker kayıtları unregister + Cache Storage'daki fotograf-eslestir-* silinir. localStorage/IndexedDB'ye (kütüphane, takip, izler) DOKUNULMAZ.
- service-worker.js "kaldırma sürümü": fetch işleyicisi yok; activate'te önbellekleri silip kendini kaldırır (tarayıcı güncelleme kontrolünde alırsa).
- Test (s215.py, yerel sunucu): ÖNCE SW 1, önbellek v2, fetch "ESKI s152" → s215 yüklenince SW 0, önbellek boş, localStorage aynen; ikinci açılışta SW yok, fetch taze.
- Not: s214'teki ?yedek= düzeltmesi yerinde kalıyor (ek güvence).

## 17Ara-s216 — Yedek: iki ayrı kaydetme düğmesi
- Sorun (iPhone): Yedek al → dosyalar birkaç saniyede hazırlanınca Safari "dokunuş" iznini düşürüyor; paylaşım açılmıyor, otomatik iki indirme → ikincisi soru/kayıp. Kütüphane .json'ları hiç inmedi (İndirilenler'de yalnız zip'ler vardı).
- Çözüm: hazırlık bitince yedekDurum'da iki düğme: 1️⃣ 📚 Kütüphane yedeğini kaydet (.json), 2️⃣ 🗂 Site yedeğini kaydet (.zip). Her biri kendi dokunuşuyla: önce paylaşım (Dosyalar'a Kaydet / Gmail), olmazsa indirme. Altında her dosyanın sonucu (paylaşıldı/indirildi/iptal).
- Yedeğin içeriği DEĞİŞMEDİ (s208/s209).
- Test (s216.py, yerel sunucu, 07:33 yedeği yüklenmiş): hazır mesajı + iki düğme; tıklamadan iniş yok; düğmelerle JSON (40 formasyon, 462 takip, 2659 iz) ve ZIP (66 dosya, sağlam) indi.

## 17Ara-s217 — Sürüm etiketindeki eski sabit yazı
- Kullanıcı: "yenilemede hâlâ 151 görünüyor". Sebep: #surumEtiket'in HTML'de sabit metni "sürüm 11Ara-s151" idi; modül yüklenince HZ_SURUM yazılıyordu → açılışta bir an 151 görünüyordu. Eski KOD çalışmıyordu.
- DÜZELTME (kayıt için): s215 notundaki "açılışta eski sayfa çalışıyordu" teşhisi YANLIŞTI — görünen yalnız bu sabit yazıydı. Zip'e eski Okuyucu girmesi (s214) ise gerçek SW önbellek sorunuydu. s215 temizliği zararsız, yerinde kalıyor.
- Sabit yazı "sürüm …" yapıldı. Test: HTML'de "sürüm …", yüklenince "sürüm 17Ara-s217".

## 17Ara PLAN — Kaydırmalı tarama (sağdan sola) — YARIN BAŞLANACAK
- Kullanıcı gözlemi: tarama ekranındaki 80 mumluk şemalarda soldaki bölümde formasyonlar gözle seçiliyor; bitmiş, sonra yükselmiş/düşmüş ama site kaçırmış. Hem LO/SH hakkında fikir edinmek hem az kaçırılanları yakalamak istiyor.
- Kullanıcının yöntemi: okuyucu okur, site çizer; eşleştirme formasyonu çizilen 80 mum üzerinde SAĞDAN SOLA kaydırarak arar (önce son mum, sonra birer mum sola).
- Konumlar: 0 = şimdi bitti (bugünkü CANLI eşleşme, DEĞİŞMEZ) • 1–3 = "⏪ az kaçırıldı" (önce yalnız bilgi) • ≥4 = geçmişte kaldı → sağındaki mumlarla hedef/bozulma ANINDA ölçülür → 🧪 Geçmiş test karnesi.
- Kural: eşleştirme yalnız formasyonun bittiği ana kadarki mumlarla (geleceği görmeden); aynı formasyon yan yana konumlarda tek örnek sayılır (bulununca yakın konumlar atlanır). Geçmiş test canlı puan/Sonuç'a KARIŞMAZ (ayrı karne).
- Yol haritası (her adım ayrı sürüm + test): 1) kaydırmalı arama — bul ve göster, konumu görselde işaretle, puan yok; kullanıcının gözle yakaladıklarıyla karşılaştır 2) geçmiş ölçüm + 🧪 Geçmiş test karnesi 3) az kaçırılanlar (1–3) takibe alınsın mı — 2. adım verisiyle karar.
- Sınır: okuma, canlı eşleşme, Sıkı/Devam/Sonuç, puanlar DEĞİŞMEZ. Ağır iş (49 mumda 32, 21 mumda 60 konum) → önce telefonda / "1 tur"da; tablet şimdiki gibi.
- Bekleyen kütüphane işi: aynı/çift kayıtlar şimdilik BEKLİYOR (12-07 03:41=04:06, LO 04:07=04:08, SH 04:08=04:09 birebir aynı görsel; 12-17 06:49↔21:15 kısa, 06:59↔21:14 kısa, 03:15↔03:15 yeni aynı mumlar).

## 17Ara-s218 — Bozulma da iğneyle (hedefle simetrik)
- Kullanıcı (BLESS 30dk SH Ayı flaması: fiyat bozulma sınırının %10 üstünde ama "devam"): "Hedef için uyguladığımız iğneler hedef dışı için de kanal çizgisini geçince çalışmalı; canlı veriyi bu yüzden eklemiştik."
- Tespit: hedef (ve erken hedef) FİTİLLE (açık mum dahil) sayılıyordu; bozulma 2 ardışık ters TAM mum + kapanış sınır dışında istiyordu → kural başarı lehine kayıktı (Sonuç özeti: kapanışla 50 / iğneyle 81 hedef).
- Yeni: Devam'da bozulma = fitilin bozulma sınırını (s164/s165: girişteki kanal ile girişin %2 tersinden uzak olanı) geçtiği ilk mum (açık mum dahil). Hedef ile hangisi ÖNCE ise o. Aynı mumda ikisi → BOZULDU (bozAyni; kuşkulu başarı yazılmaz). Etiket: bozTip = igne / kapanis / bekle.
- Bitmiş kayıtlar değişmez; kural Devam'daki kayıtlara bundan sonra uygulanır. Sıkı Adım 1/2 kuralları DEĞİŞMEDİ.
- Beklenen etki: başarı % düşebilir — bu gerçek oran.
- Test (s218.py, 4 kayıt): fitil sınırı geçti → bozuldu (eski kuralda devam), fitil hedefe → hedef, aynı mum → bozuldu, hiçbiri → devam.

## 18Ara-s219 — Otomatik okumalar sıraya alındı (kırpma ekranı takılması)
- Kullanıcı: "Site sürekli 'Okunacak alanı seç' ekranını getiriyor, yenileyince geçiyor."
- Sebep: iki otomatik okuma AYNI ANDA çalışabiliyordu (liste taraması + Sıkı kontrolü / elle Kontrol et; ktTara taraniyor'u liste yüklendikten SONRA kuruyordu). Ortak işaretler (__kirpAtla, __veriSiki, __veriOku, __sonTarama, ARALIK) biri bitince kapanıyor/değişiyordu → diğer okumada kırpma ekranı açılıp dokunuş bekliyordu. Aynı çakışma sıkı/normal modu, sonucu ve mum aralığını karıştırabilirdi (yanlış sonuç riski).
- Düzeltme: coinOku artık KUYRUK — okumalar sırayla, biri bitmeden diğeri başlamaz (asıl gövde coinOkuIc). Otomatik okumada kırpma ekranı kuyruğun kendi işaretiyle (__otoOku) atlanır. Sıkı kontrolü genel ARALIK'ı değiştirmiyor; kaydın aralığı okumaya 5. değer olarak verilir, yalnız o okuma süresince kullanılır.
- Okuma kuralları/eşikler DEĞİŞMEDİ. Elle Fotoğraf Oku'da kırpma ekranı aynen çıkar.
- Test (s219.py): eski sürümde iki eşzamanlı okuma → kırpma ekranı açıldı, okuma takıldı; yeni sürümde ekran yok, iki sonuç tek tek okumayla birebir aynı; 30m verilen okuma 30m istedi. s218 devam testi yeniden geçti.

## 18Ara-s220 — Tur süresinden kapalı/arka plan süresi çıkarıldı
- Kullanıcının tespiti: "AI modunda tarama başlıyor, ben siteyi kapatıyorum; site duruyor. 120 dk sonra açınca kaldığı yerden devam ediyor ve 'tur muma sığmıyor' diyor." → DOĞRU: s199 tur ilerlemesiyle birlikte tur BAŞLANGIÇ saatini de saklıyordu; süre = şimdi − başlangıç → kapalı kalınan süre tura ekleniyordu (ekran: 120 dk, coin başı 72 sn). Tarama yavaş DEĞİLDİ. (16:47'deki 159 dk / 68 sn de aynı sebep.)
- Düzeltme: oto.dongu.durak = ara süresi. Açılışta (otoIlerleme'den devam) son kayıttan bu yana geçen süre + sayfa gizliyken (visibilitychange hidden→visible) geçen süre eklenir. Tur süresi/coin başı = (toplam − ara). Satırda "⏸ N dk ara verildi — süreye sayılmadı". Uyarı metni "tablet yavaş" → "cihaz yavaş".
- Tarama/okuma/takip DEĞİŞMEDİ (yalnız ölçüm ve gösterim).
- Test (s220.py): tur 120 dk önce başlamış, 105 dk kapalı → ara 105, süre 15 dk, coin başı 9 sn (eski hesap: 120 dk / 72 sn); +10 dk arka plan → ara 115.
- Ders: yavaşlık şikâyetinde önce ölçümün kendisi doğru mu bakılmalı.

## 18Ara-s221 — Açılışta: önce takip, sonra tarama; uzun arada tur baştan
- Kullanıcı: "Önce yakalanan Eşleşme, Sıkı ve Devam kontrol edilsin, sonuçlar düzenlensin, sonra taramaya geçilsin; sonuçlar ilk başta daha önemli." + 2. seçenek (kısa arada kaldığı yerden, uzun arada baştan).
- Sıra zaten doğruydu: AI döngüsü her yeni mumda (sayfa açılışı dahil, oto.devamMum=-1) ÖNCE devamKontrol (Eşleşme/Sıkı/Devam), SONRA liste taraması (s134). Değişmedi.
- Yeni: liste taraması ilerlemesi (s199) yalnız KISA aradan sonra (< 15 dk = KISA_ARA) sürer. Daha uzun ara (sayfa kapalı ya da arka planda) → tur BAŞTAN (oto.yeniTur / otoIlerleme silinir). Eski mumlarla yarım tur + yeni mumlarla yarım tur karışmaz.
- Eski davranış: s199'dan önce hep baştan; s199–s220 6 saate kadar hep kaldığı yerden.
- Test (s221.py): 5 dk ara → liste 3'ten devam; 105 dk ara → liste 0, kayıt silindi; 5 dk arka plan → devam; 20 dk arka plan → yeni tur işareti.

## 18Ara karar — Sonuç listesi 450 sınırı kalıyor
- Kullanıcı: "Sonuç dünden beri 450, değişmiyor" → sınır: s193'ten beri liste en çok 300 🎯/❌ + 150 🚫 tutar; dolunca en eski çıkar.
- (İlk anlayışım yanlıştı — düzeltme s222'de.)

## 18Ara-s222 — Sonuç 450'de toplu temizlik: son 24 saat kalır
- Kullanıcı: "Toplam 450'ye ulaşınca son günün kayıtları kalsın, diğerleri silinsin; izlerin kütüphanedeki formasyonda kalması yeterli."
- takipKaydet: bitmiş kayıt (🎯/❌ + 🚫) sayısı ≥ 450 olunca SON 24 SAATTEN eski bitmiş kayıtların hepsi bir seferde silinir; izi tamamlanmamış (izSon var, izTam yok) kayıt korunur. 300/150 sınırı yalnız tek günde 450'yi aşma ihtimali için güvenlik olarak duruyor. Aktif kayıtlar (Eşleşme/Sıkı/Devam) etkilenmez. Puan/karne (kalıcı sayaç) ve izler (IndexedDB) etkilenmez.
- Test (s222.py): 100 yeni + 358 eski + 2 izi yarım = 460 → kalan 102 (100 son 24 saat + 2 izi yarım), aktif 5 aynı; 300 bitmişte (450 altı) hiçbiri silinmedi.

## 18Ara-s223 — 5 dk'da 4 mum kaydırmalı Eşleşme (geç yakalama)
- Kullanıcı: "5 dk bölümde sağdan itibaren sadece 4 mum tarayalım (grafik hızlı oluşuyor; çok geride yakalanan işe yaramaz, formasyon bitmiş olur). Yalnız taramada. Yakalananlar kanalın içinden Sıkı moddan kontrole devam etsin, sonuçlara bakalım."
- Yalnız ARALIK=5m + Eşleşme (canlı tarama, normal mod) okumasında: en sağda (konum 0) eşleşme YOKSA scanFormation grafik 1..4 mum önce bitmiş gibi (detected sağdan k mum eksik) AYNI kanal20Kontrol ile arar; ilk tutan mumda durur. coinOku ilk (en yakın) k'deki en iyi formasyonu seçer: r.m = o ana kadarki mumlar, bas.t0 = formasyonun bittiği mum, başlangıç fiyatı canlı. takipEkle kayda kay=k yazar → normal Sıkı Adım 1/2 → Devam → Sonuç (puan normal). Kartta "⏪ k mum geç yakalandı".
- 15 dk ve diğer aralıklar, Sıkı/Devam okumaları DEĞİŞMEDİ. Aynı formasyon önce canlı yakalandıysa 6 mum kuralı ikinci kaydı engeller.
- Ölçüm (test, 38 formasyon): 15m coin başı ~1,0 sn (aynı); 5m ~1,7 sn. Rastgele veride 5m'de 12 coinden 6'sı geç yakalandı → Sıkı'ya daha çok aday girer (Sıkı eler).
- Öneri: telefonda 5 dk + Tarama boyu 10 (tur 5 dk'lık muma sığsın). İleride karnede ⏪ kayıtların başarısı ayrı karşılaştırılabilir (kay alanı).

## 19Ara-s224 — Sıkı pencere okuması her zaman 80 mum
- Kullanıcı (5 dk deneme, ekran görüntüleri): "Mum okuma neden 80 değil, 43–49 çıkıyor? 80 mum tarama olmalı."
- Neden: Sıkı Adım 2 okuması (sonT verilen pencere) s202'den beri coinin SON 81 mumunu (60 sn önbellek) alıp sonT sonrasını atıyordu. Kontrol gecikince (sayfa kapalı kaldı, çok aday sırada) pencerede 80 − (geçen mum) kadar mum kalıyordu (ör. 35 mum geç → 45 mum). Görsel daralıyor, uzun formasyonlar değerlendirilemiyordu. Canlı tarama ETKİLENMEMİŞTİ (hep 80).
- Düzeltme: sonT öncesinde 80 tam mum yoksa o pencere Binance'ten endTime ile ayrıca çekilir (mumlarSon, 60 sn önbellek). Canlı tarama, eşikler, kurallar aynı.
- Test: pencere 0/1/2/35 mum önce → hepsi 80 mum, görsel 1080 px; canlı taramada ek istek yok. Not: sıkı adımı başına en çok 3 ek Binance isteği.

## 19Ara-s225 — s223 kaydırması KAPATILDI + yanlış kayıtlar temizlendi
- Kullanıcı (telefon, 5 dk): "Site çıldırdı, hepsini uygun bulmuş" — 140 coinin 116'sında eşleşme, Eşleşme/Sıkı 142.
- Neden (benim hatam, s223): kaydırmalı aramada yalnız %20 kanal testinin skoru (k20.skor) eşiğe bakılıyordu; normal eşleşmedeki şekil puanı (finalScore) hiç yoktu. 4 mum × 38 formasyon → neredeyse her coin "uydu". Testte de 12'de 8 çıkmıştı; uyarı işaretiydi, fark etmedim.
- Yapılan: KAYDIR_MUM=0 (kod duruyor, şekil puanıyla yeniden yapılmadan açılmayacak). Açılışta bir kez: kay>0 olan takip kayıtları silinir; aynı kayıtların Elenenler, iz (📉) kayıtları silinir; kütüphanedeki tespit / sonuç / puan olayları geri alınır (iptal listesine yazılmaz). 15 dk ve kay'sız kayıtlar dokunulmaz.
- Test: kay kaydı → takip/cop/iz'den silindi, tespit 150→149, sonuç 5/5→4/4; kay'sız kayıt aynen kaldı; ikinci açılışta tekrar geri alma yok.

## 19Ara-s226 — Kuralsız QM'lere hedef
- Kullanıcı (SIREN kartı): "Burada hedef için fiyat girmemiş?" — 10 QM'nin (8 kısa/yeni çizim + 12-17 06:49, 06:59) hedef kuralı yoktu → yak=null → bu formasyonlar hiç "hedef" alamıyor, yalnız bozulma/süre ile bitiyordu.
- Kullanıcı seçimi: QM standardı %42 (BOS+OB, diğer QM'lerle aynı). " kısa"/" yeni" ekli ad önce eski adın kuralını alır (12-09 03:15 yeni → %47). Geçmiş ❌'ler KALSIN (kullanıcı). Yalnız yeni kayıtlar hedefli; mevcut açık kayıtlar hedefsiz devam eder.
- Test: 10 formasyonun hepsi artık kurallı; eski kurallar aynı.

## 19Ara PLAN — 🔢 Sayı kütüphanesi (resim yerine sayıyla eşleştirme) — ADIM 1 başladı
- Kullanıcı kararı: ayrı bir sayı kütüphanesi; eski görsel kütüphane/puan/karne DEĞİŞMEZ. Cihaz başına "Eşleştirme kaynağı: 🖼 Görsel / 🔢 Sayı". 🔢 kayıtlar etiketli, karne ayrı. Sıkı/Devam/Sonuç zinciri aynı. Görsel kontrol ekranda kalır (grafik sayılardan çizilir, formasyon bölümü işaretlenir). Adım adım; her adım onaylı.
- Adım 1 (taslak): yalnız 7 KRAL formasyon (SH OBO, SH Ayı flaması, LO Boğa flaması, LO Ters OBO, LO Düşen takoz, LO QM 12-07 04:05, SH QM 12-07 04:08) site okuyucusuyla (referenceSequence) mum dizisine çevrildi → araclar/sayi_kutuphane/sayi_kutuphane_kral.json (o/h/l/c, 0 = formasyonun en düşüğü, 100 = en yükseği). Kontrol görselleri kullanıcıya gönderildi; onay BEKLİYOR. Siteye henüz hiçbir şey eklenmedi.
- Sıradaki: Adım 2 sayı motoru (+ rastgele veride "her coin uyuyor" olmamalı testi), Adım 3 seçim düğmesi + 🔢 etiketi + ayrı karne.
- 19Ara 04:15 (kullanıcı: "en yüksek formasyonları da ekle, 20'ye tamamla"): 7 kral + puanı en yüksek 13 (17 Ara 07:55 yedeğine göre; puan, sonra tutan, sonra tespit): SH Ayı dikdörtgeni, LO QM 04:07, SH İkili tepe, LO QM 03:41, SH QM 04:11, LO İkili dip, SH Yükselen takoz, SH Alçalan üçgen, SH Simetrik üçgen, SH Ters kahve fincanı, LO Kahve fincanı, LO Yükselen üçgen, SH QM 04:10 → araclar/sayi_kutuphane/sayi_kutuphane_20.json (20 formasyon, 21–34 mum). 13 yeni kontrol görseli gönderildi; onay BEKLİYOR.

## 19Ara — 🔢 ADIM 2: sayı motoru hazır (siteye BAĞLANMADI; Okuyucu.html değişmedi, sürüm hâlâ s226)
- Dosyalar (araclar/sayi_kutuphane/): sayi_motor.js (motor), sayi_esik_20.json (formasyon başına eşik), test/kalibre.js (eşikleri üretir), test/test.js (motor testi), test/site_test.py (gerçek Okuyucu.html'in yerel kopyasında, gizli tarayıcıyla test), test/veri.js (rastgele coin + bozulmuş formasyon üreteci).
- Kural: yalnız sağ uç; formasyonun mum sayısı kadar mum, kaydırma yok. Pencere 0–100'e ölçeklenir. Puan = (konum + şekil + hareket)/3: konum = gövde ortaları farkı, şekil = korelasyon, hareket = 3 mumluk iniş/çıkışların korelasyonu. Son 3 mum yönü = sitedeki sonYon kuralı. Eksik/bozuk mum → "veri", eşiği olmayan formasyon → "esik yok" (eşleşmez).
- s223 dersi: TEK ORTAK EŞİK KULLANILMAZ. Deneme: ortak "korelasyon ≥ 0,75" rastgele coinlerin %67'sine uydu. Çözüm: eşik her formasyona ayrı, 200.000 rastgele grafikle bulunur (formasyon başına 10.000'de 5). Kütüphane değişince kalibre.js yeniden çalıştırılmalı.
- Sonuç: rastgele coinlerin ~%1'i uyar (5 tür rastgele veri, eşik bulmada kullanılmayan 100.000 grafik). Site içi test, aynı 100 rastgele coin: sayı motoru 2, bugünkü görsel Eşleşme (18 klasik formasyon, normal mod) 31 eşleşme. Kullanıcının kendi kütüphanesi (QM'ler) bu görsel ölçümde YOK.
- Yakalama (yapay bozulmuş formasyon): hafif bozulma %98, orta %93, sert %69; zaman kayması eklenince %80 / %67 / çok kayınca %36. En zayıf: LO QM 12-07 04:07 (hafifte %77; formasyonun son 3 mumu neredeyse düz, yön kuralına takılıyor).
- Zamanlama: formasyon 1 mum önce bittiyse ~%75 yakalanır, 2 mum önce bittiyse yakalanmaz → tur süresi bir mumdan kısa olmalı (motor coin başı ~1 ms, süre yalnız Binance isteği).
- Eşik tavizi (rastgele coin → orta bozulma + biraz zaman kayması yakalama): %2 → %73, %1 → %66 (seçilen), %0,4 → %55, %0,2 → %47.
- YAPILMADI: gerçek Binance verisiyle test (çalışma ortamından Binance'e erişim kapalı; bütün ölçümler yapay veriyle). Adım 3'te ilk turda 🔢 eşleşme oranına bakılmalı: 140 coinde bir turda ~1–2 rastgele eşleşme beklenir, belirgin fazlaysa durdur.
- Sıradaki: Adım 3 (seçim düğmesi, 🔢 etiketi, ayrı karne, grafikte bölüm işareti — motor bas/son/t0/t1 döndürüyor).

## 19Ara-s227 — 🔢 ADIM 3 (1. bölüm): "Eşleştirme kaynağı: 🖼 Görsel / 🔢 Sayı"
- Kullanıcı şartları: (1) 🔢 kayıtlar kütüphane sayaçlarına (tespit/puan/sonuç) ve izlere yazmasın; (2) 🔢 kayıtların Sıkı Adım 2 okuması sayı motoruyla yapılsın; varsayılan 🖼 kalsın.
- Seçim Tarayıcı'da, "Tarama boyu"nun üstünde; cihaza özel (localStorage eslKaynak; yedekten başka cihaza geçmez). AI açıkken değişirse o liste sayılmaz, tur yeni kaynakla baştan.
- 🔢 kayıt: src:"sayi" (sp = benzerlik, se = eşik). Aynı Sıkı Adım 1 → Adım 2 → Devam → Sonuç; hedef/bozulma kuralları aynı. Kartlarda 🔢 ve "kütüphane puanına yazılmaz"; kütüphane sırası/karnesi gösterilmez.
- Yazmadıkları: tespit, puan, +1/−1, 📉 izler. Ek karar (Claude): 🗑 Elenenler kaydına da yazmaz ve 📊 Genel karneye girmez (Devam/bekleyen sayıları karışırdı). Gün başlığında ayrı: "🔢 ✅ ❌ 🚫". Elenen 🔢 kartları Sonuç → 🚫'da görünür.
- Sıkı Adım 2: coinOku'ya kaynak parametresi (x.src) → aynı 3 pencere, sayı motoru, formasyonun SIKI eşiği (rastgelede 10.000'de 1; Eşleşme 5). Görseldeki "son 2 mum + kapanışla kırılım" 🔢'da YOK: 20 formasyonun 6'sının (2 kral QM dahil) kendi çizimi kırılım şartını geçmiyor, hiç Devam'a ulaşamazlardı. Yapay ölçüm: sıkı eşik rastgele eşleşmelerin ~%76'sını eler, bozulmuş gerçek formasyonların %78–100'ünü geçirir.
- Aynı coin+formasyon 🖼 ve 🔢 ile ayrı ayrı kaydedilebilir (birbirini engellemez). 🔢 formasyon cihazın kütüphanesinde yoksa da hedef hesaplanır.
- Motor + 20 formasyon + eşikler Okuyucu.html'e GÖMÜLÜ: değişiklik araclar/sayi_kutuphane'de yapılır, sonra node gom.js (kontrol: node gom.js --kontrol). Eşikler 1.000.000 rastgele grafikle yeniden bulundu.
- Test (test/zincir_test.py, sahte Binance + sahte saat): 🔢 40 formasyonlu coin → 40 eşleşme; yönünde giden 20 → 20 hedef; ters dönen 20 → 19 bozuldu, 1 hedef; sınırda benzeyen 10 → 9'u Adım 2'de, 1'i Adım 1'de elendi; kütüphane, izler, Elenenler öncesi/sonrası birebir aynı. 🖼: s226 ile aynı veride eşleşme, takip, puan, iz, Elenenler, ekran yazısı BİREBİR AYNI.
- YAPILMADI: gerçek Binance verisiyle test (ortamdan erişim yok). İlk 🔢 turunda 140 coinde ~1–2 rastgele eşleşme beklenir; belirgin fazlaysa 🖼'a dön.
- Sıradaki: 🔢 için ayrı karne; grafikte formasyon bölümünün işaretlenmesi.

## 19Ara-s228 — 🔢 son 2 mum kuralı (kullanıcının kuralı)
- Yalnız 🔢 Sayı kaynağı, Eşleşme ve Sıkı Adım 2: taranan grafiğin son 2 TAM mumu formasyonun son 2 mumuyla aynı yönde olmalı (LO 🟢🟢, SH 🔴🔴). s227'deki "son 3 mum net yönü" kalktı. Kırılım şartı yine yok. Açılışı = kapanışı olan mum yön saymaz (elenir).
- 20 formasyonun 20'si kendi çiziminde geçiyor (doğrulandı).
- EŞİKLER SABİT (s227 ile aynı dosya): yeni kuralla yeniden hesaplanırsa eşikler gevşer, kazanç geri verilir. kalibre.js bu yüzden eski net3 yönünü kendi içinde tutar.
- Ölçüm (rastgele, aynı veri): Eşleşme %0,97 → %0,50; Sıkı eşiği tek pencere %0,19 → %0,10. (Kullanıcının ikinci kontrolcüsü: %1,24 → %0,69; aynı yön, veri üreteci farklı.) 140 coinde ~0,7 rastgele eşleşme.
- Bedeli (yapay bozulmuş formasyon yakalama, s227 → s228): hafif %98 → %92; orta %93 → %76; sert %69 → %47; zaman kayması + hafif %80 → %74; + orta %67 → %53. Formasyon 1 mum önce bittiyse %76 → %38 → tur süresi daha da önemli.
- Test: test.js (2b eklendi) ve zincir_test.py sayi geçti (40 formasyonlu coinden 37'si bulundu; kütüphane/iz/Elenenler değişmedi); 🖼 yolu s227 ile birebir aynı. Gerçek Binance verisiyle test YAPILMADI.

## 19Ara-s229 — 🔢 Sayı kütüphanesi bölümü (yalnız görüntüleme)
- 📚 Kütüphane'nin altında ayrı kart: "🔢 Sayı kütüphanesi" (kapalı gelir). 20 formasyon: önce LO (9), sonra SH (11); ad, yön (▲/▼), mum sayısı, numaralı mumlar (numaralar iki sıra). Çizime dokun = büyür.
- Çizim doğrudan motorun karşılaştırdığı sayılardan (SAYI_KUT) → ekranda görülen = taramada kullanılan. Açılınca çizilir, kapanınca silinir.
- Silme/düzenleme/ekleme yok; hiçbir kayda yazmaz. Mevcut koddan yalnız sürüm satırı değişti, gerisi ekleme.
- Test: test/bolum_test.py (20 kart, ad/yön/mum sayısı/mum renkleri sayılarla aynı, depolama değişmedi, yatay taşma yok); 🔢 zincir testi yeniden geçti.

## 19Ara-s230 — Sensör altındaki yazı kutusu sabit (sayfa zıplamasın)
- Kullanıcı: "Sensör yazısının altındaki sürekli büyüyüp küçülen yazı görseli bozuyor, sayfa zıplıyor, kütüphaneye inemiyorum. Sabit kalsın, uzun yazılar kısalsın."
- Neden: AI kapalıyken de açılış kontrolü (s201) takipteki kayıtları okuyor; her okumada #hint yazısı 1–4 satır arasında değişip sayfayı kaydırıyordu.
- Yapılan (yalnız görünüm): #hint yüksekliği SABİT 2 satır (13 px yazı), uzun yazı "…" ile kesilir; #sensorStatus tek satır. "İlk iki sonuç çok yakın" yazısı kısaltıldı ("… A / B."). Okuma/eşleştirme mantığı DEĞİŞMEDİ.
- Test (390 px telefon görünümü): 6, 67 ve 360 karakterlik yazıda kutu hep 48 px, sensör satırı hep 24 px.
- Not: Bu sürüm ikinci sohbetten (kontrolcü) yapıldı; s229 ana sohbetindi.

## 19Ara-s231 — AI döngüsü seçili mum aralığıyla çalışır (5 dk'da 15 dk bekliyordu)
- Kullanıcı (telefon, 5 dk, 🔢 ilk tur ekranı): "yeni mumla devam: 07:16" — 5 dk'da 07:06 olmalıydı.
- Neden (eski eksik): AI döngüsünün periyodu OTO_P = 15 dk SABİTTİ (AI yalnız 15 dk varken yazılmış). 5 dk seçiliyken tarama ve Devam kontrolü 15 dk'da bir yapılıyordu → 5 dk denemeleri (s223–s228) aslında 3 mumda bir taranıyordu. Açılış kontrolü (s201) de 15 dk'ya göreydi.
- Yapılan: periyot her döngü adımında seçili aralıktan alınır (otoPGuncelle); açılış kontrolü de seçili aralığa göre. 15 dk'da davranış aynı (tablet etkilenmez). Kurallar, eşleştirme DEĞİŞMEDİ.
- Test (5 dk, 🔢, sahte Binance): saat 07:05'te bekleme "07:06" (önce 07:16 olurdu); hata yok.
- Not: kontrolcü sohbetten yapıldı.

## 19Ara-s232 — Canlı tetik: Devam'daki formasyon hedefe/bozulmaya değince HEMEN karar
- Kullanıcı (SH Ayı flaması kartı, 18:07): canlı fiyat 0,0006 hedefin (0,0006083) altına inmiş, kart hâlâ Devam → "Bu sonuç gösterdi ki canlı gösterge lazım."
- Neden: canlı akış (WebSocket, s108/s111) vardı ama yalnız Takip bölümü açıkken ve yalnız GÖSTERİYORDU ("karar vermez"). Karar mum kapanışı +1 dk'daki devamKontrol'ü bekliyordu (15 dk'da 16 dk'ya kadar gecikme).
- Yapılan: (1) Devam'daki kayıtların canlı akışı sayfa görünürken HER ZAMAN açık (aday'lar eskisi gibi yalnız bölüm açıkken). (2) canliTetik: canlı fiyat hedefe (🎯) ya da bozulma sınırına (🛑) değerse yalnız o kayıt için devamKontrol(sec) hemen çalışır (Sıkı/aday adımı atlanır). Karar kuralı AYNI (açık mumun iğnesi, s218) → sonuç mum kapanışındakiyle aynı, yalnız erken. Kayıt başına en çok dakikada bir.
- Test (sahte Binance + sahte WebSocket, Takip bölümü kapalı): açılış kontrolünde devam kaldı; canlı mesaj hedefin altını gösterince 1 sn içinde "hedef", bitiş mumu = açık mum. Hata yok.
- Not: kontrolcü sohbetten yapıldı. iPhone'da Safari arka plandayken akış durur; sayfa öne gelince yeniden bağlanır, kaçan dokunuşu mum kontrolü yakalar.

## 20Ara-s233 — "Coin başı" süre yalnız tarama süresinden (bekleme ayrı)
- Kullanıcı (telefon, 5 dk, 🔢; 19 Ara 20:55 → 20 Ara 05:12 ekranları): "coin başı saniye giderek artıyor" — 0,7 → 2,1–2,4 sn; yenileme ve 5G'de de aynı; her tur "tam 5 dk".
- Neden (ölçüm hatası, tarama yavaşlamadı): s231'den beri 5 dk'da tur her seferinde mum kapanışını aşıyor; döngü yeni mum için 1 dk veri bekliyor (hazir) + önce takip kontrolü yapıyor; bu bekleme duvar saatiyle tur süresine giriyor ve 140 coine bölünüyordu. (15 dk'da tur kapanışa denk gelmediği için görünmüyordu.)
- Yapılan: her liste taramasının süresi (ktTara) ayrıca toplanır (dongu.tara); coin başı = tarama süresi / coin. Aradaki bekleme "⏳ N dk yeni mum verisi + takip kontrolü beklendi — coin başına sayılmadı" diye ayrıca yazılır. Tur süresi (dk) aynı ölçülür. Tarama/eşleştirme DEĞİŞMEDİ.
- Test (5 dk, 🔢, sahte Binance): "60 coin, coin başı 0,5 sn"; hata yok. Not: kontrolcü sohbetten yapıldı.

## 20Ara-s234 — 🔢 okuma ekranda görünür (sayılardan grafik + karşılaştırılan bölüm + formasyon şekli)
- Kullanıcı: "Önceden tarama yapılırken grafikleri ekranda görüyorduk; şu an sayısal olduğu için görüntü yok. Sitenin sayısal olarak ne yaptığını görmemiz mümkün mü? Grafiklerin görselliği bize fayda sağlıyor — yakalayamadığını ve kaydırma gerektiğini bu şekilde gördük."
- Yapılan (YALNIZ GÖSTERİM): 🔢 her okumada (tarama ve Sıkı) okuma ekranına (kamera kutusu, #still) coinin 80 mumu Binance sayılarından çizilir; sağ uçta karşılaştırılan bölüm kesik çizgili kutu (uyduysa yeşil, uymadıysa mor); en yakın formasyonun şekli (sayı kütüphanesi, gövde ortaları) o bölümün kendi en düşük/en yükseğine ölçeklenip mor çizgiyle bindirilir (motorla aynı ölçek). Sensör satırı "🔢 COIN • 80 mum (Binance sayıları)"; sabit yazı kutusu (s230): "[✅] formasyon • benzerlik %X / eşik %Y • son 2 mum ✓/✗". En yakın = uyan varsa ilki, yoksa eşiğine en çok yaklaşan. Eşleştirme kararı DEĞİŞMEDİ. Sayfa arka plandayken çizilmez.
- Test (telefon boyutu, 5 dk, 🔢, sahte Binance; bir coine SH OBO yerleştirildi): o coin "✅ SH · OBO • benzerlik %100 / eşik %71 • son 2 mum ✓", yeşil kutu, şekil mumların üstünde; rastgele coin "SH · Simetrik üçgen • %55 / %67 • son 2 mum ✗", mor kutu, şekil belirgin farklı. Hata yok. Not: kontrolcü sohbetten yapıldı.

## 20Ara-s235 — 🔢 okuma ekranında formasyonun KANALLARI (kütüphaneden), "kanal içi %"
- Kullanıcı: "Kütüphaneye eklerken formasyonlara kanal uygulamıştık; tarama bu kanallar içinde arardı. Şu an sadece tek çizgi." + "Site kanalları zaten kendisi koyuyor, yeniden çizmeye gerek var mı?" → YOK.
- Tespit: 🔢 motor (s227) kanalları HİÇ kullanmıyor; yalnız gövde ortası benzerliği (konum/şekil/hareket). 🖼'daki kanal içi kuralı (kanal20Kontrol) 🔢'da yok.
- Yapılan (YALNIZ GÖSTERİM, karar değişmedi): window.__kanalBant(ad): formasyonun kanalları kütüphaneden (hazirOf — elle verilen kanal ya da sitenin otomatik kanalı; 🖼 ile aynı kaynak) → mum başına alt/üst sınır, 0–100 (sayı motoruyla aynı ölçek), önbellekli. Okuma ekranında mor tek çizgi yerine kanal bantları (kesik mor sınırlar + açık mor dolgu, her kanal bölümü ayrı); yazı kutusuna "kanal içi %X" (gövdesi bant içindeki mumların oranı, sağdan hizalı). İleride eklenen formasyonların kanalı da kendiliğinden gelir.
- Test (5 dk, 🔢, 17 Ara yedeği kütüphanesi, sahte Binance; bir coine SH OBO): "✅ SH · OBO • %100 / %71 • kanal içi %100 • son 2 ✓", iki kanal (yükselen + inen) mumları sarıyor; rastgele: "LO · İkili dip (W) • %66 / %77 • kanal içi %71 • son 2 ✗". Hata yok.
- SIRADAKİ (kullanıcı onayı bekliyor): kanal içi testini 🔢 motorun KARARINA eklemek (🖼 kuralının sayı karşılığı: içeride ≥ %80, son bölüm ≥ %85; Sıkı'da %15 pay / %90), rastgele veride yanlış eşleşme ölçülerek. Not: kontrolcü sohbetten yapıldı.

## 20Ara-s236 — 🔢 kararına KANAL İÇİ testi (kullanıcının kuralı)
- Kullanıcı: "Mumların en az %80'i kanal içinde (%20 sapma), son bölümde en az %85 (%15 sapma); Sıkı'da daha dar pay ve %90 (%10 sapma). Devam'da sapma kuralı değişmez; canlı takip LO/SH yönündeki sonuca göre bozuldu / hedef der."
- Yapılan: sayiOku async; şekil eşiği + son 2 mumu geçen her formasyon için kütüphane kanallarıyla (s235, __kanalBant) kanal içi ölçülür: gövdesi bant içindeki mum oranı ≥ %80 ve son bölüm (sonBolumBas, 🖼 ile aynı) ≥ %85. Sıkı'da bant her iki yandan (pay − %15) × kanal genişliği daralır, eşik %90 (🖼 kanal20Kontrol ile aynı). Kanalı okunamayan formasyon eşleşmez ("kanal yok"). Sıralama aynı. Devam/canlı tetik DEĞİŞMEDİ. Yazı kutusu: "benzerlik %X/Y ✓✗ • kanal içi %X/80 ✓✗ • son 2 ✓✗".
- Ölçüm (gerçek kütüphane, 17 Ara yedeği; 3000 rastgele grafik): rastgele eşleşme %0,97 → %0,77; Sıkı eşiği %0,13 → %0,07. Formasyon yakalama (bozulmuş yerleştirme): hafif %100 → %100, orta %91 → %91. 20 formasyonun 20'sinin kanalı okunuyor (mum sayıları birebir).
- Tur testi: SH OBO yerleştirilen coin "✅ … benzerlik %100/71 ✓ • kanal içi %100/80 ✓ • son 2 ✓"; rastgele "… %33/67 ✗ • kanal içi %52/80 ✗". Hata yok. Not: kontrolcü sohbetten yapıldı.

## 20Ara-s237 — 🔢 ekran çizimi 🖼 okuyucu görseliyle aynı mum kuralı (sakin mumlar kaybolmasın)
- Kullanıcı: "Grafik okumada kullanılan mum çizimi ile sayısal okuma neden aynı değil? Bazı grafikler mum atlanmış gibi eksik çiziliyor."
- Neden: s234'teki 🔢 ekran çiziminde sakin mumlar (açılış ≈ kapanış, fitil yok; az işlemli coinlerde sık) 1–2 px çizgi kalıp kayboluyordu. Sayılar EKSİK DEĞİL: motor 80 mumu tam alıyor (eksik mum olursa zaten karşılaştırmaz — veriTamam). 🖼'daki okuyucuGorseli (7Ara-s58) bunu "gövde ≥ 5 px, fitil gövdeden ≥ 4 px taşar" kuralıyla çözmüştü.
- Yapılan: 🔢 ekran çizimi aynı kural ve aynı renkler (rgb(38,166,154) / rgb(239,83,80)). Yalnız çizim; karar DEĞİŞMEDİ.
- Test: mumların yarısı tamamen hareketsiz (o=h=l=c) grafik → hepsi küçük artı olarak görünüyor, atlanan yok. Not: kontrolcü sohbetten yapıldı.

## 20Ara-s238 — 🔍 Tek coin incele (🔢 20 formasyon tek tek)
- Kullanıcı: "Taramayı yavaşlatalım; tek bir coin üzerinde tüm formasyonları nasıl eşleştirdiğine bakalım, sonra eksik nerede net buluruz." + "BTC'yi seçelim."
- Yapılan (YALNIZ GÖSTERİM): takip düğmelerinin altında açılır "🔍 Tek coin incele" (varsayılan BTC). İncele → seçili aralıkta coinin son 80 tam mumu (spot, yoksa futures); 20 formasyonun HER BİRİ sağ uç sabit, kendi mum sayısı kadar bölüme, kütüphane kanallarıyla kendi tuvalinde 2,5 sn arayla çizilir; ⏸/▶ durdur-devam; altta 20 satırlık liste (benzerlik %/eşik, kanal içi %/eşik, son bölüm, son 2 mum; uyanlar yeşil), satıra dokununca o formasyon. Karar kuralı sayiOku ile aynı (Eşleşme modu). __sayiCiz'e hedef tuval seçeneği; inceleme açıkken AI'ın kamera çizimi durur.
- Test (telefon boyutu, 5 dk, sahte BTC): 20 satır, adımlama, satır seçimi, ⏸; hata yok. Not: kontrolcü sohbetten yapıldı.

## 20Ara-s239 — 🔢 sıra: ÖNCE son 2 mum, sonra kanal; formasyon son 2 muma sabitlenir
- Kullanıcı (BTC inceleme ekranları): "Direkt kanala göre eşleştirmeye başlıyor. Önce sağ baştaki mum sıralaması konulacak, en önce sağ iki mum, daha sonra kanallara göre değerlendirme." Yerleşim sorusuna cevap: "Son 2 muma sabitle".
- Yapılan: (1) Sıra: son 2 mum tutmazsa formasyon "son 2 mum ✗ → değerlendirilmedi" (kanala bakılmaz, kanal çizilmez); tutarsa kanal, sonra şekil. Yazı sırası da öyle. (2) Yerleşim: formasyonun son 2 mumunun gövde ortası grafiğin son 2 mumunun gövde ortasına oturur; yükseklik = karşılaştırılan bölümün boyu; kanallar oradan sola uzar (__sayiYerlesim; motor ve çizim aynı). Önceden en düşük/en yüksek fitile sığdırılıyordu (tek uzun fitil ölçeği bozuyordu).
- Bulgu (kullanıcıya iletildi): 20 formasyonun 6'sında (QM'ler) kanal ELLE, 14 klasikte OTOMATİK — otomatik kanal her iniş-çıkışı ayrı kanal yapıyor (üçgen/dikdörtgen zikzak). Elle kanal önerisi BEKLİYOR.
- Ölçüm (3000 rastgele): yanlış eşleşme %0,73 → %0,43; Sıkı %0,07; yakalama hafif %100, orta %91 (aynı). Tur testi: SH OBO "✅ son 2 ✓ • kanal %100/80 ✓ • benzerlik %100/71 ✓". Not: kontrolcü sohbetten yapıldı.

## 20Ara-s240 — İncelemede kanal yerine formasyonun KENDİ MUMLARI (mum mum karşılaştırma)
- Kullanıcı: "Şu andaki incelemede kanal formasyonunu kaldırıp sadece mum formasyonlarını koyalım; inceleme o şekilde olsun, hata nerede bulalım."
- Yapılan (yalnız 🔍 Tek coin incele, tarama kuralı DEĞİŞMEDİ): formasyonun mumları (sayı kütüphanesi) grafiğin mumlarının üstüne yarı saydam (yükselen mavi, düşen mor) bindirilir; yerleşim motorla aynı (son 2 mumun gövde ortası sabit, yükseklik = bölüm boyu). Her mumun altında ✓ (renk aynı ve gövde ortası bölüm boyunun %15'i içinde), ↕ (renk aynı, yükseklik uzak), ✗ (renk ters). Satırda "mum uyumu X/N". Son 2 mumu tutmayan formasyonların mumları da gösterilir (hatayı görmek için).
- Test (SH OBO yerleştirilmiş coin): OBO 33/33 ✓, birebir üst üste; Simetrik üçgen 6/31, mumlar açıkça ayrık. Not: kontrolcü sohbetten yapıldı.

## 20Ara PLAN (YARIN, kullanıcı 07:18) — 🔢 taramayı incelemedeki gibi KANALSIZ yap
- Kullanıcı: "BTC için yaptığımız kanalsız değişikliği tüm taramalar için sayısal modda ayarlanmış istiyorum." (Geç oldu, yarına.)
- Kapsam: (1) 🔢 KARAR: kanal içi testi kararın dışına (s236/s239'daki kanal şartı kalkar). Sıra: önce son 2 mum (tutmazsa değerlendirilmez) → şekil benzerliği (son 2 muma sabit yerleşim). (2) 🔢 tarama ekranı (kamera kutusu): kanal bantları yerine formasyonun KENDİ MUMLARI üst üste + mum başına ✓/↕/✗ (s240 inceleme görünümü). Kanal kodu silinmez; 14 klasik formasyona elle kanal verildiğinde yeniden açılabilir.
- Dayanak: 20 formasyonun 14'ünde kanal OTOMATİK (zikzak), güvenilir değil. Ölçüm: kanalsız (son 2 + şekil) rastgele yanlış eşleşme ~%0,7 (kanallı %0,43), yakalama aynı (hafif %100, orta %91). Gerçek BTC 5 dk'da SH QM 04:08 ✅ (kanallı ve kanalsız ikisinde de).
- Yayından önce: rastgele veride ölçüm + tur testi + node --check. Sürüm s241.

## 20Ara-s241 — 🔢 KANALSIZ tarama (son 2 mum → şekil) + tarama ekranında formasyon mumları
- Kullanıcı: "BTC için yaptığımız kanalsız değişikliği tüm taramalar için sayısal modda istiyorum. Yarına kanalsız modda tarama yapacak hale gelsin; piyasa durgun, büyük formasyonlar için LO/SH likidite oluşmalı." + "Tablet kanalsız başlayacak."
- Yapılan: (1) 🔢 karar (tarama, Sıkı, inceleme): kanal şartı çıktı → önce son 2 mum (tutmazsa değerlendirilmez), sonra şekil benzerliği (formasyonun kendi eşiği; Sıkı'da yüksek eşik). Kanal kodu duruyor (window.__SY_KANAL_KARAR=true ile geri açılır). (2) Tarama ekranı (kamera kutusu) incelemedeki gibi: formasyonun kendi mumları üst üste + mum başına ✓/↕/✗; yazı: "[✅] formasyon • son 2 ✓ • benzerlik %X/Y ✓✗ • mum a/b".
- Ölçüm (3000 rastgele, gerçek kütüphane): yanlış eşleşme %0,63 (kanallı %0,43), Sıkı eşiği %0; yakalama hafif %100, orta %93. Tur testi: SH OBO "✅ … benzerlik %100/71 ✓ • mum 33/33"; rastgele "Ayı flaması • %68/80 ✗ • mum 13/30". Hata yok.
- Plan: tablet 15 dk + 🔢 (kanalsız) ile başlar. Kontrolcü sohbetten yapıldı.

## 20Ara-s242 — 🔢 Eşleşme'de son 2 mum ŞART DEĞİL (Sıkı'da aynen)
- Kullanıcı (21:41): "Tarama aşamasındaki son 2 mum şartını kaldırıp tarama yapalım; şu ana kadar hiç eşleşme ve devam bulamadık. Kaldır, eşleşme grafik olarak devam edelim."
- Yapılan: 🔢 Eşleşme (tarama ve 🔍 inceleme) yalnız şekil benzerliği (formasyonun kendi eşiği, son 2 muma sabit yerleşim). Sıkı Adım 2: son 2 mum + yüksek eşik DEĞİŞMEDİ (yanlışlar orada elenir). Yazı: "benzerlik %X/Y ✓✗ • son 2 ✓/✗ (Sıkı'da bakılır)". Geri almak: window.__SY_ES_SON2=true.
- Ölçüm: rastgele Eşleşme %0,87 → %2,03 (140 coinlik turda ~1 → ~3); Sıkı %0,13 (aynı); yakalama hafif %100, orta %93 → %100. Tur testi: SH OBO "✅ … %100/71 ✓ • son 2 ✓ • mum 33/33"; rastgele "Ters kahve fincanı %56/73 ✗ • son 2 ✗". Hata yok. Not: kontrolcü sohbetten yapıldı.

## 20Ara-s243 — 〰 S BANDI: sayı kütüphanesinin yarısı (10 formasyon) formasyonun kendi yolunu izleyen bantla
- Kullanıcı: "Eşleştirme yapılırken kanal formasyonu değil S kanalı şeklinde değerlendirmek iyi bir fikir mi?" → "Denemekte fayda var; sayısal kütüphanenin yarısını bu şekilde hazırlayalım."
- S bandı: formasyonun gövde ortaları (3 mumluk yumuşatma) = yol; etrafında ±h (0–100) bant, formasyonla birlikte kıvrılır. Yerleşim aynı (son 2 mum sabit, yükseklik = bölüm boyu). Kural: Eşleşme gövde ortalarının ≥ %80'i bantta (son 2 şart değil, s242 ile tutarlı); Sıkı ≥ %90 + son 2 mum.
- S GRUBU (her LO/SH eşinden biri, QM'lerin yarısı): SH OBO ±12, LO Boğa flaması ±8, LO İkili dip ±12, SH Ters kahve ±12, SH Yükselen takoz ±10, LO Yükselen üçgen ±10, LO QM 04:05 ±8, SH QM 04:11 ±10, LO QM 03:41 ±12, SH Simetrik üçgen ±12. Diğer 10 formasyon bugünkü şekil kuralıyla (karşılaştırma).
- h ayarı: her formasyon için 6000 rastgele grafikte %80'i geçen ≤ %0,05 olan en geniş değer. Çok bozulmuş (boz 10) yakalama: S grubu ort. ~%86 (OBO %98, İkili dip %95, Ters kahve %97, Simetrik %96, QM 03:41 %97, Y.üçgen %91, Y.takoz %87, QM 04:11 %85, QM 04:05 %63, Boğa flaması %52); şekil kuralı aynı bozulmada ~%63.
- Sistem ölçümü (3000 rastgele): Eşleşme %2,03 → %1,37; Sıkı %0,07; yakalama hafif/orta %100. Ekran: sarı S bandı formasyon mumlarının arkasında; yazı "〰 S bandı %X/80 ✓✗". Not: kontrolcü sohbetten yapıldı.

## 20Ara-s244 — Eşleşme gevşetildi (seçenek A); Sıkı aynen
- Kullanıcı: "Genişliği artırıp benzerliği düşürelim" → ölçülen seçeneklerden "A seçeneği"; "uygulayalım, Sıkı mod aktif nasılsa".
- Yalnız EŞLEŞME: S bandı ×1,25 (±8–12 → ±10–15) ve %80 → %75; şekil grubunda eşik −3 puan (esikGevsek). Tarama + 🔍 inceleme. SIKI DEĞİŞMEDİ: S bandı ×1 ve %90 + son 2 mum; şekil grubunda sıkı eşiği + son 2. Ekranda Eşleşme bandı (×1,25) çizilir.
- Ölçüm: rastgele Eşleşme %0,67 → %7,67 (140 coinde ~10/tur; Sıkı eler), Sıkı %0,13; yakalama hafif/orta %100; çok bozuk (boz 12) %87 → %97 (seçenek ölçümü). Reddedilen: B (%32, turda ~45), C (%69, turda ~96) — "her coin uyuyor" riski.
- Tur testi: SH OBO "✅ … S bandı %100/75 ✓"; rastgele "Simetrik üçgen S bandı %32/75 ✗". Hata yok. Not: kontrolcü sohbetten yapıldı.

## 20Ara-s245 — ⏱ 5+15 modu (AI / bekçi)
- Kullanıcı: "Bekçiye görev ver: 3 kez 5 dk, 1 kez 15 dk tarama yapsın tablette".
- AI kutusunda ⏱ 5+15 düğmesi (cihazda saklanır, localStorage otoCift). Yalnız normal AI (sürekli) modunda çalışır.
- Her 15 dk kapanışında (+1 dk) önce TAM 15 dk turu; tur bitince 5 dk'ya döner, her 5 dk kapanışında 5 dk turu → 15 dakikada 3×5 dk + 1×15 dk.
- Aralık değişince tablolar ve tur sırası sıfırlanır. Takip kayıtları kendi aralığıyla (x.ar) izlenir. Seçili aralık (veriAralik) kaydedilmez.
- Test (sahte veri, 🔢): 15 dk turu 7 liste → 5 dk'ya geçti → sonraki 5 dk kapanışlarında 5 dk turları. Hata yok.

## 21Ara-s246 — 🔍 İncelemeye aralık seçici + hız 1 sn
- Kullanıcı: "BTC incelemeye 4 saat, 1 saat, 30 dk, 15 dk, 5 dk, 1 dk seçme ekleyip ekrandaki hız değerini artırman mümkün mü? 1".
- İncelemenin kendi aralık düğmeleri (4 sa / 1 sa / 30 dk / 15 dk / 5 dk / 1 dk). Taramanın ARALIK'ına dokunmaz; ilk açılışta taramadaki aralık seçili. Düğmeye dokununca o aralıkla yeniden incelenir.
- Formasyonlar arası süre 2,5 sn → 1 sn.
- Test: 1 sa seçildi → yalnız interval=1h isteği, başlıkta "1 sa"; hata yok.

## 21Ara-s247 — 🔢 izleme (Sayı kütüphanesinde)
- Kullanıcı: "Önceliğimiz kütüphanedeki izleme grafiği olsun; Sıkı modda takip için kullanalım. Kütüphanedeki eski kayıtlar mum eşleşmesinde kalsın, sayısal kütüphane aynı şekilde izlemeye devam etsin."
- 🔢 kayıtlar artık ize yazılır (s227'den beri yazılmıyordu): Sıkı'da elenen / ters / erken hedef / hedef / bozuldu + olaydan sonraki 8 mum (mevcut izTakipTamamla). İz kimliği "N|…", alan s:1.
- Görsel kütüphane (📉 İzleme, devam izleri resmi, 100'e hazır sayımı) YALNIZ görsel izleri sayar (!k.s) — eski kayıtlar aynen.
- 🔢 Sayı kütüphanesinde her formasyonun altında "📉 🔢 İzleme (N)" — aynı özet + çizim (izOzetHtml(ad,true); window.__izOzetHtml). Devam-izi resim düğmesi 🔢'da yok.
- Puan / kral / karne / Elenenler (çöp) değişmedi: 🔢 hâlâ yazmaz. Tarama hızına etkisi yok (iz takip kontrolünde yazılır; eleme başına +1 istek, 8 mum sonra).
- Test: 2 deneme 🔢 izi → görsel OBO 628 aynı, 🔢 OBO (2), özet + çizim doğru; hata yok.

## 21Ara-s248 — 〰 S bandı 20 formasyonun hepsinde
- Kullanıcı: "Sayısal kütüphanedeki tüm formasyonlar S bandı uygulansın; ayrıca tarama yaparken sağ baş mum sabit mi kalıyor kontrol eder misin".
- Kalan 10'a h (0–100): QM 04:08 9, Ters OBO 12, Ayı flaması 7, Düşen takoz 7, Ayı dikdörtgeni 10, QM 04:07 11, İkili tepe 12, Alçalan üçgen 10, Kahve fincanı 13, QM 04:10 10
  (rastgele 6000 ve 20000 grafikte %80'i geçen ≤ %0,05 olan en geniş; iki ölçümün küçüğü). Yakalama boz5 %97–100; boz10 Ayı flaması/Düşen takoz ~%31–33 (dar bant), diğerleri %73–99.
- Şekil kuralı kodu yedek olarak duruyor (artık kullanan formasyon yok).
- Ölçüm (sayfa, s236 testi): rastgele Eşleşme %7,67 → %10,1 (140 coinde ~14/tur), Sıkı %0,13 → %0,07; yakalama %100/%100; hata yok.
- Sağ baş kontrolü: tarama yalnız KAPANMIŞ mumları okur (kapanmis; Sıkı'da sonT'ye kadar). Motor son = N−1, S bandı penceresi m.slice(N−n) ve yerleşim coinin son 2 mumunun gövde ortasına sabit → formasyonun son mumu = coinin son tam mumu; kaydırma yok (KAYDIR_MUM=0).

## 21Ara-s249 — 〰 Coine de S bandı (yol–yol karşılaştırma)
- Kullanıcı: "Binance'ten gelen verilere S bandı eklense, formasyondaki S bandı ile karşılıklı değerlendirme yapılsa"; "eşleşme sayısını artırmak için … hız çok düşer mi"; "Sıkı modda 2 mum kuralı kalacak, eleme olursa izler yol gösterecek".
- Coinin gövde ortaları da 3 mumluk ortalamayla yumuşatılır; formasyon yolu ile yol–yol karşılaştırılır (sabitleme iki yolun son 2 noktası, ölçek aynı: bölüm fitil boyu). Bantlar (SY_SB) yeniden ölçüldü (rastgele 6000+20000+20000, en küçüğü).
- Sentetik ölçüm (eşit rastgele oranında): Sıkı bandı yakalama orta bozuk %84 → %96, çok bozuk %50 → %78; son 2 ile %58 → %66 / %28 → %43; rastgele Sıkı %0.
- Son 2 mum kuralı Sıkı'da AYNEN (kullanıcı kararı). Eşleşme/Sıkı eşikleri aynı (×1,25 %75 / ×1 %90).
- Çizim: sarı bant yol sabitlemesiyle; coinin yolu siyah çizgi. Hız: ek istek yok, hesap mikro saniye.
- Sayfa testi: rastgele Eşleşme %9,2 (s248: %10,1 — rastgele dalgalanma), Sıkı %0; yakalama %100/%100; C5 OBO ✅ %100/75; hata yok. Geri dönüş: window.__SY_HAM=true.

## 21Ara-s250 — 🔢 izler aralığa göre ayrı (5 dk / 15 dk)
- Kullanıcı: "dk ayrımı yaparsak kendi formasyonumuz için dk ve yön için bilgi verir mi … evet lütfen yapalım, ileriyi düşünmemiz lazım, bilgi her şeyin önünde".
- 🔢 Sayı kütüphanesinde her formasyonun altında "📉 5 dk N/100" ve "📉 15 dk N/100" düğmeleri (başka aralıkta iz varsa o da eklenir). Her biri yalnız o aralığın izleri: özet, hedefe göre çizim, liste. 100'e ulaşınca altın renk ✅ (eski mum taramasındaki "her 100 izde sonuç").
- izOzetHtml(ad,sayi,ar) — ar verilirse süzer; görsel kütüphane değişmedi (aralıksız, eskisi gibi).
- Test: 7 deneme 5m + 3 deneme 15m izi → "5 dk 7/100 | 15 dk 3/100", 15 dk açılınca yalnız 15m izleri; hata yok.
- Sonraki adım (iz birikince): buluşma ölçümü — formasyon × aralık × aşama, kırılımdan sonraki her mumda izlerin nerede toplandığı.

## 21Ara PLAN — 🔢 puanlama (salı veya öncesi; henüz YAPILMADI)
- Kullanıcı: "Daha sonraki adımımız salı günü veya öncesinde eskisi gibi kütüphaneyi sayısal modda puanlamak … artı ve eksi olarak formasyonlara yazılıp puanlama, kral olma ve numaralama … zamana göre, başarıya göre düzenleyeceğiz."
- Kararlar: puan ARALIĞA göre ayrı (formasyon × 5 dk / 15 dk). Devam'da günlerce kalan kayıtları kullanıcı elle siliyor (puana gitmiyor) — süre sınırı şimdilik yok.
- Erken hedef / iğne / çok küçük hedefler ŞİMDİLİK aynen sayılır; "erken hedef sonrası devam ve fiyat bilgisi" en son düzenleme olacak (net bilgi birikince).
- O zamana kadar 🔢 yalnız gözlem: izler 5/15 dk ayrı birikir (s247/s250).
- 🪞 AYNA ADAYI (kullanıcı: "eğer bize yanlış bilgi veriyorsa aynalama yapıp direkt doğru olanı buluruz … kütüphanedeki formasyonda sonucu etkileyecek en önemli nokta ve belki de doğru olan tersi formasyondur, bunu zamanla öğreneceğiz"):
  puanlamada formasyon × aralık için başarı 100 izde < %40 ise "🪞 ayna adayı" işareti; aynanın sonucu (yön ters, hedef ↔ bozulma yer değiştirir) aynı izlerden (mx/mn) hesaplanıp yanında gösterilir. Tüm site değil, formasyon bazında.

## 21Ara-s251 — Coinin yoluna da S bandı (çizim)
- Kullanıcı: "Benim asıl istediğim Binance'ten gelen ve çizilen tarama alanına sitenin çizmesini istediğim bir S bandı; bunu site yapabilir mi, hızda düşme olur mu".
- Siyah coin yolunun etrafına formasyon bandıyla AYNI genişlikte mavi bant (kesik kenarlı). Sarı (formasyon) ile mavinin üst üste geldiği yer = uyum.
- YALNIZ ÇİZİM: karar aynı (iki ±h bandın kesişmesi = yol–yol farkı ≤ 2h; mevcut kural zaten yol–yol ölçüyor). Hız: tarama etkilenmez, yalnız ekrandaki tek grafik çizilir.
- Test: rastgele ve C5 OBO çizimi doğru; hata yok.

## 22Ara-s252 — 🔢 Sıkı Adım 1 = CANLI PAY (eğimli kanal kalktı)
- Kullanıcı: "Sıkı 1'deki kuralı net düzeltelim … asıl amaç mum beklemesi değil, canlı veri kullansa ve LO/SH'ye göre bir pay versin esnetme olarak; sonra bu oranı düşürüp yükseltme şansımız olsa, basamaklı ve ölçülü … tam net senin ayarlamanı istiyorum, gerçekçi olsun".
- Neden: BTC/WBTC/DOT 15m LO 22.12 02:31'de "1. mum kanalın ters tarafında" diye TEK mumla elendi (en kötü −%0,36/−%0,20/%0; hedef %1,3–2,3). Eğimli kanal sert hareketten sonra ileri uzatılınca kaçıyordu.
- 🔢 kayıtlarda Adım 1: fiyat girişten formasyonun TERSİ yönde PAY'ı aşarsa (canlı akış ya da mum fitili, Sıkı anına = 2. tam muma kadar) elenir "Adım 1: fiyat ters yönde %X payı aştı". Aşmazsa 2. tam mumda Sıkı (S bandı %90 + son 2 mum) AYNEN.
- PAY = hedef mesafesinin ADIM1_ORAN'ı, en az %0,3. Seçici Sıkı Adım 1 başlığında: %25 · %50 · %75 · %100 (varsayılan %50, cihazda saklanır: adim1Oran). Örnek BTC hedef %1,32 → pay %0,66.
- Canlı: 🔢 aday kayıtların akışı sayfa görünürken açık; canlı tetik payı/hedefi görünce o kaydı hemen kontrol eder (devamKontrol sec ile 🔢 aday da işlenir).
- İz türü yeni: 📏 Adım 1 pay aşıldı (pay). 🖼 görsel kayıtlar değişmedi (kanal kuralı).
- Test (sahte veri): LO −%1,5 fitil → elendi; LO −%0,4 → Adım 1 geçti; SH +%1,2 → elendi; seçici görünüyor; hata yok.

## 22Ara-s253 — 🚰 Musluk SABİT (%50), seçici kalktı
- Kullanıcı: "Musluk ayarı hangi ölçüdeyse o oranda kalsın, kafa kurcalamasın; en yüksek ve en alçak seviyesini belirle; şu andaki oran kalsın; ama yükseltme ve alçaltmayı seninle beraber yapalım ki kayıtta olsun — kaça çıkardık, kaça düşürdük muamması ortadan kalkmış olur".
- ADIM1_ORAN = %50 sabit (kodda tek satır). Sınırlar A1_MIN %25 – A1_MAX %100. Cihazdaki %25/50/75/100 seçicisi KALDIRILDI (localStorage adim1Oran artık okunmaz).
- Her kayıt kendi musluğunu taşır (x.a1Oran); elenme sebebi "… payı aştı (musluk %50)"; izlere mo alanı. Kartta "🔒 Adım 1 • 🚰 musluk %50 • ters yönde %X (sınır …)"; Sıkı Adım 1 başlığında "🚰 Musluk: %50".
- 🚰 MUSLUK GEÇMİŞİ: s252 %50 (başlangıç) → s253 %50 sabitlendi.
- Test: LO −%1,5 elendi, −%0,4 geçti, SH +%1,2 elendi; başlık görünüyor; hata yok.

## 22Ara-s254 — 🔢 🪜 Kademeli hedef (🎯1 / 🎯2 / 🎯3)
- Kullanıcı: "Şu ana kadar Devam'a zaten hiç düşen olmadı, Devam aynı şekilde kalsın, sonuçları görelim; hedef 3 tamam".
- 🎯1 = eski hedef, 🎯2 = 2 katı, 🎯3 = 3 katı (girişten). 🎯1/🎯2'ye değmek kaydı BİTİRMEZ: işaretlenir (k1T/k2T, x.kademe), kayıt Sıkı'dan geçip Devam'da sürer. 🎯3 = 🎯 hedef (Sıkı öncesiyse "erken hedef").
- Bozulma kuralları AYNEN (Adım 1 musluk %50 — pay 🎯1 mesafesinden; Sıkı; Devam bozulma sınırı). Bozulan/elenen kayıt ulaştığı en yüksek kademeyle yazılır ("🎯2 alınmıştı, sonra bozuldu").
- Yalnız s254'ten sonra açılan 🔢 kayıtlar (x.kad=1); eski kayıtlar tek hedefle biter. İz ölçeği aynı (🎯1 = 1), izlere kd (kademe) alanı.
- Kart: "🎯 Kademeli hedef" kutusu (🎯1/🎯2/🎯3, ulaşılan ✓ yeşil), "kalan 🎯n", "🪜 Kademe: 🎯1✓ 🎯2✓ 🎯3–"; canlı grafikte 🎯2/🎯3 çizgileri; canlı tetik 🎯3'e bakar.
- Test (sahte veri, LO, 🎯1 %1,3): +%2,7 → aday, kademe 2; +%4,5 → hedef (erken), kademe 3; +%1,4 sonra −%1,1 → elendi (musluk), kademe 1; eski pay testleri aynı; hata yok.

## 22Ara-s255 — 🔢 🔁 Elenen yeniden taranır → ↪ 2. tur
- Kullanıcı: "Her elenecek olan formasyon tekrar taranıp başka bir formasyona uyup uymadığı kontrol edilmesi gerekiyor"; "her elenen formasyon yeniden taranıp listede bulunursa yeni bir formasyon girsin, üzerine de 2 tur diye belirlensin — değere değer katar".
- 🔢 kayıt elendiği anda (son 3 mum içinde elendiyse, bir kez; "işlem görmüyor" hariç) coin AYNI aralıkta Eşleşme modunda yeniden okunur (devamKontrol sonunda).
- Başka formasyon uyarsa canlı fiyatla YENİ kayıt: x.tur=2 (zincir en çok 3. tur), x.donusum={ad,t,sebep} → kartta "↪ 2. tur • önce: X elendi (saat)". Aynı formasyon uyarsa açılmaz ("aynı formasyon"); uyan yoksa "formasyon yok". Elenen kayıtta x.yt → "🔁 Yeniden tarandı: → Y (2. tur açıldı)"; Eşleşme listesinde de görünür.
- İzlere tr (tur) ve dn (dönüştüğü önceki formasyon) alanları → ileride "hangi formasyon hangisine dönüşüyor" ölçümü.
- Maliyet: eleme başına 1 okuma + 1 canlı fiyat isteği; tarama hızına etkisi yok.
- Test (sahte veri): C5 LO Kahve fincanı musluk payıyla elendi → yeniden tarama SH · OBO buldu → yeni kayıt tur 2, dönüşüm "LO · Kahve fincanı"; diğer kayıt etkilenmedi; hata yok.

## 22Ara PLAN — 🎯1 isabetinden Devam'a geçiş (İLK BAKILACAK; henüz YAPILMADI)
- Kullanıcı (07:08): "Eklememiz lazım gelen nokta, şöyle olacak ileriki durumda: 1. hedeften isabetten Devam'a geçsin. İlk buna bakacağız, not alır mısın."
- Anlaşılan: 🔢 kayıt Sıkı öncesinde (Adım 1/2) 🎯1'e isabet ederse Sıkı 2'yi beklemeden doğrudan 🧪 Devam'a geçer; 🎯2/🎯3 Devam'da izlenir (s254).
- Netleştirilecek: (1) isabet = iğne mi, kapanış mı; (2) Sıkı 2 tamamen atlanır mı, yoksa yalnız bilgi olarak yine yapılır mı; (3) Adım 1 musluk payı 🎯1'den sonra da sürer mi.
- Önce veri: s254/s255 kayıtlarında 🎯1'e Sıkı öncesi değip sonra Sıkı'da elenenler ne yaptı (izler: kd ≥ 1 ve tur "siki").

## 22Ara-s256 — 🔢 Kademeler formasyon boyundan + 🎯1 en az %0,5
- Kullanıcı: İkili tepe 2,362 → 🎯1/🎯2/🎯3 girişten −%0,05/−%0,10/−%0,15, 1 dakikada "🎯3" ("ilk sonuç hedef 3 süper" → incelemede geç giriş çıktı); "Fiyat formasyon bulunduğunda başlıyordu?"; "deneyelim ok".
- Neden: 🎯1 formasyonun sabit fiyat seviyesi (boyun − yükseklik × oran); giriş = tur sonundaki canlı fiyat. Fiyat girişte hedefe yaklaşmışsa kalan mesafe küçük; s254 🎯2/🎯3'ü KALAN mesafenin 2/3 katı yapıyordu.
- Yeni (s256'dan sonra açılan 🔢 kayıtlar, kad=2): 🎯1 girişten en az %0,5 (formasyon hedefi daha yakınsa %0,5'e çekilir; asıl değer yakF saklanır). ADIM = formasyonun kendi hareket boyu |hedef − taban| (bitisHesap), en az giriş→🎯1. 🎯2 = 🎯1 + 1 adım, 🎯3 = 🎯1 + 2 adım. Musluk payı yeni 🎯1'den (≥ %0,25 → en az %0,3 kuralıyla %0,3).
- kad=1 (s254–s255) kayıtlar eski formülle biter.
- Test (sahte veri, tur): C5 SH · OBO → 🎯1 −%2,87, adım %2,87 → 🎯2 −%5,75, 🎯3 −%8,62; hata yok.

## 23Ara-s257 — 💰 Sanal kasa (her formasyon 100 birim)
- Kullanıcı: "Kasa yapmanı istiyorum: her formasyona sanal 100 birim ölçü girilecek; her formasyon kazandığı hedef için kazandığı ölçüde gelir ekleyecek ya da kaybettiği kadar eksilecek; formasyonların ölçüsü bu şekilde hesaplanacak". Seçimler: kazanç "formasyon ne zaman biterse o zaman hesaplanacak"; kapsam "yalnız Sıkı'yı geçenler"; hesap "toplama".
- Formasyon × aralık başına kasa 100'den başlar. Sıkı'yı geçmiş (teyitT) her 🔢 kayıt BİTİNCE bir kez: getiri % = (bitiş − Devam girişi)/giriş × yön × 100; bitiş = 🎯 hedef seviyesi (kademeli kayıtta 🎯3) ya da ❌ bozulma sınırı. Kasa = 100 + Σ getiri. Erken hedef (Sıkı öncesi) ve elenenler yazılmaz.
- Kalıcı defter localStorage "sanalKasa" (en çok 5000), takipKaydet her çağrıda yazar → Sonuç listesi 300'e kırpılmadan önce kaydedilir; mevcut bitmiş kayıtlar da ilk açılışta yazılır.
- 🔢 Sayı kütüphanesi: en üstte "💰 Sanal kasa" sıralı liste (formasyon • aralık • kasa • n: ✅ ❌); her formasyon kartında "💰 5 dk: … • 15 dk: …".
- Test: LO 15m 🎯3 +%3 ve bozulma −%1,5 → 101,50; SH 5m +%3 → 103,00; erken hedef sayılmadı; yeniden yüklemede kalıcı; hata yok.
- Bakım: sürüm yükseltmede genel metin değiştirme yorum etiketlerini de değiştiriyordu (s243–s255 yorumları "22Ara-s256" olmuştu); etiketler düzeltildi, artık yalnız HZ_SURUM satırı değiştirilir.

## 23Ara-s258 — 💰 Kasa tüm sonuçlarda + Sonuç altında "Kasa" toplamı
- Kullanıcı: "Her formasyon hedefe ulaşmışsa ister iğne ister formasyon kasaya artı veya eksi olarak yazılması gerekiyor; şu anda kaç tane formasyon varsa hepsi sonuçta formasyon bozulduğu oranda eksi, kazandığı oranda artı; ayrıca Sonuç kısmının altında Kasa başlığında toplam birimler artı ve eksi olarak".
- Kasa artık TÜM 🎯/❌ sonuçları alır: 🔢 ve 🖼, erken hedef (Sıkı öncesi) dahil, iğne/kapanış fark etmez (hedef SEVİYESİ). 🚫 elenenler sonuç değil → yazılmaz. Kayıtta src "s"/"g", er (erken). (s257'deki "yalnız Sıkı'yı geçenler" kaldırıldı — kullanıcı kararı.)
- Mevcut takipteki bitmiş kayıtlar da yazılır (takipKaydet her çağrıda; tekrar yazılmaz).
- 📒 Sonuç → 📊 Genel karnenin hemen altında "💰 Kasa • N sonuç": Toplam ± birim, ➕ Artı (✅ n), ➖ Eksi (❌ n), 🔢/🖼 ayrımı.
- 🔢 Sayı kütüphanesindeki formasyon kasaları yalnız 🔢 sonuçlarını gösterir.
- Test: 4 defter kaydı + 1 sonuç → "Toplam +3,90 • Artı +6,20 (✅3) • Eksi −2,30 (❌2) • 🔢 +2,50 (3) • 🖼 +1,40 (2)"; hata yok.

## 23Ara-s259 — 💰 Kasa kutusu: formasyon sayısı + başlangıç + genel toplam
- Kullanıcı: "Sonuç kasasında kaç formasyon olduğu ve kasanın başlangıç tutarını eklemeniz lazım … Kasa 33 formasyon, Toplam 3.300, Artı +157, Eksi −46,66, Genel toplam = 3.410,34".
- Formasyon = ayrı kasa (kaynak 🔢/🖼 × formasyon × aralık), her biri 100 birim. Kutu: "💰 Kasa • F formasyon • N sonuç" / 🏦 Başlangıç F×100 / ➕ Artı / ➖ Eksi / 🟰 Genel toplam (± fark); 🔢/🖼 ayrımında formasyon sayıları. Sayılar tr-TR biçimi (3.410,34).
- Test: 2 kasa, 5 sonuç → Başlangıç 200,00, Artı +6,20, Eksi −2,30, Genel toplam 203,90 (+3,90); hata yok.

## 23Ara-s260 — 💰 Kasa yalnız Sıkı 2'den geçenler; 🎯1-Sıkı 1 karşılaştırması
- Kullanıcı: "Hedefe giden noktada ölçümüz Sıkı 2 değil mi, hareket Sıkı 2'de başlıyor, esnemeden geçenler değerlendirmeye alınıyor"; "Sıkı 1'de hedef 1'e değen kasaya girmesin, hedef 1'e değen değerler küçük ölçüt; hedef 1'den geçip devam eden formasyonlar Sıkı 2'ye geçiyorsa kasaya eklenmeli, eksi de yazılmalı; bu bize yol haritası olabilir mi, başka önerin var mı".
- KASA TOPLAMI = yalnız Sıkı 2'den geçen sonuçlar (giriş = Sıkı 2 onay fiyatı). Sıkı 2'den önce biten (⚡ erken; er=1 ya da teyitT yok) defterde kalır, toplama/formasyon kasalarına GİRMEZ; kutuda "⚡ Sıkı 2'den önce biten: n (toplama girmez) • ±x".
- Yeni alan k1s: 🎯1'e Sıkı 1'de değip Sıkı 2'den geçti. Kutuda "🎯1'e Sıkı 1'de değip Sıkı 2'den geçen: n (✅ ❌) • ±x • diğerleri: m • ±y" → "🎯1 isabetinden Devam'a geçiş" planına doğrudan veri.
- s258'deki "erken dahil" kararı kullanıcının bu mesajıyla değişti.
- Test: 6 defter kaydı → kasa 3 formasyon, 5 sonuç (erken 1 + aday→erken 1 hariç), 🎯1-Sıkı 1 satırı doğru; hata yok.

## 23Ara-s261 — 💰 Kasa kutusu sadeleşti
- Kullanıcı: "Çok detaya giriyoruz, bu kadar detay bizi çok yoracak; karışık hale getirecek, net bilgi hedefinden çıkaracak".
- Kutu yalnız: formasyon • sonuç sayısı, 🏦 Başlangıç, ➕ Artı, ➖ Eksi, 🟰 Genel toplam. 🎯1-Sıkı 1 satırı, ⚡ erken satırı ve 🔢/🖼 ayrımı GÖSTERİLMEZ (defterde alanları durur: er, k1s, src). Hesap kuralı aynı (yalnız Sıkı 2'den geçenler).
- KARAR (çalışma tarzı): bundan sonra ekrana yeni ayrıntı satırı eklemeden önce kullanıcıya sorulur; öneriler kısa tutulur.

## 23Ara-s262 — 🔢 Eşleşme = S bandı + KANAL (eski 🖼 başarısının kuralı)
- Kullanıcı: "Bizim yakaladığımız formasyonların çoğu zaten Sıkı 2'ye geçmiyor … asıl başarımız taramadan eşleştirmeden geliyor"; "ilk önceliğimiz taramada yakaladığımız başarı olan kanallı formasyona geçmek — kanal içi 80, kanal dışı 20 … siyah çizgi ve S bandıyla beraber denemek"; "sadece eşleşmeyi deneyip görelim".
- EŞLEŞME: S bandını geçen formasyon kütüphane kanalında da ölçülür (sayiKanalOlc, __kanalBant — s235/s236 kodu): gövdelerin ≥ %80'i kanal içinde (+%20 pay) VE son bölüm ≥ %85; değilse "kanal dışı" / "kanal yok". 🔍 incelemede de aynı kural + satırda "kanal %X/80".
- SIKI DEĞİŞMEDİ (S bandı %90 + son 2 mum). Kapatmak: window.__SY_ES_KANALSIZ=true.
- Not: 20 formasyonun 6'sında (QM) elle çizilmiş kanal, 14'ünde otomatik zikzak kanal var.
- Ölçüm (sayfa, s236 testi, 3000 rastgele): rastgele Eşleşme %9,2 (s249) → %5,8; rastgele Sıkı %0; gerçek formasyon yakalama bozulma 2: %100, bozulma 5: %100; hata yok.

## 23Ara-s263 — 🔢 Tarama ekranında KANAL çizgileri
- Kullanıcı: "Tarama yapılırken görselde mum şemasının etrafında kanal çizgilerini göremiyordum, şu anda var mı" → "1 evet yapalım"; "veri ile gelen sayısal bilgilere görsel olarak kanal eklememiz bir fark yaratacak mı" (cevap: hayır, yalnız çizim; karar s262'den beri zaten kanala bakıyor).
- Tarama ekranı ve 🔍 incelemede formasyonun kanal bantları (mor kesik çizgi + açık mor dolgu) KARARLA AYNI yerleşimle (__sayiYerlesim = sayiKanalOlc) çizilir; S bandı, siyah çizgi ve formasyon mumları aynen. İpucu satırında "kanal %X/80 ✓/✗".
- Test: C5 SH · OBO "S bandı %100/75 ✓ • kanal %100/80 ✓"; rastgele "kanal %33/80 ✗"; hata yok.

## 23Ara-s264 — 🔢 Sayısal kütüphane 33 formasyon, KANALLARI GÖMÜLÜ
- Kullanıcı: "Eski kütüphanedeki formasyonları sayısal kütüphaneye eklemen … tüm formasyonların aynı sayıda"; "sayısal kütüphanedekiler şu anda kanalsız duruyor, hepsini kanallı olarak geçirmek daha doğru"; "sayısal kütüphaneye devam edelim, yarım bırakmayalım, bitirelim, denemelerimizi yapalım".
- 17 Ara yedeğinde 38 formasyon; sayısalda 20 vardı. Kalan 18'den 5'i birebir kopya (LO QM 04:06 = 03:41, LO QM 04:08 = 04:07, SH QM 04:09 = 04:08, LO QM 12-09 03:15 yeni = 03:15, LO QM 11-03 21:14 kısa = 12-17 06:59) → ATLANDI; 13 eklendi → 33.
- Sayıya çevirme: site okuyucusu (referenceSequence) + 0–100 (cikar.py ile aynı; mevcut 20'de fark ≤ 0,05). Şekil eşikleri: kalibre38.js (ilk 20 aynen; yeni 13 500.000 rastgele, coin 60 mum).
- KANAL GÖMÜLÜ: her formasyonun kanalı (site kodu hazirOf/hzKanallar; 9 elle, 24 otomatik) sayılarla birlikte SAYI_KUT'a yazıldı (sayi_kutuphane_33.json, gom.js). __kanalBant önce gömülü kanalı kullanır → cihazın görsel kütüphanesine bağlı değil (kütüphanesiz cihazda 33/33 kanal).
- S bandı (SY_SB = SY_S) yeni 13: rastgele 6000+20000+20000, en küçüğü (6–14).
- 🔢 Sayı kütüphanesi ekranı: formasyonlar KANALLARIYLA çizilir (elle koyu mor, otomatik mor kesik + açık dolgu); başlıkta "33 formasyon (kanallarıyla: 9 elle, 24 otomatik)".
- Ölçüm (s236, 3000 rastgele): rastgele Eşleşme %5,8 (20) → %6,2 (33); Sıkı %0; yakalama bozulma 2: %97, bozulma 5: %94 (yeni uzun QM'ler biraz daha zor). Tur testi C5 OBO ✅; hata yok.
- Sıradaki (kullanıcı kararı bekliyor): elle ekleme ve "📐 Karşılaştır ve ekle" yollarıyla eklenen yeni formasyonların cihazda otomatik sayısala geçmesi.

## 23Ara-s265 — Mum aralığına 1 sa ve 4 sa
- Kullanıcı: "5 ve 15 dk taramaya 1 saat ve 4 saati de ekleyebilir miyiz … mum aralığına 1 saat ve 4 saat seçeneğini kastetmiştim".
- ARALIKLAR'a ["1h","1 sa",60], ["4h","4 sa",240]. Seçici aynı satırda 7 sütun (yazı 13 px) — yeni satır yok.
- Takip/izler/kasa kendi aralığıyla (x.ar, x.iv) çalıştığı için başka değişiklik yok. ⏱ 5+15 açıkken aralığı o yönetir (5/15 dk).
- Test: 4 sa seçimi kalıcı; 4 sa tur testi C5 OBO ✅ (sahte Binance sunucusu saat aralığını da tanıyacak şekilde düzeltildi: /tmp/s234h.py); hata yok.

## 23Ara-s266 — ⏱ 5+15+1sa+4sa (tablet kendiliğinden)
- Kullanıcı: "tablet 5 dk 3 kez 15 dk bir kez; aynı anda saat dolunca 1 saatlik ve 4 saatlik taramayı kendiliğinden yapmayacak mı … ekleyelim ok".
- ciftAyarla genelleştirildi: CIFT_L = 4h, 1h, 15m (öncelik bu sırayla); her mum kapanışından +1 dk sonra o aralıkta TAM bir tur, kalan zaman 5 dk. Başlamış 4h/1h/15m turu kesilmez (5 dk turu eskisi gibi kesilir).
- Biten dönemler localStorage "otoCiftBitti" (sayfa yenilenince aynı tur tekrar yapılmaz). İlk açılışta (kayıt yoksa) sırayla 4 sa → 1 sa → 15 dk turu yapılır, sonra 5 dk.
- Düğme yazısı: "⏱ 5+15+1sa+4sa … ✓ açık • şu an X turu". Yeni satır yok. oto.cift15/cift15Bitti kaldırıldı.
- Test: zaman simülasyonu (/tmp/s266sim.js): 06:51 5m, 06:56 5m, 07:01 4h, 07:08 1h, 07:14 15m, 07:19 15m, 07:24 5m … ✓; sayfa tur testi C5 OBO ✅, hata yok.

## 23Ara-s267 — Eşleşme: SAĞ SON 2 MUMA SABİTLEME YOK (serbest yerleşim), mum yolu %85 + kanal %80/%20
- Kullanıcı: "eşleştirmede sağ son 2 mum yok … Binance'ten gelen grafiğin üstüne kanallı formasyonu tek tek içine oturtup en yüksek eşleşme hangisiyse onu verecek … mumlara bakıp hareket edecek; mumlara göre kanal içinde %80, kanal dışı %20 … şu anda hepsi beraber çalışacak (S bandı, siyah çizgi ileride denenir)".
- Eşleşmede formasyon dikeyde SERBEST kayar (sOlcS + enIyiKay: coinin yolunun en çok oturduğu yükseklik, en iyi aralığın ortası → r.sKay). Mum yolu (S bandı ×1,25) eşiği %75 → %85.
- Kanal o yerleşimin ±10 birim (0–100) içinde en iyi yerde ölçülür (sayiYerlesim, r.sKay varsa); gövdeler ≥ %80 + son bölüm ≥ %85 (değişmedi). Çizim (formasyon mumları, S bandı, kanal) kararın yerleşimiyle.
- Sıkı DEĞİŞMEDİ: son 2 sabit, S %90 + son 2 mum yönü.
- Ölçümler (ayrı test /tmp/kanalYol*.js, 3000 rastgele + 33 formasyon bozuk): şimdiki %4,0 / yakalama 86–67 → yeni %5,1–5,5 / 91–84. Site testi (s236): rastgele Eşleşme %6,2 → %8,1, Sıkı %0; yakalama 97/94 → 97/96.
- Denenen ve ALINMAYANLAR: yalnız kanal (çizgi ya da S bandı kanalda %80) → rastgele %98–100, doğru formasyon 1. sırada %18–36; kanal %85/%15 (çok bozuk yakalama −6) ve %75/%25 (fark yok) → %80/%20 kaldı;
  tüm mumların renk uyumu %80/%90 → yakalama %54/%19 (%60 seçenek: rastgele %3,8, yakalama 89/76 — ileride düşünülebilir); 0–4 mum yatay kaydırma → rastgele %11–17, tablet her mumda tüm listeyi taradığı için gereksiz (kullanıcı).
- Açıklama görseli: /tmp/s267_gorsel.png (Binance mumları + S bandı + siyah çizgi + kanallı formasyon; gri = eski son-2 yeri).

## 24Ara-s268 — 📡 Tablet hattı (tek yönlü: tablet yazar, telefon okur)
- Kullanıcı: "sürekli çalışan tabletteki Sıkı 1 ve Sıkı 2'yi telefondan görmek ve izlemek … sadece izlemeye yarayacak, tablete müdahale yalnız tabletten … siteden bir çıkış bulup tabletten bilgi alma hattı çizmek … (ileride telefona gelen veriyi Binance'e bağlayacak ayrı sistem)".
- Yeni kart "📡 Tablet hattı" (kapalı düğme; sayı kütüphanesinin altında). Rol: 📤 Gönderen (tablet) / 📥 İzleyen (telefon) / ⏸ Kapalı; ayar localStorage "tabletHatti".
- Gönderen: Sıkı 1 (aday, !adim1) + Sıkı 2 (aday, adim1) + Devam (AKTIF) kayıtları (5000 karakterden büyük alanlar atılır) → AES-GCM 256, PBKDF2-SHA256 150.000 (kullanıcı şifresi) → GitHub GİZLİ gist "tablet_hatti.json" (ilk gönderimde oluşur; kimlik ekranda + 📋). Değişiklikte (takipKaydet → __hatKirli) en çok 60 sn'de bir, yoksa 5 dk'da bir.
  Anahtar yalnız "gist" izinli (sitenin koduna dokunamaz) ve yalnız tablette.
- İzleyen: yalnız hat kimliği + şifre (anahtar YOK); açıkken 90 sn'de bir okur; takip kartının AYNISI (window.__takipSatir) — 🗑 Takipten çık ve 📈 Grafik düğmeleri çıkarılır; "● Tablet çalışıyor / sessiz (10 dk+)". Yerel takip/tarama/kasa etkilenmez.
- Test (/tmp/s268t.py, sahte GitHub): yanlış anahtar → "anahtar geçersiz (401)"; doğru → gist şifreli ({"v":1,"s":…}); telefon yanlış şifre → "şifre yanlış"; doğru → Sıkı 1 (2) / Sıkı 2 (1) / Devam (1) kartları; telefonun yerel takibi 0 kaldı; hata yok.
- Sonraki: Grafik düğmesi (telefonda Binance'ten canlı) — istenirse; telefon→Binance sistemi ayrı proje.

## 24Ara-s269 — 📡 Tablet hattına 📒 Sonuç (bugün + dün)
- Kullanıcı: "Sıkı 1, Sıkı 2, Devam, Sonuç — fazlasıyla yeterli".
- Gönderen: Sıkı 1 / Sıkı 2 / Devam + BİTEN kayıtlardan yalnız dünün başından beri bitenler (bitisT). İzleyen: "📒 Sonuç • bugün + dün (N) 🎯 ❌ 🚫" başlığı — dokununca açılır (kapalı başlar), en yeni üstte, aynı kartlar.
- Test (/tmp/s269t.py): 5 gün önce biten kayıt gitmedi, bugün bitenler geldi; kayıt başı ~1,1 KB; hata yok.

## 24Ara-s270 — 📡 Tablet hattı (izleyen): 4 bölüm düğmesi EN ÜSTTE
- Kullanıcı: "Sıkı 1, Sıkı 2, Devam ve Sonuç butonlarının en başta olması çok daha iyi olur".
- İzleyen ekranı: üstte 4 düğme (🔒 Sıkı 1 / 🔒 Sıkı 2 / 🧪 Devam / 📒 Sonuç + sayılar) → seçilenin kartları; altında tablet durumu + 🔄. Bağlantı ayarları (rol, kimlik, şifre) bağlandıktan sonra en altta kapalı "⚙️ Bağlantı ▾". Bağlı değilken ayarlar açık (eskisi gibi).
- Test (/tmp/s270t.py): düğmeler 2/1/1/2, her bölüm doğru kartlar; ayar kapalı/açılır; hata yok.

## PLAN (yapılmadı, acil değil) — 📡 hattan Binance'e tek dokunuşla işlem
- Kullanıcı: "Sıkı 1, Sıkı 2 veya Devam'da seçtiğim işlemi Binance'e taşıyan bir sistem … zahmetli/problemli ise şimdilik manuel, bekleriz".
- Taslak: telefondaki hat kartlarına "⚡ Binance'te aç" → onay ekranı (coin, LO/SH, tutar, zarar durdur = bozulma sınırı, hedef 🎯1/2/3) → giriş + SL + TP emirleri Binance'te (telefon kapansa da çalışır).
  Anahtar yalnız telefonda, PIN ile şifreli; işlem izni açık, çekim KAPALI; Ed25519 (IP kısıtsız) ya da ev sabit IP; sabit tutar, günlük sınır, kayıt başına tek emir.
- Açık sorular: hesap global mi TR mi; Spot/Futures (SH için Futures); tutar/kaldıraç (öneri 1x). Belirsizlik: tarayıcıdan imzalı emir (CORS) — olmazsa ev laptopu köprü. İlk adım Testnet.
- Ön koşul (önerilen): kasa birkaç yüz sonuçla kendini göstersin.

## 24Ara-s271 — 📡 Tablet hattı: aralık süzgeci (Tümü / 5 dk / 15 dk / 30 dk / 1 sa / 4 sa)
- Kullanıcı: "5 dk, 15, 30 dk, 1 saat, 4 saat olarak ayırmak … Sıkı 1, Sıkı 2, Devam ve Sonuç hepsinde: Tümü, 5 dk, 15 dk gibi".
- 4 bölüm düğmesinin altında yuvarlak süzgeç düğmeleri (yalnız tabletten gelen kayıtlarda bulunan aralıklar). Seçilen aralık tüm bölümlere ve sayılara uygulanır; Tümü'de kayıtlar aralık sırasıyla (küçükten büyüğe), Sonuç'ta aynı aralıkta en yeni üstte.
- Test (/tmp/s271t.py): düğmeler Tümü/5 dk/1 sa/4 sa; 1 sa süzgecinde sayılar doğru; hata yok.

## 24Ara-s272 — ⏱ bekçiye 30 dk
- Kullanıcı: "30 dk ekleyelim … bekçiye de ekleyelim" (tablet hattı süzgecinde 30 dk yoktu, çünkü 30 dk hiç taranmıyordu).
- CIFT_L = 4h, 1h, 30m, 15m (öncelik bu sırayla), kalan zaman 5 dk. Düğme: "⏱ 5+15+30+1sa+4sa …".
- Zaman simülasyonu (/tmp/s272sim.js): 06:51 5m, 06:56 5m, 07:01 4h, 07:08 1h, 07:14 30m, 07:19 15m, 07:24 5m, 07:27 5m, 07:31 30m, 07:36 15m ✓ (4 sa kapanışlarında o çeyreğin 15 dk turu atlanabilir — büyük turlar sürerken). Tur testi C5 OBO ✅, hata yok.

## 24Ara-s273 — 📡 Tablet hattına 💰 tablet kasası
- Kullanıcı: "tablette kasayı göremiyoruz telefondan" (telefondaki karne telefonun kendi taramasıydı).
- Gönderen: window.__hatKasa() — KASA defterinden yalnız sayılanlar (Sıkı 2 geçen, er=0), kaynak × formasyon × aralık başına a/b/nA/nB → hat yükünde "kasa".
- İzleyen: 📒 Sonuç bölümünün başında "💰 Tablet kasası • F formasyon • N sonuç" kutusu (Başlangıç F×100, Artı, Eksi, Genel toplam) — aralık süzgecine uyar (ör. "• 1 sa").
- Test (/tmp/s273t.py): defter +1,5 / −0,8 (5 dk) + 4,2 (1 sa) + ⚡erken 9 → Tümü 204,90 (+4,90), 1 sa 104,20 (+4,20) ✓; hata yok.

## 24Ara-s274 — 📡 Tablet hattı Sonuç: GÜN GÜN satırlar (tabletteki gibi)
- Kullanıcı: "tablette tarih aralığını seçip günlük görebiliyorum ama telefondan bağlanınca bu seçim yapılamıyor".
- Gönderen: tüm biten kayıtlardan gün × aralık × kaynak (🔢/🖼) sayıları (h/b/e) → hat yükünde "gun" (küçük). Kartlar yine yalnız bugün + dün.
- İzleyen (📒 Sonuç): 💰 Tablet kasası altında "📅 Bugün, 24 Aralık • (🖼 ✅ ❌ • başarı %) • 🔢 ✅ ❌ 🚫 ▾" satırları, en yeni üstte; dokununca o günün kartları (eski günlerde "kartlar yalnız tablette"). Aralık süzgecine uyar.
- Test (/tmp/s274t.py): Bugün ve 3 gün önceki satır doğru; bugün açılınca kart; eski gün notu; kasa aynı; hata yok.

## 24Ara-s275 — 🏅 PUAN sistemi (kasa + formasyon rozeti)
- Kullanıcı: "Sıkı 2'de elenen formasyona eksi 1 puan; Sıkı 2'yi geçip iğne ile hedef 1'e ulaşan 1 puan, hedef 2'ye değen 1, hedef 3'e değen 1 — full formasyon 3 puan artı; kasaya yazılan puanlar formasyona da yazılsın; formasyon üzerinde eşleşmede daha önce yaptığımız gibi kral formasyon şeklinde ama puanlama olarak". Seçimler: 🎯1'e değmeden bozulan −1; Sıkı 1'de elenen puan YOK; "tüm değerler 1 olarak eklensin/düşülsün; kalan puan formasyon üstünde yuvarlak içinde"; puan TEK TOPLAM (aralık ayrı değil).
- puanHesap: elendi2 + adim1 + teyit yok → −1 • teyit sonrası: hedef (🎯3) +3 (kademesiz görsel +1) • bozuldu → ulaşılan kademe (🎯1 +1, 🎯2 +2), hiç yoksa −1 • Sıkı 1 elenen / ⚡ erken hedef → yazılmaz.
- puanYaz → localStorage "puanDefter" (kalıcı, 5000; kayıt kimliği kasa ile aynı; takipKaydet + açılışta bir kez). window.__puanOzet (formasyon başına net, artıdakiler sıralı), window.__hatPuan (formasyon × aralık).
- Rozet: puanRozet — eski kral sıra rozeti gibi yuvarlak, içinde NET puan (yeşil/kırmızı), ilk 3 = 🚨 kral ışığı (siraPolis). 🔢 kartlarında formasyon adının önünde; 🔢 Sayı kütüphanesi başlığında; telefonda hat kartlarında TABLETİN puanı (__puanDis).
- Kasa kutusu: ana satırlar PUAN (formasyon, kayıt, ➕ Artı, ➖ Eksi, 🟰 Net); birim hesabı silinmedi, tek satır "💵 Birim …". Telefonda 💰 Tablet kasası da puanla (aralık süzgecine uyar).
- Test (/tmp/s275t.py): A elendi Sıkı 2 −1, B Sıkı 1 elendi yok, C 🎯3 +3, D 🎯1 sonra bozuldu +1, E bozuldu −1, F erken yok → OBO +2 (1. sıra, kral ışığı), Flaması 0; telefon kasa +4 / −2 / net +2; hata yok.

## 24Ara-s276 — 🏅 TEK ÖLÇÜ: her formasyon 100 puanla başlar
- Kullanıcı: "kafa karışıklığına yol vermeyelim; her formasyon 100'den başlıyor, kasada da 100 puan üzerinden … formasyon üzerinde de 100 puan üstünden yazılması gerekiyor".
- Rozet: 100 + net (ör. 102 yeşil, 99 kırmızı, 100 gri; ilk 3 artıda kral ışığı). Kasa kutusu (tablet + telefon): "💰 Kasa • F formasyon • N kayıt • 🏦 Başlangıç F×100 puan • ➕ Artı • ➖ Eksi • 🟰 Genel toplam F×100+net (±net)".
- Birim (%) satırı ekrandan kaldırıldı; sanalKasa defteri ve 🔢 Sayı kütüphanesindeki 💰 liste DURUYOR (silinmedi).
- Test (/tmp/s276t.py): OBO rozet 102 👑; telefon kasa 200 → 202 (+2); hata yok.

## 24Ara-s277 — 🏅 puan DEĞDİĞİ ANDA + rozete dokununca döküm
- Kullanıcı: "iğne değdiği anda puan yazılacak, elenince nasıl düşülüyorsa aynı anda … hedef 2'ye değip bozulanlar olacak … puanlama notunun üzeri tıklanınca hedef 1, hedef 2, hedef 3 puanları da görülmesi gerekiyor".
- Defter OLAY bazlı: localStorage "puanDefter2" (s275–s276 "puanDefter" bırakıldı, 1 saatlik veri). Olaylar kayıt başına bir kez: s2 (Sıkı 2'de elendi) −1 • k1/k2/k3 (🎯1/🎯2/🎯3'e değdi, Sıkı 2 geçtikten sonra; Sıkı 1'de değdiyse Sıkı 2 geçince) +1 • boz (🎯1'e değmeden bozuldu) −1. Sıkı 1 elenen / ⚡ erken yazılmaz. Yazım: takipKaydet (her kontrol turu) + açılışta.
- Devam'da süren kaydın 🎯1/🎯2 puanı hemen kasada; 🎯2'ye değip bozulan +2'de kalır.
- Rozet (data-puanrz) → dokununca pencere: 🎯 Hedef 1 / 2 / 3, 🚫 Sıkı 2'de elenen, ❌ 🎯1'siz bozulan (adet × puan), 🟰 Puan 100+net, sıra 👑. Kartlar, Sayı kütüphanesi, telefon hattı (tabletin dökümü).
- Test (/tmp/s277t.py): A s2 −1, C k1k2k3 +3, D k1 +1, E boz −1, G (Devam'da) k1k2 +2 → OBO 102 (1.), Flaması 102 (2.); telefon kasa +6/−2; döküm doğru; hata yok.

## 24Ara-s278 — 🏅 Sıkı 1'den puan YOK (yalnız Sıkı 2 sonrası değmeler) + kasada gerçek kayıt sayısı
- Kullanıcı: "Sıkı 1'den puan alınmıyor, kesin olan bu; iğne ile değse de alınmıyor; Sıkı 2'de puanlama olacak; Sıkı 1'de hedefe değip Sıkı 2'ye geçenler ve puan almadan elenenler de puan almayacak; çünkü biz puanlama yapmıyoruz, formasyonu ölçüyoruz". ⚡ erken hedef 0 (kullanıcı önerimi kabul etmedi).
- puanOlaylar: k1/k2/k3 yalnız kT ≥ teyitT (Sıkı 2 geçtikten sonra değme); 🎯3 ile biten kayıtta k3 her zaman; Sıkı 2 sonrası hiç değme yoksa ve bozulduysa boz −1. Sıkı 2'de elenen −1 (değişmedi).
- Defter "puanDefter3" (yeniden kurulur). Kasa başlığı "N kayıt" = farklı kayıt sayısı (window.__puanKayit; telefonda nR) — önce olay sayısıydı.
- Test (/tmp/s278t.py): D (🎯1 Sıkı 1'de, sonra bozuldu) → boz −1; G (🎯1 Sıkı 1'de, 🎯2 sonra) → yalnız k2 +1; 5 kayıt; kasa 200 → 199; hata yok.

## 24Ara-s279 — 🏅 Sıkı 2'de elenen: kazandığı kadar GERİ (etkisiz)
- Kullanıcı: "puanlama Sıkı 2'de olacak; yalnızca Sıkı 1'de hedef 1'e değip +1 alanlar ya da hedef 2'ye değip +2 alanlar; Sıkı 2'de formasyon işlemez ve elenirse aynı oranda düşülüp etkisiz olacaktır; asıl amacımız formasyonu takip edip puanlamaya bakınca formasyonun gidişatına göre puan artışı veya düşüşü sağlamak; ilk adımımız bu". (s278'deki "Sıkı 1 değmesi sayılmaz" bu mesajla değişti.)
- Kural: Sıkı 2'ye geçemeyen (adim1 yok) 0 • Sıkı 2'ye geçen kaydın 🎯 değmeleri (Sıkı 1'dekiler dahil) +1'er • Sıkı 2'de elenirse s2 = −kazanç (net 0); hiç değmeden elenen 0 • Sıkı 2 sonrası değmeler +1'er, hiç değmeden bozulan −1 (değişmedi).
- Defter "puanDefter4". Döküm: "🚫 Sıkı 2'de elenen (geri alınan) N kayıt = −X".
- Test (/tmp/s279t.py): değmesiz elenen yok; 🎯1+🎯2 sonra elenen +2−2=0; Sıkı 1'de kalan 0; 🎯3 +3; Sıkı 1 🎯1 + bozuldu +1; değmesiz bozuldu −1; Devam 🎯1🎯2 +2; ⚡ Sıkı 1 erken 0 → OBO 103, Flaması 102; kasa 205; hata yok.

## 25Ara-s280 — Tabletin kendi takibinde aralık süzgeci
- Kullanıcı: "telefondan bakınca olan sonuç ve diğer dk kriterleri butonu tablette yok gibi".
- 4 başlık düğmesinin (Eşleşme/Sıkı/Devam/Sonuç) altında bir bölüm açıkken yuvarlak düğmeler: Tümü + takipte bulunan aralıklar (5 dk … 4 sa). Seçilince bölüm listeleri, sayılar, günler ve 💰 Kasa (başlıkta "• 4 sa"; __puanOzet(ar), __puanKayit(ar)) o aralığa göre. Genel karne, silme ve hat gönderimi tüm takip üzerinden (değişmedi).
- Test (/tmp/s280t.py): Tümü 11/3/1/7 → 4 sa 1/0/0/1; 4 sa kasa 100 → 103 (+3); hata yok.

## 25Ara-s281 — Tarama yalnız Futures
- Sebep: INIT'te spot 0,26 / futures 0,17 koptu (zincir durdu, arbitraj yok) → spot grafikte sahte "Ayı dikdörtgeni".
- Kullanıcı: "Site spot fiyatları çekmesin, Future'ları çeksin sadece."
- Kademeler (1–100), ek tarama (101–200) ve tablolar artık Futures'tan (`futTum` = kripto USDT perp, hacim sırası, 30 dk'da bir yenilenir).
- `futYukle` ortak söz (aynı anda iki çağrı tek istek); `futVar(s)`: tablodaki Futures'ta olmayan coin taranmaz.
- Kademe/tablo/ek futures kayıtlarında FUTURES rozeti yok (yalnız FG/FL ve eski kayıtlar); coin adında "F" görünür.
- Eski spot kayıtları spot'tan izlenmeye devam eder. Elle Veri listesi (tumListe) değişmedi.
- Test /tmp/s281t.py: C5 OBO 1. kademede futures ile yakalandı (S0, fut:true); spot SP* coinlerine hiç kline çağrısı yok.

## 25 Ara — PLAN (yapılmadı): Binance sayılarından kütüphane ("sayıya sayı")
- Kullanıcı: eşleştirme "sembole sembol, sayıya sayı" olmalı; kütüphane resimden okunmuş sayılar, tarama Binance sayısı → ölçülebilir değil.
- QM'lerin gerçek Binance verisi geri alınamaz: adlarındaki saat ekleme anı; görseller TradingView/ForexFactory (bir kısmı XAUUSD), coin/zaman kaydı yok.
- Fikir (kullanıcı "Aynen"): site bir formasyonu yakalayıp 🎯3'e TEMİZ ulaştığında o anın gerçek Binance mum sayıları kütüphaneye formasyon olarak kaydedilsin → kütüphane de Binance sayısı olur.
- Ayrıca bekleyen: 35'lik kütüphane (araclar/sayi_kutuphane/sayi_kutuphane_35.json + sayi_esik_35.json, yayınlanmadı: elle kanallar geniş zarf → s281 testinde OBO kaçtı, rastgeleden 10 sahte kayıt).

## 25 Ara — EN ÖNEMLİ İŞ (kullanıcı: "kütüphane temel, yapı bunun üzerine kuruluyor"): kütüphane kanallarını gerçek şekle göre düzelt
- Sıra: önce s282 (Eşleşme = mum karşılaştırması [4 değer, 0–100] + kanal; S bandı/siyah çizgi eşleşmeden çıkar; baraj rastgelede 1.000'de 1). Test kopyası: _t282.html (yayında değil).
  Test (10.000 rastgele): sahte eşleşme eski %5,3 → yeni %2,0; yakalama boz2 %91→%87, boz5 %79→%75; BTC 1sa QM 04:05 ✅, QM 04:10 ✅, 15dk Boğa dikdörtgeni ❌ (mum farkı 200'de 1 düzeyi + kanal son bölüm %83<%85; kanalı otomatik).
- SONRA (asıl önemli): 33 sayısal formasyonun kanal durumu:
  - 18 KLASİK: kanal otomatik (elle 0); liste.json'da elle seçilmiş bölümler (D/I/Y/T) VAR ama kullanılmıyor → 18'i düzeltilecek.
  - 6 "kısa" QM (21:15/21:16/21:17/21:18 kısa, 02:48/02:50 kısa): kanal otomatik (elle 0) → 6'sı düzeltilecek (uzun hâllerinin elle kanalları 35'lik yedekte var).
  - 9 QM (04:05, 04:07, 04:08 SH, 04:10, 04:11, 03:41, 12-09 03:15, 12-17 06:49, 12-17 06:59): elle çizilmiş kanal → değişmeyecek (gözle kontrol).
  - Toplam: 33'ün 24'ü değişecek. Dikkat (s282 öncesi deneme): elle zarf kanallar fitilleri saran geniş zarftı → rastgeleden sahte kayıt; gövdeye göre daraltılıp ölçülerek yapılmalı.

## 25Ara-s282 — Yeni sayısal kütüphane (35) — PLAN 1/2 (kullanıcı: "önce kütüphane, sonra eşleşme kuralları")
- Kaynak: kullanıcı yedeği 25 Ara 03:43 (35 formasyon), mumlara dokunulmadı; 21:17 (90 mum) → sayısaldaki kısa hali (49).
- Sağdaki fazla mumlar kesildi (kanal sonu + 2 mum kalır): Ters OBO 33→32, OBO 33→32, LO Sim. üçgen 31→30, SH Sim. üçgen 31→28,
  Boğa bayrağı 33→31, Ayı bayrağı 33→31, Ayı flaması 30→29, Ayı dikdörtgeni 31→30. Boğa dikdörtgeni kesilmedi (son 2 mum yön dışı olurdu) → kanal 29'a uzatıldı.
- Kanal kuralı (araclar/sayi_kutuphane/kanal35.py): kullanıcının bölümleri (klasik: formasyonlar/klasik/liste.json, QM: Hazırla kanalları;
  Boğa flaması direk 14–17 ayrı), 8 mumdan uzun bölümler V (iniş/çıkış) bölünür, sol baş ve boşluklar da kanala alınır,
  çizgiler fitile değen teğet doğru + ±14 birim koridor (formasyon boyunun %14'ü), son 2 mum kanalsız (bant k=-1, [200,-100]),
  5 üçgen/takozda düz dış kanal (kesişim). Kendi mumları %100 kanal içi.
- Eşikler: mumları 33'tekiyle aynı 18 formasyon aynen; değişen/yeni 17 → test/kalibre35b.js (300.000 rastgele, %0,05/%0,01).
- Çıkanlar (yedekte yok): QM 12-17 06:49, 06:59 ve 5 "kısa" QM (21:15/21:16/21:18/02:48/02:50 kısa).
- UYARI: Bu kanallar yeni eşleşme (s283) için tasarlandı. ESKİ eşleşmeyle ölçüm (10.000 rastgele): sahte %9,3 (s281: %5,3), yakalama %88/%81.
  Kullanıcı tableti kapattı; s283 (yeni eşleşme) hemen ardından gelecek. Birlikte test: sahte %3,1, yakalama %93/%84.
- Test: node --check ✔, gom --kontrol ✔, tur testi C5 OBO yakalandı (32/32, kanal %100).

## 26Ara-s283 — YENİ EŞLEŞME — PLAN 2/2
- Yalnız EŞLEŞME (siki=false) değişti; Sıkı 1, Sıkı 2 (S %90 + son 2 mum), musluk, hedefler AYNI.
- 1) Mum karşılaştırması: pencere 0–100, her mumun 4 değeri (açılış/yüksek/düşük/kapanış) formasyonla; mum sayısı esnek ±3
  (coinin son N−3…N+3 mumu, zaman esnetmeli eşleme / DTW, bant 3; araclar/sayi_kutuphane/dtw_esnek.js) → ortalama fark ≤ baraj.
  Baraj: rastgele grafikte 1.000'de 1 (test/kalibre_dtw35.js, 30.000 rastgele → sayi_esik_dtw_35.json; Okuyucu.html'de SY_DTW).
- 2) Kanal: eşlenen her mum formasyondaki karşılığının kanalında; gövdelerin ≥ %80'i (dikey serbest ±10); son 2 mum (k=-1) sayılmaz.
- S bandı / siyah çizgi eşleşmeden çıktı (kod duruyor). Eski kurala dönüş: window.__SY_ESKI_ES=true.
- Ekran: "〰 S bandı" yerine "📏 mum farkı x/baraj • kanal %…" (aynı satır, yeni satır yok).
- Test (10.000 rastgele, 35'lik): sahte %3,1 (s281 %5,3; s282+eski kural %9,3); yakalama boz2 %88, boz5 %84.
  Tur testi (60 rastgele coin): sahte kayıt s283 5, s281 8; C5 OBO yakalandı (mum farkı 0,0/5,81, kanal %100).
  BTC: 1 sa QM 04:05 ✅; QM 04:10 ve 15 dk Boğa dikdörtgeni ❌ (rastlantı düzeyi).
- Hedef (🎯1–3) fiyat boyu kütüphanedeki formasyonun N mumundan ölçülür (esnek L değil) — KULLANICI KARARI (26 Ara): "formasyon fiyat ölçeği kütüphanedeki formasyona göre verilsin, diğeri zaten değişken" → böyle kalacak.

## 26Ara-s284 — Sıkı 2 = yalnız son 2 mum (S bandı kalktı)
- Kullanıcı: "S bandı zaten yok, kaldırmak lazım … deneyelim S bantsız, gerekirse en baştan musluktan yaparız elemeyi";
  "Sıkı 2'de eşleşen formasyondaki son 2 mum takip edilip ya elenir ya devama geçer". Futures-only ve kaplumbağa elemesi de var.
- 🔢 kayıtlarda Sıkı 2: eşleşmeden sonraki 1. ve 2. mumun toplam hareketi (2. mum kapanışı − 1. mum açılışı) formasyon yönündeyse Devam;
  değilse elenir ("Adım 2: son 2 mum formasyon yönünde değil (sıkı modda doğrulanmadı)" → iz/çöp türü "siki" aynı).
  Yeniden tarama / S bandı %90 / sıkı benzerlik YOK. Eski Sıkı 2: window.__SY_ESKI_S2=true. Musluk (Sıkı 1), Devam, hedef, bozulma AYNI.
- Simülasyon (izler, 9.626 musluğu geçen olay): Devam'a geçen 833 → 4.545; 2. mum kapanışından sonra adil yön testi %48 → %53.
  Yeni kuralda geçenlerin sonraki 8 mumda: 🎯1+ %29, bozuldu %9, açık %63.
- Test: node --check ✔; birim testi (sahte mumlar): yukarı giden LO → Devam ✔, aşağı giden LO → elendi (yeni sebep) ✔; tur testi C5 OBO ✔.

## 26 Ara — PLAN (yapılmadı): ilk müdahale noktası = sağ uç sabit kuralı
- Kullanıcı: "ilerde ilk buradan müdahale etmeye başlarız". Şu an: formasyonun son mumu = coinin son kapanmış mumu (zamanda sağ uç sabit;
  esneklik ±3 yalnız sol başta). Fiyatta sabit değil (pencere 0–100, kanal ±10 serbest). Sonuçlar birikince ilk bu kural ele alınacak.
- Ayrıca beklemede: elenenlerin takibini 8 → 24 muma çıkarma (kullanıcı: "kalsın şimdilik").

## 26 Ara — FİKİR (yapılmadı, test edilmedi): 🟦 sanal mum modeli — formasyon ölçüsünde esneme
- Kullanıcının fikri. Kütüphanedeki her ana mumun 4 yanına (üst, alt, sağ, sol) kendi boyunda, içi boş bir sanal kopya konur.
  Kopyalar mumun fitil uçlarına ve gövde kenarlarına değer. Eşleşmede her mum bu 4 sanal mumdan EN FAZLA 1 tanesini kullanabilir.
- Amaç: sabit bir esneme payı (±10 gibi) aramak ya da ona müdahale etmek değil; esnemeyi her mumun kendi ölçüsüne göre yapmak.
  Büyük mum daha çok, küçük mum daha az pay alır.
- Sağ ve sol kopyalar zaman payı anlamına gelir; bu zaten var (s283 DTW ±3). Yeni olan, üst ve alt kopyalar (fiyat payı = mumun kendi boyu).
- Kanal: iniş ve çıkış parçaları kütüphanedekiyle aynı; çizgiler mavi kopyaların uç noktalarından geçiyor.
  Siyah çizgi her mumda sol kopya, ana mum ve sağ kopyanın gövde ortalarından geçiyor (21 mum → 63 mum).
- Denenirse iki önlem: siyah çizginin yönü bozulmamalı; sanal mum kullanan mum sayısına bir sınır konmalı. Rastgele (sahte) testiyle ölçülmeli.
- KARAR (kullanıcı): şimdi test yok. İleride sorun ve karmaşa çok olursa bu model denenir.
- Çizimler (örnek: en kısa formasyon SH · QM 12-07 04:10, 21 mum): araclar/sanal_mum/1_sanal_mumlar.png,
  2_kanallar.png, 3_siyah_cizgi.png
- 26 Ara 07:43 TABLET BAŞLANGIÇ (s284, kullanıcı uyumadan önce): 5 dk turu, 5+15+30+1sa+4sa açık. Eşleşme 55 • Sıkı 19 • Devam 41 • Sonuç 163.
  Son tam tur 07:41 (140 coin, 2 dk, coin başı 0,7 sn, 6 coin bulundu). Ek tarama 101–200 kaplumbağasız 56–60/96. Kullanıcı kalkınca bununla karşılaştırılacak.
- 26 Ara 20:36 KARAR (kullanıcı): s284 sonrası akış açıldı (Devam 41→143, Sonuç 163→233). Veri birikince İLK ADIM = bozulanların (❌) ortak noktasını bulmak
  (hangi aşamada / kaçıncı mumda / hangi formasyon ve mum aralığında bozuluyor) ve kuralı tam o noktaya koymak. Formasyon ayıklama ve yeni kütüphane bundan sonra.
  Not: tablet hattı gist'i şifreli; analiz için kayıtları kullanıcı tabletten verecek.

## 27Ara-s285 — 📡 Tablet hattı (telefon): 📤 İndir düğmesi
- Kullanıcı: bozulanları analiz etmek için kayıtlar lazım; ekran görüntüsü çok uzun. "Tüm sekmelere: Sıkı, Devam, Sonuç".
- Telefonda (İzleyen) hat açıkken 🔄'nin altında tek düğme: "📤 İndir: Sıkı 1 n • Sıkı 2 n • Devam n • Sonuç n (toplam)".
  Seçili aralık süzgecine uyar (Tümü / 5 dk …). Dosya: hat_YYYYAAGG_SSDD_<aralık>.json → {surum, tarih, aralik, kpi(günlük sayılar), s1, s2, devam, sonuc}.
  iPhone'da paylaş menüsü açılır (navigator.share), olmazsa indirilir. Telefona yalnız bugün + dün kartları geldiği için dosyada da bu ikisi var.
- Başka değişiklik yok. Test: /tmp/s285t.py (sahte GitHub, gerçek şifreleme) → düğme + dosya doğru, hata yok.
- 27 Ara 03:30 ANALİZ (hat_20261227_0328_tumu.json, 🔢; bugün + dün): Sonuç 249 = 🎯3 27, ❌ 72, 🚫 150. Devam 142 (70'i 🎯1+'ya ulaşmış).
  1) ❌ 72'nin 20'si önce 🎯1 (18) / 🎯2 (2) gördü, sonra döndü → ❌ sayıldı. 🎯1'e ulaşan toplam 47/99 = %47 (ekrandaki ✅ oranı %27).
  2) 🎯1'i hiç görmeyen 52 ❌: 25'i 40+ mum sürünüp bozuldu; çoğu 🎯1 yolunun %0–50'sine gidip döndü. Bozulma hep "2 ters mum".
  3) Aralık (🎯1+/sonuçlanan): 5m 43/80, 15m 2/11, 30m 1/5, 1h 1/2, 4h 0/1 (büyük aralıklar az ve Devam'da bekliyor).
  4) Formasyon: LO · QM 12-07 02:50 en kötü (🎯3 1, ❌ 13); en iyi SH · QM 11-03 21:17 kısa (🎯3 7, 🎯1 sonra ❌ 5, ❌ 4). LO 16/41, SH 31/58 🎯1+.

## 27Ara-s286 — 🧭 SMC yapı yönü (BOS) eşiği: Sıkı 1 ve Sıkı 2 (yalnız 🔢)
- Kullanıcı: "Sıkı 1 veya Sıkı 2'de formasyona SMC çizilsin, uymazsa direkt elensin … hem Sıkı 1'e hem Sıkı 2'ye; Devam'da takip ederiz".
  LO ve SH için aynı kural, ters yön. Süre sınırı KONMAYACAK (kullanıcı: değişkenlik var).
- Kural: coinin kendi aralığında, kontrol mumuna kadar son 150 kapanmış mum (ayrı istek). Salınım tepe/dip = 3+3 mum fraktal.
  Kapanış son salınım tepesinin üstü → yapı ↑; son salınım dibinin altı → yapı ↓. SON kırılım formasyonun tersiyse ELENİR.
  Kırılım yoksa / veri gelmezse eleme yok.
- Sıkı 1: 1. tam mum kapanınca (Adım 1 geçişi) → sebep "Adım 1: 🧭 SMC yapı ters (son kırılım ↓/↑)". Kayıtta x.smc1 (1 / −1 / 0 / null).
- Sıkı 2: son 2 mum yöndeyse ayrıca SMC → sebep "Adım 2: 🧭 SMC yapı ters … sıkı modda doğrulanmadı". Kayıtta x.smc2.
- Elenenler eskisi gibi 📉 İzleme'de 8 mum takip edilir (elenmeseydi ne olurdu ölçülür). Puan kuralı aynı.
- Kapatmak için: window.__SY_SMC_YOK=true. Test: /tmp/smc_t.js (yukarı/aşağı/dönüş/düz doğru), /tmp/s286t.py (↑ yapı → Devam;
  ↓ yapı + LO → Sıkı 1'de SMC ile elendi; son 2 mum ters → eskisi gibi elendi; hata yok).

## 27Ara-s287 — 🔢 kütüphane: 3 uzun QM kısaltıldı (eskiler silindi)
- Kullanıcı: "Bu uzun formasyonları kısaltalım … eskileri silelim kafa karıştırmasın, yeni kısa olanları yükleyelim". Görsel onaylı: cizim/s287_uzun_kisaltma.png
- SH · QM 11-03 21:16 (75) → "SH · QM 11-03 21:16 kısa" (49, ilk 26 mum silindi) • LO · QM 12-07 02:48 (72) → "… kısa" (48, ilk 24)
  • LO · QM 11-03 21:18 (71) → "… kısa" (50, ilk 21). Kesimler kanal bölüm sınırında; sağ taraf, kanallar ve son 2 mum aynen.
  Kalan mumlar 0–100'e yeniden ölçeklendi; kanal çizgileri aynı dönüşümle (±14 koridor korunarak), bölüm no'ları 0'dan; sbBas kaydırıldı.
- Neden: 26 Ara verisi — uzunlar 🎯3 0 (21:16: ❌2, 21:18: ❌3, 02:48 tek eşleşme); 21:17 kısa (49) en iyi (🎯3 7).
- Eşikler yalnız bu 3'ü için yeniden (test/kalibre287.js; benzerlik 300.000 rastgele %0,05 / sıkı %0,01; DTW 30.000 rastgele %0,1):
  21:16 kısa .535/.594 DTW 9.31 • 21:18 kısa .575/.633 DTW 8.47 • 02:48 kısa .68/.721 DTW 6.98. Diğer 32 formasyon değişmedi. Toplam yine 35.
- Kontrol: gövdeler kendi kanalında %100 (son 2 hariç); kendini bulma mum farkı 0; gom.js --kontrol ✔; node --check ✔.
- Not: puan defterinde yeni adlar sıfırdan başlar. SIRADA: SMC penceresi 150 → 80 mum (kullanıcıyla konuşuldu, onay bekliyor).

## 27Ara-s288 — 🧭 SMC penceresi: Sıkı 1 = 80 mum, Sıkı 2 = 55 mum (s286'da 150)
- Kullanıcı: "Sıkı 1 80, Sıkı 2 55 … eleme sayısına göre değil, elimizde kalan verime göre hareket etmemiz lazım; önceliğimiz sonuçta verimi artırmak,
  uzun süreli formasyon yakalamak". Sıkı 1 = genel yapı (formasyonu aradığımız 80 mum), Sıkı 2 = yakın yapı (en uzun formasyon 55).
- Kural aynı (3+3 fraktal BOS, son kırılım ters → elenir; kırılım yok/veri yok → geçer). Test /tmp/s288t.py: istekler 80 ve 55 mum, sonuçlar s286 ile aynı, hata yok.
- Ölçü: yarın 📤 dosyası → geçenlerin ✅/❌ ve 🎯3 oranı; SMC ile elenenlerin 8 mum izi (elenmeseydi ne olurdu).

## 27Ara-s289 — 🧭 SMC üst zaman yapısı (HTF yönü) — Sıkı 1
- Kullanıcı: "1 ile 3 ideal, şu anda yapılabilir … madem SMC kullanıyoruz tam kullanmamız lazım; SMC için ideal ölçüyü kullanalım".
- Yukarıdan aşağı okuma: 5 dk → 1 sa, 15 dk → 4 sa, 30 dk → 4 sa, 1 sa → 1 gün, 4 sa → 1 gün. Üst zamanın son 80 KAPANMIŞ mumu, aynı BOS kuralı.
  Sıkı 1'de (kendi aralığı 80 mum geçtikten sonra) üst zamanın son kırılımı formasyonun tersiyse elenir:
  sebep "Adım 1: 🧭 SMC üst zaman (1 sa) yapı ters (son kırılım ↓)". Kayıtta x.smcU. Kırılım yok / veri yok → eleme yok. Kapatmak: window.__SY_SMC_UST_YOK=true.
- Test /tmp/s289t.py: üst zaman ↓ + LO → elendi; diğer 3 durum s288 ile aynı; istekler 1h/81; hata yok.
- 3. madde (kaplumbağa) için VERİ BULGUSU (26 Ara, 🔢): sürünüp bozulan 25 kaydın 13'ü zaten ek tarama (24 sa aralık ≥ %4, kaplumbağasız) listesinden
  → 24 sa aralık süzgeci işe yaramazdı. Asıl ayıran: 🎯 adımının fiyata oranı. Medyan: 🎯3 %0,78 • 🎯1 sonra ❌ %1,35 • ❌ %2,01.
  5 dk'da adım ≤ %1 olanlarda 🎯3 oranı %56 (hepsinde %32); 18/26 🎯3 kalır, 40/54 ❌ gider. Tek gün — karar kullanıcıda.
- 27 Ara 04:50 KARAR (kullanıcı): 3. madde (kaplumbağa / hedef adımı süzgeci) YAPILMAYACAK şimdilik — "elle manuel elenir, takipten çıkarız".

## 27Ara-s290 — kart önizlemesi: görsel kütüphanede yoksa 🔢 sayı kütüphanesinden çizilir
- Kullanıcı ekranı (05:54, telefon): 🔢 kartta "📚 Kütüphanedeki formasyon: SH · QM 11-03 21:15 — Bu formasyon kütüphanede bulunamadı".
  Sebep: önizleme yalnız bu cihazın GÖRSEL kütüphanesine bakıyordu; o cihazda o ad yok (s287 "… kısa" adları hiçbir görsel kütüphanede yok).
- Düzeltme: __kutuphaneOnizleme → önce görsel (eskisi gibi), yoksa SAYI_KUT çizimi (🔢 Sayı kütüphanesi bölümündeki çizimin aynısı). Eşleştirmeye dokunmaz.
- Test /tmp/s290t.py: görsel kütüphane boşken 21:15 ve 21:18 kısa → çizim; olmayan ad → yine "bulunamadı"; hata yok.
- 27 Ara 06:20 GÖZLEM (kullanıcı, ETH + BTC kartları): ikisi de 26 Ara 06:53 5 dk SH · Ayı flaması → 🎯1 ✓ 🎯2 ✓, sonra girişin üstüne döndü;
  bozulma sınırı %2 (kanal üstü) uzakta → 23 sa / 278 mumdur Devam'da. Kullanıcı: "5 dk'lık formasyonda 22 saati aşan bir süre sağlıklı değil — en önemli nokta burası";
  BTC + ETH aynı anda = aynı piyasa hareketi, sonucu etkiliyor. KARAR: kalsın, ne olacağına bakılacak (4. madde "yön doğru, tamamlanmadı" şimdilik yok).
- 28 Ara 02:40 ANALİZ (hat_20261228_0240_tumu.json, s290; 🔢): SMC kurallı kayıt (smc1 alanı olan, ilk 27 Ara 07:40) 211, eski 188.
  SMC eledi 107/211 (%51: kendi yapı 60, üst zaman 47); son 2 mum 21; musluk 3. Geçip sonuçlanan 50: 🎯3 16 (%32; 26 Ara %27) • 🎯1+ 27 (%54; 26 Ara %47).
  Gainers/losers hariç: 37 sonuçlanan, 🎯3 %35. Aynı yaşta adil kıyas (5 dk, en az 100 mum yaşamış): 🎯3 100 mum içinde %10 → %15,
  🎯1 %56 → %56, 🎯1 görmeden ❌ %23 → %33 (n=27, küçük). Aktif yeni 29 kayıttan 2'si 200+ mum (eski 63'ten 10) — yeni kayıtlar en çok 19 sa yaşında, kesin değil.
  EKSİK: elenenlerin 8 mumluk iz sonucu dosyada yok (izler kütüphanede) → "elenmeseydi ne olurdu" ölçülemedi. Sonuç: hafif iyileşme, kanıt değil; 1–2 gün daha.

## 28Ara-s291 — 🧭 BTC yapısı eşiği (Sıkı 1, yalnız 🔢)
- Kullanıcı: "BTC ile aynı yönde gidenler diye bir eleme … dk özelliğine göre BTC'nin SMC'si ile yakalananın SMC'sini eşleştirip ayrıma tabi tutmak …
  daha net tablo ve hızda düşme yoksa ideal". Dayanak (28 Ara analizi): SMC'li 16 🎯3'ün 12'si BTC ile aynı yönde ve hızlı (5–86 mum);
  BTC'ye ters 4'ü (CAP, TOWNS, RECALL, OGN) 10–18 saat süründü.
- Kural: Sıkı 1'de, kendi SMC (80) ve üst zaman geçtikten sonra, AYNI aralık ve AYNI kontrol mumunda BTCUSDT vadeli son 80 mum, aynı BOS kuralı.
  BTC son kırılımı formasyonun tersiyse elenir: "Adım 1: 🧭 BTC yapısı ters (BTC son kırılım ↓/↑)". Kayıtta x.smcB.
  Muaf: FG/FL (gainers/losers), BTCUSDT, ETHUSDT. BTC'de kırılım yok / veri yok → eleme yok. Kapatmak: window.__SY_SMC_BTC_YOK=true.
- Hız: aralık × mum başına TEK BTC isteği (önbellek, tüm coinler paylaşır). Test /tmp/s291t.py: BTC ↓ → LO elendi; FG muaf → Devam;
  diğerleri s289 ile aynı; BTC isteği 1 kez; hata yok.
- 28 Ara 03:24 KARAR (kullanıcı): ayrıntıda boğulmayalım; amaç daha başarılı olanları seçmek, olumlu elemeleri YAVAŞ YAVAŞ ekle. Elenenlerin iz ölçümü şimdilik YOK. Sıradaki aday süzgeç: 🎯 hedef adımı büyüklüğü (iki gündür ❌ ile 🎯3 arasında en net ayrım) — s291 sonucu görüldükten sonra.

## 28Ara-s292 — 📡 hat (telefon) 📒 Sonuç: 🚫 elenenler kartlarda gösterilmez
- Kullanıcı (ADA 15 dk LO · QM 02:50 kartı, "ELENDİ • puan yok (Adım 1)", 0 dk): "Bu kaydın sonuçta olmaması lazım değil mi".
- Sonuç düğmesindeki sayı ve kartlar yalnız 🎯 + ❌. 🚫 sayısı gün satırında kalır. 📤 dosyasında elenenler YİNE VAR (analiz için).
  Tabletin kendi ekranı zaten ayırıyordu (elenenler ayrı alt grup) — değişmedi.
- Test /tmp/s292t.py: elenen ADA kartı ekranda yok, Sonuç düğmesi elenenleri saymıyor, 📤 dosyasında var; hata yok.

## 28Ara-s293 — ana ekran 📒 Sonuç sayısı 🚫 elenenleri saymaz
- Kullanıcı: "sadece yanlış kayıtlar sonuçta görünmesin şimdilik, yeterli". Ana ekrandaki Sonuç düğmesi (ör. 416) elenenleri de sayıyordu → artık yalnız 🎯 + ❌.
  Gün satırlarında elenenler zaten ayrı ve kapalı alt başlıkta (s167), değişmedi; başarı % zaten elenenleri katmıyordu.
- Önerilip ŞİMDİLİK YAPILMAYANLAR (kullanıcı "yeterli"): karttaki eski "benzerlik % (eşik %)" yazısı → 📏 mum farkı; aynı coin aynı anda LO + SH → ikisini de ele.
- Test /tmp/s293t.py: 🎯1 + ❌1 + 🚫2 → Sonuç 2; hata yok.

## 28Ara-s294 — 📒 Sonuç kartları: 🎯1'e hiç değmeden bozulanlar gösterilmez
- Kullanıcı (1000PEPE LO · QM 02:50 ve GAINERS LO flama kartları, kademe 🎯1– 🎯2– 🎯3–): "fiyata değmeyen bozulan kayıt bunlar … sonuçta olmaması gerek".
  (Claude: bunlar Devam'a girmiş gerçek ❌, gizlemek başarıyı şişirir dedi; kullanıcı kararını korudu.)
- Gösterim: 📡 hat Sonuç kartları + sayısı ve ana ekran Sonuç sayısı = 🎯 + (🎯1+ alıp bozulan). Ana ekranda gün içinde ayrı, KAPALI alt başlık:
  "❌ Hedefe değmeden bozulanlar (n)" (s167'deki 🚫 alt başlığı gibi).
- DEĞİŞMEYEN (ölçüm dürüst kalsın): gün satırındaki ✅/❌/🚫 sayıları, başarı %, puan/kasa, 📤 dosyası.
- Test /tmp/s294t.py: hedef + 🎯1'li bozuldu görünür; 🎯1'siz bozuldu alt başlıkta; Sonuç sayısı 2; hata yok.

## 28Ara-s295 — 🏅 puan yalnız 🎯 değmelerinden: hiç değmeden bozulan −1 ALMAZ
- Kullanıcı: "Bu kayıtlar sonuçta elenmedi, Devam'da elendiği için sonuçta yer almamalı, Devam'da elenmişlerde kalmalı; puanlama yalnızca hedefe değenlerde olmalı.
  Sonuç kısmında 3 günlük veride 🎯1, 🎯2, 🎯3'e değenleri zamana göre sıralayacağız, sonuçlar tam çıkınca birkaç gün sonra; ona göre devam edeceğiz."
- puanOlaylar: "boz −1" kaldırıldı. Kalan: Sıkı 2 sonrası her 🎯 +1; Sıkı 2'de elenen kazandığını geri verir (net 0); Sıkı 1'de elenen 0.
  Defter "puanDefter5" — cihazdaki takip kayıtlarından yeniden kurulur (eski 4 bırakıldı). Kasadaki "Eksi" artık yalnız Sıkı 2 geri almaları.
- Test /tmp/s295t.py: hiç değmeden bozulan deftere yazılmıyor; hata yok.
- SIRADA (s296): ana ekran ve hat'ta "🧪 Devam'da elenenler" adıyla (s294'teki alt başlık). İLERİDE (birkaç gün sonra): 🎯1/🎯2/🎯3 değme süreleri sıralaması.

## 28Ara-s296 — 🧪❌ "Devam'da elenenler" (hedefe değmeden bozulanlar) Devam'ın altında
- Kullanıcı: "Devam'da elendiği için Devam'da elenmişlerde kalmalı".
- Ana ekran: 🧪 3. Devam bölümünün altında kapalı başlık "🧪❌ Devam'da elenenler • hedefe değmeden bozuldu (n)" (en çok 60 kart).
  s294'teki Sonuç içi alt başlık kaldırıldı (buraya taşındı). "📒 4. Sonuç (n)" başlık sayısı da 🚫 ve bunları saymaz.
- 📡 hat: 🧪 Devam sekmesinin altında aynı kapalı başlık (bugün + dün).
- DEĞİŞMEYEN: gün satırı ✅/❌/🚫, başarı %, 📤 dosyası. Puan: s295 (bunlar 0).
- Test /tmp/s296t.py (ana ekran) + /tmp/s296h.py (hat): başlık (1), açınca kart görünür, Sonuç 0; hata yok.
- 29 Ara 02:25 ANALİZ (3 dosya birleşik, tekrarsız 895 🔢 kayıt; 25 Ara 17:00 → 29 Ara 02:15). Sıkı geçen 419.
  DÖNEM KIYASI (sonuçlanan: 🎯3 % / hedefe değmeden ❌ %) — eski 214: %39 / %33 • SMC (s286–s290) 76: %46 / %34 • SMC+BTC (s291+, 28 Ara 03:30 sonrası) 55: %51 / %24.
  5 dk aynı yaş (ilk 100 mum): 🎯3 %10 → %33 → %48 • 🎯1 %56 → %67 → %91 • değmeden ❌ %23 → %28 → %3 (n = 133 / 60 / 33; küçük, piyasa günleri farklı).
  SÜRE (Sıkı 2'den sonra ortanca, mum): 5 dk 🎯1 22 / 🎯2 59 / 🎯3 100 • 15 dk 12 / 50 / 77 • 30 dk 10 / 38 / 60 • 1 sa 12 / 40 / 35.
  FORMASYON (🎯3 sayı, oran, ortanca dk): 21:17 kısa 19 %59 630 • Ayı flaması 17 %50 435 • Ayı bayrağı 15 %43 2480 (yavaş) • QM 04:08 11 %46 430
  • Alçalan üçgen 11 %52 615 • Ayı dikdörtgeni 11 %39 1800 • SH Simetrik üçgen 8 %67 940 • 21:16 kısa 7 %58 280. EN KÖTÜ: LO · QM 12-07 02:50 6/46 %13
  (en çok kayıt veren), SH · QM 11-03 21:15 2/14, Ters kahve fincanı 4/19, OBO 3/14 (çok yavaş). SH formasyonlar LO'dan belirgin iyi.

## 29Ara-s297 — 🏅 s295 GERİ ALINDI: hedefe hiç değmeden bozulan yine −1
- Kullanıcı: "Bozulan formasyonlar puan kaybetmesi lazım, neden kaybetmiyor, sonuca girmediği için mi?" → sebep s295 idi (gösterimle ilgisi yok).
  Yan etki görülmüştü: −1 yokken çok kayıt veren zayıf formasyon puan biriktiriyor (LO · QM 12-07 02:50: 39 puan / 46 kayıt = 0,85, 6. sıra).
- Kural (s279 ile aynı): Sıkı 2 sonrası her 🎯 +1 • 🎯1+ alıp bozulan kazandığını korur • 🎯1'e hiç değmeden bozulan −1 • Sıkı 2'de elenen net 0 • Sıkı 1'de elenen 0.
  Defter "puanDefter6" (cihazdaki kayıtlardan yeniden kurulur). Gösterim s296 gibi (🧪❌ Devam'da elenenler) — değişmedi.
- Test /tmp/s297t.py (kad=1 gerçek kayıt gibi): 🎯 → +, 🎯1'li bozulan +1, hiç değmeden bozulan −1; hata yok.
- AÇIK SORU (kullanıcıya soruldu): sıralama toplam puan yerine kayıt başına puan mı olsun?

## 29Ara-s298 — 🏅 Sıkı 2'de elenen de puan kaybeder (net −1)
- Kullanıcı: "Sıkı 1 hariç (iğne ile değen), Sıkı 2'de, Devam'da elenenler puan kaybetsin ki 100'den aşağı düşsün ve formasyon kendi kendine eksiye ya da aşağıya gelsin".
- Kural: Sıkı 1'de elenen 0 (musluk/iğne ve Sıkı 1 SMC elemeleri dahil) • Sıkı 2'de elenen NET −1 (Sıkı 1 değmeleri de geri alınır)
  • Devam'da hedefe hiç değmeden bozulan −1 • Sıkı 2 sonrası her 🎯 +1 • 🎯1+ alıp bozulan kazandığını korur. Defter "puanDefter7".
- Test /tmp/s298t.py: 🎯 +; 🎯1'li bozulan +1; değmeden bozulan −1; Sıkı 1'de 🎯1 değip Sıkı 2'de elenen +1 −2 = −1; Sıkı 1'de elenen yok; hata yok.

## 29Ara-s299 — 🏅 puan kuralı kullanıcının tarifiyle (s298 düzeltmesi)
- Kullanıcı: "Hedef 1'e Sıkı 1'de iğne değip 1 puan alan, Sıkı 2'de elenirse eksi puan alır, formasyon puanlaması 0 olur. Sıkı 2 ve Devam'da hedef 1 için 1,
  hedef 2 için 2, hedef 3 için 3 puan alır. Eğer hedefe Sıkı 2'de değmez elenirse −1, Devam'da elenirse −1 alır."
- Kural: Sıkı 1'de elenen 0 • Sıkı 1'de 🎯 değip Sıkı 2'de elenen NET 0 • Sıkı 2'de hiç değmeden elenen −1 • 🎯1 = 1, 🎯2 = 2, 🎯3 = 3 (toplam)
  • 🎯1+ alıp bozulan kazandığını korur • Devam'da hiç değmeden bozulan −1. Defter "puanDefter8".
- Test /tmp/s299t.py: Sıkı 1 değmeli Sıkı 2 elemesi +1 −1 = 0; değmeden Sıkı 2 elemesi −1; değmeden bozulan −1; Sıkı 1 elemesi yok; hata yok.

## 29Ara-s300 — 📡 hat sıralama: Sıkı 1, Sıkı 2, Devam'da en eski üstte
- Kullanıcı: "Tablete telefonla bağlandığımda Sıkı 1, Sıkı 2, Devam ve Sonuç'ta sıralama … açılışta en önce olanlar en başta görünsün".
- Sıkı 1 / Sıkı 2 / Devam: eşleşme zamanına göre EN ESKİ üstte. 📒 Sonuç: gün içinde en yeni biten üstte (açıkça sıralandı).
  Yalnız telefon (hat) görünümü; 📤 dosyası ve tabletin kendi ekranı değişmedi. Test /tmp/s300t.py: hata yok.

## 29Ara-s301 — tablet ekranı da aynı sıra: Sıkı 1, Sıkı 2, Devam'da en eski üstte
- Kullanıcı: "Tablet ve telefonda aynısı olsun; en son yakalanan en sonda, her yakalanan ilk sırada (yakalanma sırasıyla)".
- Tablet ana ekran: 🔒 Sıkı Adım 1 / Adım 2 ve 🧪 Devam → eşleşme zamanına göre EN ESKİ üstte, en yeni en altta.
  s171'deki "kütüphane sırasına göre" dizilim KALDIRILDI (kullanıcının yeni isteği). 🔭 Eşleşme (son 1 saat) ve 📒 Sonuç değişmedi.
- Test /tmp/s300y.py: Devam X2 (en eski) → X1 → X0; hata yok.

## 29Ara-s302 — 🔔 Sıkı 2'ye geçişte telefona tek ses (ntfy)
- Kullanıcı: "Tablet Sıkı 2'de bir formasyon bulunca telefona tek ses uyarı versin, çok detaya gerek yok, meşgulüz bakamıyoruz."
- Tablet: 🔢 kayıt Sıkı 1'i geçip Sıkı 2'ye girince POST https://ntfy.sh/<kanal>, gövde "🔒 Sıkı 2". En fazla dakikada 1. Kanal boşsa hiçbir şey gitmez.
- Kanal adı YALNIZ cihazda: localStorage "ntfyKanal" — 📡 Tablet hattı → ⚙️ Bağlantı → 📤 Gönderen formunda "ntfy kanal adı" + "🔔 Telefona deneme sesi gönder".
  KANAL ADI REPOYA / NOTLAR'A YAZILMAZ (site herkese açık). Telefon: ntfy uygulaması (App Store) → aynı kanala abone.
- Test /tmp/s302t.py: Sıkı 2'ye geçen kayıtta 1 POST ("🔒 Sıkı 2"), elenenlerde yok; hata yok. Kapatmak: kanal adını boşalt.
- 29Ara-s303: 🔔 deneme düğmesi gerçek sonucu gösterir ("✅ ntfy aldı (200)" / "⚠️ ntfy yanıtı: kod" / "⚠️ Gönderilemedi: hata"). İlk denemede telefona gelmedi
  (ntfy uygulamasında 0 bildirim) — s302 düğmesi isteği başlatıp sonucu beklemiyordu, sorunun yeri görülemiyordu.
- 29Ara-s304: tablette deneme "⚠️ Gönderilemedi: TypeError Failed to fetch" verdi (telefon tarafı sağlam: ntfy web'den gönderilen mesaj sesli geldi).
  ntfy gönderimi artık yanıt OKUNMADAN: önce navigator.sendBeacon (text/plain), olmazsa fetch mode:"no-cors". Deneme düğmesi "📨 Yola çıktı (beacon/no-cors)".
- 29Ara-s305: beacon "yola çıktı" ama ntfy'ye ulaşmadı (tablet tarayıcısı ntfy.sh'e çapraz POST'u engelliyor; ntfy web sayfasından elle gönderim çalışıyor).
  Gönderim artık ntfy'nin GET yayın adresiyle, resim isteği olarak: ntfy.sh/<kanal>/publish?message=…&priority=high (CORS gerekmez).
  Formda "Kanalı kontrol: ntfy.sh/<kanal>" bağlantısı (telefondaki kanalla aynı mı — l / I karışmasın). Kullanıcı: telefonda ses "çok az" → priority=high.

## 29Ara-s306 — 🔔 Sıkı 2 sesi SİTENİN KENDİSİNDEN (ntfy kaldırıldı)
- ntfy denemesi sonucu: tablet Chrome'dan ntfy.sh/<kanal>/publish → {"code":40399,"http":403,"error":"blocked","origin":"ntlb"} (ntfy.sh tarayıcı yayınını reddediyor);
  sitemizden POST "Failed to fetch". WhatsApp (CallMeBot) / Telegram / Line önerildi — kullanıcı: "uygulamalar çokça çalınıyor/kopyalanıyor, problem olacak şeylere girme".
  (Line Notify zaten 31 Mart 2025'te kapandı.)
- Şimdi: Web Audio ile tek "bip" (1046 Hz, 0,35 sn), dış servis YOK.
  • Tablet (tarayan): 🔢 kayıt Sıkı 2'ye girince bip (en fazla 30 sn'de 1).
  • Telefon (hat İzleyen): hat yenilenince yeni Sıkı 2 kaydı görünürse bip — yalnız sayfa + ekran açıkken (iPhone kısıtı; ilk dokunuştan sonra).
  • 📡 hat'ta "🔔 Sıkı 2 sesi: AÇIK/kapalı" + "▶️ Dene" (cihaz başına, localStorage "sikiSes"; varsayılan açık).
- ntfy formu, deneme düğmesi ve ntfy istekleri KALDIRILDI (ntfyKanal anahtarı artık okunmuyor). Test /tmp/s306t.py (tablet: Sıkı 2 → 1 bip, ntfy isteği yok)
  + /tmp/s306h.py (telefon: düğmeler var, Dene → bip); hata yok.
- 29 Ara 20:15 FİKİR (yapılmadı, kullanıcı: "elimizde kalsın, acelesi yok, gerekirse başka uygulamada"): 🔔 telefon kilitliyken bildirim için GitHub e-postası —
  repoda tek issue "🔔 Sıkı 2"; tablet Sıkı 2'de oraya "🔔" yorumu yazar (yalnız bu repo + Issues:yazma izinli ayrı ince anahtar, yalnız tablette);
  GitHub Settings → Notifications → Email → "Include your own updates" açık → Gmail/Mail sesi. Not: repo açık → yorumda coin/formasyon YAZILMAZ; ~1 dk gecikme.

## 29Ara-s307 — sıralama ters çevrildi: Sıkı 1 / Sıkı 2 / Devam'da EN YENİ üstte (tablet + telefon)
- Kullanıcı: "Tablet sıralaması tam tersi olması gerekiyor; en üstte ilkler (en yeni yakalanan), aşağı doğru eskiler". s300/s301'in tersi.
- Test /tmp/s300y.py: X0 (en yeni) → X1 → X2 (en eski); hata yok. Sonuç ve Eşleşme değişmedi (zaten en yeni üstte).

## 29Ara-s308 — 🐞 Başlangıç fiyatı tek kez okunur (ilk eşleşme); Devam'a geçişte DEĞİŞMEZ
- Kullanıcı (ARIA 5 dk SH · Ayı flaması: Başlangıç 0,1429 ama 🎯1 0,143 — üstte, LO tarafında): "site fiyatı en başta okuyor, SH veriyor ama hedef LO, büyük hata;
  fiyat tek seferde okunup formasyona göre belirlenmesi gerekiyor … sonuca kadar gidiyor, tekrar etmemesi gerekiyor".
- Sebep: 🎯1/2/3 ilk eşleşme fiyatından (r.bas.fiyat) hesaplanıyor, ama Devam'a geçişte x.fiyat canlı fiyatla YENİLENİYORDU. Arada fiyat formasyon yönünde
  yürüdüyse 🎯1 Başlangıç'ın ters tarafında kalıyor ve bedava ✓ (+1 puan) oluyordu. 3 günlük veride Sıkı geçen 419 kaydın 13'ü (BTC, ETH, ZKC, SKY, MON …);
  43 kayıtta arada %1+ yürüme (🎯1 olması gerekenden yakın).
- Düzeltme: Devam'a geçişte x.fiyat değişmez; o anki fiyat x.girisFiyat (bilgi). canliT de değişmez. Cihazdaki AKTİF kayıtlar ilk kayıtta (takipKaydet)
  bir kez düzeltilir: x.fiyat = x.ilkFiyat (eski değer x.girisFiyat'a), x.fiyatDuz=1. Biten kayıtlar ve puanlar geriye dönük değişmez.
- Test /tmp/s308t.py: Devam'a geçen kayıtta fiyat = ilkFiyat (1), girisFiyat = 1,012; diğer sonuçlar aynı; hata yok.
- Ayrıca görülen küçük yazı hatası (yapılmadı): "Adım 2 sıkı onay (2 mum ≈ 30 dk)" sabit — 5 dk'da ≈ 10 dk olmalı.
- 29Ara-s309: "Adım 2 sıkı onay (2 mum ≈ …)" süresi aralığa göre: 5 dk → 10 dk, 15 dk → 30 dk, 30 dk → 1 sa, 1 sa → 2 sa, 4 sa → 8 sa.
  Eski kayıtlardaki "≈ 30 dk" yazısı da ekranda düzeltilir. Test /tmp/s308t.py: 5 dk kayıt "≈ 10 dk"; hata yok.

## 30Ara-s310 — eşleşme görselinde 〰 S bandı + coin bandı + SİYAH ÇİZGİ çizilmez
- Kullanıcı (tablet görseli: kütüphane mumları + mor kanallar üstünde sarı/mavi bant ve siyah çizgi): "Hâlâ bazı grafiklerde çizgi var".
- S bandı s283'ten beri eşleşmede, s284'ten beri Sıkı 2'de yok → çizimi de kaldırıldı (tek yer: tarama/kart görseli, s243/s249/s251 bloğu).
  Kanal bantları (mor), mumlar ve alttaki ✓/↕/✗ aynen. Eski çizim için: window.__SY_S_CIZ=true. node --check ✔.

## 30Ara-s311 — 🧩 FORMASYON bölümü (Sıkı 2 ile Devam arası) + 🔔 zil Formasyon'a girişte
- Kullanıcı: "Devam'da çok formasyon sürünüyor ve fiyatın hiçbirine değmemiş … fiyata değmeden Devam'a geçmemesi lazım, Devam artık oluşmuş bir formasyonu
  anlatması gerekir"; "Sıkı 2'de yeni başlık olacak: Formasyon; zil formasyonda çalacak; fiyat ve formasyon son iki mumu bitiren burada bekleyecek".
- Akış: 🔒 Sıkı 1 → 🔒 Sıkı 2 → 🧩 Formasyon (Sıkı 2 geçti, 🎯1 henüz yok; 🔔 girişte zil) → 🧪 Devam (🎯1'e değdi) → 📒 Sonuç.
  Formasyon = AKTİF ve kademe 0 ve k1T yok. 🎯1'e değmeden bozulan "🧩❌ Formasyon'da elenenler" (eski "🧪❌ Devam'da elenenler", s296) — puan −1 (s297/s299 aynı).
- Ana ekran: 5 sekme (🔭 Eşleşme • 🔒 Sıkı • 🧩 Formasyon • 🧪 Devam • 📒 Sonuç), bölümler 3./4./5. 📡 hat: 5 sekme (Sıkı 1 • Sıkı 2 • 🧩 Formasyon • Devam • Sonuç);
  telefonda zil yeni 🧩 Formasyon kaydında. Ses düğmesi "🔔 Formasyon zili". KURALLAR (hedef, bozulma, puan) DEĞİŞMEDİ — yalnız bölüm ayrımı + zil anı.
- Test /tmp/s311z.py (ana ekran: siki 1 / form 1 / devam 1, Formasyon'da elenenler 1), /tmp/s311h.py (hat 5 sekme), /tmp/s306t.py (zil 1 kez); hata yok.
- 30 Ara 03:20 ANALİZ (4 dosya birleşik, 1.124 🔢 kayıt; 25 Ara 17:00 → 30 Ara 02:55). Dönem (sonuçlanan 🎯3 % / değmeden ❌ %; 5 dk ilk 100 mum: 🎯3 / 🎯1 / değmeden ❌):
  eski 217: %39 / %33; %10 / %56 / %23 • SMC 80: %49 / %32; %33 / %67 / %28 • SMC+BTC 129: %41 / %29; %39 / %79 / %18 (n=85).
  SMC+BTC: Sıkı geçen 174, 🎯1'e ulaşan 134 (%77, ortanca 9 mum) → 🧩 Formasyon'da bekleyen az (şu an 3). LO 39 → 🎯3 %33, SH 90 → %44.
  Formasyon (en az 4 sonuç): iyi — SH QM 21:16 kısa 10/15, 21:17 kısa 3/4, LO QM 04:05 4/6, SH QM 04:08 5/9; zayıf — Ayı bayrağı 1/8, SH QM 21:15 1/7,
  LO Simetrik üçgen 0/4, LO QM 02:50 1/5, Ters kahve fincanı 1/5.

## 30 Ara — s312 + s313 (kullanıcı: "Formasyonda fiyata değen ve Sıkı 2'yi geçenler duracak, zil burada çalacak" / "Formasyon Sıkı 2'nin altında olacak, Sıkı 2'nin içinde bir başlık")
- s312: Sıkı 2'yi geçip 🎯1'e henüz değmeyen → 🔒 Sıkı 2'de "🎯1 bekleniyor" (zil yok). 🎯1'e değince 🧩 Formasyon + 🔔 zil (kademeIsle n===1 ve AKTIF). Sıkı 2 geçişinde k1T zaten varsa zil geçişte. 🎯1'e değmeden bozulan → "🔒❌ Sıkı 2'de elenenler" (puan −1, kural aynı).
- s313: 🧩 Formasyon ayrı sekme değil; Sıkı 2 sekmesi/bölümünün içinde başlık (tablet + telefon). Sekmeler 4: Sıkı 1/Eşleşme, Sıkı 2, Devam, Sonuç.
- 🧪 Devam artık = 🎯2'ye değmiş aktif kayıtlar (🎯3/bozulma takibi). Puan kuralı değişmedi.

## 30 Ara — s314 (kullanıcı: "Formasyon başlığı Sıkı'nın içinde ayrı bölümdeyse bunları görmek gerekiyor")
- 🧩 Formasyon Sıkı sekmesinin EN ÜSTÜNE taşındı (tablet + telefon); kaydırmadan görünür.
- Sıkı sekme düğmesi: "toplam • 🧩N" (tablet ve telefon).

## 30 Ara — s315 (kullanıcı: "Eski Sıkı 1, eski Sıkı 2 olacak, eskisi gibi; formasyona ve fiyata değmeyenler Bekleme alanında duracak")
- 🧩 Formasyon kaldırıldı. Sıkı 1 / Sıkı 2 eski hâlinde (Adım 1 / Adım 2, kurallar aynı).
- Yeni ayrı alan ⏳ Bekleme: Sıkı 2'yi geçmiş, fiyatı 🎯1'e değmemiş aktif kayıtlar. Değmeden bozulan → "⏳❌ Bekleme'de elenenler" (puan −1, kural aynı).
- 🧪 Devam = 🎯1'e değmiş tüm aktif kayıtlar (eski hâli). 🔔 zil 🎯1'e değişte = Devam'a girişte (tablet + telefon; düğme "🔔 Devam zili").
- Sekmeler: tablet Eşleşme | Sıkı | ⏳ Bekleme | Devam | Sonuç; telefon Sıkı 1 | Sıkı 2 | ⏳ Bekleme | Devam | Sonuç.

## 30 Ara — s316 (kullanıcı: "Sıkı 2 / Bekleme butonları aynı büyüklükte olsun; basılan turuncu olsun")
- Telefon hat sekmeleri: 5 eşit sütun (minmax(0,1fr)), yazı 12px; seçili sekme turuncu (#ea580c) + beyaz çerçeve.
- Not: 📤 İndir dosyasında ⏳ Bekleme kayıtları yok (s1, s2, devam, sonuç) — kullanıcıya soruldu.

## 31 Ara — s317 (kullanıcı: "Buraya çizilen SMC'ye göre SMC sonucunu direkt grafikte okla göstermesi mümkün mü")
- 🧠 SMC grafiğinde son fiyatın yanında büyük ok: son yapı ↑ → yeşil "SMC ↑ LO", ↓ → kırmızı "SMC ↓ SH", kırılım yoksa gri "SMC yatay".
- Ok yönü tarafında yer yoksa fiyatın öbür tarafına çizilir (grafik dışına taşmaz). Yalnız çizim; SMC hesabı ve süzgeçler aynı.
- Test görüntüleri: araclar/smc_ok/s317_yukari.png, s317_asagi.png

## 2 Oca — FİKİRLER (yapılmadı, sadece not; kullanıcı: "şimdilik fikir")
- Hacim: tek başına süzgeç değil (hacim yön değil güç söyler; "eksi hacimde fiyat yukarı" = emilim olabilir). Önce 24 saatlik dilime / aynı saat ortalamasına göre normalleştirilmeli; ipucu olarak.
- Hacim profili (fiyata dayalı hacim, 24s dip–tepe arası): POC, yoğun (HVN) / boş (LVN) bölgeler. 🎯 boş bölgedeyse hızlı gider; giriş–🎯1 arasında yoğun bölge varsa takılır (Bekleme "kaplumbağa" sebebi olabilir). Binance mumlarından yaklaşık hesaplanabilir. SMC + BTC + formasyonla birlikte düşünülecek.
- Ayırt edici ipuçları (696 kayıt, tam unsur değil): formasyon boyu/hedef adımı ≤%1 → 🎯3 ~%60; 18–23 arası zayıf; gainers zayıf; benzerlik ayırt etmiyor. Zayıf formasyon kapatma: erken (5m SH QM 21:15 sonra toparlandı).
- Kullanıcı Bekleme'de 3 günü geçen 5m "kaplumbağaları" elle takipten çıkarıyor (puan/istatistiğe girmez).
