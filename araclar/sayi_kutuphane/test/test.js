/* Motor testi: node test.js — eşik bulmada kullanılmayan tohumlarla */
const fs=require("fs"),p=require("path"),A=require("assert"),M=require("../sayi_motor.js"),{rng,coin,TUR,boz}=require("./veri.js");
const K=JSON.parse(fs.readFileSync(p.join(__dirname,"../sayi_kutuphane_20.json"))).formasyonlar;
const E=JSON.parse(fs.readFileSync(p.join(__dirname,"../sayi_esik_20.json"))).esik;
const es=m=>M.eslestir(m,K,E);
// 1) birebir aynı formasyon: kendisi birinci, puan 1, doğru bölüm; fiyat ölçeği önemsiz
for(const F of K)for(const k of [1e-6,1,900]){const on=coin(rng(3),"duz",80-F.n),son=on[on.length-1].c;
  const m=[...on.map(b=>({o:b.o/son*k*(500+F.mumlar[0].o),h:b.h/son*k*(500+F.mumlar[0].o),l:b.l/son*k*(500+F.mumlar[0].o),c:b.c/son*k*(500+F.mumlar[0].o)})),
    ...F.mumlar.map(b=>({o:k*(500+b.o),h:k*(500+Math.max(b.h,b.o,b.c)),l:k*(500+Math.min(b.l,b.o,b.c)),c:k*(500+b.c)}))].map((b,i)=>({...b,t:i*9e5}));
  const u=es(m).uyan;A(u.length&&u[0].ad===F.ad&&u[0].puan>.999&&u[0].bas===80-F.n&&u[0].son===79,F.ad+" "+JSON.stringify(u[0]));}
console.log("1 ✔ birebir 20/20 kendini buldu (3 fiyat ölçeği)");
// 2) kenar durumlar
const d=coin(rng(4),"duz");A(es(d.slice(-10)).hepsi.every(r=>r.durum==="az mum"));
A(es(d.map(b=>({...b,o:5,h:5,l:5,c:5}))).hepsi.every(r=>r.durum==="veri"));
A(es(d.filter((_,i)=>i!==70)).hepsi.every(r=>r.durum==="veri"));
A(es(d.map((b,i)=>i===75?{...b,c:NaN}:b)).hepsi.every(r=>r.durum==="veri"));
A(M.eslestir(d,K,{}).hepsi.every(r=>r.durum==="esik yok"&&!r.gecti));console.log("2 ✔ az mum / düz fiyat / eksik mum / bozuk sayı / eşiksiz → eşleşme yok");
// 2b) son 2 mum kuralı: formasyonun kendisi geçer; son iki mumdan biri ters ya da yönsüzse eşleşme yok (puan yüksek olsa da)
for(const F of K){const s=F.yon==="LO"?1:-1;A(F.mumlar.slice(-2).every(k=>Math.sign(k.c-k.o)===s),F.ad);
  const mk=()=>F.mumlar.map((b,i)=>({t:i,o:500+b.o,c:500+b.c,h:500+Math.max(b.h,b.o,b.c),l:500+Math.min(b.l,b.o,b.c)}));A(M.eslestir(mk(),[F],E).uyan.length===1);
  for(const j of [1,2])for(const yon of [0,-s]){const m=mk(),k=m[m.length-j];k.c=k.o+yon*.5;const r=M.eslestir(m,[F],E).hepsi[0];A(!r.gecti&&r.durum==="son 2 mum ters"||r.durum==="benzemiyor",F.ad+r.durum);}}
console.log("2b ✔ son 2 mum kuralı: 20/20 formasyon geçer, ters/yönsüz mum eler");
// 3) rastgele
const say={};let top=0,tn=0;const fs_={};
for(const t of TUR){const R=rng(777+t.length*13+t.charCodeAt(0)),N=20000;let u=0;for(let c=0;c<N;c++){const y=es(coin(R,t)).uyan;if(y.length)u++;y.forEach(r=>fs_[r.ad]=(fs_[r.ad]||0)+1);}say[t]=(100*u/N).toFixed(2)+"%";top+=u;tn+=N;}
console.log("3 rastgele coinde eşleşme:",say,"ortalama",(100*top/tn).toFixed(2)+"%","→ 140 coinde ~"+(140*top/tn).toFixed(1));
console.log("  en çok/az yanlış uyan:",Object.entries(fs_).sort((a,b)=>b[1]-a[1]).map(([k,v])=>k+" "+(v/tn*1e4).toFixed(1)).join(" | "),"(10.000'de)");
A(top/tn<.007);
// 4) kaba fiyat adımı (ucuz coin: pencere 12 fiyat basamağı)
{const R=rng(99);let u=0;for(let c=0;c<10000;c++){const m=coin(R,"duz"),lo=Math.min(...m.map(b=>b.l)),hi=Math.max(...m.map(b=>b.h)),q=(hi-lo)/12;const y=v=>Math.round(v/q)*q;
  if(es(m.map(b=>({t:b.t,o:y(b.o),h:y(b.h),l:y(b.l),c:y(b.c)}))).uyan.length)u++;}console.log("4 kaba fiyat adımlı rastgele:",(u/100).toFixed(2)+"%");A(u<200);}
// 5) bozulmuş formasyonu yakalama
const R5=rng(55);for(const [ad,s,w] of [["hafif (5 puan)",5,0],["orta (8 puan)",8,0],["sert (12 puan)",12,0],["hafif + biraz zaman kayması",5,.5],["orta + biraz zaman kayması",8,.5],["hafif + çok zaman kayması",5,1]]){
  let y=0,ilk=0,ters=0,n=0,kotu=[1,""];for(const F of K){let b=0;for(let q=0;q<500;q++){const u=es(boz(F,R5,s,w)).uyan;n++;if(u.some(r=>r.ad===F.ad)){y++;b++;}if(u[0]&&u[0].ad===F.ad)ilk++;if(u[0]&&u[0].yon!==F.yon)ters++;}if(b/500<kotu[0])kotu=[b/500,F.ad];}
  console.log("5",ad.padEnd(28),"yakalama %"+(100*y/n).toFixed(0),"birinci sırada %"+(100*ilk/n).toFixed(0),"ters yön %"+(100*ters/n).toFixed(2),"en zayıf",kotu[1],"%"+Math.round(kotu[0]*100));}
// 6) geç kalan tarama: formasyon k mum önce bitmiş
{const R=rng(66);for(const k of [1,2,4]){let y=0,n=0;for(const F of K)for(let q=0;q<100;q++){const m=boz(F,R,5,0),s=m[79],v=Math.abs(m[79].c-m[60].c)/30;let p_=s.c;for(let i=1;i<=k;i++){const o=p_;p_+=v*(R()-.5)*2;m.push({t:79+i,o,c:p_,h:Math.max(o,p_),l:Math.min(o,p_)});}n++;if(es(m.slice(-80)).uyan.some(r=>r.ad===F.ad))y++;}console.log("6 formasyon",k,"mum önce bitmişse yakalama %"+(100*y/n).toFixed(0));}}
{const m=coin(rng(8),"duz"),z=performance.now();for(let i=0;i<2000;i++)es(m);console.log("7 hız: coin başı",((performance.now()-z)/2000).toFixed(3),"ms");}
console.log("TAMAM");
