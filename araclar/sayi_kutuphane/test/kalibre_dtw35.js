/* s283: esnek mum sayısı (±3, DTW bant 3) mum farkı eşiği — 35'lik kütüphane, rastgele coinlerde %0,1 (1.000'de 1). */
const {dtwEn}=require("../dtw_esnek.js"),{rng,coin,TUR}=require("./veri.js"),fs=require("fs"),p=require("path");
const T=JSON.parse(fs.readFileSync(p.join(__dirname,"../sayi_kutuphane_35.json"))).formasyonlar;
const N=+process.argv[2]||30000,R=rng(77),D=T.map(()=>[]);
for(let c=0;c<N;c++){const m=coin(R,TUR[c%5],80);T.forEach((F,i)=>{const r=dtwEn(m,F.mumlar,3,3);if(r)D[i].push(r.d);});}
const QS=[.0005,.001,.002],esik={},tum={};T.forEach((F,i)=>{const a=D[i].sort((x,y)=>x-y);tum[F.ad]=QS.map(q=>+a[Math.floor(a.length*q)].toFixed(2));esik[F.ad]=tum[F.ad][1];});
fs.writeFileSync(p.join(__dirname,"../sayi_esik_dtw_35.json"),JSON.stringify({surum:1,tur:"sayiEsikDTW",oran:.001,esneklik:3,bant:3,ornek:N,esik,dizi:tum},null,1)+"\n");
console.log(Object.entries(esik).slice(0,6));
