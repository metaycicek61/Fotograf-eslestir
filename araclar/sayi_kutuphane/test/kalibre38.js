/* 23Ara-s263: yeni 18 formasyonun eşikleri (kalibre.js ile aynı yöntem; 49 mumluk formasyonlar için coin 60 mum). İlk 20'nin eşikleri AYNEN kalır. */
const fs=require("fs"),p=require("path"),M=require("../sayi_motor.js"),{rng,coin,TUR}=require("./veri.js");
const net3=(w,F)=>{const n=w.length,z=w[n-1];let d=z.c-w[n-3].o;if(Math.abs(d)<Math.abs(z.c-z.o)*.5)d=z.c-z.o;return (d>0?"LO":d<0?"SH":"")===F.yon;};
const E20=JSON.parse(fs.readFileSync(p.join(__dirname,"../sayi_esik_20.json")));
const K=JSON.parse(fs.readFileSync(p.join(__dirname,"../sayi_kutuphane_38.json"))).formasyonlar.filter(F=>!(F.ad in E20.esik));
const N=+process.argv[2]||500000,ORAN=.0005,SIKI=.0001,R=rng(20261223),P=K.map(()=>[]);
for(let c=0;c<N;c++){const m=coin(R,TUR[c%5],60);K.forEach((F,i)=>{const w=m.slice(-F.mumlar.length),o=M.olc(w,F);if(o&&net3(w,F)&&o.puan>.5)P[i].push(o.puan);});}
const esik={...E20.esik},sikiEsik={...E20.sikiEsik},al=(i,q)=>Math.ceil((P[i][Math.round(N*q)]||P[i][P[i].length-1]||.9)*1000)/1000;
K.forEach((F,i)=>{P[i].sort((a,b)=>b-a);esik[F.ad]=al(i,ORAN);sikiEsik[F.ad]=Math.max(esik[F.ad],al(i,SIKI));console.log(F.ad,P[i].length,esik[F.ad],sikiEsik[F.ad]);});
fs.writeFileSync(p.join(__dirname,"../sayi_esik_38.json"),JSON.stringify({surum:1,tur:"sayiEsik",rastgeleOran:ORAN,sikiOran:SIKI,ornek:"ilk 20: 1000000 (s227) • yeni 18: "+N+" (s263)",esik,sikiEsik},null,1)+"\n");
