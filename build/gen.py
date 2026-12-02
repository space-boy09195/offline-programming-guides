"""Generator: turns guide modules into self-contained offline HTML guide pages."""
import html, importlib, os, re, sys, textwrap
import markdown

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

PART_NAMES = {"Start Here": "Simula", "Easy": "Part 1 · Basics", "Intermediate": "Part 2 · Mas malalim",
              "Hard": "Part 3 · Advanced", "Real World": "Part 4 · Real-world tools", "Cheat Sheet": "Cheat Sheet"}
TIERS = {"easy": ("Easy", "Madaling aralin — magandang simula"),
         "intermediate": ("Intermediate", "Kailangan ng kaunting basics bago aralin"),
         "hard": ("Hard", "Pinakamahirap — mas maganda kapag may alam ka nang ibang language")}

def fix_lists(text):
    out, fence = [], False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            fence = not fence
        elif not fence and line.startswith("|") and out and out[-1].strip() and not out[-1].startswith("|"):
            out.append("")
        elif not fence and re.match(r"^(\d+\.|-) \S", line) and out and out[-1].strip() \
                and not re.match(r"^(\d+\.|-|\s)", out[-1]) and not out[-1].startswith(("```", "|", ">")):
            out.append("")
        out.append(line)
    return "\n".join(out)

import i18n

def md(text):
    return markdown.markdown(fix_lists(i18n.TM(textwrap.dedent(text).strip())),
                             extensions=["fenced_code", "tables", "sane_lists"]).replace("\\|", "|").replace("<th></th>", '<th><span class="sr-only">Item</span></th>')

def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:50]

CSS = r"""
:root{--bg:#f7f6f2;--panel:#fff;--ink:#1d1f23;--muted:#5d6470;--line:#e3e1da;--accent:#2d6cdf;--accent-soft:#e6eefc;
--code-bg:#1e2128;--code-ink:#e6e6e6;--easy:#2e8b57;--intermediate:#c7841f;--hard:#c0392b;--tip:#eaf6ee}
[data-theme=dark]{--bg:#15171b;--panel:#1d2025;--ink:#e7e7e7;--muted:#9aa1ab;--line:#2c3038;--accent:#6ea0ff;--accent-soft:#22304a;--code-bg:#0f1115;--tip:#1b2a20}
*{box-sizing:border-box}html,body{margin:0}
body{font:16px/1.7 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--ink)}
header{position:sticky;top:0;z-index:5;background:var(--panel);border-bottom:1px solid var(--line);display:flex;align-items:center;gap:14px;padding:10px 18px}
header h1{font-size:18px;margin:0}header a.home{color:var(--muted);text-decoration:none;font-size:14px}
.tier{font-size:12px;font-weight:600;color:#fff;padding:2px 10px;border-radius:20px}
.t-easy{background:var(--easy)}.t-intermediate{background:var(--intermediate)}.t-hard{background:var(--hard)}
.spacer{flex:1}.tool{border:1px solid var(--line);background:transparent;color:var(--ink);border-radius:8px;padding:6px 10px;cursor:pointer;font-size:14px}
.layout{display:grid;grid-template-columns:280px 1fr;max-width:1280px;margin:0 auto}
nav{position:sticky;top:55px;align-self:start;height:calc(100vh - 55px);overflow:auto;padding:14px 10px 40px 16px;border-right:1px solid var(--line)}
nav .part{font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);margin:16px 8px 4px}
nav a{display:block;padding:5px 8px;border-radius:6px;color:var(--ink);text-decoration:none;font-size:14px;line-height:1.35}
nav a:hover{background:var(--accent-soft)}nav a.cur{background:var(--accent-soft);color:var(--accent);font-weight:600}
main{padding:26px 36px 80px;min-width:0}
.part-title{font-size:13px;text-transform:uppercase;letter-spacing:.08em;color:var(--muted);margin:34px 0 12px;border-bottom:1px solid var(--line);padding-bottom:6px}
.part-title:first-child{margin-top:0}
section.lesson{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:22px 26px;margin:0 0 22px;scroll-margin-top:70px}
section.lesson h2{margin:0 0 10px;font-size:22px}section.lesson h3{margin:22px 0 8px;font-size:17px}
p code,li code,td code{overflow-wrap:anywhere;background:var(--accent-soft);padding:1px 6px;border-radius:4px;font-size:.92em}
pre{position:relative;background:var(--code-bg);color:var(--code-ink);padding:14px 16px;border-radius:10px;overflow:auto;font:14px/1.5 ui-monospace,"Cascadia Code",Consolas,monospace}
pre .copy{position:absolute;top:6px;right:6px;background:#ffffff1a;color:#ddd;border:0;border-radius:6px;padding:3px 8px;font-size:12px;cursor:pointer;opacity:.7}
pre .copy:hover{opacity:1}
.k{color:#c792ea}.s{color:#c3e88d}.c{color:#7f8a99;font-style:italic}.n{color:#f78c6c}.f{color:#82aaff}.t{color:#f07178}.a{color:#ffcb6b}
table{border-collapse:collapse;width:100%;margin:10px 0;font-size:14px}th,td{border:1px solid var(--line);padding:6px 10px;text-align:left;vertical-align:top}th{background:var(--accent-soft)}
blockquote{margin:12px 0;padding:10px 14px;border-left:4px solid var(--easy);background:var(--tip);border-radius:0 8px 8px 0}blockquote p{margin:4px 0}
.cheat table td:first-child{font-family:ui-monospace,Consolas,monospace;font-size:13px}
.roadmap ol{margin:6px 0}
#prog{position:fixed;top:0;left:0;height:3px;background:var(--accent);width:0;z-index:10}
.filter{width:calc(100% - 8px);margin:2px 4px 6px;padding:7px 10px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);font:inherit;font-size:14px}
nav a.hide,nav .part.hide{display:none}
#totop{position:fixed;right:18px;bottom:18px;border:1px solid var(--line);background:var(--panel);color:var(--ink);border-radius:50%;width:42px;height:42px;font-size:18px;cursor:pointer;opacity:0;pointer-events:none;transition:opacity .2s;box-shadow:0 2px 8px rgba(0,0,0,.12)}
#totop.on{opacity:1;pointer-events:auto}
.secno{color:var(--muted);font-weight:500;margin-right:6px}
.meta-line{color:var(--muted);font-size:14px;margin:-4px 0 16px}
#menu{display:none}
@media (max-width:860px){section.lesson table{display:block;overflow-x:auto}#menu{display:inline-block}.home .lbl{display:none}header{gap:8px;padding:8px 12px;z-index:20}header h1{font-size:16px}.layout{grid-template-columns:1fr}nav{display:none;position:fixed;top:48px;left:0;right:0;height:calc(100vh - 48px);overflow:auto;z-index:8;background:var(--panel);border-right:0}nav.open{display:block}main{padding:18px 14px}section.lesson{padding:16px}}
@media print{header,nav,.copy{display:none}.layout{display:block}}
"""

JS = r"""
const KW={
python:'False None True and as assert async await break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield print len range self',
javascript:'async await break case catch class const continue default delete do else export extends finally for function if import in instanceof let new of return static super switch this throw try typeof var void while yield null undefined true false console document',
php:'abstract and array as break case catch class const continue default do echo else elseif empty endforeach endif extends false final finally fn for foreach function if implements include interface isset match namespace new null or private protected public readonly require require_once return static switch throw true try unset use while print',
java:'abstract boolean break byte case catch char class continue default do double else enum extends final finally float for if implements import instanceof int interface long new null package private protected public return short static super switch this throw throws try void while true false var record String System',
c:'auto break case char const continue default do double else enum extern float for goto if int long register return short signed sizeof static struct switch typedef union unsigned void volatile while NULL include define printf scanf malloc free',
cpp:'auto bool break case catch char class const constexpr continue default delete do double else enum explicit for friend if include inline int long namespace new nullptr operator private protected public return short sizeof static struct switch template this throw true false try typedef typename using virtual void while std cout cin endl string vector map unique_ptr shared_ptr override',
typescript:'abstract any as async await boolean break case catch class const continue declare default do else enum export extends false finally for from function if implements import in infer instanceof interface keyof let namespace never new null number object of private protected public readonly return satisfies static string super switch this throw true try type typeof undefined unknown var void while console',
mermaid:'flowchart graph TD LR TB BT RL sequenceDiagram participant actor erDiagram classDiagram stateDiagram activate deactivate note loop alt else opt end class subgraph direction autonumber',
plantuml:'@startuml @enduml actor usecase rectangle package class interface abstract enum participant database start stop if then else endif while endwhile fork end note left right of include extends',
csharp:'abstract as base bool break byte case catch char class const continue decimal default do double else enum event false finally float for foreach if in int interface internal is long namespace new null object out override params private protected public readonly record ref return sealed short static string struct switch this throw true try typeof using var virtual void while async await get set init var Console Math List Dictionary',
bash:'if then else elif fi for in do done while until case esac function return local export echo read exit sudo cd ls grep cat chmod chown',
sql:'select from where and or not insert into values update set delete create table drop alter add primary key foreign references join inner left right on group by order having limit offset as distinct count sum avg min max null is in like between desc asc index view unique default auto_increment int integer varchar text date datetime decimal begin commit rollback transaction case when then else end exists union check constraint cascade'};
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
function hlMarkup(code){ // HTML
  return code.replace(/(<!--[\s\S]*?-->)|(<\/?)([a-zA-Z0-9-]+)([^>]*)(>)|([^<]+)/g,(m,cm,o,tag,attrs,cl,txt)=>{
    if(cm)return '<span class=c>'+esc(cm)+'</span>';
    if(txt!==undefined)return esc(txt);
    const a=attrs.replace(/([\w:@.-]+)(=)?("[^"]*"|'[^']*')?/g,(x,n,eq,v)=>'<span class=a>'+n+'</span>'+(eq||'')+(v?'<span class=s>'+esc(v)+'</span>':''));
    return '&lt;'+(o.length>1?'/':'')+'<span class=t>'+tag+'</span>'+a+'&gt;';});
}
function hlCSS(code){
  return code.replace(/(\/\*[\s\S]*?\*\/)|("[^"]*"|'[^']*')|([a-z-]+)(\s*:)(?=[^{]*;)|(#[0-9a-fA-F]{3,8}\b|\b\d+(?:\.\d+)?(?:px|rem|em|%|vh|vw|s|ms|fr|deg)?\b)|([^/"'a-z#\d]+|[\s\S])/gi,
   (m,cm,str,prop,colon,num,other)=>cm?'<span class=c>'+esc(cm)+'</span>':str?'<span class=s>'+esc(str)+'</span>':prop?'<span class=f>'+prop+'</span>'+colon:num?'<span class=n>'+num+'</span>':esc(m));
}
function hl(code,lang){
  if(lang==='html'||lang==='xml')return hlMarkup(code);
  if(lang==='css')return hlCSS(code);
  const ci=lang==='sql';
  const kw=new Set((KW[lang]||KW.bash).split(' '));
  const cm=lang==='python'||lang==='bash'?'#[^\\n]*':lang==='sql'?'--[^\\n]*|\\/\\*[\\s\\S]*?\\*\\/':lang==='php'?'\\/\\/[^\\n]*|#[^\\n]*|\\/\\*[\\s\\S]*?\\*\\/':'\\/\\/[^\\n]*|\\/\\*[\\s\\S]*?\\*\\/';
  const re=new RegExp('('+cm+')|("(?:\\\\.|[^"\\\\\\n])*"|\'(?:\\\\.|[^\'\\\\\\n])*\'|`[^`]*`)|(\\b\\d+(?:\\.\\d+)?\\b)|(\\$?[A-Za-z_][A-Za-z0-9_]*)(?=\\s*\\()|(\\$?[A-Za-z_][A-Za-z0-9_]*)','g');
  let out='',last=0,m;
  while((m=re.exec(code))){
    out+=esc(code.slice(last,m.index));last=re.lastIndex;
    if(m[1]){const pc=m.index>0?code[m.index-1]:'\n';
      if(m[1][0]==='#'&&!/\s/.test(pc)){out+='#';re.lastIndex=m.index+1;} else out+='<span class=c>'+esc(m[1])+'</span>';}
    else if(m[2])out+='<span class=s>'+esc(m[2])+'</span>';
    else if(m[3])out+='<span class=n>'+m[3]+'</span>';
    else{const w=m[4]||m[5];const isK=kw.has(ci?w.toLowerCase():w);
      out+=isK?'<span class=k>'+w+'</span>':(m[4]?'<span class=f>'+w+'</span>':(w[0]==='$'&&lang==='php'?'<span class=a>'+w+'</span>':w));}
  }
  return out+esc(code.slice(last));
}
document.querySelectorAll('pre code').forEach(el=>{
  const lang=(el.className.match(/language-(\w+)/)||[])[1]||document.body.dataset.lang;
  if(lang!=='text')el.innerHTML=hl(el.textContent,lang);
  const b=document.createElement('button');b.className='copy';b.textContent='Copy';
  b.onclick=()=>{const t=el.textContent;(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>{b.textContent='Copied!'},()=>{const r=document.createRange();r.selectNodeContents(el);const s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent='Ctrl+C'});setTimeout(()=>b.textContent='Copy',1500)};
  const sp=el.closest('.codecard')&&el.closest('.codecard').querySelector('.cc-sp');if(sp)sp.after(b);else el.parentNode.appendChild(b);
});
const KEY='offlinelearn:';
const D=document.documentElement, PAGE=document.body.dataset.page||'index';
function getS(){try{return JSON.parse(localStorage.getItem(KEY+'settings')||'{}')}catch(e){return {}}}
function putS(s){try{localStorage.setItem(KEY+'settings',JSON.stringify(s))}catch(e){}}
/* ---------- settings ---------- */
function applyOutputs(mode){document.querySelectorAll('details.outd').forEach(d=>{
  if(mode==='open')d.open=true;else if(mode==='folded')d.open=false;else d.open=!d.dataset.long;});}
function applyS(){const s=getS();let t=s.theme||'dark';
  if(t==='auto')t=matchMedia('(prefers-color-scheme: light)').matches?'light':'dark';
  D.dataset.theme=t;D.dataset.fs=s.fs||'m';D.dataset.cs=s.cs||'m';D.dataset.fx=s.fx||'on';D.dataset.out=s.out||'auto';D.dataset.side=s.side||'show';
  applyOutputs(s.out||'auto');
  document.querySelectorAll('.seg button').forEach(b=>{const k=b.parentNode.dataset.k;const v=(s[k]||b.parentNode.dataset.def);b.classList.toggle('on',b.dataset.v===v)});
  setTimeout(setHH,0);}
document.querySelectorAll('.seg button').forEach(b=>b.addEventListener('click',()=>{const k=b.parentNode.dataset.k,v=b.dataset.v,s=getS();s[k]=v;putS(s);
  if(k==='lang'&&v!==D.dataset.pl){location.href=D.dataset.alt+location.hash;return;}applyS();}));
const sp=document.getElementById('settings'),sbtn=document.getElementById('sbtn'),scrim=document.getElementById('scrim');
function openS(o){sp.classList.toggle('open',o);scrim.classList.toggle('on',o);sbtn.setAttribute('aria-expanded',o);if(o)sp.querySelector('button').focus();}
sbtn.onclick=()=>openS(!sp.classList.contains('open'));
scrim.onclick=()=>{openS(false);closeG();};
document.getElementById('sclose').onclick=()=>openS(false);
document.getElementById('sreset').onclick=()=>{const keep=getS().lang;putS(keep?{lang:keep}:{});applyS();};
addEventListener('keydown',e=>{if(e.key==='Escape'){openS(false);closeG();}});
matchMedia('(prefers-color-scheme: light)').addEventListener('change',applyS);
/* ---------- guide switcher ---------- */
const gs=document.getElementById('gs'),gm=document.getElementById('gmenu');
function closeG(){gm.classList.remove('open');gs.setAttribute('aria-expanded',false);}
gs.onclick=e=>{e.stopPropagation();const o=!gm.classList.contains('open');gm.classList.toggle('open',o);gs.setAttribute('aria-expanded',o);};
document.addEventListener('click',e=>{if(!e.target.closest('.gs-wrap'))closeG();});
addEventListener('beforeprint',()=>document.querySelectorAll('details').forEach(d=>{if(!d.open){d.dataset.pc=1;d.open=true}}));
addEventListener('afterprint',()=>document.querySelectorAll('details[data-pc]').forEach(d=>{d.open=false;delete d.dataset.pc}));
/* ---------- header height ---------- */
function setHH(){D.style.setProperty('--hh',document.querySelector('header').offsetHeight+'px')}
setHH();addEventListener('resize',setHH);
/* ---------- guide page features ---------- */
const nav=document.querySelector('.layout>nav');
if(nav){
  const links=[...nav.querySelectorAll('a[href^="#"]')];
  const VK=KEY+'visited:'+PAGE;let seen={};try{seen=JSON.parse(localStorage.getItem(VK)||'{}')}catch(e){}
  const total=document.querySelectorAll('section.lesson').length;
  function prog(){const n=Object.keys(seen).length;const b=document.querySelector('.side-prog i');if(b)b.style.width=Math.min(100,100*n/total)+'%';
    const t=document.querySelector('.side-prog span');if(t)t.textContent=t.dataset.tpl.replace('{n}',n).replace('{t}',total);
    links.forEach(a=>a.classList.toggle('seen',!!seen[a.getAttribute('href').slice(1)]));}
  prog();
  const chips=[...document.querySelectorAll('.tn-chip')];
  const io=new IntersectionObserver(es=>{es.forEach(e=>{if(!e.isIntersecting)return;const id=e.target.id;
    links.forEach(a=>a.classList.toggle('cur',a.getAttribute('href')==='#'+id));
    const cur=nav.querySelector('a.cur');
    if(cur){const g=cur.closest('details');if(g&&!g.open)g.open=true;const r=cur.offsetTop;if(r<nav.scrollTop+60||r>nav.scrollTop+nav.clientHeight-60)nav.scrollTop=r-140;}
    const p=id==='roadmap'?'roadmap':e.target.dataset.part;
    chips.forEach(c=>c.classList.toggle('on',c.dataset.p===p));
    const on=document.querySelector('.tn-chip.on');if(on){const r=on.parentNode;r.scrollLeft=on.offsetLeft-r.clientWidth/2+on.offsetWidth/2}
    if(!seen[id]){seen[id]=1;try{localStorage.setItem(VK,JSON.stringify(seen))}catch(err){}prog();}
    if(id!=='roadmap'){const h=e.target.querySelector('h2');try{localStorage.setItem(KEY+'recent',JSON.stringify({g:PAGE,id:id,t:h?h.textContent:''}))}catch(err){}}
  })},{rootMargin:'-110px 0px -65% 0px'});
  document.querySelectorAll('section.lesson').forEach(s=>io.observe(s));
  const pr=document.getElementById('preset');let prArm=0;
  pr.onclick=()=>{if(Date.now()-prArm>3500){prArm=Date.now();pr.classList.add('arm');window.toast&&toast(document.documentElement.lang==='en'?'Press ↺ again to reset your reading progress for this guide.':'Pindutin ulit ang ↺ para i-reset ang progress mo sa guide na ito.');setTimeout(()=>pr.classList.remove('arm'),3500);return}
    prArm=0;pr.classList.remove('arm');const backup=JSON.stringify(seen);seen={};try{localStorage.removeItem(VK)}catch(e){}prog();
    window.toast&&toast(document.documentElement.lang==='en'?'Progress reset.':'Na-reset ang progress.',document.documentElement.lang==='en'?'Undo':'Ibalik',()=>{seen=JSON.parse(backup);try{localStorage.setItem(VK,backup)}catch(e){}prog()});};
  /* search */
  const fi=document.getElementById('filter');
  fi.addEventListener('input',()=>{const q=fi.value.trim().toLowerCase();
    nav.querySelectorAll('details.grp').forEach(g=>{let any=false;
      g.querySelectorAll('a').forEach(a=>{const sec=document.querySelector(a.getAttribute('href'));
        const hit=!q||a.textContent.toLowerCase().includes(q)||(sec&&sec.textContent.toLowerCase().includes(q));a.classList.toggle('hide',!hit);any=any||hit;});
      g.classList.toggle('hide',!any);if(q&&any)g.open=true;});});
  /* sidebar toggle (mobile drawer / desktop collapse) */
  const mb=document.getElementById('menu');
  mb.onclick=()=>{if(innerWidth<=860)nav.classList.toggle('open');else{const s=getS();s.side=(s.side==='hide')?'show':'hide';putS(s);applyS();}};
  nav.addEventListener('click',e=>{if(e.target.closest('a'))nav.classList.remove('open')});
  document.getElementById('sidehide').onclick=()=>{if(innerWidth<=860){nav.classList.remove('open');return;}const s=getS();s.side='hide';putS(s);applyS();};
  /* progress bar + back to top */
  const pb=document.getElementById('prog'),tt=document.getElementById('totop');
  addEventListener('scroll',()=>{const h=document.documentElement;const r=h.scrollTop/(h.scrollHeight-h.clientHeight||1);
    pb.style.width=(r*100)+'%';tt.classList.toggle('on',h.scrollTop>800);},{passive:true});
  tt.onclick=()=>scrollTo({top:0,behavior:'smooth'});
}
applyS();
"""

import x_web, x_sys, x_mg, x_more, x_diag, runbox, theme
from i18n import L, T
EXTRAS = {**x_web.EXTRA, **x_sys.EXTRA}

def md_raw(text):
    keep = i18n.LANG; i18n.LANG = "tl"
    try:
        return md(text)
    finally:
        i18n.LANG = keep

def mdx(d, k):
    if i18n.LANG == "en" and d.get(k + "_en"):
        return md_raw(textwrap.dedent(d[k + "_en"]).strip())
    return md(textwrap.dedent(d[k]).strip())

def diag_html(file, les):
    fn = x_diag.DIAG.get(file, {}).get(les["title"])
    if not fn:
        return ""
    svg, cap = fn(i18n.LANG == "en")
    cap = md_raw(cap).replace("<p>", "").replace("</p>", "")
    return f'<figure class="dgfig">{svg}<figcaption>{cap}</figcaption></figure>'

def tips_html(file, les):
    out = []
    for kind, tl, en in x_more.TIPS.get(file, {}).get(les["title"], []):
        lab = {"tip": L("💡 Tip", "💡 Tip"), "warn": L("⚠️ Ingat", "⚠️ Watch out"), "why": L("🧠 Bakit?", "🧠 Why?")}[kind]
        out.append(f'<div class="callout {kind}"><div class="co-h">{lab}</div>{md_raw(en if i18n.LANG == "en" else tl)}</div>')
    return "".join(out)

def lt(les):
    return les["title_en"] if (i18n.LANG == "en" and les.get("title_en")) else T(les["title"])

def with_extras(m):
    panes = [dict(p) for p in m.PANES]
    extra = EXTRAS.get(m.FILE)
    if extra:
        nxt = None
        hard = next(p for p in panes if p["tab"] == "Hard")
        hard["lessons"] = list(hard["lessons"])
        for l in list(hard["lessons"]):
            if l["title"].startswith(("Susunod na hakbang", "Capstone")):
                hard["lessons"].remove(l); nxt = l
        tail = list(extra) + ([nxt] if nxt else [])
        panes.insert(len(panes) - 1, dict(tab="Real World", lessons=tail))
    for tab, les in x_more.NEW.get(m.FILE, []):
        p = next(p for p in panes if p["tab"] == tab)
        ls = list(p["lessons"])
        pos = next((i for i, l in enumerate(ls) if l["title"].startswith(("Susunod na hakbang", "Capstone"))), len(ls))
        ls.insert(pos, les)
        p["lessons"] = ls
    extra_ex = x_more.EX.get(m.FILE, {})
    if extra_ex:
        for p in panes:
            p["lessons"] = [dict(l, ex=list(l.get("ex", [])) + extra_ex[l["title"]]) if l["title"] in extra_ex else l for l in p["lessons"]]
    cs = next((p for p in panes if p["tab"] == "Cheat Sheet"), None)
    if cs is not None:
        cs["lessons"] = list(cs["lessons"]) + x_mg.lessons(m.FILE)
    return panes

GUIDES = []   # (file, title, icon, tier, blurb)
SHORT_TITLE = {"Git & GitHub": "Git"}

def part_name(tab):
    return {"Start Here": L("Simula", "Getting started"), "Easy": L("Part 1 · Basics", "Part 1 · Basics"),
            "Intermediate": L("Part 2 · Mas malalim", "Part 2 · Going deeper"), "Hard": L("Part 3 · Advanced", "Part 3 · Advanced"),
            "Real World": L("Part 4 · Real-world tools", "Part 4 · Real-world tools"), "Cheat Sheet": "Cheat Sheet"}.get(tab, tab)

def part_short(tab):
    return {"Start Here": L("Simula", "Start"), "Easy": "Basics", "Intermediate": L("Mas malalim", "Deeper"),
            "Hard": "Advanced", "Real World": "Real-world", "Cheat Sheet": "Cheat Sheet"}.get(tab, tab)

def tiers():
    return {"easy": ("Easy", L("Madaling aralin — magandang simula", "Easy to learn — a great place to start")),
            "intermediate": ("Intermediate", L("Kailangan ng kaunting basics bago aralin", "Needs a few basics first")),
            "hard": ("Hard", L("Pinakamahirap — mas maganda kapag may alam ka nang ibang language", "Hardest — best after you know another language"))}

def href(f):
    return f + (".en" if i18n.LANG == "en" else "") + ".html"

def alt_href(f):
    return f + ("" if i18n.LANG == "en" else ".en") + ".html"

# ---------------- shared chrome ----------------
def head(title, page, alt):
    return f"""<!DOCTYPE html>
<html lang="{'en' if i18n.LANG == 'en' else 'tl'}" data-pl="{i18n.LANG}" data-alt="{alt}" data-theme="dark"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="dark light">
<title>{html.escape(title)}</title>
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline' blob:; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self' data:; media-src 'self' data: blob:; connect-src 'self'; worker-src 'self' blob:; frame-src 'self' blob: data:; object-src 'none'; base-uri 'none'; form-action 'self'">
<meta name="referrer" content="no-referrer">
<link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#0b1020">
<link rel="icon" type="image/png" href="icon-192.png"><link rel="apple-touch-icon" href="icon-192.png">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes">
<script>(function(){{var s={{}};try{{s=JSON.parse(localStorage.getItem('offlinelearn:settings')||'{{}}');
var old=localStorage.getItem('offlinelearn:theme');if(old&&!s.theme){{s.theme=old;localStorage.setItem('offlinelearn:settings',JSON.stringify(s));}}}}catch(e){{}}
var d=document.documentElement;if(s.lang&&s.lang!==d.dataset.pl){{location.replace(d.dataset.alt+location.hash);}}
var t=s.theme||'dark';if(t==='auto')t=matchMedia('(prefers-color-scheme: light)').matches?'light':'dark';
d.classList.add('ld');setTimeout(function(){{if(d.classList.contains('ld'))d.classList.add('ld-show')}},350);
var done=function(){{d.classList.remove('ld','ld-show')}};document.addEventListener('DOMContentLoaded',done);setTimeout(done,6000);
d.dataset.theme=t;d.dataset.fs=s.fs||'m';d.dataset.cs=s.cs||'m';d.dataset.fx=s.fx||'on';d.dataset.out=s.out||'auto';d.dataset.side=s.side||'show';}})();</script>
<style>{CSS}{runbox.CSS}{x_mg.CSS}{x_more.CSS}{x_diag.CSS}{UI_CSS}{theme.THEME}{theme.NAV2}</style></head>
<body data-page="{page}"><div class="loader" aria-hidden="true"><div class="ld-box"><span class="ld-logo">&lt;/&gt;</span><b>Offline Programming Guides</b><i class="ld-bar"><i></i></i></div></div>
<noscript><div class="nojs">{L("Naka-off ang JavaScript: mababasa mo pa rin ang lahat ng aralin, pero hindi gagana ang search, settings, playground at interactive na diagrams.", "JavaScript is off: you can still read every lesson, but search, settings, the playground and interactive diagrams won&#x27;t work.")}</div></noscript>"""

def guide_menu(current):
    out = []
    for key, (label, desc) in tiers().items():
        items = "".join(
            f'<a class="gm-item{" cur" if f == current else ""}" href="{href(f)}"><span class="ic">{ic}</span>'
            f'<span class="gm-t"><b>{html.escape(t)}</b><small>{html.escape(T(bl))}</small></span></a>'
            for f, t, ic, tr, bl in GUIDES if tr == key)
        out.append(f'<div class="gm-grp"><div class="gm-h"><span class="tier t-{key}">{label}</span><span>{html.escape(desc)}</span></div>{items}</div>')
    return '<div class="gmenu" id="gmenu" role="menu">' + "".join(out) + "</div>"

def seg(key, label, opts, default):
    btns = "".join(f'<button type="button" data-v="{v}">{html.escape(t)}</button>' for v, t in opts)
    return f'<div class="set-row"><div class="set-l">{label}</div><div class="seg" data-k="{key}" data-def="{default}">{btns}</div></div>'

def settings_panel():
    return f"""<div class="scrim" id="scrim"></div>
<aside class="settings" id="settings" aria-label="Settings">
<div class="set-head"><b>⚙ {L("Settings", "Settings")}</b><button class="tool" id="sclose" aria-label="{L('Isara', 'Close')}">✕</button></div>
{seg("lang", L("Language / Wika", "Language / Wika"), [("tl", "Taglish"), ("en", "English")], "tl")}
{seg("theme", "Theme", [("dark", L("Dark", "Dark")), ("light", L("Light", "Light")), ("auto", "Auto")], "dark")}
<div class="set-note">{L("Auto = susunod sa setting ng computer mo.", "Auto = follows your computer's setting.")}</div>
{seg("fs", L("Laki ng text", "Text size"), [("s", "A−"), ("m", "A"), ("l", "A+"), ("xl", "A++")], "m")}
{seg("cs", L("Laki ng code", "Code size"), [("s", "S"), ("m", "M"), ("l", "L")], "m")}
{seg("fx", L("Effects (glass at animation)", "Effects (glass and animation)"), [("on", "On"), ("off", "Off")], "on")}
<div class="set-note">{L("I-Off kung bumabagal ang computer mo.", "Turn off if your computer feels slow.")}</div>
{seg("out", L("Output boxes", "Output boxes"), [("auto", "Auto"), ("open", L("Laging bukas", "Always open")), ("folded", L("Laging sarado", "Always folded"))], "auto")}
{seg("side", "Sidebar", [("show", L("Ipakita", "Show")), ("hide", L("Itago", "Hide"))], "show")}
<div class="set-lab">{L("Backup ng progress, bookmarks at notes", "Backup of progress, bookmarks and notes")}</div>
<div class="set-row2"><button class="set-btn" id="bexport">⬇ {L("I-export", "Export")}</button><button class="set-btn" id="bimport">⬆ {L("I-import", "Import")}</button><input type="file" id="bfile" accept=".json,application/json" hidden></div>
<div class="set-note">{L("Naka-save lang ang mga ito sa browser na ito. Mag-export bago mag-clear ng browser data o lumipat ng device.", "These are saved only in this browser. Export before clearing browser data or switching devices.")}</div>
<button class="set-reset" id="sreset">{L("I-reset sa default", "Reset to defaults")}</button>
<div class="set-note">{L("Naka-save ang settings sa browser na ito at gagamitin sa lahat ng guide.", "Settings are saved in this browser and apply to every guide.")}</div>
</aside>"""

def topbar(current, chips=""):
    cur = next((g for g in GUIDES if g[0] == current), None)
    label = (f'<span class="ic">{cur[2]}</span><span class="gs-name">{html.escape(cur[1])}</span><span class="tier t-{cur[3]}">{tiers()[cur[3]][0]}</span>'
             if cur else f'<span class="ic">📚</span><span class="gs-name">{L("Pumili ng guide", "Choose a guide")}</span>')
    menu_btn = f'<button class="tool" id="menu" aria-label="{L("Mga topic", "Topics")}" title="{L("Mga topic", "Topics")}">☰</button>' if cur else ""
    parts = f'<div class="tn-parts" role="navigation">{chips}</div>' if chips else '<div class="spacer"></div>'
    return f"""<header class="bar">{menu_btn}<a class="brand" href="{href('index')}" title="{L('Lahat ng guide', 'All guides')}"><span>📚</span><b>Guides</b></a>
<div class="gs-wrap"><button class="gs" id="gs" aria-haspopup="true" aria-expanded="false">{label}<span class="caret">▾</span></button>{guide_menu(current)}</div>
{parts}<button class="tool sbtn" id="sbtn" aria-expanded="false" aria-controls="settings" title="Settings">⚙<span class="sbtn-l"> {L("Settings", "Settings")}</span></button></header>"""

def foot():
    credit = L("Ginawa ni <b>R. Nabong</b> para mas madaling matutunan ang basics ng programming.",
               "Created by <b>R. Nabong</b> to make learning the basics of programming easier.")
    return f'<footer class="site-foot">{credit}</footer>{settings_panel()}<script>{JS}</script><script>{JS2}</script></body></html>'

# ---------------- pager ----------------
def pager(body):
    secs = re.findall(r'<section class="lesson[^"]*" id="([^"]+)"[^>]*><h2>(.*?)</h2>', body)
    titles = [(sid, re.sub(r"<[^>]+>", "", re.sub(r'<span class="secno">([^<]*)</span>', r"\1 ", t))) for sid, t in secs]
    idx = {"i": 0}
    def add(mm):
        i = idx["i"]; idx["i"] += 1
        prev = titles[i - 1] if i > 0 else None
        nxt = titles[i + 1] if i + 1 < len(titles) else None
        nav = '<div class="pager">' + (f'<a class="pv" href="#{prev[0]}"><small>← {L("Nakaraan", "Previous")}</small><span>{html.escape(prev[1])}</span></a>' if prev else "<span></span>") \
              + (f'<a class="nx" href="#{nxt[0]}"><small>{L("Susunod", "Next")} →</small><span>{html.escape(nxt[1])}</span></a>' if nxt else "<span></span>") + "</div>"
        return nav + "</section>"
    return re.sub(r"</section>", add, body)

# ---------------- guide page ----------------
def render_track(mod):
    m = importlib.import_module(mod)
    PANES = with_extras(m)
    groups, body, all_secs, part_ids = [], [], [], []
    counter = 0
    for pane in PANES:
        part = part_name(pane["tab"])
        pid = "part-" + slug(pane["tab"])
        part_ids.append((pid, pane["tab"]))
        secs = []
        for les in pane["lessons"]:
            counter += 1
            sid = slug(les["title"])
            secs.append((sid, les, counter))
            all_secs.append((pane["tab"], sid, lt(les), counter))
        items = "".join(f'<a href="#{sid}"><b>{no:02d}</b><span>{html.escape(lt(l))}</span><i class="ck">✓</i></a>' for sid, l, no in secs)
        if pane["tab"] == "Start Here":
            items += f'<a href="#roadmap"><b>◆</b><span>{L("Roadmap: paano aralin", "Roadmap: how to study")}</span><i class="ck">✓</i></a>'
        groups.append(f'<details class="grp" open data-part="{pid}"><summary><span>{html.escape(part)}</span><em>{len(secs)}</em></summary>{items}</details>')
        body.append(f'<div class="part-title" id="{pid}">{html.escape(part)}</div>')
        for sid, les, no in secs:
            exs = "".join(
                f'<div class="example"><div class="ex-kicker">{L("Halimbawang program", "Example program")}</div><h3>{html.escape(e["t_en"] if (i18n.LANG == "en" and e.get("t_en")) else T(e["t"]))}</h3>'
                + f'<div class="ex-row"><span class="ex-k">{L("Layunin", "Goal")}</span><div>' + mdx(e, "q") + '</div></div>'
                + (f'<div class="ex-row"><span class="ex-k">{L("Paano isipin", "How to think")}</span><div>' + mdx(e, "hint") + '</div></div>' if e.get("hint") else "")
                + mdx(e, "sol") + '</div>' for e in les.get("ex", []))
            main_body = les["raw"](i18n.LANG == "en") if les.get("raw") else mdx(les, "body")
            body.append(f'<section class="lesson{" cheat" if les.get("cheat") else ""}" id="{sid}" data-part="{pid}">'
                        f'<h2><span class="secno">{no}.</span>{html.escape(lt(les))}</h2>{main_body}{diag_html(m.FILE, les)}{tips_html(m.FILE, les)}{exs}</section>')
    # roadmap
    parts = {}
    for tab, sid, title, no in all_secs:
        if tab not in ("Start Here", "Cheat Sheet"):
            parts.setdefault(tab, []).append(f'<a class="rm-item" href="#{sid}"><b>{no:02d}</b><span>{html.escape(title)}</span></a>')
    cheat = next(s_ for t_, s_, _, _ in all_secs if t_ == "Cheat Sheet")
    road = (f'<section class="lesson roadmap" id="roadmap" data-part="part-start-here"><h2>{L("Roadmap: paano aralin ang guide na ito", "Roadmap: how to study this guide")}</h2>'
            + "<p>" + L("Basahin nang <b>sunod-sunod</b>. Bawat section ay nakabase sa nauna. Huwag lumipat sa susunod hangga't "
                        "hindi mo kayang i-type mula sa alaala ang mga example ng kasalukuyang section at maipaliwanag kung ano ang ginagawa ng bawat linya.",
                        "Read it <b>in order</b>. Each section builds on the previous one. Don't move on until you can type the current section's "
                        "examples from memory and explain what every line does.") + "</p>"
            + "".join(f'<div class="rm-part"><div class="rm-head"><span class="rm-title">{html.escape(part_name(p))}</span><span class="rm-count">{len(xs)} sections</span></div>'
                      f'<div class="rm-grid">' + "".join(xs) + "</div></div>" for p, xs in parts.items())
            + f'<a class="rm-cheat" href="#{cheat}"><span>⌘</span> {L("Nakalimutan ang syntax? Pumunta sa <b>Cheat Sheet</b> sa dulo →", "Forgot the syntax? Jump to the <b>Cheat Sheet</b> at the end →")}</a></section>')
    body.insert(1 + len(PANES[0]["lessons"]), road)
    total = len(all_secs) + 1
    chips = f'<a class="tn-chip" href="#roadmap" data-p="roadmap">Roadmap</a>' + "".join(
        f'<a class="tn-chip" href="#{pid}" data-p="{pid}">{html.escape(part_short(tab))}</a>' for pid, tab in part_ids)
    tier = tiers()[m.TIER][0]
    side = f"""<nav aria-label="{L('Mga topic', 'Topics')}">
<div class="side-card"><span class="ic">{m.ICON}</span><div><b>{html.escape(m.TITLE)}</b><small><span class="tier t-{m.TIER}">{tier}</span> {total} sections</small></div>
<button class="tool side-x" id="sidehide" title="{L('Itago ang sidebar', 'Hide sidebar')}" aria-label="{L('Itago ang sidebar', 'Hide sidebar')}">«</button></div>
<div class="side-prog"><div class="bar"><i></i></div><span data-tpl="{L('{n} / {t} nabasa', '{n} / {t} read')}"></span><button id="preset" title="{L('I-reset ang progress', 'Reset progress')}">↺</button></div>
<input class="filter" id="filter" placeholder="🔍 {L('Hanapin ang topic o salita...', 'Search topics or words...')}" aria-label="{L('Hanapin', 'Search')}">
{''.join(groups)}</nav>"""
    page = (head(f"{m.TITLE} Guide", m.FILE, alt_href(m.FILE)).replace('<body data-page', f'<body data-lang="{m.LANG}" data-page')
            + topbar(m.FILE, chips)
            + f'<div id="prog"></div><div class="layout">{side}<main><h1 class="sr-only">{html.escape(m.TITLE)} — {L("Offline na gabay", "Offline guide")}</h1>{runbox.add_runboxes(pager("".join(body)), m.FILE)}</main></div>'
            + f'<button id="totop" title="{L("Bumalik sa itaas", "Back to top")}" aria-label="{L("Bumalik sa itaas", "Back to top")}">↑</button>'
            + foot())
    with open(os.path.join(OUT, href(m.FILE)), "w", encoding="utf-8") as f:
        f.write(page)
    return dict(file=m.FILE, title=m.TITLE, icon=m.ICON, blurb=T(m.BLURB), tier=m.TIER, sections=total)

# ---------------- index ----------------
def search_index(tracks):
    import json as _json
    guides, rows = [], []
    for gi, t in enumerate(tracks):
        guides.append([href(t["file"]), t["title"], t["icon"]])
        s = open(os.path.join(OUT, href(t["file"])), encoding="utf-8").read()
        for sid, body in re.findall(r'<section class="lesson[^"]*" id="([^"]+)"[^>]*>(.*?)</section>', s, re.S):
            m = re.search(r'<h2><span class="secno">[^<]*</span>(.*?)</h2>', body, re.S)
            title = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))) if m else sid
            body = re.sub(r'<pre.*?</pre>|<div class="how">.*?</div>|<div class="pager">.*?</div>|<details.*?</details>|<svg.*?</svg>|<div class="cc-head">.*?</div>|<h2>.*?</h2>', " ", body, flags=re.S)
            text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", body))).strip()
            rows.append([gi, sid, title, text[:650]])
    return _json.dumps({"g": guides, "s": rows}, ensure_ascii=False).replace("</", "<\\/")


JS2 = r"""
(function(){
const EN=document.documentElement.lang==='en';const T=(a,b)=>EN?b:a;
/* ---------- toasts ---------- */
const tw=document.createElement('div');tw.className='toasts';tw.setAttribute('role','status');tw.setAttribute('aria-live','polite');document.body.append(tw);
window.toast=(msg,label,action,ms)=>{const t=document.createElement('div');t.className='toast';const sp=document.createElement('span');sp.textContent=msg;t.append(sp);
  if(label&&action){const b=document.createElement('button');b.textContent=label;b.onclick=()=>{action();t.remove()};t.append(b)}
  const x=document.createElement('button');x.className='tx';x.setAttribute('aria-label',T('Isara','Close'));x.textContent='✕';x.onclick=()=>t.remove();t.append(x);
  tw.append(t);setTimeout(()=>t.remove(),ms||(label?7000:4500))};
/* ---------- errors never block reading ---------- */
let errShown=false;
addEventListener('error',e=>{if(errShown||!e.message)return;errShown=true;
  toast(T('May bahagi ng page na hindi gumana, pero mababasa mo pa rin ang content. Subukang i-refresh.','Part of the page didn\'t work, but you can still read the content. Try refreshing.'))});
/* ---------- safe storage ---------- */
window.safeSet=(k,v)=>{try{localStorage.setItem(k,v);return true}catch(e){
  toast(T('Hindi ma-save: puno na o naka-block ang storage ng browser. I-export muna ang backup sa Settings.','Couldn\'t save: the browser storage is full or blocked. Export a backup from Settings first.'));return false}};
/* ---------- backup: export / import ---------- */
const exB=document.getElementById('bexport'),imB=document.getElementById('bimport'),imF=document.getElementById('bfile');
if(exB)exB.onclick=()=>{const data={};for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(k&&k.startsWith('offlinelearn:'))data[k]=localStorage.getItem(k)}
  const blob=new Blob([JSON.stringify({app:'offline-programming-guides',v:1,at:new Date().toISOString(),data},null,1)],{type:'application/json'});
  const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='guides-backup-'+new Date().toISOString().slice(0,10)+'.json';document.body.append(a);a.click();
  setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},1000);toast(T('Na-download ang backup. Itago ito sa ligtas na lugar.','Backup downloaded. Keep it somewhere safe.'))};
if(imB&&imF){imB.onclick=()=>imF.click();
  imF.onchange=()=>{const f=imF.files[0];imF.value='';if(!f)return;
    if(f.size>2e6)return toast(T('Masyadong malaki ang file para maging backup.','That file is too large to be a backup.'));
    const rd=new FileReader();rd.onload=()=>{let j;try{j=JSON.parse(rd.result)}catch(e){return toast(T('Hindi ito valid na backup file.','That isn\'t a valid backup file.'))}
      if(!j||j.app!=='offline-programming-guides'||typeof j.data!=='object'||Array.isArray(j.data))return toast(T('Hindi ito backup ng guides na ito.','That isn\'t a backup from these guides.'));
      let n=0;for(const [k,v] of Object.entries(j.data)){if(typeof k==='string'&&k.startsWith('offlinelearn:')&&typeof v==='string'&&v.length<300000){try{if(k!=='offlinelearn:settings')JSON.parse(v)}catch(e){continue}
        if(!safeSet(k,v))return;n++}}
      toast(T(n+' na item ang na-restore. Nire-reload ang page…',n+' items restored. Reloading…'));setTimeout(()=>location.reload(),1200)};
    rd.readAsText(f)}}
const K='offlinelearn:';const page=document.body.dataset.page;
const load=k=>{try{return JSON.parse(localStorage.getItem(K+k)||'{}')}catch(e){return {}}};
const save=(k,v)=>safeSet(K+k,JSON.stringify(v));
/* ---------- playground ---------- */
const NODE=/\brequire\(|^\s*import\s|process\.|\bfs\.|readline|module\.exports|export\s|document\.|window\.|alert\(|prompt\(|confirm\(|localStorage/m;
document.querySelectorAll('.codecard').forEach((card,ci)=>{
  const code=card.querySelector('pre code');if(!code)return;
  const lang=(code.className.match(/language-(\w+)/)||[])[1];
  const src=code.textContent;
  if(!(lang==='html'||(lang==='javascript'&&!NODE.test(src))))return;
  const head=card.querySelector('.cc-head');if(!head)return;
  const btn=document.createElement('button');btn.className='copy pg-btn';btn.textContent=T('✏️ Subukan','✏️ Try it');
  head.querySelector('.cc-sp').after(btn);
  btn.onclick=()=>{
    if(card.querySelector('.pg'))return card.querySelector('.pg textarea').focus();
    const pre=card.querySelector('pre');const box=document.createElement('div');box.className='pg';
    box.innerHTML='<textarea spellcheck="false" aria-label="'+T('I-edit ang code','Edit the code')+'"></textarea><div class="pg-bar"><button class="pg-run">▶ '+T('Patakbuhin','Run')+'</button><button class="pg-reset">↺ '+T('Ibalik','Reset')+'</button><button class="pg-close">✕ '+T('Isara','Close')+'</button><span class="pg-hint">Ctrl+Enter</span></div><div class="pg-out"></div>';
    pre.after(box);pre.hidden=true;btn.hidden=true;
    const ta=box.querySelector('textarea'),out=box.querySelector('.pg-out');ta.value=src;
    const fit=()=>{ta.style.height='auto';ta.style.height=Math.min(560,ta.scrollHeight+4)+'px'};fit();ta.addEventListener('input',fit);
    ta.addEventListener('keydown',e=>{if(e.key==='Tab'){e.preventDefault();const s=ta.selectionStart;ta.setRangeText('  ',s,ta.selectionEnd,'end')}
      if(e.key==='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();run()}});
    const id='pg'+ci+'_'+Math.random().toString(36).slice(2);
    function run(){out.innerHTML='';
      if(lang==='html'){const f=document.createElement('iframe');f.className='pg-frame';f.title=T('Resulta ng code','Code result');f.setAttribute('sandbox','allow-scripts allow-forms allow-modals');f.srcdoc=ta.value;out.append(f);return}
      const log=document.createElement('pre');log.className='pg-log';out.append(log);
      const fmt="const F=x=>{try{if(typeof x==='string')return x;if(x===undefined)return 'undefined';if(typeof x==='function')return String(x);if(x instanceof Error)return x.name+': '+x.message;const s=JSON.stringify(x);return s.length>80?JSON.stringify(x,null,2):s.replace(/,(?=[\"\\[{\\d])/g,', ')}catch(e){return String(x)}};";
      const pre=fmt+"let N=0;const P=(t,a)=>{if(++N>500){if(N===501)postMessage({t:'warn',m:'⚠ Output limit (500 lines)'});return}postMessage({t:t,m:a.map(F).join(' ')})};"
        +"self.console={log:(...a)=>P('log',a),info:(...a)=>P('log',a),warn:(...a)=>P('warn',a),error:(...a)=>P('error',a),table:(...a)=>P('log',a)};"
        +"self.onunhandledrejection=e=>{e.preventDefault();P('error',['Uncaught (in promise) '+F(e.reason)])};";
      const src=pre+"\ntry{\n"+ta.value+"\n}catch(e){P('error',['Uncaught '+F(e)])}\npostMessage({t:'sync'})";
      let url,w,any=false,ended=false;
      const line=(t,m)=>{any=true;const d=document.createElement('div');if(t==='error'||t==='warn')d.className='pg-'+t;d.textContent=m;log.append(d)};
      const end=(msg,cls)=>{if(ended)return;ended=true;clearTimeout(kill);clearTimeout(idle);try{w.terminate()}catch(e){}URL.revokeObjectURL(url);
        if(msg)line(cls||'warn',msg);else if(!any)log.textContent=T('(walang output)','(no output)')};
      let idle;
      try{url=URL.createObjectURL(new Blob([src],{type:'text/javascript'}));w=new Worker(url)}catch(e){log.textContent=T('Hindi mapatakbo ang code sa browser na ito.','This browser can\'t run the code here.');return}
      const kill=setTimeout(()=>end(T('⏱ Itinigil pagkalipas ng 3 segundo — baka may infinite loop.','⏱ Stopped after 3 seconds — there may be an infinite loop.')),3000);
      w.onmessage=e=>{const d=e.data;if(d.t==='sync'){idle=setTimeout(()=>end(),1200);return}if(idle){clearTimeout(idle);idle=setTimeout(()=>end(),1200)}line(d.t,d.m)};
      w.onerror=e=>{e.preventDefault();line('error',(e.message||'SyntaxError')+(e.lineno?' (line '+Math.max(1,e.lineno-3)+')':''));end()};
    }
    box.querySelector('.pg-run').onclick=run;
    box.querySelector('.pg-reset').onclick=()=>{ta.value=src;fit();out.innerHTML=''};
    box.querySelector('.pg-close').onclick=()=>{box.remove();pre.hidden=false;btn.hidden=false};
    ta.focus();run();
  };
});
/* ---------- offline app (service worker) ---------- */
if('serviceWorker' in navigator&&(location.protocol==='https:'||location.hostname==='localhost')){
  navigator.serviceWorker.register('sw.js').then(()=>{const st=document.getElementById('offline-st');
    if(st)navigator.serviceWorker.ready.then(()=>{st.hidden=false})}).catch(()=>{});
}
let deferredInstall=null;
addEventListener('beforeinstallprompt',e=>{e.preventDefault();deferredInstall=e;const b=document.getElementById('install-btn');if(b)b.hidden=false});
const ib=document.getElementById('install-btn');
if(ib)ib.onclick=async()=>{if(!deferredInstall)return;deferredInstall.prompt();await deferredInstall.userChoice;deferredInstall=null;ib.hidden=true};
const ios=document.getElementById('ios-tip');
if(ios&&/iphone|ipad|ipod/i.test(navigator.userAgent)&&!navigator.standalone&&location.protocol==='https:')ios.hidden=false;
/* ---------- keyboard access for scrollable boxes ---------- */
function kb(){document.querySelectorAll('pre, main table, .gres').forEach(el=>{
  const sc=el.scrollWidth>el.clientWidth+2||el.scrollHeight>el.clientHeight+2;
  if(sc&&!el.hasAttribute('tabindex')){el.tabIndex=0;el.dataset.kb=1;if(!el.getAttribute('aria-label'))el.setAttribute('aria-label',T('Naka-scroll na laman','Scrollable content'))}
  else if(!sc&&el.dataset.kb){el.removeAttribute('tabindex');delete el.dataset.kb}})}
kb();let kbT;addEventListener('resize',()=>{clearTimeout(kbT);kbT=setTimeout(kb,250)});
document.addEventListener('toggle',()=>setTimeout(kb,50),true);
/* ---------- interactive diagrams ---------- */
document.querySelectorAll('.ix').forEach(ix=>{
  const steps=JSON.parse(ix.dataset.steps||'[]');const info=ix.querySelector('.ix-info');
  if(steps.length){
    const bar=document.createElement('div');bar.className='ix-bar';
    bar.innerHTML='<button class="ix-prev">‹ '+T('Bumalik','Back')+'</button><button class="ix-play">▶ '+T('Simulan','Play')+'</button><button class="ix-next">'+T('Susunod','Next')+' ›</button><button class="ix-reset">↺ '+T('Ulitin','Reset')+'</button><span class="ix-n"></span>';
    const cap=document.createElement('div');cap.className='ix-cap';cap.setAttribute('aria-live','polite');
    ix.prepend(bar);bar.after(cap);
    let k=-1,timer=null;
    function show(n){k=Math.max(-1,Math.min(steps.length-1,n));
      ix.querySelectorAll('[data-step]').forEach(el=>{const s=+el.dataset.step;el.classList.toggle('on',s<=k);el.classList.toggle('cur',s===k)});
      ix.querySelectorAll('[data-only]').forEach(el=>{const o=el.dataset.only.split(',').map(Number);el.classList.toggle('gone',!o.includes(Math.max(k,0)))});
      cap.innerHTML=k<0?T('Pindutin ang ▶ para makita ang daloy, hakbang-hakbang.','Press ▶ to see the flow, step by step.'):steps[k];
      bar.querySelector('.ix-n').textContent=(k+1)+' / '+steps.length;}
    function stop(){clearInterval(timer);timer=null;bar.querySelector('.ix-play').textContent='▶ '+T('Simulan','Play')}
    bar.querySelector('.ix-next').onclick=()=>{stop();show(k+1)};
    bar.querySelector('.ix-prev').onclick=()=>{stop();show(k-1)};
    bar.querySelector('.ix-reset').onclick=()=>{stop();show(-1)};
    bar.querySelector('.ix-play').onclick=()=>{if(timer)return stop();if(k>=steps.length-1)show(-1);
      bar.querySelector('.ix-play').textContent='⏸ '+T('Ihinto','Pause');show(k+1);
      timer=setInterval(()=>{if(k>=steps.length-1)return stop();show(k+1)},1700)};
    show(-1);
  }
  const hs=ix.querySelectorAll('[data-g]');
  if(hs.length){const def=info?info.innerHTML:'';
    const on=el=>{const gs=el.dataset.g.split(' ');ix.classList.add('hl');
      hs.forEach(x=>x.classList.toggle('hot',x.dataset.g.split(' ').some(g=>gs.includes(g))));
      if(info&&el.dataset.info)info.innerHTML=el.dataset.info};
    const off=()=>{ix.classList.remove('hl');hs.forEach(x=>x.classList.remove('hot'));if(info)info.innerHTML=def};
    hs.forEach(el=>{if(!el.dataset.info)return;el.setAttribute('tabindex','0');el.style.cursor='pointer';
      el.addEventListener('mouseenter',()=>on(el));el.addEventListener('mouseleave',off);
      el.addEventListener('focus',()=>on(el));el.addEventListener('blur',off);
      el.addEventListener('click',e=>{e.stopPropagation();on(el)})});
    ix.addEventListener('click',off);
  }
});
/* ---------- bookmarks & notes ---------- */
if(!document.querySelector('section.lesson'))return;
let bm=load('bm'),notes=load('notes');
const navA=id=>document.querySelector('.layout>nav a[href="#'+id+'"]');
document.querySelectorAll('section.lesson').forEach(sec=>{
  const id=sec.id;if(id==='roadmap')return;const h=sec.querySelector('h2');if(!h)return;
  const key=page+'#'+id,title=h.textContent.replace(/^\s*\d+\.\s*/,'');
  const bar=document.createElement('div');bar.className='sec-tools';
  bar.innerHTML='<button class="st-bm" aria-pressed="false"></button><button class="st-nt"></button>';
  h.after(bar);
  const bb=bar.querySelector('.st-bm'),nb=bar.querySelector('.st-nt');
  function paint(){const on=!!bm[key];bb.textContent=(on?'★ ':'☆ ')+(on?T('Naka-bookmark','Bookmarked'):'Bookmark');bb.classList.toggle('on',on);bb.setAttribute('aria-pressed',on);
    const has=notes[key]&&notes[key].text.trim();nb.textContent='📝 '+(has?T('May note','Has a note'):T('Note','Note'));nb.classList.toggle('on',!!has);
    const a=navA(id);if(a){a.classList.toggle('bm',on);a.classList.toggle('nt',!!has)}}
  bb.onclick=()=>{bm=load('bm');if(bm[key])delete bm[key];else bm[key]={g:page,id:id,t:title,at:Date.now()};save('bm',bm);paint()};
  nb.onclick=()=>{let box=sec.querySelector('.st-note');if(box){box.remove();return}
    box=document.createElement('div');box.className='st-note';
    box.innerHTML='<textarea placeholder="'+T('Isulat ang sarili mong notes dito… (kusang nase-save sa browser na ito)','Write your own notes here… (saved automatically in this browser)')+'"></textarea><small></small>';
    bar.after(box);const ta=box.querySelector('textarea'),st=box.querySelector('small');ta.value=(notes[key]||{}).text||'';ta.focus();
    let tm;ta.addEventListener('input',()=>{clearTimeout(tm);tm=setTimeout(()=>{notes=load('notes');
      const prev=notes[key];
      if(ta.value.trim())notes[key]={g:page,id:id,t:title,text:ta.value,at:Date.now()};else delete notes[key];
      if(save('notes',notes))st.textContent=T('✓ Na-save','✓ Saved');paint();
      if(!ta.value.trim()&&prev&&prev.text.trim().length>20)toast(T('Nabura ang note.','Note deleted.'),T('Ibalik','Undo'),()=>{notes=load('notes');notes[key]=prev;save('notes',notes);ta.value=prev.text;paint()})},400)})};
  paint();
});
})();
"""

UI_CSS = """.loader{display:none}
html.ld-show .loader{display:flex;position:fixed;inset:0;z-index:9999;align-items:center;justify-content:center;background:var(--bg,#0b1020)}
.ld-box{display:flex;flex-direction:column;align-items:center;gap:12px;color:var(--ink,#e6edf3);font-family:system-ui,sans-serif}
.ld-logo{display:grid;place-items:center;width:64px;height:64px;border-radius:16px;background:linear-gradient(135deg,#0e74c2,#6d4bd8);color:#fff;font:700 22px ui-monospace,Consolas,monospace}
.ld-bar{display:block;width:180px;height:4px;border-radius:4px;background:rgba(127,127,127,.25);overflow:hidden}
.ld-bar i{display:block;width:40%;height:100%;border-radius:4px;background:var(--accent,#38e1ff);animation:ldmove 1s ease-in-out infinite}
@keyframes ldmove{0%{transform:translateX(-100%)}100%{transform:translateX(250%)}}
@media (prefers-reduced-motion:reduce){.ld-bar i{animation:none;width:100%}}
.nojs{margin:12px;padding:12px 14px;border-radius:12px;background:#fff3cd;color:#5c4400;font:15px/1.5 system-ui,sans-serif}
.toasts{position:fixed;left:50%;bottom:18px;transform:translateX(-50%);z-index:9000;display:flex;flex-direction:column;gap:8px;width:min(92vw,460px);pointer-events:none}
.toast{pointer-events:auto;display:flex;align-items:center;gap:10px;padding:10px 12px 10px 14px;border-radius:12px;background:var(--panel-strong);color:var(--ink);border:1px solid var(--line);box-shadow:0 8px 28px rgba(0,0,0,.35);font-size:14px;line-height:1.4}
.toast span{flex:1}
.toast button{border:1px solid var(--accent);background:transparent;color:var(--accent);border-radius:8px;padding:4px 10px;font-weight:700;cursor:pointer}
.toast .tx{border:0;color:var(--muted);padding:4px 6px}
#preset.arm{color:#e5534b;border-color:#e5534b}
.set-lab{font-weight:700;font-size:13px;margin:14px 0 6px}
.set-row2{display:flex;gap:8px}
.set-btn{flex:1;border:1px solid var(--line);background:var(--panel);color:var(--ink);border-radius:10px;padding:8px;font-weight:600;cursor:pointer}
.set-btn:hover{border-color:var(--accent)}
@media print{.loader,.toasts{display:none!important}}
.appbox{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;margin-top:12px;max-width:720px}
.install-btn{border:0;border-radius:10px;padding:9px 16px;font-weight:700;background:var(--accent);color:#06121f;cursor:pointer}
.offline-st{font-size:13px;color:var(--easy)}
.zip-link{font-size:13.5px;color:var(--accent);text-decoration:none;font-weight:600}
.zip-link:hover{text-decoration:underline}
.paths{margin:26px 0 8px}
.paths h2,.all-h{font-size:1.35rem;margin:0 0 6px}
.all-h{margin-top:30px}
.paths-sub{color:var(--muted);max-width:760px;margin:0 0 14px}
.path-grid{display:grid;gap:12px}
.path{border:1px solid var(--line);border-radius:16px;background:var(--panel);padding:14px 16px}
.path-h{display:flex;gap:12px;align-items:center;margin-bottom:10px}
.path-ic{font-size:26px;line-height:1}
.path-h b{display:block;font-size:1.02rem}.path-h small{color:var(--muted)}
.path-steps{display:flex;flex-wrap:wrap;gap:6px 4px;align-items:center}
.path-steps .alt{display:inline-flex;gap:4px;align-items:center;flex-wrap:wrap}
.path-steps .or{color:var(--muted);font-size:12px;font-style:italic}
.path-steps .arr{color:var(--muted);font-size:13px}
.pchip{position:relative;display:inline-flex;gap:6px;align-items:center;padding:7px 12px 9px;border-radius:999px;border:1px solid var(--line);background:var(--panel-strong);color:var(--ink);text-decoration:none;font-weight:600;font-size:14px;overflow:hidden;min-height:24px}
.pchip:hover{border-color:var(--accent)}
.pchip.done{border-color:var(--easy)}
.pchip.done::after{content:"✓";color:var(--easy);margin-left:2px}
.pc-bar{position:absolute;left:10px;right:10px;bottom:3px;height:3px;border-radius:3px;background:transparent}
.pc-bar.on{background:var(--line)}
.pc-bar b{display:block;height:100%;width:0;border-radius:3px;background:var(--accent)}
@media (min-width:900px){.path-grid{grid-template-columns:1fr 1fr}}

.gsearch{position:relative;margin-top:18px;max-width:720px}
.gsearch input{width:100%;padding:14px 16px;font-size:16px;border-radius:14px;border:1px solid var(--line);background:var(--panel-strong);color:var(--ink);outline:none;box-sizing:border-box}
.gsearch input:focus{border-color:var(--accent);box-shadow:0 0 0 3px var(--accent-soft)}
.gres{margin-top:8px;max-height:60vh;overflow:auto;border:1px solid var(--line);border-radius:14px;background:var(--menu-bg,var(--panel-strong));padding:6px}
.gres .gr{display:block;padding:10px 12px;border-radius:10px;text-decoration:none;color:var(--ink)}
.gres .gr:hover,.gres .gr:focus{background:var(--accent-soft)}
.gres .gr-g{display:block;font-size:12px;color:var(--muted);margin-bottom:2px}
.gres .gr b{display:block;font-size:15px}
.gres .gr small{display:block;color:var(--muted);font-size:13px;margin-top:3px;line-height:1.45}
.gres mark{background:var(--accent-soft);color:var(--accent);border-radius:3px;padding:0 2px}
.gres .none{color:var(--muted);padding:8px 12px;margin:0}
.resume{display:flex;flex-wrap:wrap;gap:6px 12px;align-items:center;margin-top:14px;padding:10px 14px;border:1px solid var(--line);border-left:4px solid var(--accent);border-radius:12px;background:var(--panel);max-width:720px;box-sizing:border-box}
.resume span{font-size:13px;color:var(--muted)}
.resume a{color:var(--accent);font-weight:600;text-decoration:none}
.cprog{height:4px;border-radius:4px;background:var(--line);margin-top:10px;overflow:hidden;opacity:0}
.cprog.on{opacity:1}.cprog i{display:block;height:100%;width:0;background:var(--accent)}
.cpt{color:var(--accent);font-weight:600}
.sr-only{position:absolute!important;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
.ix{margin:16px 0;padding:12px;border:1px solid var(--line);border-radius:14px;background:var(--panel-strong)}
.ix .dg{max-width:760px}
.ix-bar{display:flex;gap:6px;align-items:center;flex-wrap:wrap;margin-bottom:8px}
.ix-bar button{border:1px solid var(--line);background:var(--panel);color:var(--ink);border-radius:8px;padding:5px 11px;font-weight:600;cursor:pointer}
.ix-bar .ix-play{background:var(--accent);color:#06121f;border-color:var(--accent)}
.ix-n{margin-left:auto;font:12px ui-monospace,Consolas,monospace;color:var(--muted)}
.ix-cap,.ix-info{min-height:2.6em;padding:8px 12px;margin:0 0 8px;border-radius:10px;background:var(--accent-soft);font-size:.95em;line-height:1.5}
.ix-info{margin:8px 0 0}
.ix [data-step]{opacity:.12;transition:opacity .35s}
.ix [data-step].on{opacity:1}
.ix [data-step].cur{filter:drop-shadow(0 0 6px var(--accent))}
.ix tr[data-step].cur td{background:var(--accent-soft)}
.ix .gone{display:none}
.ix.hl [data-g]{opacity:.22;transition:opacity .2s}
.ix.hl [data-g].hot{opacity:1}
.ix [data-g][data-info]:focus{outline:none}
.ix table.trace{margin:10px 0 0;font-family:ui-monospace,Consolas,monospace;font-size:13px}
.ix table.trace td,.ix table.trace th{padding:4px 10px}
.dg .bx{fill:transparent;stroke:var(--line)}
.dg .hlbox{fill:none;stroke:var(--accent);stroke-width:3}
.dg .db{fill:var(--accent-soft);stroke:var(--accent);stroke-width:1.5}
.dg .dash{stroke-dasharray:6 4}
.dg .thin{stroke:var(--ink);stroke-width:1.4;fill:none}
.dg .fillink{fill:var(--ink)}
.dg .wf{fill:none;stroke:var(--muted);stroke-width:1.5}
.dg .wf2{fill:var(--line);stroke:none}
.pg-btn{margin-right:6px}
.pg textarea{display:block;width:100%;box-sizing:border-box;min-height:120px;padding:14px;border:0;border-top:1px solid var(--line);background:var(--code-bg);color:#e6edf3;font:13.5px/1.55 ui-monospace,Menlo,Consolas,monospace;resize:vertical;outline:none;tab-size:2}
.pg-bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;padding:8px 12px;border-top:1px solid var(--line)}
.pg-bar button{border:1px solid var(--line);background:var(--panel);color:var(--ink);border-radius:8px;padding:5px 12px;font-weight:600;cursor:pointer}
.pg-bar .pg-run{background:var(--accent);color:#06121f;border-color:var(--accent)}
.pg-hint{margin-left:auto;font-size:12px;color:var(--muted)}
.pg-out{padding:0 12px 12px}
.pg-frame{width:100%;height:340px;border:1px solid var(--line);border-radius:10px;background:#fff}
.pg-log{margin:0;padding:10px 12px;border-radius:10px;background:var(--code-bg);color:#d1fae5;font:13px/1.5 ui-monospace,Menlo,Consolas,monospace;white-space:pre-wrap;min-height:20px}
.pg-log .pg-error{color:#fca5a5}.pg-log .pg-warn{color:#fcd34d}
.sec-tools{display:flex;gap:8px;margin:-4px 0 12px;flex-wrap:wrap}
.sec-tools button{border:1px solid var(--line);background:transparent;color:var(--muted);border-radius:99px;padding:3px 11px;font-size:12.5px;cursor:pointer}
.sec-tools button:hover{color:var(--ink);border-color:var(--accent)}
.sec-tools button.on{color:var(--accent);border-color:var(--accent);background:var(--accent-soft)}
.st-note{margin:0 0 14px}
.st-note textarea{width:100%;box-sizing:border-box;min-height:110px;padding:10px 12px;border-radius:12px;border:1px solid var(--accent);background:var(--panel-strong);color:var(--ink);font:inherit;resize:vertical;outline:none}
.st-note small{color:var(--muted);font-size:12px}
.layout>nav a.bm span::after{content:" ★";color:#f5b301}
.layout>nav a.nt span::after{content:" 📝";font-size:11px}
.layout>nav a.bm.nt span::after{content:" ★📝"}
.saved{margin-top:14px;max-width:720px;border:1px solid var(--line);border-radius:14px;background:var(--panel);padding:10px 14px}
.saved h3{margin:4px 0 8px;font-size:15px}
.saved a{display:block;padding:6px 8px;border-radius:8px;text-decoration:none;color:var(--ink)}
.saved a:hover{background:var(--accent-soft)}
.saved a small{display:block;color:var(--muted);font-size:12.5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
@media print{
  .sec-tools,.st-note:not(:has(textarea:not(:placeholder-shown))),.pg-btn,
  header,.topnav,.layout>nav,.sp-wrap,#settings,.settings,.copy,.pager,.gsearch,.resume,.side-prog,.to-top,.scrim,.site-foot{display:none!important}
  html,body{background:#fff!important;color:#000!important}
  .layout{display:block!important}main,.content{margin:0!important;max-width:none!important}
  .lesson{break-inside:auto;border:none!important;box-shadow:none!important;background:none!important;padding:0!important;margin:0 0 18px!important}
  .lesson h2{break-after:avoid}
  pre,.codecard,.dgfig,.callout,.mist,table{break-inside:avoid}
  pre,pre code{white-space:pre-wrap!important;word-break:break-word}
  *{backdrop-filter:none!important;-webkit-backdrop-filter:none!important;text-shadow:none!important;animation:none!important}
}
"""

INDEX_JS = r"""
(function(){
const K='offlinelearn:';
const data=JSON.parse(document.getElementById('sidx').textContent);
const get=k=>{try{return JSON.parse(localStorage.getItem(K+k)||'null')}catch(e){return null}};
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
/* progress on cards */
document.querySelectorAll('.cpt').forEach(el=>{const g=el.dataset.g,tot=+el.dataset.total;const seen=get('visited:'+g)||{};
  const n=Math.min(tot,Object.keys(seen).length);if(!n)return;const pct=Math.round(100*n/tot);
  el.textContent='· '+pct+'%';const bar=document.querySelector('.cprog i[data-g="'+g+'"]');if(bar){bar.style.width=pct+'%';bar.parentNode.classList.add('on');}});
document.querySelectorAll('.pc-bar b').forEach(b=>{const el=document.querySelector('.cpt[data-g="'+b.dataset.g+'"]');if(!el)return;
  const seen=get('visited:'+b.dataset.g)||{};const n=Math.min(+el.dataset.total,Object.keys(seen).length);
  if(n){b.style.width=Math.round(100*n/(+el.dataset.total))+'%';b.parentNode.classList.add('on');if(n>=+el.dataset.total)b.closest('.pchip').classList.add('done')}});
/* resume */
const r=get('recent');
if(r&&r.g&&r.id){const gi=data.g.findIndex(x=>x[0].replace(/(\.en)?\.html$/,'')===r.g);
  if(gi>=0){const sec=data.s.find(s=>s[0]===gi&&s[1]===r.id);const a=document.createElement('a');a.id='resume-a';document.getElementById('resume').append(a);
    a.href=data.g[gi][0]+'#'+r.id;a.textContent=data.g[gi][2]+' '+data.g[gi][1]+' → '+(sec?sec[2]:r.t||r.id);
    document.getElementById('resume').hidden=false;}}
/* bookmarks & notes */
(function(){const bm=get('bm')||{},nt=get('notes')||{};const items={};
  for(const [k,v] of Object.entries(bm))items[k]={...v,bm:true};
  for(const [k,v] of Object.entries(nt))items[k]={...(items[k]||v),note:v.text};
  const list=Object.values(items).sort((a,b)=>(b.at||0)-(a.at||0));if(!list.length)return;
  const box=document.getElementById('saved');
  box.innerHTML='<h3>⭐ @@SAVED@@</h3>'+list.slice(0,20).map(it=>{const gi=data.g.findIndex(x=>x[0].replace(/(\.en)?\.html$/,'')===it.g);if(gi<0)return'';
    return '<a href="'+data.g[gi][0]+'#'+it.id+'">'+(it.bm?'★ ':'')+(it.note?'📝 ':'')+data.g[gi][2]+' '+esc(data.g[gi][1])+' → '+esc(it.t||it.id)+(it.note?'<small>'+esc(it.note.slice(0,140))+'</small>':'')+'</a>'}).join('');
  box.hidden=false;})();
/* global search */
const q=document.getElementById('gq'),box=document.getElementById('gres');
const norm=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
const idx=data.s.map(s=>[norm(s[2]),norm(s[3])]);
function mark(s,ws){let o=esc(s);ws.forEach(w=>{if(w.length<2)return;o=o.replace(new RegExp('('+w.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')','gi'),'<mark>$1</mark>')});return o}
function run(){const raw=q.value.trim();if(raw.length<2){box.hidden=true;box.innerHTML='';return}
  const ws=norm(raw).split(/\s+/).filter(Boolean);const res=[];
  data.s.forEach((s,i)=>{const [t,x]=idx[i];let sc=0;for(const w of ws){const inT=t.includes(w),inX=x.includes(w);if(!inT&&!inX)return;sc+=inT?10:1;if(t.startsWith(w))sc+=3}
    res.push([sc,i])});
  res.sort((a,b)=>b[0]-a[0]);
  if(!res.length){box.innerHTML='<p class="none">@@NONE@@</p>';box.hidden=false;return}
  box.innerHTML=res.slice(0,40).map(([sc,i])=>{const s=data.s[i],g=data.g[s[0]];const x=s[3],lx=norm(x);
    let p=-1;for(const w of ws){p=lx.indexOf(w);if(p>=0)break}const st=Math.max(0,p-60);
    const snip=(st>0?'…':'')+x.slice(st,st+170)+(x.length>st+170?'…':'');
    return '<a class="gr" href="'+g[0]+'#'+s[1]+'"><span class="gr-g">'+g[2]+' '+esc(g[1])+'</span><b>'+mark(s[2],ws)+'</b><small>'+mark(snip,ws)+'</small></a>'}).join('')
    +(res.length>40?'<p class="none">+'+(res.length-40)+'</p>':'');
  box.hidden=false}
let tm;q.addEventListener('input',()=>{clearTimeout(tm);tm=setTimeout(run,120)});
q.addEventListener('keydown',e=>{if(e.key==='Escape'){q.value='';run()}});
document.addEventListener('keydown',e=>{if(e.key==='/'&&document.activeElement!==q&&!/INPUT|TEXTAREA/.test(document.activeElement.tagName)){e.preventDefault();q.focus()}});
})();
"""

def render_index(tracks):
    groups = ""
    for key, (label, desc) in tiers().items():
        ts = [t for t in tracks if t["tier"] == key]
        cards = "".join(f"""<a class="card" href="{href(t['file'])}"><div class="ic">{t['icon']}</div>
<h3>{html.escape(t['title'])}</h3><p>{html.escape(t['blurb'])}</p><div class="meta">{t['sections']} sections <span class="cpt" data-g="{t['file']}" data-total="{t['sections']}"></span></div><div class="cprog"><i data-g="{t['file']}"></i></div></a>""" for t in ts)
        groups += f'<h2 class="grp"><span class="tier t-{key}">{label}</span> {desc}</h2><div class="grid">{cards}</div>'
    order = L("""<li><b>HTML → CSS</b>: para makita mo agad ang resulta ng ginagawa mo.</li>
<li><b>Python</b>: dito mo matututunan ang tunay na programming logic (variables, if, loops, functions).</li>
<li><b>SQL</b>: paano mag-imbak at kumuha ng data sa database.</li>
<li><b>JavaScript</b>: gawing interactive ang HTML/CSS mo. Pagkatapos, <b>TypeScript</b> para mahuli ang mga mali bago tumakbo, at <b>PHP</b> para sa backend na kumokonekta sa SQL.</li>
<li><b>Git</b>: simulan nang maaga at gamitin sa lahat ng project mo.</li>
<li><b>Linux/Bash</b>: kasabay ng kahit alin; kailangan ito sa servers at development.</li>
<li><b>Java</b> o <b>C#</b>: OOP nang mas malalim (magkahawig sila). Pagkatapos, <b>C → C++</b> para maintindihan ang memory at kung paano talaga gumagana ang computer.</li>""",
"""<li><b>HTML → CSS</b>: so you see the result of your work right away.</li>
<li><b>Python</b>: where you learn real programming logic (variables, if, loops, functions).</li>
<li><b>SQL</b>: how to store and retrieve data in a database.</li>
<li><b>JavaScript</b>: make your HTML/CSS interactive. Then <b>TypeScript</b> to catch mistakes before the code runs, and <b>PHP</b> for a backend that talks to SQL.</li>
<li><b>Git</b>: start early and use it in every project.</li>
<li><b>Linux/Bash</b>: alongside any of the others; you need it for servers and development.</li>
<li><b>Java</b> or <b>C#</b>: OOP in more depth (they're very similar). Then <b>C → C++</b> to understand memory and how the computer really works.</li>""")
    howto = L("""<li>Sa ilalim ng bawat code example ay may <b>▶ Paano i-run</b> (saan ise-save at anong command ang gagamitin) at ang <b>totoong output</b> nito. Pinatakbo talaga ang mga program para makuha ang output, kaya puwede mong ikumpara ang resulta mo.</li>
<li><b>I-type ang bawat example</b>, huwag lang i-copy-paste. Mas natatandaan ng kamay at utak ang syntax kapag tinatype.</li>
<li><b>Baguhin ang example</b>: ibahin ang values, tanggalin ang isang linya, sadyang gumawa ng mali, at basahin ang error message.</li>
<li><b>Ipaliwanag sa sarili</b> ang bawat linya bago lumipat sa susunod na section.</li>
<li><b>Gumawa ng maliit na sariling project</b> pagkatapos ng bawat Part, gamit lang ang natutunan mo.</li>
<li>Kapag nakalimutan ang syntax, tingnan ang <b>Cheat Sheet</b> sa dulo ng bawat guide. Normal lang iyon; walang nagme-memorize ng lahat.</li>
<li>Gamitin ang <b>search box</b> sa sidebar para hanapin ang topic o kahit anong salita, at ang <b>⚙ Settings</b> para palitan ang language, theme at laki ng text.</li>
<li>Pindutin ang <b>✏️ Subukan</b> sa HTML at JavaScript examples para i-edit at patakbuhin ang code mismo sa page. Gamitin ang <b>☆ Bookmark</b> at <b>📝 Note</b> sa bawat section; makikita mo sila rito sa home page.</li>""",
"""<li>Under every code example there's <b>▶ How to run</b> (where to save it and which command to use) and its <b>real output</b>. The programs were actually run to get the output, so you can compare your result.</li>
<li><b>Type every example</b> instead of just copy-pasting. Your hands and brain remember syntax better when you type it.</li>
<li><b>Change the example</b>: tweak values, delete a line, make a deliberate mistake, and read the error message.</li>
<li><b>Explain every line to yourself</b> before moving to the next section.</li>
<li><b>Build a small project of your own</b> after each Part, using only what you've learned.</li>
<li>When you forget the syntax, check the <b>Cheat Sheet</b> at the end of each guide. That's normal; nobody memorizes everything.</li>
<li>Use the <b>search box</b> in the sidebar to find a topic or any word, and <b>⚙ Settings</b> to change the language, theme and text size.</li>
<li>Press <b>✏️ Try it</b> on HTML and JavaScript examples to edit and run the code right on the page. Use <b>☆ Bookmark</b> and <b>📝 Note</b> on any section; they show up here on the home page.</li>""")
    docs = L("""<h3>Para sa mga bagay na wala rito: offline documentation</h3>
<p>Walang guide na kayang isama ang bawat function ng bawat library. Habang may internet, i-download ang official docs para magamit offline:</p><ul>
<li><b>DevDocs.io</b>: buksan sa browser, piliin ang docs (HTML, CSS, JS, Python, PHP, Java, C, C++, SQL, Git…), tapos i-enable ang offline mode sa Preferences.</li>
<li><b>Zeal</b> (Windows/Linux) o <b>Dash</b> (Mac): desktop app na may offline docs ng halos lahat ng language at framework.</li>
<li><b>Linux</b>: built-in na ang <code>man</code> pages (hal. <code>man 3 printf</code>, <code>man grep</code>). Python: <code>python -m pydoc -b</code> para sa offline docs sa browser.</li></ul>""",
"""<h3>For anything not covered here: offline documentation</h3>
<p>No guide can include every function of every library. While you have internet, download the official docs to use offline:</p><ul>
<li><b>DevDocs.io</b>: open it in a browser, pick the docs (HTML, CSS, JS, Python, PHP, Java, C, C++, SQL, Git…), then enable offline mode in Preferences.</li>
<li><b>Zeal</b> (Windows/Linux) or <b>Dash</b> (Mac): a desktop app with offline docs for almost every language and framework.</li>
<li><b>Linux</b>: <code>man</code> pages are built in (e.g. <code>man 3 printf</code>, <code>man grep</code>). Python: <code>python -m pydoc -b</code> for offline docs in a browser.</li></ul>""")
    intro = L("Isang guide kada language: paano mag-setup, paano basahin at isulat ang syntax, paano gamitin ang bawat feature, paano mag-isip habang nagco-code, at ang mga tool na ginagamit sa totoong projects (frameworks, databases, GUI, testing, deployment). Nakaayos ayon sa hirap aralin ang mga language. Gumagana kahit walang internet.",
              "One guide per language: how to set up, how to read and write the syntax, how to use every feature, how to think while coding, and the tools used in real projects (frameworks, databases, GUI, testing, deployment). Languages are grouped by how hard they are to learn. Works without internet.")
    PATHS = [
        ("🌐", L("Web developer", "Web developer"), L("Gumawa ng websites at web apps.", "Build websites and web apps."),
         ["html", "css", "javascript", "typescript", "php", "sql", "git"]),
        ("🎓", L("Capstone / thesis", "Capstone / thesis"), L("Mula disenyo hanggang gumaganang system.", "From design to a working system."),
         ["diagrams", "sql", "html", "css", ("php", "python"), "git"]),
        ("📊", L("Data at automation", "Data and automation"), L("Scripts, reports at pagproseso ng data.", "Scripts, reports and data processing."),
         ["python", "sql", "linux", "git"]),
        ("🏢", L("Software engineering (OOP)", "Software engineering (OOP)"), L("Malalaking program, classes at teamwork.", "Large programs, classes and teamwork."),
         ["python", ("java", "csharp"), "diagrams", "git"]),
        ("⚙️", L("Systems at low-level", "Systems and low-level"), L("Paano talaga gumagana ang computer.", "How the computer really works."),
         ["linux", "c", "cpp", "git"]),
    ]
    tmap = {t["file"]: t for t in tracks}
    def chip(f):
        if isinstance(f, tuple):
            return f'<span class="alt">' + f'<span class="or">{L("o", "or")}</span>'.join(chip(x) for x in f) + '</span>'
        t = tmap[f]
        return (f'<a class="pchip" href="{href(f)}"><span>{t["icon"]}</span>{html.escape(t["title"])}'
                f'<i class="pc-bar"><b data-g="{f}"></b></i></a>')
    paths = "".join(f'<div class="path"><div class="path-h"><span class="path-ic">{ic}</span><div><b>{html.escape(name)}</b><small>{html.escape(desc)}</small></div></div>'
                    f'<div class="path-steps">' + '<span class="arr">→</span>'.join(chip(f) for f in fs) + '</div></div>' for ic, name, desc, fs in PATHS)
    paths_html = (f'<section class="paths" aria-labelledby="paths-h"><h2 id="paths-h">{L("Saan magsisimula? Pumili ng path", "Where to start? Pick a path")}</h2>'
                  f'<p class="paths-sub">{L("Hindi mo kailangang aralin lahat. Pumili ng layunin at sundan ang pagkakasunod — puwede kang lumipat anumang oras. Kung hindi ka sigurado, magsimula sa <b>Python</b> o <b>HTML</b>.", "You don&#x27;t need to learn everything. Pick a goal and follow the order — you can switch anytime. If you&#x27;re not sure, start with <b>Python</b> or <b>HTML</b>.")}</p>'
                  f'<div class="path-grid">{paths}</div></section>')
    sidx = search_index(tracks)
    sbox = f"""<div class="gsearch"><input id="gq" type="search" autocomplete="off" placeholder="{L('🔎 Hanapin sa lahat ng guide (hal. loop, JOIN, pointer, flexbox)…', '🔎 Search all guides (e.g. loop, JOIN, pointer, flexbox)…')}" aria-label="{L('Hanapin sa lahat ng guide', 'Search all guides')}">
<div id="gres" class="gres" hidden></div></div>
<div class="appbox"><button id="install-btn" class="install-btn" hidden>📲 {L("I-install bilang app", "Install as an app")}</button>
<span id="offline-st" class="offline-st" hidden>✓ {L("Naka-save na para magamit offline", "Saved for offline use")}</span>
<span id="ios-tip" class="offline-st" hidden>{L("iPhone: pindutin ang Share → <b>Add to Home Screen</b>", "iPhone: tap Share → <b>Add to Home Screen</b>")}</span>
<a class="zip-link" href="https://github.com/space-boy09195/offline-programming-guides/archive/refs/heads/main.zip">⬇ {L("I-download lahat (ZIP)", "Download everything (ZIP)")}</a></div>
<div id="saved" class="saved" hidden></div><div id="resume" class="resume" hidden><span>{L('Ituloy kung saan ka huminto', 'Continue where you left off')}</span></div>"""
    page = (head("Offline Programming Guides", "index", alt_href("index")) + topbar("index")
            + f"""<main class="wrap"><div class="hero"><h1><span class="ico">📚</span> <span class="grad">Offline Programming Guides</span></h1><p>{intro}</p>{sbox}</div>
{paths_html}
<h2 class="all-h">{L("Lahat ng guide", "All guides")}</h2>
{groups}
<div class="how"><h3>{L("Paano mag-aral gamit ang mga guide", "How to study with these guides")}</h3><ol>{howto}</ol>{docs}</div></main>"""
            + f'<script id="sidx" type="application/json">{sidx}</script><script>{INDEX_JS.replace("@@NONE@@", L("Walang nahanap. Subukan ang ibang salita.", "No results. Try a different word.")).replace("@@SAVED@@", L("Mga bookmark at notes mo", "Your bookmarks and notes"))}</script>'
            + foot())
    with open(os.path.join(OUT, href("index")), "w", encoding="utf-8") as f:
        f.write(page)

if __name__ == "__main__":
    mods = ["c_html", "c_css", "c_python", "c_sql", "c_git", "c_diagrams", "c_javascript", "c_typescript", "c_php", "c_java", "c_csharp", "c_linux", "c_c", "c_cpp"]
    i18n.load()
    for x in mods:
        mm = importlib.import_module(x)
        GUIDES.append((mm.FILE, mm.TITLE, mm.ICON, mm.TIER, mm.BLURB))
    for lang in ("tl", "en"):
        i18n.LANG = lang
        tracks = [render_track(x) for x in mods]
        render_index(tracks)
        print(lang, sum(t["sections"] for t in tracks), "sections")
    import make_pwa
    print("pwa", make_pwa.build(OUT))
    if i18n.MISSING:
        print("UNTRANSLATED:", len(i18n.MISSING))
        for x in sorted(i18n.MISSING)[:40]:
            print("  -", x)

