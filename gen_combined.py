import json
import os as _os
_dpath = 'board_demo.json' if _os.path.exists('board_demo.json') else '/tmp/board_demo.json'
B = json.load(open(_dpath, encoding='utf-8'))
B_JS = json.dumps(B, ensure_ascii=False)

HTML = r'''<!DOCTYPE html><html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>Inkora Web Studio</title>
<link rel="preconnect" href="https://images.unsplash.com">
<style>
:root{--bg:#fbf6ee;--panel:#ffffff;--line:#efe5d4;--text:#20160a;--muted:#463624;--a:#ff7a1a;--a2:#ffd27a;--green:#1faa52;--hot:#e23b2e}
html[data-mood="dark"]{--bg:#0c0a09;--panel:#16110c;--line:#2a2018;--text:#f5efe4;--muted:#b6a992}
html[data-mood="dark"] body{background:radial-gradient(130% 90% at 18% -5%,#1c150d,#0c0a09 58%)}
html[data-mood="dark"] .hero .shade{background:linear-gradient(90deg,rgba(10,8,6,.93),rgba(10,8,6,.6) 46%,rgba(10,8,6,.15) 74%,rgba(10,8,6,.4))}
@media(max-width:820px){html[data-mood="dark"] .hero .shade{background:linear-gradient(180deg,rgba(10,8,6,.5),rgba(10,8,6,.82) 55%,rgba(10,8,6,.97))}}
html[data-mood="dark"] .hcard{background:rgba(22,17,12,.72);border-color:rgba(255,255,255,.08);box-shadow:0 40px 90px rgba(0,0,0,.55)}
html[data-mood="dark"] .card,html[data-mood="dark"] .stat,html[data-mood="dark"] .rev{background:rgba(22,17,12,.72);border-color:rgba(255,255,255,.08);box-shadow:0 24px 60px rgba(0,0,0,.5)}
html[data-mood="dark"] .chip{background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.14);color:var(--text)}
html[data-mood="dark"] .btn{background:rgba(255,255,255,.05);color:var(--text);border-color:rgba(255,255,255,.16)}
html[data-mood="dark"] .marq{background:rgba(16,11,7,.6);border-color:var(--line)}
html[data-mood="dark"] .rev p{color:#eaddca}
html[data-mood="dark"] .dish{background:#16110c}
html[data-mood="dark"] footer{background:#0c0a09;border-color:var(--line)}
html[data-mood="dark"] .bwm{color:var(--text)}
/* Frosted glass — desktop only (mobile keeps solid for 60fps) */
@media(min-width:821px){
 .hcard{backdrop-filter:blur(18px) saturate(1.25);-webkit-backdrop-filter:blur(18px) saturate(1.25);background:rgba(255,255,255,.82)}
 html[data-mood="dark"] .hcard{background:rgba(22,17,12,.58)}
 .card,.stat,.rev{backdrop-filter:blur(11px);-webkit-backdrop-filter:blur(11px)}
}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth;overflow-x:clip}body{overflow-x:clip}
body{font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--text);line-height:1.55;overflow-x:hidden;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}img{display:block;max-width:100%}
.wrap{max-width:1120px;margin:0 auto;padding:0 22px}
.eyebrow{letter-spacing:3.5px;text-transform:uppercase;font-size:.74rem;color:var(--a);font-weight:800;display:inline-flex;align-items:center}.eyebrow::before{content:"";display:inline-block;width:26px;height:2px;background:var(--a);margin-right:11px;border-radius:2px;opacity:.85}

/* ===== BOARD ===== */
#board .top{position:sticky;top:0;z-index:5;background:#faf6ee;border-bottom:1px solid var(--line);padding:16px 0}
#board h1{font-size:1.4rem}.sub{color:var(--muted);font-size:.9rem;margin-top:3px}
.counts{display:flex;gap:10px;margin-top:10px;flex-wrap:wrap}
.pill{background:#fff;border:1px solid var(--line);border-radius:999px;padding:6px 13px;font-size:.82rem;font-weight:700}.pill b{color:var(--hot)}
.filters{display:flex;gap:8px;overflow-x:auto;padding:12px 0 2px;margin-top:4px}
.filters button{white-space:nowrap;border:1px solid var(--line);background:#fff;border-radius:999px;padding:8px 14px;font-size:.84rem;font-weight:700;cursor:pointer;color:var(--text)}
.filters button.on{background:var(--text);color:#fff;border-color:var(--text)}
.lead{background:#fff;border:1px solid var(--line);border-radius:16px;padding:16px;margin:12px 0;box-shadow:0 6px 18px rgba(60,40,10,.05)}
.lead.done{opacity:.5}
.lhd{display:flex;justify-content:space-between;gap:10px;align-items:flex-start}
.badge{font-size:.72rem;font-weight:800;padding:4px 9px;border-radius:999px;white-space:nowrap}
.hot{background:#fdecea;color:var(--hot)}.warm{background:#fff2dd;color:#b4740a}.cold{background:#eee;color:#777}
.lnm{font-size:1.08rem;font-weight:700}.lmeta{color:var(--muted);font-size:.86rem;margin:3px 0}
.stars{color:#eaa100;font-weight:700}
.web{display:inline-block;font-size:.74rem;font-weight:700;padding:2px 8px;border-radius:6px;margin-top:4px}
.web.no{background:#e9f8ee;color:#1f8a46}.web.yes{background:#eef1f6;color:#5a6b85}
.acts{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
.acts a,.acts button{flex:1;min-width:110px;text-align:center;border-radius:11px;padding:11px;font-weight:700;font-size:.88rem;font-family:inherit;cursor:pointer;border:1px solid var(--line);background:#fff;color:var(--text);text-decoration:none}
.acts .demo{background:var(--a);color:#fff;border-color:var(--a)}
.acts .call{background:var(--text);color:#fff;border-color:var(--text)}
.acts .wa{background:var(--green);color:#fff;border-color:var(--green)}
.acts .done.on{background:#eafaef;color:#1f8a46;border-color:#bfe8cd}

/* ===== DEMO ===== */
.ribbon{background:var(--a);color:#fff;text-align:center;font-size:.74rem;font-weight:700;padding:6px 12px}
.back{position:fixed;left:14px;top:14px;z-index:29;background:rgba(255,255,255,.92);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);border:1px solid var(--line);border-radius:999px;padding:8px 14px;font-weight:700;font-size:.82rem;box-shadow:0 8px 22px rgba(60,40,10,.12)}
#snd{position:fixed;right:16px;top:60px;z-index:29;width:46px;height:46px;border-radius:50%;border:1px solid var(--line);background:#fff;font-size:1.2rem;cursor:pointer;box-shadow:0 8px 22px rgba(60,40,10,.12)}
.hero{position:relative;min-height:90vh;display:flex;align-items:center;overflow:hidden;padding:84px 0 54px}
.hero .ph{position:absolute;inset:0;z-index:0;background-size:cover;background-position:center;will-change:transform}
.hero .shade{position:absolute;inset:0;z-index:1;background:linear-gradient(90deg,rgba(251,246,238,.92),rgba(251,246,238,.55) 46%,rgba(251,246,238,.12) 74%,rgba(251,246,238,.35))}
@media(max-width:820px){.hero .shade{background:linear-gradient(180deg,rgba(251,246,238,.5),rgba(251,246,238,.78) 55%,rgba(251,246,238,.97))}}
#scene{position:fixed;inset:0;width:100vw;height:100vh;z-index:0;pointer-events:none;opacity:.55}
/* scene is a full-screen fixed backdrop on all sizes */
.hcard{position:relative;z-index:3;max-width:560px;background:rgba(255,255,255,.93);border:1px solid rgba(20,16,10,.07);border-radius:24px;padding:30px;box-shadow:0 26px 70px rgba(60,40,10,.12)}.hbrand{margin-bottom:16px;display:flex}.hmeta{display:flex;align-items:center;gap:9px;flex-wrap:wrap;color:var(--muted);font-size:.9rem;font-weight:600;margin:13px 0 2px}.hmeta .st{color:var(--text)}.hmeta .dot{opacity:.45}.ctarow{display:flex;gap:10px}.ctarow .btn{flex:1;justify-content:center;padding:13px 14px;font-size:.95rem}.btn.wa2{background:var(--green);color:#fff;border-color:var(--green)}.btn.ghost{background:#fff;color:var(--text);border-color:var(--line)}
.hchips{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:16px}
.chip{display:inline-flex;align-items:center;gap:6px;padding:7px 14px;border-radius:999px;border:1px solid var(--line);background:#fff;font-size:.82rem;font-weight:600}
.chip.st{color:#9a6b00;background:var(--a2);border-color:transparent}
h1.big{font-size:clamp(1.95rem,6.6vw,4.2rem);line-height:1.04;letter-spacing:-1.3px;font-weight:800;margin:0}
.nameplate{display:inline-block;margin:4px 0 2px;padding:14px 20px;border-radius:20px;background:linear-gradient(135deg,color-mix(in srgb,var(--a) 14%,#fff),color-mix(in srgb,var(--a2) 22%,#fff));border:1px solid color-mix(in srgb,var(--a) 30%,var(--line));box-shadow:0 16px 40px color-mix(in srgb,var(--a) 16%,transparent);overflow:hidden}
.tag{color:#241a0e;margin:14px 0 22px;font-size:1.1rem;font-weight:500;max-width:460px}
.cta{display:flex;flex-direction:column;gap:10px;margin-top:4px}
.btn{display:inline-flex;align-items:center;gap:8px;padding:14px 24px;border-radius:999px;font-weight:700;border:1px solid var(--line);font-family:inherit;font-size:1rem;cursor:pointer;background:#fff;color:var(--text);transition:transform .2s,box-shadow .2s}
.btn:hover{transform:translateY(-2px);box-shadow:0 10px 24px rgba(60,40,10,.12)}
.btn.main{background:var(--a);color:#fff;border-color:var(--a)}
.cue{position:absolute;left:50%;bottom:18px;z-index:3;transform:translateX(-50%);color:#241a0e;font-size:.72rem;letter-spacing:3px;font-weight:800;text-shadow:0 1px 10px rgba(255,255,255,.7);animation:bob 1.8s infinite}
@keyframes bob{0%,100%{transform:translate(-50%,0)}50%{transform:translate(-50%,9px)}}
.marq{border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:16px 0;overflow:hidden;white-space:nowrap;background:#fff}
.marq .row{display:inline-block;animation:scrollx 22s linear infinite;font-weight:800;font-size:1.45rem}
.marq .row span{margin:0 24px}.marq .row span.dot{color:var(--a)}
@keyframes scrollx{from{transform:translateX(0)}to{transform:translateX(-50%)}}
.sec{padding:78px 0;position:relative}@media(max-width:640px){.sec{padding:44px 0}.hero{min-height:76vh;padding:92px 0 40px}.hcard{padding:22px}.story .pic{height:300px}.story{gap:22px}}
h2{font-size:clamp(1.9rem,5vw,3rem);line-height:1.06;letter-spacing:-1.2px;margin:10px 0 12px;font-weight:800}
.lead2{color:var(--muted);max-width:560px;font-size:1.05rem}
.story{display:grid;grid-template-columns:1fr 1fr;gap:44px;align-items:center}
@media(max-width:820px){.story{grid-template-columns:1fr}}
.story .pic{border-radius:24px;overflow:hidden;height:430px;position:relative;box-shadow:0 24px 60px rgba(60,40,10,.14)}
.story .pic .ph{position:absolute;inset:-12% 0;background-size:cover;background-position:center;will-change:transform}
.story p.big{font-size:1.28rem;color:#3b2f1e;margin-top:14px}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
@media(max-width:640px){.stats{grid-template-columns:repeat(2,1fr)}}
.stat{text-align:center;padding:26px 14px;border:1px solid var(--line);border-radius:20px;background:#fff;box-shadow:0 12px 34px rgba(60,40,10,.06)}
.stat .n{font-size:2.1rem;font-weight:800;color:var(--a);line-height:1}.stat .l{color:var(--muted);font-size:.82rem;margin-top:7px;font-weight:600}
.feat{display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;padding:4px 22px 12px;margin:0 -22px}
.feat::-webkit-scrollbar{height:6px}.feat::-webkit-scrollbar-thumb{background:#e4d8c4;border-radius:6px}
.dish{flex:0 0 78%;max-width:340px;scroll-snap-align:start;border-radius:26px;overflow:hidden;position:relative;height:350px;background:#f1e8d8;box-shadow:0 20px 50px rgba(60,40,10,.16)}
@media(min-width:720px){.dish{flex-basis:300px}}
.dish img{width:100%;height:100%;object-fit:cover;transition:transform .6s}.dish:hover img{transform:scale(1.08)}
.dish .cap{position:absolute;left:0;right:0;bottom:0;padding:18px;background:linear-gradient(0deg,rgba(20,12,2,.86),transparent);color:#fff;font-weight:700}
.dish .cap small{display:block;color:var(--a2);font-weight:800;margin-top:2px}
.gal{display:grid;grid-template-columns:2fr 1fr 1fr;grid-template-rows:200px 200px;gap:12px}
.gal .c{border-radius:18px;overflow:hidden;position:relative;background:#f1e8d8;box-shadow:0 12px 30px rgba(60,40,10,.1)}
.gal .c:first-child{grid-row:1/3}.gal img{width:100%;height:100%;object-fit:cover;transition:transform .6s}.gal .c:hover img{transform:scale(1.07)}
@media(max-width:640px){.gal{grid-template-columns:1fr 1fr;grid-template-rows:140px 140px}.gal .c:first-child{grid-row:auto;grid-column:1/3}}
.cols{display:grid;grid-template-columns:1.3fr .7fr;gap:20px;align-items:start}
@media(max-width:820px){.cols{grid-template-columns:1fr}}
.card{background:#fff;border:1px solid var(--line);border-radius:24px;padding:26px;box-shadow:0 18px 48px rgba(60,40,10,.08)}
.item{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:15px 0;border-bottom:1px solid var(--line)}.item:last-child{border-bottom:0}
.item b{font-weight:700}.item small{display:block;color:var(--a);font-weight:800;margin-top:2px}
.qty{display:flex;align-items:center;gap:10px;font-weight:700}
.qty button{width:40px;height:40px;border-radius:50%;border:1px solid var(--line);background:#fff;font-size:1.2rem;cursor:pointer;color:var(--text)}.qty button:active{transform:scale(.92)}
.total{display:flex;justify-content:space-between;font-weight:800;font-size:1.2rem;margin:18px 0}
.wa{width:100%;background:var(--green);color:#fff;border:0;border-radius:16px;padding:16px;font-weight:800;font-family:inherit;font-size:1.02rem;cursor:pointer;display:flex;align-items:center;justify-content:center;gap:8px;box-shadow:0 12px 30px rgba(31,170,82,.35)}
.hint{display:none;margin-top:11px;color:var(--muted);font-size:.84rem;text-align:center}
.info p{color:var(--muted);margin-bottom:15px;font-size:.95rem}.info b{color:var(--text);display:block}
.revs{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
@media(max-width:820px){.revs{grid-template-columns:1fr}}
.rev{background:#fff;border:1px solid var(--line);border-radius:20px;padding:24px;box-shadow:0 12px 30px rgba(60,40,10,.06)}
.rev .s{color:#f5a623;letter-spacing:2px}.rev p{color:#241a0e;margin:10px 0}.rev .who{color:var(--muted);font-size:.85rem;font-weight:600}
footer{border-top:1px solid var(--line);padding:42px 0;color:var(--muted);background:#fff}footer b{color:var(--text)}
.pitch{position:fixed;left:0;right:0;bottom:0;z-index:30;background:#fff;border-top:2px solid var(--a);padding:9px 16px;display:flex;gap:12px;align-items:center;justify-content:center;flex-wrap:wrap;font-size:.85rem;box-shadow:0 -6px 24px rgba(60,40,10,.08)}
.pitch b{color:var(--a)}.pitch a{background:var(--a);color:#fff;font-weight:700;padding:9px 18px;border-radius:999px}
.rv{opacity:1}.gsafe .rv{opacity:0}
#prog{position:fixed;top:0;left:0;height:4px;width:0;background:var(--a);z-index:40;box-shadow:0 1px 8px rgba(0,0,0,.15)}
.band2{position:relative;height:62vh;min-height:360px;overflow:hidden;display:flex;align-items:center;justify-content:center;margin:10px 0}
.band2 .ph{position:absolute;inset:-14% 0;background-size:cover;background-position:center;will-change:transform}
.band2 .ov{position:absolute;inset:0;background:linear-gradient(0deg,rgba(20,12,2,.55),rgba(20,12,2,.2))}
.band2 h2{position:relative;z-index:2;color:#fff;text-align:center;max-width:780px;padding:0 20px;text-shadow:0 10px 34px rgba(0,0,0,.45)}
.gal6{display:grid;grid-template-columns:repeat(3,1fr);grid-auto-rows:180px;gap:12px}
.gal6 .c{border-radius:22px;overflow:hidden;position:relative;background:#f1e8d8;box-shadow:0 18px 44px rgba(60,40,10,.14);transition:box-shadow .3s}
.gal6 .c img{width:100%;height:100%;object-fit:cover;transition:transform .6s}
.gal6 .c.big{grid-column:span 2;grid-row:span 2}
.gal6 .c:hover img{transform:scale(1.08)}
@media(max-width:640px){.gal6{grid-template-columns:1fr 1fr;grid-auto-rows:128px}.gal6 .c.big{grid-column:span 2;grid-row:span 2}}
h1.big .w{display:inline-block}
.sec h2,.story .big,.lead2,.eyebrow,.band2 h2,.stage h2{text-shadow:0 1px 16px rgba(251,246,238,.92),0 0 3px rgba(251,246,238,.7)}
.story .lft{position:relative;background:radial-gradient(135% 125% at 6% 42%,rgba(251,246,238,.92),rgba(251,246,238,.5) 52%,transparent 80%);border-radius:20px}
@media(min-width:821px){.story .lft{padding:6px 26px 6px 0}}
.watip{flex-basis:100%;margin-top:8px;background:#eafaef;border:1px solid #bfe8cd;border-radius:10px;padding:9px 12px;font-size:.82rem;color:#1f6b3b;line-height:1.5}
.feat,.gal6,.cols{perspective:1300px}
.hero,.marq,.sec,.band2,footer,.stage{position:relative;z-index:1}
.stage{min-height:46vh;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:14px;padding:54px 20px;background:radial-gradient(60% 55% at 50% 42%,color-mix(in srgb,var(--a) 13%,transparent),transparent 72%)}@media(min-width:821px){.stage{min-height:62vh}}
.stage .eyebrow{letter-spacing:4px}
.stage h2{font-size:clamp(2.3rem,7vw,5.4rem);line-height:1.02;max-width:12ch;text-shadow:0 10px 50px rgba(0,0,0,.5)}
html[data-mood="dark"] .stage h2{color:#fff}
.stage .cue{position:static;margin-top:10px;opacity:.7}
#heroPh{opacity:.6}
html[data-mood="dark"] #heroPh{opacity:.4}
html[data-mood="dark"] body{background:#05040a}

.brandmark{display:flex;align-items:center;gap:12px;margin-bottom:16px}
.bmk{width:54px;height:54px;flex:0 0 auto;border-radius:15px;overflow:hidden;box-shadow:0 12px 26px rgba(0,0,0,.20)}
.bmk svg{width:100%;height:100%;display:block}
.blogo{width:58px;height:58px;flex:0 0 auto;object-fit:contain;border-radius:14px;background:#fff;padding:7px;box-shadow:0 12px 26px rgba(0,0,0,.14)}
.bwm{font-weight:800;font-size:1.06rem;letter-spacing:.2px;color:var(--text);line-height:1.15}
footer .brandmark{justify-content:center;margin-bottom:12px}
.tiltwrap{transition:transform .18s ease-out}
</style></head><body>
<div id="app"></div>
<script>
var STUDIO_WHATSAPP="94720237972";
var MOOD={cafe:"light",gem:"light",rest:"light",car:"light",gym:"light",salon:"light",mart:"light",fashion:"light"};
var LIGHTBG={rest:"#fff8f1",cafe:"#fdf6ee",gym:"#f0fbf8",car:"#f1f6ff",mart:"#f1fbf2",gem:"#faf6fe",salon:"#fff4fa",fashion:"#fdf4fb"};
var STAGE={rest:"Pull up a chair.",cafe:"Sweetness, crafted daily.",gym:"Step into your strongest self.",car:"Showroom shine, every time.",mart:"Everything, within reach.",gem:"Light that lasts a lifetime.",salon:"Walk in. Glow out.",fashion:"Wear your confidence."};
var B=__BIZDATA__;
var U="https://images.unsplash.com/",OPT="?auto=format&fit=crop&q=74&w=";
function img(id,w){return U+id+OPT+w;}
var T={
 rest:{c1:0xff7a1a,c2:0xffb347,accent:"#ff7a1a",a2:"#ffd27a",tag:"Browse the menu and order on WhatsApp — no app, no commission.",story:"Where the neighbourhood comes to eat. Bold flavours, generous plates and a warm welcome — now one tap away on your phone.",h:"Menu",btn:"See Menu",cta:"Order on WhatsApp",word:"Order",marq:["Fresh","Bold","Local","Made to order","Sizzling","Flavour"],hero:"photo-1552566626-52f8b828add9",band:"photo-1414235077428-338989a2e8c0",gal:["photo-1504674900247-0877df9cc836","photo-1540189549336-e6e99c3679fe","photo-1555939594-58d7cb561ad1","photo-1517248135467-4c7edcad34c4"],items:[["Chicken Kottu",1200,"photo-1504674900247-0877df9cc836"],["Seafood Fried Rice",1450,"photo-1555939594-58d7cb561ad1"],["Devilled Chicken",1350,"photo-1540189549336-e6e99c3679fe"],["Iced Coffee",550,"photo-1461023058943-07fcbe16d735"]]},
 gym:{c1:0x0bc4a8,c2:0x58e0c8,accent:"#0bc4a8",a2:"#b8f0e6",tag:"Pick a package and join today — straight from your phone.",story:"Train hard, feel strong. Modern equipment, expert coaches and a community that keeps you coming back.",h:"Membership packages",btn:"See Packages",cta:"Send join request on WhatsApp",word:"Join request",marq:["Strong","Focused","Energy","No excuses","Results","Train"],hero:"photo-1534438327276-14e5300c3a48",band:"photo-1517836357463-d25dfeac3438",gal:["photo-1571019613454-1cb2f99b2d8b","photo-1534368420009-621bfab424a8","photo-1540497077202-7c8a3999166f","photo-1534438327276-14e5300c3a48"],items:[["1 Month Membership",5000,"photo-1571019613454-1cb2f99b2d8b"],["3 Months Membership",13500,"photo-1534368420009-621bfab424a8"],["12 Months Membership",45000,"photo-1540497077202-7c8a3999166f"],["Personal Training session",2000,"photo-1517836357463-d25dfeac3438"]]},
 car:{c1:0x2f7bff,c2:0x6ea8ff,accent:"#2f7bff",a2:"#bcd6ff",tag:"Choose a service and book a time slot in seconds.",story:"Your car, cared for. From a quick wash to a full detail — booked on WhatsApp, done right.",h:"Services",btn:"See Services",cta:"Book on WhatsApp",word:"Booking",marq:["Shine","Detailed","Protected","Spotless","Fast","Care"],hero:"photo-1605164599901-db7f68c3b1c0",band:"photo-1503376780353-7e6692767b70",gal:["photo-1486006920555-c77dcf18193c","photo-1607860108855-64acf2078ed9","photo-1549317661-bd32c8ce0db2","photo-1552519507-da3b142c6e3d"],items:[["Body Wash",1500,"photo-1486006920555-c77dcf18193c"],["Interior Cleaning",3500,"photo-1549317661-bd32c8ce0db2"],["Cut & Polish",12000,"photo-1503376780353-7e6692767b70"],["Full Service",9500,"photo-1607860108855-64acf2078ed9"]]},
 mart:{c1:0x3fb948,c2:0x7fd98a,accent:"#3fb948",a2:"#cdeccf",tag:"Pick your items and order delivery on WhatsApp.",story:"Your neighbourhood shop, open on every phone. Build a basket and the delivery order drops on WhatsApp.",h:"Order online",btn:"Start Order",cta:"Order on WhatsApp",word:"Order",marq:["Fresh","Daily","Delivered","Everyday","Stocked","Local"],hero:"photo-1542838132-92c53300491e",band:"photo-1578916171728-46686eac8d58",gal:["photo-1556767576-5ec41e3239ea","photo-1583258292688-d0213dc5a3a8","photo-1550989460-0adf9ea622e2","photo-1542838132-92c53300491e"],items:[["Rice 5kg",1300,"photo-1556767576-5ec41e3239ea"],["Milk Powder 400g",1150,"photo-1583258292688-d0213dc5a3a8"],["Eggs (10)",450,"photo-1550989460-0adf9ea622e2"],["Bread",220,"photo-1578916171728-46686eac8d58"]]},
 cafe:{c1:0xd2691e,c2:0xffb6a0,accent:"#c2410c",a2:"#f6cbb0",tag:"Pick your treats and order on WhatsApp — pickup or delivery.",story:"Handmade desserts, rich chocolate and proper coffee. A little corner of joy — now one tap away on your phone.",h:"Order treats",btn:"See Menu",cta:"Order on WhatsApp",word:"Order",marq:["Sweet","Handmade","Chocolate","Fresh baked","Rich","Treat"],hero:"photo-1481391319762-47dff72954d9",band:"photo-1495474472287-4d71bcdd2085",gal:["photo-1551024601-bec78aea704b","photo-1587314168485-3236d6710814","photo-1578985545062-69928b1d9587","photo-1486427944299-d1955d23e34d"],items:[["Chocolate Cake slice",650,"photo-1578985545062-69928b1d9587"],["Brownie",450,"photo-1587314168485-3236d6710814"],["Iced Latte",650,"photo-1495474472287-4d71bcdd2085"],["Dessert Box",1800,"photo-1551024601-bec78aea704b"]]},
 gem:{c1:0x9333ea,c2:0xe0b84c,accent:"#7c3aed",a2:"#e9d5ff",tag:"Browse our collection and send an enquiry on WhatsApp.",story:"Timeless craftsmanship in gold and gemstones. Certified stones, custom designs and a name families trust — now online.",h:"Collection",btn:"View Collection",cta:"Send enquiry on WhatsApp",word:"Enquiry",marq:["Certified","Timeless","Custom","Hand-set","Gold","Trusted"],hero:"photo-1599643478518-a784e5dc4c8f",band:"photo-1515562141207-7a88fb7ce338",gal:["photo-1605100804763-247f67b3557e","photo-1611652022419-a9419f74343d","photo-1535632066927-ab7c9ab60908","photo-1573408301185-9146fe634ad0"],items:[["Gold Ring enquiry",0,"photo-1605100804763-247f67b3557e"],["Gemstone Pendant enquiry",0,"photo-1611652022419-a9419f74343d"],["Custom Design consult",0,"photo-1535632066927-ab7c9ab60908"],["Valuation / Appraisal",0,"photo-1573408301185-9146fe634ad0"]]},
 salon:{c1:0xec4899,c2:0xf9a8d4,accent:"#db2777",a2:"#fbcfe8",tag:"Pick a service and book your slot on WhatsApp.",story:"Look good, feel better. Skilled stylists, a calm space and treatments that keep clients coming back — booked in seconds.",h:"Services & booking",btn:"See Services",cta:"Book on WhatsApp",word:"Booking",marq:["Glow","Styled","Pampered","Fresh","Confident","Care"],hero:"photo-1560066984-138dadb4c035",band:"photo-1522337360788-8b13dee7a37e",gal:["photo-1562322140-8baeececf3df","photo-1595476108010-b4d1f102b1b1","photo-1521590832167-7bcbfaa6381f","photo-1600948836101-f9ffda59d250"],items:[["Haircut & Style",1500,"photo-1562322140-8baeececf3df"],["Hair Colour",4500,"photo-1521590832167-7bcbfaa6381f"],["Facial",3500,"photo-1595476108010-b4d1f102b1b1"],["Bridal Package",25000,"photo-1600948836101-f9ffda59d250"]]},
 fashion:{c1:0xdb2777,c2:0xf9a8d4,accent:"#c026a3",a2:"#f6c9e8",tag:"Browse the latest and reserve your size on WhatsApp.",story:"Everyday style that fits your life. Fresh arrivals, honest quality and sizes that actually fit — now a tap away on your phone.",h:"Shop the looks",btn:"Shop now",cta:"Reserve on WhatsApp",word:"Order",marq:["New in","Style","Everyday","Quality","Fresh fits","Made to wear"],hero:"photo-1558769132-cb1aea458c5e",band:"photo-1445205170230-053b83016050",gal:["photo-1490481651871-ab68de25d43d","photo-1483985988355-763728e1935b","photo-1525507119028-ed4c629a60a3","photo-1551232864-3f0890e580d9"],items:[["Casual Dress",4500,"photo-1595777457583-95e059d581b8"],["Men's Shirt",2800,"photo-1602810318383-e386cc2a3ccf"],["Denim Jeans",3900,"photo-1542272604-787c3835535d"],["Accessories",1500,"photo-1611923134239-b9be5816e23c"]]}
};
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
function initials(name){var w=(name||"").replace(/\((.*?)\)/g,"").split(/\s+/).filter(Boolean);var a=w.slice(0,2).map(function(x){return x[0];}).join("");return (a||(name||"?")[0]||"?").toUpperCase();}
function logoSrcs(biz){var a=[];if(biz.logo)a.push(biz.logo);
 if(biz.fb)a.push("https://graph.facebook.com/"+String(biz.fb).replace(/^.*facebook\.com\//,"").replace(/[/?].*$/,"")+"/picture?type=large&width=256&height=256");
 if(biz.site){var dom=String(biz.site).replace(/^https?:\/\//,"").replace(/\/.*$/,"");a.push("https://logo.clearbit.com/"+dom);a.push("https://www.google.com/s2/favicons?sz=128&domain="+dom);}
 return a;}
function logoBadge(biz,t){var srcs=logoSrcs(biz);
 if(srcs.length){var i=0;var im=el("img");im.className="blogo";im.alt=biz.name+" logo";im.onerror=function(){i++;if(i<srcs.length){im.src=srcs[i];}else{var b=badgeMark(biz,t);if(im.parentNode)im.parentNode.replaceChild(b,im);}};im.src=srcs[0];return im;}
 return badgeMark(biz,t);}
function logoMark(biz,t){var wrap=el("div","brandmark");var srcs=logoSrcs(biz);
 if(srcs.length){var i=0;var im=el("img");im.className="blogo";im.alt=biz.name+" logo";
  im.onerror=function(){i++;if(i<srcs.length){im.src=srcs[i];}else{var b=badgeMark(biz,t);if(im.parentNode)im.parentNode.replaceChild(b,im);}};
  im.src=srcs[0];wrap.appendChild(im);}
 else{wrap.appendChild(badgeMark(biz,t));}
 wrap.appendChild(el("span","bwm",biz.name));return wrap;}
function badgeMark(biz,t){var d=el("div","bmk");var uid=Math.floor(Math.random()*1e6);
 d.innerHTML='<svg viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="g'+uid+'" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="'+t.accent+'"/><stop offset="1" stop-color="'+t.a2+'"/></linearGradient></defs><rect width="64" height="64" rx="16" fill="url(#g'+uid+')"/><text x="32" y="34" text-anchor="middle" dominant-baseline="central" font-family="Poppins,Arial,sans-serif" font-size="25" font-weight="800" fill="#fff">'+initials(biz.name)+'</text></svg>';return d;}
function money(n){return n?("Rs. "+n.toLocaleString("en-US")):"Enquire";}
function waNum(b){return (b.wa||b.phone||"").replace(/\D/g,"").replace(/^0/,"94");}
function safe(src){var d=document.createElement("div");d.style.cssText="width:100%;height:100%;background-size:cover;background-position:center;background-image:radial-gradient(120% 90% at 25% 15%,rgba(255,255,255,.35),rgba(255,255,255,0) 55%),linear-gradient(135deg,var(--a),var(--a2))";var im=new Image();im.onload=function(){d.style.backgroundImage="url('"+src+"')";};im.src=src;return d;}
function demoURL(slug){return location.origin+location.pathname+"#b="+slug;}
var PRICE={rest:30000,cafe:25000,gym:25000,salon:25000,car:25000,mart:20000,gem:35000};
var app=document.getElementById("app");
function titleFromSlug(sl){var s=sl.replace(/[-_]+/g," ").replace(/([a-z])([A-Z])/g,"$1 $2").replace(/\s+/g," ").trim();s=s.replace(/\b\w/g,function(c){return c.toUpperCase();});return s||"Our Business";}
function inferType(sl){var s=sl.toLowerCase();var m=[["gym",/gym|fit|cross|workout|muscle|strong|iron|flex|athlet|lift|train/],["cafe",/cafe|coffee|bake|bakery|dessert|choco|sweet|tea|patiss|cake|brew|donut|pastry/],["salon",/salon|beauty|spa|hair|nail|bridal|glow|makeup|barber|lash|skin/],["car",/car|auto|motor|wash|detail|garage|servic|wheel|tyre|tire|lube|mech/],["mart",/mart|super|grocery|store|foods|stores|market|mini|grocer/],["gem",/gem|jewel|jewell|gold|diamond|silver|karat|ornament|bullion/],["fashion",/fashion|cloth|clothing|wear|boutique|apparel|style|garment|dress|textile|label|threads/],["rest",/rest|resto|kitchen|grill|bbq|biryani|kottu|food|dine|curry|cuisine|spice|tandoor|hotel|lounge|bistro|eatery|podi|podium/]];for(var i=0;i<m.length;i++)if(m[i][1].test(s))return m[i][0];return "rest";}
function synthBiz(sl){var type=inferType(sl),name=titleFromSlug(sl);return {slug:sl,name:name,type:type,area:"Sri Lanka",rating:4.8,reviews:146,wa:STUDIO_WHATSAPP,phone:"+"+STUDIO_WHATSAPP,phone_disp:"Chat on WhatsApp",maps:"",_synth:1};}
function route(){app.innerHTML="";var h=location.hash.replace(/^#/,"");var sl=h.indexOf("b=")===0?decodeURIComponent(h.slice(2)):"";var b=B.filter(function(x){return x.slug===sl;})[0];if(b){renderDemo(b);}else if(sl){renderDemo(synthBiz(sl));}else{renderBoard();}window.scrollTo(0,0);}
window.addEventListener("hashchange",route);

/* ================= BOARD ================= */
function renderBoard(){
 document.documentElement.removeAttribute("data-mood");
 document.documentElement.style.setProperty("--bg","#fbf6ee");
 document.title="Inkora — Leads Board";
 var DONE=JSON.parse(localStorage.getItem("inkora_done")||"{}");
 function save(){localStorage.setItem("inkora_done",JSON.stringify(DONE));}
 var root=el("div");root.id="board";
 var top=el("div","top");var tw=el("div","wrap");
 tw.appendChild(el("h1",null,"Inkora — Leads Board"));
 tw.appendChild(el("div","sub","Highest chance-to-buy first · Preview demo, Call, or WhatsApp · tick when done"));
 var counts=el("div","counts");tw.appendChild(counts);
 var guide=el("details");guide.open=true;guide.style.cssText="margin-top:12px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:4px 14px";
 guide.innerHTML='<summary style="cursor:pointer;font-weight:800;padding:10px 0;color:var(--a)">📞 Cold-call script + pricing guide (tap to open)</summary>'+
  '<div style="font-size:.9rem;line-height:1.7;padding:6px 0 14px;color:#3b2f1e">'+
  '<b>1. Open:</b> “ආයුබෝවන්, [ව්‍यාපාරයේ නම] ථrname da? Mama Inkora Web Studio eken [ඔබෙ නම]. Viniteyak amarunam, 1 minute kathakaramuda?”<br>'+
  '<b>2. Hook:</b> “Oyaage business ekata Google rating eka godak hodai. Namuth online website ekak nathuwa, customers godak FB/phone eken search karanakota apoyi yanawa. Mama oyaage business ekatama lassana website ekak FREE ekata hadala thiyenawa — balanna oona da WhatsApp ekata link eka ewannam.”<br>'+
  '<b>3. Send demo:</b> WhatsApp button eka press karala demo link eka ewanna. “Mehe balanna, phone eken-ma menu/service balala order/book karanna puluwan.”<br>'+
  '<b>4. “FB page ekak thiyenawa” kiuwoth:</b> “FB page eka hoda, namuth eka Google eken hamba wenne naha, sira website ekak wage professional naha. Meka oyaage sorntu address ekak — 24/7 weladapola ekak.”<br>'+
  '<b>5. Price:</b> “Normal eka Rs. 50,000+ wenawa. Habai launch customers 10 denata Rs. 20,000 witharai. Rs. 10,000 advance, live wenna kalin Rs. 10,000. Care eka monthly Rs. 2,500 (optional).”<br>'+
  '<b>6. Free changes:</b> “Demo eka balala, oyaata oona tharam wenaskam — colours, photos, text, prices — FREE karala dennam. Gevanne kamathi unoth witharai, risk ekak naha.”<br>'+
  '<b>7. Close:</b> “Advance eka danna da? Heta wenakota demo eke oyaage real photos daala live karala dennam.”<br>'+
  '<hr style="border:0;border-top:1px solid var(--line);margin:10px 0">'+
  '<b>💰 Pricing guide (suggested value-based):</b><br>'+
  'Mini mart: Rs. 20,000 · Cafe/Chocolate: Rs. 25,000 · Gym: Rs. 25,000 · Salon: Rs. 25,000 · Car service: Rs. 25,000 · Restaurant: Rs. 30,000 · Gem/Jewellery: Rs. 35,000<br>'+
  '<small style="color:var(--muted)">Launch (first 10): Rs. 20,000 flat. Pasuwa business value anuwa uda price. Tool cost = Rs. 0 (free hosting), advance eka profit.</small>'+
  '<hr style="border:0;border-top:1px solid var(--line);margin:10px 0">'+
  '<b>✅ Kamathi unoth — me dewal ahaganna:</b><br>'+
  '• Business name eka (brand eke widihata penna oona widiha)?<br>'+
  '• Logo ekak thiyenawada? (WhatsApp eken ewanna kiyanna)<br>'+
  '• Orders/bookings enna oona WhatsApp number eka?<br>'+
  '• Main products/services + prices (Rs.)?<br>'+
  '• Open hours saha location (Google Maps link)?<br>'+
  '• Real photos 3–5k (products / shop / team)?<br>'+
  '• Kamathi colours / style ekak thiyenawada?<br>'+
  '• FB / Instagram page link?<br>'+
  '• Advance eka danna puluwanda + live karanna date eka?'+
  '</div>';
 tw.appendChild(guide);
 var filters=el("div","filters");tw.appendChild(filters);
 top.appendChild(tw);root.appendChild(top);
 var list=el("div","wrap");list.id="list";root.appendChild(list);
 app.appendChild(root);
 var TYPES=["All","🔥 HOT"].concat(B.map(function(x){return x.typeLabel;}).filter(function(v,i,a){return a.indexOf(v)===i;}));
 var filter="All";
 function waMsg(l){var link=demoURL(l.slug);
  return "Hello "+l.name+" 👋\n\nThis is Inkora Web Studio. We built a FREE demo website for your business — your customers can order & book directly on WhatsApp, with no commission.\n\nSee it here:\n"+link+"\n\nUnlimited free changes. You only pay if you love it.\n\n— Inkora Web Studio";}
 function waIntro(l){return "https://wa.me/"+waNum(l)+"?text="+encodeURIComponent(waMsg(l));}
 function openWA(num,text,btn){var msg=text||"";var copied=false;
   try{if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(msg);copied=true;}}catch(e){}
   if(!copied){try{var ta=document.createElement("textarea");ta.value=msg;ta.style.position="fixed";ta.style.opacity="0";document.body.appendChild(ta);ta.select();document.execCommand("copy");document.body.removeChild(ta);copied=true;}catch(e){}}
   try{window.location.href="whatsapp://send?phone="+num+"&text="+encodeURIComponent(msg);}catch(e){}
   if(btn){var old=btn.parentNode.querySelector(".watip");if(old)old.remove();var h=document.createElement("div");h.className="watip";h.innerHTML=(copied?"\u2713 Message copied. ":"")+"WhatsApp ඊපීමින්... open නොවුණොත්, WhatsApp chat එකක ක්ලික් කරලා <b>Ctrl+V</b> කරන්න. &nbsp;<a href=\"https://web.whatsapp.com/send?phone="+num+"&text="+encodeURIComponent(msg)+"\" target=\"_blank\" rel=\"noopener\" style=\"color:var(--green);font-weight:800;text-decoration:underline\">WhatsApp Web open කරන්න</a>";btn.parentNode.appendChild(h);setTimeout(function(){try{h.remove();}catch(e){}},9000);}}
 function draw(){
  list.innerHTML="";
  var shown=B.filter(function(l){if(filter==="All")return true;if(filter==="🔥 HOT")return l.tier.indexOf("HOT")>=0;return l.typeLabel===filter;});
  shown.forEach(function(l){
   var done=DONE[l.slug];var c=el("div","lead"+(done?" done":""));
   var bcl=l.tier.indexOf("HOT")>=0?"hot":(l.tier.indexOf("WARM")>=0?"warm":"cold");
   var hd=el("div","lhd"),left=el("div");
   left.appendChild(el("div","lnm",l.name));
   left.appendChild(el("div","lmeta",l.typeLabel+" · "+l.area));
   var mt=el("div","lmeta");mt.innerHTML='<span class="stars">★ '+l.rating+'</span> · '+(l.reviews||0).toLocaleString("en-US")+' reviews · '+l.phone_disp;
   left.appendChild(mt);
   var web=el("span","web "+(l.website?"yes":"no"),l.website?"has website":"NO website — needs one");left.appendChild(web);
   left.appendChild(el("div","lmeta","🔎 Lead source: Google Maps"));
   left.appendChild(el("div","lmeta","💰 Suggested price: Rs. "+(PRICE[l.type]||20000).toLocaleString("en-US")));
   hd.appendChild(left);hd.appendChild(el("span","badge "+bcl,l.tier));c.appendChild(hd);
   var acts=el("div","acts");
   var dm=el("a","demo","👁 Preview demo");dm.href="#b="+l.slug;
   var cl=el("a","call","📞 Call");cl.href="tel:"+l.phone;
   var mp=el("a",null,"🗺 Maps");mp.href=l.maps||("https://maps.google.com/maps?q="+encodeURIComponent(l.name));mp.target="_blank";mp.rel="noopener";
   var wa=el("a","wa","🟢 WhatsApp");wa.href="#";wa.rel="noopener";wa.onclick=function(e){e.preventDefault();openWA(waNum(l),waMsg(l),wa);};
   var dn=el("button","done"+(done?" on":""),done?"✓ Done":"Mark done");
   dn.onclick=function(){if(DONE[l.slug])delete DONE[l.slug];else DONE[l.slug]=1;save();draw();};
   acts.appendChild(dm);acts.appendChild(cl);acts.appendChild(mp);acts.appendChild(wa);acts.appendChild(dn);
   c.appendChild(acts);list.appendChild(c);
  });
  counts.innerHTML='<span class="pill">Total: '+B.length+'</span><span class="pill"><b>🔥 '+B.filter(function(x){return x.tier.indexOf("HOT")>=0;}).length+' HOT</b></span><span class="pill">⭐ '+B.filter(function(x){return x.tier.indexOf("WARM")>=0;}).length+' WARM</span><span class="pill">Done: '+Object.keys(DONE).length+'</span>';
 }
 TYPES.forEach(function(t){var b=el("button",t==="All"?"on":null,t);b.onclick=function(){filter=t;[].forEach.call(filters.children,function(x){x.className=(x.textContent===t)?"on":"";});draw();};filters.appendChild(b);});
 draw();
}

/* load heavy libs ONLY when a demo is opened (keeps the board instant) */
function loadLibs(cb){if(window.__libs){cb();return;}var u=["https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js","https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js","https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js","https://cdn.jsdelivr.net/npm/@studio-freight/lenis@1.0.42/dist/lenis.min.js"];var i=0;(function n(){if(i>=u.length){window.__libs=1;cb();return;}var sc=document.createElement("script");sc.src=u[i++];sc.onload=n;sc.onerror=n;document.head.appendChild(sc);})();}
/* ================= DEMO ================= */
function renderDemo(biz){
 var t=T[biz.type]||T.rest,items=(biz.items&&biz.items.length)?biz.items:t.items,qty=items.map(function(){return 0;});qty[0]=1;
 var wn=waNum(biz);
 var IMG=function(v,w){return (/^https?:|^img\/|^\.\/|\.(jpg|jpeg|png|webp|gif)(\?|$)/i.test(v))?v:img(v,w);};
 var P=(biz.imgs&&biz.imgs.length)?biz.imgs:null;
 var HERO=P?P[0]:t.hero,BAND=P?(P[1]||P[0]):t.band,GAL=P?P:t.gal;
 var itemImg=function(ix){return P?P[ix%P.length]:items[ix][2];};
 var pool=[HERO,BAND].concat(GAL).concat(items.map(function(it,ix){return itemImg(ix);})).filter(function(v,i,a){return a.indexOf(v)===i;});
 var prog=el("div");prog.id="prog";app.appendChild(prog);
 document.title=biz.name;
 var mood=t.mood||MOOD[biz.type]||"light";document.documentElement.setAttribute("data-mood",mood);document.documentElement.style.setProperty("--a",t.accent);document.documentElement.style.setProperty("--a2",t.a2);document.documentElement.style.setProperty("--bg",(mood==="light"&&LIGHTBG[biz.type])?LIGHTBG[biz.type]:"#fbf6ee");
 var back=el("a","back","← All leads");back.href="#";app.appendChild(back);
 var muted=false,AC;
 function beep(k){if(muted)return;try{if(!AC)AC=new (window.AudioContext||window.webkitAudioContext)();if(AC.state==="suspended")AC.resume();var now=AC.currentTime;
  if(k==="chime"){[523.25,659.25,783.99].forEach(function(f,i){var o=AC.createOscillator(),g=AC.createGain();o.type="sine";o.frequency.value=f;o.connect(g);g.connect(AC.destination);var s=now+i*.09;g.gain.setValueAtTime(.0001,s);g.gain.exponentialRampToValueAtTime(.09,s+.02);g.gain.exponentialRampToValueAtTime(.0001,s+.45);o.start(s);o.stop(s+.5);});}
  else{var o=AC.createOscillator(),g=AC.createGain();o.type="triangle";o.frequency.setValueAtTime(k==="minus"?520:430,now);o.frequency.exponentialRampToValueAtTime(k==="minus"?330:680,now+.08);o.connect(g);g.connect(AC.destination);g.gain.setValueAtTime(.0001,now);g.gain.exponentialRampToValueAtTime(.08,now+.015);g.gain.exponentialRampToValueAtTime(.0001,now+.16);o.start(now);o.stop(now+.18);}}catch(e){}}

 var hero=el("div","hero");var ph=el("div","ph");ph.id="heroPh";var heroFall=mood==="dark"?"linear-gradient(135deg,#1c150d,#0c0a09)":"linear-gradient(135deg,#ffe8cf,#fbf6ee)";ph.style.backgroundImage="url('"+IMG(HERO,1700)+"'), "+heroFall;hero.appendChild(ph);
 hero.appendChild(el("div","shade"));var cv=el("canvas");cv.id="scene";app.appendChild(cv);
 var hw=el("div","wrap");var card=el("div","hcard");
 var hb=el("div","hbrand");hb.appendChild(logoBadge(biz,t));card.appendChild(hb);
 var h1=el("h1","big");var ww=biz.name.split(" ");ww.forEach(function(wd,i){h1.appendChild(el("span","w",wd));if(i<ww.length-1)h1.appendChild(document.createTextNode(" "));});card.appendChild(h1);
 var meta=el("div","hmeta");var ms=el("span");ms.textContent="📍 "+biz.area;var md=el("span","dot");md.textContent="·";var mr=el("span","st");mr.textContent="★ "+(biz.rating).toFixed(1)+" ("+(biz.reviews).toLocaleString("en-US")+")";meta.appendChild(ms);meta.appendChild(md);meta.appendChild(mr);card.appendChild(meta);
 card.appendChild(el("p","tag",t.tag));
 var b1=el("a","btn main",t.btn);b1.href="#order";
 var bw=el("a","btn wa2","🟢 WhatsApp");bw.href="#";bw.rel="noopener";bw.onclick=function(e){e.preventDefault();location.href="https://wa.me/"+waNum(biz)+"?text="+encodeURIComponent("Hi "+biz.name+" — I'd like to enquire 🙂");};
 var b2=el("a","btn ghost","📞 Call");b2.href="tel:"+biz.phone;
 var b3=el("a","btn ghost","🗺 Maps");b3.href=biz.maps||("https://maps.google.com/maps?q="+encodeURIComponent(biz.name));b3.target="_blank";b3.rel="noopener";
 var prim=el("div","ctarow");prim.appendChild(b1);prim.appendChild(bw);
 var sec=el("div","ctarow");sec.appendChild(b2);sec.appendChild(b3);
 var cta=el("div","cta");cta.appendChild(prim);cta.appendChild(sec);card.appendChild(cta);
 hw.appendChild(card);hero.appendChild(hw);
 hero.appendChild(el("div","cue","SCROLL ↓"));app.appendChild(hero);

 var mq=el("div","marq");var row=el("div","row");t.marq.concat(t.marq).forEach(function(wd){row.appendChild(el("span",null,wd));row.appendChild(el("span","dot","•"));});mq.appendChild(row);app.appendChild(mq);

 var sst=el("div","sec"),sw=el("div","wrap"),grid=el("div","story"),lft=el("div","lft");
 lft.appendChild(el("div","eyebrow rv","Our story"));lft.appendChild(el("h2","rv","More than a "+(biz.type==="rest"?"meal":biz.type==="gym"?"workout":biz.type==="car"?"wash":biz.type==="salon"?"visit":biz.type==="gem"?"purchase":biz.type==="cafe"?"treat":"shop")));
 lft.appendChild(el("p","big rv",t.story));
 var pic=el("div","pic rv");var pph=el("div","ph");pph.id="storyPh";pph.style.backgroundImage="url('"+IMG(BAND,1200)+"')";pic.appendChild(pph);
 grid.appendChild(lft);grid.appendChild(pic);sw.appendChild(grid);sst.appendChild(sw);app.appendChild(sst);
 var stg=el("div","stage");stg.appendChild(el("div","eyebrow rv","Scroll to shape the space"));stg.appendChild(el("h2","rv",STAGE[biz.type]||"Step inside."));stg.appendChild(el("div","cue","KEEP SCROLLING ↓"));app.appendChild(stg);

 var sts=el("div","sec"),stw=el("div","wrap"),st=el("div","stats");
 [[biz.rating,"Google rating",1],[biz.reviews,"Happy reviews",0],[7,"Days open",0],[1,"Tap to order",0]].forEach(function(s){var d=el("div","stat rv"),n=el("div","n","0");n.dataset.to=s[0];n.dataset.dec=s[2];d.appendChild(n);d.appendChild(el("div","l",s[1]));st.appendChild(d);});
 stw.appendChild(st);sts.appendChild(stw);app.appendChild(sts);

 var fs=el("div","sec"),fw=el("div","wrap");fw.appendChild(el("div","eyebrow rv","Featured"));fw.appendChild(el("h2","rv",t.h));fw.appendChild(el("p","lead2 rv","A few of our favourites — swipe through."));fs.appendChild(fw);
 var feat=el("div","feat");items.forEach(function(it,ix){var d=el("div","dish");d.appendChild(safe(IMG(itemImg(ix),700)));var cap=el("div","cap");cap.appendChild(document.createTextNode(it[0]));cap.appendChild(el("small",null,money(it[1])));d.appendChild(cap);feat.appendChild(d);});fs.appendChild(feat);app.appendChild(fs);

 var gs=el("div","sec"),gw=el("div","wrap");gw.appendChild(el("div","eyebrow rv","Gallery"));gw.appendChild(el("h2","rv","Take a look"));gw.appendChild(el("p","lead2 rv","A glimpse of what we do."));
 var gal=el("div","gal6");pool.slice(0,6).forEach(function(id,i){var c=el("div","c rv tiltwrap"+(i===0?" big":""));c.appendChild(safe(IMG(id,820)));gal.appendChild(c);});gw.appendChild(gal);gs.appendChild(gw);app.appendChild(gs);
 var BL={rest:"From our kitchen to your table",cafe:"A little corner of sweetness",gym:"Your strongest self starts here",car:"Driven back to showroom shine",mart:"Everything you need, delivered",gem:"Crafted to last a lifetime",salon:"Walk in. Glow out.",fashion:"Find your next favourite"};
 var bandImg=pool[2]||t.band;var b2=el("div","band2");var b2ph=el("div","ph");b2ph.id="band2Ph";b2ph.style.backgroundImage="url('"+IMG(bandImg,1600)+"')";b2.appendChild(b2ph);b2.appendChild(el("div","ov"));b2.appendChild(el("h2",null,BL[biz.type]||"Made with care, served with a smile"));app.appendChild(b2);

 var os=el("div","sec");os.id="order";var ow=el("div","wrap");ow.appendChild(el("div","eyebrow rv",t.word));ow.appendChild(el("h2","rv",t.h));ow.appendChild(el("p","lead2 rv","Pick, see the total, send in one tap — it lands on WhatsApp."));
 var cols=el("div","cols"),ocard=el("div","card rv"),box=el("div");
 var tot=el("div","total"),totV=el("span");tot.appendChild(el("span",null,"Total"));tot.appendChild(totV);
 var wa=el("button","wa");wa.type="button";wa.appendChild(document.createTextNode("🟢 "+t.cta));var hint=el("div","hint");
 function total(){return items.reduce(function(s,it,i){return s+it[1]*qty[i];},0);}
 function draw(){box.textContent="";items.forEach(function(it,i){var r=el("div","item"),n=el("div");n.appendChild(el("b",null,it[0]));n.appendChild(el("small",null,money(it[1])));
   var q=el("div","qty"),m=el("button",null,"−"),c=el("span",null,qty[i]),p=el("button",null,"+");m.type=p.type="button";
   m.onclick=function(){if(qty[i]>0){qty[i]--;draw();beep("minus");}};p.onclick=function(){qty[i]++;draw();beep("pop");};
   q.appendChild(m);q.appendChild(c);q.appendChild(p);r.appendChild(n);r.appendChild(q);box.appendChild(r);});totV.textContent=money(total());hint.style.display="none";}
 wa.onclick=function(){var L=[];items.forEach(function(it,i){if(qty[i])L.push(qty[i]+" x "+it[0]);});if(!L.length){hint.textContent="Pick at least one first.";hint.style.display="block";return;}
   beep("chime");var txt=t.word+" from your website:\n\n"+L.join("\n")+(total()?("\nTotal: "+money(total())):"")+"\n\nName:\nPhone:";
   window.location.href="https://wa.me/"+wn+"?text="+encodeURIComponent(txt);hint.textContent="Opening WhatsApp to "+biz.name+" ("+biz.phone_disp+")…";hint.style.display="block";};
 ocard.appendChild(box);ocard.appendChild(tot);ocard.appendChild(wa);ocard.appendChild(hint);
 var info=el("div","card rv info");[["📍 Location",biz.area+" · tap Maps for directions"],["📞 Call",biz.phone_disp],["🕒 Hours","Mon–Sun · 9:00–21:00"],["⭐ Rating",(biz.rating).toFixed(1)+" ("+(biz.reviews).toLocaleString("en-US")+" reviews)"]].forEach(function(r){var p=el("p");p.appendChild(el("b",null,r[0]));p.appendChild(document.createTextNode(r[1]));info.appendChild(p);});
 cols.appendChild(ocard);cols.appendChild(info);ow.appendChild(cols);os.appendChild(ow);app.appendChild(os);draw();

 var rs=el("div","sec"),rw=el("div","wrap");rw.appendChild(el("div","eyebrow rv","Word of mouth"));rw.appendChild(el("h2","rv","Loved by locals"));
 var revs=el("div","revs");[["Best in the area, hands down. Quick and friendly.","— Google reviewer"],["Came once and now we’re here every week.","— Regular customer"],["Ordering on WhatsApp is so easy.","— Happy customer"]].forEach(function(r){var c=el("div","rev rv");c.appendChild(el("div","s","★★★★★"));c.appendChild(el("p",null,r[0]));c.appendChild(el("div","who",r[1]));revs.appendChild(c);});rw.appendChild(revs);rs.appendChild(rw);app.appendChild(rs);

 var ft=el("footer"),ftw=el("div","wrap");ftw.innerHTML='<b style="font-size:1.2rem">'+biz.name+'</b><br>'+biz.area+' · '+biz.phone_disp+'<br><span style="font-size:.8rem">Sample website by Inkora Web Studio</span>';var fm=logoMark(biz,t);ftw.insertBefore(fm,ftw.firstChild);ft.appendChild(ftw);app.appendChild(ft);

 /* sound touches + hover-tilt */
 var welcomed=false;function welcome(){if(welcomed)return;welcomed=true;try{beep("chime");}catch(e){}}
 ["pointerdown","touchstart","keydown","wheel","scroll"].forEach(function(ev){window.addEventListener(ev,welcome,{once:true,passive:true});});
 [].forEach.call(document.querySelectorAll(".hcard .btn, .back, #order .wa"),function(b){b.addEventListener("pointerenter",function(){beep("pop");});});
 [].forEach.call(document.querySelectorAll(".tiltwrap"),function(c){
  c.addEventListener("pointermove",function(e){var r=c.getBoundingClientRect();var x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.transform="perspective(720px) rotateY("+(x*8)+"deg) rotateX("+(-y*8)+"deg) scale(1.03)";});
  c.addEventListener("pointerleave",function(){c.style.transform="";});});

 function scene3d(){if(typeof THREE==="undefined")return;var R;try{R=new THREE.WebGLRenderer({canvas:cv,antialias:true,alpha:true});}catch(e){return;}
  var small=innerWidth<820;R.setPixelRatio(Math.min(devicePixelRatio||1,small?1:1.5));
  if(THREE.ACESFilmicToneMapping){R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=1.08;}
  var dark=(document.documentElement.getAttribute("data-mood")==="dark");
  var S=new THREE.Scene(),C=new THREE.PerspectiveCamera(55,1,.1,140);C.position.z=9;var G=new THREE.Group();S.add(G);
  try{var ec=document.createElement("canvas");ec.width=16;ec.height=256;var eg=ec.getContext("2d"),gr=eg.createLinearGradient(0,0,0,256);if(dark){gr.addColorStop(0,"#45371f");gr.addColorStop(.5,"#1a130c");gr.addColorStop(1,"#05040a");}else{gr.addColorStop(0,"#ffffff");gr.addColorStop(.5,"#e9dec4");gr.addColorStop(1,"#4a3f2c");}eg.fillStyle=gr;eg.fillRect(0,0,16,256);var et=new THREE.CanvasTexture(ec);et.mapping=THREE.EquirectangularReflectionMapping;var pm=new THREE.PMREMGenerator(R);S.environment=pm.fromEquirectangular(et).texture;et.dispose();}catch(e){}
  var geo=biz.type==="gym"?new THREE.OctahedronGeometry(2.0,0):biz.type==="car"?new THREE.TorusGeometry(1.5,.55,20,80):(biz.type==="mart"||biz.type==="gem")?new THREE.DodecahedronGeometry(2.0,0):new THREE.IcosahedronGeometry(2.0,0);
  var metal=(biz.type==="gem"||biz.type==="car");
  var core=new THREE.Mesh(geo,new THREE.MeshPhysicalMaterial({color:t.c1,roughness:.15,metalness:metal?1:.3,clearcoat:1,clearcoatRoughness:.1,transmission:(biz.type==="gem"?.6:0),thickness:1.3,envMapIntensity:1.4,emissive:new THREE.Color(t.c1),emissiveIntensity:.12,flatShading:true}));G.add(core);
  var wire=new THREE.Mesh(new THREE.IcosahedronGeometry(2.9,1),new THREE.MeshBasicMaterial({color:t.c2,wireframe:true,transparent:true,opacity:.26}));G.add(wire);
  var rings=[];var RN=small?5:7;for(var r=0;r<RN;r++){var rg=new THREE.Mesh(new THREE.TorusGeometry(4.0+r*0.25,0.05,8,96),new THREE.MeshBasicMaterial({color:(r%2?t.c2:t.c1),transparent:true,opacity:.5,blending:THREE.AdditiveBlending,depthWrite:false}));rg.position.z=-r*5;rg.rotation.x=Math.PI/2*(r%2?1:.55);rings.push(rg);S.add(rg);}
  var n=small?150:440,pos=new Float32Array(n*3);for(var i=0;i<n*3;i++)pos[i]=(Math.random()-.5)*46;var pgm=new THREE.BufferGeometry();pgm.setAttribute("position",new THREE.BufferAttribute(pos,3));
  S.add(new THREE.Points(pgm,new THREE.PointsMaterial({color:t.c2,size:.05,transparent:true,opacity:.65,depthWrite:false,blending:THREE.AdditiveBlending})));
  S.add(new THREE.AmbientLight(0xffffff,dark?.35:.55));var l1=new THREE.PointLight(0xffffff,2,90);l1.position.set(6,6,9);S.add(l1);var l2=new THREE.PointLight(t.c2,1.6,90);l2.position.set(-8,-4,6);S.add(l2);var l3=new THREE.PointLight(t.c1,1.2,90);l3.position.set(0,5,-8);S.add(l3);
  function size(){var w=cv.clientWidth||innerWidth,h=cv.clientHeight||innerHeight;if(!w||!h)return;R.setSize(w,h,false);C.aspect=w/h;C.updateProjectionMatrix();}size();addEventListener("resize",size);
  var mx=0,my=0;addEventListener("pointermove",function(e){mx=e.clientX/innerWidth-.5;my=e.clientY/innerHeight-.5;},{passive:true});
  var vis=true;if("IntersectionObserver" in window)new IntersectionObserver(function(e){vis=e[0].isIntersecting;}).observe(cv);
  var still=matchMedia("(prefers-reduced-motion: reduce)").matches;
  var tmp=new THREE.Color(),cA=new THREE.Color(t.c1),cB=new THREE.Color(t.c2),sp=0;
  (function f(ms){if(!still)requestAnimationFrame(f);if(!vis||document.hidden)return;
    var s=(ms||0)*.001;var de=document.documentElement;var max=(de.scrollHeight-de.clientHeight)||1;var p=Math.max(0,Math.min(1,(de.scrollTop||window.pageYOffset||0)/max));sp+=(p-sp)*.1;
    C.position.z=9-sp*13;C.position.y=sp*1.5;C.position.x=0;C.lookAt(0,0,-sp*6);core.material.emissiveIntensity=.12+sp*.5;
    core.rotation.y=s*.25+sp*Math.PI*2;core.rotation.x=s*.12+sp*1.2;core.scale.setScalar(1+sp*.55);
    wire.rotation.y=-s*.1-sp*1.6;wire.scale.setScalar(1+sp*.95);
    G.rotation.y+=((mx*.5)-G.rotation.y)*.05;G.rotation.x+=((my*.3)-G.rotation.x)*.05;G.position.x+=((Math.sin(sp*Math.PI)*3.0)-G.position.x)*.08;
    for(var k=0;k<rings.length;k++){rings[k].rotation.z=s*(.1+k*.03)+sp*2.2;var dz=C.position.z-rings[k].position.z;rings[k].material.opacity=Math.max(0,.42-Math.abs(dz)*.05);}
    l1.intensity=1.8+sp*1.8;l2.position.x=-8+Math.sin(s*.4)*3;tmp.copy(cA).lerp(cB,sp);l3.color.copy(tmp);l3.intensity=1.0+sp*1.5;
    R.render(S,C);})(0);
  }
 function startAnim(){if(typeof gsap==="undefined")return;document.body.classList.add("gsafe");gsap.registerPlugin(ScrollTrigger);
  var sm=innerWidth<820;
  var reduce=matchMedia("(prefers-reduced-motion: reduce)").matches;
  if(!sm&&!reduce&&window.Lenis){try{var lenis=new Lenis({duration:1.15,smoothWheel:true,wheelMultiplier:1,touchMultiplier:1.5});lenis.on("scroll",ScrollTrigger.update);gsap.ticker.add(function(time){lenis.raf(time*1000);});gsap.ticker.lagSmoothing(0);}catch(e){}}
  gsap.set(".rv",{y:52,autoAlpha:0,scale:.965});
  gsap.timeline({delay:.15}).from(".hcard h1 .w",{yPercent:120,autoAlpha:0,duration:.75,stagger:.07,ease:"power3.out"}).from(".hcard .hbrand,.hcard .hmeta,.hcard .tag,.hcard .cta",{y:22,autoAlpha:0,duration:.6,stagger:.12,ease:"power3.out"},"-=.35");
  gsap.utils.toArray(".rv").forEach(function(e,i){var dx=sm?0:(i%2?30:-30);gsap.fromTo(e,{x:dx},{x:0,y:0,autoAlpha:1,scale:1,duration:1,ease:"power4.out",scrollTrigger:{trigger:e,start:"top 88%"}});});
  gsap.set(".gal6 .c",{rotateX:sm?0:16,transformOrigin:"50% 85%"});gsap.to(".gal6 .c",{y:0,autoAlpha:1,rotateX:0,duration:.85,stagger:.09,ease:"power3.out",scrollTrigger:{trigger:".gal6",start:"top 82%"}});
  var pb=document.getElementById("prog");addEventListener("scroll",function(){var h=document.documentElement;pb.style.width=(h.scrollTop/(h.scrollHeight-h.clientHeight||1)*100)+"%";},{passive:true});
  if(!sm){
   gsap.to("#band2Ph",{yPercent:22,ease:"none",scrollTrigger:{trigger:".band2",start:"top bottom",end:"bottom top",scrub:true}});
   gsap.to("#heroPh",{yPercent:16,scale:1.14,ease:"none",scrollTrigger:{trigger:".hero",start:"top top",end:"bottom top",scrub:true}});
   gsap.to("#storyPh",{yPercent:18,ease:"none",scrollTrigger:{trigger:".story",start:"top bottom",end:"bottom top",scrub:true}});
   gsap.to(".story .lft",{yPercent:-5,ease:"none",scrollTrigger:{trigger:".story",start:"top bottom",end:"bottom top",scrub:true}});
   gsap.to(".feat",{yPercent:-4,ease:"none",scrollTrigger:{trigger:".feat",start:"top bottom",end:"bottom top",scrub:true}});
   gsap.from(".dish",{autoAlpha:0,yPercent:8,rotateX:16,duration:.85,stagger:.08,ease:"power3.out",scrollTrigger:{trigger:".feat",start:"top 86%"}});
   gsap.fromTo(".stage h2",{scale:.82,autoAlpha:.5},{scale:1.04,autoAlpha:1,ease:"none",scrollTrigger:{trigger:".stage",start:"top bottom",end:"bottom top",scrub:true}});
   gsap.fromTo(".band2 h2",{scale:.86,yPercent:12},{scale:1.02,yPercent:-8,ease:"none",scrollTrigger:{trigger:".band2",start:"top bottom",end:"bottom top",scrub:true}});
   gsap.to(".marq .row",{xPercent:-6,ease:"none",scrollTrigger:{trigger:".marq",start:"top bottom",end:"bottom top",scrub:true}});
  }
  gsap.utils.toArray(".stat .n").forEach(function(n){var to=parseFloat(n.dataset.to),dec=+n.dataset.dec,o={v:0};gsap.to(o,{v:to,duration:1.5,ease:"power1.out",scrollTrigger:{trigger:n,start:"top 90%"},onUpdate:function(){n.textContent=dec?o.v.toFixed(1):Math.round(o.v).toLocaleString("en-US");}});});
 }
 loadLibs(function(){scene3d();startAnim();});
}
route();
</script></body></html>'''
HTML = HTML.replace('__BIZDATA__', B_JS)
open('/home/claude/inkora.html','w',encoding='utf-8').write(HTML)
open('/home/claude/index.html','w',encoding='utf-8').write(HTML)
print("written", len(HTML), "bytes,", len(B), "businesses")
