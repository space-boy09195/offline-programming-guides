# Theme-aware SVG diagrams for hard concepts. DIAG[file][lesson title] = fn(en) -> (svg, caption)
import html as _h

def _t(x, y, s, cls="", anchor="middle", size=13):
    return f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}" font-size="{size}">{_h.escape(s)}</text>'

def _r(x, y, w, h, cls="bx", rx=8):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="{cls}"/>'

def _arrow(x1, y1, x2, y2, cls="ar"):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="{cls}" marker-end="url(#ah)"/>'

DEFS = '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="ah"/></marker></defs>'

def svg(w, h, body, label):
    return f'<svg class="dg" viewBox="0 0 {w} {h}" role="img" aria-label="{_h.escape(label)}">{DEFS}{body}</svg>'

# ---------------------------------------------------------------- diagrams
def box_model(en):
    L = (lambda a, b: b if en else a)
    b = (_r(10, 10, 560, 250, "z1") + _t(30, 32, "margin", "lb", "start") +
         _r(50, 45, 480, 180, "z2") + _t(70, 67, "border", "lb", "start") +
         _r(70, 75, 440, 130, "z3") + _t(90, 97, "padding", "lb", "start") +
         _r(150, 110, 280, 60, "z4") + _t(290, 145, L("content (width × height)", "content (width × height)"), "lb2"))
    return svg(580, 270, b, "CSS box model"), L(
        "Mula loob palabas: content → padding → border → margin. Sa `box-sizing: border-box`, kasama na ang padding at border sa `width`.",
        "From the inside out: content → padding → border → margin. With `box-sizing: border-box`, padding and border are included in `width`.")

def flex_axes(en):
    L = (lambda a, b: b if en else a)
    items = "".join(_r(60 + i * 120, 70, 100, 70, "z4") + _t(110 + i * 120, 110, f"item {i+1}", "lb2") for i in range(3))
    b = (_r(30, 40, 420, 130, "z2") + items +
         _arrow(40, 195, 440, 195, "ar a1") + _t(240, 215, L("main axis (justify-content)", "main axis (justify-content)"), "lb") +
         _arrow(470, 45, 470, 165, "ar a2") + _t(490, 105, L("cross axis", "cross axis"), "lb", "start") +
         _t(490, 122, "(align-items)", "mt", "start", 12))
    return svg(600, 230, b, "Flexbox axes"), L(
        "Sa `flex-direction: row`, pahiga ang main axis. Kapag `column`, nagpapalit sila: patayo na ang main axis.",
        "With `flex-direction: row`, the main axis is horizontal. With `column`, they swap: the main axis becomes vertical.")

def git_areas(en):
    L = (lambda a, b: b if en else a)
    cols = [(10, L("Working directory", "Working directory"), L("mga file na ine-edit mo", "files you're editing")),
            (260, L("Staging area", "Staging area"), L("isasama sa commit", "going into the commit")),
            (510, L("Repository", "Repository"), L("permanenteng history", "permanent history"))]
    b = ""
    for x, t, s in cols:
        b += _r(x, 40, 170, 80, "z4") + _t(x + 85, 72, t, "lb2") + _t(x + 85, 94, s, "mt", size=12)
    b += (_arrow(184, 80, 256, 80, "ar a1") + _t(220, 30, "git add", "cd", size=13) +
          _arrow(434, 80, 506, 80, "ar a1") + _t(470, 30, "git commit", "cd", size=13) +
          '<path d="M595 122 C595 180 95 180 95 124" class="ar a2" fill="none" marker-end="url(#ah)"/>' +
          _t(345, 190, "git restore / git checkout", "cd", size=12))
    return svg(690, 200, b, "Git three areas"), L(
        "Ang `git add` ay naglilipat ng pagbabago sa staging; ang `git commit` ay nagse-save ng snapshot ng staging sa history.",
        "`git add` moves a change into staging; `git commit` saves a snapshot of what's staged into the history.")

def git_branches(en):
    L = (lambda a, b: b if en else a)
    def c(x, y, cls="cm"):
        return f'<circle cx="{x}" cy="{y}" r="11" class="{cls}"/>'
    b = ('<line x1="40" y1="60" x2="520" y2="60" class="ln l1"/>' +
         '<path d="M160 60 C190 60 190 140 220 140 L380 140 C410 140 410 60 440 60" class="ln l2" fill="none"/>' +
         c(40, 60) + c(100, 60) + c(160, 60) + c(300, 60) + c(440, 60, "cm mg") + c(520, 60) +
         c(240, 140, "cm f") + c(320, 140, "cm f") + c(380, 140, "cm f") +
         _t(40, 35, "main", "lb", "start") + _t(240, 172, "feature/login", "lb", "start") +
         _t(440, 35, "merge", "cd", size=12) + _t(160, 96, "git switch -c", "cd", size=12))
    return svg(560, 190, b, "Git branches"), L(
        "Humihiwalay ang `feature/login` sa `main`, may sariling commits, tapos ibinabalik sa `main` gamit ang merge commit.",
        "`feature/login` branches off `main`, gets its own commits, then comes back into `main` with a merge commit.")

def sql_joins(en):
    L = (lambda a, b: b if en else a)
    def venn(cx, title, left, mid, right):
        cl = "on" if left else "off"; cr = "on" if right else "off"
        out = (f'<circle cx="{cx-22}" cy="80" r="40" class="vn {cl}"/>' +
               f'<circle cx="{cx+22}" cy="80" r="40" class="vn {cr}"/>')
        if mid and not (left or right):
            out += f'<path d="M{cx} 46 A40 40 0 0 1 {cx} 114 A40 40 0 0 1 {cx} 46 Z" class="vn on"/>'
        elif mid:
            pass
        out += (f'<circle cx="{cx-22}" cy="80" r="40" class="vo"/><circle cx="{cx+22}" cy="80" r="40" class="vo"/>' +
                _t(cx - 40, 84, "A", "lb2", size=12) + _t(cx + 40, 84, "B", "lb2", size=12) + _t(cx, 150, title, "cd", size=12))
        return out
    b = (venn(80, "INNER JOIN", False, True, False) + venn(230, "LEFT JOIN", True, True, False) +
         venn(380, "RIGHT JOIN", False, True, True) + venn(530, "FULL OUTER JOIN", True, True, True))
    return svg(610, 165, b, "SQL joins"), L(
        "Ang may kulay ang mga row na lalabas. Ang LEFT JOIN ay lahat ng nasa A, kasama ang tugma sa B (NULL kapag walang tugma).",
        "The shaded part is the rows you get. LEFT JOIN returns everything in A, plus matches from B (NULL when there's no match).")

def c_pointer(en):
    L = (lambda a, b: b if en else a)
    b = (_t(20, 25, L("Memory", "Memory"), "lb", "start") +
         _r(40, 50, 150, 60, "z4") + _t(115, 78, "x", "lb2") + _t(115, 98, "10", "cd") + _t(115, 130, "0x7ffc10", "mt", size=12) +
         _r(330, 50, 150, 60, "z3") + _t(405, 78, "p", "lb2") + _t(405, 98, "0x7ffc10", "cd") + _t(405, 130, "0x7ffc18", "mt", size=12) +
         '<path d="M330 90 C270 90 250 90 192 85" class="ar a1" fill="none" marker-end="url(#ah)"/>' +
         _t(260, 160, "int x = 10;   int *p = &x;   *p = 20;  →  x == 20", "cd", size=12))
    return svg(520, 175, b, "C pointer"), L(
        "Ang `p` ay variable din, pero ang laman nito ay **address** ni `x`. Ang `*p` ay ang value sa address na iyon, kaya ang `*p = 20` ay nagbabago kay `x`.",
        "`p` is a variable too, but its content is the **address** of `x`. `*p` is the value at that address, so `*p = 20` changes `x`.")

def c_linked(en):
    L = (lambda a, b: b if en else a)
    b = _t(30, 60, "head", "lb", "start") + _arrow(70, 56, 98, 56, "ar a1")
    for i, v in enumerate([3, 7, 9]):
        x = 100 + i * 140
        b += _r(x, 35, 60, 42, "z4") + _t(x + 30, 61, str(v), "lb2") + _r(x + 60, 35, 40, 42, "z3") + _t(x + 80, 61, "•", "lb2")
        b += _arrow(x + 82, 56, x + 138, 56, "ar a1") if i < 2 else _t(x + 130, 61, "NULL", "mt", "start", 12)
    b += _t(130, 105, "data", "mt", size=12) + _t(180, 105, "next", "mt", size=12)
    return svg(560, 120, b, "Linked list"), L(
        "Bawat node ay may `data` at pointer na `next` papunta sa susunod. Ang huling node ay tumuturo sa `NULL`.",
        "Each node holds `data` and a `next` pointer to the following node. The last node points to `NULL`.")

def js_event_loop(en):
    L = (lambda a, b: b if en else a)
    b = (_r(20, 20, 170, 150, "z4") + _t(105, 42, "Call stack", "lb2") + _r(40, 120, 130, 28, "z3") + _t(105, 139, "main()", "cd", size=12) +
         _r(230, 20, 170, 70, "z2") + _t(315, 42, L("Browser / Node APIs", "Browser / Node APIs"), "lb2", size=12) +
         _t(315, 66, "setTimeout, fetch, fs", "mt", size=12) +
         _r(230, 120, 170, 50, "z2") + _t(315, 142, L("Task queue", "Task queue"), "lb2", size=12) + _t(315, 160, "callback → callback", "mt", size=11) +
         _arrow(190, 55, 228, 55, "ar a1") + _arrow(315, 92, 315, 118, "ar a1") +
         '<path d="M230 150 C205 150 205 150 192 140" class="ar a2" fill="none" marker-end="url(#ah)"/>' +
         _t(420, 150, L("event loop: kapag", "event loop: when the"), "cd", "start", 12) +
         _t(420, 166, L("walang laman ang stack", "stack is empty"), "cd", "start", 12))
    return svg(590, 185, b, "JavaScript event loop"), L(
        "Ang mabagal na gawain ay ipinapasa sa APIs. Kapag tapos na, pumipila ang callback, at ipinapasok lang ito sa call stack kapag wala nang tumatakbo.",
        "Slow work is handed to the APIs. When it finishes, its callback waits in the queue and only enters the call stack once nothing else is running.")

def py_refs(en):
    L = (lambda a, b: b if en else a)
    b = (_t(40, 50, "a", "lb2") + _t(40, 120, "b", "lb2") +
         _arrow(55, 46, 200, 75, "ar a1") + _arrow(55, 116, 200, 90, "ar a1") +
         _r(205, 55, 200, 50, "z4") + _t(305, 86, "[1, 2, 3, 4]", "cd") +
         _t(40, 170, "a = [1, 2, 3];  b = a;  b.append(4)  →  print(a)  # [1, 2, 3, 4]", "cd", "start", 12) +
         _t(430, 72, L("iisang list", "one list"), "mt", "start", 12) + _t(430, 90, L("sa memory", "in memory"), "mt", "start", 12))
    return svg(560, 185, b, "Python references"), L(
        "Ang `b = a` ay hindi gumagawa ng kopya: dalawang pangalan para sa iisang list. Gamitin ang `a.copy()` para sa tunay na kopya.",
        "`b = a` doesn't make a copy: it's two names for the same list. Use `a.copy()` for a real copy.")

def linux_perms(en):
    L = (lambda a, b: b if en else a)
    chars = list("-rwxr-xr--")
    b = ""
    for i, ch in enumerate(chars):
        x = 40 + i * 44
        cls = "z3" if i == 0 else ("z4" if i <= 3 else ("z2" if i <= 6 else "z1"))
        b += _r(x, 30, 40, 40, cls, 6) + _t(x + 20, 56, ch, "lb2", size=16)
    for (x0, x1, t, n) in [(84, 212, L("owner", "owner"), "7"), (216, 344, L("group", "group"), "5"), (348, 476, L("others", "others"), "4")]:
        b += f'<path d="M{x0} 80 L{x0} 88 L{x1} 88 L{x1} 80" class="br" fill="none"/>' + _t((x0 + x1) / 2, 108, t, "lb") + _t((x0 + x1) / 2, 126, n, "cd")
    b += _t(60, 108, L("uri", "type"), "mt", size=12) + _t(260, 155, "r = 4   w = 2   x = 1     →   chmod 754 file", "cd", size=12)
    return svg(520, 170, b, "Linux permissions"), L(
        "Tatlong grupo ng `rwx`: may-ari, grupo, at iba pa. Pagsamahin ang numero bawat grupo: `rwx` = 4+2+1 = 7.",
        "Three groups of `rwx`: owner, group and others. Add up the numbers per group: `rwx` = 4+2+1 = 7.")

def html_dom(en):
    L = (lambda a, b: b if en else a)
    nodes = {"html": (280, 30), "head": (150, 90), "body": (410, 90), "title": (150, 150), "h1": (340, 150), "p": (480, 150), "a": (480, 205)}
    edges = [("html", "head"), ("html", "body"), ("head", "title"), ("body", "h1"), ("body", "p"), ("p", "a")]
    b = "".join(f'<line x1="{nodes[a][0]}" y1="{nodes[a][1]+14}" x2="{nodes[c][0]}" y2="{nodes[c][1]-14}" class="ln l1"/>' for a, c in edges)
    for n, (x, y) in nodes.items():
        b += _r(x - 40, y - 14, 80, 28, "z4", 14) + _t(x, y + 5, f"<{n}>", "cd", size=12)
    return svg(560, 230, b, "DOM tree"), L(
        "Ginagawang puno ng browser ang HTML (ang **DOM**): bawat element ay may parent at mga anak. Ito ang binabasa at binabago ng CSS at JavaScript.",
        "The browser turns HTML into a tree (the **DOM**): every element has a parent and children. CSS and JavaScript read and change this tree.")

def cpp_memory(en):
    L = (lambda a, b: b if en else a)
    b = (_r(20, 30, 220, 150, "z4") + _t(130, 52, "Stack", "lb2") +
         _r(40, 70, 180, 30, "z3") + _t(130, 90, "int n = 5;", "cd", size=12) +
         _r(40, 110, 180, 30, "z3") + _t(130, 130, "unique_ptr<Dog> p", "cd", size=12) +
         _r(320, 30, 220, 150, "z2") + _t(430, 52, "Heap", "lb2") +
         _r(350, 105, 160, 40, "z4") + _t(430, 130, "Dog { \"Rex\" }", "cd", size=12) +
         _arrow(222, 125, 348, 125, "ar a1") +
         _t(130, 200, L("kusang nabubura sa dulo ng scope", "freed automatically at end of scope"), "mt", size=12) +
         _t(430, 200, L("binubura ng unique_ptr para sa iyo", "freed for you by unique_ptr"), "mt", size=12))
    return svg(560, 215, b, "Stack and heap"), L(
        "Ang local variables ay nasa **stack** at kusang nawawala. Ang `new`/`make_unique` ay nasa **heap**; ang smart pointer ang nagbubura nito kapag lumabas ito sa scope.",
        "Local variables live on the **stack** and disappear automatically. `new`/`make_unique` allocate on the **heap**; the smart pointer frees it when it goes out of scope.")

def oop_inherit(en):
    L = (lambda a, b: b if en else a)
    b = (_r(200, 20, 160, 56, "z2") + _t(280, 44, "Shape", "lb2") + _t(280, 64, "Area()", "mt", size=12) +
         _r(60, 130, 160, 56, "z4") + _t(140, 154, "Circle", "lb2") + _t(140, 174, "Area() = πr²", "mt", size=12) +
         _r(340, 130, 160, 56, "z4") + _t(420, 154, "Rectangle", "lb2") + _t(420, 174, "Area() = w×h", "mt", size=12) +
         _arrow(140, 128, 250, 78, "ar a1") + _arrow(420, 128, 310, 78, "ar a1") +
         _t(280, 112, L("extends / :", "extends / :"), "cd", size=12))
    return svg(560, 200, b, "Inheritance"), L(
        "Ang mga anak na class ay namamana ang `Shape` at may sariling bersyon ng `Area()`. Isang listahan ng `Shape` ang puwedeng maglaman ng lahat (polymorphism).",
        "The child classes inherit from `Shape` and each has its own `Area()`. One list of `Shape` can hold them all (polymorphism).")

def recursion(en):
    L = (lambda a, b: b if en else a)
    frames = ["factorial(3)", "factorial(2)", "factorial(1)"]
    b = _t(20, 22, L("Call stack (tawag pababa)", "Call stack (calls going down)"), "lb", "start")
    for i, f in enumerate(frames):
        y = 40 + i * 52
        b += _r(30 + i * 30, y, 190, 40, "z4" if i < 2 else "z3") + _t(125 + i * 30, y + 25, f, "cd", size=13)
    rets = ["= 3 × 2 = 6", "= 2 × 1 = 2", "= 1  (base case)"]
    for i, r in enumerate(rets):
        y = 40 + i * 52
        b += _t(250 + i * 30, y + 25, r, "cd", "start", 13)
    b += _arrow(470, 150, 470, 50, "ar a2") + _t(484, 100, L("bumabalik", "returns"), "mt", "start", 12) + _t(484, 116, L("pataas", "upward"), "mt", "start", 12)
    return svg(560, 205, b, "Recursion call stack"), L(
        "Bawat tawag ay may sariling \"frame\" sa stack. Humihinto ang pagtawag sa **base case**, tapos isa-isang bumabalik ang mga sagot pataas.",
        "Each call gets its own \"frame\" on the stack. Calls stop at the **base case**, then the answers return upward one by one.")

def loop_flow(en):
    L = (lambda a, b: b if en else a)
    b = (_r(200, 10, 160, 36, "z2", 18) + _t(280, 33, "i = 1", "cd") +
         _arrow(280, 48, 280, 72, "ar a1") +
         '<polygon points="280,74 370,108 280,142 190,108" class="z1"/>' + _t(280, 112, "i <= 5 ?", "cd") +
         _arrow(280, 144, 280, 168, "ar a1") + _t(292, 160, L("oo", "yes"), "mt", "start", 12) +
         _r(200, 170, 160, 36, "z4") + _t(280, 193, "print(i)", "cd") +
         _arrow(280, 208, 280, 228, "ar a1") +
         _r(200, 230, 160, 36, "z4") + _t(280, 253, "i = i + 1", "cd") +
         '<path d="M200 248 L140 248 L140 108 L188 108" class="ar a1" fill="none" marker-end="url(#ah)"/>' +
         _t(130, 180, L("ulitin", "repeat"), "mt", "end", 12) +
         _arrow(372, 108, 450, 108, "ar a2") + _t(380, 98, L("hindi", "no"), "mt", "start", 12) +
         _r(452, 90, 90, 36, "z3", 18) + _t(497, 113, L("tapos", "done"), "lb2"))
    return svg(560, 275, b, "Loop flowchart"), L(
        "Ganito tumatakbo ang `for`/`while`: i-check ang kondisyon → kung totoo, gawin ang laman at baguhin ang counter → bumalik sa check. Kapag hindi na totoo, lalabas sa loop.",
        "This is how `for`/`while` runs: check the condition → if true, run the body and update the counter → go back to the check. Once it's false, the loop ends.")

def class_objects(en):
    L = (lambda a, b: b if en else a)
    b = (_r(190, 15, 180, 92, "z2") + _t(280, 38, L("class Student", "class Student"), "lb2") +
         _t(280, 62, "name, gpa", "mt", size=12) + _t(280, 84, "average(), __str__()", "mt", size=12) +
         _t(280, 128, L("blueprint", "blueprint"), "mt", size=12))
    for i, (n, gpa) in enumerate([("Ana", "1.5"), ("Ben", "2.25"), ("Cy", "1.75")]):
        x = 40 + i * 175
        b += _r(x, 160, 150, 60, "z4") + _t(x + 75, 184, f'name = "{n}"', "cd", size=12) + _t(x + 75, 204, f"gpa = {gpa}", "cd", size=12)
        b += _arrow(280, 132, x + 75, 157, "ar a1")
    b += _t(280, 245, L("objects (instances) — ginawa gamit ang Student(...)", "objects (instances) — created with Student(...)"), "mt", size=12)
    return svg(560, 255, b, "Class and objects"), L(
        "Ang **class** ay blueprint; ang bawat **object** ay may sariling kopya ng data (`name`, `gpa`) pero pare-pareho ang methods.",
        "A **class** is a blueprint; each **object** has its own copy of the data (`name`, `gpa`) but shares the same methods.")

def http_flow(en):
    L = (lambda a, b: b if en else a)
    b = (_r(10, 40, 140, 120, "z4") + _t(80, 66, "Browser", "lb2") + _t(80, 92, "form / link", "mt", size=12) +
         _r(430, 40, 140, 120, "z2") + _t(500, 66, L("Server (PHP)", "Server (PHP)"), "lb2") + _t(500, 92, "index.php", "mt", size=12) +
         _r(455, 190, 90, 44, "z3") + _t(500, 217, "MySQL", "lb2") +
         _arrow(152, 75, 428, 75, "ar a1") + _t(290, 64, "request: GET /grades?id=7", "cd", size=12) +
         _arrow(428, 125, 152, 125, "ar a2") + _t(290, 147, "response: 200 OK + HTML", "cd", size=12) +
         _arrow(500, 162, 500, 188, "ar a1") + _t(490, 180, "SQL", "mt", "end", 12))
    return svg(580, 245, b, "HTTP request and response"), L(
        "Nagpapadala ang browser ng **request**; pinapatakbo ng server ang PHP (kumukuha sa database kung kailangan) at nagbabalik ng **response** na HTML. Hindi kailanman nakikita ng browser ang PHP code.",
        "The browser sends a **request**; the server runs the PHP (querying the database if needed) and returns a **response** of HTML. The browser never sees the PHP code.")

def binary_search(en):
    L = (lambda a, b: b if en else a)
    nums = [3, 8, 12, 17, 23, 31, 42, 56]
    b = ""
    for row, (lo, hi, mid) in enumerate([(0, 7, 3), (4, 7, 5), (4, 4, 4)]):
        y = 20 + row * 62
        for i, n in enumerate(nums):
            x = 30 + i * 52
            cls = "z3" if (row == 2 and i == 4) else ("z4" if lo <= i <= hi else "bx off")
            b += _r(x, y, 46, 36, cls, 6) + _t(x + 23, y + 23, str(n), "cd")
        b += _t(470, y + 23, f"mid = {nums[mid]}", "cd", "start", 12)
    b += _t(30, 212, L("Hinahanap: 23.  Bawat hakbang, kalahati ang natatanggal → O(log n)", "Looking for 23.  Each step removes half → O(log n)"), "mt", "start", 12)
    return svg(580, 225, b, "Binary search"), L(
        "Sa **sorted** na listahan, tingnan ang gitna: kung mas maliit ang hinahanap, sa kaliwa na lang; kung mas malaki, sa kanan. Sa 1,000,000 na item, mga 20 hakbang lang.",
        "In a **sorted** list, look at the middle: if the target is smaller, keep only the left half; if bigger, the right. For 1,000,000 items, that's only about 20 steps.")

def pipes(en):
    L = (lambda a, b: b if en else a)
    cmds = ["cat access.log", "grep 404", "sort", "uniq -c", "head -5"]
    b = ""
    for i, c in enumerate(cmds):
        x = 8 + i * 122
        b += _r(x, 40, 110, 44, "z4") + _t(x + 55, 66, c, "cd", size=11)
        if i < 4:
            b += _arrow(x + 111, 62, x + 121, 62, "ar a1")
    b += _t(300, 26, L("stdout ng isa → stdin ng susunod ( | )", "one command's stdout → the next one's stdin ( | )"), "mt", size=12)
    b += _r(430, 110, 160, 40, "z3") + _t(510, 135, "> report.txt", "cd", size=12) + _arrow(550, 86, 530, 108, "ar a2")
    b += _t(20, 135, "2> errors.log   (stderr)", "cd", "start", 12)
    return svg(620, 160, b, "Pipes and redirection"), L(
        "Ang `|` ay ipinapasa ang output ng isang command bilang input ng susunod. Ang `>` ay isinusulat ang huling output sa file; ang `2>` ay para sa error messages.",
        "`|` passes one command's output as the next command's input. `>` writes the final output to a file; `2>` is for error messages.")

def grid_areas(en):
    L = (lambda a, b: b if en else a)
    b = (_r(20, 20, 520, 40, "z2") + _t(280, 45, "header", "cd") +
         _r(20, 66, 140, 120, "z1") + _t(90, 130, "side", "cd") +
         _r(166, 66, 374, 120, "z4") + _t(353, 130, "main", "cd") +
         _r(20, 192, 520, 36, "z3") + _t(280, 215, "footer", "cd") +
         _t(90, 250, "220px", "mt", size=12) + _t(353, 250, "1fr", "mt", size=12))
    return svg(560, 260, b, "CSS grid areas"), L(
        "`grid-template-areas` ay parang drawing ng layout: bawat pangalan ay isang lugar. Sa phone, isang column na lang gamit ang media query.",
        "`grid-template-areas` is like a drawing of the layout: each name is a region. On phones, switch to one column with a media query.")

def ts_narrow(en):
    L = (lambda a, b: b if en else a)
    b = (_r(200, 15, 160, 40, "z2") + _t(280, 40, "string | number", "cd") +
         _r(205, 85, 150, 40, "z1", 20) + _t(280, 110, 'typeof x === "number"', "cd", size=11) +
         _arrow(280, 57, 280, 83, "ar a1") +
         _arrow(240, 127, 140, 165, "ar a1") + _arrow(320, 127, 420, 165, "ar a1") +
         _t(170, 140, L("oo", "yes"), "mt", "end", 12) + _t(390, 140, L("hindi", "no"), "mt", "start", 12) +
         _r(60, 167, 160, 40, "z4") + _t(140, 192, "x: number", "cd") +
         _r(340, 167, 160, 40, "z4") + _t(420, 192, "x: string", "cd"))
    return svg(560, 220, b, "Type narrowing"), L(
        "Pagkatapos ng check, alam na ng TypeScript ang eksaktong type sa bawat sanga — kaya puwede nang gamitin ang `toFixed()` sa isa at `toUpperCase()` sa kabila.",
        "After the check, TypeScript knows the exact type in each branch — so you can use `toFixed()` on one side and `toUpperCase()` on the other.")

DIAG = {
    "html": {"Ano ang HTML at paano ito gumagana": html_dom},
    "css": {"Ang Box Model": box_model, "Flexbox (1-dimensional layout)": flex_axes, "CSS Grid (2-dimensional layout)": grid_areas},
    "git": {"Paano mag-isip sa Git: ang 3 lugar": git_areas, "Branches": git_branches},
    "sql": {"JOINs: pagsasama ng tables": sql_joins},
    "c": {"Pointers": c_pointer, "Linked list": c_linked},
    "cpp": {"Memory, RAII at smart pointers": cpp_memory, "Inheritance at polymorphism": oop_inherit},
    "javascript": {"Asynchronous JS: callbacks, Promises, async/await": js_event_loop},
    "python": {"Lists": py_refs, "Recursion": recursion, "Loops: for at while": loop_flow,
               "Object-Oriented Programming (OOP)": class_objects, "Algorithms: searching, sorting, Big-O": binary_search},
    "php": {"Ano ang PHP at paano mag-setup offline": http_flow},
    "typescript": {"Union types at narrowing": ts_narrow},
    "linux": {"Permissions basics": linux_perms, "Redirection at pipes": pipes},
    "java": {"Inheritance, abstract classes at interfaces": oop_inherit},
    "csharp": {"Inheritance, interfaces at polymorphism": oop_inherit},
}

CSS = """
.dgfig{margin:16px 0;padding:14px 14px 8px;border:1px solid var(--line);border-radius:14px;background:var(--panel-strong)}
.dg{display:block;width:100%;max-width:640px;height:auto;margin:auto}
.dg text{fill:var(--ink);font-family:inherit}
.dg .lb{font-weight:700}.dg .lb2{font-weight:700}.dg .mt{fill:var(--muted)}
.dg .cd{font-family:ui-monospace,Menlo,Consolas,monospace;fill:var(--ink)}
.dg .bx,.dg .z1,.dg .z2,.dg .z3,.dg .z4{stroke-width:1.5}
.dg .z1{fill:rgba(229,165,10,.10);stroke:#e5a50a}
.dg .z2{fill:rgba(139,92,246,.10);stroke:#8b5cf6}
.dg .z3{fill:rgba(16,185,129,.12);stroke:#10b981}
.dg .z4{fill:var(--accent-soft);stroke:var(--accent)}
.dg .ar{stroke:var(--accent);stroke-width:2}.dg .ar.a2{stroke:#8b5cf6;stroke-dasharray:5 4}
.dg .ah{fill:var(--accent)}
.dg .ln{stroke-width:3}.dg .l1{stroke:var(--accent)}.dg .l2{stroke:#8b5cf6}
.dg .cm{fill:var(--accent);stroke:var(--panel-strong);stroke-width:3}.dg .cm.f{fill:#8b5cf6}.dg .cm.mg{fill:#10b981}
.dg .vn.on{fill:var(--accent);opacity:.45}.dg .vn.off{fill:none}.dg .bx.off{fill:none;stroke:var(--line);opacity:.6}
.dg .vo{fill:none;stroke:var(--ink);stroke-width:1.5}
.dg .br{stroke:var(--muted);stroke-width:1.5}
.dgfig figcaption code{background:var(--accent-soft);padding:1px 5px;border-radius:4px;font-size:.92em}
.dgfig figcaption{font-size:.9em;color:var(--muted);margin-top:8px;text-align:center}
"""
