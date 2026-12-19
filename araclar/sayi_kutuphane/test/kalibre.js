/* Her formasyonun eşiğini rastgele veriyle bulur → ../sayi_esik_20.json
   Kural: rastgele bir coinin o formasyona (yön kuralı dahil) uyma ihtimali en çok 10.000'de 5. Kütüphane değişirse yeniden çalıştır. */
const fs=require("fs"),p=require("path"),M=require("../sayi_motor.js"),{rng,coin,TUR}=require("./veri.js");
const K=JSON.parse(fs.readFileSync(p.join(__dirname,"../sayi_kutuphane_20.json"))).formasyonlar;
const N=200000,ORAN=.0005,R=rng(20261219),P=K.map(()=>[]);
for(let c=0;c<N;c++){const m=coin(R,TUR[c%5],40);K.forEach((F,i)=>{const o=M.olc(m.slice(-F.mumlar.length),F);if(o&&o.yonUyum&&o.puan>.5)P[i].push(o.puan);});}
const esik={};K.forEach((F,i)=>{P[i].sort((a,b)=>b-a);esik[F.ad]=Math.ceil(P[i][Math.round(N*ORAN)]*1000)/1000;});
fs.writeFileSync(p.join(__dirname,"../sayi_esik_20.json"),JSON.stringify({surum:1,tur:"sayiEsik",rastgeleOran:ORAN,ornek:N,esik},null,1)+"\n");
console.log(esik);
