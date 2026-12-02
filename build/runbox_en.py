"""English run instructions (mirrors runbox.how_to)."""
import re
from runbox import c, fname

def how_to_en(lang, code, info, page):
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
            return f"Save both files in the same folder, then in a terminal: {c(info['cmd'])} (needs {c('pip install pytest')})."
        if st == "server_gui":
            if "Flask" in code:
                return f"Install Flask first ({c('pip install flask')}), save as {c(f)}, then {c('python3 ' + f)}. Open {c('http://127.0.0.1:5000')} in a browser. It keeps running until you press Ctrl+C."
            return f"Save as {c(f)}, then {c('python3 ' + f)}. A window will appear; it runs until you close it."
        if info.get("mode") == "repl" and st == "ok":
            return (f"Easiest to try in the <b>Python REPL</b>: type {c('python3')} (Windows: {c('python')}) in a terminal, "
                    f"then type each line. Lines that produce a value show it right away. (In a saved file, wrap what you want to see in {c('print()')}.)")
        base = f"Save as {c(f)}, then in a terminal: {c('python3 ' + f + args)} (Windows: {c('python ' + f + args)})."
        if re.search(r"^import (pandas|matplotlib|requests|flask)|^from (flask|pandas)", code, re.M):
            pk = " ".join(sorted(set(re.findall(r"^(?:import|from) (pandas|matplotlib|requests|flask|openpyxl)", code, re.M))))
            base = f"Install first ({c('pip install ' + pk)}), then " + base[0].lower() + base[1:]
        if info.get("prefix"):
            base += " Continue it in the same file as the previous example in this section (it uses the variables from there)."
        if st == "fragment":
            return base + " This is only part of a bigger program — combine it with the earlier code in the section before running."
        if st == "nooutput":
            return base + " This code prints nothing on its own: it only defines a function/class. Call it (e.g. at the bottom of the file) to see a result."
        return base

    if lang == "javascript":
        if st == "browser":
            return f"This is <b>browser</b> code: put it inside a {c('<script>')} in an HTML file (or in {c(f)} linked with {c('<script src=\"' + f + '\"></script>')}), open the HTML in a browser, and see the result on the page or in the Console ({c('F12')})."
        if "useState" in code or f.endswith(".jsx"):
            return f"Part of a React project created with Vite ({c('npm create vite@latest')}). Replace the contents of {c('src/App.jsx')}, then {c('npm run dev')} and open the URL it shows."
        if "vitest" in code:
            return f"Save both files in one project, {c('npm install -D vitest')}, then {c('npx vitest')}. It shows whether each test passed (✓) or failed (✗)."
        if st == "server_gui":
            return f"Save as {c(f)}, then {c('node ' + f)}. Open {c('http://localhost:3000')} in a browser. It runs until you press Ctrl+C."
        if "fetch(" in code:
            return f"Needs a running server/API (e.g. the PHP or Node API in the guide). Put it in a {c('<script type=\"module\">')} on a page served by that same server."
        if re.search(r"^\s*(import|export)\b", code, re.M):
            return (f"These are ES modules: save each part in its own file (see the comment at the top of each). "
                    f"In Node, use the {c('.mjs')} extension or add {c('\"type\": \"module\"')} to {c('package.json')}, then {c('node main.mjs')}. In the browser you need {c('<script type=\"module\">')} and a local server.")
        node_only = re.search(r"require\(|process\.|readline", code)
        base = f"Save as {c(f)}, then in a terminal: {c('node ' + f + args)}."
        if not node_only:
            base += f" Or paste it into the browser Console ({c('F12')} → Console)."
        if info.get("prefix"):
            base += " Continue it in the same file as the previous example in this section."
        if st == "nooutput":
            base += " This code prints nothing on its own; add {} to see the values.".format(c("console.log()"))
        elif st == "fragment":
            base += " This is only part of a bigger program — combine it with the earlier code in the section."
        return base

    if lang == "php":
        if st == "ok":
            return f"Save as {c(f)}, then in a terminal: {c('php ' + f)}. Or put it in XAMPP's {c('htdocs')} and open {c('http://localhost/' + f)}."
        if re.search(r"Route::|Blade|\{\{|artisan", code):
            return "This code lives inside a Laravel project (see the comment at the top for the file path). Run the project with " + c("php artisan serve") + "."
        if "phpunit" in code.lower() or "TestCase" in code:
            return f"Save it in {c('tests/')}, then {c('vendor/bin/phpunit tests')} (needs {c('composer require --dev phpunit/phpunit')})."
        if st == "web":
            db = " and <b>MySQL</b>" if re.search(r"PDO|\$pdo|mysql", code) else ""
            return (f"This is a web page: save it as {c(f)} in {c('C:\\xampp\\htdocs\\myapp\\')}, Start <b>Apache</b>{db} in the XAMPP Control Panel, "
                    f"then open {c('http://localhost/myapp/' + f)} in a browser. (Or in that folder: {c('php -S localhost:8000')} → {c('http://localhost:8000/' + f)}.)")
        if st == "nooutput":
            return f"This is only a setting/definition — put it at the top of your PHP file (e.g. {c(f)}). It shows nothing on its own."
        return f"Part of a bigger PHP program — put it in the file where you need it (e.g. {c(f)}) and run it with {c('php ' + f)} or in XAMPP."

    if lang in ("c", "cpp"):
        cc = "gcc -Wall" if lang == "c" else "g++ -std=c++17 -Wall"
        src = f
        ext = "c" if lang == "c" else "cpp"
        if info.get("file") and f.endswith((".h", ".hpp")):
            return f"This is a header file: save it as {c(f)} in the same folder as the other source files. Other files include it with {c('#include \"' + f + '\"')}."
        if info.get("file") and f not in ("main.c", "main.cpp") and "main(" not in code:
            return f"Save as {c(f)} in the same folder, then compile it together with the main file: {c(cc + ' main.' + ext + ' ' + f + extra + ' -o app')} → {c('./app')}."
        if st == "server_gui":
            if "QApplication" in code:
                return "Needs Qt (install Qt Creator). Create a new Qt Widgets project, put the code in main.cpp, and press Run."
            if "sf::" in code:
                return f"Needs SFML ({c('sudo apt install libsfml-dev')}). Compile: {c('g++ -std=c++17 main.cpp -o game -lsfml-graphics -lsfml-window -lsfml-system')}, then {c('./game')}."
            return f"Compile: {c(cc + ' ' + src + extra + ' -o server')} → run: {c('./server')}. It runs until you press Ctrl+C; from another terminal, connect with {c('nc 127.0.0.1 9000')}."
        if st == "definitions":
            what = "function/struct" if lang == "c" else "function/class"
            return (f"These are {what} definitions: put them <b>above {c('main()')}</b> in your {c(src)} (or in their own {c('.h/.' + ext)} file), "
                    f"then call them from {c('main()')}. Compile: {c(cc + ' ' + src + extra + ' -o prog')} → {c('./prog')}.")
        if info.get("wrapped"):
            hdr = c("#include <stdio.h>") if lang == "c" else c("#include <iostream>") + " and " + c("using namespace std;")
            return (f"These are statements: put them inside {c('int main() { ... }')} (with {hdr} and any other needed headers at the top), "
                    f"then compile: {c(cc + ' ' + src + extra + ' -o prog')} → {c('./prog')} (Windows: {c('prog.exe')}).")
        if "#include \"" in code and st != "ok":
            return f"This goes together with the other files in this section. Compile them together: {c(cc + ' *.' + ext + ' -o app')} → {c('./app')}."
        if re.search(r"gtest|catch2", code, re.I):
            return "This is a test file: add it to the CMake project as shown, then " + c("cmake --build build && ctest --test-dir build") + "."
        return f"Save as {c(src)}, compile: {c(cc + ' ' + src + extra + ' -o prog')}, then run: {c('./prog' + args)} (Windows: {c('prog.exe' + args)})."

    if lang == "typescript":
        if st == "fragment":
            return f"This needs the code from the earlier example in this section. Put them in one {c('app.ts')}, then {c('npx tsc app.ts')} and {c('node app.js')}."
        if "// Error" in code or "// ❌" in code:
            return f"Save as {c(f)} and compile: {c('npx tsc ' + f + ' --strict')}. This code has a deliberate type error — this is the compiler's message (no need to run it)."
        return f"Save as {c(f)}, compile: {c('npx tsc ' + f + ' --strict')} → creates {c(f[:-3] + '.js')}, then {c('node ' + f[:-3] + '.js')}. (Or in one step: {c('npx tsx ' + f)}.)"

    if lang == "csharp":
        proj = f"Create a console project: {c('dotnet new console -o MyApp')}, replace the contents of {c('MyApp/Program.cs')} with this code, then {c('cd MyApp')} and {c('dotnet run')}"
        if st == "definitions":
            return f"This is a class/method definition. Put it in {c('Program.cs')} (below the statements) or in its own file such as {c('Student.cs')} in the same project, then use it from your main code. Run: {c('dotnet run')}."
        if st == "fragment":
            return f"This is part of a bigger program. Add it to your project's {c('Program.cs')} together with the other code in this section, then {c('dotnet run')}."
        return proj + ". (Or click ▶ Run in Visual Studio / VS Code / Rider.)"

    if lang == "java":
        if st == "server_gui":
            return f"Save as {c(f)}, then {c('java ' + f)}. A window will appear."
        if st == "definitions":
            if re.search(r"^package ", code, re.M):
                return f"Part of a Maven/Gradle project (see the path in the comment at the top). Run all tests with {c('mvn test')}, or click Run in IntelliJ/NetBeans."
            return (f"This is a class/method definition. If it has {c('public class X')}, save it as {c('X.java')}; if it's just a method, put it inside your class "
                    f"(e.g. in {c('Main')}, outside {c('main()')}), then call it from {c('main()')}. Run: {c('java Main.java')}.")
        if info.get("wrapped"):
            return (f"These are statements: put them inside {c('public static void main(String[] args) { ... }')} in {c('Main.java')} "
                    f"(with {c('import java.util.*;')} at the top if needed), then {c('java Main.java')}.")
        if st == "fragment":
            return f"Needs another class from the guide (e.g. {c('Student')}). Save all the {c('.java')} files in one folder, then {c('javac *.java')} and {c('java Main')}."
        return f"Save as {c(f)}, then in a terminal: {c('java ' + f)} (Java 11+ compiles and runs in one step). Or: {c('javac ' + f)} then {c('java ' + f[:-5])}."

    if lang == "sql":
        where = f"in <b>DB Browser for SQLite</b> (Execute SQL tab), in {c('sqlite3 school.db')}, or in <b>phpMyAdmin</b> → SQL tab"
        if st == "mysql":
            return f"This is for <b>MySQL/MariaDB</b>: run it in phpMyAdmin → SQL tab, or in {c('mysql -u root -p school')}. (It won't work in SQLite.)"
        if st == "ok" and info.get("db") == "seed":
            return f"Run it {where}, using the <b>sample database</b> (Getting started → Sample database)."
        if st == "ok":
            return f"Run it {where} on a new (empty) database."
        return f"Run it {where}."

    if lang == "html":
        if "<?" in code or "{{" in code or "{%" in code:
            return "This is a template used by a server (PHP/Flask/Laravel) — it isn't opened directly in a browser."
        return f"Save as {c(fname(lang, code, info) if info.get('file') else 'index.html')} and double-click it to open it in a browser. (Or in VS Code: right-click → Open with Live Server.)"

    if lang == "css":
        f2 = info.get("file") or "style.css"
        return f"Put it in {c(f2)} and link it from the HTML (in the {c('<head>')}): {c('<link rel=\"stylesheet\" href=\"' + f2.replace('.scss', '.css') + '\">')}. Save and refresh the browser (F5)."

    if lang == "mermaid":
        return (f"This is <b>Mermaid</b> — a diagram written as text. Offline: in <b>draw.io desktop</b> → Arrange → Insert → Advanced → Mermaid, paste it in; "
                f"or in VS Code with the <i>Markdown Preview Mermaid Support</i> extension (put it inside {c('```mermaid')} in a {c('.md')} file). It also renders in GitHub READMEs.")
    if lang == "plantuml":
        return (f"This is <b>PlantUML</b>. Offline: VS Code + the <i>PlantUML</i> extension (needs Java), save it as {c('diagram.puml')} and press Alt+D to preview. "
                f"You can also export it as PNG/SVG.")

    if lang == "bash":
        if code.startswith("#!"):
            return f"Save as {c('script.sh')}, make it executable: {c('chmod +x script.sh')}, then run: {c('./script.sh')} (with arguments if needed)."
        if page == "git":
            return "Type it in a terminal (Git Bash on Windows) while inside the project folder. Anything after " + c("#") + " is just an explanation — don't type it."
        if page == "linux":
            return "Type each line in a terminal (Linux, WSL, or a virtual machine). Anything after " + c("#") + " is just an explanation. The output depends on your computer."
        return "Type it in a terminal (Command Prompt/PowerShell on Windows, Terminal on Linux/Mac). Anything after " + c("#") + " is just an explanation — don't type it."

    if lang in ("text", "xml"):
        first = code.strip().split("\n", 1)[0]
        hints = [
            (r"^# Dependencies", "Save it as " + c(".gitignore") + " in the root of the project (next to the " + c(".git/") + " folder)."),
            (r"^# idagdag sa CMakeLists", "Add these lines to the end of the project's " + c("CMakeLists.txt") + "."),
            (r"^# ┌ min", "Run " + c("crontab -e") + ", add the line (without the leading " + c("#") + ") to the end of the file, then save and close."),
            (r"^PermitRootLogin", "Edit " + c("/etc/ssh/sshd_config") + " (e.g. " + c("sudo nano /etc/ssh/sshd_config") + "), find/replace these lines, save, then " + c("sudo systemctl restart ssh") + "."),
            (r"^\w[\w-]*/$", "This is a folder structure: create these folders and files in your project (in File Explorer, VS Code, or with " + c("mkdir") + "/" + c("touch") + ")."),
            (r"^max = unang item", "This is <b>pseudocode</b> — it isn't run. You write it on paper or in a comment to plan the steps before coding."),
            (r"^// MongoDB", "An example MongoDB document (just to show the structure)."),
        ]
        for rx, msg in hints:
            if re.search(rx, first):
                return msg
        f2 = info.get("file")
        if f2:
            return f"This is a config/file: save it as {c(f2)} (see the path on the first line)."
        if re.search(r"^\s*(FROM|services:|\[Unit\]|server \{|cmake_minimum|name: |CC=|<dependencies>|\{\s*\"autoload)", code, re.M):
            g = {"FROM": "Dockerfile", "services:": "docker-compose.yml", "<dependencies>": "pom.xml", "CC=": "Makefile", "\"autoload": "composer.json", "name: ": ".github/workflows/test.yml"}
            for k2, v2 in g.items():
                if k2 in code:
                    return f"Save it as {c(v2)} in the root of the project."
            return "This is a config file: save it at the path written in the comment at the top."
        return None
    return None
