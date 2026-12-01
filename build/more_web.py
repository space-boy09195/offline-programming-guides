# New sections + tips for HTML, CSS, JavaScript, PHP (bilingual)

NEW = {
"html": [
("Easy", dict(title="Special characters, entities at comments", title_en="Special characters, entities and comments",
body="""
May mga character na may espesyal na kahulugan sa HTML, gaya ng `<` at `&`. Kapag gusto mong **ipakita** ang mga ito bilang text, gumamit ng **entity**: nagsisimula sa `&` at nagtatapos sa `;`.

| Gusto mong ipakita | Isulat | Bakit |
|---|---|---|
| `<` | `&lt;` | baka akalain ng browser na tag |
| `>` | `&gt;` | kapares ng `&lt;` |
| `&` | `&amp;` | simula ito ng bawat entity |
| `"` | `&quot;` | sa loob ng attribute value |
| © ™ → | `&copy;` `&trade;` `&rarr;` | mga simbolo |
| (space na hindi napuputol) | `&nbsp;` | hal. `10&nbsp;kg` para hindi maghiwalay sa dulo ng linya |

```html
<p>Sa HTML, ang &lt;p&gt; ay para sa paragraph.</p>
<p>Tom &amp; Jerry &copy; 2026</p>
<p>Presyo: ₱1,250&nbsp;lang</p>

<!-- Ito ay comment: hindi ipinapakita ng browser. -->
<!-- Gamitin para mag-iwan ng paalala o pansamantalang itago ang code. -->
```

- Dahil `<meta charset="UTF-8">` ang gamit mo, puwede mo nang i-type nang direkta ang `₱`, `ñ`, `é` at emoji. Ang entity ay kailangan lang talaga para sa `<`, `>` at `&`.
- **Ang comment ay nakikita pa rin** ng kahit sino gamit ang *View Source*. Huwag maglagay ng password o sikreto rito.
- Hindi puwedeng mag-nest ng comment (`<!-- <!-- --> -->`).
""",
body_en="""
Some characters have a special meaning in HTML, like `<` and `&`. When you want to **display** them as text, use an **entity**: it starts with `&` and ends with `;`.

| To display | Write | Why |
|---|---|---|
| `<` | `&lt;` | the browser might think it's a tag |
| `>` | `&gt;` | the partner of `&lt;` |
| `&` | `&amp;` | it starts every entity |
| `"` | `&quot;` | inside an attribute value |
| © ™ → | `&copy;` `&trade;` `&rarr;` | symbols |
| (a space that never breaks) | `&nbsp;` | e.g. `10&nbsp;kg` so the two never split across lines |

```html
<p>In HTML, &lt;p&gt; is for paragraphs.</p>
<p>Tom &amp; Jerry &copy; 2026</p>
<p>Price: ₱1,250&nbsp;only</p>

<!-- This is a comment: the browser doesn't show it. -->
<!-- Use it to leave notes or temporarily hide code. -->
```

- Because you use `<meta charset="UTF-8">`, you can type `₱`, `ñ`, `é` and emoji directly. Entities are really only needed for `<`, `>` and `&`.
- **Comments are still visible** to anyone who uses *View Source*. Never put passwords or secrets in them.
- Comments can't be nested (`<!-- <!-- --> -->`).
""")),
("Intermediate", dict(title="Interactive na elements kahit walang JavaScript", title_en="Interactive elements without JavaScript",
body="""
May mga built-in na element ang HTML na interactive na agad — walang kailangang JavaScript.

### `<details>` at `<summary>`: accordion / FAQ
```html
<details>
    <summary>Paano mag-enroll?</summary>
    <p>Pumunta sa registrar dala ang Form 138 at 2 ID picture.</p>
</details>

<details open>
    <summary>Bukas na agad (dahil sa open)</summary>
    <p>Lumalabas ang laman pag-load ng page.</p>
</details>
```
I-click ang summary para buksan o isara. Ang `open` attribute ay nagpapabukas dito sa simula.

### Progress, meter at datalist
```html
<label>Download: <progress value="70" max="100">70%</progress></label>

<label>Baterya: <meter value="0.2" low="0.3" high="0.7" optimum="1">20%</meter></label>

<label for="lang">Language:</label>
<input id="lang" list="langs" placeholder="Mag-type...">
<datalist id="langs">
    <option value="Python"><option value="JavaScript"><option value="Java">
</datalist>
```
- `<progress>` — gaano na katagal ang isang gawain.
- `<meter>` — sukat sa loob ng range (nagiging pula/dilaw ang kulay kapag `low`/`high`).
- `<datalist>` — mga suggestion habang nagta-type, pero puwede pa ring mag-type ng iba.

### `<dialog>`: popup
```html
<dialog id="box">
    <p>Na-save na ang iyong form!</p>
    <form method="dialog"><button>Isara</button></form>
</dialog>
<button onclick="box.showModal()">Ipakita</button>
```
Ang `<form method="dialog">` ay nagsasara ng dialog nang hindi nagpapadala ng data. (Ang pagbukas ay kailangan ng isang linya ng JS: `showModal()`.)
""",
body_en="""
HTML has built-in elements that are interactive right away — no JavaScript needed.

### `<details>` and `<summary>`: accordion / FAQ
```html
<details>
    <summary>How do I enroll?</summary>
    <p>Go to the registrar with your Form 138 and 2 ID pictures.</p>
</details>

<details open>
    <summary>Already open (because of open)</summary>
    <p>The content shows when the page loads.</p>
</details>
```
Click the summary to open or close it. The `open` attribute makes it start open.

### Progress, meter and datalist
```html
<label>Download: <progress value="70" max="100">70%</progress></label>

<label>Battery: <meter value="0.2" low="0.3" high="0.7" optimum="1">20%</meter></label>

<label for="lang">Language:</label>
<input id="lang" list="langs" placeholder="Start typing...">
<datalist id="langs">
    <option value="Python"><option value="JavaScript"><option value="Java">
</datalist>
```
- `<progress>` — how far along a task is.
- `<meter>` — a measurement within a range (its color turns red/yellow at `low`/`high`).
- `<datalist>` — suggestions while typing, but the user can still type something else.

### `<dialog>`: a popup
```html
<dialog id="box">
    <p>Your form has been saved!</p>
    <form method="dialog"><button>Close</button></form>
</dialog>
<button onclick="box.showModal()">Show</button>
```
`<form method="dialog">` closes the dialog without sending any data. (Opening it takes one line of JS: `showModal()`.)
""")),
],

"css": [
("Intermediate", dict(title="Pseudo-elements at modern selectors", title_en="Pseudo-elements and modern selectors",
body="""
### `::before` at `::after`: dagdag na content gamit ang CSS
Gumagawa sila ng "pekeng" element sa simula o dulo ng laman. Kailangan lagi ng `content`.
```css
.required::after {
    content: " *";
    color: crimson;
}
blockquote::before {
    content: "“";
    font-size: 2em;
    color: #999;
}
```
```html
<label class="required">Email</label>
<blockquote>Practice makes progress.</blockquote>
```
Para sa decoration lang ito — hindi nababasa nang maayos ng screen reader, kaya huwag ilagay dito ang importanteng text.

### Mga kapaki-pakinabang na pseudo-class
```css
li:first-child  { font-weight: bold; }
li:last-child   { border-bottom: none; }
li:not(.done)   { color: black; }            /* lahat maliban sa .done */
input:invalid   { border-color: crimson; }    /* gamit ang required, type="email", atbp. */
a:focus-visible { outline: 3px solid orange; }/* para sa keyboard users */
```

### `:is()` at `:has()`
```css
/* Sa halip na: header a, footer a, nav a { ... } */
:is(header, footer, nav) a { text-decoration: none; }

/* :has() = "parent na may laman na ..." */
.card:has(img) { padding-top: 0; }           /* card na may larawan */
form:has(input:invalid) button { opacity: .5; }
```
Ang `:has()` ay ang matagal nang hinihintay na "parent selector". Suportado na ito ng mga modernong browser.
""",
body_en="""
### `::before` and `::after`: extra content from CSS
They create a "fake" element at the start or end of the content. They always need `content`.
```css
.required::after {
    content: " *";
    color: crimson;
}
blockquote::before {
    content: "“";
    font-size: 2em;
    color: #999;
}
```
```html
<label class="required">Email</label>
<blockquote>Practice makes progress.</blockquote>
```
Use them for decoration only — screen readers don't read them reliably, so don't put important text there.

### Useful pseudo-classes
```css
li:first-child  { font-weight: bold; }
li:last-child   { border-bottom: none; }
li:not(.done)   { color: black; }            /* everything except .done */
input:invalid   { border-color: crimson; }    /* uses required, type="email", etc. */
a:focus-visible { outline: 3px solid orange; }/* for keyboard users */
```

### `:is()` and `:has()`
```css
/* Instead of: header a, footer a, nav a { ... } */
:is(header, footer, nav) a { text-decoration: none; }

/* :has() = "a parent that contains ..." */
.card:has(img) { padding-top: 0; }           /* a card with an image */
form:has(input:invalid) button { opacity: .5; }
```
`:has()` is the long-awaited "parent selector". Modern browsers support it.
""")),
("Hard", dict(title="Modern na sizing: clamp(), aspect-ratio at object-fit", title_en="Modern sizing: clamp(), aspect-ratio and object-fit",
body="""
### `min()`, `max()` at `clamp()`
```css
h1 {
    /* hindi bababa sa 1.6rem, hindi lalampas sa 3rem, at lumalaki kasabay ng screen */
    font-size: clamp(1.6rem, 4vw + 1rem, 3rem);
}
.container {
    width: min(100% - 2rem, 960px);   /* puno sa phone, max 960px sa desktop */
    margin-inline: auto;               /* naka-center */
}
```
Ang `clamp(MIN, GUSTO, MAX)` ay nagbibigay ng responsive na laki **nang walang media query**.

### `aspect-ratio` at `object-fit`
```css
.thumb {
    width: 100%;
    aspect-ratio: 16 / 9;   /* laging 16:9 ang kahon */
    object-fit: cover;      /* punuin ang kahon, i-crop ang sobra */
    border-radius: 12px;
}
.avatar {
    width: 64px;
    aspect-ratio: 1;        /* perpektong square */
    object-fit: cover;
    border-radius: 50%;     /* bilog */
}
```
```html
<img class="thumb" src="beach.jpg" alt="Beach sa Batangas">
<img class="avatar" src="me.jpg" alt="Profile picture">
```
- `object-fit: cover` — puno, may crop. `contain` — buo ang image, may bakanteng space.
- Dahil sa `aspect-ratio`, hindi "tumatalon" ang page habang naglo-load ang images.

### Dark mode na sumusunod sa system
```css
:root { --bg: white; --text: #222; }
@media (prefers-color-scheme: dark) {
    :root { --bg: #111; --text: #eee; }
}
body { background: var(--bg); color: var(--text); }
```
""",
body_en="""
### `min()`, `max()` and `clamp()`
```css
h1 {
    /* never below 1.6rem, never above 3rem, and grows with the screen */
    font-size: clamp(1.6rem, 4vw + 1rem, 3rem);
}
.container {
    width: min(100% - 2rem, 960px);   /* full width on phones, max 960px on desktop */
    margin-inline: auto;               /* centered */
}
```
`clamp(MIN, PREFERRED, MAX)` gives you responsive sizes **without a media query**.

### `aspect-ratio` and `object-fit`
```css
.thumb {
    width: 100%;
    aspect-ratio: 16 / 9;   /* the box is always 16:9 */
    object-fit: cover;      /* fill the box, crop the rest */
    border-radius: 12px;
}
.avatar {
    width: 64px;
    aspect-ratio: 1;        /* a perfect square */
    object-fit: cover;
    border-radius: 50%;     /* a circle */
}
```
```html
<img class="thumb" src="beach.jpg" alt="A beach in Batangas">
<img class="avatar" src="me.jpg" alt="Profile picture">
```
- `object-fit: cover` — fills the box, with cropping. `contain` — shows the whole image, with empty space.
- Thanks to `aspect-ratio`, the page doesn't "jump" while images load.

### Dark mode that follows the system
```css
:root { --bg: white; --text: #222; }
@media (prefers-color-scheme: dark) {
    :root { --bg: #111; --text: #eee; }
}
body { background: var(--bg); color: var(--text); }
```
""")),
],

"javascript": [
("Intermediate", dict(title="Modern syntax: destructuring, spread at optional chaining", title_en="Modern syntax: destructuring, spread and optional chaining",
body="""
Mga shortcut na makikita mo sa halos lahat ng modernong JavaScript code.

```javascript
// Destructuring: kunin ang laman ng object/array papunta sa variables
const student = { name: "Ana", course: "BSIT", gpa: 1.5 };
const { name, gpa } = student;
console.log(name, gpa);

const [first, second, ...rest] = [10, 20, 30, 40];
console.log(first, second, rest);

// Default value at pagpalit ng pangalan
const { year = 1, course: program } = student;
console.log(year, program);

// Spread: kopyahin o pagsamahin
const more = { ...student, year: 2 };      // bagong object, hindi nagagalaw ang dati
const nums = [...[1, 2], ...[3, 4]];
console.log(more, nums);
console.log(Math.max(...nums));

// Optional chaining at nullish coalescing
const user = { profile: null };
console.log(user.profile?.email);          // undefined, hindi error
console.log(user.profile?.email ?? "walang email");

// Swap nang walang temp variable
let a = 1, b = 2;
[a, b] = [b, a];
console.log(a, b);
```

- Ang `?.` ay humihinto at nagbibigay ng `undefined` kapag `null`/`undefined` ang nasa kaliwa.
- `??` vs `||`: ang `??` ay gumagamit lang ng default kapag `null`/`undefined`; ang `||` ay pati sa `0` at `""`.

```javascript
const qty = 0;
console.log(qty || 10);   // 10  (mali! 0 ang gusto)
console.log(qty ?? 10);   // 0
```
""",
body_en="""
Shortcuts you'll see in almost every piece of modern JavaScript.

```javascript
// Destructuring: pull values out of an object/array into variables
const student = { name: "Ana", course: "BSIT", gpa: 1.5 };
const { name, gpa } = student;
console.log(name, gpa);

const [first, second, ...rest] = [10, 20, 30, 40];
console.log(first, second, rest);

// Default values and renaming
const { year = 1, course: program } = student;
console.log(year, program);

// Spread: copy or merge
const more = { ...student, year: 2 };      // a new object; the original is untouched
const nums = [...[1, 2], ...[3, 4]];
console.log(more, nums);
console.log(Math.max(...nums));

// Optional chaining and nullish coalescing
const user = { profile: null };
console.log(user.profile?.email);          // undefined, not an error
console.log(user.profile?.email ?? "no email");

// Swap without a temp variable
let a = 1, b = 2;
[a, b] = [b, a];
console.log(a, b);
```

- `?.` stops and gives `undefined` when the left side is `null`/`undefined`.
- `??` vs `||`: `??` uses the default only for `null`/`undefined`; `||` also does it for `0` and `""`.

```javascript
const qty = 0;
console.log(qty || 10);   // 10  (wrong! we wanted 0)
console.log(qty ?? 10);   // 0
```
""",
ex=[dict(t="Pagsamahin ang settings", t_en="Merge settings",
 q="May `defaults` at `userSettings`. Gumawa ng final settings kung saan nananaig ang user, at i-print ang `theme` at `fontSize`.",
 q_en="You have `defaults` and `userSettings`. Build the final settings where the user's values win, then print `theme` and `fontSize`.",
 hint="Ang huling spread ang nananalo: `{ ...defaults, ...userSettings }`.",
 hint_en="The last spread wins: `{ ...defaults, ...userSettings }`.",
 sol="""```javascript
const defaults = { theme: "light", fontSize: 16, sidebar: true };
const userSettings = { theme: "dark" };
const settings = { ...defaults, ...userSettings };
const { theme, fontSize } = settings;
console.log(theme, fontSize);
console.log(settings);
```""")])),
("Hard", dict(title="Map, Set at mas maraming string methods", title_en="Map, Set and more string methods",
body="""
### Set: listahan na walang duplicate
```javascript
const tags = new Set(["js", "css", "js", "html"]);
console.log(tags.size);           // 3
tags.add("php");
console.log(tags.has("css"));     // true
const unique = [...new Set([3, 1, 3, 2, 1])];
console.log(unique);              // [3, 1, 2]
```

### Map: key-value na kahit anong type ang key
```javascript
const stock = new Map();
stock.set("pen", 12).set("notebook", 5);
stock.set("pen", stock.get("pen") - 2);
for (const [item, qty] of stock) {
  console.log(`${item}: ${qty}`);
}
console.log(stock.has("eraser"), stock.size);
```
Gamitin ang `Map` kapag madalas magdagdag/magbura ng keys, o kapag hindi string ang key. Para sa simpleng data na ise-save bilang JSON, mas bagay ang plain object.

### Mga string method na madalas gamitin
```javascript
const s = "  Hello, World  ";
console.log(s.trim());
console.log("ana".padStart(6, "*"), "7".padStart(3, "0"));
console.log("a-b-c".replaceAll("-", "/"));
console.log("JavaScript".includes("Script"), "file.txt".endsWith(".txt"));
console.log("ha".repeat(3));
console.log("Juan Dela Cruz".split(" ").map(w => w[0]).join(""));  // JDC
```
""",
body_en="""
### Set: a list with no duplicates
```javascript
const tags = new Set(["js", "css", "js", "html"]);
console.log(tags.size);           // 3
tags.add("php");
console.log(tags.has("css"));     // true
const unique = [...new Set([3, 1, 3, 2, 1])];
console.log(unique);              // [3, 1, 2]
```

### Map: key-value where the key can be any type
```javascript
const stock = new Map();
stock.set("pen", 12).set("notebook", 5);
stock.set("pen", stock.get("pen") - 2);
for (const [item, qty] of stock) {
  console.log(`${item}: ${qty}`);
}
console.log(stock.has("eraser"), stock.size);
```
Use a `Map` when you often add/remove keys, or when keys aren't strings. For simple data you'll save as JSON, a plain object fits better.

### Frequently used string methods
```javascript
const s = "  Hello, World  ";
console.log(s.trim());
console.log("ana".padStart(6, "*"), "7".padStart(3, "0"));
console.log("a-b-c".replaceAll("-", "/"));
console.log("JavaScript".includes("Script"), "file.txt".endsWith(".txt"));
console.log("ha".repeat(3));
console.log("Juan Dela Cruz".split(" ").map(w => w[0]).join(""));  // JDC
```
""",
ex=[dict(t="Bilangin ang mga salita", t_en="Count words",
 q="Bilangin kung ilang beses lumabas ang bawat salita sa isang pangungusap (hindi case-sensitive) gamit ang `Map`.",
 q_en="Count how many times each word appears in a sentence (case-insensitive) using a `Map`.",
 sol="""```javascript
const text = "The cat and the dog and THE bird";
const freq = new Map();
for (const w of text.toLowerCase().split(" ")) {
  freq.set(w, (freq.get(w) ?? 0) + 1);
}
for (const [w, n] of freq) console.log(w, n);
```""")])),
],

"php": [
("Easy", dict(title="Dates, numbers at math", title_en="Dates, numbers and math",
body="""
```php
<?php
date_default_timezone_set("Asia/Manila");

// Mga petsa
$d = new DateTime("2026-06-15");
echo $d->format("F j, Y"), "\\n";          // June 15, 2026
echo $d->format("l"), "\\n";               // araw ng linggo
$due = (clone $d)->modify("+30 days");
echo $due->format("Y-m-d"), "\\n";
$diff = (new DateTime("2026-01-01"))->diff($d);
echo $diff->days, " days\\n";

// Numbers at pera
echo number_format(1234567.891, 2), "\\n";   // 1,234,567.89
echo round(2.675, 2), " ", floor(7.9), " ", ceil(7.1), "\\n";
echo intdiv(17, 5), " ", 17 % 5, "\\n";      // 3 2
echo max(4, 9, 2), " ", min([4, 9, 2]), "\\n";
echo abs(-5), " ", sqrt(49), " ", 2 ** 10, "\\n";
```

- Laging i-set ang **timezone** sa simula (o sa `php.ini`); kung hindi, UTC ang gagamitin at puwedeng mali ang araw.
- Format letters: `Y` taon, `m` buwan (01–12), `d` araw, `H:i` oras:minuto, `F` pangalan ng buwan, `l` pangalan ng araw.
- Para sa random: `random_int(1, 6)` — mas ligtas ito kaysa `rand()`.
- Para sa pera sa totoong sistema, mas ligtas mag-store bilang **centavos (integer)** para iwas rounding error.
""",
body_en="""
```php
<?php
date_default_timezone_set("Asia/Manila");

// Dates
$d = new DateTime("2026-06-15");
echo $d->format("F j, Y"), "\\n";          // June 15, 2026
echo $d->format("l"), "\\n";               // day of the week
$due = (clone $d)->modify("+30 days");
echo $due->format("Y-m-d"), "\\n";
$diff = (new DateTime("2026-01-01"))->diff($d);
echo $diff->days, " days\\n";

// Numbers and money
echo number_format(1234567.891, 2), "\\n";   // 1,234,567.89
echo round(2.675, 2), " ", floor(7.9), " ", ceil(7.1), "\\n";
echo intdiv(17, 5), " ", 17 % 5, "\\n";      // 3 2
echo max(4, 9, 2), " ", min([4, 9, 2]), "\\n";
echo abs(-5), " ", sqrt(49), " ", 2 ** 10, "\\n";
```

- Always set the **timezone** at the start (or in `php.ini`); otherwise UTC is used and the date can be wrong.
- Format letters: `Y` year, `m` month (01–12), `d` day, `H:i` hour:minute, `F` month name, `l` day name.
- For random numbers: `random_int(1, 6)` — safer than `rand()`.
- For money in a real system, it's safer to store **centavos (integers)** to avoid rounding errors.
""")),
("Intermediate", dict(title="Pagbasa at pagsulat ng files: text, CSV at JSON", title_en="Reading and writing files: text, CSV and JSON",
body="""
Hindi lahat ng app ay kailangan ng database. Para sa maliit na data, sapat na ang file.

```php
<?php
// Text
file_put_contents("log.txt", "Started\\n");
file_put_contents("log.txt", "Saved a record\\n", FILE_APPEND);
echo file_get_contents("log.txt");

foreach (file("log.txt", FILE_IGNORE_NEW_LINES) as $i => $line) {
    echo ($i + 1) . ": $line\\n";
}

// JSON: array <-> file
$todos = [["task" => "Review notes", "done" => false],
          ["task" => "Submit project", "done" => true]];
file_put_contents("todos.json", json_encode($todos, JSON_PRETTY_PRINT));
$loaded = json_decode(file_get_contents("todos.json"), true);   // true = array
echo count($loaded) . " todos, first: " . $loaded[0]["task"] . "\\n";

// CSV
$f = fopen("grades.csv", "r");
$header = fgetcsv($f);
while (($row = fgetcsv($f)) !== false) {
    $r = array_combine($header, $row);
    echo "{$r['name']} ({$r['course']}): {$r['grade']}\\n";
}
fclose($f);
```

- `file_exists($path)` bago magbasa para iwas warning.
- Huwag gamitin ang input ng user bilang filename nang direkta (`../../etc/passwd`!). Gumamit ng `basename()` o sarili mong pangalan.
- Kapag sabay-sabay ang nagsusulat (maraming users), gamitin ang `LOCK_EX`: `file_put_contents($f, $data, LOCK_EX)` — o lumipat na sa database.
""",
body_en="""
Not every app needs a database. For small data, a file is enough.

```php
<?php
// Text
file_put_contents("log.txt", "Started\\n");
file_put_contents("log.txt", "Saved a record\\n", FILE_APPEND);
echo file_get_contents("log.txt");

foreach (file("log.txt", FILE_IGNORE_NEW_LINES) as $i => $line) {
    echo ($i + 1) . ": $line\\n";
}

// JSON: array <-> file
$todos = [["task" => "Review notes", "done" => false],
          ["task" => "Submit project", "done" => true]];
file_put_contents("todos.json", json_encode($todos, JSON_PRETTY_PRINT));
$loaded = json_decode(file_get_contents("todos.json"), true);   // true = array
echo count($loaded) . " todos, first: " . $loaded[0]["task"] . "\\n";

// CSV
$f = fopen("grades.csv", "r");
$header = fgetcsv($f);
while (($row = fgetcsv($f)) !== false) {
    $r = array_combine($header, $row);
    echo "{$r['name']} ({$r['course']}): {$r['grade']}\\n";
}
fclose($f);
```

- Use `file_exists($path)` before reading to avoid warnings.
- Never use user input as a filename directly (`../../etc/passwd`!). Use `basename()` or your own name.
- When many users write at the same time, use `LOCK_EX`: `file_put_contents($f, $data, LOCK_EX)` — or move to a database.
""")),
],
}

TIPS = {
"html": {
 "Ang basic na skeleton ng page": [("tip", "Sa VS Code, i-type ang `!` sa bagong `.html` file at pindutin ang Tab — awtomatikong lalabas ang buong skeleton.",
   "In VS Code, type `!` in a new `.html` file and press Tab — the whole skeleton appears automatically.")],
 "Forms at inputs": [("warn", "Ang validation sa HTML (`required`, `type=\"email\"`) ay para sa ginhawa ng user lang. Laging i-validate ulit sa server — madaling lampasan ang HTML validation.",
   "HTML validation (`required`, `type=\"email\"`) is only for the user's convenience. Always validate again on the server — HTML validation is easy to bypass.")],
 "Links at images": [("tip", "Laging lagyan ng `width` at `height` (o CSS `aspect-ratio`) ang `<img>` para hindi tumatalon ang page habang naglo-load. Para sa maraming larawan, idagdag ang `loading=\"lazy\"`.",
   "Always give `<img>` a `width` and `height` (or a CSS `aspect-ratio`) so the page doesn't jump while loading. For many images, add `loading=\"lazy\"`.")],
 "Semantic HTML at page layout": [("why", "Ang tamang tag ay tumutulong sa screen readers, sa Google (SEO), at sa iyo mismo pagbalik mo sa code pagkalipas ng ilang buwan.",
   "The right tag helps screen readers, Google (SEO), and you yourself when you come back to the code months later.")],
},
"css": {
 "Ang Box Model": [("tip", "Ilagay ito sa simula ng bawat project: `*, *::before, *::after { box-sizing: border-box; }`. Mas madali nang hulaan ang laki ng bawat kahon.",
   "Put this at the start of every project: `*, *::before, *::after { box-sizing: border-box; }`. Box sizes become much easier to predict.")],
 "Flexbox (1-dimensional layout)": [("tip", "Flexbox para sa isang hilera o column (navbar, toolbar, card row). Grid para sa buong page layout o kapag may rows at columns na sabay.",
   "Flexbox for a single row or column (navbar, toolbar, a row of cards). Grid for whole-page layouts or when you have rows and columns together.")],
 "Cascade, specificity at inheritance": [("warn", "Iwasan ang `!important` at ang mga selector na may `#id`. Kapag ginamit mo sila, mas mahirap na silang talunin, at magkakaroon ka ng \"specificity war\".",
   "Avoid `!important` and selectors with `#id`. Once you use them they're hard to override, and you end up in a \"specificity war\".")],
 "Responsive design at media queries": [("tip", "Mag-design muna para sa **phone** (mobile-first), tapos magdagdag ng `@media (min-width: ...)` para sa mas malalaking screen. Mas maikli ang CSS sa ganitong paraan.",
   "Design for **phones** first (mobile-first), then add `@media (min-width: ...)` for bigger screens. Your CSS ends up shorter this way.")],
},
"javascript": {
 "Variables, types at console.log": [("tip", "Gawing default ang `const`. Gamitin lang ang `let` kapag talagang magbabago ang value. Huwag nang gamitin ang `var`.",
   "Make `const` your default. Use `let` only when the value really changes. Don't use `var` anymore.")],
 "Conditions": [("warn", "Laging `===` at `!==`. Ang `==` ay nagko-convert ng type: `\"0\" == 0` at `\"\" == 0` ay parehong `true`.",
   "Always use `===` and `!==`. `==` converts types: `\"0\" == 0` and `\"\" == 0` are both `true`.")],
 "DOM at events (browser)": [("tip", "Para sa listahan na maraming item, maglagay ng isang listener sa parent (**event delegation**) at gamitin ang `e.target.closest(\"li\")` sa halip na listener sa bawat item.",
   "For a list with many items, put one listener on the parent (**event delegation**) and use `e.target.closest(\"li\")` instead of one listener per item.")],
 "Asynchronous JS: callbacks, Promises, async/await": [("why", "Hindi naghihintay ang JavaScript: kapag may matagal na gawain (network, file), nagpapatuloy ito at bumabalik kapag tapos na. Kaya kailangan ang `await` para makuha ang resulta.",
   "JavaScript doesn't wait: for slow work (network, files) it keeps going and comes back when it's done. That's why you need `await` to get the result.")],
},
"php": {
 "Forms: GET at POST": [("tip", "Gamitin ang **POST** sa pagbabago ng data (login, save, delete) at **GET** sa paghahanap/pagtingin. Pagkatapos ng successful na POST, mag-`header(\"Location: ...\")` para hindi maulit ang submit kapag nag-refresh (Post/Redirect/Get).",
   "Use **POST** for changing data (login, save, delete) and **GET** for searching/viewing. After a successful POST, `header(\"Location: ...\")` so a refresh doesn't resubmit (Post/Redirect/Get).")],
 "Database gamit ang PDO (MySQL)": [("warn", "Hindi kailanman `\"... WHERE id = $id\"`. Laging prepared statement na may `?` o `:name` — kahit sa tingin mo ay number lang ang darating.",
   "Never `\"... WHERE id = $id\"`. Always a prepared statement with `?` or `:name` — even if you think only a number will arrive.")],
 "Strings": [("tip", "Bago mag-`echo` ng anumang galing sa user, `htmlspecialchars()`. Gumawa ng maikling helper: `function e($s) { return htmlspecialchars($s, ENT_QUOTES); }`.",
   "Before you `echo` anything that came from a user, `htmlspecialchars()` it. Make a short helper: `function e($s) { return htmlspecialchars($s, ENT_QUOTES); }`.")],
},
}
