/* 11Ara-s144 (kullanıcı): basit giriş perdesi — 4 haneli şifre. GERÇEK GÜVENLİK DEĞİLDİR (kod herkese açık);
   amaç linki bilen/aramada bulan sıradan kişinin siteyi kullanamaması. Şifre bir kez girilen cihaz hatırlanır (localStorage).
   Şifre koda açık yazılmaz, yalnız SHA-256 özeti durur. Şifreyi değiştirmek için özeti güncellemek yeter. */
(function(){
  var OZET="11d284a6c24831245068fa3b03c633f77e0ff02ed6abd2b3ec40c2932f8dd76a",TUZ="formasyon-perde-v1|",ANAHTAR="perdeGiris";
  try{if(localStorage.getItem(ANAHTAR)===OZET)return;}catch(e){}
  var gizle=document.createElement("style");gizle.id="perdeGizle";
  gizle.textContent="body>*:not(#perde){display:none!important}html,body{background:#000!important}";
  document.head.appendChild(gizle);
  function ozet(s){return crypto.subtle.digest("SHA-256",new TextEncoder().encode(s)).then(function(b){
    return Array.from(new Uint8Array(b)).map(function(x){return x.toString(16).padStart(2,"0");}).join("");});}
  function kur(){
    var p=document.createElement("div");p.id="perde";
    p.style.cssText="position:fixed;inset:0;z-index:2147483647;background:#000;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif";
    p.innerHTML='<div style="font-size:42px;margin-bottom:10px">🔒</div>'
      +'<div style="font-size:20px;font-weight:700;margin-bottom:18px">Giriş şifresi</div>'
      +'<input id="perdeSifre" type="password" inputmode="numeric" pattern="[0-9]*" maxlength="4" autocomplete="off" '
      +'style="width:170px;font-size:34px;letter-spacing:14px;text-align:center;padding:10px;border-radius:12px;border:2px solid #444;background:#111;color:#fff;outline:none">'
      +'<div id="perdeHata" style="height:22px;margin-top:12px;color:#f87171;font-size:15px"></div>';
    document.body.appendChild(p);
    var g=document.getElementById("perdeSifre"),h=document.getElementById("perdeHata");
    setTimeout(function(){try{g.focus();}catch(e){}},300);
    g.addEventListener("input",function(){
      g.value=g.value.replace(/\D/g,"").slice(0,4);h.textContent="";
      if(g.value.length<4)return;
      ozet(TUZ+g.value).then(function(o){
        if(o===OZET){try{localStorage.setItem(ANAHTAR,OZET);}catch(e){}p.remove();gizle.remove();}
        else{h.textContent="Şifre yanlış";g.value="";}
      }).catch(function(){h.textContent="Bu tarayıcı desteklemiyor";});
    });
  }
  if(document.body)kur();else document.addEventListener("DOMContentLoaded",kur);
})();
