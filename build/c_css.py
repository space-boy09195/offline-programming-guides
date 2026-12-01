FILE, LANG, ICON, TITLE = "css", "css", "🎨", "CSS"
TIER = "easy"
BLURB = "Itsura at layout ng web pages: kulay, fonts, spacing, Flexbox, Grid, responsive design."

PANES = [
dict(tab="Start Here", lessons=[
dict(title="Ano ang CSS at paano ito ikinakabit", body="""
Ang **CSS (Cascading Style Sheets)** ang nagsasabi sa browser kung *paano ipapakita* ang HTML: kulay, laki, spacing, posisyon, animation.

**3 paraan ng paglalagay ng CSS:**
```html
<!-- 1. External file (PINAKAMAGANDA: isang CSS para sa maraming page) -->
<link rel="stylesheet" href="css/style.css">

<!-- 2. Internal, sa loob ng <head> -->
<style>
    p { color: navy; }
</style>

<!-- 3. Inline (iwasan; mahirap i-maintain) -->
<p style="color: navy;">Hello</p>
```
**Setup:** gumawa ng `index.html` at `css/style.css`, i-link gamit ang `<link>`, buksan sa browser. Bawat pagbabago: save → refresh.

> **DevTools ang pinakamahalagang tool sa pag-aaral ng CSS.** Pindutin ang `F12`, piliin ang element, at baguhin ang CSS sa **Styles** panel nang live. Makikita mo rin kung aling rule ang nananalo at alin ang naka-strikethrough.
"""),
dict(title="Paano basahin ang CSS syntax", body="""
```css
h1 {
    color: darkblue;
    font-size: 32px;
}
```
```text
h1 {  color:   darkblue ;  }
│     │        │        │
│     │        │        └─ semicolon: tapos na ang declaration
│     │        └─ value
│     └─ property
└─ selector (sino ang lalagyan ng style)

Ang  "color: darkblue;"  ay tinatawag na declaration.
Ang buong  h1 { ... }    ay tinatawag na rule.
```
**Comments:** `/* ganito */`

**Paano aralin ang CSS:** ang CSS ay maraming properties, pero ilang *konsepto* lang ang talagang mahalaga:
1. **Selectors** — paano piliin ang element.
2. **Box model** — bawat element ay kahon na may content, padding, border, margin.
3. **Cascade at specificity** — aling rule ang mananalo kapag nagbanggaan.
4. **Layout** — Flexbox at Grid.
5. **Responsive** — media queries.

Kapag naintindihan mo ang limang ito, ang iba ay hahanapin mo na lang sa cheat sheet.
"""),
]),

dict(tab="Easy", lessons=[
dict(title="Selectors", body="""
```css
p { }                  /* lahat ng <p> (type selector) */
.card { }              /* lahat ng may class="card" */
#header { }            /* ang element na may id="header" */
* { }                  /* lahat */

h1, h2, h3 { }         /* grupo: parehong style sa tatlo */
nav a { }              /* <a> na nasa LOOB ng <nav> (descendant) */
ul > li { }            /* <li> na DIREKTANG anak ng <ul> */
h2 + p { }             /* <p> na kasunod agad ng <h2> */
a.button { }           /* <a> na may class="button" */
.card.featured { }     /* may PAREHONG class na card at featured */

input[type="email"] { }    /* attribute selector */
a[href^="https"] { }       /* href na nagsisimula sa https */
```
**Pseudo-classes (state):**
```css
a:hover { }            /* kapag tinutukan ng mouse */
input:focus { }        /* kapag naka-select ang input */
button:disabled { }
li:first-child { }
li:last-child { }
li:nth-child(odd) { }  /* 1st, 3rd, 5th... (pang-zebra stripes) */
p:not(.note) { }
```
**Pseudo-elements:**
```css
p::first-line { }
.required::after { content: " *"; color: red; }
```
"""),
dict(title="Colors, units at text", body="""
**Colors:**
```css
color: red;                       /* pangalan */
color: #2d6cdf;                   /* hex */
color: rgb(45, 108, 223);
color: rgba(0, 0, 0, 0.5);        /* may transparency (0–1) */
color: hsl(220, 70%, 52%);        /* hue, saturation, lightness: madaling i-adjust */
background-color: #f7f6f2;
```
**Units:**
| Unit | Ibig sabihin | Kailan gagamitin |
|---|---|---|
| `px` | pixels | borders, maliliit na detalye |
| `rem` | relative sa font-size ng root (default 16px) | font sizes, spacing (recommended) |
| `em` | relative sa font-size ng parent | padding na dapat lumaki kasama ng text |
| `%` | percent ng parent | widths |
| `vw` / `vh` | 1% ng lapad/taas ng screen | full-screen sections |
| `fr` | fraction ng natitirang space (Grid lang) | grid columns |

**Text at fonts:**
```css
body {
    font-family: "Segoe UI", Roboto, Arial, sans-serif;  /* fallbacks */
    font-size: 1rem;
    line-height: 1.6;          /* spacing ng mga linya: walang unit = multiplier */
    color: #222;
}
h1 {
    font-size: 2.5rem;
    font-weight: 700;          /* 400 normal, 700 bold */
    text-align: center;
    letter-spacing: 0.5px;
    text-transform: uppercase;
}
a { text-decoration: none; }
p { max-width: 65ch; }         /* mga 65 characters kada linya: madaling basahin */
```
"""),
dict(title="Ang Box Model", body="""
**Bawat element ay isang kahon.** Ito ang pinakamahalagang konsepto sa CSS.
```text
┌─────────────── margin (labas, transparent) ───────────────┐
│  ┌──────────── border ─────────────────────────────────┐  │
│  │  ┌───────── padding (loob, may background) ──────┐  │  │
│  │  │                                               │  │  │
│  │  │               CONTENT (width × height)        │  │  │
│  │  │                                               │  │  │
│  │  └───────────────────────────────────────────────┘  │  │
│  └─────────────────────────────────────────────────────┘  │
└───────────────────────────────────────────────────────────┘
```
```css
.card {
    width: 300px;
    padding: 16px;                 /* lahat ng gilid */
    padding: 10px 20px;            /* taas/baba  kaliwa/kanan */
    padding: 5px 10px 15px 20px;   /* taas kanan baba kaliwa (clockwise) */
    border: 1px solid #ddd;
    border-radius: 12px;           /* bilugan ang kanto */
    margin: 20px auto;             /* auto sa kaliwa/kanan = naka-center */
}
```
**Ilagay ito sa simula ng BAWAT CSS file mo:**
```css
*, *::before, *::after {
    box-sizing: border-box;        /* kasama na ang padding at border sa width */
}
body { margin: 0; }
```
Kung wala ang `border-box`, ang `width: 300px` + `padding: 16px` ay magiging 332px na lapad — nakakalito.

> **Debug trick:** `* { outline: 1px solid red; }` — makikita mo ang lahat ng kahon at kung alin ang lumalampas.
"""),
dict(title="Backgrounds, borders at shadows", body="""
```css
.hero {
    background-color: #1e2128;
    background-image: url("../images/bg.jpg");
    background-size: cover;            /* punuin ang kahon */
    background-position: center;
    background-repeat: no-repeat;
}
.gradient {
    background: linear-gradient(135deg, #2d6cdf, #8e44ad);
}
.box {
    border: 2px dashed #999;           /* solid, dashed, dotted */
    border-left: 4px solid green;
    border-radius: 50%;                /* bilog (kung square ang kahon) */
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);   /* x y blur color */
    opacity: 0.9;
}
```
> Ang `url()` sa CSS ay relative sa **CSS file**, hindi sa HTML. Kaya `../images/bg.jpg` kung nasa `css/` folder ang style.css.
"""),
dict(title="Display: block, inline, inline-block, none", body="""
```css
div  { display: block; }          /* buong linya, puwedeng lagyan ng width/height */
span { display: inline; }         /* sumasabay sa text, HINDI gumagana ang width/height */
.badge { display: inline-block; } /* sumasabay sa text PERO gumagana ang width/height/padding */
.hidden { display: none; }        /* tanggal sa page (walang space) */
.ghost { visibility: hidden; }    /* hindi nakikita pero may space pa rin */
```
Halimbawa — gawing pahalang ang `<ul>` na menu:
```css
nav ul { list-style: none; padding: 0; margin: 0; }
nav li { display: inline-block; margin-right: 16px; }
```
(Mas maganda pa ito gamit ang Flexbox — sunod na section.)
"""),
]),

dict(tab="Intermediate", lessons=[
dict(title="Flexbox (1-dimensional layout)", body="""
Ang Flexbox ay para sa pag-aayos ng items sa **isang hanay** (row o column).
```css
.container {
    display: flex;
    flex-direction: row;          /* row (default) | column */
    justify-content: space-between; /* ayos sa MAIN axis */
    align-items: center;          /* ayos sa CROSS axis */
    gap: 16px;                    /* space sa pagitan ng items */
    flex-wrap: wrap;              /* bumaba sa susunod na linya kapag kulang ang space */
}
```
| `justify-content` | Resulta |
|---|---|
| `flex-start` | lahat sa simula |
| `center` | lahat sa gitna |
| `space-between` | una sa simula, huli sa dulo, pantay ang pagitan |
| `space-around` / `space-evenly` | pantay na space sa paligid |

**Main axis vs cross axis:** kung `row`, ang main axis ay pahalang (←→) at cross axis ay patayo (↑↓). Kung `column`, baligtad.

**Sa mga anak (items):**
```css
.item { flex: 1; }              /* hatiin nang pantay ang natitirang space */
.sidebar { flex: 0 0 250px; }   /* hindi lalaki, hindi liliit, 250px */
.push-right { margin-left: auto; } /* itulak sa dulo */
```
**Mga karaniwang gamit:**
```css
/* Perfect centering */
.center { display: flex; justify-content: center; align-items: center; min-height: 100vh; }

/* Navbar: logo sa kaliwa, links sa kanan */
.navbar { display: flex; justify-content: space-between; align-items: center; padding: 12px 24px; }
.navbar ul { display: flex; gap: 20px; list-style: none; margin: 0; }
```
"""),
dict(title="CSS Grid (2-dimensional layout)", body="""
Ang Grid ay para sa **rows at columns nang sabay** — page layouts, galleries, dashboards.
```css
.gallery {
    display: grid;
    grid-template-columns: repeat(3, 1fr);   /* 3 pantay na columns */
    gap: 16px;
}

/* Responsive na walang media query: kasya-kasya ang cards na min 220px */
.cards {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
    gap: 20px;
}
```
**Page layout gamit ang named areas:**
```css
.page {
    display: grid;
    grid-template-columns: 250px 1fr;
    grid-template-rows: auto 1fr auto;
    grid-template-areas:
        "header header"
        "sidebar main"
        "footer footer";
    min-height: 100vh;
}
header { grid-area: header; }
aside  { grid-area: sidebar; }
main   { grid-area: main; }
footer { grid-area: footer; }
```
**Pagsakop ng maraming cell:**
```css
.wide { grid-column: span 2; }
.tall { grid-row: 1 / 3; }        /* mula line 1 hanggang line 3 */
```
| Flexbox | Grid |
|---|---|
| isang direksyon | rows + columns |
| content ang nagdidikta ng laki | layout ang nagdidikta |
| navbars, button groups, centering | page layout, cards, galleries |

Madalas gamitin nang **magkasama**: Grid para sa page, Flexbox sa loob ng bawat card.
"""),
dict(title="Positioning at z-index", body="""
```css
.static   { position: static; }   /* default, sumusunod sa normal flow */
.relative { position: relative; top: 10px; }  /* inuurong mula sa normal na puwesto */
.absolute { position: absolute; top: 0; right: 0; }
            /* inaalis sa flow; nakaposisyon relative sa pinakamalapit na ancestor na may position */
.fixed    { position: fixed; bottom: 20px; right: 20px; }  /* nakadikit sa screen kahit mag-scroll */
.sticky   { position: sticky; top: 0; }   /* normal hanggang maabot ang top: 0, tapos dumidikit */
```
**Karaniwang pattern — badge sa kanto ng card:**
```css
.card { position: relative; }
.card .badge { position: absolute; top: 8px; right: 8px; }
```
**z-index** — sino ang nasa ibabaw kapag nag-overlap (mas malaki = mas nasa ibabaw). Gumagana lang sa elements na may `position` na hindi `static` (o flex/grid items).
```css
.modal-backdrop { position: fixed; inset: 0; background: rgba(0,0,0,.5); z-index: 100; }
.modal { position: fixed; z-index: 101; }
```
"""),
dict(title="Cascade, specificity at inheritance", body="""
Kapag dalawang rule ang tumatama sa parehong element, alin ang mananalo?

**1. Specificity** (mas tiyak, mas malakas):
| Selector | Puntos (a, b, c) |
|---|---|
| `style="..."` (inline) | pinakamalakas |
| `#id` | (1, 0, 0) |
| `.class`, `:hover`, `[attr]` | (0, 1, 0) |
| `p`, `::before` | (0, 0, 1) |

```css
p { color: black; }              /* 0,0,1 */
.note { color: blue; }           /* 0,1,0  -> nananalo kay p */
#main .note { color: green; }    /* 1,1,0  -> nananalo sa lahat sa taas */
```
**2. Order** — kapag parehong specificity, ang **huling isinulat** ang mananalo.

**3. `!important`** — tinatalo ang lahat. **Iwasan**; senyales ito na magulo ang CSS mo.

**Inheritance** — may properties na namamana ng mga anak (`color`, `font-*`, `line-height`), at may hindi (`margin`, `padding`, `border`, `background`). Kaya ang `font-family` sa `body` ay umaabot sa lahat.

> **Kapag "ayaw gumana" ng CSS mo:** buksan ang DevTools → piliin ang element → tingnan sa Styles kung naka-strikethrough ang rule mo at kung anong rule ang tumalo rito.
"""),
dict(title="Responsive design at media queries", body="""
Ang page ay dapat maayos sa cellphone, tablet at desktop.

**1. Siguraduhing may viewport meta sa HTML:**
```html
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```
**2. Mobile-first:** isulat muna ang style para sa maliit na screen, tapos dagdagan para sa malaki.
```css
.cards { display: grid; grid-template-columns: 1fr; gap: 16px; }

@media (min-width: 600px) {        /* tablet pataas */
    .cards { grid-template-columns: repeat(2, 1fr); }
}
@media (min-width: 1000px) {       /* desktop pataas */
    .cards { grid-template-columns: repeat(4, 1fr); }
}
```
**3. Flexible na images at containers:**
```css
img { max-width: 100%; height: auto; }
.container { width: min(1100px, 100% - 32px); margin-inline: auto; }
h1 { font-size: clamp(1.8rem, 5vw, 3rem); }   /* min, ideal, max */
```
**Iba pang media features:**
```css
@media (prefers-color-scheme: dark) { body { background: #111; color: #eee; } }
@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }
@media print { nav, footer { display: none; } }
```
"""),
]),

dict(tab="Hard", lessons=[
dict(title="CSS variables (custom properties)", body="""
```css
:root {
    --primary: #2d6cdf;
    --text: #1d1f23;
    --bg: #ffffff;
    --radius: 10px;
    --space: 16px;
}
.button {
    background: var(--primary);
    border-radius: var(--radius);
    padding: calc(var(--space) / 2) var(--space);
}
/* Dark theme: palitan lang ang values */
[data-theme="dark"] {
    --text: #eeeeee;
    --bg: #15171b;
}
body { background: var(--bg); color: var(--text); }
```
Sa JavaScript: `document.documentElement.dataset.theme = "dark";` — at magbabago agad ang lahat ng kulay. Ganito gumagana ang dark mode toggle ng guide na ito.
"""),
dict(title="Transitions, transforms at animations", body="""
```css
.button {
    background: #2d6cdf;
    transition: background 0.2s ease, transform 0.2s ease;
}
.button:hover {
    background: #1b4fb0;
    transform: translateY(-2px);
}

/* Transforms */
.rotate { transform: rotate(45deg); }
.grow   { transform: scale(1.1); }
.move   { transform: translate(20px, -10px); }

/* Keyframe animation */
@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to   { opacity: 1; transform: translateY(0); }
}
.card { animation: fadeIn 0.4s ease-out both; }

@keyframes spin { to { transform: rotate(360deg); } }
.loader {
    width: 32px; height: 32px;
    border: 4px solid #ddd; border-top-color: #2d6cdf;
    border-radius: 50%;
    animation: spin 0.8s linear infinite;
}
```
> Para sa smooth na animation, i-animate ang `transform` at `opacity` lang — mabigat sa browser ang pag-animate ng `width`, `height`, `top`, `margin`.
"""),
dict(title="Paano mag-organize ng CSS sa totoong project", body="""
**Pagkakasunod sa loob ng `style.css`:**
```css
/* 1. Reset at variables */
*, *::before, *::after { box-sizing: border-box; }
:root { --primary: #2d6cdf; }

/* 2. Base (elements) */
body { font-family: system-ui, sans-serif; line-height: 1.6; margin: 0; }
a { color: var(--primary); }

/* 3. Layout */
.container { width: min(1100px, 100% - 32px); margin-inline: auto; }

/* 4. Components */
.btn { }
.btn--primary { }
.card { }
.card__title { }

/* 5. Utilities */
.text-center { text-align: center; }
.mt-2 { margin-top: 2rem; }
```
**BEM naming** (Block__Element--Modifier) — malinaw kung saan galing ang bawat class:
```html
<div class="card card--featured">
    <h3 class="card__title">Title</h3>
    <button class="card__btn">Buy</button>
</div>
```
**Mga gawi ng maayos na CSS:**
- Gumamit ng **classes**, hindi IDs, para sa styling.
- Iwasan ang sobrang haba ng selectors (`.page .main .list ul li a span`).
- Isang lugar lang ang kulay at spacing values — CSS variables.
- Kapag gumagamit ka ng framework (Bootstrap, Tailwind), siguraduhing naiintindihan mo muna ang plain CSS — ang frameworks ay CSS rin sa ilalim.
"""),
dict(title="Paano mag-debug ng layout", body="""
| Problema | Saan titingin |
|---|---|
| May horizontal scrollbar sa cellphone | may element na lampas sa 100% (gamitin ang `* { outline: 1px solid red }`), kulang ng `max-width: 100%` ang image |
| Hindi gumagana ang `width` sa `<span>`/`<a>` | inline ito; gawing `inline-block` o `block` |
| Hindi gumagana ang `z-index` | walang `position` ang element |
| Hindi naka-center | `margin: auto` kailangan ng `width`; o gamitin ang flex centering |
| Nag-collapse ang margins (nawala ang space) | **margin collapse** ng magkatabing vertical margins; gumamit ng `padding` o `gap` |
| Hindi nag-a-apply ang style | specificity / typo / hindi na-link ang CSS → DevTools |
| Iba ang itsura sa ibang browser | magdagdag ng reset (`box-sizing`, `margin: 0`) |

Sa DevTools, may **Flexbox at Grid overlay** — i-click ang maliit na `flex`/`grid` badge sa Elements panel para makita ang mga linya at gaps.
"""),
dict(title="Susunod na hakbang: mga design na puwede mong gawin", body="""
1. **I-style ang HTML pages** na ginawa mo (profile, recipe, org site).
2. **Responsive navbar** — logo + links, nagiging vertical sa cellphone.
3. **Product card grid** — `auto-fill` + `minmax`, hover effect, badge sa kanto.
4. **Landing page** — hero section na may background image, features sa Grid, footer.
5. **Dashboard layout** — sidebar + header + main gamit ang `grid-template-areas`, may dark mode gamit ang CSS variables.

Pagkatapos: **JavaScript guide** para gawing interactive ang mga ito.
"""),
]),

dict(tab="Cheat Sheet", lessons=[
dict(title="CSS quick reference", cheat=True, body="""
| Property / Syntax | Gamit |
|---|---|
| `.class #id el el > child :hover ::after` | selectors |
| `color background-color opacity` | kulay |
| `font-family font-size font-weight line-height` | text |
| `text-align text-decoration text-transform` | text format |
| `width height max-width min-height` | laki |
| `margin padding` (taas kanan baba kaliwa) | spacing |
| `border border-radius box-shadow` | gilid at anino |
| `box-sizing: border-box` | laging gamitin |
| `display: block / inline / inline-block / none / flex / grid` | display |
| `flex-direction justify-content align-items gap flex-wrap` | flex container |
| `flex: 1` | flex item |
| `grid-template-columns: repeat(3, 1fr)` | grid columns |
| `repeat(auto-fill, minmax(200px, 1fr))` | responsive grid |
| `grid-template-areas grid-area grid-column: span 2` | grid placement |
| `position: relative / absolute / fixed / sticky` | positioning |
| `top right bottom left inset z-index` | position offsets |
| `@media (min-width: 600px) { }` | responsive |
| `--name: value; var(--name)` | variables |
| `calc() min() max() clamp()` | math |
| `transition: prop 0.2s ease` | transition |
| `transform: translate() scale() rotate()` | transform |
| `@keyframes name { from {} to {} }` | animation |
| `overflow: hidden / auto` | sobrang content |
| `cursor: pointer` | mouse cursor |
| `object-fit: cover` | image fit |
"""),
]),
]
