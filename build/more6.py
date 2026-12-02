# Batch 6: consistency — example programs for guides that had none, plus Diagrams mistakes/glossary/tips
NEW = {}

def X(t, t_en, q, q_en, sol, hint=None, hint_en=None, sol_en=None):
    d = dict(t=t, t_en=t_en, q=q, q_en=q_en, sol=sol)
    if hint: d["hint"], d["hint_en"] = hint, hint_en
    if sol_en: d["sol_en"] = sol_en
    return d

EX = {
"html": {
 "Lists": [X("Recipe card", "Recipe card",
  "Gumawa ng recipe ng adobo na may **unordered list** ng sangkap at **ordered list** ng mga hakbang.",
  "Make an adobo recipe with an **unordered list** of ingredients and an **ordered list** of steps.",
  """```html
<h2>Chicken Adobo</h2>
<h3>Sangkap / Ingredients</h3>
<ul>
    <li>1 kg chicken</li>
    <li>1/2 cup soy sauce</li>
    <li>1/3 cup vinegar</li>
    <li>1 head garlic, crushed</li>
    <li>3 bay leaves, peppercorns</li>
</ul>
<h3>Steps</h3>
<ol>
    <li>Marinate the chicken in soy sauce and garlic for 30 minutes.</li>
    <li>Simmer with vinegar, bay leaves and pepper for 30 minutes.</li>
    <li>Fry the chicken briefly, then pour the sauce back in.</li>
</ol>
```""",
  "`<ul>` kapag hindi mahalaga ang pagkakasunod; `<ol>` kapag mahalaga.", "`<ul>` when order doesn't matter; `<ol>` when it does.")],
 "Tables": [X("Class schedule", "Class schedule",
  "Gumawa ng table ng schedule na may `<caption>`, `<thead>`, at isang cell na sumasaklaw sa dalawang column (`colspan`).",
  "Build a schedule table with a `<caption>`, a `<thead>`, and one cell spanning two columns (`colspan`).",
  """```html
<table border="1" cellpadding="6">
    <caption>BSIT 2A — Schedule</caption>
    <thead>
        <tr><th>Time</th><th>Monday</th><th>Tuesday</th></tr>
    </thead>
    <tbody>
        <tr><td>7:30–9:00</td><td>Prog 2</td><td>Web Dev</td></tr>
        <tr><td>9:00–10:30</td><td colspan="2">Lab (both days)</td></tr>
        <tr><td>10:30–12:00</td><td>Math</td><td>PE</td></tr>
    </tbody>
</table>
```""")],
 "Forms at inputs": [X("Enrollment form", "Enrollment form",
  "Gumawa ng enrollment form na may name, email, course (select), year (radio), at isang required na checkbox. Lahat ng input ay may `<label>`.",
  "Build an enrollment form with name, email, course (select), year (radio), and a required checkbox. Every input has a `<label>`.",
  """```html
<form action="#" method="post">
    <p><label for="fn">Full name</label><br><input id="fn" name="name" required></p>
    <p><label for="em">Email</label><br><input id="em" type="email" name="email" required></p>
    <p><label for="co">Course</label><br>
        <select id="co" name="course" required>
            <option value="">-- Choose --</option>
            <option>BSIT</option><option>BSCS</option>
        </select></p>
    <fieldset>
        <legend>Year level</legend>
        <label><input type="radio" name="year" value="1" checked> 1st</label>
        <label><input type="radio" name="year" value="2"> 2nd</label>
    </fieldset>
    <p><label><input type="checkbox" name="agree" required> I confirm the details are correct</label></p>
    <button type="submit">Enroll</button>
</form>
```""",
  "Gamitin ang `<fieldset>` + `<legend>` para sa grupo ng radio buttons.", "Use `<fieldset>` + `<legend>` for a group of radio buttons.")],
},
"css": {
 "Flexbox (1-dimensional layout)": [X("Navbar", "Navbar",
  "Gumawa ng navbar: logo sa kaliwa, links sa kanan, at naka-center nang patayo.",
  "Build a navbar: logo on the left, links on the right, vertically centered.",
  """```html
<style>
  .nav { display: flex; justify-content: space-between; align-items: center;
         padding: 12px 20px; background: #1e293b; color: white; font-family: sans-serif; }
  .nav ul { display: flex; gap: 18px; list-style: none; margin: 0; padding: 0; }
  .nav a { color: #e2e8f0; text-decoration: none; }
  .nav a:hover { color: #38bdf8; }
</style>
<nav class="nav">
  <strong>📚 MySchool</strong>
  <ul><li><a href="#">Home</a></li><li><a href="#">Courses</a></li><li><a href="#">Contact</a></li></ul>
</nav>
```""",
  "`justify-content: space-between` ang naghihiwalay sa dalawang dulo.", "`justify-content: space-between` pushes the two ends apart.")],
 "CSS Grid (2-dimensional layout)": [X("Photo gallery", "Photo gallery",
  "Gumawa ng gallery na kusang nag-a-adjust ang bilang ng column ayon sa lapad ng screen, at ang unang larawan ay mas malaki.",
  "Make a gallery whose number of columns adjusts to the screen width, with the first photo larger.",
  """```html
<style>
  .gallery { display: grid; grid-template-columns: repeat(auto-fill, minmax(120px, 1fr)); gap: 8px; }
  .gallery div { aspect-ratio: 1; border-radius: 10px; background: #94a3b8; display: grid; place-items: center; color: white; font: bold 20px sans-serif; }
  .gallery .big { grid-column: span 2; grid-row: span 2; background: #0ea5e9; }
</style>
<div class="gallery">
  <div class="big">1</div><div>2</div><div>3</div><div>4</div><div>5</div><div>6</div><div>7</div>
</div>
```""")],
 "Responsive design at media queries": [X("Responsive cards", "Responsive cards",
  "Tatlong card: isang column sa phone, tatlo sa desktop (≥ 700px). Mobile-first.",
  "Three cards: one column on phones, three on desktop (≥ 700px). Mobile-first.",
  """```html
<style>
  .cards { display: grid; gap: 12px; font-family: sans-serif; }
  .card { padding: 16px; border: 1px solid #cbd5e1; border-radius: 12px; }
  @media (min-width: 700px) {
    .cards { grid-template-columns: repeat(3, 1fr); }
  }
</style>
<div class="cards">
  <div class="card"><h3>HTML</h3><p>Structure</p></div>
  <div class="card"><h3>CSS</h3><p>Style</p></div>
  <div class="card"><h3>JS</h3><p>Behavior</p></div>
</div>
```""",
  "Isulat muna ang CSS para sa phone (walang media query), tapos idagdag ang `@media (min-width: ...)`.", "Write the phone CSS first (no media query), then add `@media (min-width: ...)`.")],
},
"sql": {
 "Pagkuha ng data (SELECT, WHERE)": [X("Hanapin ang mga estudyante", "Find students",
  "Ipakita ang pangalan at GPA ng mga BSIT na estudyante na may GPA na 2.00 pababa (mas mababa = mas magaling), at may phone number.",
  "Show the name and GPA of BSIT students with a GPA of 2.00 or lower (lower = better) who have a phone number.",
  """```sql
SELECT name, gpa
FROM students
WHERE course = 'BSIT'
  AND gpa <= 2.00
  AND phone IS NOT NULL;
```""",
  "Tatlong kondisyon na pinagsama gamit ang `AND`. Tandaan: `IS NOT NULL`, hindi `!= NULL`.", "Three conditions joined with `AND`. Remember: `IS NOT NULL`, not `!= NULL`.")],
 "Aggregate functions at GROUP BY": [X("Buod bawat course", "Summary per course",
  "Bilangin ang estudyante at kunin ang average GPA bawat course, mula sa pinakamarami.",
  "Count the students and get the average GPA per course, from most to fewest students.",
  """```sql
SELECT course,
       COUNT(*)           AS students,
       ROUND(AVG(gpa), 2) AS avg_gpa
FROM students
GROUP BY course
ORDER BY students DESC;
```""")],
 "JOINs: pagsasama ng tables": [X("Grades ng bawat estudyante", "Each student's grades",
  "Ipakita ang pangalan ng estudyante, code ng subject, at grade — pati ang mga estudyanteng walang enrollment.",
  "Show the student's name, the subject code and the grade — including students with no enrollments.",
  """```sql
SELECT s.name, sub.code, e.grade
FROM students s
LEFT JOIN enrollments e ON e.student_id = s.id
LEFT JOIN subjects sub  ON sub.id = e.subject_id
ORDER BY s.name, sub.code;
```""",
  "`LEFT JOIN` para kasama ang mga walang tugma (lalabas na NULL).", "`LEFT JOIN` keeps rows with no match (they show as NULL).")],
 "Subqueries at CASE": [X("Remarks gamit ang CASE", "Remarks with CASE",
  "Bigyan ng remark ang bawat estudyante ayon sa GPA, at markahan kung mas magaling siya sa average.",
  "Give each student a remark based on GPA, and flag whether they're better than average.",
  """```sql
SELECT name, gpa,
       CASE
           WHEN gpa <= 1.75 THEN 'Dean''s lister'
           WHEN gpa <= 2.50 THEN 'Good standing'
           ELSE 'Needs support'
       END AS remark,
       gpa < (SELECT AVG(gpa) FROM students) AS above_avg
FROM students
ORDER BY gpa;
```""")],
},
"git": {
 "Branches": [X("Feature branch mula simula hanggang merge", "A feature branch from start to merge",
  "Gumawa ng branch para sa bagong page, mag-commit doon, i-merge sa `main`, at burahin ang branch.",
  "Create a branch for a new page, commit there, merge into `main`, and delete the branch.",
  """```bash
git switch -c feature/about        # gumawa at lumipat
echo "<h1>About us</h1>" > about.html
git add about.html
git commit -m "Add about page"
git switch main
git merge feature/about            # fast-forward kung walang bagong commit sa main
git branch -d feature/about
git log --oneline --graph -5
```""",
  sol_en="""```bash
git switch -c feature/about        # create and switch
echo "<h1>About us</h1>" > about.html
git add about.html
git commit -m "Add about page"
git switch main
git merge feature/about            # fast-forward if main has no new commits
git branch -d feature/about
git log --oneline --graph -5
```""")],
 "Pag-undo ng mga pagkakamali": [X("Ayusin ang huling commit", "Fix the last commit",
  "Nakalimutan mong isama ang isang file at mali ang message ng huling commit (hindi pa naka-push). Ayusin nang hindi gumagawa ng bagong commit.",
  "You forgot to include a file and the last commit's message is wrong (not pushed yet). Fix it without making a new commit.",
  """```bash
git add style.css                         # ang nakalimutang file
git commit --amend -m "Add contact page with styles"
git log --oneline -2                      # iisa pa rin ang commit, pero ayos na
```""",
  "`--amend` ay pinapalitan ang huling commit. Gamitin lang kung **hindi pa** naka-push.", "`--amend` replaces the last commit. Only use it if it's **not pushed** yet.",
  sol_en="""```bash
git add style.css                         # the forgotten file
git commit --amend -m "Add contact page with styles"
git log --oneline -2                      # still one commit, now fixed
```""")],
},
"php": {
 "Strings": [X("Format ng pangalan", "Name formatting",
  "Mula sa `\"  juan  DELA cruz \"`, gawing `\"Juan Dela Cruz\"`, kunin ang initials, at bilangin ang letra.",
  "From `\"  juan  DELA cruz \"`, produce `\"Juan Dela Cruz\"`, get the initials, and count the letters.",
  """```php
<?php
$raw = "  juan  DELA cruz ";
$clean = ucwords(strtolower(preg_replace('/\\s+/', ' ', trim($raw))));
$initials = implode("", array_map(fn($w) => $w[0], explode(" ", $clean)));
$letters = strlen(str_replace(" ", "", $clean));
echo "$clean\\n$initials\\n$letters letters\\n";
```""")],
 "Loops": [X("Multiplication table", "Multiplication table",
  "Gumawa ng 5×5 multiplication table gamit ang nested `for`, at i-print bilang text na naka-align.",
  "Build a 5×5 multiplication table with nested `for` loops, printed as aligned text.",
  """```php
<?php
for ($r = 1; $r <= 5; $r++) {
    for ($c = 1; $c <= 5; $c++) {
        echo str_pad($r * $c, 4, " ", STR_PAD_LEFT);
    }
    echo "\\n";
}
```""")],
 "Arrays": [X("Top students", "Top students",
  "Mula sa array ng estudyante, kunin ang may grade na 85 pataas, i-sort mula pinakamataas, at i-print ang pangalan at grade.",
  "From an array of students, keep those with grade 85 and up, sort from highest, and print the names and grades.",
  """```php
<?php
$students = [
    ["name" => "Ana", "grade" => 92], ["name" => "Ben", "grade" => 78],
    ["name" => "Cy", "grade" => 88],  ["name" => "Di", "grade" => 95],
];
$top = array_filter($students, fn($s) => $s["grade"] >= 85);
usort($top, fn($a, $b) => $b["grade"] <=> $a["grade"]);
foreach ($top as $i => $s) {
    echo ($i + 1) . ". {$s['name']} - {$s['grade']}\\n";
}
echo "Average: " . round(array_sum(array_column($students, "grade")) / count($students), 2) . "\\n";
```""")],
 "Functions": [X("Computation ng sweldo", "Payroll calculation",
  "Gumawa ng function na `netPay(float $hours, float $rate, float $taxRate = 0.1): float` na may overtime (1.25× lampas 40 oras).",
  "Write `netPay(float $hours, float $rate, float $taxRate = 0.1): float` with overtime (1.25× beyond 40 hours).",
  """```php
<?php
function netPay(float $hours, float $rate, float $taxRate = 0.1): float {
    $regular = min($hours, 40) * $rate;
    $overtime = max($hours - 40, 0) * $rate * 1.25;
    $gross = $regular + $overtime;
    return round($gross * (1 - $taxRate), 2);
}
echo number_format(netPay(40, 100), 2), "\\n";
echo number_format(netPay(45, 100), 2), "\\n";
echo number_format(netPay(45, 100, 0.0), 2), "\\n";
```""")],
},
"typescript": {
 "Basic types at type annotations": [X("Temperature converter", "Temperature converter",
  "Gumawa ng `toFahrenheit(c: number): number` at `describe(c: number): string` na nagsasabi kung malamig, katamtaman o mainit.",
  "Write `toFahrenheit(c: number): number` and `describe(c: number): string` that says whether it's cold, mild or hot.",
  """```typescript
function toFahrenheit(c: number): number {
  return c * 9 / 5 + 32;
}
function describe(c: number): string {
  if (c < 20) return "cold";
  if (c < 30) return "mild";
  return "hot";
}
for (const c of [18, 27, 34]) {
  console.log(`${c}°C = ${toFahrenheit(c).toFixed(1)}°F (${describe(c)})`);
}
```""")],
 "Union types at narrowing": [X("Payment methods", "Payment methods",
  "Gumawa ng union type na `Payment` (cash, gcash na may number, card na may last4) at function na naglalarawan sa bawat isa.",
  "Create a `Payment` union (cash, gcash with a number, card with last4) and a function that describes each one.",
  """```typescript
type Payment =
  | { method: "cash" }
  | { method: "gcash"; number: string }
  | { method: "card"; last4: string };

function describe(p: Payment): string {
  switch (p.method) {
    case "cash":  return "Cash on delivery";
    case "gcash": return `GCash ${p.number.slice(0, 4)}****${p.number.slice(-3)}`;
    case "card":  return `Card ending in ${p.last4}`;
  }
}
const payments: Payment[] = [{ method: "cash" }, { method: "gcash", number: "09171234567" }, { method: "card", last4: "4417" }];
payments.forEach(p => console.log(describe(p)));
```""")],
 "Generics": [X("groupBy", "groupBy",
  "Gumawa ng generic na `groupBy<T>(items: T[], key: (x: T) => string): Record<string, T[]>`.",
  "Write a generic `groupBy<T>(items: T[], key: (x: T) => string): Record<string, T[]>`.",
  """```typescript
function groupBy<T>(items: T[], key: (x: T) => string): Record<string, T[]> {
  const out: Record<string, T[]> = {};
  for (const item of items) {
    (out[key(item)] ??= []).push(item);
  }
  return out;
}
const students = [
  { name: "Ana", course: "BSIT" }, { name: "Ben", course: "BSCS" }, { name: "Cy", course: "BSIT" },
];
const byCourse = groupBy(students, s => s.course);
for (const [course, list] of Object.entries(byCourse)) {
  console.log(course, list.map(s => s.name).join(", "));
}
```""")],
},
"csharp": {
 "Conditions at switch": [X("Shipping fee", "Shipping fee",
  "Kalkulahin ang shipping fee ayon sa rehiyon at timbang gamit ang switch expression, at libre kapag lampas ₱1,500 ang order.",
  "Compute the shipping fee by region and weight with a switch expression, free when the order is over ₱1,500.",
  """```csharp
decimal Fee(string region, double kg, decimal order) => order > 1500m ? 0m : region switch
{
    "NCR"   => 60m + (decimal)Math.Ceiling(Math.Max(kg - 1, 0)) * 20m,
    "Luzon" => 90m + (decimal)Math.Ceiling(Math.Max(kg - 1, 0)) * 25m,
    _       => 120m + (decimal)Math.Ceiling(Math.Max(kg - 1, 0)) * 35m
};

Console.WriteLine(Fee("NCR", 0.5, 500));
Console.WriteLine(Fee("Luzon", 2.3, 800));
Console.WriteLine(Fee("Mindanao", 3, 900));
Console.WriteLine(Fee("NCR", 5, 2000));
```""")],
 "Methods": [X("Palindrome at vowels", "Palindrome and vowels",
  "Gumawa ng `IsPalindrome(string s)` (hindi pinapansin ang spaces at case) at `CountVowels(string s)`.",
  "Write `IsPalindrome(string s)` (ignoring spaces and case) and `CountVowels(string s)`.",
  """```csharp
bool IsPalindrome(string s)
{
    var clean = new string(s.Where(char.IsLetterOrDigit).Select(char.ToLower).ToArray());
    return clean.SequenceEqual(clean.Reverse());
}
int CountVowels(string s) => s.Count(c => "aeiouAEIOU".Contains(c));

foreach (var w in new[] { "Racecar", "Was it a car or a cat I saw", "Hello" })
    Console.WriteLine($"{w}: palindrome={IsPalindrome(w)}, vowels={CountVowels(w)}");
```""")],
 "Exceptions": [X("Ligtas na pagbasa ng numero", "Safe number parsing",
  "Basahin ang listahan ng string bilang numero; i-skip at i-report ang mali, at ipakita ang kabuuan.",
  "Parse a list of strings as numbers; skip and report the bad ones, and show the total.",
  """```csharp
string[] inputs = { "120", "abc", "45.5", "", "-10" };
decimal total = 0;
var bad = new List<string>();
foreach (var s in inputs)
{
    if (decimal.TryParse(s, out var n) && n >= 0) total += n;
    else bad.Add($"'{s}'");
}
Console.WriteLine($"Total: {total}");
Console.WriteLine($"Skipped: {string.Join(", ", bad)}");
```""",
  "Mas mabuti ang `TryParse` kaysa `try/catch` para sa inaasahang maling input.", "`TryParse` beats `try/catch` for input you expect to be wrong sometimes.")],
},
}

TIPS = {
"diagrams": {
 "Flowchart": [("tip", "Kapag pumasok ka sa exam na may flowchart, isulat muna ang **pseudocode** sa gilid. Mas madaling iguhit ang flowchart kapag malinaw na ang mga hakbang.",
   "When an exam asks for a flowchart, jot the **pseudocode** on the side first. The flowchart is much easier to draw once the steps are clear.")],
 "ERD: Entity-Relationship Diagram": [("warn", "Huwag ilagay ang listahan sa iisang column (hal. `subjects = 'Math, Prog'`). Kapag \"marami\", kailangan ng hiwalay na table at relationship.",
   "Never store a list in one column (e.g. `subjects = 'Math, Prog'`). When it's \"many\", it needs its own table and a relationship.")],
 "DFD: Data Flow Diagram": [("tip", "Ang pinakakaraniwang mali sa DFD ay ang pagguhit nito na parang flowchart (may desisyon at pagkakasunod). Tanungin ang sarili: **anong data** ang gumagalaw, hindi \"ano ang susunod na hakbang\".",
   "The most common DFD mistake is drawing it like a flowchart (with decisions and order). Ask yourself **what data** moves, not \"what's the next step\".")],
 "Paano mag-present ng diagram": [("tip", "I-practice ang paliwanag nang malakas gamit ang timer. Kung lampas 2 minuto ang isang diagram, malamang masyado itong marami — hatiin.",
   "Practice the explanation out loud with a timer. If one diagram takes more than 2 minutes, it probably holds too much — split it.")],
},
"typescript": {
 "Classes": [("tip", "Hindi kailangan ng class para sa lahat. Para sa simpleng data, sapat na ang `interface` + plain object; gumamit ng class kapag may **state na binabantayan** (hal. balance na may rules).",
   "You don't need a class for everything. For plain data, an `interface` + a plain object is enough; use a class when there's **state to protect** (e.g. a balance with rules).")],
 "Utility types": [("tip", "Kapag paulit-ulit mong kinokopya ang halos parehong interface, malamang may utility type para doon (`Omit`, `Pick`, `Partial`).",
   "If you keep copying nearly identical interfaces, there's probably a utility type for it (`Omit`, `Pick`, `Partial`).")],
 "Discriminated unions at exhaustive checks": [("why", "Ang discriminated union ay ginagawang **imposibleng** magkaroon ng maling kombinasyon (hal. `status: \"ok\"` pero may `error`). Mas mabuting hindi na mangyari ang bug kaysa hulihin ito mamaya.",
   "A discriminated union makes invalid combinations **impossible** (e.g. `status: \"ok\"` with an `error`). It's better for a bug to be impossible than to catch it later.")],
},
"csharp": {
 "Loops": [("tip", "Mas gusto ang `foreach` kapag hindi kailangan ang index — mas maikli at walang off-by-one.",
   "Prefer `foreach` when you don't need the index — it's shorter and has no off-by-one errors.")],
 "Exceptions": [("warn", "Huwag mag-`catch (Exception) { }` na walang laman. Kahit papaano, i-log ang `ex.Message` — kung hindi, hindi mo malalaman kung bakit tahimik na nabigo ang program.",
   "Never write an empty `catch (Exception) { }`. At least log `ex.Message` — otherwise you'll never know why the program failed silently.")],
 "Async at await": [("tip", "Pangalanan ang async method na may `Async` sa dulo (`LoadStudentsAsync`) — ito ang convention ng .NET, at agad mong makikita kung kailangan ng `await`.",
   "Name async methods with an `Async` suffix (`LoadStudentsAsync`) — it's the .NET convention, and you'll see at a glance that it needs `await`.")],
},
}
