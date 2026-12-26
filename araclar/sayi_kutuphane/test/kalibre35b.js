/* s282: 35'lik kütüphane (v2). Mumları 33'tekiyle AYNI olanların eşiği aynen; değişen/yeni 17 formasyon kalibre.js yöntemiyle. */
const fs=require("fs"),p=require("path"),M=require("../sayi_motor.js"),{rng,coin,TUR}=require("./veri.js");
const net3=(w,F)=>{const n=w.length,z=w[n-1];let d=z.c-w[n-3].o;if(Math.abs(d)<Math.abs(z.c-z.o)*.5)d=z.c-z.o;return (d>0?"LO":d<0?"SH":"")===F.yon;};
const E33=JSON.parse(fs.readFileSync(p.join(__dirname,"../sayi_esik_33.json"))),K33=Object.fromEntries(JSON.parse(fs.readFileSync(p.join(__dirname,"../sayi_kutuphane_33.json"))).formasyonlar.map(F=>[F.ad,F]));
const T=JSON.parse(fs.readFileSync(p.join(__dirname,"../sayi_kutuphane_35.json"))).formasyonlar;
const ayni=F=>K33[F.ad]&&JSON.stringify(K33[F.ad].mumlar)===JSON.stringify(F.mumlar);
const K=T.filter(F=>!ayni(F));
const N=+process.argv[2]||300000,ORAN=.0005,SIKI=.0001,R=rng(20261226),P=K.map(()=>[]);
for(let c=0;c<N;c++){const m=coin(R,TUR[c%5],80);K.forEach((F,i)=>{const w=m.slice(-F.mumlar.length),o=M.olc(w,F);if(o&&net3(w,F)&&o.puan>.5)P[i].push(o.puan);});}
const esik={},sikiEsik={},al=(i,q)=>Math.ceil((P[i][Math.round(N*q)]||P[i][P[i].length-1]||.9)*1000)/1000;
T.forEach(F=>{if(ayni(F)){esik[F.ad]=E33.esik[F.ad];sikiEsik[F.ad]=E33.sikiEsik[F.ad];}});
K.forEach((F,i)=>{P[i].sort((a,b)=>b-a);esik[F.ad]=al(i,ORAN);sikiEsik[F.ad]=Math.max(esik[F.ad],al(i,SIKI));console.log(F.ad,F.mumlar.length,"eski",E33.esik[F.ad]||"-","yeni",esik[F.ad],sikiEsik[F.ad]);});
fs.writeFileSync(p.join(__dirname,"../sayi_esik_35.json"),JSON.stringify({surum:2,tur:"sayiEsik",rastgeleOran:ORAN,sikiOran:SIKI,ornek:"aynı 18: s227/s263 • değişen/yeni 17: "+N+" (s282)",esik,sikiEsik},null,1)+"\n");
