import json, sys, textwrap, importlib, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i18n, gen
MODS = ["c_html","c_css","c_python","c_sql","c_git","c_javascript","c_php","c_java","c_linux","c_c","c_cpp"]
seen = set()
def add(out, text):
    if not text or not text.strip(): return
    k = i18n.h(text)
    if k in seen: return
    seen.add(k); out.append({"hash": k, "text": text.strip()})
def md_parts(out, text):
    t = textwrap.dedent(text).strip()
    for is_code, chunk in i18n.segments(t):
        if not is_code: add(out, chunk)
for mod in MODS:
    m = importlib.import_module(mod)
    out = []
    add(out, m.BLURB)
    for p in gen.with_extras(m):
        for l in p["lessons"]:
            add(out, l["title"]); md_parts(out, l["body"])
            for e in l.get("ex", []):
                add(out, e["t"]); md_parts(out, e["q"])
                if e.get("hint"): md_parts(out, e["hint"])
                md_parts(out, e["sol"])
    json.dump(out, open(f"tr/seg_{m.FILE}.json", "w"), ensure_ascii=False, indent=0)
    print(m.FILE, len(out), sum(len(x["text"]) for x in out))
