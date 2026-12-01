"""Futuristic glass / mirror theme. Appended after the base CSS so it overrides it."""

THEME = r"""
/* ===== palette ===== */
:root{
 --bg:#eef2fb;--panel:rgba(255,255,255,.55);--panel-strong:rgba(255,255,255,.72);--ink:#0f1628;--muted:#4f5b75;
 --line:rgba(30,50,110,.14);--accent:#0a7cff;--accent2:#b026ff;--accent-soft:rgba(10,124,255,.10);
 --code-bg:rgba(9,14,30,.92);--tip:rgba(0,200,160,.10);--glow:rgba(10,124,255,.25);
 --easy:#00b386;--intermediate:#e39400;--hard:#ff3b6b;
 --bg-grad:radial-gradient(1200px 700px at 10% -10%,rgba(10,124,255,.22),transparent 60%),
           radial-gradient(900px 600px at 110% 10%,rgba(176,38,255,.18),transparent 60%),
           radial-gradient(800px 600px at 50% 120%,rgba(0,220,200,.16),transparent 60%),linear-gradient(180deg,#f4f7ff,#e8edf8);
 --grid:rgba(30,60,140,.06);--shine:rgba(255,255,255,.9);
}
[data-theme=dark]{
 --bg:#05070f;--panel:rgba(18,24,44,.55);--panel-strong:rgba(20,28,52,.78);--ink:#e8f1ff;--muted:#8fa0c3;
 --line:rgba(120,170,255,.16);--accent:#38e1ff;--accent2:#c15bff;--accent-soft:rgba(56,225,255,.10);
 --code-bg:rgba(3,6,16,.85);--tip:rgba(0,255,200,.07);--glow:rgba(56,225,255,.35);
 --easy:#19f5b0;--intermediate:#ffbe3b;--hard:#ff4d7e;
 --bg-grad:radial-gradient(1100px 700px at 8% -10%,rgba(56,225,255,.16),transparent 60%),
           radial-gradient(900px 650px at 105% 5%,rgba(193,91,255,.18),transparent 60%),
           radial-gradient(900px 650px at 50% 115%,rgba(0,255,190,.10),transparent 60%),linear-gradient(180deg,#05070f,#070b18);
 --grid:rgba(120,170,255,.05);--shine:rgba(255,255,255,.14);
}

/* ===== background: gradient + tech grid + drifting orbs ===== */
html{background:var(--bg)}
body{background:var(--bg-grad);background-attachment:fixed;color:var(--ink);font-family:"Segoe UI Variable","Segoe UI",Inter,system-ui,-apple-system,Roboto,sans-serif}
body::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:-1;
 background-image:linear-gradient(var(--grid) 1px,transparent 1px),linear-gradient(90deg,var(--grid) 1px,transparent 1px);
 background-size:44px 44px;mask-image:radial-gradient(ellipse at 50% 30%,#000 30%,transparent 80%);-webkit-mask-image:radial-gradient(ellipse at 50% 30%,#000 30%,transparent 80%)}
body::after{content:"";position:fixed;width:520px;height:520px;border-radius:50%;left:60%;top:55%;pointer-events:none;z-index:-1;
 background:radial-gradient(circle,var(--glow),transparent 65%);filter:blur(30px);animation:drift 26s ease-in-out infinite alternate}
@keyframes drift{0%{transform:translate(0,0)}50%{transform:translate(-45vw,-30vh)}100%{transform:translate(-10vw,-60vh)}}

/* ===== glass surfaces ===== */
header,section.lesson,.card,.wrap>.how,nav,.runbox{
 background:var(--panel);backdrop-filter:blur(18px) saturate(160%);-webkit-backdrop-filter:blur(18px) saturate(160%);
 border:1px solid var(--line)}
header{background:var(--panel-strong);border-width:0 0 1px;box-shadow:0 8px 30px rgba(0,0,0,.12)}
header::after{content:"";position:absolute;left:0;right:0;bottom:-1px;height:1px;background:linear-gradient(90deg,transparent,var(--accent),var(--accent2),transparent);opacity:.8}
header h1{font-weight:700;letter-spacing:.02em}header h1 .grad{background:linear-gradient(90deg,var(--ink),var(--accent));-webkit-background-clip:text;background-clip:text;color:transparent}
nav{background:transparent;backdrop-filter:none;-webkit-backdrop-filter:none;border-width:0 1px 0 0}
section.lesson{position:relative;border-radius:18px;box-shadow:0 10px 40px rgba(0,0,0,.10),inset 0 1px 0 var(--shine);overflow:hidden}
section.lesson::before{content:"";position:absolute;inset:0 0 auto 0;height:1px;background:linear-gradient(90deg,transparent,var(--accent),var(--accent2),transparent);opacity:.55}
section.lesson h2{font-size:23px;letter-spacing:.01em}
.secno{font-family:ui-monospace,"Cascadia Code",Consolas,monospace;color:var(--accent);text-shadow:0 0 12px var(--glow)}
.part-title{font-family:ui-monospace,"Cascadia Code",Consolas,monospace;letter-spacing:.22em;color:var(--accent);border-bottom:1px solid var(--line)}
.part-title::before{content:"// "}

/* ===== nav ===== */
nav .part{font-family:ui-monospace,Consolas,monospace;letter-spacing:.16em;color:var(--accent);opacity:.85}
nav a{border:1px solid transparent;transition:background .15s,border-color .15s}
nav a:hover{background:var(--accent-soft);border-color:var(--line)}
nav a.cur{background:linear-gradient(90deg,var(--accent-soft),transparent);border-color:var(--line);color:var(--accent);box-shadow:inset 3px 0 0 var(--accent)}
.filter{background:var(--panel);border:1px solid var(--line);border-radius:10px;backdrop-filter:blur(10px)}
.filter:focus{outline:none;border-color:var(--accent);box-shadow:0 0 0 3px var(--accent-soft),0 0 18px var(--glow)}

/* ===== chips, buttons ===== */
.tier{border:1px solid currentColor;background:transparent!important;font-family:ui-monospace,Consolas,monospace;letter-spacing:.08em;text-transform:uppercase;box-shadow:0 0 12px currentColor inset,0 0 10px rgba(0,0,0,.0)}
.t-easy{color:var(--easy)}.t-intermediate{color:var(--intermediate)}.t-hard{color:var(--hard)}
.tool,#totop{background:var(--panel);border:1px solid var(--line);color:var(--ink);backdrop-filter:blur(10px)}
.tool:hover,#totop:hover{border-color:var(--accent);box-shadow:0 0 16px var(--glow)}
#prog{background:linear-gradient(90deg,var(--accent),var(--accent2));box-shadow:0 0 12px var(--glow)}

/* ===== code ===== */
pre{background:var(--code-bg);border:1px solid rgba(120,170,255,.18);border-radius:14px;box-shadow:inset 0 1px 0 rgba(255,255,255,.06),0 10px 30px rgba(0,0,0,.25)}
pre .copy{background:rgba(56,225,255,.12);color:#bff4ff;border:1px solid rgba(56,225,255,.3)}
pre .copy:hover{box-shadow:0 0 12px rgba(56,225,255,.5)}
.k{color:#ff79f2}.s{color:#7dffb3}.c{color:#6b7fa8}.n{color:#ffb86b}.f{color:#5fd4ff}.t{color:#ff6b9a}.a{color:#ffd866}
p code,li code,td code,.runbox code{background:var(--accent-soft);border:1px solid var(--line);color:var(--ink)}

/* ===== run box ===== */
.runbox{border-radius:0 0 14px 14px;border-top:0;background:var(--panel-strong)}
.runbox .tag{background:linear-gradient(90deg,var(--easy),var(--accent));color:#001018;box-shadow:0 0 12px var(--glow)}
pre.out{background:rgba(0,8,6,.88);color:#9dffcf;border:1px solid rgba(25,245,176,.25);font-family:ui-monospace,"Cascadia Code",Consolas,monospace}
pre.out .typed{color:#ffd866;text-shadow:0 0 8px rgba(255,216,102,.5)}
iframe.preview{border:1px solid var(--line);border-radius:12px;box-shadow:0 8px 30px rgba(0,0,0,.2)}

/* ===== tables, callouts ===== */
table{border-collapse:separate;border-spacing:0;border:1px solid var(--line);border-radius:12px;overflow:hidden}
th,td{border:0;border-bottom:1px solid var(--line)}tr:last-child td{border-bottom:0}
th{background:linear-gradient(90deg,var(--accent-soft),transparent);font-family:ui-monospace,Consolas,monospace;font-size:12.5px;letter-spacing:.06em;text-transform:uppercase}
tbody tr:hover td{background:var(--accent-soft)}
blockquote{background:var(--tip);border-left:3px solid var(--easy);border-radius:0 12px 12px 0;box-shadow:inset 0 0 0 1px var(--line)}
a{color:var(--accent)}

/* ===== index ===== */
.hero h1{font-size:40px;letter-spacing:-.01em}.hero h1 .grad{background:linear-gradient(90deg,var(--ink) 20%,var(--accent) 60%,var(--accent2));-webkit-background-clip:text;background-clip:text;color:transparent}
.card{border-radius:18px;position:relative;overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.10),inset 0 1px 0 var(--shine);transition:transform .2s,box-shadow .2s,border-color .2s}
.card::after{content:"";position:absolute;top:-60%;left:-60%;width:60%;height:220%;transform:rotate(25deg);
 background:linear-gradient(90deg,transparent,rgba(255,255,255,.18),transparent);transition:left .6s}
.card:hover{transform:translateY(-4px);border-color:var(--accent);box-shadow:0 14px 40px rgba(0,0,0,.18),0 0 24px var(--glow)}
.card:hover::after{left:130%}
.card h3{letter-spacing:.01em}
h2.grp{font-family:ui-monospace,Consolas,monospace;letter-spacing:.08em}
.wrap>.how{border-radius:18px}

/* ===== typography & rhythm ===== */
main{padding:30px 40px 90px}
section.lesson{padding:30px 34px 22px;margin:0 0 30px}
section.lesson h2{font-size:25px;line-height:1.3;margin:0 0 16px}
section.lesson>p,section.lesson>ul,section.lesson>ol,section.lesson>blockquote,.example>p,.ex-row p{max-width:78ch}
section.lesson p{margin:0 0 14px}
section.lesson ul,section.lesson ol{padding-left:1.3em;margin:0 0 16px}
section.lesson li{margin:5px 0}
section.lesson h3{display:flex;align-items:center;gap:10px;font-size:18px;margin:30px 0 12px}
section.lesson h3::before{content:"";flex:none;width:4px;height:1.05em;border-radius:2px;background:linear-gradient(var(--accent),var(--accent2))}
strong{font-weight:650}
table{margin:14px 0 20px}
th,td{padding:9px 12px}

/* ===== code card ===== */
.codecard{margin:16px 0 22px;border-radius:14px;border:1px solid rgba(120,170,255,.2);overflow:hidden;
 box-shadow:0 12px 34px rgba(0,0,0,.22);background:var(--panel-strong)}
.codecard>pre{background:var(--code-bg)}
.codecard>pre{margin:0;border:0;border-radius:0;box-shadow:none}
.codecard.plain>pre{border-radius:14px}
.cc-head{display:flex;align-items:center;gap:10px;padding:7px 10px 7px 14px;background:linear-gradient(90deg,rgba(56,225,255,.10),rgba(193,91,255,.08)),#0a1020;
 border-bottom:1px solid rgba(120,170,255,.16);font:12px/1.4 ui-monospace,"Cascadia Code",Consolas,monospace}
.cc-lang{letter-spacing:.12em;text-transform:uppercase;color:#7fe9ff;font-weight:700}
.cc-lang::before{content:"";display:inline-block;width:7px;height:7px;border-radius:50%;margin-right:7px;background:currentColor;box-shadow:0 0 8px currentColor;vertical-align:1px}
.l-python{color:#ffd43b}.l-javascript{color:#f7df1e}.l-php{color:#a8a6ff}.l-java{color:#ff9e5e}.l-c,.l-cpp{color:#6fb6ff}
.l-html{color:#ff7a59}.l-css{color:#5fa8ff}.l-sql{color:#3ee6c4}.l-bash{color:#9dffcf}.l-xml{color:#ffb86b}
.cc-file{color:#b9c6e4;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.08);padding:1px 8px;border-radius:6px}
.cc-sp{flex:1}
.cc-head .copy:hover{box-shadow:0 0 12px rgba(56,225,255,.5);background:rgba(56,225,255,.2)}
.cc-head .copy{position:static;opacity:1;cursor:pointer;background:rgba(56,225,255,.12);color:#bff4ff;border:1px solid rgba(56,225,255,.3);font:600 11.5px ui-monospace,Consolas,monospace;letter-spacing:.06em;padding:4px 10px;border-radius:7px}
.codecard>.runbox{margin:0;border:0;border-top:1px solid var(--line);border-radius:0;background:var(--panel-strong)}
.runbox{padding:14px 16px 12px;font-size:14.5px}
.runbox .how{line-height:1.7}
.out-label{margin:14px 0 6px;font-size:12.5px;letter-spacing:.04em}
pre.out{border-radius:10px;margin:0 0 4px}
details.outd{margin:12px 0 2px;border:1px solid var(--line);border-radius:10px;background:var(--accent-soft)}
details.outd>summary{cursor:pointer;padding:8px 12px;font-weight:600;font-size:13.5px;list-style:none}
details.outd>summary::-webkit-details-marker{display:none}
details.outd>summary::before{content:"▸";display:inline-block;margin-right:8px;color:var(--accent);transition:transform .15s}
details.outd[open]>summary::before{transform:rotate(90deg)}
details.outd>pre.out,details.outd>.out-label{margin:0 10px 10px}
details.outd>.out-label{margin-top:4px}

/* ===== browser frame preview ===== */
.browser{border:1px solid var(--line);border-radius:12px;overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.2)}
.bbar{display:flex;align-items:center;gap:6px;padding:7px 12px;background:rgba(120,140,180,.18);font:12px ui-monospace,Consolas,monospace;color:var(--muted)}
.bbar i{width:10px;height:10px;border-radius:50%;background:#ff5f57}.bbar i:nth-child(2){background:#febc2e}.bbar i:nth-child(3){background:#28c840}
.bbar span{margin-left:10px;background:var(--panel);border:1px solid var(--line);padding:1px 12px;border-radius:6px}
.browser iframe.preview{border:0;border-radius:0;box-shadow:none;display:block;height:260px}

/* ===== worked example card ===== */
.example{margin:26px 0 8px;padding:18px 20px 6px;border:1px solid var(--line);border-radius:16px;
 background:linear-gradient(135deg,var(--accent-soft),transparent 55%)}
.ex-kicker{font:700 11.5px ui-monospace,Consolas,monospace;letter-spacing:.18em;text-transform:uppercase;color:var(--accent2)}
.example h3{margin:4px 0 14px!important;font-size:19px!important}
.example h3::before{display:none}
.ex-row{display:grid;grid-template-columns:120px 1fr;gap:12px;align-items:baseline;margin:0 0 10px}
.ex-row p{margin:0}
.ex-k{font:700 11.5px ui-monospace,Consolas,monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);padding-top:3px}

/* ===== prev / next ===== */
.pager{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:26px 0 4px;padding-top:18px;border-top:1px dashed var(--line)}
.pager a{display:flex;flex-direction:column;gap:2px;padding:10px 14px;border:1px solid var(--line);border-radius:12px;text-decoration:none;color:var(--ink);background:var(--panel);transition:border-color .15s,box-shadow .15s}
.pager a:hover{border-color:var(--accent);box-shadow:0 0 16px var(--glow)}
.pager .nx{text-align:right}
.pager small{font:600 11.5px ui-monospace,Consolas,monospace;letter-spacing:.08em;color:var(--accent);text-transform:uppercase}
.pager span{font-size:14.5px;font-weight:600}

/* ===== callouts ===== */
blockquote{padding:12px 16px 12px 44px;position:relative;margin:16px 0 18px}
blockquote::before{content:"i";position:absolute;left:14px;top:13px;width:20px;height:20px;border-radius:50%;display:grid;place-items:center;
 font:700 12px ui-monospace,Consolas,monospace;color:#001a12;background:var(--easy);box-shadow:0 0 10px var(--easy)}

@media (max-width:860px){main{padding:16px 12px 70px}section.lesson{padding:20px 16px 14px}section.lesson h2{font-size:21px}
 .ex-row{grid-template-columns:1fr;gap:2px}.example{padding:14px 14px 4px}.pager{grid-template-columns:1fr}.pager .nx{text-align:left}
 .cc-file{max-width:46vw;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}}

/* ===== top nav ===== */
:root{--hh:104px}
header{flex-wrap:wrap;row-gap:0;padding-bottom:0;max-width:100vw;box-sizing:border-box}
header h1{min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.topnav{flex-basis:100%;min-width:0;max-width:100%;display:flex;flex-direction:column;gap:6px;padding:8px 0 9px;margin-top:8px;border-top:1px solid var(--line)}
.tn-row{min-width:0;max-width:100%;display:flex;gap:6px;align-items:center;overflow-x:auto;scrollbar-width:none;-webkit-mask-image:linear-gradient(90deg,#000 92%,transparent);mask-image:linear-gradient(90deg,#000 92%,transparent);padding-right:30px}
.tn-row::-webkit-scrollbar{display:none}
.tn-guide{flex:none;display:flex;align-items:center;gap:6px;padding:4px 11px 4px 9px;border-radius:999px;border:1px solid var(--line);
 background:var(--panel);color:var(--ink);text-decoration:none;font-size:13px;font-weight:600;white-space:nowrap;position:relative;transition:border-color .15s,box-shadow .15s}
.tn-guide .ic{font-size:14px}
.tn-guide::after{content:"";width:6px;height:6px;border-radius:50%;margin-left:2px;background:currentColor;opacity:.9}
.t-dot-easy::after{background:var(--easy);box-shadow:0 0 6px var(--easy)}.t-dot-intermediate::after{background:var(--intermediate);box-shadow:0 0 6px var(--intermediate)}.t-dot-hard::after{background:var(--hard);box-shadow:0 0 6px var(--hard)}
.tn-guide:hover{border-color:var(--accent);box-shadow:0 0 12px var(--glow)}
.tn-guide.cur{border-color:var(--accent);background:linear-gradient(90deg,var(--accent-soft),transparent);color:var(--accent);box-shadow:0 0 14px var(--glow) inset}
.tn-label{flex:none;font:700 11px ui-monospace,Consolas,monospace;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);margin-right:4px}
.tn-chip{flex:none;padding:3px 11px;border-radius:8px;font:600 12px ui-monospace,Consolas,monospace;letter-spacing:.04em;color:var(--muted);text-decoration:none;border:1px solid transparent;white-space:nowrap}
.tn-chip:hover{color:var(--ink);border-color:var(--line);background:var(--panel)}
.tn-chip.on{color:var(--accent);border-color:var(--accent);background:var(--accent-soft);box-shadow:0 0 10px var(--glow)}
nav{top:var(--hh)!important;height:calc(100vh - var(--hh))!important}
section.lesson,.part-title{scroll-margin-top:calc(var(--hh) + 14px)}
header.idx{position:sticky;top:0;z-index:20}
header.idx h1{font-size:18px;margin:0}

/* ===== roadmap ===== */
.rm-part{margin:22px 0 6px}
.rm-head{display:flex;align-items:baseline;gap:10px;margin-bottom:10px}
.rm-title{font-weight:700;font-size:16px}
.rm-title::before{content:"";display:inline-block;width:4px;height:.95em;margin-right:9px;vertical-align:-1px;border-radius:2px;background:linear-gradient(var(--accent),var(--accent2))}
.rm-count{font:600 11.5px ui-monospace,Consolas,monospace;color:var(--muted);letter-spacing:.06em}
.rm-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:8px}
.rm-item{display:flex;align-items:center;gap:12px;padding:10px 12px;border:1px solid var(--line);border-radius:12px;background:var(--panel);
 color:var(--ink);text-decoration:none;font-size:14.5px;line-height:1.35;transition:border-color .15s,box-shadow .15s,transform .15s}
.rm-item b{flex:none;font:700 13px ui-monospace,Consolas,monospace;color:var(--accent);background:var(--accent-soft);border:1px solid var(--line);border-radius:8px;padding:4px 7px}
.rm-item:hover{border-color:var(--accent);box-shadow:0 0 14px var(--glow);transform:translateY(-1px)}
.rm-cheat{display:flex;align-items:center;gap:10px;margin:22px 0 6px;padding:12px 14px;border:1px dashed var(--accent);border-radius:12px;color:var(--ink);text-decoration:none;background:var(--accent-soft)}
.rm-cheat span{font-size:18px;color:var(--accent)}
.rm-cheat:hover{box-shadow:0 0 14px var(--glow)}
.roadmap ol{display:none}

@media (max-width:860px){.topnav{margin-top:6px;padding:6px 0 7px}.tn-label{display:none}nav{top:var(--hh)!important}}

@media (prefers-reduced-motion:reduce){body::after{animation:none}.card,.card::after{transition:none}}
@media (max-width:860px){nav{background:var(--panel-strong);backdrop-filter:blur(20px);-webkit-backdrop-filter:blur(20px)}}
@media print{body{background:#fff}body::before,body::after{display:none}section.lesson,header{backdrop-filter:none;background:#fff}}
"""

NAV2 = r"""
/* ================= header bar ================= */
:root{--menu-bg:rgba(250,252,255,.97)}[data-theme=dark]{--menu-bg:rgba(10,15,32,.96)}
header.bar{display:flex;flex-wrap:nowrap;align-items:center;gap:10px;padding:8px 14px;position:sticky;top:0;z-index:30}
header.bar .topnav{display:none}
.brand{display:flex;align-items:center;gap:7px;text-decoration:none;color:var(--ink);font-size:15px;padding:5px 8px;border-radius:10px}
.brand span{font-size:18px}.brand b{background:linear-gradient(90deg,var(--ink),var(--accent));-webkit-background-clip:text;background-clip:text;color:transparent}
.brand:hover{background:var(--accent-soft)}
.gs-wrap{position:relative;flex:none}
.gs{display:flex;align-items:center;gap:8px;padding:6px 10px 6px 10px;border-radius:12px;border:1px solid var(--line);background:var(--panel);color:var(--ink);
 font:600 14.5px/1 inherit;cursor:pointer;transition:border-color .15s,box-shadow .15s}
.gs:hover,.gs[aria-expanded=true]{border-color:var(--accent);box-shadow:0 0 14px var(--glow)}
.gs .ic{font-size:17px}.gs .tier{font-size:10.5px;padding:1px 7px}.gs .caret{color:var(--muted);font-size:12px}
.gmenu{position:absolute;top:calc(100% + 8px);left:0;width:min(560px,92vw);max-height:min(72vh,660px);overflow:auto;display:none;z-index:40;
 padding:12px;border-radius:16px;border:1px solid var(--line);background:var(--menu-bg);backdrop-filter:blur(24px) saturate(160%);-webkit-backdrop-filter:blur(24px) saturate(160%);
 box-shadow:0 24px 60px rgba(0,0,0,.35)}
.gmenu.open{display:block}
.gm-grp+.gm-grp{margin-top:10px;padding-top:10px;border-top:1px solid var(--line)}
.gm-h{display:flex;align-items:center;gap:10px;margin:2px 4px 8px;font-size:12.5px;color:var(--muted)}
.gm-grp{display:grid;grid-template-columns:1fr 1fr;gap:6px}.gm-h{grid-column:1/-1}
.gm-item{display:flex;gap:10px;align-items:flex-start;padding:9px 10px;border-radius:12px;border:1px solid transparent;color:var(--ink);text-decoration:none}
.gm-item .ic{font-size:20px;line-height:1.2}
.gm-t{display:flex;flex-direction:column;gap:2px;min-width:0}.gm-t b{font-size:14.5px}.gm-t small{font-size:12px;color:var(--muted);line-height:1.35}
.gm-item:hover{border-color:var(--line);background:var(--accent-soft)}
.gm-item.cur{border-color:var(--accent);background:var(--accent-soft)}
.tn-parts{flex:1;min-width:0;display:flex;gap:4px;align-items:center;overflow-x:auto;scrollbar-width:none;padding:2px 0;
 -webkit-mask-image:linear-gradient(90deg,transparent,#000 12px,#000 calc(100% - 24px),transparent);mask-image:linear-gradient(90deg,transparent,#000 12px,#000 calc(100% - 24px),transparent);padding-left:8px}
.tn-parts::-webkit-scrollbar{display:none}
.sbtn{flex:none;display:flex;align-items:center;gap:2px;font-size:15px;padding:6px 11px;border-radius:10px}
.sbtn-l{font-size:13.5px;font-weight:600}
header.bar #menu{display:none;flex:none}
html[data-side=hide] header.bar #menu{display:inline-block}

/* ================= settings panel ================= */
.scrim{position:fixed;inset:0;z-index:35;background:rgba(2,6,18,.35);opacity:0;pointer-events:none;transition:opacity .2s}
.scrim.on{opacity:1;pointer-events:auto}
.settings{position:fixed;top:10px;right:10px;bottom:10px;width:min(360px,calc(100vw - 20px));z-index:50;overflow:auto;
 padding:16px 18px 20px;border-radius:18px;border:1px solid var(--line);background:var(--menu-bg);
 backdrop-filter:blur(26px) saturate(170%);-webkit-backdrop-filter:blur(26px) saturate(170%);box-shadow:0 30px 80px rgba(0,0,0,.45);
 transform:translateX(calc(100% + 30px));transition:transform .25s ease;visibility:hidden}
.settings.open{transform:none;visibility:visible}
.set-head{display:flex;align-items:center;justify-content:space-between;margin-bottom:8px;font-size:16px}
.set-row{padding:12px 0 6px;border-top:1px solid var(--line)}
.set-head+.set-row{border-top:0}
.set-l{font:700 11.5px ui-monospace,Consolas,monospace;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin-bottom:8px}
.seg{display:flex;gap:4px;padding:4px;border-radius:12px;border:1px solid var(--line);background:var(--bg)}
.seg button{flex:1;padding:7px 8px;border:0;border-radius:9px;background:transparent;color:var(--ink);font:600 13px inherit;cursor:pointer}
.seg button:hover{background:var(--accent-soft)}
.seg button.on{background:linear-gradient(90deg,var(--accent),var(--accent2));color:#fff;box-shadow:0 0 14px var(--glow)}
.set-note{font-size:12.5px;color:var(--muted);margin:6px 2px 2px;line-height:1.45}
.set-reset{margin-top:16px;width:100%;padding:9px;border-radius:10px;border:1px dashed var(--line);background:transparent;color:var(--ink);cursor:pointer;font:600 13px inherit}
.set-reset:hover{border-color:var(--accent)}

/* ================= sidebar ================= */
.layout>nav{padding:14px 12px 40px 14px}
.side-card{display:flex;align-items:center;gap:10px;padding:10px 10px;border:1px solid var(--line);border-radius:14px;background:var(--panel);margin-bottom:10px}
.side-card .ic{font-size:24px}.side-card b{display:block;font-size:15px}.side-card small{display:flex;align-items:center;gap:6px;font-size:12px;color:var(--muted);margin-top:2px}
.side-card .tier{font-size:10px;padding:0 6px}
.side-x{margin-left:auto;padding:3px 9px;font-size:14px}
.side-prog{display:flex;align-items:center;gap:8px;margin:0 2px 10px;font:600 11.5px ui-monospace,Consolas,monospace;color:var(--muted)}
.side-prog .bar{flex:1;height:5px;border-radius:4px;background:var(--line);overflow:hidden}
.side-prog .bar i{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--easy),var(--accent));box-shadow:0 0 8px var(--glow);transition:width .3s}
.side-prog button{border:0;background:transparent;color:var(--muted);cursor:pointer;font-size:14px;padding:0 2px}
.side-prog button:hover{color:var(--accent)}
.layout>nav .filter{width:100%;margin:0 0 8px}
details.grp{margin:4px 0;border-radius:12px}
details.grp>summary{display:flex;align-items:center;gap:8px;cursor:pointer;list-style:none;padding:8px 8px;border-radius:10px;
 font:700 11.5px ui-monospace,Consolas,monospace;letter-spacing:.12em;text-transform:uppercase;color:var(--accent)}
details.grp>summary::-webkit-details-marker{display:none}
details.grp>summary::before{content:"▸";transition:transform .15s;color:var(--muted)}
details.grp[open]>summary::before{transform:rotate(90deg)}
details.grp>summary em{margin-left:auto;font-style:normal;color:var(--muted);background:var(--accent-soft);border:1px solid var(--line);border-radius:999px;padding:0 7px;letter-spacing:0}
details.grp>summary:hover{background:var(--accent-soft)}
.layout>nav details.grp a{display:flex;align-items:flex-start;gap:9px;padding:6px 8px 6px 10px;margin:1px 0;border-radius:9px;font-size:13.8px;line-height:1.35;color:var(--ink);text-decoration:none;border:1px solid transparent}
.layout>nav details.grp a b{flex:none;font:600 11px/1.6 ui-monospace,Consolas,monospace;color:var(--muted);min-width:20px}
.layout>nav details.grp a span{flex:1}
.layout>nav details.grp a .ck{flex:none;font-style:normal;font-size:11px;color:transparent;line-height:1.6}
.layout>nav details.grp a.seen .ck{color:var(--easy)}
.layout>nav details.grp a.seen b{color:var(--easy)}
.layout>nav details.grp a:hover{background:var(--accent-soft)}
.layout>nav details.grp a.cur{background:linear-gradient(90deg,var(--accent-soft),transparent);border-color:var(--line);color:var(--accent);box-shadow:inset 3px 0 0 var(--accent)}
.layout>nav details.grp a.cur b{color:var(--accent)}
.layout>nav .hide{display:none!important}
html[data-side=hide] .layout{grid-template-columns:1fr;max-width:1100px}
html[data-side=hide] .layout>nav{display:none}

/* ================= settings effects ================= */
html[data-fs=s] main{zoom:.92}html[data-fs=l] main{zoom:1.1}html[data-fs=xl] main{zoom:1.22}
html[data-cs=s] pre{font-size:12.5px}html[data-cs=m] pre{font-size:14px}html[data-cs=l] pre{font-size:16px}
html[data-fx=off] *{backdrop-filter:none!important;-webkit-backdrop-filter:none!important;animation:none!important;transition:none!important}
html[data-fx=off] body::after,html[data-fx=off] body::before{display:none}
html[data-fx=off][data-theme=dark]{--panel:#11172a;--panel-strong:#141b31}
html[data-fx=off][data-theme=light]{--panel:#ffffff;--panel-strong:#ffffff}
html[data-fx=off] .card::after{display:none}

/* ================= index ================= */
.wrap{max-width:1100px;margin:0 auto;padding:36px 20px 60px}
.hero p{color:var(--muted);margin:0 0 10px;max-width:760px}
h2.grp{font-size:16px;font-weight:600;color:var(--muted);display:flex;align-items:center;gap:10px;margin:30px 0 12px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(195px,1fr));gap:14px}
.card{display:block;padding:18px;color:var(--ink);text-decoration:none}
.card .ic{font-size:28px}.card h3{margin:6px 0 4px;font-size:19px}
.card p{margin:0 0 8px;color:var(--muted);font-size:14px;line-height:1.5}.meta{font-size:13px;color:var(--muted)}
.wrap>.how{padding:18px 22px;margin-top:34px}.wrap>.how h3{margin:14px 0 8px}.wrap>.how li{margin:5px 0}

/* ================= footer ================= */
.site-foot{text-align:center;padding:26px 16px 40px;color:var(--muted);font-size:13.5px;border-top:1px solid var(--line);margin-top:10px}
.site-foot b{color:var(--ink)}

/* ================= mobile ================= */
@media (max-width:860px){
 header.bar{flex-wrap:wrap;gap:8px;padding:8px 10px}
 header.bar #menu{display:inline-block}
 .brand b,.sbtn-l{display:none}
 .gs{max-width:56vw}.gs-name{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
 .gs-wrap{flex:1;min-width:0}.gs{width:100%}
 .tn-parts{flex-basis:100%;order:5;padding-left:0}
 .gmenu{position:fixed;left:8px;right:8px;width:auto;top:calc(var(--hh) + 4px)}
 .gm-grp{grid-template-columns:1fr}
 html[data-side=hide] .layout>nav.open{display:block}
}
"""
