// tohumlu rastgele + test üreteçleri
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};}
const nrm=R=>Math.sqrt(-2*Math.log(1-R()))*Math.cos(6.283185307179586*R());
// tur: duz, kalin (t3), kume (GARCH), trend, donen (ortalamaya dönüş)
function coin(R,tur,N=80){const A=8;let p=100,vol=.004,e=0,mu=tur==="trend"?(R()<.5?-1:1)*.0015*R():0,m=[],x=0;
  for(let i=0;i<N;i++){const o=p;let hi=o,lo=o;
    if(tur==="kume"){vol=Math.sqrt(2e-6+.12*e*e+.75*vol*vol);e=0;}
    for(let j=0;j<A;j++){let z=nrm(R);if(tur==="kalin"){const c=(nrm(R)**2+nrm(R)**2+nrm(R)**2)/3;z=z/Math.sqrt(c)/1.73;}
      let d=mu/A+vol/Math.sqrt(A)*z;if(tur==="donen"){d-=.06/A*x;}x+=d;e+=d;p*=Math.exp(d);hi=Math.max(hi,p);lo=Math.min(lo,p);}
    m.push({t:i,o,h:hi,l:lo,c:p});}
  return m;}
const TUR=["duz","kalin","kume","trend","donen"];
// formasyonun bozulmuş hâli: s = kapanış gürültüsü (puan), w = zaman kayması (0..1)
function boz(F,R,s,w){const f=F.mumlar,n=f.length,c0=f[0].o;
  const map=[];{const a=w*(R()-.5)*2*n*.12,b=w*(R()-.5)*2*n*.08;for(let i=0;i<=n;i++){const u=i/n;map.push(Math.max(0,Math.min(n,i+a*Math.sin(Math.PI*u)+b*Math.sin(2*Math.PI*u))));}}
  const yol=[c0,...f.map(k=>k.c)],at=x=>{const i=Math.min(n-1,Math.floor(x));return yol[i]+(yol[i+1]-yol[i])*(x-i);};
  let q=0;const v=map.map(x=>{q=.5*q+Math.sqrt(.75)*nrm(R)*s;return at(x)+q;});
  const fit=f.reduce((a,k)=>a+(k.h-k.l)-Math.abs(k.c-k.o),0)/n/2;
  const out=[];for(let i=0;i<n;i++){const o=v[i],c=v[i+1];out.push({o,c,h:Math.max(o,c)+fit*2*R(),l:Math.min(o,c)-fit*2*R()});}
  const P=1+R()*50,k=P*(.0005+.002*R()); // gerçek fiyat ölçeği
  const on=coin(R,"duz",80-n),son=on[on.length-1].c,kk=(P+out[0].o*k)/son;
  return[...on.map(b=>({o:b.o*kk,h:b.h*kk,l:b.l*kk,c:b.c*kk})),...out.map(b=>({o:P+b.o*k,h:P+b.h*k,l:P+b.l*k,c:P+b.c*k}))].map((b,i)=>({...b,t:i}));}
module.exports={rng,nrm,coin,TUR,boz};
