/* 25Ara-s282: 35'lik kütüphane (yedek 25 Ara 03:43, hiç değiştirilmeden). Eşiği olan 25 formasyon AYNEN kalır (mumları aynı);
   yeni 10 formasyon kalibre.js yöntemiyle (rastgele coin %0,05 / sıkı %0,01). Coin 100 mum (en uzun formasyon 90). */
const fs=require("fs"),p=require("path"),M=require("../sayi_motor.js"),{rng,coin,TUR}=require("./veri.js");
const net3=(w,F)=>{const n=w.length,z=w[n-1];let d=z.c-w[n-3].o;if(Math.abs(d)<Math.abs(z.c-z.o)*.5)d=z.c-z.o;return (d>0?"LO":d<0?"SH":"")===F.yon;};
const E33=JSON.parse(fs.readFileSync(p.join(__dirname,"../sayi_esik_33.json")));
const T=JSON.parse(fs.readFileSync(p.join(__dirname,"../sayi_kutuphane_35.json"))).formasyonlar;
const K=T.filter(F=>!(F.ad in E33.esik));
const N=+process.argv[2]||500000,ORAN=.0005,SIKI=.0001,R=rng(20261225),P=K.map(()=>[]);
for(let c=0;c<N;c++){const m=coin(R,TUR[c%5],100);K.forEach((F,i)=>{const w=m.slice(-F.mumlar.length),o=M.olc(w,F);if(o&&net3(w,F)&&o.puan>.5)P[i].push(o.puan);});}
const esik={},sikiEsik={},al=(i,q)=>Math.ceil((P[i][Math.round(N*q)]||P[i][P[i].length-1]||.9)*1000)/1000;
T.forEach(F=>{if(F.ad in E33.esik){esik[F.ad]=E33.esik[F.ad];sikiEsik[F.ad]=E33.sikiEsik[F.ad];}});
K.forEach((F,i)=>{P[i].sort((a,b)=>b-a);esik[F.ad]=al(i,ORAN);sikiEsik[F.ad]=Math.max(esik[F.ad],al(i,SIKI));console.log(F.ad,P[i].length,esik[F.ad],sikiEsik[F.ad]);});
fs.writeFileSync(p.join(__dirname,"../sayi_esik_35.json"),JSON.stringify({surum:1,tur:"sayiEsik",rastgeleOran:ORAN,sikiOran:SIKI,ornek:"25 eski: s227/s263 • yeni 10: "+N+" (s282)",esik,sikiEsik},null,1)+"\n");
