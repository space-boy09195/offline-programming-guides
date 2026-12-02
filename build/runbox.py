"""Adds a 'Paano i-run' box (and real output) under every code block."""
import hashlib, html, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = json.load(open(os.path.join(HERE, "runs.json"))) if os.path.exists(os.path.join(HERE, "runs.json")) else {}
SAMPLES = {}
try:
    import runner
    SAMPLES = runner.SAMPLE_FILES
except Exception:
    pass

PAT = re.compile(r'<pre><code class="language-(\w+)">(.*?)</code></pre>', re.S)
def _load_cmt():
    import re as _r
    try:
        tl = json.load(open(os.path.join(HERE, "tr", "comments_tl.json")))
    except Exception:
        return []
    en = {}
    for fn in ("comments_en_1.txt", "comments_en_2.txt"):
        p = os.path.join(HERE, "tr", fn)
        if not os.path.exists(p): continue
        for blk in _r.split(r"^@@ ", open(p).read(), flags=_r.M)[1:]:
            n, _, t = blk.partition("\n")
            en[int(n)] = t.rstrip("\n")
    xp = os.path.join(HERE, "tr", "comments_extra.txt")
    extra = [tuple(l.rstrip("\n").split("\t")) for l in open(xp) if "\t" in l] if os.path.exists(xp) else []
    try:
        import importlib.util as _u
        sp = _u.spec_from_file_location("code_en", os.path.join(HERE, "tr", "code_en.py")); cm = _u.module_from_spec(sp); sp.loader.exec_module(cm)
        extra = extra + list(cm.PAIRS)
    except FileNotFoundError:
        pass
    pairs = extra + [(tl[i], en[i]) for i in range(len(tl)) if i in en and en[i] != tl[i]]
    pairs.sort(key=lambda p: -len(p[0]))   # longest first
    return pairs
CMT = _load_cmt()

def en_code(code):
    for a, b in CMT:
        if a in code:
            code = code.replace(a, b)
    return code

PAT_ANY = re.compile(r'<pre><code>(.*?)</code></pre>', re.S)
DEFAULT_FILE = {"python": "example.py", "javascript": "app.js", "php": "index.php", "c": "main.c", "cpp": "main.cpp",
                "java": "Main.java", "csharp": "Program.cs", "typescript": "app.ts", "mermaid": "diagram.mmd", "plantuml": "diagram.puml", "html": "index.html", "css": "style.css", "bash": "script.sh", "sql": "query.sql"}

def key(lang, code):
    return hashlib.sha1((lang + "\0" + code).encode()).hexdigest()[:16]

def c(x):
    return f"<code>{html.escape(x)}</code>"

def fname(lang, code, info):
    f = info.get("file")
    if f:
        return f.split("/")[-1] if lang in ("java", "c", "cpp") else f
    if lang == "java":
        m = re.search(r"public\s+(?:final\s+)?class\s+(\w+)", code)
        return (m.group(1) if m else "Main") + ".java"
    return DEFAULT_FILE.get(lang, "file.txt")

def transcript(out, stdin):
    """Bold the user's typed input inside a terminal transcript."""
    esc = html.escape(out)
    if not stdin:
        return esc
    if stdin == "@guess":
        return re.sub(r"(Hula: )(\d+)", r'\1<b class="typed">\2</b>', esc)
    pos = 0
    for line in stdin.split("\n"):
        line = line.strip()
        if not line:
            continue
        e = html.escape(line)
        i = esc.find(e, pos)
        if i < 0:
            continue
        esc = esc[:i] + f'<b class="typed">{e}</b>' + esc[i + len(e):]
        pos = i + len(f'<b class="typed">{e}</b>')
    return esc

def how_to(lang, code, info, page):
    import i18n
    if i18n.LANG == "en":
        from runbox_en import how_to_en
        return how_to_en(lang, code, info, page)
    st = info.get("status", "static")
    f = fname(lang, code, info)
    args = " ".join(info.get("args") or [])
    args = (" " + args) if args else ""
    needs = []
    if lang in ("c", "cpp"):
        if re.search(r"<math\.h>|sqrt\(|pow\(", code) and lang == "c":
            needs.append("-lm")
        if re.search(r"pthread|<thread>|std::thread|async\(", code):
            needs.append("-pthread")
    extra = (" " + " ".join(needs)) if needs else ""

    if lang == "python":
        if info.get("cmd"):
            return f"I-save ang dalawang file sa iisang folder, tapos sa terminal: {c(info['cmd'])} (kailangan ng {c('pip install pytest')})."
        if st == "server_gui":
            if "Flask" in code:
                return f"I-install muna ang Flask ({c('pip install flask')}), i-save bilang {c(f)}, tapos {c('python3 ' + f)}. Buksan sa browser ang {c('http://127.0.0.1:5000')}. Hindi ito titigil hangga't hindi mo pinipindot ang Ctrl+C."
            return f"I-save bilang {c(f)}, tapos {c('python3 ' + f)}. May lalabas na window; tatakbo ito hanggang isara mo."
        if info.get("mode") == "repl" and st == "ok":
            return (f"Pinakamadaling subukan sa <b>Python REPL</b>: i-type ang {c('python3')} (Windows: {c('python')}) sa terminal, "
                    f"tapos i-type ang bawat linya. Ang mga linyang may value ay agad na ipapakita. (Kung isasave sa file, lagyan ng {c('print()')} ang gusto mong makita.)")
        base = f"I-save bilang {c(f)}, tapos sa terminal: {c('python3 ' + f + args)} (Windows: {c('python ' + f + args)})."
        if re.search(r"^import (pandas|matplotlib|requests|flask)|^from (flask|pandas)", code, re.M):
            pk = " ".join(sorted(set(re.findall(r"^(?:import|from) (pandas|matplotlib|requests|flask|openpyxl)", code, re.M))))
            base = f"I-install muna ({c('pip install ' + pk)}), tapos " + base[0].lower() + base[1:]
        if info.get("prefix"):
            base += " Ituloy lang ito sa parehong file ng naunang example sa section na ito (ginagamit nito ang mga variable doon)."
        if st in ("fragment",):
            return base + " Bahagi lang ito ng mas malaking program — pagsamahin sa naunang code ng section bago patakbuhin."
        if st == "nooutput":
            return base + " Walang ipi-print ang code na ito nang mag-isa: nagde-define lang ito ng function/class. Tawagin ito (hal. sa ilalim ng file) para makita ang resulta."
        return base

    if lang == "javascript":
        if st == "browser":
            return f"Code ito para sa <b>browser</b>: ilagay sa loob ng {c('<script>')} sa HTML file (o sa {c(f)} na naka-link gamit ang {c('<script src=\"' + f + '\"></script>')}), buksan ang HTML sa browser, at tingnan ang resulta sa page o sa Console ({c('F12')})."
        if "useState" in code or f.endswith(".jsx"):
            return f"Bahagi ito ng React project na ginawa gamit ang Vite ({c('npm create vite@latest')}). Palitan ang laman ng {c('src/App.jsx')}, tapos {c('npm run dev')} at buksan ang URL na ipapakita."
        if "vitest" in code:
            return f"I-save ang dalawang file sa iisang project, {c('npm install -D vitest')}, tapos {c('npx vitest')}. Ipapakita nito kung pumasa (✓) o bumagsak (✗) ang bawat test."
        if st == "server_gui":
            return f"I-save bilang {c(f)}, tapos {c('node ' + f)}. Buksan ang {c('http://localhost:3000')} sa browser. Tatakbo ito hanggang pindutin mo ang Ctrl+C."
        if "fetch(" in code:
            return f"Kailangan nito ng tumatakbong server/API (hal. ang PHP o Node API sa guide). Ilagay sa {c('<script type=\"module\">')} ng page na sine-serve ng parehong server."
        if re.search(r"^\s*(import|export)\b", code, re.M):
            return (f"ES modules ito: i-save ang bawat bahagi sa sariling file (tingnan ang comment sa itaas ng bawat isa). "
                    f"Sa Node, gamitin ang {c('.mjs')} na extension o idagdag ang {c('\"type\": \"module\"')} sa {c('package.json')}, tapos {c('node main.mjs')}. Sa browser, kailangan ng {c('<script type=\"module\">')} at local server.")
        node_only = re.search(r"require\(|process\.|readline", code)
        base = f"I-save bilang {c(f)}, tapos sa terminal: {c('node ' + f + args)}."
        if not node_only:
            base += f" O kaya i-paste sa browser Console ({c('F12')} → Console)."
        if info.get("prefix"):
            base += " Ituloy ito sa parehong file ng naunang example sa section na ito."
        if st == "nooutput":
            base += " Walang ipi-print ang code na ito nang mag-isa; lagyan ng {} para makita ang values.".format(c("console.log()"))
        elif st == "fragment":
            base += " Bahagi lang ito ng mas malaking program — pagsamahin sa naunang code ng section."
        return base

    if lang == "php":
        if st == "ok":
            return f"I-save bilang {c(f)}, tapos sa terminal: {c('php ' + f)}. O ilagay sa {c('htdocs')} ng XAMPP at buksan ang {c('http://localhost/' + f)}."
        if re.search(r"Route::|Blade|\{\{|artisan", code):
            return "Code ito sa loob ng Laravel project (tingnan ang comment sa itaas para sa file path). Patakbuhin ang project gamit ang " + c("php artisan serve") + "."
        if "phpunit" in code.lower() or "TestCase" in code:
            return f"I-save sa {c('tests/')}, tapos {c('vendor/bin/phpunit tests')} (kailangan ng {c('composer require --dev phpunit/phpunit')})."
        if st == "web":
            db = " at <b>MySQL</b>" if re.search(r"PDO|\$pdo|mysql", code) else ""
            return (f"Web page ito: i-save bilang {c(f)} sa {c('C:\\xampp\\htdocs\\myapp\\')}, i-Start ang <b>Apache</b>{db} sa XAMPP Control Panel, "
                    f"tapos buksan ang {c('http://localhost/myapp/' + f)} sa browser. (O sa folder na iyon: {c('php -S localhost:8000')} → {c('http://localhost:8000/' + f)}.)")
        if st == "nooutput":
            return f"Setting/definition lang ito — ilagay sa itaas ng PHP file mo (hal. {c(f)}). Wala itong ipapakita nang mag-isa."
        return f"Bahagi ito ng mas malaking PHP program — ilagay sa file kung saan mo ito kailangan (hal. {c(f)}) at patakbuhin sa {c('php ' + f)} o sa XAMPP."

    if lang in ("c", "cpp"):
        cc = "gcc -Wall" if lang == "c" else "g++ -std=c++17 -Wall"
        src = f
        if info.get("file") and f.endswith((".h", ".hpp")):
            return f"Header file ito: i-save bilang {c(f)} sa parehong folder ng ibang source files. Isinasama ito sa ibang file gamit ang {c('#include \"' + f + '\"')}."
        if info.get("file") and f not in ("main.c", "main.cpp") and "main(" not in code:
            return f"I-save bilang {c(f)} sa parehong folder, tapos i-compile kasama ng main file: {c(cc + ' main.' + ('c' if lang == 'c' else 'cpp') + ' ' + f + extra + ' -o app')} → {c('./app')}."
        if st == "server_gui":
            if "QApplication" in code:
                return "Kailangan ng Qt (i-install ang Qt Creator). Gumawa ng bagong Qt Widgets project, ilagay ang code sa main.cpp, at pindutin ang Run."
            if "sf::" in code:
                return f"Kailangan ng SFML ({c('sudo apt install libsfml-dev')}). Compile: {c('g++ -std=c++17 main.cpp -o game -lsfml-graphics -lsfml-window -lsfml-system')}, tapos {c('./game')}."
            return f"I-compile: {c(cc + ' ' + src + extra + ' -o server')} → patakbuhin: {c('./server')}. Tatakbo ito hanggang pindutin ang Ctrl+C; sa ibang terminal, kumonekta gamit ang {c('nc 127.0.0.1 9000')}."
        if st == "definitions":
            what = "function/struct" if lang == "c" else "function/class"
            return (f"Mga {what} definition ito: ilagay sa <b>itaas ng {c('main()')}</b> sa iyong {c(src)} (o sa sariling {c('.h/.' + ('c' if lang == 'c' else 'cpp'))} file), "
                    f"tapos tawagin mula sa {c('main()')}. Compile: {c(cc + ' ' + src + extra + ' -o prog')} → {c('./prog')}.")
        if info.get("wrapped"):
            hdr = c("#include <stdio.h>") if lang == "c" else c("#include <iostream>") + " at " + c("using namespace std;")
            return (f"Mga statement ito: ilagay sa loob ng {c('int main() { ... }')} (kasama ang {hdr} at iba pang kailangang header sa itaas), "
                    f"tapos i-compile: {c(cc + ' ' + src + extra + ' -o prog')} → {c('./prog')} (Windows: {c('prog.exe')}).")
        if "#include \"" in code and st != "ok":
            return f"Kasama ito ng ibang files sa section na ito. I-compile nang sabay: {c(cc + ' *.' + ('c' if lang == 'c' else 'cpp') + ' -o app')} → {c('./app')}."
        base = f"I-save bilang {c(src)}, i-compile: {c(cc + ' ' + src + extra + ' -o prog')}, tapos patakbuhin: {c('./prog' + args)} (Windows: {c('prog.exe' + args)})."
        if re.search(r"gtest|catch2", code, re.I):
            return "Test file ito: idagdag sa CMake project gaya ng ipinakita, tapos " + c("cmake --build build && ctest --test-dir build") + "."
        return base

    if lang == "typescript":
        if st == "fragment":
            return f"Kailangan nito ang code mula sa naunang example sa section na ito. Ilagay sa iisang {c('app.ts')}, tapos {c('npx tsc app.ts')} at {c('node app.js')}."
        if "// Error" in code or "// ❌" in code:
            return f"I-save bilang {c(f)} at i-compile: {c('npx tsc ' + f + ' --strict')}. Sadyang may type error ang code na ito — ito ang lalabas na mensahe ng compiler (hindi na kailangang patakbuhin)."
        return f"I-save bilang {c(f)}, i-compile: {c('npx tsc ' + f + ' --strict')} → gagawa ng {c(f[:-3] + '.js')}, tapos {c('node ' + f[:-3] + '.js')}. (O isang hakbang lang: {c('npx tsx ' + f)}.)"

    if lang == "csharp":
        proj = f"Gumawa ng console project: {c('dotnet new console -o MyApp')}, palitan ang laman ng {c('MyApp/Program.cs')} ng code na ito, tapos {c('cd MyApp')} at {c('dotnet run')}"
        if st == "definitions":
            return f"Class/method definition ito. Ilagay sa {c('Program.cs')} (sa ilalim ng mga statement) o sa sariling file gaya ng {c('Student.cs')} sa parehong project, tapos gamitin mula sa main code. Patakbuhin: {c('dotnet run')}."
        if st == "fragment":
            return f"Bahagi ito ng mas malaking program. Idagdag ito sa {c('Program.cs')} ng project mo kasama ang ibang code ng section na ito, tapos {c('dotnet run')}."
        return proj + ". (O i-click ang ▶ Run sa Visual Studio / VS Code / Rider.)"

    if lang == "java":
        if st == "server_gui":
            return f"I-save bilang {c(f)}, tapos {c('java ' + f)}. May lalabas na window."
        if st == "definitions":
            if re.search(r"^package ", code, re.M):
                return f"Bahagi ito ng Maven/Gradle project (tingnan ang path sa comment sa itaas). Patakbuhin ang lahat ng tests gamit ang {c('mvn test')}, o i-click ang Run sa IntelliJ/NetBeans."
            return (f"Class/method definition ito. Kung may {c('public class X')}, i-save bilang {c('X.java')}; kung method lang, ilagay sa loob ng class mo "
                    f"(hal. sa {c('Main')}, sa labas ng {c('main()')}), tapos tawagin mula sa {c('main()')}. Patakbuhin: {c('java Main.java')}.")
        if info.get("wrapped"):
            return (f"Mga statement ito: ilagay sa loob ng {c('public static void main(String[] args) { ... }')} ng {c('Main.java')} "
                    f"(kasama ang {c('import java.util.*;')} sa itaas kung kailangan), tapos {c('java Main.java')}.")
        if st == "fragment":
            return f"Kailangan nito ng ibang class mula sa guide (hal. {c('Student')}). I-save ang lahat ng {c('.java')} files sa iisang folder, tapos {c('javac *.java')} at {c('java Main')}."
        return f"I-save bilang {c(f)}, tapos sa terminal: {c('java ' + f)} (Java 11+ — compile at run nang sabay). O kaya: {c('javac ' + f)} tapos {c('java ' + f[:-5])}."

    if lang == "sql":
        where = f"sa <b>DB Browser for SQLite</b> (tab na Execute SQL), sa {c('sqlite3 school.db')}, o sa <b>phpMyAdmin</b> → SQL tab"
        if st == "mysql":
            return f"Para sa <b>MySQL/MariaDB</b> ito: patakbuhin sa phpMyAdmin → SQL tab, o sa {c('mysql -u root -p school')}. (Hindi ito gagana sa SQLite.)"
        if st == "ok" and info.get("db") == "seed":
            return f"Patakbuhin {where}, gamit ang <b>sample database</b> (nasa Simula → Sample database)."
        if st == "ok":
            return f"Patakbuhin {where} sa bagong (empty) database."
        return f"Patakbuhin {where}."

    if lang == "html":
        if "<?" in code or "{{" in code or "{%" in code:
            return "Template ito na ginagamit ng server (PHP/Flask/Laravel) — hindi ito direktang binubuksan sa browser."
        return f"I-save bilang {c(fname(lang, code, info) if info.get('file') else 'index.html')} at i-double-click para buksan sa browser. (O sa VS Code: right-click → Open with Live Server.)"

    if lang == "css":
        f2 = info.get("file") or "style.css"
        return f"Ilagay sa {c(f2)} at i-link sa HTML (sa {c('<head>')}): {c('<link rel=\"stylesheet\" href=\"' + f2.replace('.scss', '.css') + '\">')}. I-save at i-refresh ang browser (F5)."

    if lang == "mermaid":
        return (f"<b>Mermaid</b> ito — diagram mula sa text. Offline: sa <b>draw.io desktop</b> → Arrange → Insert → Advanced → Mermaid, i-paste ito; "
                f"o sa VS Code gamit ang extension na <i>Markdown Preview Mermaid Support</i> (ilagay sa loob ng {c('```mermaid')} sa isang {c('.md')} file). Gumagana rin ito sa GitHub README.")
    if lang == "plantuml":
        return (f"<b>PlantUML</b> ito. Offline: VS Code + extension na <i>PlantUML</i> (kailangan ng Java), i-save bilang {c('diagram.puml')} at pindutin ang Alt+D para sa preview. "
                f"Puwede ring i-export bilang PNG/SVG.")

    if lang == "bash":
        if code.startswith("#!"):
            return f"I-save bilang {c('script.sh')}, gawing executable: {c('chmod +x script.sh')}, tapos patakbuhin: {c('./script.sh')} (kasama ang arguments kung kailangan)."
        if page == "git":
            return "I-type sa terminal (Git Bash sa Windows) habang nasa loob ng project folder. Ang kasunod ng " + c("#") + " ay paliwanag lang — hindi kailangang i-type."
        if page in ("linux",):
            return "I-type ang bawat linya sa terminal (Linux, WSL, o virtual machine). Ang kasunod ng " + c("#") + " ay paliwanag lang. Ang output ay depende sa computer mo."
        return "I-type sa terminal (Command Prompt/PowerShell sa Windows, Terminal sa Linux/Mac). Ang kasunod ng " + c("#") + " ay paliwanag lang — hindi kailangang i-type."

    if lang in ("text", "xml"):
        first = code.strip().split("\n", 1)[0]
        hints = [
            (r"^# Dependencies", "I-save bilang " + c(".gitignore") + " sa root ng project (kasama ng " + c(".git/") + " folder)."),
            (r"^# idagdag sa CMakeLists", "Idagdag ang mga linyang ito sa dulo ng " + c("CMakeLists.txt") + " ng project."),
            (r"^# ┌ min", "Patakbuhin ang " + c("crontab -e") + ", idagdag ang linya (walang " + c("#") + " sa unahan) sa dulo ng file, i-save at isara."),
            (r"^PermitRootLogin", "I-edit ang " + c("/etc/ssh/sshd_config") + " (hal. " + c("sudo nano /etc/ssh/sshd_config") + "), hanapin/palitan ang mga linyang ito, i-save, tapos " + c("sudo systemctl restart ssh") + "."),
            (r"^\w[\w-]*/$", "Folder structure ito: gumawa ng ganitong mga folder at file sa project mo (sa File Explorer, VS Code, o " + c("mkdir") + "/" + c("touch") + ")."),
            (r"^max = unang item", "<b>Pseudocode</b> ito — hindi pinapatakbo. Isinusulat ito sa papel o comment para planuhin ang steps bago mag-code."),
            (r"^// MongoDB", "Halimbawang document sa MongoDB (para lang ipakita ang istruktura)."),
        ]
        for rx, msg in hints:
            if re.search(rx, first):
                return msg
        f2 = info.get("file")
        if f2:
            return f"Config/file ito: i-save bilang {c(f2)} (tingnan ang path sa unang linya)."
        if re.search(r"^\s*(FROM|services:|\[Unit\]|server \{|cmake_minimum|name: |CC=|<dependencies>|\{\s*\"autoload)", code, re.M):
            g = {"FROM": "Dockerfile", "services:": "docker-compose.yml", "<dependencies>": "pom.xml", "CC=": "Makefile", "\"autoload": "composer.json", "name: ": ".github/workflows/test.yml"}
            for k2, v2 in g.items():
                if k2 in code:
                    return f"I-save bilang {c(v2)} sa root ng project."
            return "Config file ito: i-save sa path na nakasulat sa comment sa itaas."
        return None
    return None

def output_html(lang, code, info):
    from i18n import L
    st = info.get("status")
    parts = []
    if lang == "sql" and st == "ok" and info.get("tables"):
        for q, t in info["tables"]:
            parts.append(f'<div class="out-label">{L("Resulta ng", "Result of")} <code>{html.escape(q.strip()[:60])}</code></div><pre class="out">{html.escape(t)}</pre>')
        if len(parts) > 2:
            return f'<details class="outd"><summary>{L("Resulta ng", "Results of")} {len(parts)} {L("query", "queries")} <span class="muted">{L("— i-click para buksan", "— click to open")}</span></summary>' + "".join(parts) + "</details>"
        return "".join(parts)
    if st != "ok":
        return ""
    used = [u for u in info.get("used", []) if u in SAMPLES]
    for u in used:
        parts.append(f'<div class="out-label">{L("Laman ng sample na", "Contents of the sample file")} <code>{u}</code>{L(" na binabasa nito", " that it reads")}:</div><pre class="out">{html.escape(SAMPLES[u].rstrip())}</pre>')
    label = L("Output", "Output")
    if info.get("stdin"):
        label = L('Takbo sa terminal <span class="muted">(ang <b class="typed">naka-highlight</b> ay ang tinype ng user)</span>', 'Terminal session <span class="muted">(<b class="typed">highlighted</b> text is what the user typed)</span>')
    elif info.get("mode") == "repl":
        label = L("Ganito ang lalabas sa Python REPL", "What the Python REPL shows")
    out = info.get("output", "")
    if out.strip():
        n = out.rstrip("\n").count("\n") + 1
        pre = f'<pre class="out">{transcript(out, info.get("stdin"))}</pre>'
        if n > 14:
            parts.append(f'<details class="outd" data-long="1"><summary>{label} <span class="muted">· {n} {L("linya — i-click para buksan", "lines — click to open")}</span></summary>{pre}</details>')
        else:
            parts.append(f'<details class="outd" open><summary>{label}</summary>{pre}</details>')
    if info.get("created"):
        parts.append('<div class="out-label">' + L("Gumawa rin ito ng file: ", "It also created: ") + ", ".join(c(x) for x in info["created"]) + "</div>")
    if info.get("nondet"):
        parts.append('<div class="muted small">' + L("Maaaring iba nang kaunti ang output mo (gumagamit ng random, oras/petsa, o threads).", "Your output may differ slightly (it uses randomness, the date/time, or threads).") + '</div>')
    return "".join(parts)

def preview_html(lang, code):
    if lang != "html" or "<?" in code or "{{" in code or "{%" in code:
        return ""
    doc = code if re.search(r"<html|<!DOCTYPE", code, re.I) else (
        '<!DOCTYPE html><html><head><meta charset="utf-8"><style>body{font-family:system-ui,sans-serif;margin:12px}</style></head><body>' + code + "</body></html>")
    from i18n import L
    safe = ('<script>(function(){try{localStorage.getItem("x")}catch(e){var m={},s={getItem:function(k){return k in m?m[k]:null},'
            'setItem:function(k,v){m[k]=String(v)},removeItem:function(k){delete m[k]},clear:function(){m={}},'
            'key:function(i){return Object.keys(m)[i]||null},get length(){return Object.keys(m).length}};'
            'try{Object.defineProperty(window,"localStorage",{value:s});Object.defineProperty(window,"sessionStorage",{value:s})}catch(e2){}}})();</script>')
    doc = re.sub(r"<head>", "<head>" + safe, doc, count=1, flags=re.I) if re.search(r"<head>", doc, re.I) else safe + doc
    return ('<div class="out-label">' + L("Live preview (ganito ang itsura sa browser — puwede mong i-click at i-type):", "Live preview (how it looks in a browser — you can click and type in it):") + '</div>'
            '<div class="browser"><div class="bbar"><i></i><i></i><i></i><span>index.html</span></div>'
            f'<iframe class="preview" title="{L("Live preview", "Live preview")}" sandbox="allow-scripts allow-forms allow-modals" srcdoc="{html.escape(doc, quote=True)}" loading="lazy"></iframe></div>')

def add_runboxes(body_html, page):
    def repl(m):
        lang, raw = m.group(1), m.group(2)
        code = html.unescape(raw)
        _en = __import__("i18n").LANG == "en"
        _r = (RUNS.get(key("en:" + lang, en_code(code))) or RUNS.get(key(lang, en_code(code)))) if _en else None
        info = dict(_r or RUNS.get(key(lang, code), {"status": "static", "file": None}))
        before = body_html[max(0, m.start() - 160):m.start()]
        lab = re.search(r"<p><strong>([\w./-]+\.\w+)</strong>(?:\s*\([^)]*\))?</p>\s*$", before)
        if lab and not info.get("file"):
            info["file"] = lab.group(1)
        tip = how_to(lang, code, info, page)
        extra = output_html(lang, code, info) + preview_html(lang, en_code(code) if __import__("i18n").LANG == "en" else code)
        if __import__("i18n").LANG == "en":
            extra = extra.replace("(walang row)", "(no rows)").replace("... (may iba pang rows)", "... (more rows)")
        names = {"python": "Python", "javascript": "JavaScript", "php": "PHP", "c": "C", "cpp": "C++", "java": "Java", "csharp": "C#", "typescript": "TypeScript", "mermaid": "Mermaid", "plantuml": "PlantUML", "html": "HTML", "css": "CSS", "bash": "Terminal", "sql": "SQL", "text": "", "xml": "XML"}
        label = names.get(lang, lang.upper())
        f = info.get("file") or ""
        if not f and lang not in ("bash", "text", "sql") and tip:
            f = fname(lang, code, info)
        head = (f'<div class="cc-head"><span class="cc-lang l-{lang}">{label}</span>'
                + (f'<span class="cc-file">{html.escape(f)}</span>' if f else "") + '<span class="cc-sp"></span></div>') if label else ""
        box = ('<div class="runbox">' + (f'<div class="how"><span class="tag">▶ {__import__("i18n").L("Paano i-run", "How to run")}</span> {tip}</div>' if tip else "") + extra + "</div>") if (tip or extra) else ""
        pre = m.group(0)
        if __import__("i18n").LANG == "en":
            pre = f'<pre><code class="language-{lang}">' + html.escape(en_code(code), quote=False) + '</code></pre>'
        return f'<div class="codecard{" plain" if not label else ""}">' + head + pre + box + "</div>"
    return PAT.sub(repl, body_html)

CSS = """
.runbox{border:1px solid var(--line);border-top:0;border-radius:0 0 10px 10px;margin:-14px 0 16px;padding:12px 14px 10px;background:var(--bg);font-size:14.5px}
.runbox .how{line-height:1.6}.runbox .tag{display:inline-block;font-size:12px;font-weight:700;color:#fff;background:var(--easy);border-radius:6px;padding:1px 8px;margin-right:4px}
.runbox code{background:var(--accent-soft);padding:1px 5px;border-radius:4px;font-size:.92em;overflow-wrap:anywhere}
.out-label{margin:10px 0 4px;font-weight:600;font-size:13.5px}
pre.out{background:#0b0d10;color:#d7f7d7;margin:0 0 6px;padding:10px 14px;border-radius:8px;font-size:13.5px;white-space:pre;overflow:auto}
pre.out .typed{color:#ffd866;font-weight:700}.out-label .typed{background:#0b0d10;color:#ffd866;padding:0 4px;border-radius:4px}
.muted{color:var(--muted);font-weight:400}.small{font-size:13px}
iframe.preview{width:100%;height:240px;border:1px solid var(--line);border-radius:8px;background:#fff}
"""
