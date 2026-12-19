import sys,json
exec(open("/tmp/qm/hiz.py").read().split("with sync_playwright")[0].replace("sayfa,yedek=sys.argv[1],sys.argv[2]","yedek=sys.argv[1]"))
KRAL=["LO · QM 12-07 04:05","SH · QM 12-07 04:08","LO · Ters OBO","SH · OBO","LO · Boğa flaması","SH · Ayı flaması","LO · Düşen takoz"]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"]);pg=b.new_page();pg.set_default_timeout(120000)
    pg.route("**/*",h);errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.goto("file:///home/claude/test3/tsayi.html",wait_until="domcontentloaded");pg.wait_for_timeout(1500)
    pg.set_input_files("#yedekDosya",yedek);pg.wait_for_timeout(9000)
    out=pg.evaluate("""async K=>{const R=window.__R(),o={};for(const ad of K){const i=R.findIndex(r=>r.name===ad);if(i<0){o[ad]=null;continue;}
      const p=await window.__PR(R[i],i,false);const raw=p.sequence.raw;o[ad]={W:p.canvas.width,H:p.canvas.height,ornek:Object.keys(raw[0]||{}),
      mum:raw.map(c=>({x:c.x??c.cx??c.centerX,top:c.top,bottom:c.bottom,bodyTop:c.bodyTop,bodyBottom:c.bodyBottom,dir:c.direction}))};}return o;}""",KRAL)
    json.dump(out,open("/tmp/sayi/kral_ham.json","w"),ensure_ascii=False)
    for k,v in out.items(): print(k, None if not v else (len(v["mum"]),v["W"],v["H"],v["ornek"]))
    print("ERR",errs[:3])
