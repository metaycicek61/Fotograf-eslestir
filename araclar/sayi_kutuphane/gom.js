/* Motoru + formasyonları (s282: 35, yedek 25 Ara + yeni kanallar) + eşikleri Okuyucu.html'e gömer.  node gom.js  |  node gom.js --kontrol (dosyalarla aynı mı) */
const fs=require("fs"),p=require("path"),H=p.join(__dirname,"../../Okuyucu.html"),al=f=>fs.readFileSync(p.join(__dirname,f),"utf8");
const K=JSON.parse(al("sayi_kutuphane_35.json")).formasyonlar,E=JSON.parse(al("sayi_esik_35.json"));
for(const F of K)if(!(E.esik[F.ad]>0&&E.sikiEsik[F.ad]>=E.esik[F.ad]))throw new Error("eşik eksik: "+F.ad);
const veri="window.SAYI_KUT={f:[\n"+K.map(F=>JSON.stringify([F.ad,F.yon,E.esik[F.ad],E.sikiEsik[F.ad],F.mumlar.map(k=>[k.o,k.h,k.l,k.c]),F.kanal||null])).join(",\n")+"\n].map(([ad,yon,e,s,m,kn])=>({ad,yon,e,s,mumlar:m.map(([o,h,l,c])=>({o,h,l,c})),kanal:kn}))};\n"
 +"SAYI_KUT.esik=Object.fromEntries(SAYI_KUT.f.map(F=>[F.ad,F.e]));SAYI_KUT.sikiEsik=Object.fromEntries(SAYI_KUT.f.map(F=>[F.ad,F.s]));\n";
const B="/* SAYI_BAS — gom.js yazar, elle değiştirme */\n",S="/* SAYI_SON */",h=fs.readFileSync(H,"utf8"),a=h.indexOf(B),b=h.indexOf(S);
if(a<0||b<a)throw new Error("işaret yok");const y=h.slice(0,a)+B+al("sayi_motor.js")+veri+h.slice(b);
if(process.argv[2]==="--kontrol"){if(y!==h){console.error("FARKLI: gom.js çalıştır");process.exit(1);}console.log("gömülü motor = dosyalar ✔");}
else fs.writeFileSync(H,y);
