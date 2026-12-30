/* Göz eşleşmesi (Claude'un BTC örneklerindeki ölçü): pencere kendi en yüksek/en düşüğüyle 0–100; d = |O,H,L,C farkı| ortalaması.
   Rastgele coinlerde her formasyon için d dağılımı → %0,05 ve %1 yanlış alarm eşikleri. */
const fs=require("fs"),p=require("path"),{rng,coin,TUR}=require("./veri.js");
const T=JSON.parse(fs.readFileSync(p.join(__dirname,"../sayi_kutuphane_33.json"))).formasyonlar;
const N=+process.argv[2]||100000,R=rng(77),D=T.map(()=>[]);
function d(w,F){let hi=-1e18,lo=1e18;for(const k of w){if(k.h>hi)hi=k.h;if(k.l<lo)lo=k.l;}const S=(hi-lo)||1;let t=0;
  for(let i=0;i<w.length;i++){const k=w[i],f=F[i];t+=Math.abs((k.o-lo)/S*100-f.o)+Math.abs((k.h-lo)/S*100-f.h)+Math.abs((k.l-lo)/S*100-f.l)+Math.abs((k.c-lo)/S*100-f.c);}return t/(4*w.length);}
for(let c=0;c<N;c++){const m=coin(R,TUR[c%5],60);T.forEach((F,i)=>{if(F.mumlar.length<=60)D[i].push(d(m.slice(-F.mumlar.length),F.mumlar));});}
const q=(a,x)=>a[Math.floor(a.length*x)];const out={};
T.forEach((F,i)=>{const a=D[i].sort((x,y)=>x-y);if(!a.length)return;out[F.ad]=[+q(a,.0005).toFixed(1),+q(a,.01).toFixed(1),+q(a,.5).toFixed(1)];});
for(const ad of ["LO · QM 12-07 04:05","SH · QM 12-07 04:10","LO · Boğa dikdörtgeni"])console.log(ad,"eşik %0,05:",out[ad][0],"| %1:",out[ad][1],"| rastgele ortanca:",out[ad][2]);
fs.writeFileSync("/tmp/goz_esik.json",JSON.stringify(out));
