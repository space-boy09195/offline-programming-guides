FILE, LANG, ICON, TITLE = "html", "html", "🧱", "HTML"
TIER = "easy"
BLURB = "Ang istruktura ng bawat web page. Unang hakbang sa web development."

PANES = [
dict(tab="Start Here", lessons=[
dict(title="Ano ang HTML at paano ito gumagana", body="""
Ang **HTML (HyperText Markup Language)** ay hindi programming language. Isa itong **markup language**: nilalagyan mo ng *label* ang content para malaman ng browser kung ano ito (heading ba, paragraph, link, larawan).

| Language | Trabaho | Kung bahay |
|---|---|---|
| **HTML** | istruktura at content | pader, pinto, kwarto |
| **CSS** | itsura at layout | pintura, dekorasyon |
| **JavaScript** | behavior at interactivity | kuryente, ilaw na bumubukas |

**Kailangan mo lang:** text editor (VS Code, Notepad++, o kahit Notepad) at browser.

1. Gumawa ng folder, hal. `my-site/`.
2. Sa loob, gumawa ng file na `index.html`.
3. I-type ang code, i-save, tapos i-double-click ang file para buksan sa browser.
4. Bawat pagbabago: **save → refresh (F5)**.

> **VS Code tips:** i-type ang `!` tapos `Tab` para awtomatikong magkaroon ng HTML skeleton. I-install ang extension na **Live Server** para kusang nagre-refresh ang browser.
"""),
dict(title="Paano basahin ang HTML syntax", body="""
Halos lahat ng HTML ay **element** na binubuo ng ganito:
```html
<p class="intro">Hello, world!</p>
```
```text
<p class="intro">Hello, world!</p>
 │   │      │         │        └─ closing tag (may /)
 │   │      │         └─ content
 │   │      └─ attribute value (laging naka-quote)
 │   └─ attribute name (dagdag na impormasyon)
 └─ opening tag (pangalan ng element)
```
**Void elements** — walang content at walang closing tag: `<img>`, `<br>`, `<hr>`, `<input>`, `<meta>`, `<link>`.

**Nesting** — puwedeng maglagay ng element sa loob ng element, pero isara ito sa tamang pagkakasunod (*huling binuksan, unang isasara*):
```html
<p>Ito ay <strong>mahalaga</strong> na salita.</p>   <!-- tama -->
<p>Ito ay <strong>mali</p></strong>                   <!-- mali -->
```
**Comments** — hindi lumalabas sa page: `<!-- note para sa sarili -->`

**Paano aralin ang HTML:** hindi mo kailangang kabisaduhin ang 100+ tags. Mga 25 tags ang gagamitin mo 95% ng oras. Ang mahalaga ay alam mo **kung anong tag ang angkop sa bawat uri ng content** (semantic HTML).
"""),
]),

dict(tab="Easy", lessons=[
dict(title="Ang basic na skeleton ng page", body="""
Bawat HTML page ay nagsisimula sa ganito:
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My First Page</title>
</head>
<body>
    <h1>Hello!</h1>
    <p>Ito ang una kong web page.</p>
</body>
</html>
```
| Bahagi | Gamit |
|---|---|
| `<!DOCTYPE html>` | sinasabi sa browser na modern HTML ito |
| `<html lang="en">` | root ng page; `lang` para sa screen readers at search engines |
| `<head>` | impormasyon **tungkol** sa page (hindi nakikita): title, CSS links, meta |
| `<meta charset="UTF-8">` | para tama ang special characters (ñ, é, ₱) |
| `<meta name="viewport" ...>` | para maayos sa cellphone |
| `<title>` | text sa browser tab |
| `<body>` | lahat ng **nakikita** sa page |
"""),
dict(title="Text: headings, paragraphs, formatting", body="""
```html
<h1>Pinakamalaking heading (isa lang dapat kada page)</h1>
<h2>Section heading</h2>
<h3>Subsection</h3>
<!-- hanggang h6 -->

<p>Ang paragraph ay para sa block ng text.
   Ang mga extra spaces at newlines dito ay pinagsasama ng browser sa isang space.</p>

<p>Line<br>break</p>
<hr>  <!-- horizontal line / thematic break -->

<p><strong>Mahalaga</strong> (bold), <em>diin</em> (italic),
   <mark>highlight</mark>, <small>maliit</small>, H<sub>2</sub>O, x<sup>2</sup>,
   <code>print()</code>, <del>tinanggal</del></p>

<blockquote>Mahabang quote mula sa ibang source.</blockquote>
<pre>
Pinapanatili   ang   spaces
   at newlines dito.
</pre>
```
> Gamitin ang headings ayon sa **istruktura**, hindi ayon sa laki. Hindi tamang gumamit ng `<h4>` dahil lang gusto mo ng maliit na text — CSS ang bahala sa laki.

**Special characters (entities):** `&lt;` (<), `&gt;` (>), `&amp;` (&), `&nbsp;` (space na hindi nababali), `&copy;` (©).
"""),
dict(title="Links at images", body="""
```html
<!-- Link papunta sa ibang site -->
<a href="https://example.com">Pumunta sa Example</a>

<!-- Buksan sa bagong tab -->
<a href="https://example.com" target="_blank" rel="noopener">Bagong tab</a>

<!-- Link sa ibang file sa parehong folder -->
<a href="about.html">About</a>
<a href="pages/contact.html">Contact (nasa subfolder)</a>
<a href="../index.html">Bumalik (folder sa itaas)</a>

<!-- Link sa section sa parehong page -->
<a href="#faq">Pumunta sa FAQ</a>
<h2 id="faq">FAQ</h2>

<!-- Email at phone -->
<a href="mailto:ako@email.com">Email me</a>
<a href="tel:+639171234567">Call</a>

<!-- Image -->
<img src="images/logo.png" alt="Logo ng school" width="200">
```
**Paths:**
| Path | Ibig sabihin |
|---|---|
| `photo.jpg` | parehong folder |
| `images/photo.jpg` | sa subfolder na images |
| `../photo.jpg` | isang folder pataas |
| `/photo.jpg` | mula sa root ng website |

> **Laging lagyan ng `alt` ang `<img>`** — binabasa ito ng screen readers at lumalabas kapag hindi nag-load ang image.
"""),
dict(title="Lists", body="""
```html
<!-- Unordered (bullets) -->
<ul>
    <li>Kape</li>
    <li>Tinapay</li>
</ul>

<!-- Ordered (numbers) -->
<ol>
    <li>Buksan ang laptop</li>
    <li>Mag-code</li>
</ol>
<ol start="5" type="a"> ... </ol>

<!-- Nested list -->
<ul>
    <li>Frontend
        <ul>
            <li>HTML</li>
            <li>CSS</li>
        </ul>
    </li>
    <li>Backend</li>
</ul>

<!-- Description list -->
<dl>
    <dt>HTML</dt>
    <dd>Istruktura ng page</dd>
</dl>
```
Ang `<li>` ay dapat **direktang anak** ng `<ul>` o `<ol>`. Ang navigation menus ay kadalasang `<ul>` ng mga link.
"""),
dict(title="Tables", body="""
Gumamit ng table para sa **tabular data** lang (hindi para sa layout ng page).
```html
<table>
    <caption>Grades — 1st Sem</caption>
    <thead>
        <tr>
            <th>Subject</th>
            <th>Grade</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Math 101</td>
            <td>1.50</td>
        </tr>
        <tr>
            <td colspan="2">Merged na cell (2 columns)</td>
        </tr>
    </tbody>
</table>
```
| Tag | Ibig sabihin |
|---|---|
| `<tr>` | table row |
| `<th>` | header cell (bold at naka-center by default) |
| `<td>` | data cell |
| `colspan` / `rowspan` | pagsamahin ang cells pahalang / pababa |

Walang borders by default — sa CSS mo lalagyan (`border-collapse: collapse;`).
"""),
]),

dict(tab="Intermediate", lessons=[
dict(title="Forms at inputs", body="""
Ang forms ang paraan ng user para magpadala ng data.
```html
<form action="/register" method="post">
    <label for="name">Pangalan</label>
    <input type="text" id="name" name="name" required placeholder="Juan Dela Cruz">

    <label for="email">Email</label>
    <input type="email" id="email" name="email" required>

    <label for="pw">Password</label>
    <input type="password" id="pw" name="password" minlength="8">

    <label for="age">Edad</label>
    <input type="number" id="age" name="age" min="1" max="120">

    <label for="bday">Birthday</label>
    <input type="date" id="bday" name="birthday">

    <p>Gender:</p>
    <label><input type="radio" name="gender" value="m"> Male</label>
    <label><input type="radio" name="gender" value="f"> Female</label>

    <label><input type="checkbox" name="agree" required> Sang-ayon ako sa terms</label>

    <label for="course">Course</label>
    <select id="course" name="course">
        <option value="">-- Pumili --</option>
        <option value="bsit">BSIT</option>
        <option value="bscs">BSCS</option>
    </select>

    <label for="msg">Mensahe</label>
    <textarea id="msg" name="message" rows="4"></textarea>

    <button type="submit">Mag-register</button>
</form>
```
**Mahahalagang konsepto:**
- **`name`** — ito ang key na ipapadala sa server (`name=Juan`). Kapag walang `name`, hindi ipapadala ang input.
- **`<label for="id">`** — ikinokonekta ang label sa input (clickable, at para sa accessibility).
- **`method`** — `get` (data sa URL, pang-search) o `post` (data sa body, pang-login/register).
- **`action`** — kung saan ipapadala (PHP file, API). Kung wala pang backend, puwedeng iwanan muna.
- **Validation attributes:** `required`, `min`, `max`, `minlength`, `maxlength`, `pattern="[0-9]{11}"`.

Iba pang input types: `tel`, `url`, `color`, `range`, `file`, `time`, `search`, `hidden`.
"""),
dict(title="Semantic HTML at page layout", body="""
Ang **semantic tags** ay nagsasabi kung *ano ang papel* ng isang bahagi ng page. Mas madaling basahin ng tao, ng search engines, at ng screen readers.
```html
<body>
    <header>
        <h1>Sample Store</h1>
        <nav>
            <ul>
                <li><a href="index.html">Home</a></li>
                <li><a href="products.html">Products</a></li>
            </ul>
        </nav>
    </header>

    <main>
        <section>
            <h2>Bagong Produkto</h2>
            <article>
                <h3>Ballpen</h3>
                <p>₱12.00</p>
            </article>
        </section>
        <aside>Promo ngayong linggo!</aside>
    </main>

    <footer>
        <p>&copy; 2026 Sample Store</p>
    </footer>
</body>
```
| Tag | Gamit |
|---|---|
| `<header>` | itaas na bahagi (logo, title, nav) |
| `<nav>` | grupo ng navigation links |
| `<main>` | pangunahing content (isa lang kada page) |
| `<section>` | thematic na grupo, kadalasang may heading |
| `<article>` | content na buo kahit mag-isa (post, product card, news) |
| `<aside>` | side content (sidebar, ads, related links) |
| `<footer>` | ibabang bahagi |
| `<figure>` + `<figcaption>` | image na may caption |

**`<div>` at `<span>`** — walang ibig sabihin; gamit lang kapag kailangan ng lalagyan para sa CSS. `div` = block (buong linya), `span` = inline (sa loob ng text).

**Block vs inline:** ang block elements (`div`, `p`, `h1`, `section`) ay nagsisimula sa bagong linya at sinasakop ang buong lapad. Ang inline (`span`, `a`, `strong`, `img`) ay sumasabay sa text.
"""),
dict(title="Attributes na madalas gamitin", body="""
| Attribute | Gamit | Halimbawa |
|---|---|---|
| `id` | natatanging pangalan (isa lang sa page) | `<div id="cart">` |
| `class` | grupo para sa CSS/JS (puwedeng marami) | `<p class="note warning">` |
| `style` | inline CSS (iwasan, mas magandang sa CSS file) | `style="color:red"` |
| `title` | tooltip kapag tinutukan ng mouse | `<abbr title="HyperText...">HTML</abbr>` |
| `hidden` | itago | `<p hidden>` |
| `data-*` | sariling data para sa JavaScript | `<button data-id="42">` |
| `disabled` | hindi magagamit | `<button disabled>` |
| `tabindex` | pagkakasunod kapag nag-Tab | `tabindex="0"` |
| `aria-label` | label para sa screen reader | `<button aria-label="Close">×</button>` |

**`id` vs `class`:** `id` para sa isang partikular na element (anchor link, JS target); `class` para sa estilo na ginagamit nang paulit-ulit.
"""),
dict(title="Media: audio, video, iframe", body="""
```html
<video src="videos/demo.mp4" controls width="480" poster="thumb.jpg">
    Hindi suportado ng browser mo ang video.
</video>

<audio controls>
    <source src="audio/song.mp3" type="audio/mpeg">
    <source src="audio/song.ogg" type="audio/ogg">
</audio>

<!-- Mag-embed ng ibang page (hal. YouTube, Google Maps) -->
<iframe src="https://www.youtube.com/embed/VIDEO_ID" width="560" height="315"
        title="Video" allowfullscreen></iframe>

<!-- Responsive images -->
<picture>
    <source media="(max-width: 600px)" srcset="small.jpg">
    <img src="large.jpg" alt="Banner">
</picture>
```
> Para gumana offline ang video/audio, dapat nasa folder mo mismo ang file. Ang `iframe` ng YouTube/Maps ay kailangan ng internet.
"""),
]),

dict(tab="Hard", lessons=[
dict(title="Pagsasama ng HTML, CSS at JavaScript", body="""
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Counter</title>
    <link rel="stylesheet" href="css/style.css">   <!-- external CSS -->
    <style>
        /* internal CSS: ok para sa maliit na page */
        .big { font-size: 3rem; }
    </style>
</head>
<body>
    <p id="count" class="big">0</p>
    <button id="add">+1</button>

    <!-- JS sa dulo ng body (o gamit ang defer sa head) para loaded na ang HTML -->
    <script src="js/app.js"></script>
    <script>
        const el = document.getElementById("count");
        document.getElementById("add").addEventListener("click", () => {
            el.textContent = Number(el.textContent) + 1;
        });
    </script>
</body>
</html>
```
**Karaniwang folder structure:**
```text
my-site/
├── index.html
├── about.html
├── css/
│   └── style.css
├── js/
│   └── app.js
└── images/
    └── logo.png
```
"""),
dict(title="Accessibility (a11y) at SEO basics", body="""
Gawing magagamit ng lahat ang page — kasama ang gumagamit ng screen reader o keyboard lang.

**Accessibility checklist:**
- Bawat `<img>` ay may makabuluhang `alt` (o `alt=""` kung dekorasyon lang).
- Bawat input ay may `<label>`.
- Isang `<h1>`, tapos sunod-sunod na `h2`, `h3` (huwag lumaktaw).
- Gumamit ng `<button>` para sa actions at `<a>` para sa navigation — hindi `<div onclick>`.
- Malinaw na link text: "Basahin ang policy" hindi "Click here".
- Sapat na contrast ng kulay ng text at background.
- Subukang gamitin ang buong page gamit lang ang `Tab`, `Enter` at `Space`.

**SEO (Search Engine Optimization) sa `<head>`:**
```html
<title>Sample Store — School Supplies sa Tanauan</title>
<meta name="description" content="Murang school supplies at office items.">
<meta property="og:title" content="Sample Store">          <!-- preview sa Facebook/Messenger -->
<meta property="og:image" content="https://site.com/preview.jpg">
<link rel="icon" href="favicon.ico">
```
"""),
dict(title="Paano mag-debug at mag-validate ng HTML", body="""
**Browser DevTools (`F12` o right-click → Inspect):**
- **Elements tab** — tingnan ang aktwal na HTML na binasa ng browser; puwede mong i-edit nang live para mag-experiment.
- **Console tab** — errors (hal. hindi makita ang image o script file).
- **Device toolbar** (`Ctrl+Shift+M`) — tingnan ang itsura sa cellphone.

**Karaniwang problema:**
| Sintomas | Malamang na dahilan |
|---|---|
| Hindi lumalabas ang image | mali ang path o filename (case-sensitive sa servers!) |
| Buong page ay naging bold/link | may tag na hindi naisara |
| Walang epekto ang CSS | mali ang `href` ng `<link>`, o hindi na-save/refresh |
| Weird na characters (Ã±) | walang `<meta charset="UTF-8">` |
| Hindi nagse-send ang form input | walang `name` attribute |

**Offline validation:** sa VS Code, i-install ang extension na *HTMLHint*. Ang format document (`Shift+Alt+F`) ay nag-aayos ng indentation — mas madaling makita ang hindi naisarang tags kapag maayos ang indentation.
"""),
dict(title="Susunod na hakbang: mga page na puwede mong gawin", body="""
Gamitin lang ang HTML na natutunan mo, tapos ayusin ang itsura kapag nag-aral ka na ng CSS:
1. **Personal profile / resume page** — headings, image, lists, links.
2. **Recipe page** — ordered list ng steps, table ng ingredients.
3. **Multi-page school org site** — Home, About, Events, Contact (form), na may parehong `<nav>` sa bawat page.
4. **Product catalog** — `<article>` cards, `<figure>` images.
5. **Registration form** — lahat ng input types at validation attributes.

Pagkatapos nito: **CSS guide** para sa design, tapos **JavaScript** para sa interactivity.
"""),
]),

dict(tab="Cheat Sheet", lessons=[
dict(title="HTML quick reference", cheat=True, body="""
| Tag | Gamit |
|---|---|
| `<h1>`–`<h6>` | headings |
| `<p>` `<br>` `<hr>` | paragraph, line break, divider |
| `<strong>` `<em>` `<mark>` `<code>` | bold, italic, highlight, code |
| `<a href="">` | link |
| `<img src="" alt="">` | image |
| `<ul>` `<ol>` `<li>` | lists |
| `<table>` `<tr>` `<th>` `<td>` | table |
| `<thead>` `<tbody>` `<caption>` | table parts |
| `<form action="" method="">` | form |
| `<input type="text/email/password/number/date/checkbox/radio">` | inputs |
| `<label for="">` | label ng input |
| `<select>` `<option>` `<textarea>` `<button>` | iba pang controls |
| `<header>` `<nav>` `<main>` `<footer>` | page layout |
| `<section>` `<article>` `<aside>` | content grouping |
| `<div>` `<span>` | generic block / inline |
| `<video controls>` `<audio controls>` `<iframe>` | media |
| `<link rel="stylesheet" href="">` | CSS file |
| `<script src="">` | JavaScript file |
| `<meta charset="UTF-8">` | encoding |
| `<!-- -->` | comment |
| `&lt; &gt; &amp; &nbsp; &copy;` | special characters |
"""),
]),
]
