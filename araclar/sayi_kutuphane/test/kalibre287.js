/* s287: kısaltılan 3 QM (… kısa) için eşikler — benzerlik (kalibre35b yöntemi) + DTW mum farkı (kalibre_dtw35 yöntemi). Diğerleri değişmez. */
const fs=require("fs"),p=require("path"),M=require("../sayi_motor.js"),{dtwEn}=require("../dtw_esnek.js"),{rng,coin,TUR}=require("./veri.js");
const YENI=JSON.parse(process.argv[3]||'["SH · QM 11-03 21:16 kısa","LO · QM 12-07 02:48 kısa","LO · QM 11-03 21:18 kısa"]');
const net3=(w,F)=>{const n=w.length,z=w[n-1];let d=z.c-w[n-3].o;if(Math.abs(d)<Math.abs(z.c-z.o)*.5)d=z.c-z.o;return (d>0?"LO":d<0?"SH":"")===F.yon;};
const K=JSON.parse(fs.readFileSync(p.join(__dirname,"../sayi_kutuphane_35.json"))).formasyonlar.filter(F=>YENI.includes(F.ad));
const N=+process.argv[2]||300000,ND=30000,ORAN=.0005,SIKI=.0001;
let R=rng(20261226);const P=K.map(()=>[]);
for(let c=0;c<N;c++){const m=coin(R,TUR[c%5],80);K.forEach((F,i)=>{const w=m.slice(-F.mumlar.length),o=M.olc(w,F);if(o&&net3(w,F)&&o.puan>.5)P[i].push(o.puan);});}
const al=(i,q)=>Math.ceil((P[i][Math.round(N*q)]||P[i][P[i].length-1]||.9)*1000)/1000;
R=rng(77);const D=K.map(()=>[]);
for(let c=0;c<ND;c++){const m=coin(R,TUR[c%5],80);K.forEach((F,i)=>{const r=dtwEn(m,F.mumlar,3,3);if(r)D[i].push(r.d);});}
const out={};K.forEach((F,i)=>{P[i].sort((a,b)=>b-a);const e=al(i,ORAN),s=Math.max(e,al(i,SIKI));const a=D[i].sort((x,y)=>x-y);
  out[F.ad]={esik:e,siki:s,dtw:+a[Math.floor(a.length*.001)].toFixed(2),dizi:[.0005,.001,.002].map(q=>+a[Math.floor(a.length*q)].toFixed(2))};});
console.log(JSON.stringify(out));
