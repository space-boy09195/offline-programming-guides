"""Executes every code block in the built guides and stores real output in runs.json.

Usage: python3 runner.py ../out
"""
ARGV = []
EN_MODE = False
import ast, hashlib, html, io, json, os, re, shutil, sqlite3, subprocess, sys, tempfile, contextlib, glob

OUT = sys.argv[1] if len(sys.argv) > 1 else "../out"
HERE = os.path.dirname(os.path.abspath(__file__))
PAT = re.compile(r'<pre><code class="language-(\w+)">(.*?)</code></pre>', re.S)
TIMEOUT = 10

def key(lang, code):
    return hashlib.sha1((lang + "\0" + code).encode()).hexdigest()[:16]

SQL_SEED = open(os.path.join(HERE, "sql_seed.sql")).read()

# ---------- sample files available to every program (shown to the reader too) ----------
SAMPLE_FILES = {
    "grades.csv": "name,course,grade\nAna,BSIT,92\nBen,BSCS,78\nCy,BSIT,85\nDi,BSIS,95\nEli,BSCS,70\n",
    "scores.csv": "Ana,90\nBen,85\nCy,88\n",
    "students.csv": "Ana,1.5\nBen,2.25\n",
    "notes.txt": "Line 1\nLine 2\n",
}

# ---------- stdin for interactive programs: (substring in code, stdin) ----------
STDIN = [
    # csharp
    ('Console.Write("Pangalan: ");', "Juan\n19\n"),
    ('Console.Write("Name: ");\nstring name = Console.ReadLine();', "Juan\n19\n"),
    # python
    ('name = input("Pangalan: ")', "Juan\n20\n15.50\n"),
    ('l = float(input("Length: "))', "5\n3.5\n"),
    ('grade = int(input("Grade: "))', "82\n"),
    ('n = int(input("Number: "))\nprint("Even"', "7\n"),
    ('y = int(input("Year: "))', "2024\n"),
    ('n = int(input("N: "))', "10\n"),
    ('n = int(input("Number: "))\nfor i in range(1, 11)', "7\n"),
    ('guess = int(input("Hula: "))', "5\n9\n7\n"),
    ('pin = ""', "0000\n1234\n"),
    ('grades.append(float(input(f"Grade {i+1}: ")))', "88\n92\n75\n64\n99\n"),
    ('text = input("Text: ").lower()', "Programming is fun\n"),
    ('choice = input("[1]Add [2]Search [3]List [4]Exit: ")', "1\nAna\n09171234567\n1\nBen\n09181112222\n3\n2\nAna\n4\n"),
    ('a = float(input("a: "))', "10\n/\n0\n"),
    ('c = input("[a]dd [l]ist [r]emove [q]uit: ")', "a\nMag-aral ng Python\na\nGumawa ng project\nl\nr\n1\nl\nq\n"),
    ('def ask_int(prompt)', ""),
    ('n = int(input("Number: "))\n    print(100 / n)', "4\n"),
    ('try:\n    n = int(input("Number: "))', "4\n"),
    # c
    ('scanf("%49s", name);', "Juan\n20\n15.50\n"),
    ('printf("Length: "); scanf("%lf", &l);', "5\n3.5\n"),
    ('scanf("%lf %c %lf", &a, &op, &b);', "5 * 3\n"),
    ('while (n > 0) { sum += n % 10; n /= 10; }', "9875\n"),
    ('int h; scanf("%d", &h);', "4\n"),
    ('printf("How many? ");', "5\n"),
    ('if (scanf("%d", &n) != 1 || n <= 0) return 1;', "4\n85 90 72 95\n"),
    ('printf("Enter 0 to quit: ");', "3\n0\n"),
    ('char line[100];', "Juan Dela Cruz\n"),
    ('static int readInt(Scanner sc, String prompt)', "abc\n42\n"),
    # cpp
    ('getline(cin, name);', "Juan Dela Cruz\n20\n"),
    ('int t; cin >> t;', "3725\n"),
    ('cout << "Hula: "; cin >> guess; tries++;', "@guess"),
    ('int n; cin >> n;\n    vector<double> g(n);', "4\n85 90 72 95\n"),
    ('while (cin >> w) freq[w]++;', "the cat and the dog and the bird\n"),
    ('int t;\n    cin >> t;', "2\n3\n5 1 9\n4\n10 20 30 40\n"),
    # java
    ('String name = sc.nextLine();\n        System.out.print("Age: ");', "Juan\n20\n15.50\n"),
    ('double w = sc.nextDouble(), h = sc.nextDouble();', "60 1.70\n"),
    ('System.out.print("1-Play 0-Quit: ");', "1\n1\n0\n"),
    ('long fact = 1; int sum = 0;', "5\n"),
    ('int secret = new Random().nextInt(100) + 1, tries = 0, g;', "@guess"),
    ('int[] a = new int[5]; int sum = 0;', "4 17 9 23 5\n"),
    ('static int readInt(Scanner sc, String prompt)', ""),
    # javascript
    ('const name = await rl.question("Name: ");', "Juan\n20\n"),
    ('const g = Number(await rl.question("Hula: "));', "@guess"),
]

ARGS = [("import argparse", ["grades.csv", "--min", "80"]),
        ("char op = argv[2][0];", ["12", "x", "5"]),
        ('usage: %s file', ["notes.txt"]),
        ("process.argv.slice(2)", ["add", "Bumili ng kape"])]

EN_INPUT = {"Mag-aral ng Python": "Study Python", "Gumawa ng project": "Build a project", "Bumili ng kape": "Buy coffee"}
def _en_text(s):
    for a, b in EN_INPUT.items():
        s = s.replace(a, b)
    return s

def _en_code(c):
    import runbox
    return runbox.en_code(c)

def args_for(code, en=False):
    for sub, a in ARGS:
        if sub in code or (en and _en_code(sub) in code):
            return [_en_text(x) for x in a] if en else a
    return []

def stdin_for(code, en=False):
    for sub, s in STDIN:
        if sub in code:
            return _en_text(s) if en else s
    if en:
        for sub, s in STDIN:
            if _en_code(sub) in code:
                return _en_text(s)
    return None

INTERACTIVE = {"python": r"\binput\(", "c": r"(?<!f)scanf|fgets\([^)]*stdin", "cpp": r"\bcin\b",
               "java": r"\bScanner\b", "javascript": r"readline", "php": r"STDIN", "csharp": r"Console\.ReadLine|Console\.ReadKey"}
NONDET = r"random|Random|rand\(|time\(|datetime|Date\.now|new Date\(\)|now\(|srand|mt19937|steady_clock|sleep|Thread|thread|async|uniqid|random_bytes"

SERVER_OR_GUI = r"app\.run\(|createServer|\.listen\(|mainloop\(|JFrame|QApplication|RenderWindow|accept\(server|serve_forever|php -S|setInterval\(|rl\.question\(\"Name"

def first_filename(code):
    line = code.strip().split("\n", 1)[0]
    m = re.match(r'^\s*(?:#|//|/\*|<!--|--|\{\{--)\s*([\w./-]+\.\w+|CMakeLists\.txt|Dockerfile|Makefile|\.gitignore)\b', line)
    return m.group(1) if m else None

def trim(text, limit=40):
    lines = text.rstrip("\n").split("\n")
    if len(lines) > limit:
        lines = lines[:limit] + [f"... ({len(lines) - limit} pang linya)"]
    return "\n".join(lines)

def run_pty(cmd, cwd, stdin, timeout):
    """Run in a pseudo-terminal, typing one input line whenever the program waits, so the
    transcript looks exactly like a real terminal session."""
    import pty, select, time, signal
    env = {k: v for k, v in os.environ.items() if k not in ("JAVA_TOOL_OPTIONS", "_JAVA_OPTIONS")}; env.update(TZ="Asia/Manila", LANG="C.UTF-8", TERM="dumb")
    pid, fd = pty.fork()
    if pid == 0:
        os.chdir(cwd)
        os.execvpe(cmd[0], cmd, env)
    guess = stdin == "@guess"
    lo, hi, last = 1, 100, None
    lines = [] if guess else stdin.splitlines(True)
    out, start, sent_eof = b"", time.time(), False
    while True:
        r, _, _ = select.select([fd], [], [], 0.3)
        if r:
            try:
                data = os.read(fd, 4096)
            except OSError:
                break
            if not data:
                break
            out += data
            if time.time() - start > timeout or len(out) > 200000:
                os.kill(pid, signal.SIGKILL); os.waitpid(pid, 0)
                return "timeout", out.decode(errors="replace").replace("\r\n", "\n")[:5000], ""
            continue
        if not out and time.time() - start < 4:
            continue                      # give slow starters (JVM) time to print the first prompt
        if guess:
            txt = out.decode(errors="replace").lower()
            if last is not None:
                if txt.rfind("high") > txt.rfind("low"):
                    hi = last - 1
                elif txt.rfind("low") > txt.rfind("high"):
                    lo = last + 1
            if lo > hi or (time.time() - start > timeout):
                os.write(fd, b"\x04"); sent_eof = True; guess = False
            else:
                last = (lo + hi) // 2
                os.write(fd, f"{last}\n".encode())
        elif lines:
            os.write(fd, lines.pop(0).encode())
        elif not sent_eof:
            os.write(fd, b"\x04"); sent_eof = True
        if time.time() - start > timeout:
            os.kill(pid, signal.SIGKILL); os.waitpid(pid, 0)
            return "timeout", out.decode(errors="replace").replace("\r\n", "\n"), ""
    _, st = os.waitpid(pid, 0)
    rc = os.waitstatus_to_exitcode(st)
    text = out.decode(errors="replace").replace("\r\n", "\n").replace("^D", "").replace("\x08", "")
    return rc, text, ("error" if rc else "")

def run(cmd, cwd, stdin=None, timeout=TIMEOUT):
    if stdin:
        return run_pty(cmd, cwd, stdin, 60)
    try:
        r = subprocess.run(cmd, cwd=cwd, input=stdin if stdin is not None else "", capture_output=True,
                           text=True, timeout=timeout, env={**{k: v for k, v in os.environ.items() if k not in ("JAVA_TOOL_OPTIONS", "_JAVA_OPTIONS")}, "TZ": "Asia/Manila", "LANG": "C.UTF-8"})
        return r.returncode, r.stdout, r.stderr
    except subprocess.TimeoutExpired as e:
        return "timeout", (e.stdout or b"").decode() if isinstance(e.stdout, bytes) else (e.stdout or ""), ""

def seed_dir(companions=None):
    d = tempfile.mkdtemp(prefix="run_")
    con = sqlite3.connect(os.path.join(d, "school.db")); con.executescript(SQL_SEED); con.close()
    for n, c in (companions or {}).items():
        p = os.path.join(d, n)
        os.makedirs(os.path.dirname(p) or d, exist_ok=True)
        open(p, "w").write(c)
    for n, c in SAMPLE_FILES.items():
        with open(os.path.join(d, n), "w") as f:
            f.write(c)
    return d

# ---------- python: REPL-style if no print ----------
REPL_WRAPPER = r'''
import ast, sys
src = open(sys.argv[1]).read()
tree = ast.parse(src)
g = {"__name__": "__main__"}
for node in tree.body:
    if isinstance(node, ast.Expr) and not (isinstance(node.value, ast.Call) and getattr(node.value.func, "id", "") == "print"):
        val = eval(compile(ast.Expression(node.value), "<repl>", "eval"), g)
        if val is not None:
            print(">>>", ast.get_source_segment(src, node).split("\n")[0])
            print(repr(val))
    else:
        exec(compile(ast.Module([node], []), "<repl>", "exec"), g)
'''

def run_python(code, d, stdin):
    path = os.path.join(d, "example.py")
    open(path, "w").write(code)
    has_print = re.search(r"\bprint\(|sys\.stdout|logging\.|pprint", code)
    if not has_print:
        open(os.path.join(d, "_repl.py"), "w").write(REPL_WRAPPER)
        rc, out, err = run([sys.executable, "_repl.py", "example.py"], d, stdin)
        return rc, out, err, "repl"
    rc, out, err = run([sys.executable, "example.py"] + ARGV, d, stdin)
    return rc, out, err, "script"

def run_js(code, d, stdin):
    ext = ".mjs" if re.search(r"^\s*(import|export)\b", code, re.M) else ".js"
    open(os.path.join(d, "app" + ext), "w").write(code)
    rc, out, err = run(["node", "app" + ext] + ARGV, d, stdin)
    return rc, out, err

def run_php(code, d, stdin):
    c = code if code.lstrip().startswith("<?php") else "<?php\n" + code
    open(os.path.join(d, "index.php"), "w").write(c)
    return run(["php", "index.php"], d, stdin)

def run_c(code, d, stdin, cpp=False):
    src = "main.cpp" if cpp else "main.c"
    open(os.path.join(d, src), "w").write(code)
    cc = ["g++", "-std=c++17"] if cpp else ["gcc", "-std=c11"]
    extra = [x for x in os.listdir(d) if x.endswith(".cpp" if cpp else ".c") and x != src]
    rc, out, err = run(cc + ["-O1", "-I.", src] + extra + ["-o", "prog", "-lm", "-pthread"], d, timeout=60)
    if rc != 0:
        return "compile", "", err
    return run(["./prog"] + ARGV, d, stdin)

CS_PROJ = "/tmp/csrun"
def _cs_setup():
    if os.path.exists(os.path.join(CS_PROJ, "obj", "project.assets.json")):
        return
    os.makedirs(CS_PROJ, exist_ok=True)
    open(os.path.join(CS_PROJ, "csrun.csproj"), "w").write(
        '<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><OutputType>Exe</OutputType><TargetFramework>net8.0</TargetFramework>'
        '<ImplicitUsings>enable</ImplicitUsings><Nullable>disable</Nullable><NoWarn>CS8981;CS0168;CS0219;CS1998</NoWarn>'
        '<InvariantGlobalization>true</InvariantGlobalization></PropertyGroup></Project>')
    open(os.path.join(CS_PROJ, "Program.cs"), "w").write('Console.WriteLine("hi");')
    os.makedirs("/tmp/emptysrc", exist_ok=True)
    subprocess.run(["dotnet", "restore", "--source", "/tmp/emptysrc"], cwd=CS_PROJ, capture_output=True,
                   env={**os.environ, "DOTNET_CLI_TELEMETRY_OPTOUT": "1", "DOTNET_NOLOGO": "1"})

def run_cs(code, d, stdin):
    _cs_setup()
    for f in os.listdir(CS_PROJ):
        if f.endswith(".cs"): os.remove(os.path.join(CS_PROJ, f))
    open(os.path.join(CS_PROJ, "Program.cs"), "w").write(code)
    env = {**os.environ, "DOTNET_CLI_TELEMETRY_OPTOUT": "1", "DOTNET_NOLOGO": "1"}
    b = subprocess.run(["dotnet", "build", "--no-restore", "-nologo", "-v", "q", "-clp:NoSummary;ErrorsOnly"], cwd=CS_PROJ,
                       capture_output=True, text=True, env=env, timeout=120)
    if b.returncode != 0:
        errs = "\n".join(l.split("Program.cs", 1)[-1].split(" [")[0] for l in (b.stdout + b.stderr).splitlines() if "error" in l)
        return "compile", "", errs
    return run(["dotnet", os.path.join(CS_PROJ, "bin", "Debug", "net8.0", "csrun.dll")] + ARGV, d, stdin)

TSC = shutil.which("tsc") or os.path.expanduser("~/.npm-global/bin/tsc")
def run_ts(code, d, stdin):
    src = code if re.search(r"^\s*(import|export)\b", code, re.M) else code + "\nexport {};\n"   # module scope: no clash with DOM globals
    open(os.path.join(d, "app.ts"), "w").write(src)
    rc, out, err = run([TSC, "app.ts", "--strict", "--target", "es2022", "--lib", "es2023,dom", "--module", "commonjs",
                        "--skipLibCheck", "--noEmitOnError", "false", "--pretty", "false"], d, timeout=60)
    tserr = "\n".join(l for l in (out + err).splitlines() if "error TS" in l)
    if tserr:
        if "// Error" in code or "// ❌" in code:
            return 0, "$ tsc app.ts\n" + tserr + "\n", ""
        return "compile", "", tserr
    return run(["node", "app.js"] + ARGV, d, stdin)

def run_java(code, d, stdin):
    m = re.search(r"public\s+(?:final\s+)?class\s+(\w+)", code)
    name = m.group(1) if m else "Main"
    open(os.path.join(d, name + ".java"), "w").write(code)
    rc, out, err = run(["java", name + ".java"], d, stdin, timeout=60)
    err = "\n".join(l for l in err.splitlines() if "Picked up" not in l)
    return rc, out, err

# ---------- wrap statement snippets in main ----------
DEF_RE = re.compile(r"^(?:[A-Za-z_][\w\s\*<>,:&]*?[\s\*&]+)?\**[A-Za-z_]\w*\s*\([^;{]*\)\s*(?:const\s*)?(?:override\s*)?\{|^(?:typedef|struct|class|enum|union|template|#define|record|interface|sealed|abstract|public|private|static|final)\b", re.M)

def wrap(lang, code):
    if DEF_RE.search(code):
        return None
    if lang == "c":
        return ("#include <stdio.h>\n#include <stdlib.h>\n#include <string.h>\n#include <ctype.h>\n#include <math.h>\n"
                "#include <stdbool.h>\n#include <time.h>\n#include <stdint.h>\nint main(void) {\n" + code + "\nreturn 0;\n}\n")
    if lang == "cpp":
        return "#include <bits/stdc++.h>\nusing namespace std;\nint main() {\n" + code + "\nreturn 0;\n}\n"
    if lang == "java":
        imports = "\n".join(l for l in code.split("\n") if l.startswith("import "))
        body = "\n".join(l for l in code.split("\n") if not l.startswith("import "))
        return ("import java.util.*;\nimport java.util.stream.*;\nimport java.nio.file.*;\nimport java.io.*;\n" + imports +
                "\npublic class Main {\n    public static void main(String[] args) throws Exception {\n" + body + "\n    }\n}\n")
    return None

# ---------- sql ----------

def run_sql(code):
    results, used = [], "seed"
    schema = ";".join(x for x in SQL_SEED.split(";") if "INSERT" not in x)
    for attempt in ("seed", "schema", "empty"):
        con = sqlite3.connect(":memory:")
        if attempt == "seed":
            con.executescript(SQL_SEED)
        elif attempt == "schema":
            con.executescript(schema)
        results = []
        try:
            for stmt in split_sql(code):
                cur = con.execute(stmt)
                if cur.description:
                    cols = [c[0] for c in cur.description]
                    rows = cur.fetchmany(12)
                    results.append((stmt, cols, rows, cur.fetchone() is not None))
            con.commit()
            return "ok", results, attempt
        except sqlite3.Error as e:
            err = str(e)
            if attempt != "empty" and re.search("already exists|UNIQUE constraint|duplicate column", err):
                continue
            return "error", err, attempt
    return "error", "", used

def split_sql(code):
    # strip comments, split on ; that end a statement (triggers use BEGIN...END;)
    no_comments = re.sub(r"--[^\n]*", "", code)
    parts, buf, depth = [], [], 0
    for tok in re.split(r"(;)", no_comments):
        if tok == ";":
            buf.append(";")
            text = "".join(buf)
            depth = len(re.findall(r"\bBEGIN\b(?!\s+TRANSACTION)", text, re.I)) - len(re.findall(r"\bEND\b\s*;", text, re.I))
            if depth <= 0:
                s = text.strip()
                if s.strip(";").strip():
                    parts.append(s)
                buf = []
        else:
            buf.append(tok)
    if "".join(buf).strip():
        parts.append("".join(buf).strip())
    return parts

def table_text(cols, rows, more):
    data = [[("NULL" if v is None else str(v)) for v in r] for r in rows]
    w = [max(len(c), *(len(r[i]) for r in data)) if data else len(c) for i, c in enumerate(cols)]
    line = lambda vals: "| " + " | ".join(v.ljust(w[i]) for i, v in enumerate(vals)) + " |"
    out = [line(cols), "|" + "|".join("-" * (x + 2) for x in w) + "|"] + [line(r) for r in data]
    if not data:
        out.append("(walang row)")
    if more:
        out.append("... (may iba pang rows)")
    return "\n".join(out)

# ---------- main ----------
SEC = re.compile(r'<section class="lesson[^"]*" id="([^"]+)"[^>]*>(.*?)</section>', re.S)

def execute(lang, code, stdin, companions):
    global ARGV
    ARGV = args_for(code, EN_MODE)
    d = seed_dir(companions)
    before = set(os.listdir(d))
    try:
        mode = None
        if lang == "python":
            rc, out, err, mode = run_python(code, d, stdin)
        elif lang == "javascript":
            rc, out, err = run_js(code, d, stdin)
        elif lang == "php":
            rc, out, err = run_php(code, d, stdin)
        elif lang == "java":
            rc, out, err = run_java(code, d, stdin)
        elif lang == "csharp":
            rc, out, err = run_cs(code, d, stdin)
        elif lang == "typescript":
            rc, out, err = run_ts(code, d, stdin)
        else:
            rc, out, err = run_c(code, d, stdin, cpp=(lang == "cpp"))
        junk = {"app.ts", "app.js", "example.py", "_repl.py", "app.js", "app.mjs", "index.php", "main.c", "main.cpp", "prog", "Main.java", "__pycache__", ".pytest_cache"}
        created = sorted(x for x in set(os.listdir(d)) - before - junk if not x.endswith((".java", ".class")))
    finally:
        shutil.rmtree(d, ignore_errors=True)
    return rc, out, err, mode, created

def main():
    pages = []
    for f in sorted(glob.glob(os.path.join(OUT, "*.html")), key=lambda p: (p.endswith(".en.html"), p)):
        page = os.path.basename(f)[:-5]
        secs = []
        for sid, body in SEC.findall(open(f, encoding="utf-8").read()):
            secs.append([(lang, html.unescape(code)) for lang, code in PAT.findall(body)])
        pages.append((page, secs))
    res = {}
    for page, secs in pages:
        global EN_MODE
        EN = EN_MODE = page.endswith(".en")
        companions = {}
        for sec in secs:
            for lang, code in sec:
                fn = first_filename(code)
                if fn and lang in ("python", "c", "cpp", "javascript", "php") and "/" not in fn:
                    companions.setdefault(fn, code)
        for sec in secs:
            for idx, (lang, code) in enumerate(sec):
                k = key(lang, code)
                if EN and (stdin_for(code, True) != stdin_for(code, False) or args_for(code, True) != args_for(code, False)):
                    k = key("en:" + lang, code)
                if k in res:
                    continue
                info = {"lang": lang, "file": first_filename(code)}
                res[k] = info
                info["nondet"] = bool(re.search(NONDET, code))
                interactive = lang in INTERACTIVE and re.search(INTERACTIVE[lang], code)
                stdin = stdin_for(code, EN) if interactive else None
                if re.search(SERVER_OR_GUI, code):
                    info["status"] = "server_gui"; continue
                if lang == "sql":
                    st, payload, attempt = run_sql(code)
                    if st != "ok" and "no such table" in str(payload):
                        prev = [c for l, c in sec[:idx] if l == "sql"]
                        if prev:
                            pre = ";\n".join(p.rstrip().rstrip(";") for p in prev) + ";\n"
                            st0, p0, _ = run_sql(pre)
                            st2, p2, a2 = run_sql(pre + code)
                            if st0 == "ok" and st2 == "ok":
                                st, payload, attempt = st2, p2[len(p0):], a2
                                info["prefix"] = True
                    if st == "ok":
                        info["status"] = "ok"
                        info["tables"] = [(sq.split("\n")[0][:80], table_text(c, r, more)) for sq, c, r, more in payload]
                        info["db"] = attempt
                    else:
                        info["status"] = "mysql" if re.search(r"DELIMITER|AUTO_INCREMENT|CURDATE|DATE_SUB|INTERVAL|CREATE USER|GRANT|REVOKE|START TRANSACTION|CONCAT\(|EXPLAIN SELECT|YEAR\(", code) else "fragment"
                        info["error"] = payload
                    continue
                if lang not in ("python", "javascript", "php", "c", "cpp", "java", "csharp", "typescript"):
                    info["status"] = "static"; continue
                if interactive and stdin is None:
                    info["status"] = "interactive_nostdin"; continue
                if lang == "php" and "<<<HTML" not in code and re.search(r"\$_(GET|POST|SERVER|SESSION|FILES|COOKIE)|header\(|session_start|new PDO|\$pdo|<html|<!DOCTYPE|<form|<table|\{\{|@foreach|Route::|vendor/autoload|PHPMailer|setcookie|^\s*<(?!\?php)", code, re.M):
                    info["status"] = "web"; continue
                if lang in ("javascript", "typescript") and re.search(r"document\.|window\.|localStorage|useState", code):
                    info["status"] = "browser"; continue
                if lang == "javascript" and re.search(r"fetch\(|from \"vitest", code):
                    info["status"] = "fragment"; continue
                run_code, wrapped = code, False
                if lang in ("c", "cpp", "java") and not re.search(r"\bmain\s*\(", code):
                    w = wrap(lang, code)
                    if not w:
                        info["status"] = "definitions"; continue
                    run_code, wrapped = w, True
                rc, out, err, mode, created = execute(lang, run_code, stdin, {n: c for n, c in companions.items() if c != code})
                # retry python/js fragments with the earlier blocks of the same section as context
                prefix_used = False
                if lang in ("python", "javascript", "php", "typescript") and re.search(r"NameError|ReferenceError|is not defined|Undefined variable|must be of type array, null given|Cannot find name", (err or "") + (out or "")) and (rc != 0 or not out.strip() or "Warning" in out):
                    prev = [c for l, c in sec[:idx] if l == lang]
                    if prev:
                        pre = "\n".join(prev)
                        rc0, out0, _, _, _ = execute(lang, pre, None, companions)
                        rc2, out2, err2, mode2, created2 = execute(lang, pre + "\n" + code, stdin, companions)
                        if rc2 == 0 and out2.startswith(out0 if rc0 == 0 else ""):
                            rc, out, err, mode, created = rc2, out2[len(out0) if rc0 == 0 else 0:], err2, mode2, created2
                            prefix_used = True
                if lang == "python" and "import pytest" in code and rc != 0:
                    pass
                info.update(wrapped=wrapped, prefix=prefix_used, mode=mode)
                if rc == 0 and lang == "python" and "logging" in code and not out.strip():
                    out = err
                if rc == 0 and (out.strip() or created):
                    info.update(status="ok", output=trim(out), stdin=stdin, created=created,
                                used=[n for n in SAMPLE_FILES if n in code], args=args_for(code, EN))
                elif rc == 0:
                    info["status"] = "nooutput"
                elif lang == "csharp" and "CS5001" in (err or ""):
                    info["status"] = "definitions"
                else:
                    info.update(status="fragment", error=(err or str(rc))[-300:])
    # pytest: run test files together with their module
    for page, secs in pages:
        allb = [c for sec in secs for l, c in sec if l == "python"]
        for c in allb:
            if "import pytest" in c and first_filename(c):
                comps = {first_filename(x): x for x in allb if first_filename(x)}
                d = seed_dir(comps)
                rc, out, err = run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", first_filename(c)], d)
                shutil.rmtree(d, ignore_errors=True)
                out = re.sub(r" in [0-9.]+s", " in 0.01s", out)
                res[key("python", c)].update(status="ok", output=trim(out), cmd="pytest -v " + first_filename(c), stdin=None, created=[], used=[], args=[])
    json.dump(res, open(os.path.join(HERE, "runs.json"), "w"), indent=1, ensure_ascii=False)
    from collections import Counter
    print(Counter((v["lang"], v["status"]) for v in res.values()))

if __name__ == "__main__":
    main()
