/* Her formasyonun eşiğini rastgele veriyle bulur → ../sayi_esik_20.json
   esik (Eşleşme): rastgele bir coinin o formasyona (yön kuralı dahil) uyma ihtimali en çok 10.000'de 5.
   s228: eşikler SABİT — yön şartı olarak s227'deki "son 3 mum net yönü" burada kalır (net3). Yeni son-2-mum kuralıyla hesaplanırsa
   eşikler gevşer ve kuralın kazancı geri verilir. Son 2 mum kuralı motorda bunun ÜSTÜNE eklenen elemedir.
   sikiEsik (Sıkı Adım 2): en çok 10.000'de 1. Kütüphane değişirse yeniden çalıştır. */
const fs=require("fs"),p=require("path"),M=require("../sayi_motor.js"),{rng,coin,TUR}=require("./veri.js");
const net3=(w,F)=>{const n=w.length,z=w[n-1];let d=z.c-w[n-3].o;if(Math.abs(d)<Math.abs(z.c-z.o)*.5)d=z.c-z.o;return (d>0?"LO":d<0?"SH":"")===F.yon;};
const K=JSON.parse(fs.readFileSync(p.join(__dirname,"../sayi_kutuphane_20.json"))).formasyonlar;
const N=1000000,ORAN=.0005,SIKI=.0001,R=rng(20261219),P=K.map(()=>[]);
for(let c=0;c<N;c++){const m=coin(R,TUR[c%5],40);K.forEach((F,i)=>{const w=m.slice(-F.mumlar.length),o=M.olc(w,F);if(o&&net3(w,F)&&o.puan>.5)P[i].push(o.puan);});}
const esik={},sikiEsik={},al=(i,q)=>Math.ceil(P[i][Math.round(N*q)]*1000)/1000;K.forEach((F,i)=>{P[i].sort((a,b)=>b-a);esik[F.ad]=al(i,ORAN);sikiEsik[F.ad]=al(i,SIKI);});
fs.writeFileSync(p.join(__dirname,"../sayi_esik_20.json"),JSON.stringify({surum:1,tur:"sayiEsik",rastgeleOran:ORAN,sikiOran:SIKI,ornek:N,esik,sikiEsik},null,1)+"\n");
console.log(esik,sikiEsik);
