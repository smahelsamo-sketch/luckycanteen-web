"""Generuje statický web Lucky Canteen (náhrada za WordPress/Mioweb).

python3 build.py  → index.html + podstránky v priečinkoch (rovnaké URL ako doteraz: /o-nas/, /denne-menu/ …)
Texty, poradie sekcií a fotky sú 1:1 zo súčasného luckycanteen.sk (28. 10. 2026) – NEMENIŤ (Samuel).
Vizuál od 16. 12. 2026 = nový brand manuál (Majo/FREELY 11. 12.): farby red #F94332, dark-green #12271E,
light-green #2F6950, dark-brown #352B2B, cream-white #E8E2DA; písmo Oswald (nadpisy) + Work Sans (text);
logo/symbol/polkruh/pattern v img/lc-*.svg. Positioning: „Kantína, ktorá ti praje“.
Denné menu = widget Menučka.sk; týždenné menu = obrázok img/tyzdenne-menu.jpg (vymeniť každý týždeň).
"""
from pathlib import Path

ROOT = Path(__file__).parent
OBJEDNAVKA = "https://luckycanteen.order.app.hd.digital/menus"
BOLT = "https://food.bolt.eu/sk-sk/326-bratislava/p/5782513-lucky-canteen-aircraft/"
BISTRO = "https://www.bistro.sk/restauracia/lucky-canteen-aircraft-new"
MENUCKA = "https://www.menucka.sk/widget/main/luckycanteen/weekmenu"

NAVIGACIA = "https://www.google.com/maps/dir/?api=1&destination=Lucky+Canteen%2C+Ivansk%C3%A1+cesta+30%2FB%2C+Bratislava"
NAV = [("", "Úvod"), ("o-nas/", "O nás"), ("denne-menu/", "Denné menu"), ("ranajkove-menu/", "Raňajkové menu"),
       ("kontakt/", "Kontakt"), (OBJEDNAVKA, "Online objednávka")]

RANAJKY_UVOD = [("Praženica s jarnou cibuľkou", "4.90€"), ("Volské oká", "4.90€"), ("Ham&eggs", "4.90€"),
                ("Back&eggs", "4.90€"), ("Omeleta so syrom", "4.90€")]
RANAJKY_VSETKY = RANAJKY_UVOD + [("Čoko proteínová ovsená kaša", "5,00€"), ("Chia puding", "3.50€")]

TORN_BOTTOM = "polygon(0 0,100% 0,100% 92%,93% 96%,85% 91%,76% 97%,66% 93%,57% 98%,46% 92%,37% 97%,27% 93%,17% 98%,8% 93%,0 97%)"
TORN_TOP = "polygon(0 4%,9% 0,19% 5%,29% 1%,39% 6%,50% 1%,61% 5%,71% 0,82% 5%,92% 1%,100% 4%,100% 100%,0 100%)"

CSS = f"""
:root{{--black:#12271E;--green:#12271E;--lgreen:#2F6950;--brown:#352B2B;--cream:#E8E2DA;--cream-l:#E8E2DA;--red:#F94332;--red-dark:#352B2B;--white:#E8E2DA;--line:rgba(53,43,43,.2);--muted:#352B2B;--sp:96px;--sp-m:60px}}
*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}
body{{margin:0;background:var(--white);color:var(--black);font-family:'Work Sans',system-ui,sans-serif;font-size:16px;line-height:1.7;color:var(--brown)}}
img{{max-width:100%;display:block}}a{{color:var(--red)}}
.wrap{{max-width:1080px;margin:0 auto;padding:0 20px}}
h1,h2,h3{{font-family:'Oswald',sans-serif;font-weight:500;color:inherit;line-height:1.15;margin:0 0 18px}}
header{{position:absolute;top:0;left:0;right:0;z-index:20}}
header .wrap{{max-width:1200px;display:flex;align-items:center;justify-content:space-between;gap:16px;padding-top:14px;padding-bottom:14px}}
header .logo img{{height:84px;width:auto}}
nav{{display:flex;flex-wrap:wrap;gap:6px 22px;align-items:center;justify-content:flex-end}}
nav a{{color:var(--cream);text-decoration:none;font-family:'Oswald',sans-serif;text-transform:uppercase;font-size:13px;letter-spacing:.03em;padding-bottom:3px;border-bottom:2px solid transparent}}
nav a:hover,nav a[aria-current]{{border-bottom-color:var(--red)}}
nav a.nav-cta{{background:var(--red);border:0;padding:8px 16px;border-radius:999px;font-weight:500;box-shadow:0 4px 14px rgba(249,67,50,.45)}}nav a.nav-cta:hover{{background:var(--red-dark)}}
nav a.nav-ext{{opacity:.75}}
.menu-toggle{{display:none;background:none;border:1.5px solid var(--cream);border-radius:999px;color:var(--cream);font-family:'Oswald',sans-serif;padding:6px 12px;cursor:pointer}}
.hero{{position:relative;color:var(--cream);text-align:center;background:linear-gradient(rgba(18,39,30,.72),rgba(18,39,30,.72)),url(IMG/hero.jpg) center/cover;padding:170px 0 var(--sp)}}
.hero.sub{{padding:180px 0 var(--sp)}}
.hero h1{{font-size:clamp(34px,6vw,62px);text-transform:none}}
.hero p{{max-width:880px;margin:0 auto 26px;font-size:15px}}
.btn{{display:inline-block;font-family:'Oswald',sans-serif;text-transform:uppercase;text-decoration:none;font-size:17px;padding:12px 30px;border:2px solid currentColor;border-radius:999px;color:var(--green);background:transparent;transition:background .15s,color .15s,border-color .15s}}
.btn:hover{{background:var(--red);border-color:var(--red);color:var(--cream)}}
.hero .btn{{color:var(--cream);margin:8px}}
.btn.red{{background:var(--red);border-color:var(--red);color:var(--cream)}}.btn.red:hover{{background:var(--red-dark)}}
.order{{max-width:520px;margin:6px auto 0}}
.hero .order-label{{font-family:'Oswald',sans-serif;text-transform:uppercase;letter-spacing:.08em;font-size:15px;margin:4px 0 10px;opacity:.85}}
.obtn{{border-radius:999px;display:flex;align-items:center;justify-content:center;font-family:'Oswald',sans-serif;text-transform:uppercase;text-decoration:none;font-size:17px;line-height:1.3;padding:13px 18px;border:2px solid var(--cream);color:var(--cream);transition:background .15s,border-color .15s,color .15s}}
.obtn b{{font-weight:500;margin-left:.3em}}.obtn span{{margin-right:10px}}
.obtn.main{{background:var(--red);border-color:var(--red);font-size:21px;padding:17px 18px;box-shadow:0 8px 26px rgba(249,67,50,.5);animation:lcpulse 2.4s ease-in-out infinite}}
@keyframes lcpulse{{0%,100%{{box-shadow:0 8px 26px rgba(249,67,50,.45)}}50%{{box-shadow:0 8px 34px rgba(249,67,50,.85)}}}}
@media (prefers-reduced-motion:reduce){{.obtn.main{{animation:none}}}}.obtn.main:hover{{background:var(--red-dark);border-color:var(--red-dark)}}
.order-row{{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:10px}}
.obtn.bolt:hover{{background:var(--lgreen);border-color:var(--lgreen);color:var(--cream)}}.obtn.bistro:hover{{background:var(--cream);color:var(--green)}}
@media (max-width:560px){{.order-row{{grid-template-columns:1fr}}}}
section{{padding:var(--sp) 0}}
.title{{font-size:clamp(30px,4.5vw,44px);text-transform:uppercase;text-align:center;color:var(--green)}}
.hl{{position:relative;display:inline-block;white-space:nowrap}}.hl .ul{{position:absolute;left:50%;top:calc(100% + .02em);height:.36em;width:auto;transform:translateX(-50%);overflow:visible;pointer-events:none}}.hl .ul path{{fill:var(--red);transform-box:fill-box;transform-origin:50% 0;transform:scaleY(0);opacity:0;transition:transform .5s cubic-bezier(.34,1.45,.5,1),opacity .25s}}.hl.in .ul path{{transform:none;opacity:1}}.title,.hero h1,.contact-box h2{{padding-bottom:.55em}}.title:has(.hl),.hero h1:has(.hl){{line-height:1.5}}@media (prefers-reduced-motion:reduce){{.hl .ul path{{transition:none;transform:none;opacity:1}}}}
.grid2{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:40px;align-items:center}}
.center{{text-align:center}}
.menu-list{{list-style:none;padding:0;margin:0}}
.menu-list li{{display:flex;justify-content:space-between;gap:16px;padding:12px 12px;border-bottom:1px solid var(--line);font-family:'Oswald',sans-serif;font-size:18px;color:var(--green)}}.menu-list li span:last-child{{color:var(--red);white-space:nowrap}}
.black,.kde,.wframe{{position:relative;isolation:isolate;overflow:hidden}}.black::before,.kde::before,.wframe::before{{content:"";position:absolute;inset:-260px;z-index:-1;background:url(IMG/lc-pattern-cream.svg) 0 0/520px;opacity:.1}}.pk{{position:absolute;z-index:-1;width:46px;height:46px;background:url(IMG/lc-kruzok-cream.svg) center/contain no-repeat;opacity:0;animation:lcpk 9s ease-in-out infinite;pointer-events:none}}.pk.b{{animation-delay:3s}}.pk.c{{animation-delay:6s}}@keyframes lcpk{{0%,100%{{opacity:0;transform:scale(.6)}}12%,40%{{opacity:.55;transform:scale(1)}}55%{{opacity:0;transform:scale(.6)}}}}@media (max-width:760px){{.pk{{width:32px;height:32px}}}}@media (prefers-reduced-motion:reduce){{.pk{{animation:none;opacity:.35;transform:none}}}}.black{{background:var(--green);color:var(--cream);padding:var(--sp) 0}}
.photos{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:36px;align-items:center}}
.photos img{{width:100%;aspect-ratio:16/11;object-fit:cover}}
.photos img:nth-child(2){{aspect-ratio:16/13}}
.widget{{max-width:950px;margin:0 auto;box-shadow:0 2px 18px rgba(18,39,30,.12);border-radius:14px;overflow:hidden}}
iframe.menucka{{width:100%;min-height:950px;border:0;background:var(--cream);display:block}}
.weekly{{width:100%;max-width:970px;height:auto;margin:40px auto 0}}
.lead{{max-width:820px;margin:0 auto;text-align:center}}
.contact-band{{position:relative;background:linear-gradient(rgba(18,39,30,.6),rgba(18,39,30,.6)),url(IMG/foto6.jpg) center/cover;padding:var(--sp) 20px}}
.contact-box{{background:var(--cream-l);border-radius:22px;max-width:470px;margin:0 auto;padding:40px 30px;text-align:center}}
.contact-box h2{{font-size:42px;text-transform:uppercase}}
.contact-box .big{{display:block;overflow-wrap:anywhere;font-family:'Oswald',sans-serif;font-size:clamp(22px,4vw,36px);color:var(--green);margin-top:16px}}
.contact-box .ico{{color:var(--red)}}
.text h2{{font-size:clamp(26px,3.6vw,34px);text-align:center;margin-top:34px}}
.text p{{max-width:820px;margin:0 auto 14px;text-align:center}}
footer{{background:var(--brown);color:var(--cream);padding:var(--sp-m) 0 24px}}
footer .cols{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:30px}}
footer h3{{font-size:20px;text-transform:uppercase;margin-bottom:10px}}
footer a{{color:var(--cream)}}footer h3{{color:var(--red)}}footer small{{display:block;text-align:center;margin-top:40px;color:var(--cream);opacity:.7}}
footer .flogo{{height:70px;width:auto;margin-bottom:26px}}
.sticky-order{{position:fixed;right:18px;bottom:18px;z-index:30;font-size:18px;padding:13px 26px;box-shadow:0 8px 24px rgba(249,67,50,.55)}}
.popup{{position:fixed;top:0;left:0;width:100%;height:100%;background:rgba(18,39,30,.7);display:none;align-items:center;justify-content:center;z-index:40;padding:16px}}
.popup.open{{display:flex}}
.popup .box{{background:var(--cream-l);border-radius:18px;overflow:hidden;max-width:420px;width:100%;margin:0 auto;text-align:center;position:relative}}
.popup .box img{{width:100%;aspect-ratio:16/10;object-fit:cover}}
.popup .box h2{{font-size:34px;text-transform:uppercase;margin:24px 0 16px}}
.popup .box .btn{{margin-bottom:28px}}
.popup .close{{position:absolute;top:6px;right:10px;background:none;border:0;color:var(--cream);font-size:30px;cursor:pointer;text-shadow:0 1px 4px #12271E}}
@media (max-width:860px){{
 header .wrap{{flex-wrap:wrap}}.menu-toggle{{display:block}}
 nav{{display:none;width:100%;flex-direction:column;align-items:flex-start;background:rgba(18,39,30,.96);padding:14px}}nav.open{{display:flex}}
 header .logo img{{height:58px}}nav a.nav-cta{{margin:6px 0}}.sticky-order{{right:12px;bottom:12px;font-size:16px;padding:11px 20px}}.hero{{padding:130px 0 var(--sp-m)}}.hero.sub{{padding:130px 0 var(--sp-m)}}section,.contact-band{{padding:var(--sp-m) 16px}}section{{padding-left:0;padding-right:0}}.wrap{{padding:0 16px}}
}}
"""

FOOTER = """<footer><div class="wrap"><img class="flogo" src="IMG/lc-logo-tmave.svg" alt="Lucky Canteen"><div class="cols">
<div><h3>Naša adresa</h3>Ivanská cesta 30/B, Bratislava<br>budova Aircraft<br><a href="NAV_URL" target="_blank" rel="noopener">➜ Navigovať</a></div>
<div><h3>Otvorené Po - Pia</h3>Raňajky: 7:00 - 10:30<br>Obedy: 11:00 - 14:00</div>
<div><h3>Kontakt</h3>Tel: <a href="tel:+421948130504">+421948130504</a><br>Email: <a href="mailto:objednavky@canteen.sk">objednavky@canteen.sk</a></div>
</div><small><a href="UP/ochrana-sukromia/">Ochrana súkromia a cookies</a> · <a href="javascript:lcCookies()">Nastavenia cookies</a><br>© 2026 Vytvorené s láskou DigiLaf</small></div></footer>"""

GTM_ID = "GTM-KDHFM5ZH"  # Sasam (objednavky@canteen.sk), GA4 G-V48CPRMYFD ide cez GTM – Sára 2. 11. 2026

# Google Consent Mode v2: predvolene všetko zamietnuté, po súhlase v lište update na granted.
CONSENT_HEAD = """<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}
gtag('consent','default',{ad_storage:'denied',analytics_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',wait_for_update:500});
try{if(localStorage.getItem('lcConsent')==='granted')gtag('consent','update',{ad_storage:'granted',analytics_storage:'granted',ad_user_data:'granted',ad_personalization:'granted'});}catch(e){}</script>
<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})(window,document,'script','dataLayer','GTM_ID');</script>""".replace("GTM_ID", GTM_ID)

GTM_BODY = f'<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM_ID}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>'

COOKIE_CSS = (".cookiebar{display:none;position:fixed;left:0;right:0;bottom:0;z-index:1000;background:var(--green);color:var(--cream);padding:16px 0;box-shadow:0 -2px 12px rgba(18,39,30,.3)}"
              ".cookiebar.open{display:block}.cookiebar .wrap{display:flex;gap:16px;align-items:center;justify-content:space-between;flex-wrap:wrap}"
              ".cookiebar p{margin:0;flex:1 1 320px;font-size:15px}.cookiebar a{color:var(--cream);text-decoration:underline}"
              ".cb-btns{display:flex;gap:10px}.btn.cb{background:var(--cream);color:var(--green);border:2px solid var(--cream);min-width:120px;cursor:pointer;font-size:16px}")

EXTRA_CSS = (".hero .facts{font-family:'Oswald',sans-serif;font-size:clamp(16px,2.2vw,20px);letter-spacing:.02em;margin:-4px auto 20px;max-width:900px}"
             ".hero .facts b{color:var(--cream);background:var(--red);padding:9px 22px;font-weight:500;border-radius:999px;white-space:nowrap;display:inline-block;margin:6px 4px}"
             ".hero .intro{margin-top:28px;opacity:.9}"
             ".band{background:var(--red);color:var(--cream);text-align:center;padding:18px 16px;font-family:'Oswald',sans-serif;font-size:clamp(17px,2.4vw,22px);letter-spacing:.02em}"
             ".firmy{background:var(--cream-l)}"
             ".firmy .cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:14px;margin:30px 0;align-items:start}"
             ".firmy details{background:var(--cream);border:2px solid var(--line);border-radius:16px;overflow:hidden}"
             ".firmy details[open]{border-color:var(--red)}"
             ".firmy summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:14px;padding:18px 20px;font-family:'Oswald',sans-serif;font-size:21px;text-transform:uppercase;color:var(--green)}"
             ".firmy summary::-webkit-details-marker{display:none}"
             ".firmy summary .ic{font-size:28px;line-height:1}.firmy summary .pm{margin-left:auto;width:30px;height:30px;flex:0 0 30px;border-radius:50%;background:var(--red);color:var(--cream);display:flex;align-items:center;justify-content:center;font-size:22px;transition:transform .2s}"
             ".firmy details[open] .pm{transform:rotate(45deg)}"
             ".firmy details p{margin:0;padding:0 20px 20px 62px;color:var(--muted)}"
             ".claim{font-family:'Oswald',sans-serif;text-transform:uppercase;letter-spacing:.06em;color:var(--red);font-size:clamp(15px,2vw,18px);margin:0 0 6px}"
             ".hero h1 em{font-style:normal;position:relative;white-space:nowrap}"
             ".hero .sub-h{font-family:'Oswald',sans-serif;font-size:clamp(18px,2.6vw,24px);font-weight:400;margin:0 auto 16px;max-width:820px}"
             ".navbtn{display:inline-flex;align-items:center;gap:8px}"
             ".kde{background:var(--green);color:var(--cream)}"
             ".kde .title{color:var(--cream)}.kde .grid2{align-items:center}.kde img{border-radius:22px;width:100%;aspect-ratio:4/3;object-fit:cover;object-position:center;background:var(--green)}"
             ".kde p{margin:0 0 12px}.kde .btns{display:flex;gap:12px;flex-wrap:wrap;margin-top:20px}.kde .btn{color:var(--cream)}"
             ".kde .btn.red{color:var(--cream)}"
             ".firmy .cta{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}"
             ".popup .box p{margin:-6px 20px 18px}"
             ".map{width:100%;height:320px;border:0;margin-top:20px;border-radius:18px}"".wframe{background:var(--green);border-radius:26px;max-width:1010px;margin:44px auto 0;padding:clamp(16px,3vw,34px)}"".wframe .weekly{margin:0 auto;border-radius:14px;box-shadow:0 10px 30px rgba(18,39,30,.45)}"".wframe .wsym{position:absolute;right:clamp(10px,2vw,22px);bottom:clamp(10px,2vw,22px);width:clamp(40px,6vw,64px);height:auto}"".kontakt .kcards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:22px;margin-bottom:26px}"".kcard{background:var(--cream);border:2px solid var(--line);border-radius:22px;padding:30px 28px}"".kcard h2{font-size:clamp(26px,3.4vw,32px);text-transform:uppercase;color:var(--green)}"".kcard .kbig{font-family:'Oswald',sans-serif;font-size:clamp(19px,2.4vw,23px);margin:8px 0;color:var(--green);overflow-wrap:anywhere}.kcard .kbig a{color:var(--green);text-decoration:none}"".kcard.dark{background:var(--green);border-color:var(--green);color:var(--cream)}.kcard.dark h2{color:var(--cream)}.kcard.dark a{color:var(--cream)}.kcard.dark .btn{margin-top:6px}"".kmedia{display:grid;grid-template-columns:1fr 1fr;gap:22px;align-items:stretch}"".kmedia .map{margin:0;height:100%;min-height:360px}.kmedia img{width:100%;height:100%;min-height:360px;object-fit:cover;border-radius:18px}""@media (max-width:760px){.kmedia{grid-template-columns:1fr}.kmedia .map,.kmedia img{min-height:260px;height:260px}}")

OG_IMG = "https://www.luckycanteen.sk/img/hero.jpg"
SCHEMA = """<script type="application/ld+json">{"@context":"https://schema.org","@type":"Restaurant","name":"Lucky Canteen","image":"https://www.luckycanteen.sk/img/hero.jpg","url":"https://www.luckycanteen.sk/","telephone":"+421948130504","email":"objednavky@canteen.sk","priceRange":"€","servesCuisine":["Slovenská","Denné menu","Raňajky"],"address":{"@type":"PostalAddress","streetAddress":"Ivanská cesta 30/B","addressLocality":"Bratislava","postalCode":"82104","addressCountry":"SK"},"openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"07:00","closes":"14:00"}],"hasMenu":"https://www.luckycanteen.sk/denne-menu/","acceptsReservations":false}</script>"""

COOKIE_BAR = """<div class="cookiebar" id="cookiebar" role="dialog" aria-label="Súhlas s cookies"><div class="wrap">
<p>Používame cookies na meranie návštevnosti (Google Analytics) a reklamu (Google Ads). Môžete ich prijať alebo odmietnuť. <a href="UP/ochrana-sukromia/">Viac o ochrane súkromia</a></p>
<div class="cb-btns"><button class="btn cb" onclick="lcConsent('denied')">Odmietnuť</button><button class="btn cb" onclick="lcConsent('granted')">Prijať</button></div></div></div>
<script>function lcConsent(v){try{localStorage.setItem('lcConsent',v)}catch(e){}
gtag('consent','update',{ad_storage:v,analytics_storage:v,ad_user_data:v,ad_personalization:v});
dataLayer.push({event:'consent_update',consent:v});document.getElementById('cookiebar').classList.remove('open')}
function lcCookies(){document.getElementById('cookiebar').classList.add('open')}
try{if(!localStorage.getItem('lcConsent'))lcCookies()}catch(e){lcCookies()}</script>"""


SVIATKY = """<div class="sviatky" id="sviatky"><div class="wrap"><p><strong>Sviatočné otváracie hodiny:</strong> 21. 12. – 27. 12. zatvorené · 28. 12. – 8. 1. otvorené 9:00 – 13:00 (okrem 1. 1. a 6. 1.) · 1. 1. a 6. 1. zatvorené · Od 9. 1. 2027 opäť bežné otváracie hodiny. <a href="IMG/sviatky.jpg" target="_blank" rel="noopener">Zobraziť oznam</a></p><button class="sv-x" aria-label="Zavrieť oznam" onclick="svClose()">×</button></div></div>
<script>(function(){var b=document.getElementById('sviatky');var p0=null;function fit(){var h=document.querySelector('header'),hr=document.querySelector('main .hero'),bh=b&&b.parentNode?b.offsetHeight:0;if(h)h.style.top=bh+'px';if(hr){hr.style.paddingTop='';if(bh){p0=parseFloat(getComputedStyle(hr).paddingTop);hr.style.paddingTop=(p0+bh)+'px'}}}
window.svClose=function(){try{sessionStorage.setItem('lcSviatky','1')}catch(e){}b.remove();fit()};var skry=new Date()>=new Date(2027,0,9);try{if(sessionStorage.getItem('lcSviatky'))skry=true}catch(e){}
if(skry){b.remove();return}b.style.display='block';document.addEventListener('DOMContentLoaded',fit);window.addEventListener('resize',fit)})()</script>"""
SVIATKY_CSS = ".sviatky{display:none;background:var(--red);color:var(--cream);font-size:14px;line-height:1.45}.sviatky .wrap{max-width:1200px;position:relative;padding-top:10px;padding-bottom:10px;padding-right:44px}.sviatky p{margin:0;text-align:center}.sviatky a{color:var(--cream);text-decoration:underline;font-weight:600;white-space:nowrap}.sviatky .sv-x{position:absolute;right:8px;top:50%;transform:translateY(-50%);background:none;border:0;color:var(--cream);font-size:26px;line-height:1;cursor:pointer;padding:4px 8px}"


def page(path, title, desc, body, active, popup=False):
    up = "../" if path else ""
    links = []
    for href, label in NAV:
        url = href if href.startswith("http") else up + href
        cur = " aria-current=page" if href == active else ""
        cls = ' class="nav-cta"' if href == OBJEDNAVKA else (' class="nav-ext"' if href.startswith("http") else "")
        links.append(f'<a href="{url}"{cls}{cur}>{label}</a>')
    pop = ""
    if popup:
        pop = f"""<div class="popup" id="popup"><div class="box"><button class="close" aria-label="Zavrieť" onclick="closePop()">×</button>
<img src="{up}img/foto5.jpg" alt=""><h2>Objednať teraz</h2><p>Pre firmy: pri hromadnej objednávke <strong>9 + 1 menu zdarma</strong> a dovoz zdarma.</p><a class="btn red" href="{OBJEDNAVKA}">Objednať</a></div></div>
<script>function closePop(){{document.getElementById('popup').classList.remove('open');try{{sessionStorage.setItem('lcPop','1')}}catch(e){{}}}}
try{{if(!sessionStorage.getItem('lcPop'))setTimeout(()=>document.getElementById('popup').classList.add('open'),1500)}}catch(e){{}}</script>"""
    html = f"""<!DOCTYPE html>
<html lang="sk"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Lucky Canteen"><meta property="og:locale" content="sk_SK">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{OG_IMG}">
<meta property="og:url" content="https://www.luckycanteen.sk/{path + '/' if path else ''}">
{SCHEMA if not path else ""}
<link rel="icon" href="{up}img/lc-symbol.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{up}img/logo-cervene.png"><meta name="theme-color" content="#12271E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@400;500;600&family=Work+Sans:wght@400;500;600&display=swap" rel="stylesheet">
{CONSENT_HEAD}
<style>{CSS.replace("IMG/", up + "img/")}{COOKIE_CSS}{EXTRA_CSS.replace("IMG/", up + "img/")}{SVIATKY_CSS}</style></head>
<body>
{GTM_BODY}
{SVIATKY.replace("IMG/", up + "img/")}
<header><div class="wrap"><a class="logo" href="{up or './'}"><img src="{up}img/lc-logo-tmave.svg" alt="Lucky Canteen" width="147" height="84"></a>
<button class="menu-toggle" onclick="document.querySelector('nav').classList.toggle('open')">Menu</button>
<nav>{"".join(links)}</nav></div></header>
<main>{body.replace("IMG/", up + "img/")}</main>
{FOOTER.replace("UP/", up).replace("IMG/", up + "img/").replace("NAV_URL", NAVIGACIA.replace("&","&amp;"))}
<a class="btn red sticky-order" href="{OBJEDNAVKA}">Objednať teraz</a>
<script>(function(){{var o=document.querySelector('.hero .order'),b=document.querySelector('.sticky-order');if(!o||!b||!('IntersectionObserver' in window))return;
new IntersectionObserver(function(e){{b.style.display=e[0].isIntersecting?'none':''}}).observe(o)}})()</script>
<script>(function(){{var NS='http://www.w3.org/2000/svg',P='M5.09 10.67A105.85 105.85 0 0 0 216.79 10.67L174.27 10.67A63.33 63.33 0 0 1 47.61 10.67Z',ST=169.2;document.querySelectorAll('.hl').forEach(function(el){{var fs=parseFloat(getComputedStyle(el).fontSize),h=fs*.36,u=h*211.7/121,w=el.getBoundingClientRect().width;var n=Math.max(1,Math.min(5,Math.round((w*.9-u)/(u*ST/211.7))+1)),vw=211.7+(n-1)*ST,sv=document.createElementNS(NS,'svg');sv.setAttribute('class','ul');sv.setAttribute('viewBox','5 0 '+vw+' 121');sv.setAttribute('aria-hidden','true');sv.style.width=(h*vw/121)+'px';for(var i=0;i<n;i++){{var g=document.createElementNS(NS,'g'),p=document.createElementNS(NS,'path');g.setAttribute('transform','translate('+(i*ST)+' 0)');p.setAttribute('d',P);p.style.transitionDelay=(.12+i*.12)+'s';g.appendChild(p);sv.appendChild(g)}}el.appendChild(sv)}});document.querySelectorAll('.black,.kde,.wframe').forEach(function(s){{[['a','6%','10%'],['b','88%','18%'],['c','14%','82%']].forEach(function(k){{var d=document.createElement('span');d.className='pk '+k[0];d.style.left=k[1];d.style.top=k[2];d.setAttribute('aria-hidden','true');s.appendChild(d)}})}})}})()</script>
<script>(function(){{var h=document.querySelectorAll('.hl');if(!('IntersectionObserver' in window)){{h.forEach(function(x){{x.classList.add('in')}});return}}
var o=new IntersectionObserver(function(e){{e.forEach(function(x){{if(x.isIntersecting){{x.target.classList.add('in');o.unobserve(x.target)}}}})}},{{threshold:.6}});h.forEach(function(x){{o.observe(x)}})}})()</script>
{pop}
{COOKIE_BAR.replace("UP/", up)}
</body></html>"""
    out = (ROOT / path / "index.html") if path else (ROOT / "index.html")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


def menu_list(items):
    return '<ul class="menu-list">' + "".join(f"<li><span>{n}</span><span>{c}</span></li>" for n, c in items) + "</ul>"


def sub_hero(title):
    return f'<section class="hero sub"><div class="wrap"><h1>{title}</h1></div></section>'


MENUCKA_BLOCK = f'<div class="widget"><iframe class="menucka" src="{MENUCKA}" title="Týždenné menu – Menučka.sk" loading="lazy"></iframe></div>'

page("", "Denné menu a raňajky pri letisku Bratislava | Lucky Canteen",
     "Lucky Canteen – moderná kantína v budove Aircraft na Ivanskej ceste. Denné menu, raňajky a rozvoz pri letisku Bratislava.",
     f"""<section class="hero"><div class="wrap"><p class="claim">Lucky Canteen · budova Aircraft</p><h1>Kantína, ktorá ti <span class="hl">praje</span></h1>
<p class="sub-h">Chutné denné menu a raňajky pri letisku v Bratislave – už aj na rozvoz</p>
<p class="facts"><b>Sýte obedové menu od 8 €</b> · <b>po 13:00 jedlá −30&nbsp;%</b><br>polievka, šalát a nápoj v cene · Po–Pia 7:00–14:00 · Ivanská cesta 30/B</p>

<a class="btn" href="denne-menu/">Menu</a><a class="btn navbtn" href="{NAVIGACIA}" target="_blank" rel="noopener">📍 Navigovať do Aircraftu</a>
<div class="order"><p class="order-label">Objednaj tu:</p>
<a class="obtn main" href="{OBJEDNAVKA}"><span aria-hidden="true">🛵</span>Objednaj si náš rozvoz</a>
<div class="order-row"><a class="obtn bolt" href="{BOLT}" target="_blank" rel="noopener">Objednaj cez <b>Bolt Food</b></a><a class="obtn bistro" href="{BISTRO}" target="_blank" rel="noopener">Objednaj cez <b>Bistro.sk</b></a></div></div>
<p class="intro">Sme tu pre všetkých, ktorí hľadajú poctivé, rýchle a cenovo dostupné jedlo v okolí bratislavského letiska a obchodných zón v Ružinove - Galvaniho.</p></div></section>
<div class="band">♻️ Nemáme radi plytvanie – každý deň po 13:00 jedlá z menu za pultom so zľavou 30 %</div>
<section class="firmy" id="firmy"><div class="wrap"><h2 class="title">Obedy <span class="hl">pre firmy</span></h2>
<p class="lead">Hľadáte, odkiaľ zabezpečiť obedy pre váš tím? Ponúkame ALL INCLUSIVE denné menu už od 8 € – priamo v budove Aircraft alebo s dovozom k vám do firmy.</p>
<div class="cards">
<details open><summary><span class="ic">🍲</span>All inclusive od 8 €<span class="pm" aria-hidden="true">+</span></summary><p>Hlavné jedlo + polievka, čerstvý šalát a nápoj zdarma. Každý piatok palacinka k menu zdarma.</p></details>
<details><summary><span class="ic">🛵</span>Dovoz zdarma<span class="pm" aria-hidden="true">+</span></summary><p>Ku každému hlavnému jedlu polievka, šalát, obaly aj dovoz úplne zdarma.</p></details>
<details><summary><span class="ic">🧾</span>Na faktúru<span class="pm" aria-hidden="true">+</span></summary><p>Možnosť platby na faktúru a pohodlné objednávanie pre firemných zákazníkov.</p></details>
<details><summary><span class="ic">🎁</span>9 + 1 zdarma<span class="pm" aria-hidden="true">+</span></summary><p>Pri hromadnej objednávke dostanete 10. menu zdarma. S BTS kartou zľava 1 € na základné menu.</p></details>
</div>
<div class="cta"><a class="btn red" href="tel:+421948130504">☏ Zavolajte nám</a><a class="btn" href="mailto:objednavky@canteen.sk?subject=Firemn%C3%A9%20obedy%20%E2%80%93%20ponuka">✉ Chcem ponuku pre firmu</a></div>
</div></section>
<section><div class="wrap grid2"><div class="center"><h2 class="title"><span class="hl">Raňajkové</span> menu</h2><img src="IMG/jedlo.jpg" alt="Raňajky" style="max-width:min(300px,100%);margin:0 auto 24px">
<a class="btn" href="ranajkove-menu/">Pozrieť celé raňajkové menu</a></div><div>{menu_list(RANAJKY_UVOD)}</div></div></section>
<section class="black both"><div class="wrap photos"><img src="IMG/foto4.jpg" alt=""><img src="IMG/foto1.jpg" alt=""><img src="IMG/foto5.jpg" alt=""></div></section>
<section><div class="wrap"><h2 class="title">Denné <span class="hl">menu</span></h2>{MENUCKA_BLOCK}
<div class="wframe"><img class="weekly" src="IMG/tyzdenne-menu.jpg" alt="Týždenné menu Lucky Canteen"><img class="wsym" src="IMG/lc-symbol.svg" alt="" aria-hidden="true"></div></div></section>
<section><div class="wrap lead"><h2 class="title">Raňajkové a obedové menu <span class="hl">najvyššej kvality</span></h2>
<p>Raňajky a obedy pripravujeme z kvalitných slovenských surovín – vajíčka od sliepok z voľného chovu a mäso z overených fariem. Poctivé chute, na ktoré sa oplatí vrátiť.</p></div></section>
<section class="kde" id="kde-nas-najdete"><div class="wrap grid2"><div><h2 class="title" style="text-align:left">Kde nás <span class="hl">nájdete</span></h2>
<p><strong>Ivanská cesta 30/B, Bratislava</strong> – budova Aircraft, kúsok od letiska a biznis zón Ružinov – Galvaniho.</p>
<p>Raňajky Po–Pia 7:00–10:30 · Obedy 11:00–14:00</p>
<div class="btns"><a class="btn red navbtn" href="{NAVIGACIA}" target="_blank" rel="noopener">📍 Navigovať do Aircraftu</a><a class="btn" href="kontakt/">Kontakt a mapa</a></div></div>
<img src="IMG/aircraft.jpg" alt="Budova Aircraft, Ivanská cesta 30/B – Lucky Canteen" loading="lazy"></div></section>
<section class="contact-band"><div class="contact-box"><h2><span class="hl">Kontaktujte</span> nás</h2><p>Ak máte akékoľvek otázky, neváhajte nás kontaktovať.</p>
<a class="big" href="tel:+421948130504"><span class="ico">☏</span> +421948130504</a>
<a class="big" href="mailto:objednavky@canteen.sk"><span class="ico">✉</span> objednavky@canteen.sk</a></div></section>""",
     "", popup=True)

page("o-nas", "O nás | Poctivá kantína v budove Aircraft | Lucky Canteen",
     "Lucky Canteen – poctivá kantína na Ivanskej ceste v budove Aircraft pri letisku Bratislava.",
     sub_hero('LUCKY <span class="hl">CANTEEN</span>') + """<section class="text"><div class="wrap">
<h2>Vaša poctivá kantína na Ivanskej ceste</h2>
<p>Sme Lucky Canteen a veríme, že stravovanie počas pracovného dňa by nemalo byť len nutnou rutinou, ale chvíľou, na ktorú sa budete tešiť. Naším cieľom je priniesť kvalitné, čerstvé a s radosťou pripravené jedlo ľuďom, ktorí pracujú v rýchlom tempe a potrebujú dobiť energiu na zvyšok dňa.</p>
<h2>Rýchle obedy bez kompromisov v kvalite</h2>
<p>Koncept Lucky Canteen vznikol z jednoduchej myšlienky: ponúknuť ľuďom pracujúcim v okolí poctivé jedlo, aké by si uvarili sami doma, ak by na to mali čas.</p>
<p>Zabudnite na stereotypy o unavených závodných jedálňach. U nás v kuchyni nerobíme skratky. Zakladáme si na starostlivo vyberaných surovinách, osvedčených receptoch a vyvážených porciách. Či už máte práve chuť na výdatnú tradičnú slovenskú klasiku, poctivú polievku, alebo ľahšie a moderné jedlo, naše denné menu zostavujeme tak, aby si v ňom každý našiel to svoje.</p>
<h2>Prečo práve budova Aircraft?</h2>
<p>Lokalitu sme si nevybrali náhodou. Naším domovom sa stala budova Aircraft na Ivanskej ceste 30/B, strategické miesto v tesnej blízkosti bratislavského letiska a ružinovských biznis zón. Vieme, že vaša obedná prestávka je často ohraničená časom. Preto sme tu – priamo vo vašom susedstve, aby ste drahocenné minúty nestrácali presunmi cez polovicu mesta. Ak to k nám z kancelárie predsa len nestíhate, náš spoľahlivý rozvoz vám raňajky aj obedy doručí rovno na recepciu alebo na stôl.</p>
</div></section>""", "o-nas/")

page("denne-menu", "Denné obedové menu Bratislava - Ivanská cesta | Lucky Canteen",
     "Aktuálne denné obedové menu Lucky Canteen – zastavte sa alebo objednajte donášku.",
     sub_hero('Aktuálne denné obedové <span class="hl">menu</span>: Zastavte sa alebo objednajte donášku')
     + f'<section><div class="wrap">{MENUCKA_BLOCK}</div></section>', "denne-menu/")

page("ranajkove-menu", "Raňajky Bratislava letisko | Raňajkové menu | Lucky Canteen",
     "Raňajkové menu Lucky Canteen pri letisku Bratislava – Ivanská cesta 30/B.",
     sub_hero('<span class="hl">RAŇAJKOVÉ</span> MENU') + f"""<section><div class="wrap grid2"><img src="IMG/jedlo.jpg" alt="Raňajky" style="max-width:min(360px,100%);margin:0 auto">
<div>{menu_list(RANAJKY_VSETKY)}</div></div>
<div class="wrap text" style="margin-top:30px"><p>Všetky vaječné raňajky pripravujeme zo 4 kvalitných vajec z voľného výbehu (Slovensko)</p>
<p>Ku každým raňajkám je v cene 1 kus pečiva alebo 2 krajce chleba a čerstvá zelenina.</p>
<p>Každý deň pre vás pripravujeme aj:<br>– domáce dezerty,<br>– smoothie bowls,<br>– proteínové nátierky<br>a vždy čerstvé pečivo priamo z remeselnej pekárne.</p></div></section>""",
     "ranajkove-menu/")

page("kontakt", "Kontakt, adresa a donáška | Aircraft, Ivanská cesta | Lucky Canteen",
     "Kontakt na Lucky Canteen: Ivanská cesta 30/B (Aircraft), Bratislava.",
     sub_hero('Kontakt:<br>Tešíme sa na vašu <span class="hl">návštevu</span>') + f"""<section class="kontakt"><div class="wrap">
<div class="kcards"><div class="kcard"><h2>Kontakt</h2><p>Ak máte akékoľvek otázky, neváhajte nás kontaktovať.</p>
<p class="kbig">☏ <a href="tel:+421948130504">+421 948 130 504</a></p><p class="kbig">✉ <a href="mailto:objednavky@canteen.sk">objednavky@canteen.sk</a></p></div>
<div class="kcard dark"><h2>Naša adresa</h2><p><a href="https://maps.google.com/?q=Ivansk%C3%A1+cesta+30%2FB+Bratislava"><strong>Ivanská cesta 30/B, Bratislava</strong></a> – budova Aircraft</p>
<p><a class="btn red navbtn" href="{NAVIGACIA}" target="_blank" rel="noopener">📍 Navigovať do Aircraftu</a></p></div></div>
<div class="kmedia"><iframe class="map" src="https://maps.google.com/maps?q=Ivansk%C3%A1+cesta+30%2FB+Bratislava&amp;output=embed" title="Mapa – Lucky Canteen, Ivanská cesta 30/B" loading="lazy"></iframe>
<img src="IMG/aircraft.jpg" alt="Budova Aircraft, Ivanská cesta 30/B"></div></div></section>""", "kontakt/")

page("ochrana-sukromia", "Ochrana súkromia a cookies | Lucky Canteen",
     "Zásady ochrany osobných údajov a používania cookies na webe Lucky Canteen.",
     sub_hero('Ochrana <span class="hl">súkromia</span> a cookies') + """<section class="text"><div class="wrap">
<h2>Prevádzkovateľ</h2>
<p>Sasam s.r.o., Medveďovej 19, 851 04 Bratislava, IČO 57589801 (prevádzka Lucky Canteen, Ivanská cesta 30/B, Bratislava). Kontakt: <a href="mailto:objednavky@canteen.sk">objednavky@canteen.sk</a>, +421 948 130 504.</p>
<h2>Cookies a podobné technológie</h2>
<p><strong>Nevyhnutné</strong> – uloženie vašej voľby v cookie lište a zobrazenia popup okna (v úložisku prehliadača). Bez nich web nefunguje správne, súhlas sa nevyžaduje.</p>
<p><strong>Analytické – Google Analytics 4</strong> (cez Google Tag Manager): anonymné štatistiky návštevnosti (ktoré stránky sa čítajú, z akého zariadenia a zdroja ste prišli). Spúšťajú sa <strong>len s vaším súhlasom</strong>.</p>
<p><strong>Reklamné – Google Ads</strong>: meranie účinnosti našich reklám a remarketing. Spúšťajú sa <strong>len s vaším súhlasom</strong>.</p>
<p>Používame Google Consent Mode v2: kým súhlas nedáte, analytické a reklamné cookies sa neukladajú.</p>
<h2>Právny základ a doba uchovávania</h2>
<p>Analytické a reklamné cookies spracúvame na základe vášho súhlasu (čl. 6 ods. 1 písm. a) GDPR a § 109 zákona o elektronických komunikáciách). Údaje v Google Analytics uchovávame najviac 14 mesiacov.</p>
<h2>Príjemcovia a prenos mimo EÚ</h2>
<p>Údaje spracúva Google Ireland Ltd.; môžu sa prenášať do USA na základe rámca EU–US Data Privacy Framework a štandardných zmluvných doložiek. Web ďalej načítava písma Google Fonts a widget denného menu Menučka.sk – pri ich načítaní sa poskytovateľovi odovzdá vaša IP adresa.</p>
<h2>Odvolanie súhlasu</h2>
<p>Súhlas môžete kedykoľvek zmeniť alebo odvolať cez odkaz <a href="javascript:lcCookies()">Nastavenia cookies</a> v pätičke stránky.</p>
<h2>Vaše práva</h2>
<p>Máte právo na prístup k údajom, ich opravu, vymazanie, obmedzenie spracúvania, prenosnosť, právo namietať a podať sťažnosť na Úrad na ochranu osobných údajov SR (dataprotection.gov.sk). Žiadosti posielajte na <a href="mailto:objednavky@canteen.sk">objednavky@canteen.sk</a>.</p>
<p>Posledná aktualizácia: 2. 11. 2026</p>
</div></section>""", "")

print("hotovo")

# Zásady ochrany súkromia pre internú Google appku „Claude asistent“ (Google OAuth vyžaduje verejný odkaz).
# Nie je v menu webu – len priamy odkaz.
page("ochrana-sukromia-claude-asistent", "Zásady ochrany súkromia – Claude asistent",
     "Zásady ochrany súkromia internej aplikácie Claude asistent.",
     sub_hero("Zásady ochrany súkromia – Claude asistent") + """<section class="text"><div class="wrap">
<p><strong>Claude asistent</strong> je interná aplikácia Samuela Šmahela (kontakt: smahel.samo@gmail.com), ktorú používa výhradne on sám na správu vlastných pracovných účtov Google (pošta, kalendár, Disk, Tabuľky, Dokumenty, Google Analytics, Search Console, Tag Manager). Aplikácia nie je určená verejnosti.</p>
<h2>Aké údaje aplikácia používa</h2>
<p>Aplikácia pristupuje len k údajom v Google účtoch, ktorých vlastník jej prístup výslovne povolil. Údaje sa čítajú a spracúvajú len na počítači vlastníka na účel správy jeho pošty, kalendára, úloh a štatistík webov.</p>
<h2>Uchovávanie a zdieľanie</h2>
<p>Prístupové tokeny sú uložené len na zariadení vlastníka. Údaje z Google účtov aplikácia nepredáva, nezverejňuje ani neposkytuje tretím stranám a nepoužíva ich na reklamu. Využitie údajov získaných cez Google API je v súlade s <a href="https://developers.google.com/terms/api-services-user-data-policy">Google API Services User Data Policy</a> vrátane požiadaviek Limited Use.</p>
<h2>Zrušenie prístupu</h2>
<p>Prístup možno kedykoľvek zrušiť v nastaveniach Google účtu (Zabezpečenie → Aplikácie a služby tretích strán).</p>
<p>Posledná aktualizácia: 28. 10. 2026</p>
</div></section>""", "")
