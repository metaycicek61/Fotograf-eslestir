# Uçtan uca: gerçek Okuyucu.html + sahte Binance + sahte saat. Tarama → Sıkı Adım 1/2 → Devam → Sonuç.
#  python3 zincir_test.py sayi            : 🔢 zinciri + "kütüphane/iz/Elenenler'e yazmıyor" kontrolü
#  python3 zincir_test.py gorsel eski.html : 🖼 yolu eski sürümle birebir aynı mı
import sys,json,os,subprocess,threading,functools,http.server
from playwright.sync_api import sync_playwright
B=os.path.dirname(os.path.abspath(__file__));KOK=os.path.abspath(B+"/../../..");MOD=sys.argv[1];CIKTI=os.environ.get("CIKTI","/tmp")
js='''const {rng,coin,TUR,boz}=require(%r);const K=JSON.parse(require("fs").readFileSync(%r)).formasyonlar;const R=rng(%d),o=[];
const devam=(m,yon,guc)=>{const r=Math.max(...m.slice(-30).map(k=>k.h))-Math.min(...m.slice(-30).map(k=>k.l));let p=m[m.length-1].c;for(let i=0;i<60;i++){const O=p;p=Math.max(p*.5,p+r*(yon*guc+.05*(R()-.5)));const f=r*.02*R();m.push({o:O,c:p,h:Math.max(O,p)+f,l:Math.min(O,p)-f});}return m;};
if(%s)for(let s=0;s<2;s++)K.forEach((F,i)=>o.push({ad:F.ad,s,m:(()=>{const m=boz(F,R,4,0),y=F.yon==="LO"?1:-1;if(s===0)return devam(m,y,.035);
  /* s=1: 3 mum kararsız, sonra ters */const r=Math.max(...m.slice(-30).map(k=>k.h))-Math.min(...m.slice(-30).map(k=>k.l));let p=m[79].c;for(let j=0;j<3;j++){const O=p;p+=r*y*.004;m.push({o:O,c:p,h:Math.max(O,p)+r*.003,l:Math.min(O,p)-r*.003});}return devam(m,-y,.06);})()}));
if(%s){const M=require(%r),E=JSON.parse(require("fs").readFileSync(%r));const SF=m=>[80,81,82].some(e=>M.eslestir(m.slice(0,e).map((k,i)=>({...k,t:i})),K,E.sikiEsik).uyan.length);
  let dn=0;while(o.length<50&&dn++<200000){const m=coin(R,TUR[dn%%5],82);const u=M.eslestir(m.slice(0,80),K,E.esik).uyan;if(u.length&&!SF(m))o.push({ad:u[0].ad,s:2,m:devam(m,1,.02)});}}
while(o.length<60){const m=coin(R,TUR[o.length%%5]);o.push({m:devam(m,R()<.5?1:-1,.04*R())});}
console.log(JSON.stringify(o));'''%(B+"/veri.js",B+"/../sayi_kutuphane_20.json",2026,"true" if MOD=="sayi" else "false","true" if MOD=="sayi" else "false",B+"/../sayi_motor.js",B+"/../sayi_esik_20.json")
C=json.loads(subprocess.check_output(["node","-e",js]))
INIT='''(()=>{const C=%s,IV=900000,T0=1797600000000;window.__of=80*IV+120000;const G=Date;const n=()=>T0+window.__of;
class D extends G{constructor(...a){if(a.length)super(...a);else super(n());}static now(){return n();}}window.Date=D;
localStorage.setItem("s165duzelt","0");localStorage.setItem("s168duzelt","0");["skorTohum1","skorTohum2","skorTohum3","adDuzelt1"].forEach(k=>localStorage.setItem(k,"1"));
window.WebSocket=class{constructor(){this.readyState=3;}close(){}};const F=window.fetch.bind(window);window.__istek=0;
const J=v=>Promise.resolve(new Response(JSON.stringify(v),{status:200,headers:{"Content-Type":"application/json"}}));
window.fetch=(u,o)=>{u=String(u);if(!/binance/.test(u))return F(u,o);window.__istek++;const q=new URL(u).searchParams;
 if(/ticker/.test(u))return J(C.map((c,i)=>({symbol:"C"+i+"XUSDT",openPrice:"1",lastPrice:"1.1",highPrice:"1.2",lowPrice:"1",quoteVolume:String(1e9-i)})));
 if(!/klines/.test(u))return Promise.reject(new Error("yok"));const c=C[+(/C(\\d+)X/.exec(q.get("symbol"))||[])[1]];if(!c)return J([]);
 let a=c.m.map((b,i)=>[T0+i*IV,""+b.o,""+b.h,""+b.l,""+b.c,"1",T0+(i+1)*IV-1]).filter(k=>k[0]<=n());
 /* açık mum: yalnız açılış fiyatı */a=a.map(k=>k[6]>=n()?[k[0],k[1],k[1],k[1],k[1],"1",k[6]]:k);
 const s=+q.get("startTime"),e=+q.get("endTime"),l=+q.get("limit")||500;if(e)a=a.filter(k=>k[0]<=e);if(s)a=a.filter(k=>k[0]>=s).slice(0,l);else a=a.slice(-l);return J(a);};})();'''%json.dumps(C)
def kos(dosya,src):
    h=open(dosya,encoding="utf8").read()
    def d(a,b):
        nonlocal h
        assert h.count(a)==1,a;h=h.replace(a,b)
    d('<script src="perde.js"></script>','');d('import { pipeline } from\n"https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.8.1";','const pipeline=null;')
    d('  aralikCiz();\n  ktCiz();\n})();','  aralikCiz();\n  ktCiz();\n  window.__T={ktTara,devamKontrol,kt,get takip(){return takip;},get cop(){return copKayit;},sekme:s=>{takipSekme=s;$("takipIcerik").style.display="block";sonucGunAcik.clear();takipCiz();},ac:k=>{ktAcik=k;ktCiz();},coinOku};\n})();')
    d('let extractor=null;','window.__REF=()=>references.map(r=>{const c=JSON.parse(JSON.stringify(r));delete c.src;delete c.hazir;return c;});window.__IZL=()=>IZ.liste;\nlet extractor=null;')
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(s,*a):pass
        def do_GET(s):
            if s.path.startswith("/Okuyucu.html"):
                v=h.encode();s.send_response(200);s.send_header("Content-Type","text/html; charset=utf-8");s.send_header("Content-Length",str(len(v)));s.end_headers();s.wfile.write(v)
            else: super().do_GET()
    srv=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(H,directory=KOK));threading.Thread(target=srv.serve_forever,daemon=True).start();U="http://127.0.0.1:%d"%srv.server_port
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path="/usr/bin/google-chrome");g=b.new_page(viewport={"width":390,"height":844},device_scale_factor=2);g.set_default_timeout(3000000);er=[];g.on("pageerror",lambda e:er.append(str(e)))
        g.route("**/*",lambda r:r.continue_() if r.request.url.startswith((U,"blob:","data:")) else r.abort())
        g.add_init_script(INIT);g.goto(U+"/Okuyucu.html",wait_until="domcontentloaded");g.wait_for_timeout(2500)
        g.evaluate("document.getElementById('klasikBtn').click()");g.wait_for_timeout(6000)
        g.evaluate("document.getElementById('veriIcerik').style.display='block'")
        if dosya.endswith("/Okuyucu.html"):
            assert g.evaluate("[...document.querySelectorAll('[data-kaynak]')].map(b=>b.dataset.kaynak+getComputedStyle(b).backgroundColor).join()")=="gorselrgb(14, 116, 144),sayirgb(55, 65, 81)","varsayılan 🖼 değil"
        if src=="sayi":
            g.evaluate("document.querySelector('[data-kaynak=sayi]').click()");assert g.evaluate("localStorage.getItem('eslKaynak')")=="sayi"
        once=g.evaluate("JSON.stringify([__REF(),__IZL(),__T.cop])")
        g.evaluate("async()=>{for(const k of [0,1,2])await __T.ktTara(k,null);}")
        r={"esles":g.evaluate("__T.takip.map(x=>({...x}))"),"uyan":g.evaluate("[0,1,2].map(k=>Object.values(__T.kt[k].sonuc).filter(r=>r.ok).map(r=>[r.coin,r.ad,r.skor,r.src||null]))")}
        if src=="sayi": g.evaluate("__T.ac(0)");g.wait_for_timeout(500);g.evaluate("document.getElementById('ktKademeler').scrollIntoView()");g.screenshot(path=CIKTI+"/s227_tarama.png")
        if src!="sayi": g.evaluate("__T.takip.slice(0,8).forEach(x=>{x.durum='izleniyor';})") # Devam/Sonuç yolu da karşılaştırılsın
        ad=[]
        for of in range(81,125):
            if 84<of<124 and of%4: continue
            g.evaluate("async o=>{window.__of=o*900000+120000;await __T.devamKontrol();}",of)
            ad.append(g.evaluate("(()=>{const s={};__T.takip.forEach(x=>{const k=x.durum+(x.durum==='elendi2'?':'+(x.sebep||'').slice(0,28):'');s[k]=(s[k]||0)+1;});return s;})()"))
            if of==83 and src=="sayi": g.evaluate("__T.sekme('devam')");g.wait_for_timeout(300);g.evaluate("document.getElementById('takipIcerik').scrollIntoView()");g.screenshot(path=CIKTI+"/s227_devam.png");g.evaluate("__T.sekme(null)")
        g.wait_for_timeout(500);g.evaluate("__T.sekme('sonuc')");r["metin"]=g.evaluate("document.getElementById('takipIcerik').innerText")
        if src=="sayi": g.evaluate("document.querySelector('[data-bolum=sonuc]').scrollIntoView()");g.screenshot(path=CIKTI+"/s227_sonuc.png")
        r.update(adim=ad,takip=g.evaluate("__T.takip"),ref=g.evaluate("__REF()"),iz=g.evaluate("__IZL()"),cop=g.evaluate("__T.cop"),once=once,son=g.evaluate("JSON.stringify([__REF(),__IZL(),__T.cop])"),er=er)
        if src=="sayi": # yedek: 🔢 etiketi korunur, birleştirmede çift olmaz
            r["yedek"]=g.evaluate("(()=>{const y=__takipYedek(),n=__T.takip.length,s=__takipBirlestir(y.takip,y.cop,Date.now());return [n,__T.takip.length,y.takip.every(x=>x.src==='sayi'),s];})()")
            # AI turu sürerken kaynak değişimi: tur baştan, yeni kaynakla
            g.evaluate("()=>{document.querySelector('[data-kaynak=gorsel]').click();document.querySelector('[data-oto=\"1\"]').click();}");g.wait_for_timeout(2500)
            v=g.evaluate("localStorage.getItem('eslKaynak')");g.evaluate("document.querySelector('[data-kaynak=sayi]').click()");g.wait_for_timeout(20000)
            r["gecis"]=[v,g.evaluate("[0,1,2].map(k=>Object.values(__T.kt[k].sonuc).map(q=>q.src||'gorsel').filter((x,i,a)=>a.indexOf(x)===i))")]
        b.close();return r
if MOD=="sayi":
    r=kos(KOK+"/Okuyucu.html","sayi");E=r["esles"]
    print("eşleşme:",len(E),"| hepsi src=sayi:",all(x.get("src")=="sayi" for x in E),"| hedefsiz:",[x["ad"] for x in E if x.get("yak") is None]);
    dogru=sum(any(x["sym"]=="C%dXUSDT"%i and x["ad"]==c["ad"] for x in E) for i,c in enumerate(C[:40]));print("formasyonlu 40 coinden bulunan:",dogru,"| formasyonsuz 20 coinden uyan:",sum(int(x["coin"][1:-1])>=50 for x in E))
    sn=[x for x in r["takip"] if 40<=int(x["coin"][1:-1])<50];print("sınırda benzeyen 10 coin:",len(sn),"eşleşti →",sorted({(x["durum"],x.get("sebep","")) for x in sn if x["durum"]=="elendi2"}));assert sn and all(x["durum"]=="elendi2" or x.get("erkenHedef") for x in sn)
    for i in range(len(r["adim"])): print("  kontrol",i+1,r["adim"][i])
    for s,t in ((0,"formasyon yönünde giden"),(1,"ters dönen")):
        q={}
        for x in r["takip"]:
            i=int(x["coin"][1:-1])
            if i<40 and C[i]["s"]==s: q[x["durum"]]=q.get(x["durum"],0)+1
        print("  ",t,q)
    assert all(x.get("src")=="sayi" for x in r["takip"]);assert r["once"]==r["son"],"KÜTÜPHANE/İZ/ELENENLER DEĞİŞTİ"
    assert not any(x.get("skorlandi") or x.get("puanVerildi") or x.get("izde") or x.get("izSon") for x in r["takip"]);print("kütüphane sayaçları, izler, Elenenler kaydı değişmedi ✔");assert "Genel karne" not in r["metin"];print("Genel karneye girmedi ✔");print("yedek",r["yedek"]);assert r["yedek"][0]==r["yedek"][1] and r["yedek"][2]
    print("AI açıkken geçiş:",r["gecis"]);assert r["gecis"][1][0]==["sayi"]
    print(r["metin"][:300]);assert not r["er"],r["er"]
else:
    a=kos(sys.argv[2],"gorsel");b=kos(KOK+"/Okuyucu.html","gorsel")
    for k in ("uyan","esles","adim","takip","ref","iz","cop","metin"): print(k,len(a[k]),"AYNI" if a[k]==b[k] else "FARKLI")
    print(a["adim"][-1],"| iz",len(a["iz"]),"| tespit",sum(r.get("tespit",0) for r in a["ref"]),"| sonuç",sum((r.get("sonucSay") or {}).get("t",0) for r in a["ref"]));print(a["er"],b["er"])
    assert all(a[k]==b[k] for k in ("uyan","esles","adim","takip","ref","iz","cop","metin"));print("🖼 yolu eski sürümle birebir aynı ✔")
