"""Diagrams guide: flowcharts, pseudocode, ERD, UML, DFD, architecture, wireframes — with interactive/animated SVGs."""
import html as _h, json as _j
from x_diag import _t, _r, _arrow, svg

FILE, LANG, ICON, TITLE = "diagrams", "text", "📐", "Diagrams"
TIER = "easy"
BLURB = "Paano gumawa at mag-present ng flowchart, pseudocode, ERD, UML, DFD, system architecture at wireframes."

def esc(s):
    return _h.escape(s, quote=True)

def ix(svg_html, steps=None, info=None, extra=""):
    st = f' data-steps="{esc(_j.dumps(steps, ensure_ascii=False))}"' if steps else ""
    inf = f'<div class="ix-info">{info}</div>' if info is not None else ""
    return f'\n\n<div class="ix"{st}>{svg_html}{extra}{inf}</div>\n\n'

def g(inner, step=None, only=None, grp=None, info=None):
    a = ""
    if step is not None: a += f' data-step="{step}"'
    if only is not None: a += f' data-only="{only}"'
    if grp: a += f' data-g="{grp}"'
    if info: a += f' data-info="{esc(info)}"'
    return f"<g{a}>{inner}</g>"

def poly(pts, cls):
    return f'<polygon points="{pts}" class="{cls}"/>'

def line(x1, y1, x2, y2, cls="thin"):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="{cls}"/>'

def path(d, cls="ar a1", arrow=True):
    m = ' marker-end="url(#ah)"' if arrow else ""
    return f'<path d="{d}" class="{cls}" fill="none"{m}/>'

def ell(cx, cy, rx, ry, cls="z4"):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" class="{cls}"/>'

def stick(x, y, label):
    return (f'<circle cx="{x}" cy="{y}" r="9" class="thin"/>' + line(x, y + 9, x, y + 34) + line(x - 14, y + 18, x + 14, y + 18) +
            line(x, y + 34, x - 11, y + 52) + line(x, y + 34, x + 11, y + 52) + _t(x, y + 70, label, "lb", size=12))

def para(x, y, w, h, cls="z1"):
    s = 14
    return poly(f"{x+s},{y} {x+w},{y} {x+w-s},{y+h} {x},{y+h}", cls)

def diamond(cx, cy, w, h, cls="z1"):
    return poly(f"{cx},{cy-h/2} {cx+w/2},{cy} {cx},{cy+h/2} {cx-w/2},{cy}", cls)

# ------------------------------------------------------------------ diagrams
def flow_symbols(en):
    L = (lambda a, b: b if en else a)
    items = [
        (_r(20, 20, 120, 40, "z2", 20), L("Start / End (terminator)", "Start / End (terminator)")),
        (_r(20, 80, 120, 40, "z4", 4), L("Process (gagawin)", "Process (an action)")),
        (diamond(80, 160, 120, 56), L("Decision (oo/hindi)", "Decision (yes/no)")),
        (para(20, 212, 120, 40), L("Input / Output", "Input / Output")),
        (_r(20, 272, 120, 40, "z3", 4) + line(32, 272, 32, 312) + line(128, 272, 128, 312), L("Predefined process (function)", "Predefined process (function)")),
        (f'<circle cx="80" cy="352" r="18" class="z4"/>' + _t(80, 357, "A", "lb2", size=13), L("Connector (karugtong sa ibang lugar)", "Connector (continues elsewhere)")),
        (_arrow(20, 404, 140, 404), L("Flow line (direksyon)", "Flow line (direction)")),
    ]
    b = ""
    for shape, label in items:
        b += shape
    ys = [44, 104, 164, 236, 296, 356, 408]
    for (shape, label), y in zip(items, ys):
        b += _t(170, y, label, "lb", "start", 13)
    return svg(470, 425, b, "Flowchart symbols")

def flow_grade(en):
    L = (lambda a, b: b if en else a)
    n = lambda k, inner: g(inner, step=k)
    b = (n(0, _r(210, 10, 140, 38, "z2", 19) + _t(280, 34, "Start", "lb2")) +
         n(1, _arrow(280, 50, 280, 66) + para(195, 68, 170, 42) + _t(280, 94, L("Input g1, g2, g3", "Input g1, g2, g3"), "cd", size=12)) +
         n(2, _arrow(280, 112, 280, 128) + _r(180, 130, 200, 42, "z4", 4) + _t(280, 156, "avg = (g1+g2+g3) / 3", "cd", size=12)) +
         n(3, _arrow(280, 174, 280, 190) + diamond(280, 222, 160, 62) + _t(280, 226, "avg >= 75 ?", "cd", size=12)) +
         n(4, path("M200 222 L110 222 L110 272") + _t(150, 214, L("hindi", "no"), "mt", size=12) +
              para(30, 274, 160, 42) + _t(110, 300, 'Output "Failed"', "cd", size=12)) +
         n(5, path("M360 222 L450 222 L450 272") + _t(410, 214, L("oo", "yes"), "mt", size=12) +
              para(370, 274, 160, 42) + _t(450, 300, 'Output "Passed"', "cd", size=12)) +
         n(6, path("M450 318 L450 350 L352 350") + path("M110 318 L110 350 L208 350") +
              _r(210, 332, 140, 38, "z2", 19) + _t(280, 356, "End", "lb2")))
    steps = [L("<b>Start</b> — bawat flowchart ay may iisang simula.", "<b>Start</b> — every flowchart has exactly one start."),
             L("<b>Input</b> (parallelogram): halimbawa, g1 = 80, g2 = 70, g3 = 78.", "<b>Input</b> (parallelogram): for example, g1 = 80, g2 = 70, g3 = 78."),
             L("<b>Process</b> (rectangle): avg = (80 + 70 + 78) / 3 = <b>76</b>.", "<b>Process</b> (rectangle): avg = (80 + 70 + 78) / 3 = <b>76</b>."),
             L("<b>Decision</b> (diamond): 76 >= 75? Laging may dalawang labasan: oo at hindi.", "<b>Decision</b> (diamond): 76 >= 75? It always has two exits: yes and no."),
             L("Kung <b>hindi</b> (hal. avg = 70), dito pupunta ang daloy.", "If <b>no</b> (e.g. avg = 70), the flow goes here."),
             L("Sa halimbawa natin, <b>oo</b> ang sagot, kaya ilalabas ang \"Passed\".", "In our example the answer is <b>yes</b>, so \"Passed\" is output."),
             L("Nagtatagpo ulit ang dalawang sanga sa iisang <b>End</b>.", "Both branches meet again at a single <b>End</b>.")]
    return ix(svg(560, 380, b, "Grade flowchart"), steps)

def trace_loop(en):
    L = (lambda a, b: b if en else a)
    # flowchart (left) + trace table (right). Steps highlight nodes; table rows appear.
    nodes = {
        "start": _r(70, 8, 120, 34, "z2", 17) + _t(130, 30, "Start", "lb2", size=12),
        "in":    para(55, 56, 150, 36) + _t(130, 79, "Input N", "cd", size=12),
        "init":  _r(50, 106, 160, 36, "z4", 4) + _t(130, 129, "sum = 0, i = 1", "cd", size=12),
        "dec":   diamond(130, 184, 140, 54) + _t(130, 188, "i <= N ?", "cd", size=12),
        "add":   _r(50, 236, 160, 36, "z4", 4) + _t(130, 259, "sum = sum + i", "cd", size=12),
        "inc":   _r(50, 286, 160, 36, "z4", 4) + _t(130, 309, "i = i + 1", "cd", size=12),
        "out":   para(250, 166, 120, 36) + _t(310, 189, "Output sum", "cd", size=12),
        "end":   _r(250, 236, 120, 34, "z2", 17) + _t(310, 258, "End", "lb2", size=12),
    }
    arrows = (_arrow(130, 44, 130, 54) + _arrow(130, 94, 130, 104) + _arrow(130, 144, 130, 156) + _arrow(130, 212, 130, 234) +
              _arrow(130, 274, 130, 284) + path("M50 304 L20 304 L20 184 L58 184") + path("M200 184 L250 184", "ar a2") +
              _arrow(310, 204, 310, 234) + _t(140, 228, L("oo", "yes"), "mt", "start", 11) + _t(224, 176, L("hindi", "no"), "mt", size=11))
    order = ["start", "in", "init", "dec", "add", "inc", "dec", "add", "inc", "dec", "add", "inc", "dec", "out", "end"]
    # draw each node once, highlight with step via overlays
    b = arrows + "".join(nodes.values())
    hl = ""
    boxes = {"start": (66, 4, 128, 42), "in": (51, 52, 158, 44), "init": (46, 102, 168, 44), "dec": (56, 154, 148, 60),
             "add": (46, 232, 168, 44), "inc": (46, 282, 168, 44), "out": (246, 162, 128, 44), "end": (246, 232, 128, 42)}
    for k, name in enumerate(order):
        x, y, w, h = boxes[name]
        hl += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" class="hlbox" data-only="{k}"/>'
    b += hl
    rows = [("—", "—", "—", L("simula", "start")), ("—", "—", "—", "N = 3"), ("1", "0", "", ""), ("1", "0", "1 <= 3 ✔", ""),
            ("1", "1", "", "sum = 0 + 1"), ("2", "1", "", ""), ("2", "1", "2 <= 3 ✔", ""), ("2", "3", "", "sum = 1 + 2"),
            ("3", "3", "", ""), ("3", "3", "3 <= 3 ✔", ""), ("3", "6", "", "sum = 3 + 3"), ("4", "6", "", ""),
            ("4", "6", "4 <= 3 ✘", ""), ("4", "6", "", L("output: 6", "output: 6")), ("", "", "", L("tapos", "done"))]
    trs = "".join(f'<tr data-step="{k}"><td>{k+1}</td><td>{i}</td><td>{s}</td><td>{c}</td><td>{note}</td></tr>' for k, (i, s, c, note) in enumerate(rows))
    table = (f'<table class="trace"><thead><tr><th>#</th><th>i</th><th>sum</th><th>i &lt;= N</th><th>{L("tala", "note")}</th></tr></thead>'
             f'<tbody>{trs}</tbody></table>')
    steps = [L("Simula ng program.", "The program starts."),
             L("Input: N = 3.", "Input: N = 3."),
             L("I-initialize: sum = 0, i = 1. (Laging i-set ang simula bago ang loop!)", "Initialize: sum = 0, i = 1. (Always set starting values before a loop!)"),
             L("Check: 1 <= 3? <b>Oo</b> → papasok sa loop.", "Check: 1 <= 3? <b>Yes</b> → enter the loop."),
             L("sum = 0 + 1 = <b>1</b>", "sum = 0 + 1 = <b>1</b>"),
             L("i = 2", "i = 2"),
             L("Check: 2 <= 3? <b>Oo</b>.", "Check: 2 <= 3? <b>Yes</b>."),
             L("sum = 1 + 2 = <b>3</b>", "sum = 1 + 2 = <b>3</b>"),
             L("i = 3", "i = 3"),
             L("Check: 3 <= 3? <b>Oo</b> (kasama ang 3 dahil &lt;=).", "Check: 3 <= 3? <b>Yes</b> (3 is included because of &lt;=)."),
             L("sum = 3 + 3 = <b>6</b>", "sum = 3 + 3 = <b>6</b>"),
             L("i = 4", "i = 4"),
             L("Check: 4 <= 3? <b>Hindi</b> → lalabas sa loop.", "Check: 4 <= 3? <b>No</b> → leave the loop."),
             L("Output: <b>6</b> (1 + 2 + 3).", "Output: <b>6</b> (1 + 2 + 3)."),
             L("Tapos. Ito ang tinatawag na <b>trace table</b>: isang row bawat hakbang.", "Done. This is called a <b>trace table</b>: one row per step.")]
    return ix(svg(400, 330, b, "Loop flowchart"), steps, extra=table)

def wireframe(en):
    L = (lambda a, b: b if en else a)
    ph = (_r(20, 10, 200, 360, "wf", 22) + _r(85, 20, 70, 8, "wf2", 4) +
          g('<circle cx="120" cy="80" r="26" class="wf"/>' + line(102, 62, 138, 98, "wf") + line(138, 62, 102, 98, "wf"), grp="a1",
            info=L("<b>1. Logo</b> — kahon na may X ang ibig sabihin ay larawan.", "<b>1. Logo</b> — a box with an X means an image.")) +
          g(_t(120, 130, L("Mag-login", "Log in"), "lb2", size=14), grp="a2", info=L("<b>2. Title</b> — malinaw na sinasabi kung nasaan ang user.", "<b>2. Title</b> — clearly tells users where they are.")) +
          g(_r(40, 150, 160, 32, "wf", 6) + _t(52, 171, "Email", "mt", "start", 12) + _r(40, 194, 160, 32, "wf", 6) + _t(52, 215, "Password", "mt", "start", 12), grp="a3",
            info=L("<b>3. Inputs</b> — may label o placeholder bawat field.", "<b>3. Inputs</b> — every field has a label or placeholder.")) +
          g(_r(40, 244, 160, 36, "z4", 8) + _t(120, 267, L("Mag-login", "Log in"), "lb2", size=13), grp="a4",
            info=L("<b>4. Pangunahing button</b> — iisa at kapansin-pansin.", "<b>4. Primary button</b> — one, and easy to spot.")) +
          g(line(70, 304, 170, 304, "wf") + line(85, 322, 155, 322, "wf"), grp="a5",
            info=L("<b>5. Links</b> — \"Forgot password?\" at \"Create account\". Ang mga guhit ay placeholder ng text.", "<b>5. Links</b> — \"Forgot password?\" and \"Create account\". Lines stand in for text.")))
    dt = (_r(260, 10, 380, 260, "wf", 10) + g(_r(260, 10, 380, 34, "wf2", 0) + _t(276, 32, "LOGO", "lb", "start", 12) +
          line(520, 27, 560, 27, "wf") + line(570, 27, 620, 27, "wf"), grp="b1", info=L("<b>Header</b> — logo sa kaliwa, menu at profile sa kanan.", "<b>Header</b> — logo on the left, menu and profile on the right.")) +
          g(_r(260, 44, 90, 226, "wf2", 0) + "".join(line(272, 66 + i * 26, 336, 66 + i * 26, "wf") for i in range(5)), grp="b2",
            info=L("<b>Sidebar</b> — navigation papunta sa ibang pages.", "<b>Sidebar</b> — navigation to the other pages.")) +
          g("".join(_r(362 + i * 92, 56, 82, 54, "wf", 8) + line(374 + i * 92, 76, 420 + i * 92, 76, "wf") + _t(380 + i * 92, 100, "123", "lb", "start", 14) for i in range(3)), grp="b3",
            info=L("<b>Summary cards</b> — mga numerong unang gustong makita (hal. bilang ng estudyante).", "<b>Summary cards</b> — the numbers people want first (e.g. student count).")) +
          g(_r(362, 122, 266, 136, "wf", 8) + "".join(line(374, 146 + i * 22, 616, 146 + i * 22, "wf") for i in range(5)), grp="b4",
            info=L("<b>Table</b> — listahan ng records na may search at actions.", "<b>Table</b> — a list of records with search and actions.")))
    b = ph + dt + _t(120, 395, L("Mobile: Login", "Mobile: Login"), "mt", size=12) + _t(450, 290, L("Desktop: Dashboard", "Desktop: Dashboard"), "mt", size=12)
    return ix(svg(660, 405, b, "Wireframes"), info=L("I-hover o i-tap ang bawat bahagi ng wireframe para sa paliwanag.", "Hover over or tap each part of the wireframe for an explanation."))

def crow_legend(en):
    L = (lambda a, b: b if en else a)
    def end(x, y, kind):
        out = line(x, y, x + 120, y)
        if kind in ("one", "one1"):
            out += line(x + 100, y - 9, x + 100, y + 9) + line(x + 108, y - 9, x + 108, y + 9)
        if kind == "zero1":
            out += f'<circle cx="{x+96}" cy="{y}" r="6" class="thin" style="fill:var(--panel-strong)"/>' + line(x + 110, y - 9, x + 110, y + 9)
        if kind in ("many", "onemany", "zeromany"):
            out += line(x + 104, y, x + 120, y - 10) + line(x + 104, y, x + 120, y + 10)
        if kind == "onemany":
            out += line(x + 96, y - 9, x + 96, y + 9)
        if kind == "zeromany":
            out += f'<circle cx="{x+92}" cy="{y}" r="6" class="thin" style="fill:var(--panel-strong)"/>'
        return out
    rows = [("one", L("eksaktong isa (1)", "exactly one (1)")), ("zero1", L("zero o isa (0..1)", "zero or one (0..1)")),
            ("onemany", L("isa o marami (1..*)", "one or many (1..*)")), ("zeromany", L("zero o marami (0..*)", "zero or many (0..*)"))]
    b = ""
    for i, (k, lab) in enumerate(rows):
        y = 26 + i * 40
        b += end(20, y, k) + _t(160, y + 5, lab, "lb", "start", 13)
    return svg(400, 175, b, "Crow's foot notation")

def erd(en):
    L = (lambda a, b: b if en else a)
    def entity(x, y, name, attrs, grp, info):
        h = 30 + 20 * len(attrs)
        inner = _r(x, y, 170, h, "z4", 6) + line(x, y + 28, x + 170, y + 28, "thin") + _t(x + 85, y + 19, name, "lb2", size=13)
        for i, (a, key) in enumerate(attrs):
            inner += _t(x + 10, y + 46 + i * 20, ("🔑 " if key == "PK" else ("🔗 " if key == "FK" else "")) + a, "cd", "start", 12)
        return g(inner, grp=grp, info=info)
    st = entity(10, 20, "STUDENT", [("student_id", "PK"), ("name", ""), ("email", ""), ("course", "")], "s se",
                L("<b>STUDENT</b> — bawat estudyante ay isang row. <b>PK</b> = primary key (unique na ID).", "<b>STUDENT</b> — each student is one row. <b>PK</b> = primary key (a unique ID)."))
    en_ = entity(250, 20, "ENROLLMENT", [("enroll_id", "PK"), ("student_id", "FK"), ("subject_id", "FK"), ("grade", "")], "se e es",
                 L("<b>ENROLLMENT</b> — \"bridge\" table para sa many-to-many: isang estudyante, maraming subject; isang subject, maraming estudyante.",
                   "<b>ENROLLMENT</b> — a \"bridge\" table for many-to-many: one student, many subjects; one subject, many students."))
    su = entity(490, 20, "SUBJECT", [("subject_id", "PK"), ("code", ""), ("title", ""), ("teacher_id", "FK")], "es u ut",
                L("<b>SUBJECT</b> — bawat subject ay may isang teacher (FK = foreign key papunta sa TEACHER).", "<b>SUBJECT</b> — each subject has one teacher (FK = foreign key to TEACHER)."))
    te = entity(490, 200, "TEACHER", [("teacher_id", "PK"), ("name", "")], "ut t",
                L("<b>TEACHER</b> — puwedeng magturo ng zero o maraming subject.", "<b>TEACHER</b> — can teach zero or many subjects."))
    def rel(x1, y, x2, grp, info, a_one=True):
        out = line(x1, y, x2, y) + line(x1 + 8, y - 9, x1 + 8, y + 9) + line(x1 + 15, y - 9, x1 + 15, y + 9)
        out += line(x2 - 16, y, x2, y - 10) + line(x2 - 16, y, x2, y + 10) + f'<circle cx="{x2-22}" cy="{y}" r="5" class="thin" style="fill:var(--panel-strong)"/>'
        return g(out + f'<rect x="{x1}" y="{y-14}" width="{x2-x1}" height="28" fill="transparent"/>', grp=grp, info=info)
    r1 = rel(180, 70, 250, "se", L("<b>STUDENT 1 — 0..* ENROLLMENT</b>: isang estudyante ay may zero o maraming enrollment; bawat enrollment ay para sa eksaktong isang estudyante.",
                                    "<b>STUDENT 1 — 0..* ENROLLMENT</b>: a student has zero or many enrollments; each enrollment belongs to exactly one student."))
    # subject -> enrollment (mirror)
    r2 = g(line(420, 70, 490, 70) + line(475, 61, 475, 79) + line(482, 61, 482, 79) + line(436, 70, 420, 60) + line(436, 70, 420, 80) +
           f'<circle cx="442" cy="70" r="5" class="thin" style="fill:var(--panel-strong)"/>' + '<rect x="420" y="56" width="70" height="28" fill="transparent"/>',
           grp="es", info=L("<b>SUBJECT 1 — 0..* ENROLLMENT</b>: isang subject ay may zero o maraming naka-enroll.", "<b>SUBJECT 1 — 0..* ENROLLMENT</b>: a subject has zero or many enrollments."))
    r3 = g(line(575, 132, 575, 200) + line(566, 190, 584, 190) + line(566, 183, 584, 183) + line(575, 148, 565, 132) + line(575, 148, 585, 132) +
           f'<circle cx="575" cy="154" r="5" class="thin" style="fill:var(--panel-strong)"/>' + '<rect x="561" y="132" width="28" height="68" fill="transparent"/>',
           grp="ut", info=L("<b>TEACHER 1 — 0..* SUBJECT</b>: isang teacher, zero o maraming subject.", "<b>TEACHER 1 — 0..* SUBJECT</b>: one teacher, zero or many subjects."))
    b = st + en_ + su + te + r1 + r2 + r3
    return ix(svg(670, 275, b, "ERD"), info=L("I-hover o i-tap ang isang table o relationship line para makita ang ibig sabihin.", "Hover over or tap a table or relationship line to see what it means."))

def usecase(en):
    L = (lambda a, b: b if en else a)
    b = _r(170, 10, 330, 380, "bx", 10) + '<rect x="170" y="10" width="330" height="380" rx="10" class="thin"/>' + _t(335, 32, "Library System", "lb2", size=13)
    ucs = [("search", L("Maghanap ng libro", "Search books"), 70, "st li"), ("borrow", L("Humiram ng libro", "Borrow a book"), 130, "st"),
           ("return", L("Magbalik ng libro", "Return a book"), 190, "st"), ("manage", L("Mag-manage ng libro", "Manage books"), 250, "li"),
           ("report", L("Gumawa ng report", "Generate reports"), 310, "li"), ("login", "Log in", 360, "inc")]
    for key, lab, y, grp in ucs:
        b += g(ell(335, y, 105, 22) + _t(335, y + 5, lab, "cd", size=12), grp=grp + " " + key,
               info=L(f"Use case: <b>{lab}</b> — isang layunin ng user sa system.", f"Use case: <b>{lab}</b> — one goal a user has with the system."))
    b += g(stick(70, 90, L("Student", "Student")) + line(84, 120, 230, 70) + line(84, 120, 230, 130) + line(84, 120, 230, 190), grp="st",
           info=L("<b>Actor: Student</b> — puwedeng maghanap, humiram at magbalik.", "<b>Actor: Student</b> — can search, borrow and return."))
    b += g(stick(600, 200, "Librarian") + line(586, 230, 440, 70) + line(586, 230, 440, 250) + line(586, 230, 440, 310), grp="li",
           info=L("<b>Actor: Librarian</b> — namamahala ng libro at reports, at nakakapaghanap din.", "<b>Actor: Librarian</b> — manages books and reports, and can also search."))
    b += g(path("M335 152 C390 200 400 300 360 338", "ar a2") + path("M410 268 C430 300 420 330 395 345", "ar a2") +
           _t(410, 210, "«include»", "mt", "start", 11), grp="inc borrow manage login",
           info=L("<b>«include»</b> — kailangan muna ang Log in bago makapaghiram o makapag-manage.", "<b>«include»</b> — Log in is required before borrowing or managing."))
    return ix(svg(670, 400, b, "Use case diagram"), info=L("I-hover o i-tap ang isang actor para makita ang mga use case niya.", "Hover over or tap an actor to see their use cases."))

def class_diagram(en):
    L = (lambda a, b: b if en else a)
    def cls(x, y, name, attrs, methods, grp, info, abstract=False):
        h = 28 + 18 * len(attrs) + 8 + 18 * len(methods) + 6
        inner = _r(x, y, 190, h, "z4", 4) + _t(x + 95, y + 19, ("«abstract» " if abstract else "") + name, "lb2", size=12)
        yy = y + 28; inner += line(x, yy, x + 190, yy)
        for i, a in enumerate(attrs): inner += _t(x + 8, yy + 15 + i * 18, a, "cd", "start", 11)
        yy += 18 * len(attrs) + 6; inner += line(x, yy, x + 190, yy)
        for i, m in enumerate(methods): inner += _t(x + 8, yy + 15 + i * 18, m, "cd", "start", 11)
        return g(inner, grp=grp, info=info)
    b = cls(240, 10, "Person", ["- name: String", "- email: String"], ["+ getInfo(): String"], "p",
            L("<b>Person</b> (abstract) — hindi direktang ginagawan ng object; pinagmamanahan ng Student at Teacher.", "<b>Person</b> (abstract) — never instantiated directly; Student and Teacher inherit from it."), True)
    b += cls(40, 190, "Student", ["- studentNo: String", "- gpa: double"], ["+ enroll(c: Course)"], "s p sc",
             L("<b>Student</b> — anak ng Person: may name at email na rin.", "<b>Student</b> — a child of Person: it also has a name and email."))
    b += cls(440, 190, "Teacher", ["- employeeNo: String"], ["+ teach(c: Course)"], "t p tc",
             L("<b>Teacher</b> — anak ng Person.", "<b>Teacher</b> — a child of Person."))
    b += cls(240, 330, "Course", ["- code: String", "- units: int"], ["+ addLesson(l: Lesson)"], "c sc tc cl",
             L("<b>Course</b> — may mga Lesson (composition) at mga estudyante (association).", "<b>Course</b> — has Lessons (composition) and students (association)."))
    b += cls(470, 340, "Lesson", ["- title: String"], [], "l cl", L("<b>Lesson</b> — bahagi ng isang Course.", "<b>Lesson</b> — part of one Course."))
    # inheritance
    inh = (path("M135 190 L135 150 L335 150 L335 116", "thin", False) + path("M535 190 L535 150 L335 150", "thin", False) +
           poly("335,100 325,118 345,118", "z4"))
    b += g(inh, grp="p", info=L("<b>Inheritance</b> (tatsulok na walang laman): ang Student at Teacher <i>ay</i> Person.", "<b>Inheritance</b> (hollow triangle): Student and Teacher <i>are</i> Persons."))
    b += g(line(230, 260, 240, 360) + line(135, 266, 240, 370) + _t(160, 300, "*", "lb") + _t(225, 372, "*", "lb") + _t(150, 345, "enrolls", "mt", size=11),
           grp="sc", info=L("<b>Association many-to-many</b>: isang Student, maraming Course; isang Course, maraming Student (* = marami).", "<b>Many-to-many association</b>: one Student, many Courses; one Course, many Students (* = many)."))
    b += g(line(500, 252, 430, 340) + _t(505, 270, "1", "lb") + _t(440, 335, "*", "lb") + _t(480, 300, "teaches", "mt", "start", 11),
           grp="tc", info=L("<b>Association</b>: isang Teacher, maraming Course.", "<b>Association</b>: one Teacher, many Courses."))
    b += g(line(430, 365, 470, 365) + poly("430,365 442,359 454,365 442,371", "fillink") + _t(462, 358, "*", "lb", size=12),
           grp="cl", info=L("<b>Composition</b> (punong diamond): kapag binura ang Course, kasama ang mga Lesson nito.", "<b>Composition</b> (filled diamond): delete the Course and its Lessons go with it."))
    return ix(svg(670, 420, b, "Class diagram"), info=L("I-hover o i-tap ang isang class o linya. <code>-</code> = private, <code>+</code> = public.", "Hover over or tap a class or line. <code>-</code> = private, <code>+</code> = public."))

def activity(en):
    L = (lambda a, b: b if en else a)
    b = (_r(10, 10, 300, 470, "bx", 0) + '<rect x="10" y="10" width="300" height="470" class="thin"/>' + '<rect x="310" y="10" width="300" height="470" class="thin"/>' +
         _t(160, 32, "Student", "lb2") + _t(460, 32, "System", "lb2") + line(10, 44, 610, 44))
    n = lambda k, inner: g(inner, step=k)
    b += n(0, '<circle cx="160" cy="70" r="11" class="fillink"/>')
    b += n(1, _arrow(160, 82, 160, 100) + _r(80, 102, 160, 38, "z4", 16) + _t(160, 126, L("Punan ang form", "Fill in the form"), "cd", size=12))
    b += n(2, _arrow(160, 142, 160, 160) + _r(80, 162, 160, 38, "z4", 16) + _t(160, 186, "Submit", "cd", size=12))
    b += n(3, path("M240 181 L460 181 L460 218") + _r(380, 220, 160, 38, "z4", 16) + _t(460, 244, L("I-validate", "Validate"), "cd", size=12))
    b += n(4, _arrow(460, 260, 460, 276) + diamond(460, 302, 110, 46) + _t(460, 306, L("valid?", "valid?"), "cd", size=12))
    b += n(5, path("M405 302 L160 302 L160 202", "ar a2") + _t(280, 294, L("hindi: ipakita ang errors", "no: show errors"), "mt", size=11))
    b += n(6, _arrow(460, 326, 460, 344) + _r(380, 346, 160, 36, "z4", 16) + _t(460, 369, L("I-save sa database", "Save to the database"), "cd", size=11) +
              _t(472, 340, L("oo", "yes"), "mt", "start", 11))
    b += n(7, line(400, 398, 520, 398, "ln l1") + _arrow(460, 384, 460, 396) + path("M430 400 L430 428") + path("M490 400 L490 428") +
              _r(370, 430, 110, 32, "z3", 14) + _t(425, 451, L("Email", "Email"), "cd", size=11) + _r(490, 430, 110, 32, "z3", 14) + _t(545, 451, "Log", "cd", size=11) +
              _t(530, 394, "fork", "mt", "start", 11))
    b += n(8, path("M370 446 L160 446 L160 470", "ar a1") + '<circle cx="160" cy="470" r="9" class="thin"/><circle cx="160" cy="470" r="5" class="fillink"/>')
    steps = [L("<b>Initial node</b> (itim na bilog): simula.", "<b>Initial node</b> (filled circle): the start."),
             L("<b>Action</b> (rounded rectangle) sa lane ng <b>Student</b>.", "<b>Action</b> (rounded rectangle) in the <b>Student</b> lane."),
             L("Submit — ang susunod na gawain ay lilipat sa ibang lane.", "Submit — the next action moves to another lane."),
             L("Ang <b>System</b> ang nagva-validate. Ang <b>swimlanes</b> ay nagpapakita kung SINO ang gumagawa.", "The <b>System</b> validates. <b>Swimlanes</b> show WHO does each action."),
             L("<b>Decision</b> (diamond).", "<b>Decision</b> (diamond)."),
             L("Kapag hindi valid, babalik sa student para ayusin ang form (loop).", "If it's invalid, it goes back to the student to fix the form (a loop)."),
             L("Kapag valid, ise-save.", "If valid, it's saved."),
             L("<b>Fork</b> (makapal na guhit): sabay na ginagawa ang dalawang gawain.", "<b>Fork</b> (thick bar): two actions happen at the same time."),
             L("<b>Final node</b> (bilog na may tuldok): tapos.", "<b>Final node</b> (circle with a dot): the end.")]
    return ix(svg(620, 490, b, "Activity diagram"), steps)

def sequence(en):
    L = (lambda a, b: b if en else a)
    parts = [("User", 60), ("Browser", 210), ("Server", 370), ("Database", 530)]
    b = ""
    for name, x in parts:
        b += _r(x - 55, 10, 110, 34, "z4" if name != "Database" else "z3", 6) + _t(x, 32, name, "lb2", size=12) + line(x, 46, x, 410, "thin dash")
    msgs = [(60, 210, 80, L("1. I-type ang email at password", "1. Types email and password"), False),
            (210, 370, 120, "2. POST /login", False),
            (370, 530, 160, "3. SELECT * FROM users WHERE email=?", False),
            (530, 370, 200, L("4. user row (may password hash)", "4. user row (with password hash)"), True),
            (370, 370, 240, "5. password_verify()", False),
            (370, 210, 290, "6. 302 Redirect + session cookie", True),
            (210, 370, 330, "7. GET /dashboard", False),
            (370, 210, 370, "8. 200 OK (HTML)", True)]
    for k, (x1, x2, y, lab, ret) in enumerate(msgs):
        if x1 == x2:
            inner = path(f"M{x1} {y-8} L{x1+50} {y-8} L{x1+50} {y+8} L{x1+4} {y+8}") + _t(x1 + 56, y + 4, lab, "cd", "start", 11)
        else:
            inner = _arrow(x1, y, x2 + (-4 if x2 > x1 else 4), y, "ar a2" if ret else "ar a1") + _t((x1 + x2) / 2, y - 7, lab, "cd", size=11)
        b += g(inner, step=k)
    steps = [L("Ang user ay nagta-type sa browser. Bawat kahon sa itaas ay isang <b>participant</b>; ang putol-putol na linya ay <b>lifeline</b> (oras pababa).",
               "The user types into the browser. Each box at the top is a <b>participant</b>; the dashed line is its <b>lifeline</b> (time flows down)."),
             L("Ang browser ay nagpapadala ng request sa server (solid na arrow = tawag/mensahe).", "The browser sends a request to the server (solid arrow = a call/message)."),
             L("Ang server ay nagtatanong sa database.", "The server queries the database."),
             L("Bumabalik ang sagot (putol-putol na arrow = <b>return</b>).", "The answer comes back (dashed arrow = <b>return</b>)."),
             L("<b>Self-message</b>: ang server ang tumatawag sa sarili nitong function.", "<b>Self-message</b>: the server calls one of its own functions."),
             L("Tama ang password, kaya nire-redirect at binibigyan ng session.", "The password is correct, so it redirects and sets a session."),
             L("Awtomatikong sinusunod ng browser ang redirect.", "The browser follows the redirect automatically."),
             L("Ipinapakita ang dashboard. Basahin ang sequence diagram mula <b>itaas pababa</b>.", "The dashboard is shown. Read a sequence diagram from <b>top to bottom</b>.")]
    return ix(svg(640, 420, b, "Sequence diagram"), steps)

def dfd(en):
    L = (lambda a, b: b if en else a)
    def ext(x, y, lab):
        return _r(x, y, 120, 46, "z2", 2) + _t(x + 60, y + 28, lab, "lb2", size=12)
    def proc(cx, cy, r, num, lab):
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" class="z4"/>' + _t(cx, cy - 6, num, "mt", size=11) + _t(cx, cy + 12, lab, "lb2", size=12)
    def store(x, y, lab):
        return (line(x, y, x + 150, y) + line(x, y + 30, x + 150, y + 30) + line(x + 36, y, x + 36, y + 30) +
                _t(x + 18, y + 20, lab.split()[0], "mt", size=11) + _t(x + 93, y + 20, " ".join(lab.split()[1:]), "cd", size=12))
    lvl0 = (ext(20, 160, "Student") + ext(520, 160, "Librarian") + proc(330, 183, 70, "0", "Library System") +
            _arrow(140, 172, 258, 172) + _t(200, 164, L("request", "request"), "mt", size=11) +
            _arrow(258, 196, 142, 196, "ar a2") + _t(200, 214, L("resibo, due date", "receipt, due date"), "mt", size=11) +
            _arrow(518, 172, 402, 172) + _t(460, 164, L("bagong libro", "new books"), "mt", size=11) +
            _arrow(402, 196, 518, 196, "ar a2") + _t(460, 214, "reports", "mt", size=11))
    lvl1 = (ext(10, 40, "Student") + ext(520, 40, "Librarian") +
            proc(170, 200, 50, "1.0", L("Humiram", "Borrow")) + proc(330, 90, 50, "2.0", L("Magbalik", "Return")) + proc(480, 210, 50, "3.0", "Reports") +
            store(90, 320, "D1 Books") + store(320, 320, "D2 Loans") +
            _arrow(70, 88, 140, 158) + _t(80, 130, "book id", "mt", "end", 11) +
            _arrow(130, 64, 280, 82) + _t(205, 64, "book id", "mt", size=11) +
            _arrow(170, 252, 170, 316) + _t(176, 290, L("tingnan", "check"), "mt", "start", 11) +
            _arrow(205, 238, 340, 316) + _t(290, 270, "loan", "mt", "start", 11) +
            _arrow(350, 142, 390, 316, "ar a2") + _t(380, 230, L("update", "update"), "mt", "start", 11) +
            _arrow(440, 318, 470, 262) +
            _arrow(520, 160, 572, 88, "ar a2") + _t(560, 140, "reports", "mt", "start", 11))
    b = g(lvl0, only="0") + g(lvl1, only="1,2")
    b += g(_t(330, 400, L("Data store (D1, D2) — ang open-ended na rectangle", "Data store (D1, D2) — the open-ended rectangle"), "mt", size=12), step=2)
    steps = [L("<b>Context diagram (Level 0)</b>: ang buong system ay iisang bilog. Ipinapakita lang kung sino ang nakikipag-usap dito at anong data ang pumapasok/lumalabas.",
               "<b>Context diagram (Level 0)</b>: the whole system is one circle. It only shows who talks to it and what data goes in and out."),
             L("<b>Level 1</b>: binubuksan ang bilog — makikita ang mga pangunahing proseso (1.0, 2.0, 3.0).", "<b>Level 1</b>: the circle is opened up — showing the main processes (1.0, 2.0, 3.0)."),
             L("Lumalabas ang <b>data stores</b> (D1, D2). Patakaran: ang data ay laging dumadaan sa isang proseso; walang arrow na direkta mula entity papunta sa data store.",
               "<b>Data stores</b> (D1, D2) appear. Rule: data always passes through a process; no arrow goes straight from an entity to a data store.")]
    return ix(svg(670, 415, b, "Data flow diagram"), steps)

def architecture(en):
    L = (lambda a, b: b if en else a)
    def node(x, y, w, h, lab, sub, cls, grp, info):
        return g(_r(x, y, w, h, cls, 10) + _t(x + w / 2, y + h / 2 - 2, lab, "lb2", size=12) + _t(x + w / 2, y + h / 2 + 15, sub, "mt", size=11), grp=grp, info=info)
    b = (node(10, 40, 120, 54, "📱 Phone", "browser / app", "z4", "c", L("<b>Clients</b> — ang mga device ng users. Wala rito ang data; nagpapadala lang sila ng request.", "<b>Clients</b> — the users' devices. No data lives here; they just send requests.")) +
         node(10, 150, 120, 54, "💻 Laptop", "browser", "z4", "c", L("<b>Clients</b> — kahit ilang device ay puwedeng kumonekta.", "<b>Clients</b> — any number of devices can connect.")) +
         node(170, 95, 110, 54, "🌐 Internet", "HTTPS", "z1", "c n", L("<b>Network</b> — dapat naka-HTTPS para naka-encrypt ang data.", "<b>Network</b> — use HTTPS so data is encrypted.")) +
         node(320, 95, 120, 54, "🛡 Firewall", L("ports 80/443 lang", "ports 80/443 only"), "z2", "n w", L("<b>Firewall</b> — pinapapasok lang ang kailangang ports.", "<b>Firewall</b> — lets in only the ports that are needed.")) +
         node(480, 40, 170, 54, "Web server", "Nginx + PHP / Node", "z4", "w d", L("<b>Application tier</b> — dito tumatakbo ang code mo (logic).", "<b>Application tier</b> — where your code runs (the logic).")) +
         node(480, 160, 170, 54, "🗄 Database", "MySQL / PostgreSQL", "z3", "d b", L("<b>Data tier</b> — dito nakaimbak ang data. Hindi ito direktang naaabot mula sa internet.", "<b>Data tier</b> — where the data is stored. It's never reachable straight from the internet.")) +
         node(480, 270, 170, 46, "💾 Backup", L("araw-araw, ibang lugar", "daily, off-site"), "z1", "b", L("<b>Backup</b> — kopya ng database sa ibang lugar; i-test ang restore!", "<b>Backup</b> — a copy of the database somewhere else; test the restore!")))
    b += (g(_arrow(132, 67, 168, 112) + _arrow(132, 177, 168, 132), grp="c") + g(_arrow(282, 122, 318, 122), grp="n") +
          g(_arrow(442, 112, 478, 75), grp="w") + g(_arrow(565, 96, 565, 158), grp="d") + g(_arrow(565, 216, 565, 268, "ar a2"), grp="b"))
    b += _t(70, 250, L("Presentation", "Presentation"), "mt", size=11) + _t(565, 25, L("Application", "Application"), "mt", size=11) + _t(420, 190, L("Data", "Data"), "mt", "end", 11)
    return ix(svg(660, 330, b, "System architecture"), info=L("I-hover o i-tap ang bawat bahagi. Ito ang karaniwang <b>3-tier architecture</b>: presentation → application → data.", "Hover over or tap each part. This is the common <b>3-tier architecture</b>: presentation → application → data."))

def buildup(en):
    L = (lambda a, b: b if en else a)
    b = (g(_r(20, 60, 140, 60, "z4", 10) + _t(90, 95, L("Problema", "Problem"), "lb2"), step=0) +
         g(_arrow(162, 90, 218, 90) + _r(220, 60, 140, 60, "z2", 10) + _t(290, 95, L("Ang system", "The system"), "lb2"), step=1) +
         g(_arrow(362, 90, 418, 90) + _r(420, 60, 140, 60, "z3", 10) + _t(490, 95, L("Resulta", "Result"), "lb2"), step=2) +
         g(_t(290, 160, L("“Mula 2 oras na pila → 10 minuto”", "“From a 2-hour queue → 10 minutes”"), "lb", size=14), step=3))
    steps = [L("Slide 1: ipakita muna ang <b>problema</b> lang. Pag-usapan ito bago magpatuloy.", "Slide 1: show only the <b>problem</b> first. Talk about it before moving on."),
             L("Click: idagdag ang <b>solusyon</b>. Nakatutok ang audience sa bagong bahagi.", "Click: add the <b>solution</b>. The audience focuses on the new part."),
             L("Click: ang <b>resulta</b>.", "Click: the <b>result</b>."),
             L("Click: ang isang mensaheng dapat tandaan. Ito ang tinatawag na <b>progressive disclosure</b> (paunti-unting paglabas).", "Click: the one message to remember. This is called <b>progressive disclosure</b>.")]
    return ix(svg(580, 190, b, "Build-up presentation"), steps)

def svg_wrap(svg_html):
    return f'\n\n<div class="dgfig">{svg_html}</div>\n\n'

# ------------------------------------------------------------------ lessons
def B(title, title_en, tl, en, ex=None, cheat=False):
    d = dict(title=title, title_en=title_en, body=tl, body_en=en)
    if ex: d["ex"] = ex
    if cheat: d["cheat"] = True
    return d

def T(f):
    return f(False)
def E(f):
    return f(True)

PANES = [
dict(tab="Start Here", kind="other", track=False, number=False, lessons=[
B("Bakit gumagawa ng diagram, at alin ang gagamitin", "Why we draw diagrams, and which one to use", f"""
Ang diagram ay **larawan ng isang ideya**: daloy ng program, istruktura ng database, o kung paano nag-uusap ang mga bahagi ng system. Mas mabilis itong maintindihan kaysa sa mahabang paliwanag, kaya hinihingi ito sa mga project, thesis/capstone, at sa trabaho.

| Gusto mong ipakita | Diagram | Section |
|---|---|---|
| Hakbang-hakbang na logic ng isang program | **Flowchart**, pseudocode | Basics |
| Hitsura ng screen bago i-code | **Wireframe** | Basics |
| Mga table ng database at relasyon nila | **ERD** | Mas malalim |
| Sino ang gagamit ng system at para saan | **Use case diagram** (UML) | Mas malalim |
| Mga class at relasyon sa OOP | **Class diagram** (UML) | Mas malalim |
| Proseso na may desisyon at maraming tao | **Activity diagram** (UML) | Mas malalim |
| Pagkakasunod ng mensahe sa pagitan ng mga bahagi | **Sequence diagram** (UML) | Advanced |
| Paano dumadaloy ang data sa system | **DFD** (context, level 1) | Advanced |
| Servers, database, network | **System architecture** | Advanced |

### Mga tool na gumagana offline
| Tool | Para saan | Offline? |
|---|---|---|
| **Papel at lapis** | unang draft, brainstorming | ✅ |
| **draw.io (diagrams.net) desktop** | lahat ng diagram dito; drag-and-drop; export PNG/SVG/PDF | ✅ (i-download ang desktop app) |
| **VS Code + extensions** | Mermaid / PlantUML: diagram na isinusulat bilang text | ✅ (pagkatapos i-install) |
| **PowerPoint / LibreOffice Impress** | pag-present at animation | ✅ |
| **Canva, Lucidchart, Figma** | magaganda pero online | ❌ (kailangan ng internet) |

> Sa guide na ito, **interactive** ang mga diagram: pindutin ang **▶** para makita ang daloy nang hakbang-hakbang, o i-hover/i-tap ang mga bahagi para sa paliwanag.
""", f"""
A diagram is **a picture of an idea**: a program's flow, a database's structure, or how the parts of a system talk to each other. It's faster to understand than a long explanation, which is why it's required in projects, theses/capstones, and at work.

| You want to show | Diagram | Section |
|---|---|---|
| A program's step-by-step logic | **Flowchart**, pseudocode | Basics |
| What a screen looks like before coding | **Wireframe** | Basics |
| Database tables and how they relate | **ERD** | Going deeper |
| Who uses the system and for what | **Use case diagram** (UML) | Going deeper |
| Classes and their relationships in OOP | **Class diagram** (UML) | Going deeper |
| A process with decisions and several people | **Activity diagram** (UML) | Going deeper |
| The order of messages between parts | **Sequence diagram** (UML) | Advanced |
| How data flows through a system | **DFD** (context, level 1) | Advanced |
| Servers, databases, networks | **System architecture** | Advanced |

### Tools that work offline
| Tool | For | Offline? |
|---|---|---|
| **Pen and paper** | first drafts, brainstorming | ✅ |
| **draw.io (diagrams.net) desktop** | every diagram here; drag-and-drop; export PNG/SVG/PDF | ✅ (download the desktop app) |
| **VS Code + extensions** | Mermaid / PlantUML: diagrams written as text | ✅ (after installing) |
| **PowerPoint / LibreOffice Impress** | presenting and animation | ✅ |
| **Canva, Lucidchart, Figma** | nice, but online | ❌ (needs internet) |

> In this guide the diagrams are **interactive**: press **▶** to see the flow step by step, or hover over/tap parts for an explanation.
"""),
B("Mga patakaran ng malinaw na diagram", "Rules for a clear diagram", """
Pareho ang mga patakarang ito kahit anong uri ng diagram:

1. **Isang layunin bawat diagram.** Kung masyadong marami, hatiin sa dalawa (hal. Level 0 at Level 1 ng DFD).
2. **Iisang direksyon ng daloy**: itaas → ibaba o kaliwa → kanan. Iwasan ang mga linyang nagkakapatong-patong.
3. **Pare-parehong hugis at laki** para sa parehong uri ng bagay. Sundin ang standard na simbolo (hindi imbento).
4. **Maiikling label** na pandiwa para sa gawain ("Compute average"), pangngalan para sa bagay ("Student").
5. **Kaunting kulay, may ibig sabihin.** Hal. berde = tapos/success, pula = error. Lagyan ng **legend** kung kailangan.
6. **Puwang (whitespace).** Huwag siksikin; gamitin ang *Align* at *Distribute* sa draw.io.
7. **Pamagat at petsa/bersyon**, lalo na sa documentation.
8. **7 ± 2**: kung lampas ~9 na kahon sa iisang view, nahihirapan nang sumunod ang tao.

### Workflow na gumagana
1. **I-sketch sa papel** — mabilis at walang pressure.
2. **Ipakita sa iba** at tanungin: "Naiintindihan mo ba nang walang paliwanag ko?"
3. **Gawin nang malinis** sa draw.io o bilang Mermaid code.
4. **I-export** bilang PNG (para sa slides/Word) o SVG/PDF (malinaw kahit i-zoom).
""", """
These rules apply to every kind of diagram:

1. **One purpose per diagram.** If there's too much, split it (e.g. a DFD's Level 0 and Level 1).
2. **One direction of flow**: top → bottom or left → right. Avoid crossing lines.
3. **Consistent shapes and sizes** for the same kind of thing. Follow the standard symbols (don't invent them).
4. **Short labels**: verbs for actions ("Compute average"), nouns for things ("Student").
5. **Few colors, with meaning.** E.g. green = done/success, red = error. Add a **legend** if needed.
6. **Whitespace.** Don't cram; use *Align* and *Distribute* in draw.io.
7. **A title and a date/version**, especially in documentation.
8. **7 ± 2**: past ~9 boxes in one view, people struggle to follow.

### A workflow that works
1. **Sketch it on paper** — fast and pressure-free.
2. **Show it to someone** and ask: "Do you understand it without my explanation?"
3. **Make it clean** in draw.io or as Mermaid code.
4. **Export** as PNG (for slides/Word) or SVG/PDF (sharp at any zoom).
"""),
]),

dict(tab="Easy", kind="easy", lessons=[
B("Flowchart", "Flowcharts", f"""
Ang **flowchart** ay larawan ng mga hakbang ng isang program o proseso. Ito ang madalas hinihingi bago mag-code.

### Mga simbolo
{svg_wrap(flow_symbols(False))}

### Halimbawa (pindutin ang ▶)
**Problema:** basahin ang tatlong grade, kunin ang average, at sabihin kung pasado (75 pataas).
{T(flow_grade)}

### Paano gumawa, hakbang-hakbang
1. Isulat ang **input** at **output** ng problema.
2. Ilista ang mga hakbang sa pagitan (ito ang mga **process**).
3. Hanapin ang mga **tanong** (oo/hindi) — ito ang mga **decision**.
4. Iguhit mula **Start** hanggang **End**, itaas pababa.
5. **I-trace** gamit ang sample na value (tingnan ang susunod na section) para matiyak na tama.

### Mga patakaran
- Iisang **Start** at iisang **End** (o malinaw na ilang End kung kailangan).
- Ang **decision** ay laging may **dalawang labasan** na may label (Oo/Hindi, True/False).
- Bawat arrow ay may direksyon; iwasan ang linyang walang pupuntahan.
- Kapag masyadong mahaba, gumamit ng **connector** (bilog na may letra) o **predefined process** (function).

### Sa draw.io
1. Buksan ang draw.io → **Blank Diagram**. Sa kaliwa, piliin ang shape library na **Flowchart**.
2. I-drag ang mga shape; i-double-click para mag-type.
3. Itapat ang mouse sa shape at i-drag ang maliit na **asul na arrow** para gumawa ng konektadong linya.
4. **Arrange → Align / Distribute** para pantay-pantay.
5. **File → Export as → PNG** (lagyan ng check ang *Transparent background* kung para sa slides).

### Bilang text (Mermaid)
```mermaid
flowchart TD
    A([Start]) --> B[/Input g1, g2, g3/]
    B --> C[avg = g1+g2+g3 / 3]
    C --> D{{avg >= 75?}}
    D -- Yes --> E[/Output Passed/]
    D -- No --> F[/Output Failed/]
    E --> G([End])
    F --> G
```
""", f"""
A **flowchart** is a picture of the steps of a program or process. It's often required before coding.

### The symbols
{svg_wrap(flow_symbols(True))}

### Example (press ▶)
**Problem:** read three grades, compute the average, and say whether it's passing (75 and up).
{E(flow_grade)}

### How to make one, step by step
1. Write down the problem's **input** and **output**.
2. List the steps in between (these are the **processes**).
3. Find the **questions** (yes/no) — these are the **decisions**.
4. Draw from **Start** to **End**, top to bottom.
5. **Trace** it with sample values (see the next section) to make sure it's right.

### Rules
- One **Start** and one **End** (or clearly several Ends if needed).
- A **decision** always has **two labeled exits** (Yes/No, True/False).
- Every arrow has a direction; avoid lines that lead nowhere.
- When it gets too long, use a **connector** (a lettered circle) or a **predefined process** (a function).

### In draw.io
1. Open draw.io → **Blank Diagram**. On the left, choose the **Flowchart** shape library.
2. Drag shapes in; double-click to type.
3. Hover over a shape and drag the small **blue arrow** to create a connected line.
4. **Arrange → Align / Distribute** to even things out.
5. **File → Export as → PNG** (tick *Transparent background* for slides).

### As text (Mermaid)
```mermaid
flowchart TD
    A([Start]) --> B[/Input g1, g2, g3/]
    B --> C[avg = g1+g2+g3 / 3]
    C --> D{{avg >= 75?}}
    D -- Yes --> E[/Output Passed/]
    D -- No --> F[/Output Failed/]
    E --> G([End])
    F --> G
```
"""),
B("Pseudocode at trace table", "Pseudocode and trace tables", f"""
Ang **pseudocode** ay steps na nakasulat sa simpleng English/Tagalog na parang code, pero walang mahigpit na syntax. Ang **trace table** ay paraan ng pag-check kung tama ang logic: sinusundan mo ang bawat hakbang at isinusulat ang value ng bawat variable.

### Pseudocode
```text
START
    INPUT N
    SET sum TO 0
    SET i TO 1
    WHILE i <= N
        SET sum TO sum + i
        SET i TO i + 1
    END WHILE
    OUTPUT sum
END
```

| Keyword | Gamit |
|---|---|
| `INPUT` / `OUTPUT` (o `READ` / `PRINT`) | pagkuha at pagpapakita ng data |
| `SET x TO ...` | pag-assign |
| `IF ... THEN ... ELSE ... END IF` | desisyon |
| `WHILE ... END WHILE`, `FOR i FROM 1 TO N` | pag-ulit |
| `FUNCTION name(params) ... RETURN` | function |

### Flowchart + trace table (pindutin ang ▶)
Sundan kung paano nagbabago ang `i` at `sum` kapag **N = 3**:
{T(trace_loop)}

### Bakit mahalaga ang trace table
- Nakikita mo ang **off-by-one** na mali (hal. `<` vs `<=`) bago pa mag-code.
- Ito mismo ang ginagawa ng **debugger** — kaya mas madali mong mauunawaan ang debugging.
- Sa exams, madalas itanong: "Ano ang output kapag N = 5?" — trace table ang sagot.

### Pagsasalin sa code (Python)
```python
n = int(input("N: "))
total, i = 0, 1
while i <= n:
    total += i
    i += 1
print(total)
```
""", f"""
**Pseudocode** is steps written in plain English (or any language) that look like code but have no strict syntax. A **trace table** is how you check the logic: you follow every step and write down each variable's value.

### Pseudocode
```text
START
    INPUT N
    SET sum TO 0
    SET i TO 1
    WHILE i <= N
        SET sum TO sum + i
        SET i TO i + 1
    END WHILE
    OUTPUT sum
END
```

| Keyword | Use |
|---|---|
| `INPUT` / `OUTPUT` (or `READ` / `PRINT`) | getting and showing data |
| `SET x TO ...` | assignment |
| `IF ... THEN ... ELSE ... END IF` | a decision |
| `WHILE ... END WHILE`, `FOR i FROM 1 TO N` | repetition |
| `FUNCTION name(params) ... RETURN` | a function |

### Flowchart + trace table (press ▶)
Follow how `i` and `sum` change when **N = 3**:
{E(trace_loop)}

### Why trace tables matter
- You catch **off-by-one** mistakes (e.g. `<` vs `<=`) before coding.
- It's exactly what a **debugger** does — so debugging becomes easier to understand.
- Exams often ask: "What's the output when N = 5?" — a trace table is the answer.

### Turning it into code (Python)
```python
n = int(input("N: "))
total, i = 0, 1
while i <= n:
    total += i
    i += 1
print(total)
```
"""),
B("Wireframes", "Wireframes", f"""
Ang **wireframe** ay simpleng "plano" ng isang screen: kung saan ang mga button, input, larawan at text — **walang kulay o disenyo pa**. Ginagawa ito bago mag-code o bago gumawa ng magandang design, para madaling baguhin.

{T(wireframe)}

### Mga karaniwang simbolo
- **Kahon na may X** = larawan o icon.
- **Guhit-guhit** = text (hindi pa mahalaga ang eksaktong salita).
- **Kahon na may label** = button o input.
- **Numero** = annotation; ipinapaliwanag sa gilid ang bawat bahagi.

### Antas ng detalye
| Uri | Itsura | Kailan |
|---|---|---|
| **Low-fidelity** | sketch sa papel, gray boxes | simula: mabilis na pagsubok ng ideya |
| **Mid-fidelity** | malinis na boxes, totoong labels | bago mag-code; para sa feedback |
| **High-fidelity / mockup** | may kulay, font, totoong larawan | huling disenyo (hal. sa Figma) |

### Paano gumawa
1. Ilista ang **mga screen** (Login, Dashboard, Add Student…).
2. Sa bawat screen, isulat kung **ano ang pangunahing gagawin** ng user doon.
3. I-sketch ang layout: header, navigation, laman, footer.
4. Gawin muna para sa **phone**, tapos desktop.
5. Sa draw.io: gamitin ang shape library na **Mockups** o **Android/iOS**. Puwede ring gumawa ng "clickable" na prototype gamit ang links sa pagitan ng pages.
""", f"""
A **wireframe** is a simple "blueprint" of a screen: where the buttons, inputs, images and text go — **no colors or styling yet**. It's done before coding or before a polished design, so it's easy to change.

{E(wireframe)}

### Common symbols
- **A box with an X** = an image or icon.
- **Lines** = text (the exact words don't matter yet).
- **A labeled box** = a button or input.
- **Numbers** = annotations; each part is explained on the side.

### Levels of detail
| Type | Looks like | When |
|---|---|---|
| **Low-fidelity** | a paper sketch, gray boxes | early: quickly testing ideas |
| **Mid-fidelity** | clean boxes, real labels | before coding; for feedback |
| **High-fidelity / mockup** | colors, fonts, real images | the final design (e.g. in Figma) |

### How to make one
1. List the **screens** (Login, Dashboard, Add Student…).
2. For each screen, write down **the main thing** the user does there.
3. Sketch the layout: header, navigation, content, footer.
4. Do the **phone** version first, then desktop.
5. In draw.io: use the **Mockups** or **Android/iOS** shape libraries. You can even make a "clickable" prototype with links between pages.
"""),
]),

dict(tab="Intermediate", kind="intermediate", lessons=[
B("ERD: Entity-Relationship Diagram", "ERD: Entity-Relationship Diagrams", f"""
Ang **ERD** ay larawan ng database: ang mga **entity** (magiging tables), ang kanilang **attributes** (columns), at ang **relationships** sa pagitan nila.

{T(erd)}

### Cardinality (Crow's foot notation)
{svg_wrap(crow_legend(False))}

Basahin ang relationship sa **dalawang direksyon**:
- "Ang isang **Student** ay may **zero o maraming** Enrollment."
- "Ang bawat **Enrollment** ay para sa **eksaktong isang** Student."

### Paano gumawa mula sa requirements
1. Basahin ang kuwento ng system at **salungguhitan ang mga pangngalan** (student, subject, teacher, grade) — mga kandidato sila para sa entity.
2. Para sa bawat entity, ilista ang **attributes**, at pumili ng **primary key** (karaniwang `id`).
3. Hanapin ang **mga pandiwa** sa pagitan nila ("nag-e-enroll", "nagtuturo") — ito ang relationships.
4. Tukuyin ang **cardinality**: 1–1, 1–many, many–many.
5. Ang **many-to-many** ay laging nagiging **bagong table** sa gitna (hal. `ENROLLMENT`) na may dalawang foreign key.
6. Ilagay ang **foreign key** sa panig ng "many".

### Mula ERD papuntang SQL
```sql
CREATE TABLE teacher (teacher_id INTEGER PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE subject (
    subject_id INTEGER PRIMARY KEY,
    code TEXT UNIQUE NOT NULL,
    title TEXT,
    teacher_id INTEGER REFERENCES teacher(teacher_id)
);
CREATE TABLE student (student_id INTEGER PRIMARY KEY, name TEXT, email TEXT, course TEXT);
CREATE TABLE enrollment (
    enroll_id INTEGER PRIMARY KEY,
    student_id INTEGER REFERENCES student(student_id),
    subject_id INTEGER REFERENCES subject(subject_id),
    grade REAL
);
```

### Bilang text (Mermaid)
```mermaid
erDiagram
    STUDENT ||--o{{ ENROLLMENT : has
    SUBJECT ||--o{{ ENROLLMENT : has
    TEACHER ||--o{{ SUBJECT : teaches
    STUDENT {{
        int student_id PK
        string name
        string email
    }}
    ENROLLMENT {{
        int enroll_id PK
        int student_id FK
        int subject_id FK
        float grade
    }}
```
- Sa **draw.io**: shape library na **Entity Relation**; ang mga linya ay may "ER" arrow styles (crow's foot) sa *Format → Line → Line end*.
- Iba pang notation: **Chen** (diamond para sa relationship, oval para sa attributes) — madalas sa libro. Ang crow's foot ang mas karaniwan sa trabaho.
""", f"""
An **ERD** is a picture of a database: the **entities** (future tables), their **attributes** (columns), and the **relationships** between them.

{E(erd)}

### Cardinality (Crow's foot notation)
{svg_wrap(crow_legend(True))}

Read a relationship in **both directions**:
- "One **Student** has **zero or many** Enrollments."
- "Each **Enrollment** belongs to **exactly one** Student."

### How to build one from requirements
1. Read the system's story and **underline the nouns** (student, subject, teacher, grade) — they're entity candidates.
2. For each entity, list its **attributes** and pick a **primary key** (usually `id`).
3. Find the **verbs** between them ("enrolls in", "teaches") — these are relationships.
4. Decide the **cardinality**: 1–1, 1–many, many–many.
5. A **many-to-many** always becomes **a new table** in the middle (e.g. `ENROLLMENT`) with two foreign keys.
6. Put the **foreign key** on the "many" side.

### From ERD to SQL
```sql
CREATE TABLE teacher (teacher_id INTEGER PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE subject (
    subject_id INTEGER PRIMARY KEY,
    code TEXT UNIQUE NOT NULL,
    title TEXT,
    teacher_id INTEGER REFERENCES teacher(teacher_id)
);
CREATE TABLE student (student_id INTEGER PRIMARY KEY, name TEXT, email TEXT, course TEXT);
CREATE TABLE enrollment (
    enroll_id INTEGER PRIMARY KEY,
    student_id INTEGER REFERENCES student(student_id),
    subject_id INTEGER REFERENCES subject(subject_id),
    grade REAL
);
```

### As text (Mermaid)
```mermaid
erDiagram
    STUDENT ||--o{{ ENROLLMENT : has
    SUBJECT ||--o{{ ENROLLMENT : has
    TEACHER ||--o{{ SUBJECT : teaches
    STUDENT {{
        int student_id PK
        string name
        string email
    }}
    ENROLLMENT {{
        int enroll_id PK
        int student_id FK
        int subject_id FK
        float grade
    }}
```
- In **draw.io**: the **Entity Relation** shape library; lines have "ER" arrow styles (crow's foot) under *Format → Line → Line end*.
- Another notation: **Chen** (diamonds for relationships, ovals for attributes) — common in textbooks. Crow's foot is more common at work.
"""),
B("Use case diagram", "Use case diagrams", f"""
Ang **use case diagram** (UML) ay sumasagot sa: **Sino** ang gagamit ng system, at **ano** ang magagawa nila? Ito kadalasan ang unang diagram sa capstone/SAD documentation.

{T(usecase)}

| Bahagi | Hugis | Ibig sabihin |
|---|---|---|
| **Actor** | stick figure | tao o ibang system na gumagamit nito (labas ng system) |
| **Use case** | oval | isang layunin ng user (pandiwa + pangngalan: "Borrow a book") |
| **System boundary** | malaking kahon | ang hangganan ng system mo |
| **Association** | linya | ginagamit ng actor ang use case |
| **«include»** | putol-putol na arrow | laging kasama (hal. kailangang mag-login) |
| **«extend»** | putol-putol na arrow | minsan lang, may kondisyon (hal. "Pay fine" kapag late) |

### Paano gumawa
1. Ilista ang **actors**: sino ang gumagamit? (student, librarian, admin, payment system)
2. Para sa bawat actor, ilista ang **mga layunin** nila — iyon ang use cases.
3. Iguhit ang boundary, ilagay ang use cases sa loob at actors sa labas.
4. Ikonekta, at idagdag ang «include»/«extend» kung kailangan lang.
5. Para sa bawat use case, puwedeng magsulat ng **use case description** (actor, precondition, main flow, alternate flow).

### Bilang text (PlantUML)
```plantuml
@startuml
left to right direction
actor Student
actor Librarian
rectangle "Library System" {{
  usecase "Search books" as UC1
  usecase "Borrow a book" as UC2
  usecase "Manage books" as UC3
  usecase "Log in" as UC4
}}
Student --> UC1
Student --> UC2
Librarian --> UC1
Librarian --> UC3
UC2 ..> UC4 : <<include>>
UC3 ..> UC4 : <<include>>
@enduml
```
""", f"""
A **use case diagram** (UML) answers: **Who** will use the system, and **what** can they do? It's usually the first diagram in capstone/SAD documentation.

{E(usecase)}

| Part | Shape | Meaning |
|---|---|---|
| **Actor** | stick figure | a person or another system that uses it (outside the system) |
| **Use case** | oval | one user goal (verb + noun: "Borrow a book") |
| **System boundary** | big box | the edge of your system |
| **Association** | line | the actor uses the use case |
| **«include»** | dashed arrow | always included (e.g. you must log in) |
| **«extend»** | dashed arrow | only sometimes, with a condition (e.g. "Pay fine" when late) |

### How to make one
1. List the **actors**: who uses it? (student, librarian, admin, payment system)
2. For each actor, list their **goals** — those are the use cases.
3. Draw the boundary, put the use cases inside and the actors outside.
4. Connect them, and add «include»/«extend» only where needed.
5. For each use case, you can write a **use case description** (actor, precondition, main flow, alternate flow).

### As text (PlantUML)
```plantuml
@startuml
left to right direction
actor Student
actor Librarian
rectangle "Library System" {{
  usecase "Search books" as UC1
  usecase "Borrow a book" as UC2
  usecase "Manage books" as UC3
  usecase "Log in" as UC4
}}
Student --> UC1
Student --> UC2
Librarian --> UC1
Librarian --> UC3
UC2 ..> UC4 : <<include>>
UC3 ..> UC4 : <<include>>
@enduml
```
"""),
B("Class diagram", "Class diagrams", f"""
Ang **class diagram** (UML) ay larawan ng mga class sa OOP: ang kanilang **fields**, **methods**, at **relasyon**. Direkta itong nagiging code sa Java, C#, Python, at iba pa.

{T(class_diagram)}

### Ang kahon ng class
```text
┌──────────────────────┐
│ Student              │  <- pangalan
├──────────────────────┤
│ - studentNo: String  │  <- fields (attributes)
│ - gpa: double        │
├──────────────────────┤
│ + enroll(c: Course)  │  <- methods
└──────────────────────┘
```
`+` public · `-` private · `#` protected · ang *italic* o «abstract» = abstract.

### Mga relasyon
| Relasyon | Itsura | Ibig sabihin | Sa code |
|---|---|---|---|
| **Inheritance** | ▷ (hollow na tatsulok) | "ay isang" (Student *ay* Person) | `extends` / `:` |
| **Implementation** | ▷ na putol-putol | nag-i-implement ng interface | `implements` |
| **Association** | linya | "may kaugnayan" | field na reference |
| **Aggregation** | ◇ (hollow diamond) | "may" pero puwedeng mag-isa | list ng objects na galing sa labas |
| **Composition** | ◆ (puno) | "binubuo ng"; sabay na nawawala | objects na ginawa sa loob |

Ang mga numero sa dulo ng linya (`1`, `*`, `0..1`) ay **multiplicity** — parang cardinality sa ERD.

### Bilang text (Mermaid)
```mermaid
classDiagram
    class Person {{
        <<abstract>>
        -String name
        +getInfo() String
    }}
    class Student {{
        -String studentNo
        +enroll(Course c)
    }}
    Person <|-- Student
    Person <|-- Teacher
    Teacher "1" --> "*" Course : teaches
    Course "1" *-- "*" Lesson
```
""", f"""
A **class diagram** (UML) is a picture of the classes in OOP: their **fields**, **methods** and **relationships**. It maps straight to code in Java, C#, Python and others.

{E(class_diagram)}

### The class box
```text
┌──────────────────────┐
│ Student              │  <- name
├──────────────────────┤
│ - studentNo: String  │  <- fields (attributes)
│ - gpa: double        │
├──────────────────────┤
│ + enroll(c: Course)  │  <- methods
└──────────────────────┘
```
`+` public · `-` private · `#` protected · *italic* or «abstract» = abstract.

### Relationships
| Relationship | Looks like | Meaning | In code |
|---|---|---|---|
| **Inheritance** | ▷ (hollow triangle) | "is a" (Student *is a* Person) | `extends` / `:` |
| **Implementation** | dashed ▷ | implements an interface | `implements` |
| **Association** | line | "is related to" | a field holding a reference |
| **Aggregation** | ◇ (hollow diamond) | "has", but the parts can live alone | a list of objects from outside |
| **Composition** | ◆ (filled) | "is made of"; they disappear together | objects created inside |

The numbers at the ends of a line (`1`, `*`, `0..1`) are **multiplicity** — like cardinality in an ERD.

### As text (Mermaid)
```mermaid
classDiagram
    class Person {{
        <<abstract>>
        -String name
        +getInfo() String
    }}
    class Student {{
        -String studentNo
        +enroll(Course c)
    }}
    Person <|-- Student
    Person <|-- Teacher
    Teacher "1" --> "*" Course : teaches
    Course "1" *-- "*" Lesson
```
"""),
B("Activity diagram", "Activity diagrams", f"""
Ang **activity diagram** (UML) ay parang flowchart na mas malakas: may **swimlanes** (sino ang gumagawa), **sabay na gawain** (fork/join), at standard na simbolo ng UML. Bagay ito sa business process at sa daloy ng isang use case.

{T(activity)}

| Simbolo | Ibig sabihin |
|---|---|
| ● | initial node (simula) |
| ◉ | final node (wakas) |
| Rounded rectangle | action |
| ◇ | decision / merge |
| Makapal na guhit | fork (hati sa sabay na gawain) / join (paghihintay sa lahat) |
| Swimlane (column) | kung sino ang gumagawa |

### Activity diagram vs flowchart
- Ang **flowchart** ay para sa **logic ng program** (variables, loops).
- Ang **activity diagram** ay para sa **proseso ng tao at system** (sino ang gumagawa ng ano, ano ang sabay).

### Bilang text (PlantUML)
```plantuml
@startuml
|Student|
start
:Fill in the form;
:Submit;
|System|
:Validate;
if (valid?) then (yes)
  :Save to the database;
  fork
    :Send email;
  fork again
    :Write log;
  end fork
else (no)
  |Student|
  :Fix errors;
endif
stop
@enduml
```
""", f"""
An **activity diagram** (UML) is a more powerful flowchart: it has **swimlanes** (who does what), **parallel work** (fork/join), and standard UML symbols. It fits business processes and the flow of a use case.

{E(activity)}

| Symbol | Meaning |
|---|---|
| ● | initial node (start) |
| ◉ | final node (end) |
| Rounded rectangle | an action |
| ◇ | decision / merge |
| Thick bar | fork (split into parallel work) / join (wait for all) |
| Swimlane (column) | who does it |

### Activity diagram vs flowchart
- A **flowchart** is for **program logic** (variables, loops).
- An **activity diagram** is for **processes involving people and systems** (who does what, what happens in parallel).

### As text (PlantUML)
```plantuml
@startuml
|Student|
start
:Fill in the form;
:Submit;
|System|
:Validate;
if (valid?) then (yes)
  :Save to the database;
  fork
    :Send email;
  fork again
    :Write log;
  end fork
else (no)
  |Student|
  :Fix errors;
endif
stop
@enduml
```
"""),
]),

dict(tab="Hard", kind="hard", lessons=[
B("Sequence diagram", "Sequence diagrams", f"""
Ang **sequence diagram** (UML) ay nagpapakita ng **pagkakasunod ng mga mensahe** sa pagitan ng mga bahagi ng system habang lumilipas ang oras. Bagay ito sa pagpapaliwanag ng login, payment, o API call.

{T(sequence)}

| Bahagi | Itsura |
|---|---|
| **Participant** | kahon sa itaas (actor, browser, server, database) |
| **Lifeline** | putol-putol na linya pababa (oras) |
| **Message / call** | solid na arrow |
| **Return** | putol-putol na arrow |
| **Self-message** | arrow na bumabalik sa sarili |
| **Activation bar** | manipis na kahon sa lifeline habang aktibo |
| **alt / loop / opt** | kahon sa paligid ng mga mensahe para sa if / loop / optional |

### Bilang text (Mermaid)
```mermaid
sequenceDiagram
    autonumber
    actor U as User
    participant B as Browser
    participant S as Server
    participant D as Database
    U->>B: Types email and password
    B->>S: POST /login
    S->>D: SELECT * FROM users WHERE email=?
    D-->>S: user row
    S->>S: password_verify()
    alt correct password
        S-->>B: 302 Redirect + session
    else wrong password
        S-->>B: 401 "Wrong email or password"
    end
```
""", f"""
A **sequence diagram** (UML) shows **the order of messages** between the parts of a system over time. It's great for explaining a login, a payment, or an API call.

{E(sequence)}

| Part | Looks like |
|---|---|
| **Participant** | a box at the top (actor, browser, server, database) |
| **Lifeline** | a dashed line going down (time) |
| **Message / call** | a solid arrow |
| **Return** | a dashed arrow |
| **Self-message** | an arrow looping back to itself |
| **Activation bar** | a thin box on the lifeline while it's active |
| **alt / loop / opt** | a frame around messages for if / loop / optional |

### As text (Mermaid)
```mermaid
sequenceDiagram
    autonumber
    actor U as User
    participant B as Browser
    participant S as Server
    participant D as Database
    U->>B: Types email and password
    B->>S: POST /login
    S->>D: SELECT * FROM users WHERE email=?
    D-->>S: user row
    S->>S: password_verify()
    alt correct password
        S-->>B: 302 Redirect + session
    else wrong password
        S-->>B: 401 "Wrong email or password"
    end
```
"""),
B("DFD: Data Flow Diagram", "DFD: Data Flow Diagrams", f"""
Ang **DFD** ay nagpapakita kung **saan galing, saan dumadaan, at saan napupunta ang data** — hindi ang pagkakasunod o ang logic. Madalas itong hinihingi sa Systems Analysis and Design.

{T(dfd)}

| Simbolo (Yourdon/DeMarco) | Ibig sabihin |
|---|---|
| Rectangle | **External entity** — tao o system sa labas (Student, Bank) |
| Bilog | **Process** — may ginagawa sa data; may numero (1.0, 2.0) at pandiwa |
| Open-ended rectangle | **Data store** — kung saan nakaimbak (D1 Books) |
| Arrow na may label | **Data flow** — anong data ang gumagalaw |

> Sa **Gane & Sarson** notation, rounded rectangle ang process at may maliit na kahon ang data store. Pareho ang ibig sabihin; sundin kung alin ang gamit ng teacher mo.

### Mga patakaran
- Ang data ay **laging dumadaan sa isang process**. Bawal ang arrow na diretso mula entity papunta sa entity, entity papunta sa data store, o data store papunta sa data store.
- Bawat process ay may **pumapasok at lumalabas** na data (walang "black hole" o "miracle").
- Ang Level 1 ay dapat **balanse** sa Level 0: parehong entities at parehong data flows sa labas.
- Label ng process = **pandiwa** ("Record loan"); label ng arrow = **pangngalan** ("loan details").

### Paano gumawa
1. **Context diagram**: isang bilog (ang system), lahat ng external entities, at mga data flow papasok/palabas.
2. **Level 1**: hatiin ang system sa 3–7 pangunahing proseso; idagdag ang data stores.
3. **Level 2** (kung kailangan): hatiin ang isang mahirap na proseso (hal. 2.1, 2.2).
""", f"""
A **DFD** shows **where data comes from, where it passes through, and where it ends up** — not the order or the logic. It's often required in Systems Analysis and Design.

{E(dfd)}

| Symbol (Yourdon/DeMarco) | Meaning |
|---|---|
| Rectangle | **External entity** — a person or system outside (Student, Bank) |
| Circle | **Process** — does something to data; has a number (1.0, 2.0) and a verb |
| Open-ended rectangle | **Data store** — where data is kept (D1 Books) |
| Labeled arrow | **Data flow** — what data is moving |

> In **Gane & Sarson** notation, a process is a rounded rectangle and a data store has a small box. They mean the same; follow whichever your teacher uses.

### Rules
- Data **always passes through a process**. No arrow goes straight from entity to entity, entity to data store, or data store to data store.
- Every process has data **going in and coming out** (no "black holes" or "miracles").
- Level 1 must be **balanced** with Level 0: the same entities and the same outside data flows.
- Process label = **verb** ("Record loan"); arrow label = **noun** ("loan details").

### How to make one
1. **Context diagram**: one circle (the system), all external entities, and the data flowing in and out.
2. **Level 1**: split the system into 3–7 main processes; add the data stores.
3. **Level 2** (if needed): break down one complex process (e.g. 2.1, 2.2).
"""),
B("System architecture at network diagram", "System architecture and network diagrams", f"""
Ang **architecture diagram** ay nagpapakita ng mga **bahagi ng system at kung paano sila konektado**: devices, servers, database, network, at mga serbisyo sa labas.

{T(architecture)}

### Mga karaniwang bahagi
| Bahagi | Halimbawa |
|---|---|
| Client | browser, mobile app, kiosk |
| Web / app server | Apache, Nginx, Node, PHP, ASP.NET |
| Database | MySQL, PostgreSQL, SQLite |
| Storage | file uploads, images |
| Mga serbisyo sa labas | SMS gateway, payment (GCash/PayMaya), email |
| Network | router, firewall, LAN, internet, VPN |

### Mga tip
- **Ilagay ang direksyon** ng koneksyon at ang **protocol** (HTTPS, SQL, SSH).
- Pagsamahin sa **grupo/kahon** ang nasa iisang lugar (hal. "School server room", "Cloud").
- Gumamit ng **pare-parehong icons**. Sa draw.io: *More Shapes* → **Networking**, **AWS**, **Azure**, **Google Cloud**, o **Cisco**.
- Para sa capstone: ipakita ang **deployment** (saan tatakbo ang system) at ang **backup**.
""", f"""
An **architecture diagram** shows the **parts of a system and how they're connected**: devices, servers, the database, the network, and outside services.

{E(architecture)}

### Common parts
| Part | Examples |
|---|---|
| Client | browser, mobile app, kiosk |
| Web / app server | Apache, Nginx, Node, PHP, ASP.NET |
| Database | MySQL, PostgreSQL, SQLite |
| Storage | file uploads, images |
| Outside services | SMS gateway, payments (GCash/PayMaya), email |
| Network | router, firewall, LAN, internet, VPN |

### Tips
- **Show the direction** of each connection and its **protocol** (HTTPS, SQL, SSH).
- **Group** things that live in the same place (e.g. "School server room", "Cloud").
- Use **consistent icons**. In draw.io: *More Shapes* → **Networking**, **AWS**, **Azure**, **Google Cloud**, or **Cisco**.
- For a capstone: show the **deployment** (where the system runs) and the **backup**.
"""),
B("Paano mag-present ng diagram", "How to present a diagram", f"""
Kahit tama ang diagram, puwedeng malito ang audience kung sabay-sabay itong ipinakita. Ang sikreto ay **progressive disclosure**: ipakita nang paunti-unti habang ipinapaliwanag.

{T(buildup)}

### Bago mag-present
- **Isang mensahe bawat slide.** Isulat ang mensaheng iyon bilang title ("Binabawasan ng system ang pila").
- **Malaki at malinaw**: font na hindi bababa sa ~18pt sa slide; i-export bilang **SVG/PNG na mataas ang resolution**.
- **I-highlight ang mahalaga** gamit ang kulay; gawing gray ang iba.
- **Legend** kung may kulay o simbolong hindi halata.
- Ihanda ang **mas simpleng bersyon** para sa audience na hindi technical (hal. context diagram lang, hindi Level 2).

### Paano gumawa ng animation
| Tool | Paano |
|---|---|
| **PowerPoint / Impress** | I-paste ang diagram bilang hiwa-hiwalay na shapes (o i-*Ungroup* ang SVG), tapos **Animations → Appear/Fade** sa bawat bahagi, sa pagkakasunod. Ang **Morph** transition ay maganda para sa paglipat mula Level 0 papuntang Level 1. |
| **draw.io** | Gumamit ng **Layers** (View → Layers): i-on isa-isa habang nagpe-present, o gumawa ng hiwalay na **pages** para sa bawat hakbang. May **Edit → Edit Style → flowAnimation=1** para sa gumagalaw na linya. |
| **HTML** | Gaya ng guide na ito: SVG + kaunting JavaScript para sa mga hakbang. |

### Habang nagpe-present
1. **Sabihin muna kung ano ang titingnan nila**: "Ito ang daloy ng pag-login, mula kaliwa pakanan."
2. **Ituro** ang bahaging pinag-uusapan (laser pointer, cursor, o highlight).
3. **Sundan ang isang halimbawa** mula simula hanggang dulo ("Si Ana ay nag-log in…").
4. **Tapusin sa buod**: ano ang dapat tandaan.
5. Asahan ang tanong na **"Paano kung…?"** — ituro kung saan sa diagram ang sagot (hal. ang "no" branch).
""", f"""
Even a correct diagram can confuse an audience when it's shown all at once. The secret is **progressive disclosure**: reveal it bit by bit while you explain.

{E(buildup)}

### Before presenting
- **One message per slide.** Write that message as the title ("The system cuts the queue").
- **Big and clear**: at least ~18pt text on slides; export as **SVG or high-resolution PNG**.
- **Highlight what matters** with color; gray out the rest.
- A **legend** for colors or symbols that aren't obvious.
- Prepare a **simpler version** for non-technical audiences (e.g. only the context diagram, not Level 2).

### How to animate
| Tool | How |
|---|---|
| **PowerPoint / Impress** | Paste the diagram as separate shapes (or *Ungroup* the SVG), then **Animations → Appear/Fade** on each part, in order. The **Morph** transition works well for going from Level 0 to Level 1. |
| **draw.io** | Use **Layers** (View → Layers): switch them on one at a time while presenting, or make a separate **page** per step. **Edit → Edit Style → flowAnimation=1** gives a moving line. |
| **HTML** | Like this guide: SVG + a little JavaScript for the steps. |

### While presenting
1. **First say what they're looking at**: "This is the login flow, from left to right."
2. **Point** at the part you're talking about (laser pointer, cursor, or highlight).
3. **Walk through one example** from start to finish ("Ana logs in…").
4. **End with a summary**: what to remember.
5. Expect **"What if…?"** questions — point to where the diagram answers them (e.g. the "no" branch).
"""),
B("Practice project: documentation set para sa capstone", "Practice project: a capstone documentation set", """
Gumawa ng kumpletong set ng diagrams para sa isang maliit na system. Ito ang karaniwang hinihingi sa chapter ng *System Design* ng capstone.

**Ang system:** *Barangay Health Center Appointment System.* Ang residente ay puwedeng magparehistro, mag-book ng appointment, at makatanggap ng SMS reminder. Ang nurse ay nagkukumpirma o naglilipat ng appointment at nagre-record ng konsulta. Ang admin ay namamahala ng schedule ng doktor at gumagawa ng buwanang report.

**Mga gagawin (sa ganitong pagkakasunod):**
1. **Use case diagram** — tatlong actor (Resident, Nurse, Admin) at ang SMS Gateway bilang system actor.
2. **Context diagram (DFD Level 0)**, tapos **Level 1** na may 4–5 process at mga data store.
3. **ERD** — kahit 5 entities (Resident, Appointment, Doctor, Schedule, Consultation), kasama ang cardinality.
4. **Activity diagram** ng "Mag-book ng appointment" na may swimlanes (Resident | System | Nurse).
5. **Sequence diagram** ng pag-send ng SMS reminder isang araw bago ang appointment.
6. **Wireframes** ng 3 screen: Booking (phone), Nurse queue (desktop), Monthly report (desktop).
7. **Architecture diagram** — saan tatakbo ang system, at paano ang backup.

**Checklist bago ipasa:**
- [ ] Bawat diagram ay may **title**, at tugma ang mga pangalan (hal. "Appointment" sa ERD = "Appointment" sa DFD).
- [ ] Walang DFD arrow na diretso mula entity papunta sa data store.
- [ ] Bawat many-to-many sa ERD ay may bridge table.
- [ ] Bawat decision sa activity diagram ay may label na **oo/hindi**.
- [ ] Na-export bilang PNG/SVG at malinaw kahit naka-print.
- [ ] Naipaliwanag mo ang bawat diagram nang **wala pang 2 minuto**.

**Simulang code (Mermaid) para sa ERD:**
```mermaid
erDiagram
    RESIDENT ||--o{ APPOINTMENT : books
    DOCTOR ||--o{ SCHEDULE : has
    SCHEDULE ||--o{ APPOINTMENT : "fills"
    APPOINTMENT ||--o| CONSULTATION : "results in"
```
""", """
Build a complete set of diagrams for a small system. This is what the *System Design* chapter of a capstone usually asks for.

**The system:** *Barangay Health Center Appointment System.* Residents can register, book an appointment, and get an SMS reminder. A nurse confirms or reschedules appointments and records consultations. An admin manages the doctors' schedules and produces a monthly report.

**What to make (in this order):**
1. **Use case diagram** — three actors (Resident, Nurse, Admin) plus the SMS Gateway as a system actor.
2. **Context diagram (DFD Level 0)**, then **Level 1** with 4–5 processes and data stores.
3. **ERD** — at least 5 entities (Resident, Appointment, Doctor, Schedule, Consultation), with cardinality.
4. **Activity diagram** of "Book an appointment" with swimlanes (Resident | System | Nurse).
5. **Sequence diagram** of sending the SMS reminder one day before the appointment.
6. **Wireframes** of 3 screens: Booking (phone), Nurse queue (desktop), Monthly report (desktop).
7. **Architecture diagram** — where the system runs, and how it's backed up.

**Checklist before submitting:**
- [ ] Every diagram has a **title**, and names match (e.g. "Appointment" in the ERD = "Appointment" in the DFD).
- [ ] No DFD arrow goes straight from an entity to a data store.
- [ ] Every many-to-many in the ERD has a bridge table.
- [ ] Every decision in the activity diagram has **yes/no** labels.
- [ ] Exported as PNG/SVG and readable when printed.
- [ ] You can explain each diagram in **under 2 minutes**.

**Starter code (Mermaid) for the ERD:**
```mermaid
erDiagram
    RESIDENT ||--o{ APPOINTMENT : books
    DOCTOR ||--o{ SCHEDULE : has
    SCHEDULE ||--o{ APPOINTMENT : "fills"
    APPOINTMENT ||--o| CONSULTATION : "results in"
```
"""),
]),

dict(tab="Cheat Sheet", kind="other", track=False, number=False, lessons=[
B("Diagrams quick reference", "Diagrams quick reference", """
| Diagram | Sinasagot | Pangunahing simbolo |
|---|---|---|
| Flowchart | Paano gumagana ang logic? | oval (start/end), rectangle (process), diamond (decision), parallelogram (I/O) |
| Pseudocode | Anong mga hakbang? | `INPUT`, `SET`, `IF`, `WHILE`, `OUTPUT` |
| Wireframe | Ano ang itsura ng screen? | boxes, X = image, guhit = text |
| ERD | Paano naka-istruktura ang data? | entity box, PK/FK, crow's foot |
| Use case | Sino ang gumagamit at para saan? | stick figure, oval, boundary |
| Class | Anong mga class at relasyon? | 3-part box, ▷ inheritance, ◆ composition |
| Activity | Sino ang gumagawa ng ano, ano ang sabay? | ● start, rounded action, swimlanes, fork bar |
| Sequence | Anong mensahe, sa anong pagkakasunod? | lifelines, → call, ⇢ return |
| DFD | Saan dumadaloy ang data? | ○ process, ▭ entity, data store, labeled arrows |
| Architecture | Ano ang mga bahagi at koneksyon? | servers, DB, network icons |

### Mermaid syntax
| Diagram | Simula | Halimbawa |
|---|---|---|
| Flowchart | `flowchart TD` | `A[Process] --> B{Decision}` |
| Sequence | `sequenceDiagram` | `A->>B: message` · `B-->>A: reply` |
| Class | `classDiagram` | `Animal <\\|-- Dog` |
| ERD | `erDiagram` | `A \\|\\|--o{ B : has` |
| State | `stateDiagram-v2` | `[*] --> Idle` |

**Offline tools:** draw.io desktop · VS Code + *Markdown Preview Mermaid Support* · VS Code + *PlantUML* (kailangan ng Java) · papel at lapis.
""", """
| Diagram | Answers | Main symbols |
|---|---|---|
| Flowchart | How does the logic work? | oval (start/end), rectangle (process), diamond (decision), parallelogram (I/O) |
| Pseudocode | What are the steps? | `INPUT`, `SET`, `IF`, `WHILE`, `OUTPUT` |
| Wireframe | What does the screen look like? | boxes, X = image, lines = text |
| ERD | How is the data structured? | entity box, PK/FK, crow's foot |
| Use case | Who uses it and for what? | stick figure, oval, boundary |
| Class | Which classes and relationships? | 3-part box, ▷ inheritance, ◆ composition |
| Activity | Who does what, what's parallel? | ● start, rounded action, swimlanes, fork bar |
| Sequence | Which messages, in what order? | lifelines, → call, ⇢ return |
| DFD | Where does the data flow? | ○ process, ▭ entity, data store, labeled arrows |
| Architecture | What are the parts and connections? | servers, DB, network icons |

### Mermaid syntax
| Diagram | Starts with | Example |
|---|---|---|
| Flowchart | `flowchart TD` | `A[Process] --> B{Decision}` |
| Sequence | `sequenceDiagram` | `A->>B: message` · `B-->>A: reply` |
| Class | `classDiagram` | `Animal <\\|-- Dog` |
| ERD | `erDiagram` | `A \\|\\|--o{ B : has` |
| State | `stateDiagram-v2` | `[*] --> Idle` |

**Offline tools:** draw.io desktop · VS Code + *Markdown Preview Mermaid Support* · VS Code + *PlantUML* (needs Java) · pen and paper.
""", cheat=True),
]),
]
