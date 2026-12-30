/* s285: sağ uç esnek (formasyon son 0/1/2 mum önce bitmiş olabilir) + sol baş esnek ±3 → en iyi fark; rastgelede 1.000'de 1. */
const {dtwEn}=require("../dtw_esnek.js"),{rng,coin,TUR}=require("./veri.js"),fs=require("fs"),p=require("path");
const T=JSON.parse(fs.readFileSync(p.join(__dirname,"../sayi_kutuphane_35.json"))).formasyonlar,G=2;
const N=+process.argv[2]||20000,R=rng(78),D=T.map(()=>[]);
for(let c=0;c<N;c++){const m=coin(R,TUR[c%5],82);T.forEach((F,i)=>{let b=null;for(let g=0;g<=G;g++){const r=dtwEn(m.slice(0,m.length-g),F.mumlar,3,3);if(r&&(b==null||r.d<b))b=r.d;}if(b!=null)D[i].push(b);});}
const esik={};T.forEach((F,i)=>{const a=D[i].sort((x,y)=>x-y);esik[F.ad]=+a[Math.floor(a.length*.001)].toFixed(2);});
fs.writeFileSync(p.join(__dirname,"../sayi_esik_dtw_35g.json"),JSON.stringify({surum:1,tur:"sayiEsikDTW",oran:.001,esneklik:3,bant:3,sagEsnek:G,ornek:N,esik},null,1)+"\n");
const E0=JSON.parse(fs.readFileSync(p.join(__dirname,"../sayi_esik_dtw_35.json"))).esik;console.log(Object.keys(esik).slice(0,5).map(k=>k+": "+E0[k]+" → "+esik[k]).join("\n"));
