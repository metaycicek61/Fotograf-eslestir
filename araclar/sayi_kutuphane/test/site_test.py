# Motoru GERÇEK Okuyucu.html içinde dener (yerel kopya, gizli tarayıcı; canlı siteye dokunmaz). Sahte Binance = rastgele coinler.
# Kullanım: python3 site_test.py [coin sayısı]   (depo kökü otomatik bulunur)
import sys,json,os,re,subprocess,tempfile,time,threading,functools,http.server
from playwright.sync_api import sync_playwright
B=os.path.dirname(os.path.abspath(__file__));KOK=os.path.abspath(B+"/../../..");N=int(sys.argv[1]) if len(sys.argv)>1 else 60
h=open(KOK+"/Okuyucu.html",encoding="utf8").read()
def degis(a,b):
    global h
    assert h.count(a)==1,(a,h.count(a));h=h.replace(a,b)
degis('<script src="perde.js"></script>','<script src="/araclar/sayi_kutuphane/sayi_motor.js"></script>')
degis('import { pipeline } from\n"https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.8.1";','const pipeline=null;') # kapalı AI modeli; testte ağ yok
degis('  let taraniyor=false;\n','  window.__tOku=coinOku;window.__tMum=async s=>kapanmis(await mumlar(s,true,false));\n  let taraniyor=false;\n')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def do_GET(s):
        if s.path.startswith("/Okuyucu.html"):
            v=h.encode();s.send_response(200);s.send_header("Content-Type","text/html; charset=utf-8");s.send_header("Content-Length",str(len(v)));s.end_headers();s.wfile.write(v)
        else: super().do_GET()
srv=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(H,directory=KOK));threading.Thread(target=srv.serve_forever,daemon=True).start()
U="http://127.0.0.1:%d"%srv.server_port
# coinler: R* rastgele, F* kütüphane formasyonunun hafif bozulmuş hâli
js='''const {rng,coin,TUR,boz}=require(%r);const K=JSON.parse(require("fs").readFileSync(%r)).formasyonlar;const R=rng(4242),o={};
for(let i=0;i<%d;i++)o["R"+i+"USDT"]={m:coin(R,TUR[i%%5])};K.forEach((F,i)=>o["F"+i+"USDT"]={ad:F.ad,m:boz(F,R,5,0)});console.log(JSON.stringify(o));'''%(B+"/veri.js",B+"/../sayi_kutuphane_20.json",N)
C=json.loads(subprocess.check_output(["node","-e",js]))
IV=900000;son=int(time.time()*1000)//IV*IV
def yonlendir(r):
    u=r.request.url
    if u.startswith(U): return r.continue_()
    m=re.search(r"klines\?symbol=(\w+)",u)
    if not m or m[1] not in C: return r.abort()
    k=C[m[1]]["m"];a=[[son-(80-i)*IV,*[repr(b[x]) for x in "ohlc"],"1",son-(79-i)*IV-1] for i,b in enumerate(k)]
    c=repr(k[-1]["c"]);a.append([son,c,c,c,c,"1",son+IV-1]);r.fulfill(json=a,headers={"Access-Control-Allow-Origin":"*"})
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");g=b.new_page();g.set_default_timeout(3000000);er=[];g.on("pageerror",lambda e:er.append(str(e)))
    g.route("**/*",yonlendir);g.goto(U+"/Okuyucu.html",wait_until="domcontentloaded");g.wait_for_timeout(2500)
    g.evaluate("document.getElementById('klasikBtn').click()");g.wait_for_timeout(8000)
    o=g.evaluate('''async adlar=>{const al=async y=>(await fetch("/araclar/sayi_kutuphane/"+y)).json();const K=(await al("sayi_kutuphane_20.json")).formasyonlar,E=(await al("sayi_esik_20.json")).esik;
      const o={};let ts=0,tg=0;for(const s of adlar){const m=await window.__tMum(s);let z=performance.now();const r=SAYI_MOTOR.eslestir(m,K,E);ts+=performance.now()-z;
        z=performance.now();const v=s[0]==="R"?await window.__tOku(s,false,false):null;if(v)tg+=performance.now()-z;
        o[s]={n:m.length,sayi:r.uyan.map(x=>[x.ad,+x.puan.toFixed(3),x.bas,x.son]),gorsel:v&&{ok:v.ok,ad:v.ad,skor:v.skor,hata:v.hata,et:v.etiket}};}
      return{o,ts,tg,ref:document.getElementById("status").textContent,top:document.getElementById("topMatches").children.length};}''',list(C))
    b.close()
O=o["o"];R=[v for k,v in O.items() if k[0]=="R"];F=[(C[k]["ad"],v) for k,v in O.items() if k[0]=="F"]
print("site okuması mum sayısı:",sorted({v["n"] for v in O.values()}),"| görselde karşılaştırılan formasyon:",o["top"])
print("rastgele %d coin → sayı motoru: %d uydu | bugünkü görsel eşleştirme (Eşleşme, normal mod): %d uydu, %d okunamadı"%(len(R),sum(bool(v["sayi"]) for v in R),sum(bool(v["gorsel"]["ok"]) for v in R),sum(bool(v["gorsel"]["hata"]) for v in R)))
print("formasyon yerleştirilmiş 20 coin → sayı motoru %d doğru"%sum(bool(v["sayi"]) and v["sayi"][0][0]==a for a,v in F),"| kaçan:",[a for a,v in F if not v["sayi"] or v["sayi"][0][0]!=a])
print("görsel okunamama sebepleri:",{v["gorsel"]["hata"] for v in R if v["gorsel"]["hata"]});print("süre: sayı %.2f ms/coin, görsel %.0f ms/coin"%(o["ts"]/len(O),o["tg"]/max(1,len(R))));print("sayfa hatası:",er[:3])
# aynı veri node'da da aynı sonucu vermeli
js2='const M=require(%r),f=require("fs"),C=JSON.parse(f.readFileSync(0)),K=JSON.parse(f.readFileSync(%r)).formasyonlar,E=JSON.parse(f.readFileSync(%r)).esik;const o={};for(const s in C)o[s]=M.eslestir(C[s].m,K,E).uyan.map(x=>[x.ad,+x.puan.toFixed(3),x.bas,x.son]);console.log(JSON.stringify(o))'%(B+"/../sayi_motor.js",B+"/../sayi_kutuphane_20.json",B+"/../sayi_esik_20.json")
n=json.loads(subprocess.run(["node","-e",js2],input=json.dumps(C),capture_output=True,text=True,check=True).stdout)
assert all(n[s]==O[s]["sayi"] for s in C);assert not er;print("site içi sonuç = node sonucu ✔")
