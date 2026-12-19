/* Her formasyonun eşiğini rastgele veriyle bulur → ../sayi_esik_20.json
   esik (Eşleşme): rastgele bir coinin o formasyona (yön kuralı dahil) uyma ihtimali en çok 10.000'de 5.
   sikiEsik (Sıkı Adım 2): en çok 10.000'de 1. Kütüphane değişirse yeniden çalıştır. */
const fs=require("fs"),p=require("path"),M=require("../sayi_motor.js"),{rng,coin,TUR}=require("./veri.js");
const K=JSON.parse(fs.readFileSync(p.join(__dirname,"../sayi_kutuphane_20.json"))).formasyonlar;
const N=1000000,ORAN=.0005,SIKI=.0001,R=rng(20261219),P=K.map(()=>[]);
for(let c=0;c<N;c++){const m=coin(R,TUR[c%5],40);K.forEach((F,i)=>{const o=M.olc(m.slice(-F.mumlar.length),F);if(o&&o.yonUyum&&o.puan>.5)P[i].push(o.puan);});}
const esik={},sikiEsik={},al=(i,q)=>Math.ceil(P[i][Math.round(N*q)]*1000)/1000;K.forEach((F,i)=>{P[i].sort((a,b)=>b-a);esik[F.ad]=al(i,ORAN);sikiEsik[F.ad]=al(i,SIKI);});
fs.writeFileSync(p.join(__dirname,"../sayi_esik_20.json"),JSON.stringify({surum:1,tur:"sayiEsik",rastgeleOran:ORAN,sikiOran:SIKI,ornek:N,esik,sikiEsik},null,1)+"\n");
console.log(esik,sikiEsik);
