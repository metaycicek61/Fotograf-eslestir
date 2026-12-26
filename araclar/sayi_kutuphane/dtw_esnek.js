/* Esnek mum sayısı: coinin son L mumu (L = N-3 … N+3) formasyonun N mumuna zaman esnetmeli (DTW, ±3 bant) eşlenir. */
function dtwOlc(w,F,R){const L=w.length,N=F.length;let hi=-1e18,lo=1e18;for(const k of w){if(k.h>hi)hi=k.h;if(k.l<lo)lo=k.l;}const S=hi-lo;if(!(S>0))return null;
  const A=w.map(k=>[(k.o-lo)/S*100,(k.h-lo)/S*100,(k.l-lo)/S*100,(k.c-lo)/S*100]);
  const C=new Float64Array(L*N).fill(1e18),P=new Int32Array(L*N).fill(1e9),B=new Int8Array(L*N);
  for(let i=0;i<L;i++){const jc=i*(N-1)/Math.max(1,L-1);const j0=Math.max(0,Math.ceil(jc-R)),j1=Math.min(N-1,Math.floor(jc+R));
    for(let j=j0;j<=j1;j++){const f=F[j],a=A[i];const c=(Math.abs(a[0]-f.o)+Math.abs(a[1]-f.h)+Math.abs(a[2]-f.l)+Math.abs(a[3]-f.c))/4;
      let bc=0,bp=0,bb=0;if(i===0&&j===0){bc=0;bp=0;}else{bc=1e18;
        if(i>0&&j>0&&C[(i-1)*N+j-1]<1e17){const v=C[(i-1)*N+j-1];if(v<bc){bc=v;bp=P[(i-1)*N+j-1];bb=0;}}
        if(i>0&&C[(i-1)*N+j]<1e17){const v=C[(i-1)*N+j];if(v<bc){bc=v;bp=P[(i-1)*N+j];bb=1;}}
        if(j>0&&C[i*N+j-1]<1e17){const v=C[i*N+j-1];if(v<bc){bc=v;bp=P[i*N+j-1];bb=2;}}
        if(bc>=1e17)continue;}
      C[i*N+j]=bc+c;P[i*N+j]=bp+1;B[i*N+j]=bb;}}
  const t=C[L*N-1];if(t>=1e17)return null;
  const es=new Int32Array(L).fill(-1);let i=L-1,j=N-1;while(i>=0&&j>=0){es[i]=j;if(i===0&&j===0)break;const b=B[i*N+j];if(b===0){i--;j--;}else if(b===1)i--;else j--;}
  return {d:t/P[L*N-1],es,A};}
function dtwEn(m,F,R,E){const N=F.length;let en=null;for(let L=N-(E||3);L<=N+(E||3);L++){if(L<3||L>m.length)continue;const r=dtwOlc(m.slice(-L),F,R);if(r&&(!en||r.d<en.d)){en=r;en.L=L;}}return en;}
if(typeof module!=="undefined")module.exports={dtwOlc,dtwEn};else{window.dtwOlc=dtwOlc;window.dtwEn=dtwEn;}
