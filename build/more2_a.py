# Batch 2 (part A): one more topic + one practice project for HTML, CSS, JavaScript, PHP, Python, SQL

NEW = {
"html": [
("Hard", dict(title="Responsive images at bilis ng page", title_en="Responsive images and page speed",
body="""
Ang malalaking larawan ang pinakakaraniwang dahilan ng mabagal na page, lalo na sa mobile data.

```html
<!-- 1. Lazy loading: kinukuha lang kapag malapit nang makita -->
<img src="gallery-1.jpg" alt="Class picture" width="800" height="600" loading="lazy">

<!-- 2. srcset: pinipili ng browser ang tamang laki -->
<img src="campus-800.jpg"
     srcset="campus-400.jpg 400w, campus-800.jpg 800w, campus-1600.jpg 1600w"
     sizes="(max-width: 600px) 100vw, 50vw"
     alt="Campus building" width="800" height="533">

<!-- 3. picture: ibang format o ibang crop depende sa screen -->
<picture>
    <source srcset="hero.avif" type="image/avif">
    <source srcset="hero.webp" type="image/webp">
    <img src="hero.jpg" alt="Students at the library" width="1200" height="600">
</picture>
```

| Gawin | Bakit |
|---|---|
| `width` + `height` sa bawat `<img>` | hindi tumatalon ang layout habang naglo-load |
| `loading="lazy"` (maliban sa unang larawan sa taas) | hindi dina-download ang hindi pa nakikita |
| WebP/AVIF sa halip na malaking PNG/JPG | 30–70% na mas maliit |
| I-resize bago i-upload (hal. max 1600px) | ang 4000px na photo mula sa phone ay sobra para sa web |
| `<script defer>` | hindi hinaharangan ng JS ang pag-display ng page |

- Sa `srcset`, ang `400w` ay ang tunay na lapad ng file. Ang `sizes` ay nagsasabi kung gaano kalaki ito ipapakita.
- Subukan sa DevTools → **Network** (i-set sa "Slow 4G") at **Lighthouse** para makita ang score ng bilis.
""",
body_en="""
Large images are the most common reason pages are slow, especially on mobile data.

```html
<!-- 1. Lazy loading: fetched only when it's about to be seen -->
<img src="gallery-1.jpg" alt="Class picture" width="800" height="600" loading="lazy">

<!-- 2. srcset: the browser picks the right size -->
<img src="campus-800.jpg"
     srcset="campus-400.jpg 400w, campus-800.jpg 800w, campus-1600.jpg 1600w"
     sizes="(max-width: 600px) 100vw, 50vw"
     alt="Campus building" width="800" height="533">

<!-- 3. picture: a different format or crop depending on the screen -->
<picture>
    <source srcset="hero.avif" type="image/avif">
    <source srcset="hero.webp" type="image/webp">
    <img src="hero.jpg" alt="Students at the library" width="1200" height="600">
</picture>
```

| Do this | Why |
|---|---|
| `width` + `height` on every `<img>` | the layout doesn't jump while loading |
| `loading="lazy"` (except the first image at the top) | images not yet visible aren't downloaded |
| WebP/AVIF instead of big PNG/JPG | 30–70% smaller |
| Resize before uploading (e.g. max 1600px) | a 4000px phone photo is far too big for the web |
| `<script defer>` | JS doesn't block the page from showing |

- In `srcset`, `400w` is the file's real width. `sizes` says how big it will be displayed.
- Test it in DevTools → **Network** (set to "Slow 4G") and **Lighthouse** to see your speed score.
""")),
("Hard", dict(title="Practice project: personal portfolio page", title_en="Practice project: a personal portfolio page",
body="""
Gumawa ng isang page na nagpapakilala sa iyo. Gamitin lang ang HTML (at kaunting CSS sa `<style>`).

**Mga hakbang**
1. Gawin ang skeleton: `<!DOCTYPE html>`, `<head>` na may `charset`, `viewport` at `<title>`.
2. Hatiin ang page gamit ang semantic tags: `<header>` + `<nav>`, `<main>` na may mga `<section>`, `<footer>`.
3. Lagyan ng `id` ang bawat section para gumana ang mga link sa nav (`href="#projects"`).
4. Projects: listahan ng mga `<article>` na may title, maikling description at link.
5. Contact: isang `<form>` na may `<label>` sa bawat input.
6. I-check: lahat ba ng `<img>` ay may `alt`? Isa lang ba ang `<h1>`? Gumagana ba ang Tab key sa form?

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Juan Dela Cruz — Portfolio</title>
    <style>
        body { font-family: system-ui, sans-serif; max-width: 760px; margin: auto; padding: 1rem; line-height: 1.6; }
        nav a { margin-right: 1rem; }
        article { border: 1px solid #ddd; border-radius: 10px; padding: .5rem 1rem; margin: .8rem 0; }
        label { display: block; margin-top: .6rem; }
        input, textarea { width: 100%; padding: .4rem; }
    </style>
</head>
<body>
    <header>
        <h1>Juan Dela Cruz</h1>
        <p>BSIT student · Web developer in training</p>
        <nav><a href="#about">About</a><a href="#projects">Projects</a><a href="#contact">Contact</a></nav>
    </header>

    <main>
        <section id="about">
            <h2>About me</h2>
            <p>I enjoy building simple tools that solve everyday problems.</p>
            <ul><li>HTML &amp; CSS</li><li>Python</li><li>SQL</li></ul>
        </section>

        <section id="projects">
            <h2>Projects</h2>
            <article>
                <h3>Grade Calculator</h3>
                <p>Computes averages and remarks from a CSV file.</p>
                <a href="https://github.com/">View code</a>
            </article>
            <article>
                <h3>Barangay Clinic Queue</h3>
                <p>A simple queue page for a local clinic.</p>
            </article>
        </section>

        <section id="contact">
            <h2>Contact</h2>
            <form action="#" method="post">
                <label for="name">Name</label>
                <input id="name" name="name" required>
                <label for="msg">Message</label>
                <textarea id="msg" name="msg" rows="4" required></textarea>
                <p><button type="submit">Send</button></p>
            </form>
        </section>
    </main>

    <footer><p>&copy; 2026 Juan Dela Cruz</p></footer>
</body>
</html>
```

**Dagdag na hamon:** dark mode gamit ang `prefers-color-scheme`, isang `<details>` na FAQ, at i-upload sa GitHub Pages.
""",
body_en="""
Build one page that introduces you. Use only HTML (and a little CSS in `<style>`).

**Steps**
1. Write the skeleton: `<!DOCTYPE html>`, a `<head>` with `charset`, `viewport` and `<title>`.
2. Divide the page with semantic tags: `<header>` + `<nav>`, a `<main>` with `<section>`s, a `<footer>`.
3. Give each section an `id` so the nav links work (`href="#projects"`).
4. Projects: a list of `<article>`s, each with a title, a short description and a link.
5. Contact: a `<form>` with a `<label>` for every input.
6. Check: does every `<img>` have `alt`? Is there only one `<h1>`? Does the Tab key work in the form?

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Juan Dela Cruz — Portfolio</title>
    <style>
        body { font-family: system-ui, sans-serif; max-width: 760px; margin: auto; padding: 1rem; line-height: 1.6; }
        nav a { margin-right: 1rem; }
        article { border: 1px solid #ddd; border-radius: 10px; padding: .5rem 1rem; margin: .8rem 0; }
        label { display: block; margin-top: .6rem; }
        input, textarea { width: 100%; padding: .4rem; }
    </style>
</head>
<body>
    <header>
        <h1>Juan Dela Cruz</h1>
        <p>BSIT student · Web developer in training</p>
        <nav><a href="#about">About</a><a href="#projects">Projects</a><a href="#contact">Contact</a></nav>
    </header>

    <main>
        <section id="about">
            <h2>About me</h2>
            <p>I enjoy building simple tools that solve everyday problems.</p>
            <ul><li>HTML &amp; CSS</li><li>Python</li><li>SQL</li></ul>
        </section>

        <section id="projects">
            <h2>Projects</h2>
            <article>
                <h3>Grade Calculator</h3>
                <p>Computes averages and remarks from a CSV file.</p>
                <a href="https://github.com/">View code</a>
            </article>
            <article>
                <h3>Barangay Clinic Queue</h3>
                <p>A simple queue page for a local clinic.</p>
            </article>
        </section>

        <section id="contact">
            <h2>Contact</h2>
            <form action="#" method="post">
                <label for="name">Name</label>
                <input id="name" name="name" required>
                <label for="msg">Message</label>
                <textarea id="msg" name="msg" rows="4" required></textarea>
                <p><button type="submit">Send</button></p>
            </form>
        </section>
    </main>

    <footer><p>&copy; 2026 Juan Dela Cruz</p></footer>
</body>
</html>
```

**Extra challenge:** dark mode with `prefers-color-scheme`, a `<details>` FAQ, and publishing it on GitHub Pages.
""")),
],

"css": [
("Intermediate", dict(title="Mga layout pattern na madalas gamitin", title_en="Common layout patterns",
body="""
Halos lahat ng website ay kombinasyon ng iilang pattern na ito.

### 1. I-center ang kahit ano
```css
.center {
    display: grid;
    place-items: center;      /* horizontal + vertical */
    min-height: 100vh;
}
```

### 2. Page layout gamit ang grid-template-areas
```css
.page {
    display: grid;
    grid-template-areas:
        "header header"
        "side   main"
        "footer footer";
    grid-template-columns: 220px 1fr;
    grid-template-rows: auto 1fr auto;
    min-height: 100vh;
    gap: 1rem;
}
.page > header { grid-area: header; }
.page > aside  { grid-area: side; }
.page > main   { grid-area: main; }
.page > footer { grid-area: footer; }

@media (max-width: 700px) {
    .page {
        grid-template-areas: "header" "main" "side" "footer";
        grid-template-columns: 1fr;
    }
}
```

### 3. Footer na laging nasa ibaba (sticky footer)
```css
body { min-height: 100vh; display: flex; flex-direction: column; margin: 0; }
main { flex: 1; }             /* kinukuha ang natitirang space */
```

### 4. Card grid na kusang nag-a-adjust
```css
.cards {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
    gap: 1rem;
}
```

### 5. Media object (larawan sa kaliwa, text sa kanan)
```css
.media { display: flex; gap: 1rem; align-items: flex-start; }
.media img { flex-shrink: 0; width: 64px; border-radius: 50%; }
```

```html
<div class="page">
    <header>Header</header>
    <aside>Sidebar</aside>
    <main>
        <div class="cards"><div>Card 1</div><div>Card 2</div><div>Card 3</div></div>
    </main>
    <footer>Footer</footer>
</div>
```
""",
body_en="""
Almost every website is a combination of these few patterns.

### 1. Center anything
```css
.center {
    display: grid;
    place-items: center;      /* horizontal + vertical */
    min-height: 100vh;
}
```

### 2. Page layout with grid-template-areas
```css
.page {
    display: grid;
    grid-template-areas:
        "header header"
        "side   main"
        "footer footer";
    grid-template-columns: 220px 1fr;
    grid-template-rows: auto 1fr auto;
    min-height: 100vh;
    gap: 1rem;
}
.page > header { grid-area: header; }
.page > aside  { grid-area: side; }
.page > main   { grid-area: main; }
.page > footer { grid-area: footer; }

@media (max-width: 700px) {
    .page {
        grid-template-areas: "header" "main" "side" "footer";
        grid-template-columns: 1fr;
    }
}
```

### 3. A footer that stays at the bottom (sticky footer)
```css
body { min-height: 100vh; display: flex; flex-direction: column; margin: 0; }
main { flex: 1; }             /* takes the remaining space */
```

### 4. A card grid that adjusts by itself
```css
.cards {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
    gap: 1rem;
}
```

### 5. Media object (image on the left, text on the right)
```css
.media { display: flex; gap: 1rem; align-items: flex-start; }
.media img { flex-shrink: 0; width: 64px; border-radius: 50%; }
```

```html
<div class="page">
    <header>Header</header>
    <aside>Sidebar</aside>
    <main>
        <div class="cards"><div>Card 1</div><div>Card 2</div><div>Card 3</div></div>
    </main>
    <footer>Footer</footer>
</div>
```
""")),
("Hard", dict(title="Practice project: pricing cards", title_en="Practice project: pricing cards",
body="""
Gumawa ng tatlong pricing card na responsive, may naka-highlight na "Popular", at may hover effect.

**Mga hakbang**
1. Isulat muna ang HTML: isang `.plans` na may tatlong `.plan`.
2. Gumawa ng CSS variables para sa kulay at radius sa `:root`.
3. Layout: `grid` na `repeat(auto-fit, minmax(220px, 1fr))` — kusang nagiging 1 column sa phone.
4. Gawing flex column ang bawat card para laging nasa ibaba ang button (`margin-top: auto`).
5. I-highlight ang popular na plan gamit ang ibang border at isang `::before` na badge.
6. Magdagdag ng `transition` sa `transform` at `box-shadow` para sa hover.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Pricing</title>
<style>
    :root { --brand: #4f46e5; --radius: 14px; --muted: #6b7280; }
    * { box-sizing: border-box; }
    body { font-family: system-ui, sans-serif; margin: 0; padding: 2rem 1rem; background: #f5f6fa; }
    h1 { text-align: center; }
    .plans { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 1.2rem; max-width: 900px; margin: auto; }
    .plan { position: relative; display: flex; flex-direction: column; background: white; border: 2px solid #e5e7eb;
            border-radius: var(--radius); padding: 1.5rem; transition: transform .2s, box-shadow .2s; }
    .plan:hover { transform: translateY(-4px); box-shadow: 0 10px 25px rgba(0,0,0,.08); }
    .plan.popular { border-color: var(--brand); }
    .plan.popular::before { content: "Popular"; position: absolute; top: -12px; left: 50%; translate: -50% 0;
            background: var(--brand); color: white; font-size: .75rem; padding: .2rem .7rem; border-radius: 99px; }
    .price { font-size: 2rem; font-weight: 700; margin: .3rem 0; }
    .price small { font-size: .9rem; color: var(--muted); font-weight: 400; }
    ul { padding-left: 1.1rem; color: var(--muted); }
    .btn { margin-top: auto; text-align: center; padding: .7rem; border-radius: 10px; text-decoration: none;
           border: 2px solid var(--brand); color: var(--brand); font-weight: 600; }
    .popular .btn { background: var(--brand); color: white; }
</style>
</head>
<body>
<h1>Choose a plan</h1>
<div class="plans">
    <div class="plan"><h2>Basic</h2><div class="price">₱0 <small>/ month</small></div>
        <ul><li>1 project</li><li>Community support</li></ul><a class="btn" href="#">Start free</a></div>
    <div class="plan popular"><h2>Student</h2><div class="price">₱99 <small>/ month</small></div>
        <ul><li>10 projects</li><li>Offline guides</li><li>Email support</li></ul><a class="btn" href="#">Get Student</a></div>
    <div class="plan"><h2>Team</h2><div class="price">₱499 <small>/ month</small></div>
        <ul><li>Unlimited projects</li><li>5 members</li></ul><a class="btn" href="#">Contact us</a></div>
</div>
</body>
</html>
```

**Dagdag na hamon:** toggle na "Monthly / Yearly" gamit ang isang checkbox at `:has()`, at dark mode gamit ang variables.
""",
body_en="""
Build three responsive pricing cards with a highlighted "Popular" plan and a hover effect.

**Steps**
1. Write the HTML first: a `.plans` containing three `.plan`s.
2. Create CSS variables for colors and radius in `:root`.
3. Layout: a `grid` with `repeat(auto-fit, minmax(220px, 1fr))` — it becomes 1 column on phones by itself.
4. Make each card a flex column so the button always sits at the bottom (`margin-top: auto`).
5. Highlight the popular plan with a different border and a `::before` badge.
6. Add a `transition` on `transform` and `box-shadow` for the hover.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Pricing</title>
<style>
    :root { --brand: #4f46e5; --radius: 14px; --muted: #6b7280; }
    * { box-sizing: border-box; }
    body { font-family: system-ui, sans-serif; margin: 0; padding: 2rem 1rem; background: #f5f6fa; }
    h1 { text-align: center; }
    .plans { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 1.2rem; max-width: 900px; margin: auto; }
    .plan { position: relative; display: flex; flex-direction: column; background: white; border: 2px solid #e5e7eb;
            border-radius: var(--radius); padding: 1.5rem; transition: transform .2s, box-shadow .2s; }
    .plan:hover { transform: translateY(-4px); box-shadow: 0 10px 25px rgba(0,0,0,.08); }
    .plan.popular { border-color: var(--brand); }
    .plan.popular::before { content: "Popular"; position: absolute; top: -12px; left: 50%; translate: -50% 0;
            background: var(--brand); color: white; font-size: .75rem; padding: .2rem .7rem; border-radius: 99px; }
    .price { font-size: 2rem; font-weight: 700; margin: .3rem 0; }
    .price small { font-size: .9rem; color: var(--muted); font-weight: 400; }
    ul { padding-left: 1.1rem; color: var(--muted); }
    .btn { margin-top: auto; text-align: center; padding: .7rem; border-radius: 10px; text-decoration: none;
           border: 2px solid var(--brand); color: var(--brand); font-weight: 600; }
    .popular .btn { background: var(--brand); color: white; }
</style>
</head>
<body>
<h1>Choose a plan</h1>
<div class="plans">
    <div class="plan"><h2>Basic</h2><div class="price">₱0 <small>/ month</small></div>
        <ul><li>1 project</li><li>Community support</li></ul><a class="btn" href="#">Start free</a></div>
    <div class="plan popular"><h2>Student</h2><div class="price">₱99 <small>/ month</small></div>
        <ul><li>10 projects</li><li>Offline guides</li><li>Email support</li></ul><a class="btn" href="#">Get Student</a></div>
    <div class="plan"><h2>Team</h2><div class="price">₱499 <small>/ month</small></div>
        <ul><li>Unlimited projects</li><li>5 members</li></ul><a class="btn" href="#">Contact us</a></div>
</div>
</body>
</html>
```

**Extra challenge:** a "Monthly / Yearly" toggle using a checkbox and `:has()`, and dark mode using the variables.
""")),
],

"javascript": [
("Intermediate", dict(title="Regular expressions (regex)", title_en="Regular expressions (regex)",
body="""
Ang **regex** ay pattern para maghanap, mag-validate at magpalit ng text.

```javascript
const email = /^[\\w.+-]+@[\\w-]+\\.[\\w.]+$/;
console.log(email.test("ana@school.edu.ph"));   // true
console.log(email.test("ana@@school"));          // false

const phone = /^(09|\\+639)\\d{9}$/;               // PH mobile number
for (const p of ["09171234567", "+639171234567", "0917-123"]) {
  console.log(p, phone.test(p));
}

const text = "Order #120 costs 450 pesos, order #121 costs 99 pesos.";
console.log(text.match(/\\d+/g));                 // lahat ng numero
console.log(text.replace(/pesos/g, "PHP"));

const m = "2026-12-01".match(/^(\\d{4})-(\\d{2})-(\\d{2})$/);
console.log(m[1], m[2], m[3]);                    // mga group

const named = "Juan Dela Cruz".match(/^(?<first>\\w+) (?<last>.+)$/);
console.log(named.groups.last);

for (const x of text.matchAll(/#(\\d+) costs (\\d+)/g)) {
  console.log(`order ${x[1]} -> ${x[2]}`);
}
console.log("a, b ,c".split(/\\s*,\\s*/));
```

| Pattern | Ibig sabihin |
|---|---|
| `\\d` `\\w` `\\s` | digit, letter/digit/_, whitespace |
| `.` | kahit anong character |
| `*` `+` `?` `{2,4}` | 0+, 1+, 0 o 1, 2 hanggang 4 na beses |
| `^` `$` | simula, dulo ng text |
| `[abc]` `[^abc]` `[a-z]` | isa sa mga ito, hindi ito, range |
| `( )` `(?<name> )` | group, may pangalang group |
| flags `g` `i` `m` | lahat ng tugma, hindi case-sensitive, multiline |

- Mahirap basahin ang regex — magsulat ng maikling comment kung ano ang tinutugma nito, at i-test sa maraming halimbawa.
- Para sa email, sapat na ang simpleng check; ang tunay na patunay ay ang pagpapadala ng confirmation email.
""",
body_en="""
A **regex** is a pattern for searching, validating and replacing text.

```javascript
const email = /^[\\w.+-]+@[\\w-]+\\.[\\w.]+$/;
console.log(email.test("ana@school.edu.ph"));   // true
console.log(email.test("ana@@school"));          // false

const phone = /^(09|\\+639)\\d{9}$/;               // PH mobile number
for (const p of ["09171234567", "+639171234567", "0917-123"]) {
  console.log(p, phone.test(p));
}

const text = "Order #120 costs 450 pesos, order #121 costs 99 pesos.";
console.log(text.match(/\\d+/g));                 // every number
console.log(text.replace(/pesos/g, "PHP"));

const m = "2026-12-01".match(/^(\\d{4})-(\\d{2})-(\\d{2})$/);
console.log(m[1], m[2], m[3]);                    // groups

const named = "Juan Dela Cruz".match(/^(?<first>\\w+) (?<last>.+)$/);
console.log(named.groups.last);

for (const x of text.matchAll(/#(\\d+) costs (\\d+)/g)) {
  console.log(`order ${x[1]} -> ${x[2]}`);
}
console.log("a, b ,c".split(/\\s*,\\s*/));
```

| Pattern | Meaning |
|---|---|
| `\\d` `\\w` `\\s` | digit, letter/digit/_, whitespace |
| `.` | any character |
| `*` `+` `?` `{2,4}` | 0+, 1+, 0 or 1, 2 to 4 times |
| `^` `$` | start, end of the text |
| `[abc]` `[^abc]` `[a-z]` | one of these, not these, a range |
| `( )` `(?<name> )` | a group, a named group |
| flags `g` `i` `m` | all matches, case-insensitive, multiline |

- Regex is hard to read — write a short comment saying what it matches, and test it with many examples.
- For email, a simple check is enough; the real proof is sending a confirmation email.
""")),
("Hard", dict(title="Practice project: inventory report", title_en="Practice project: an inventory report",
body="""
Gumawa ng Node script na nagbabasa ng inventory, nagbibigay ng ulat, at nagse-save ng mga item na kailangang i-restock.

**Mga hakbang**
1. Ilagay ang data bilang array ng objects (sa totoong app, galing ito sa JSON file o API).
2. Kalkulahin ang halaga ng bawat item (`qty * price`) gamit ang `map`.
3. Hanapin ang mga low stock (`qty <= reorder`) gamit ang `filter`.
4. Kabuuan bawat category gamit ang `reduce`.
5. I-print bilang table na naka-align (`padEnd`/`padStart`).
6. I-save ang restock list sa `restock.json` gamit ang `fs`.

```javascript
const fs = require("fs");

const items = [
  { sku: "P-01", name: "Ballpen",  category: "Writing", qty: 120, price: 12,  reorder: 50 },
  { sku: "N-01", name: "Notebook", category: "Paper",   qty: 8,   price: 45,  reorder: 20 },
  { sku: "F-01", name: "Folder",   category: "Paper",   qty: 30,  price: 9.5, reorder: 25 },
  { sku: "M-01", name: "Marker",   category: "Writing", qty: 4,   price: 35,  reorder: 10 },
];

const peso = n => "₱" + n.toLocaleString("en-PH", { minimumFractionDigits: 2 });

const rows = items.map(i => ({ ...i, value: i.qty * i.price }));
console.log("SKU   Item       Qty      Value");
for (const r of rows) {
  console.log(`${r.sku.padEnd(6)}${r.name.padEnd(10)}${String(r.qty).padStart(4)}${peso(r.value).padStart(11)}`);
}

const total = rows.reduce((sum, r) => sum + r.value, 0);
console.log("Total inventory value:", peso(total));

const byCategory = rows.reduce((acc, r) => {
  acc[r.category] = (acc[r.category] ?? 0) + r.value;
  return acc;
}, {});
console.log(byCategory);

const restock = items.filter(i => i.qty <= i.reorder)
                     .map(i => ({ sku: i.sku, name: i.name, order: i.reorder * 2 - i.qty }));
fs.writeFileSync("restock.json", JSON.stringify(restock, null, 2));
console.log(`Saved ${restock.length} items to restock.json:`, restock.map(r => r.name).join(", "));
```

**Dagdag na hamon:** basahin ang data mula sa `inventory.json`, tumanggap ng `--category Paper` mula sa `process.argv`, at i-export bilang CSV.
""",
body_en="""
Write a Node script that reads an inventory, prints a report, and saves the items that need restocking.

**Steps**
1. Put the data in an array of objects (in a real app it comes from a JSON file or an API).
2. Compute each item's value (`qty * price`) with `map`.
3. Find the low-stock items (`qty <= reorder`) with `filter`.
4. Total per category with `reduce`.
5. Print an aligned table (`padEnd`/`padStart`).
6. Save the restock list to `restock.json` with `fs`.

```javascript
const fs = require("fs");

const items = [
  { sku: "P-01", name: "Ballpen",  category: "Writing", qty: 120, price: 12,  reorder: 50 },
  { sku: "N-01", name: "Notebook", category: "Paper",   qty: 8,   price: 45,  reorder: 20 },
  { sku: "F-01", name: "Folder",   category: "Paper",   qty: 30,  price: 9.5, reorder: 25 },
  { sku: "M-01", name: "Marker",   category: "Writing", qty: 4,   price: 35,  reorder: 10 },
];

const peso = n => "₱" + n.toLocaleString("en-PH", { minimumFractionDigits: 2 });

const rows = items.map(i => ({ ...i, value: i.qty * i.price }));
console.log("SKU   Item       Qty      Value");
for (const r of rows) {
  console.log(`${r.sku.padEnd(6)}${r.name.padEnd(10)}${String(r.qty).padStart(4)}${peso(r.value).padStart(11)}`);
}

const total = rows.reduce((sum, r) => sum + r.value, 0);
console.log("Total inventory value:", peso(total));

const byCategory = rows.reduce((acc, r) => {
  acc[r.category] = (acc[r.category] ?? 0) + r.value;
  return acc;
}, {});
console.log(byCategory);

const restock = items.filter(i => i.qty <= i.reorder)
                     .map(i => ({ sku: i.sku, name: i.name, order: i.reorder * 2 - i.qty }));
fs.writeFileSync("restock.json", JSON.stringify(restock, null, 2));
console.log(`Saved ${restock.length} items to restock.json:`, restock.map(r => r.name).join(", "));
```

**Extra challenge:** read the data from `inventory.json`, accept `--category Paper` from `process.argv`, and export to CSV.
""")),
],

"php": [
("Intermediate", dict(title="Validation at regular expressions", title_en="Validation and regular expressions",
body="""
Huwag kailanman pagkatiwalaan ang input. I-validate ang **uri**, **haba** at **format** bago gamitin o i-save.

```php
<?php
function validate(array $in): array {
    $errors = [];
    $name = trim($in['name'] ?? '');
    if ($name === '' || mb_strlen($name) > 50) {
        $errors['name'] = 'Name is required (max 50 characters).';
    }
    if (!filter_var($in['email'] ?? '', FILTER_VALIDATE_EMAIL)) {
        $errors['email'] = 'Invalid email.';
    }
    $age = filter_var($in['age'] ?? '', FILTER_VALIDATE_INT, ['options' => ['min_range' => 15, 'max_range' => 99]]);
    if ($age === false) {
        $errors['age'] = 'Age must be a number from 15 to 99.';
    }
    if (!preg_match('/^(09|\\+639)\\d{9}$/', $in['phone'] ?? '')) {
        $errors['phone'] = 'Use a PH mobile number, e.g. 09171234567.';
    }
    return $errors;
}

$good = ['name' => 'Ana Santos', 'email' => 'ana@school.edu.ph', 'age' => '19', 'phone' => '09171234567'];
$bad  = ['name' => '', 'email' => 'ana@', 'age' => '12', 'phone' => '0917-123'];

print_r(validate($good));
print_r(validate($bad));

// regex: hanapin at palitan
preg_match_all('/#(\\d+)/', 'Orders #120, #121 and #130', $m);
print_r($m[1]);
echo preg_replace('/\\s+/', ' ', "too    many     spaces"), "\\n";
```

| Function | Gamit |
|---|---|
| `filter_var($x, FILTER_VALIDATE_EMAIL)` | email |
| `FILTER_VALIDATE_INT` / `FLOAT` / `URL` / `BOOLEAN` | uri ng value |
| `preg_match($pattern, $s, $m)` | may tugma ba? (1/0) at ang mga group |
| `preg_match_all` | lahat ng tugma |
| `preg_replace` | palitan gamit ang pattern |
| `mb_strlen` | haba na tama para sa `ñ`, emoji |

- I-validate sa **server**, kahit may `required` na sa HTML.
- Ibalik sa form ang mga error **at** ang na-type na ng user (gamit ang `htmlspecialchars`) para hindi na sila mag-type ulit.
""",
body_en="""
Never trust input. Validate the **type**, **length** and **format** before you use or save it.

```php
<?php
function validate(array $in): array {
    $errors = [];
    $name = trim($in['name'] ?? '');
    if ($name === '' || mb_strlen($name) > 50) {
        $errors['name'] = 'Name is required (max 50 characters).';
    }
    if (!filter_var($in['email'] ?? '', FILTER_VALIDATE_EMAIL)) {
        $errors['email'] = 'Invalid email.';
    }
    $age = filter_var($in['age'] ?? '', FILTER_VALIDATE_INT, ['options' => ['min_range' => 15, 'max_range' => 99]]);
    if ($age === false) {
        $errors['age'] = 'Age must be a number from 15 to 99.';
    }
    if (!preg_match('/^(09|\\+639)\\d{9}$/', $in['phone'] ?? '')) {
        $errors['phone'] = 'Use a PH mobile number, e.g. 09171234567.';
    }
    return $errors;
}

$good = ['name' => 'Ana Santos', 'email' => 'ana@school.edu.ph', 'age' => '19', 'phone' => '09171234567'];
$bad  = ['name' => '', 'email' => 'ana@', 'age' => '12', 'phone' => '0917-123'];

print_r(validate($good));
print_r(validate($bad));

// regex: find and replace
preg_match_all('/#(\\d+)/', 'Orders #120, #121 and #130', $m);
print_r($m[1]);
echo preg_replace('/\\s+/', ' ', "too    many     spaces"), "\\n";
```

| Function | Use |
|---|---|
| `filter_var($x, FILTER_VALIDATE_EMAIL)` | email |
| `FILTER_VALIDATE_INT` / `FLOAT` / `URL` / `BOOLEAN` | the value's type |
| `preg_match($pattern, $s, $m)` | is there a match? (1/0) and the groups |
| `preg_match_all` | every match |
| `preg_replace` | replace using a pattern |
| `mb_strlen` | a length that's correct for `ñ` and emoji |

- Validate on the **server**, even if the HTML already has `required`.
- Send the errors **and** what the user typed back to the form (with `htmlspecialchars`) so they don't have to retype it.
""")),
("Hard", dict(title="Practice project: grade report generator", title_en="Practice project: a grade report generator",
body="""
Gumawa ng PHP script na nagbabasa ng `grades.csv`, nagkakalkula ng average bawat course at bawat estudyante, at gumagawa ng HTML report.

**Mga hakbang**
1. Basahin ang CSV gamit ang `fgetcsv`; gawing associative array ang bawat row gamit ang header.
2. I-group ang grades bawat estudyante at bawat course.
3. Gumawa ng maliit na function para sa average at para sa remark.
4. I-print ang buod sa terminal.
5. Gumawa ng `report.html` gamit ang heredoc, at **i-escape** ang bawat value.

```php
<?php
function avg(array $xs): float { return $xs ? array_sum($xs) / count($xs) : 0; }
function remark(float $g): string { return $g >= 90 ? 'Excellent' : ($g >= 75 ? 'Passed' : 'Failed'); }
function e(string $s): string { return htmlspecialchars($s, ENT_QUOTES); }

$f = fopen('grades.csv', 'r');
$header = fgetcsv($f);
$byStudent = $byCourse = [];
while (($row = fgetcsv($f)) !== false) {
    $r = array_combine($header, $row);
    $byStudent[$r['name']][] = (float)$r['grade'];
    $byCourse[$r['course']][] = (float)$r['grade'];
}
fclose($f);

ksort($byStudent);
$rows = '';
foreach ($byStudent as $name => $gs) {
    $a = avg($gs);
    printf("%-6s %6.2f  %s\\n", $name, $a, remark($a));
    $rows .= '<tr><td>' . e($name) . '</td><td>' . number_format($a, 2) . '</td><td>' . remark($a) . "</td></tr>\\n";
}
foreach ($byCourse as $course => $gs) {
    printf("Course %-5s average %.2f (%d grades)\\n", $course, avg($gs), count($gs));
}

$date = date('Y-m-d');
$html = <<<HTML
<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>Grade Report</title></head>
<body>
<h1>Grade Report ($date)</h1>
<table border="1" cellpadding="6">
<tr><th>Name</th><th>Average</th><th>Remark</th></tr>
$rows</table>
</body></html>
HTML;
file_put_contents('report.html', $html);
echo "Saved report.html\\n";
```

**Dagdag na hamon:** gawing web page ito na may `<form>` para pumili ng course, at i-download ang resulta bilang CSV (`header('Content-Type: text/csv')`).
""",
body_en="""
Write a PHP script that reads `grades.csv`, computes the average per course and per student, and generates an HTML report.

**Steps**
1. Read the CSV with `fgetcsv`; turn each row into an associative array using the header.
2. Group the grades per student and per course.
3. Write small functions for the average and the remark.
4. Print a summary in the terminal.
5. Build `report.html` with a heredoc, and **escape** every value.

```php
<?php
function avg(array $xs): float { return $xs ? array_sum($xs) / count($xs) : 0; }
function remark(float $g): string { return $g >= 90 ? 'Excellent' : ($g >= 75 ? 'Passed' : 'Failed'); }
function e(string $s): string { return htmlspecialchars($s, ENT_QUOTES); }

$f = fopen('grades.csv', 'r');
$header = fgetcsv($f);
$byStudent = $byCourse = [];
while (($row = fgetcsv($f)) !== false) {
    $r = array_combine($header, $row);
    $byStudent[$r['name']][] = (float)$r['grade'];
    $byCourse[$r['course']][] = (float)$r['grade'];
}
fclose($f);

ksort($byStudent);
$rows = '';
foreach ($byStudent as $name => $gs) {
    $a = avg($gs);
    printf("%-6s %6.2f  %s\\n", $name, $a, remark($a));
    $rows .= '<tr><td>' . e($name) . '</td><td>' . number_format($a, 2) . '</td><td>' . remark($a) . "</td></tr>\\n";
}
foreach ($byCourse as $course => $gs) {
    printf("Course %-5s average %.2f (%d grades)\\n", $course, avg($gs), count($gs));
}

$date = date('Y-m-d');
$html = <<<HTML
<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>Grade Report</title></head>
<body>
<h1>Grade Report ($date)</h1>
<table border="1" cellpadding="6">
<tr><th>Name</th><th>Average</th><th>Remark</th></tr>
$rows</table>
</body></html>
HTML;
file_put_contents('report.html', $html);
echo "Saved report.html\\n";
```

**Extra challenge:** turn it into a web page with a `<form>` to pick a course, and let users download the result as CSV (`header('Content-Type: text/csv')`).
""")),
],

"python": [
("Intermediate", dict(title="Regular expressions (re)", title_en="Regular expressions (re)",
body="""
Ang module na `re` ay para sa paghahanap at pag-validate ng text gamit ang pattern.

```python
import re

print(bool(re.fullmatch(r"[\\w.+-]+@[\\w-]+\\.[\\w.]+", "ana@school.edu.ph")))
print(bool(re.fullmatch(r"(09|\\+639)\\d{9}", "09171234567")))

text = "Order #120 costs 450 pesos, order #121 costs 99 pesos."
print(re.findall(r"\\d+", text))                     # lahat ng numero
print(re.sub(r"pesos", "PHP", text))

m = re.search(r"#(\\d+) costs (\\d+)", text)
print(m.group(0), "|", m.group(1), m.group(2))

for m in re.finditer(r"#(?P<id>\\d+) costs (?P<amt>\\d+)", text):
    print(m["id"], "->", int(m["amt"]))

print(re.split(r"\\s*,\\s*", "a, b ,c"))
date = re.compile(r"(\\d{4})-(\\d{2})-(\\d{2})")      # compile kapag gagamitin nang paulit-ulit
y, mo, d = date.match("2026-12-01").groups()
print(y, mo, d)
```

| Function | Ginagawa |
|---|---|
| `re.search(p, s)` | unang tugma kahit saan (o `None`) |
| `re.fullmatch(p, s)` | dapat tugma ang **buong** string (para sa validation) |
| `re.findall(p, s)` | listahan ng lahat ng tugma |
| `re.finditer(p, s)` | lahat ng tugma bilang match objects |
| `re.sub(p, repl, s)` | palitan |
| `re.split(p, s)` | hatiin |

- Laging gamitin ang **raw string** `r"..."` para sa pattern para hindi magulo ang `\\`.
- Flags: `re.IGNORECASE`, `re.MULTILINE`. Hal. `re.findall(r"error", log, re.I)`.
- Kung simpleng paghahanap lang, mas malinaw ang `"x" in s`, `s.startswith()`, `s.split()`.
""",
body_en="""
The `re` module is for searching and validating text with patterns.

```python
import re

print(bool(re.fullmatch(r"[\\w.+-]+@[\\w-]+\\.[\\w.]+", "ana@school.edu.ph")))
print(bool(re.fullmatch(r"(09|\\+639)\\d{9}", "09171234567")))

text = "Order #120 costs 450 pesos, order #121 costs 99 pesos."
print(re.findall(r"\\d+", text))                     # every number
print(re.sub(r"pesos", "PHP", text))

m = re.search(r"#(\\d+) costs (\\d+)", text)
print(m.group(0), "|", m.group(1), m.group(2))

for m in re.finditer(r"#(?P<id>\\d+) costs (?P<amt>\\d+)", text):
    print(m["id"], "->", int(m["amt"]))

print(re.split(r"\\s*,\\s*", "a, b ,c"))
date = re.compile(r"(\\d{4})-(\\d{2})-(\\d{2})")      # compile when you'll reuse it
y, mo, d = date.match("2026-12-01").groups()
print(y, mo, d)
```

| Function | What it does |
|---|---|
| `re.search(p, s)` | the first match anywhere (or `None`) |
| `re.fullmatch(p, s)` | the **whole** string must match (for validation) |
| `re.findall(p, s)` | a list of every match |
| `re.finditer(p, s)` | every match as match objects |
| `re.sub(p, repl, s)` | replace |
| `re.split(p, s)` | split |

- Always use a **raw string** `r"..."` for patterns so the `\\` don't get messy.
- Flags: `re.IGNORECASE`, `re.MULTILINE`. E.g. `re.findall(r"error", log, re.I)`.
- For simple searches, `"x" in s`, `s.startswith()` and `s.split()` are clearer.
""")),
("Hard", dict(title="Practice project: expense tracker", title_en="Practice project: an expense tracker",
body="""
Gumawa ng expense tracker na nagse-save sa CSV at nagbibigay ng buwanang buod.

**Mga hakbang**
1. Isang `dataclass` na `Expense` (date, category, amount, note).
2. `add_expense()` — nagdadagdag sa CSV (gagawin ang file kung wala pa, kasama ang header).
3. `load()` — binabasa ang CSV pabalik bilang listahan ng `Expense`.
4. `summary()` — kabuuan bawat category at bawat buwan gamit ang `defaultdict`.
5. I-print nang naka-align, at ipakita kung lumampas sa budget.
6. Ilagay ang lahat sa `main()`.

```python
import csv
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

FILE = Path("expenses.csv")
BUDGET = 3000


@dataclass
class Expense:
    date: str        # YYYY-MM-DD
    category: str
    amount: float
    note: str = ""


def add_expense(e: Expense) -> None:
    new = not FILE.exists()
    with FILE.open("a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["date", "category", "amount", "note"])
        w.writerow([e.date, e.category, e.amount, e.note])


def load() -> list[Expense]:
    with FILE.open(encoding="utf-8") as f:
        return [Expense(r["date"], r["category"], float(r["amount"]), r["note"]) for r in csv.DictReader(f)]


def summary(items: list[Expense]) -> None:
    by_cat, by_month = defaultdict(float), defaultdict(float)
    for e in items:
        by_cat[e.category] += e.amount
        by_month[e.date[:7]] += e.amount
    for cat, total in sorted(by_cat.items(), key=lambda kv: -kv[1]):
        print(f"{cat:<10}₱{total:>9,.2f}")
    for month, total in sorted(by_month.items()):
        flag = "  ⚠ over budget" if total > BUDGET else ""
        print(f"{month}: ₱{total:,.2f}{flag}")


def main() -> None:
    FILE.unlink(missing_ok=True)                     # magsimula nang malinis para sa demo
    for e in [Expense("2026-11-03", "Food", 850, "groceries"),
              Expense("2026-11-10", "Transport", 420),
              Expense("2026-11-22", "School", 1950, "project materials"),
              Expense("2026-12-01", "Food", 300),
              Expense("2026-12-01", "Load", 99, "mobile data")]:
        add_expense(e)
    items = load()
    print(f"{len(items)} expenses loaded")
    summary(items)


if __name__ == "__main__":
    main()
```

**Dagdag na hamon:** gumawa ng menu gamit ang `input()` (add / list / summary / quit), at i-plot ang gastos bawat buwan gamit ang `matplotlib`.
""",
body_en="""
Build an expense tracker that saves to CSV and gives a monthly summary.

**Steps**
1. A `dataclass` called `Expense` (date, category, amount, note).
2. `add_expense()` — appends to the CSV (creating the file with a header if needed).
3. `load()` — reads the CSV back into a list of `Expense`.
4. `summary()` — totals per category and per month using `defaultdict`.
5. Print it aligned, and flag months that went over budget.
6. Put everything in `main()`.

```python
import csv
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

FILE = Path("expenses.csv")
BUDGET = 3000


@dataclass
class Expense:
    date: str        # YYYY-MM-DD
    category: str
    amount: float
    note: str = ""


def add_expense(e: Expense) -> None:
    new = not FILE.exists()
    with FILE.open("a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["date", "category", "amount", "note"])
        w.writerow([e.date, e.category, e.amount, e.note])


def load() -> list[Expense]:
    with FILE.open(encoding="utf-8") as f:
        return [Expense(r["date"], r["category"], float(r["amount"]), r["note"]) for r in csv.DictReader(f)]


def summary(items: list[Expense]) -> None:
    by_cat, by_month = defaultdict(float), defaultdict(float)
    for e in items:
        by_cat[e.category] += e.amount
        by_month[e.date[:7]] += e.amount
    for cat, total in sorted(by_cat.items(), key=lambda kv: -kv[1]):
        print(f"{cat:<10}₱{total:>9,.2f}")
    for month, total in sorted(by_month.items()):
        flag = "  ⚠ over budget" if total > BUDGET else ""
        print(f"{month}: ₱{total:,.2f}{flag}")


def main() -> None:
    FILE.unlink(missing_ok=True)                     # start clean for the demo
    for e in [Expense("2026-11-03", "Food", 850, "groceries"),
              Expense("2026-11-10", "Transport", 420),
              Expense("2026-11-22", "School", 1950, "project materials"),
              Expense("2026-12-01", "Food", 300),
              Expense("2026-12-01", "Load", 99, "mobile data")]:
        add_expense(e)
    items = load()
    print(f"{len(items)} expenses loaded")
    summary(items)


if __name__ == "__main__":
    main()
```

**Extra challenge:** add a menu with `input()` (add / list / summary / quit), and plot spending per month with `matplotlib`.
""")),
],

"sql": [
("Intermediate", dict(title="UNION, INTERSECT at EXCEPT", title_en="UNION, INTERSECT and EXCEPT",
body="""
Pinagsasama ng mga ito ang **resulta ng dalawang SELECT** (patayo), hindi tulad ng JOIN na nagdadagdag ng columns (pahiga).

```sql
-- Lahat ng pangalan ng students at ng courses sa iisang listahan
SELECT name AS label, 'student' AS kind FROM students
UNION ALL
SELECT title, 'course' FROM courses
ORDER BY kind, label;
```

```sql
-- Mga course id na may naka-enroll na estudyante
SELECT id FROM courses
INTERSECT
SELECT course_id FROM students;

-- Mga course na WALANG estudyante
SELECT id FROM courses
EXCEPT
SELECT course_id FROM students;
```

| Operator | Resulta |
|---|---|
| `UNION` | lahat ng rows mula sa dalawa, **walang duplicate** |
| `UNION ALL` | lahat, **kasama ang duplicate** (mas mabilis) |
| `INTERSECT` | rows na nasa **parehong** resulta |
| `EXCEPT` (MySQL 8.0.31+/PostgreSQL; `MINUS` sa Oracle) | nasa una pero **wala** sa pangalawa |

- Dapat **pareho ang dami ng columns** at magkatugma ang types ng dalawang SELECT.
- Ang pangalan ng columns ay galing sa **unang** SELECT.
- Isang `ORDER BY` lang, sa pinakadulo.
""",
body_en="""
These combine the **results of two SELECTs** (vertically), unlike a JOIN, which adds columns (horizontally).

```sql
-- All student names and course titles in one list
SELECT name AS label, 'student' AS kind FROM students
UNION ALL
SELECT title, 'course' FROM courses
ORDER BY kind, label;
```

```sql
-- Course ids that have students enrolled
SELECT id FROM courses
INTERSECT
SELECT course_id FROM students;

-- Courses with NO students
SELECT id FROM courses
EXCEPT
SELECT course_id FROM students;
```

| Operator | Result |
|---|---|
| `UNION` | all rows from both, **no duplicates** |
| `UNION ALL` | everything, **including duplicates** (faster) |
| `INTERSECT` | rows that are in **both** results |
| `EXCEPT` (MySQL 8.0.31+/PostgreSQL; `MINUS` in Oracle) | in the first but **not** in the second |

- Both SELECTs must have **the same number of columns** with compatible types.
- Column names come from the **first** SELECT.
- Only one `ORDER BY`, at the very end.
""")),
("Hard", dict(title="Practice project: library database", title_en="Practice project: a library database",
body="""
Magdisenyo ng database para sa maliit na library ng school, at sagutin ang mga totoong tanong gamit ang queries.

**Mga hakbang**
1. Tukuyin ang mga entity: **books**, **members**, **loans** (sino ang humiram ng ano at kailan).
2. Gumawa ng tables na may primary key, foreign key at constraints.
3. Maglagay ng sample data.
4. Sagutin ang mga tanong: ano ang hiram pa, sino ang late, ano ang pinakasikat na libro.

```sql
CREATE TABLE books (
    id      INTEGER PRIMARY KEY,
    title   TEXT NOT NULL,
    author  TEXT NOT NULL,
    copies  INTEGER NOT NULL DEFAULT 1 CHECK (copies >= 0)
);
CREATE TABLE members (
    id    INTEGER PRIMARY KEY,
    name  TEXT NOT NULL,
    grade TEXT
);
CREATE TABLE loans (
    id          INTEGER PRIMARY KEY,
    book_id     INTEGER NOT NULL REFERENCES books(id),
    member_id   INTEGER NOT NULL REFERENCES members(id),
    borrowed_on TEXT NOT NULL,
    due_on      TEXT NOT NULL,
    returned_on TEXT
);

INSERT INTO books (title, author, copies) VALUES
 ('Noli Me Tangere', 'Jose Rizal', 3), ('El Filibusterismo', 'Jose Rizal', 2),
 ('Clean Code', 'Robert C. Martin', 1), ('Python Crash Course', 'Eric Matthes', 2);
INSERT INTO members (name, grade) VALUES ('Ana', 'G11'), ('Ben', 'G12'), ('Cy', 'G11');
INSERT INTO loans (book_id, member_id, borrowed_on, due_on, returned_on) VALUES
 (1, 1, '2026-11-02', '2026-11-16', '2026-11-15'),
 (3, 2, '2026-11-10', '2026-11-24', NULL),
 (4, 3, '2026-11-20', '2026-12-04', NULL),
 (1, 2, '2026-11-25', '2026-12-09', NULL),
 (1, 3, '2026-10-01', '2026-10-15', '2026-10-20');
```

```sql
-- 1. Mga hiram pa (hindi pa naibabalik)
SELECT m.name, b.title, l.due_on
FROM loans l JOIN books b ON b.id = l.book_id JOIN members m ON m.id = l.member_id
WHERE l.returned_on IS NULL
ORDER BY l.due_on;
```

```sql
-- 2. Late na noong 2026-12-01, at ilang araw
SELECT m.name, b.title,
       CAST(julianday('2026-12-01') - julianday(l.due_on) AS INTEGER) AS days_late
FROM loans l JOIN books b ON b.id = l.book_id JOIN members m ON m.id = l.member_id
WHERE l.returned_on IS NULL AND l.due_on < '2026-12-01';
```

```sql
-- 3. Ilang kopya ang available pa bawat libro
SELECT b.title, b.copies - COUNT(l.id) AS available
FROM books b LEFT JOIN loans l ON l.book_id = b.id AND l.returned_on IS NULL
GROUP BY b.id
ORDER BY available;
```

```sql
-- 4. Pinakasikat na libro (lahat ng hiram, kahit naibalik na)
SELECT b.title, COUNT(*) AS times_borrowed
FROM loans l JOIN books b ON b.id = l.book_id
GROUP BY b.id
ORDER BY times_borrowed DESC
LIMIT 3;
```

**Dagdag na hamon:** gumawa ng `VIEW` na `current_loans`, at isang trigger na tumatanggi sa paghiram kapag `available = 0`.
""",
body_en="""
Design a database for a small school library, and answer real questions with queries.

**Steps**
1. Identify the entities: **books**, **members**, **loans** (who borrowed what, and when).
2. Create the tables with primary keys, foreign keys and constraints.
3. Insert sample data.
4. Answer the questions: what's still borrowed, who's late, which book is most popular.

```sql
CREATE TABLE books (
    id      INTEGER PRIMARY KEY,
    title   TEXT NOT NULL,
    author  TEXT NOT NULL,
    copies  INTEGER NOT NULL DEFAULT 1 CHECK (copies >= 0)
);
CREATE TABLE members (
    id    INTEGER PRIMARY KEY,
    name  TEXT NOT NULL,
    grade TEXT
);
CREATE TABLE loans (
    id          INTEGER PRIMARY KEY,
    book_id     INTEGER NOT NULL REFERENCES books(id),
    member_id   INTEGER NOT NULL REFERENCES members(id),
    borrowed_on TEXT NOT NULL,
    due_on      TEXT NOT NULL,
    returned_on TEXT
);

INSERT INTO books (title, author, copies) VALUES
 ('Noli Me Tangere', 'Jose Rizal', 3), ('El Filibusterismo', 'Jose Rizal', 2),
 ('Clean Code', 'Robert C. Martin', 1), ('Python Crash Course', 'Eric Matthes', 2);
INSERT INTO members (name, grade) VALUES ('Ana', 'G11'), ('Ben', 'G12'), ('Cy', 'G11');
INSERT INTO loans (book_id, member_id, borrowed_on, due_on, returned_on) VALUES
 (1, 1, '2026-11-02', '2026-11-16', '2026-11-15'),
 (3, 2, '2026-11-10', '2026-11-24', NULL),
 (4, 3, '2026-11-20', '2026-12-04', NULL),
 (1, 2, '2026-11-25', '2026-12-09', NULL),
 (1, 3, '2026-10-01', '2026-10-15', '2026-10-20');
```

```sql
-- 1. Still borrowed (not returned yet)
SELECT m.name, b.title, l.due_on
FROM loans l JOIN books b ON b.id = l.book_id JOIN members m ON m.id = l.member_id
WHERE l.returned_on IS NULL
ORDER BY l.due_on;
```

```sql
-- 2. Late as of 2026-12-01, and by how many days
SELECT m.name, b.title,
       CAST(julianday('2026-12-01') - julianday(l.due_on) AS INTEGER) AS days_late
FROM loans l JOIN books b ON b.id = l.book_id JOIN members m ON m.id = l.member_id
WHERE l.returned_on IS NULL AND l.due_on < '2026-12-01';
```

```sql
-- 3. Copies still available per book
SELECT b.title, b.copies - COUNT(l.id) AS available
FROM books b LEFT JOIN loans l ON l.book_id = b.id AND l.returned_on IS NULL
GROUP BY b.id
ORDER BY available;
```

```sql
-- 4. Most popular books (all loans, including returned ones)
SELECT b.title, COUNT(*) AS times_borrowed
FROM loans l JOIN books b ON b.id = l.book_id
GROUP BY b.id
ORDER BY times_borrowed DESC
LIMIT 3;
```

**Extra challenge:** create a `VIEW` called `current_loans`, and a trigger that rejects a loan when `available = 0`.
""")),
],
}

TIPS = {
"html": {
 "Lists": [("tip", "Ang navigation menu ay karaniwang `<ul>` na nasa loob ng `<nav>` — tama ang semantic at madaling i-style gamit ang flexbox.",
   "A navigation menu is usually a `<ul>` inside a `<nav>` — it's semantically right and easy to style with flexbox.")],
 "Tables": [("warn", "Gamitin lang ang `<table>` para sa tabular na data (grades, schedule). Huwag itong gamitin pang-layout ng page — CSS grid/flexbox ang para roon.",
   "Use `<table>` only for tabular data (grades, schedules). Never use it for page layout — that's what CSS grid/flexbox are for.")],
 "Accessibility (a11y) at SEO basics": [("tip", "Subukang gamitin ang page mo gamit lang ang keyboard (Tab, Shift+Tab, Enter). Kung may hindi maabot o hindi makita kung nasaan ang focus, may ayusin ka pa.",
   "Try using your page with only the keyboard (Tab, Shift+Tab, Enter). If something can't be reached or you can't see where the focus is, there's still work to do.")],
},
"css": {
 "Selectors": [("tip", "Mas piliin ang **class** selectors (`.card`) kaysa `#id` at mahahabang chain (`div ul li a`). Mas madaling i-reuse at i-override.",
   "Prefer **class** selectors (`.card`) over `#id` and long chains (`div ul li a`). They're easier to reuse and override.")],
 "Colors, units at text": [("tip", "Gamitin ang `rem` para sa font-size at spacing — sumusunod ito sa text size setting ng user, kaya mas accessible.",
   "Use `rem` for font sizes and spacing — it follows the user's text-size setting, so it's more accessible.")],
 "Transitions, transforms at animations": [("warn", "I-animate lang ang `transform` at `opacity` hangga't maaari — mabilis ang mga ito. Ang pag-animate ng `width`, `top` o `margin` ay puwedeng magpabagal. Igalang din ang `prefers-reduced-motion`.",
   "Animate only `transform` and `opacity` when you can — they're fast. Animating `width`, `top` or `margin` can cause jank. Also respect `prefers-reduced-motion`.")],
},
"javascript": {
 "Arrays": [("tip", "Alamin kung aling methods ang **nagbabago** ng array (`push`, `sort`, `splice`, `reverse`) at alin ang **gumagawa ng bago** (`map`, `filter`, `slice`, `toSorted`).",
   "Know which methods **change** the array (`push`, `sort`, `splice`, `reverse`) and which **return a new one** (`map`, `filter`, `slice`, `toSorted`).")],
 "Functions": [("tip", "Ang magandang function ay may malinaw na pangalan na pandiwa (`calculateTotal`), maliit, at **nagbabalik** ng value sa halip na direktang mag-`console.log`.",
   "A good function has a clear verb name (`calculateTotal`), is small, and **returns** a value instead of `console.log`ging directly.")],
 "Objects at JSON": [("warn", "Ang `JSON.parse` ay nagtha-throw kapag sira ang JSON. Balutin ito ng `try/catch` kapag galing sa file, `localStorage` o network.",
   "`JSON.parse` throws on broken JSON. Wrap it in `try/catch` when the data comes from a file, `localStorage` or the network.")],
},
"php": {
 "Arrays": [("tip", "Kilalanin ang mga array function — `array_map`, `array_filter`, `array_column`, `usort`, `in_array` — mas maikli at mas malinaw kaysa mano-manong loop.",
   "Learn the array functions — `array_map`, `array_filter`, `array_column`, `usort`, `in_array` — they're shorter and clearer than manual loops.")],
 "Sessions at cookies (login)": [("warn", "Pagkatapos mag-login, tawagin ang `session_regenerate_id(true)`. Sa logout, `session_destroy()` at burahin ang session cookie.",
   "After a login, call `session_regenerate_id(true)`. On logout, `session_destroy()` and delete the session cookie.")],
 "Error handling": [("tip", "Sa development: `display_errors=On`. Sa production: `display_errors=Off` at `log_errors=On` — hindi dapat makita ng user ang detalye ng error.",
   "In development: `display_errors=On`. In production: `display_errors=Off` and `log_errors=On` — users should never see error details.")],
},
"python": {
 "Functions": [("tip", "Ang function na **nagbabalik** (`return`) ng value ay mas madaling i-test at gamitin ulit kaysa sa function na nagpi-print lang.",
   "A function that **returns** a value is easier to test and reuse than one that only prints.")],
 "Loops: for at while": [("tip", "Gamitin ang `enumerate()` kapag kailangan mo ang index at value, at `zip()` para sabay na dumaan sa dalawang listahan — iwas `range(len(...))`.",
   "Use `enumerate()` when you need the index and the value, and `zip()` to walk two lists together — avoid `range(len(...))`.")],
 "Object-Oriented Programming (OOP)": [("why", "Gumamit ng class kapag may **data at mga function na laging magkasama** (hal. `Account` na may balance at deposit). Kung function lang, hindi kailangan ng class.",
   "Use a class when you have **data and functions that always go together** (e.g. an `Account` with a balance and deposit). If it's just functions, you don't need a class.")],
},
"sql": {
 "Aggregate functions at GROUP BY": [("tip", "Basahin ang query sa pagkakasunod na pinapatakbo ito ng database: `FROM` → `WHERE` → `GROUP BY` → `HAVING` → `SELECT` → `ORDER BY` → `LIMIT`.",
   "Read a query in the order the database runs it: `FROM` → `WHERE` → `GROUP BY` → `HAVING` → `SELECT` → `ORDER BY` → `LIMIT`.")],
 "Indexes at performance": [("warn", "Hindi libre ang index: pinapabilis nito ang `SELECT` pero pinapabagal ang `INSERT`/`UPDATE`. Lagyan lang ang mga column na madalas gamitin sa `WHERE`, `JOIN` at `ORDER BY`.",
   "Indexes aren't free: they speed up `SELECT` but slow down `INSERT`/`UPDATE`. Add them only to columns often used in `WHERE`, `JOIN` and `ORDER BY`.")],
 "Paggawa ng table (CREATE TABLE) at data types": [("tip", "Gumamit ng iisang istilo ng pangalan: plural na table (`students`), `snake_case` na columns (`created_at`), at `id` bilang primary key.",
   "Use one naming style: plural tables (`students`), `snake_case` columns (`created_at`), and `id` as the primary key.")],
},
}
