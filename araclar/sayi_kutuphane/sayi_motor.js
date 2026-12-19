/* 🔢 SAYI MOTORU (Adım 2) — resim yerine Binance mum sayılarıyla eşleştirme.
   s227'den beri Okuyucu.html'in İÇİNE gömülüdür (node gom.js yazar). Değişiklik BURADA yapılır, sonra gom.js çalıştırılır.
   Kurallar:
   - Yalnız SAĞ UÇ: son mumda biten, formasyonun mum sayısı (n) kadar mum alınır. Kaydırma yok.
   - Pencere kütüphane gibi 0–100'e ölçeklenir (0 = en düşük fitil, 100 = en yüksek fitil).
   - Benzerlik puanı = üç ölçünün ortalaması:
       konum   : gövde ortaları arasındaki ortalama fark (0 fark = 1, 25 puan fark = 0)
       sekil   : gövde ortalarının ilişkisi (korelasyon)
       hareket : 3 mumluk iniş/çıkışların ilişkisi (korelasyon)
   - EŞİK HER FORMASYONUN KENDİSİNE AİTTİR (sayi_esik_20.json). Tek ortak eşik yanlıştır: düz giden takoz/flama
     rastgele grafiğe, zikzaklı QM'den çok daha kolay benzer (s223 hatasının sayı karşılığı).
   - SON 2 MUM (s228, kullanıcının kuralı): grafiğin son 2 TAM mumu, formasyonun son 2 mumuyla aynı yönde olmalı (LO 🟢🟢, SH 🔴🔴).
     Eşleşme ve Sıkı'da aynı. Açılışı = kapanışı olan mum yön saymaz. Kırılım şartı yok. (Önceki "son 3 mum net yönü" kaldırıldı.)
   - Veri eksik/bozuksa tahmin yapılmaz: durum "veri". Eşiği olmayan formasyon eşleşmez: durum "esik yok". */
(function(kok){
  "use strict";
  function veriTamam(w){
    const ad=w.length>1?w[1].t-w[0].t:0;
    for(let i=0;i<w.length;i++){const k=w[i];
      if(!(isFinite(k.o)&&isFinite(k.h)&&isFinite(k.l)&&isFinite(k.c)&&k.l>0)||k.h<Math.max(k.o,k.c)||k.l>Math.min(k.o,k.c))return false;
      if(i&&k.t!=null&&k.t-w[i-1].t!==ad)return false;} /* eksik mum = zaman atlaması */
    return true;
  }
  function olcekle(w){
    let lo=Infinity,hi=-Infinity;
    for(const k of w){if(k.l<lo)lo=k.l;if(k.h>hi)hi=k.h;}
    if(!(hi>lo))return null;
    const s=100/(hi-lo);
    return w.map(k=>({o:(k.o-lo)*s,h:(k.h-lo)*s,l:(k.l-lo)*s,c:(k.c-lo)*s}));
  }
  function iliski(a,b){
    const n=a.length;let x=0,y=0,p=0,q=0,r=0;
    for(let i=0;i<n;i++){x+=a[i];y+=b[i];}x/=n;y/=n;
    for(let i=0;i<n;i++){const u=a[i]-x,v=b[i]-y;p+=u*v;q+=u*u;r+=v*v;}
    return q>0&&r>0?p/Math.sqrt(q*r):0;
  }
  const orta=w=>w.map(k=>(k.o+k.c)/2);
  const fark3=a=>{const d=[];for(let i=3;i<a.length;i++)d.push(a[i]-a[i-3]);return d;};
  const sinir=v=>Math.max(0,Math.min(1,v));
  const onbellek=new WeakMap();
  function hazirla(F){
    let H=onbellek.get(F);
    if(!H){const b=orta(olcekle(F.mumlar));H={b,db:fark3(b)};onbellek.set(F,H);}
    return H;
  }
  /* yalnız ölçüm: w = tam n mum */
  function olc(w,F){
    const g=olcekle(w);if(!g)return null;
    const H=hazirla(F),a=orta(g),n=a.length;
    let s=0,u=0;for(let i=0;i<n;i++){const d=Math.abs(a[i]-H.b[i]);s+=d;if(d<=15)u++;}
    const sapma=s/n,konum=sinir(1-sapma/25),sekil=sinir(iliski(a,H.b)),hareket=sinir(iliski(fark3(a),H.db));
    const yonu=k=>Math.sign(k.c-k.o),son2=[1,2].every(j=>{const y=yonu(w[n-j]);return y!==0&&y===yonu(F.mumlar[n-j]);});
    return{puan:(konum+sekil+hareket)/3,konum,sekil,hareket,sapma,dizilim:u/n,yonUyum:son2};
  }
  /* mumlar: eskiden yeniye kapanmış mumlar [{t,o,h,l,c}] ; formasyonlar: kütüphane ; esikler: {ad: eşik} */
  function eslestir(mumlar,formasyonlar,esikler){
    const N=mumlar.length;
    const hepsi=formasyonlar.map(F=>{
      const n=F.mumlar.length,r={ad:F.ad,yon:F.yon,n,gecti:false,puan:0};
      if(N<n)return{...r,durum:"az mum"};
      const w=mumlar.slice(N-n);
      if(!veriTamam(w))return{...r,durum:"veri"};
      const o=olc(w,F);if(!o)return{...r,durum:"veri"};
      const e=esikler[F.ad];
      const durum=!(e>0)?"esik yok":o.puan<e?"benzemiyor":!o.yonUyum?"son 2 mum ters":"uydu";
      /* bas/son: grafikte işaretlenecek bölüm (Adım 3) */
      return{...r,...o,esik:e,durum,gecti:durum==="uydu",bas:N-n,son:N-1,t0:w[0].t,t1:w[n-1].t};
    });
    /* sıra: eşiğini en çok aşan üstte (eşikler farklı olduğu için ham puanla sıralanmaz) */
    const pay=r=>(r.puan-r.esik)/(1-r.esik);
    const uyan=hepsi.filter(r=>r.gecti).sort((a,b)=>pay(b)-pay(a));
    return{uyan,hepsi};
  }
  const api={eslestir,olc,olcekle,veriTamam};
  if(typeof module!=="undefined"&&module.exports)module.exports=api;else kok.SAYI_MOTOR=api;
})(typeof window!=="undefined"?window:globalThis);
