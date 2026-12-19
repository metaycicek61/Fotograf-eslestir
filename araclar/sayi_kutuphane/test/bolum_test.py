# 🔢 Sayı kütüphanesi bölümü: 20 kart, doğru ad/yön/mum sayısı, çizimdeki renkler = sayılar, kayıtlara yazmıyor
import os,json,threading,functools,http.server
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+"/../../..");C=os.environ.get("CIKTI","/tmp")
K=json.load(open(KOK+"/araclar/sayi_kutuphane/sayi_kutuphane_20.json"))["formasyonlar"]
h=open(KOK+"/Okuyucu.html",encoding="utf8").read().replace('<script src="perde.js"></script>','').replace('import { pipeline } from\n"https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.8.1";','const pipeline=null;').encode()
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def do_GET(s):
        if s.path.startswith("/Okuyucu.html"): s.send_response(200);s.send_header("Content-Type","text/html; charset=utf-8");s.end_headers();s.wfile.write(h)
        else: super().do_GET()
srv=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(H,directory=KOK));threading.Thread(target=srv.serve_forever,daemon=True).start();U="http://127.0.0.1:%d"%srv.server_port
with sync_playwright() as p:
    g=p.chromium.launch(executable_path="/usr/bin/google-chrome").new_page(viewport={"width":390,"height":844},device_scale_factor=2);er=[];g.on("pageerror",lambda e:er.append(str(e)))
    g.route("**/*",lambda r:r.continue_() if r.request.url.startswith((U,"blob:","data:")) else r.abort());g.goto(U+"/Okuyucu.html",wait_until="domcontentloaded");g.wait_for_timeout(2000)
    assert g.evaluate("document.querySelectorAll('[data-sayikut]').length")==0
    dep="JSON.stringify(Object.entries(localStorage).sort())";o=g.evaluate(dep);g.click("#sayiKutBaslik")
    r=g.evaluate('''()=>[...document.querySelectorAll('[data-sayikut]')].map(k=>{const c=k.querySelector('canvas'),x=c.getContext('2d'),F=SAYI_KUT.f.find(f=>f.ad===k.dataset.sayikut),n=F.mumlar.length,a=1048/n;
      return{ad:k.dataset.sayikut,yazi:k.innerText.replace(/\\s+/g,' '),renk:F.mumlar.map((m,i)=>{const d=x.getImageData(Math.round(16+a*(i+.5)),Math.round(20+(100-(m.o+m.c)/2)/100*502),1,1).data;return d[1]>d[0]?1:-1;})};})''')
    assert sorted(x["ad"] for x in r)==sorted(F["ad"] for F in K) and len(r)==20
    for x in r:
        F=next(f for f in K if f["ad"]==x["ad"]);assert x["yazi"]==F["ad"]+(" ▲ " if F["yon"]=="LO" else " ▼ ")+"%d mum"%len(F["mumlar"]),x;assert x["renk"]==[1 if m["c"]>=m["o"] else -1 for m in F["mumlar"]],x["ad"]
    assert g.evaluate("document.documentElement.scrollWidth<=innerWidth"),"yatay taşma"
    g.evaluate("document.getElementById('sayiKutCard').scrollIntoView()");g.wait_for_timeout(300);g.screenshot(path=C+"/s229_a.png")
    g.evaluate("document.querySelector('[data-sayikut*=\"Kahve\"] canvas').click()");g.wait_for_timeout(300);assert g.is_visible("#zoomView");g.screenshot(path=C+"/s229_b.png");g.click("#zoomClose")
    g.click("#sayiKutBaslik");assert g.evaluate("document.querySelectorAll('[data-sayikut]').length")==0;assert g.evaluate(dep)==o;assert not er,er
print("🔢 bölüm: 20 kart, ad/yön/mum sayısı/renkler sayılarla aynı, kayda yazmıyor ✔")
