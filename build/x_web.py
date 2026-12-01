"""Real-world sections for web-related guides."""

EXTRA = {}

EXTRA["html"] = [
dict(title="SVG: vector graphics sa loob ng HTML", body="""
Ang **SVG** ay images na gawa sa code — hindi lumalabo kahit i-zoom. Magandang gamitin sa icons, logos, at simpleng charts.
```html
<svg width="220" height="120" viewBox="0 0 220 120">
    <rect x="10" y="10" width="80" height="50" rx="8" fill="#2d6cdf" />
    <circle cx="150" cy="40" r="30" fill="tomato" stroke="black" stroke-width="2" />
    <line x1="10" y1="100" x2="210" y2="100" stroke="gray" />
    <text x="10" y="90" font-size="14">Hello SVG</text>
    <path d="M120 100 L150 75 L180 100 Z" fill="seagreen" />
</svg>
```
- `viewBox` = coordinate system; pinapalaki/pinapaliit ang drawing para kumasya sa `width/height`.
- Puwedeng i-style ng CSS (`fill`, `stroke`) at baguhin ng JavaScript — parang ibang HTML elements.
- Puwede ring i-save bilang `logo.svg` at gamitin sa `<img src="logo.svg">`.
"""),
dict(title="Canvas: pagguhit gamit ang JavaScript", body="""
Ang `<canvas>` ay "pisara" na ginuguhitan ng JavaScript — gamit sa games, charts, at animations.
```html
<canvas id="board" width="300" height="150" style="border:1px solid #ccc"></canvas>
<script>
    const ctx = document.getElementById("board").getContext("2d");
    ctx.fillStyle = "#2d6cdf";
    ctx.fillRect(20, 20, 100, 60);         // x, y, width, height

    ctx.beginPath();
    ctx.arc(200, 75, 40, 0, Math.PI * 2);  // bilog
    ctx.strokeStyle = "tomato";
    ctx.lineWidth = 4;
    ctx.stroke();

    ctx.font = "16px sans-serif";
    ctx.fillStyle = "black";
    ctx.fillText("Canvas!", 20, 130);
</script>
```
| SVG | Canvas |
|---|---|
| bawat hugis ay element (may events, CSS) | pixels lang; kailangang iguhit ulit para gumalaw |
| maganda sa icons, diagrams | maganda sa games, maraming gumagalaw na bagay |
"""),
dict(title="Bootstrap: mabilis na layout gamit ang framework", body="""
Ang **Bootstrap** ay CSS framework — may handang classes para sa grid, buttons, forms, navbar.

**Offline setup:** i-download ang Bootstrap (getbootstrap.com → Download) habang may internet, ilagay sa project:
```html
<link rel="stylesheet" href="bootstrap/css/bootstrap.min.css">
...
<script src="bootstrap/js/bootstrap.bundle.min.js"></script>
```
```html
<nav class="navbar navbar-expand-lg bg-dark navbar-dark">
    <div class="container">
        <a class="navbar-brand" href="#">Store</a>
    </div>
</nav>

<div class="container my-4">
    <div class="row g-3">                       <!-- 12-column grid -->
        <div class="col-12 col-md-6 col-lg-4">  <!-- buong lapad sa phone, 1/2 sa tablet, 1/3 sa desktop -->
            <div class="card">
                <div class="card-body">
                    <h5 class="card-title">Ballpen</h5>
                    <p class="card-text">₱12.00</p>
                    <button class="btn btn-primary">Add to cart</button>
                </div>
            </div>
        </div>
    </div>

    <form class="mt-4">
        <div class="mb-3">
            <label for="email" class="form-label">Email</label>
            <input type="email" class="form-control" id="email">
        </div>
        <button class="btn btn-success">Submit</button>
    </form>

    <table class="table table-striped table-hover"> ... </table>
</div>
```
**Paano aralin ang framework:** huwag kabisaduhin — buksan ang docs sa tabi, kopyahin ang component na kailangan, at baguhin. Pero alamin muna ang plain HTML/CSS para alam mo kung ano ang ginagawa ng bawat class.
"""),
dict(title="Paglalagay ng website online (deployment)", body="""
Ang static site (HTML/CSS/JS lang, walang PHP/database) ay puwedeng i-host nang libre:

| Serbisyo | Paano |
|---|---|
| **GitHub Pages** | i-push sa GitHub → Settings → Pages → piliin ang `main` branch. URL: `username.github.io/repo` |
| **Netlify** / **Vercel** | i-drag-and-drop ang folder sa website nila, o ikonekta ang GitHub repo |
| **Cloudflare Pages** | ikonekta ang GitHub repo |

**Checklist bago mag-deploy:**
- Ang homepage ay `index.html` (lowercase).
- Lahat ng paths ay **relative** at tama ang **case** (`Images/Logo.PNG` ≠ `images/logo.png` sa servers).
- Walang `C:\\Users\\...` na path.
- May `<title>`, `<meta name="description">`, favicon.
- Na-test sa cellphone (DevTools device mode).

Para sa sites na may PHP at database: tingnan ang PHP guide (shared hosting) o Linux guide (sariling server).
"""),
]

EXTRA["css"] = [
dict(title="Tailwind CSS: utility-first na framework", body="""
Sa **Tailwind**, sa HTML mo isinusulat ang styles gamit ang maliliit na utility classes:
```html
<div class="max-w-sm mx-auto p-6 bg-white rounded-xl shadow-md flex items-center gap-4">
    <img class="w-12 h-12 rounded-full" src="avatar.png" alt="">
    <div>
        <p class="text-lg font-semibold text-gray-900">Ana Santos</p>
        <p class="text-sm text-gray-500 hover:text-blue-600">BSIT</p>
    </div>
</div>
```
| Class | Katumbas na CSS |
|---|---|
| `p-6` / `px-4` / `mt-2` | padding 1.5rem / padding-inline 1rem / margin-top .5rem |
| `flex items-center gap-4` | display:flex; align-items:center; gap:1rem |
| `grid grid-cols-3` | grid na 3 columns |
| `text-lg font-semibold` | font-size / font-weight |
| `bg-blue-600 text-white` | kulay |
| `rounded-xl shadow-md` | border-radius / box-shadow |
| `md:grid-cols-2` | media query (≥768px) |
| `hover:bg-blue-700` | `:hover` state |

**Setup (kailangan ng Node.js at internet sa unang install):**
```bash
npm install -D tailwindcss @tailwindcss/cli
npx @tailwindcss/cli -i ./src/input.css -o ./dist/output.css --watch
```
Sa `src/input.css`: `@import "tailwindcss";` — tapos i-link ang `dist/output.css` sa HTML. (Tingnan ang docs ng version na ii-install mo; nagbabago ang setup steps.)

**Bootstrap vs Tailwind:** Bootstrap = handang components (mabilis, pare-pareho ang itsura). Tailwind = building blocks (mas flexible, sarili mong design). Pareho silang CSS sa ilalim — kaya mahalaga ang basics.
"""),
dict(title="Sass/SCSS: CSS na may superpowers", body="""
Ang **Sass** ay CSS na may nesting, variables, mixins at partials; kino-compile ito sa normal na CSS.
```css
/* styles.scss */
$primary: #2d6cdf;

@mixin card-shadow {
    box-shadow: 0 4px 12px rgba(0, 0, 0, .1);
}

.card {
    padding: 1rem;
    @include card-shadow;

    &__title { font-weight: 700; }          /* .card__title */
    &:hover  { border-color: $primary; }    /* .card:hover  */

    .btn {                                  /* .card .btn   */
        background: $primary;
    }
}
```
```bash
npm install -D sass
npx sass styles.scss styles.css --watch
```
Ngayon na may native CSS variables at CSS nesting na ang modern browsers, mas kaunti na ang kailangan sa Sass — pero makikita mo pa rin ito sa maraming existing na project.
"""),
dict(title="Accessibility at magandang design basics", body="""
**Kulay at contrast:** ang text ay dapat may contrast ratio na kahit **4.5:1** sa background (DevTools → piliin ang text → makikita ang contrast sa color picker).

**Focus styles:** huwag tanggalin ang outline nang walang kapalit:
```css
button:focus-visible, a:focus-visible {
    outline: 3px solid #2d6cdf;
    outline-offset: 2px;
}
```
**Spacing system:** gumamit ng iisang scale (hal. 4, 8, 12, 16, 24, 32, 48px) imbes na random na numero — mas mukhang maayos ang design.

**Typography:** 1–2 fonts lang; body text 16px pataas; `line-height` 1.5–1.7; headings na malinaw ang laki ng pagkakaiba.

**Layout:** may sapat na whitespace; i-align ang mga bagay sa iisang grid; 60-30-10 na kulay (60% neutral na background, 30% secondary, 10% accent para sa buttons/highlights).

**Reduced motion:** igalang ang user na ayaw ng animation:
```css
@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; }
}
```
"""),
]

EXTRA["javascript"] = [
dict(title="Modules, npm at project setup", body="""
**ES Modules** — hatiin ang code sa files:
```javascript
// utils.js
export function formatPeso(n) { return "₱" + n.toLocaleString("en-PH", { minimumFractionDigits: 2 }); }
export const TAX = 0.12;
export default function greet(name) { return `Hi ${name}`; }

// main.js
import greet, { formatPeso, TAX } from "./utils.js";
console.log(greet("Ana"), formatPeso(1234.5));
```
Sa browser: `<script type="module" src="main.js"></script>` (kailangan ng local server, hal. VS Code Live Server — hindi gagana sa `file://`).

**npm (Node Package Manager):**
```bash
npm init -y                     # gumawa ng package.json
npm install dayjs               # dependency (kailangan ng internet sa install)
npm install -D vite             # dev dependency (para lang sa development)
npm run dev                     # patakbuhin ang script sa package.json
npm ci                          # i-install ayon sa package-lock.json (eksaktong versions)
```
**Vite** — mabilis na dev server at build tool:
```bash
npm create vite@latest my-app   # pumili ng template (vanilla, react, ...)
cd my-app && npm install && npm run dev
npm run build                   # gumagawa ng optimized na files sa dist/ para i-deploy
```
> Ang `node_modules/` ay huwag i-commit sa Git; ang `package.json` at `package-lock.json` ang i-commit.
"""),
dict(title="Regular expressions (regex)", body="""
Ang **regex** ay pattern para maghanap/mag-validate ng text.
```javascript
const phone = /^09\\d{9}$/;                    // PH mobile: 09 + 9 digits
console.log(phone.test("09171234567"));       // true

const email = /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/;
"Ana: 0917-123-4567, Ben: 0918-765-4321".match(/\\d{4}-\\d{3}-\\d{4}/g);   // lahat ng tugma

"hello world".replace(/o/g, "0");             // hell0 w0rld
"2026-12-01".split(/-/);                      // ['2026', '12', '01']

const m = "ID: STU-0042".match(/STU-(\\d+)/);  // capture group
console.log(m[1]);                            // "0042"
```
| Pattern | Ibig sabihin |
|---|---|
| `.` | kahit anong character |
| `\\d` `\\w` `\\s` | digit, word char (a-z0-9_), whitespace |
| `[abc]` `[^abc]` `[a-z]` | isa sa mga ito / hindi ito / range |
| `*` `+` `?` `{3}` `{2,5}` | 0+, 1+, 0 o 1, eksaktong 3, 2 hanggang 5 |
| `^` `$` | simula / dulo ng string |
| `( )` | group / capture |
| `a\\|b` | a o b |
| flags `g` `i` `m` | global, case-insensitive, multiline |

Pareho ang regex syntax sa Python (`re`), PHP (`preg_match`), Java at iba pa — isang beses mo lang itong aaralin.
"""),
dict(title="Dates at numbers", body="""
```javascript
const now = new Date();                      // petsa at oras ngayon
const d = new Date(2026, 11, 1);             // ⚠️ month ay 0-based: 11 = December
const iso = new Date("2026-12-01T09:30:00");

console.log(d.getFullYear(), d.getMonth() + 1, d.getDate(), d.getDay());   // getDay: 0 = Sunday
console.log(d.toISOString());                // UTC (kaya puwedeng iba ang araw/oras sa Pilipinas, UTC+8)
console.log(d.toLocaleDateString("en-PH", { year: "numeric", month: "long", day: "numeric" }));
console.log(iso.toLocaleTimeString("en-PH"));

// Magdagdag ng 7 araw
const next = new Date(d);
next.setDate(next.getDate() + 7);
console.log(next.toDateString());

// Pagitan ng dalawang petsa (sa araw)
const days = Math.round((next - d) / (1000 * 60 * 60 * 24));
console.log(days);

// Numbers at pera
console.log((1234.5).toFixed(2));
console.log(new Intl.NumberFormat("en-PH", { style: "currency", currency: "PHP" }).format(1234.5));
console.log(0.1 + 0.2);                              // floating point!
console.log(Math.round((0.1 + 0.2) * 100) / 100);
```
> Para sa pera, mas ligtas mag-compute sa **centavos bilang integer** (`12345` = ₱123.45) para iwas floating-point errors.
"""),
dict(title="TypeScript: JavaScript na may types", body="""
Ang **TypeScript** ay JavaScript na may type annotations; nahuhuli nito ang maraming bug bago pa tumakbo ang code. Kino-compile ito sa normal na JS.
```text
// student.ts
interface Student {
    id: number;
    name: string;
    gpa?: number;                 // optional
}

type Status = "active" | "inactive";   // union ng literal values

function describe(s: Student, status: Status = "active"): string {
    return `${s.name} (${status})`;
}

const list: Student[] = [{ id: 1, name: "Ana", gpa: 1.5 }];
describe(list[0]);
describe({ id: 2 });              // ❌ Error: kulang ang 'name'

function first<T>(items: T[]): T | undefined {   // generic
    return items[0];
}
```
```bash
npm install -D typescript
npx tsc --init          # gumawa ng tsconfig.json
npx tsc                 # compile .ts -> .js
```
Kapag marunong ka na ng JavaScript at Java/C++, mabilis mo nang matututunan ang TypeScript — pinagsama nito ang dalawa.
"""),
dict(title="React: intro sa frontend framework", body="""
Ang **React** ay library para gumawa ng UI mula sa **components** — mga function na nagbabalik ng itsura base sa **state**.
```bash
npm create vite@latest my-react-app -- --template react
cd my-react-app && npm install && npm run dev
```
```javascript
// src/App.jsx
import { useState } from "react";

function TodoItem({ text, onDelete }) {          // component na may props
  return (
    <li>
      {text} <button onClick={onDelete}>x</button>
    </li>
  );
}

export default function App() {
  const [todos, setTodos] = useState([]);       // state
  const [input, setInput] = useState("");

  function add() {
    if (!input.trim()) return;
    setTodos([...todos, input.trim()]);         // huwag i-mutate; gumawa ng bagong array
    setInput("");
  }

  return (
    <main>
      <h1>Todos ({todos.length})</h1>
      <input value={input} onChange={(e) => setInput(e.target.value)} />
      <button onClick={add}>Add</button>
      <ul>
        {todos.map((t, i) => (
          <TodoItem key={i} text={t} onDelete={() => setTodos(todos.filter((_, j) => j !== i))} />
        ))}
      </ul>
    </main>
  );
}
```
**Mga pangunahing konsepto:** *component*, *props* (input mula sa parent), *state* (`useState`), *effects* (`useEffect` para sa fetch/timers), *JSX* (HTML-like syntax sa JS). Ang ideya ay pareho sa natutunan mo: **state → render**. Ang Vue, Svelte at Angular ay parehong ideya, ibang syntax.

> Aralin muna nang mabuti ang plain JavaScript (arrays, objects, functions, async) bago mag-React — doon nanggagaling ang 90% ng hirap.
"""),
dict(title="Testing at debugging", body="""
**Debugger sa browser:** DevTools → **Sources** → i-click ang line number para maglagay ng *breakpoint*. Kapag huminto, makikita mo ang values ng lahat ng variables; gamitin ang *Step over* / *Step into*. Puwede ring isulat ang `debugger;` sa code.

**Console tricks:**
```javascript
console.table([{ name: "Ana", gpa: 1.5 }, { name: "Ben", gpa: 2 }]);
console.error("may mali"); console.warn("ingat");
console.time("loop"); /* ... */ console.timeEnd("loop");
```
**Unit testing gamit ang Vitest** (o Jest):
```bash
npm install -D vitest
```
```javascript
// math.js
export const add = (a, b) => a + b;
export function isPalindrome(s) {
  const c = s.toLowerCase().replaceAll(" ", "");
  return c === [...c].reverse().join("");
}

// math.test.js
import { describe, it, expect } from "vitest";
import { add, isPalindrome } from "./math.js";

describe("math", () => {
  it("adds numbers", () => expect(add(2, 3)).toBe(5));
  it("detects palindromes", () => {
    expect(isPalindrome("Race car")).toBe(true);
    expect(isPalindrome("hello")).toBe(false);
  });
});
```
```bash
npx vitest
```
**Ano ang ite-test:** normal na input, edge cases (empty, 0, negative, sobrang laki), at mga input na dapat mag-error.
"""),
dict(title="Deployment ng JS apps", body="""
| Uri ng app | Saan ide-deploy |
|---|---|
| Static (HTML/CSS/JS, React/Vite build) | GitHub Pages, Netlify, Vercel, Cloudflare Pages |
| Node.js server/API | Render, Railway, Fly.io, o sariling Linux server (VPS) |

**Vite/React → Netlify:** `npm run build` → i-upload ang `dist/` folder (o ikonekta ang GitHub repo, build command `npm run build`, publish directory `dist`).

**Node server sa Linux VPS (buod):**
```bash
git clone https://github.com/user/api.git && cd api
npm ci --omit=dev
PORT=3000 node server.js          # i-test
# Gawing service na awtomatikong tumatakbo: systemd o pm2
npm install -g pm2 && pm2 start server.js --name api && pm2 save
```
Tapos ilagay sa likod ng Nginx bilang reverse proxy (tingnan ang Linux guide → Nginx).

**Environment variables para sa secrets:** huwag i-hardcode ang API keys; gamitin ang `process.env.API_KEY` at i-set sa hosting dashboard o `.env` file (na nasa `.gitignore`).
"""),
]

EXTRA["php"] = [
dict(title="Composer: package manager ng PHP", body="""
Ang **Composer** ang nag-i-install ng libraries (packages) at nag-a-autoload ng classes mo.
```bash
composer --version
composer init                          # gumawa ng composer.json
composer require phpmailer/phpmailer   # mag-install ng package (kailangan ng internet)
composer install                       # i-install lahat ayon sa composer.lock
composer dump-autoload
```
```php
<?php
require __DIR__ . "/vendor/autoload.php";   // isang linya lang para magamit lahat ng packages
```
**PSR-4 autoloading ng sarili mong classes** — sa `composer.json`:
```text
{
    "autoload": {
        "psr-4": { "App\\\\": "src/" }
    }
}
```
```php
<?php
// src/Models/Student.php
namespace App\\Models;

class Student { /* ... */ }

// kahit saan:
use App\\Models\\Student;
$s = new Student();
```
> Ang `vendor/` ay huwag i-commit sa Git; i-commit ang `composer.json` at `composer.lock`.
"""),
dict(title="Pagpapadala ng email (PHPMailer)", body="""
Ang built-in na `mail()` ay madalas hindi gumagana sa localhost at napupunta sa spam. Mas maaasahan ang **PHPMailer** gamit ang SMTP.
```php
<?php
use PHPMailer\\PHPMailer\\PHPMailer;
use PHPMailer\\PHPMailer\\Exception;
require __DIR__ . "/vendor/autoload.php";

$mail = new PHPMailer(true);
try {
    $mail->isSMTP();
    $mail->Host       = "smtp.gmail.com";
    $mail->SMTPAuth   = true;
    $mail->Username   = getenv("SMTP_USER");      // huwag i-hardcode ang credentials
    $mail->Password   = getenv("SMTP_PASS");      // Gmail: gumamit ng "App Password"
    $mail->SMTPSecure = PHPMailer::ENCRYPTION_STARTTLS;
    $mail->Port       = 587;

    $mail->setFrom("noreply@example.com", "My App");
    $mail->addAddress($toEmail, $toName);
    $mail->isHTML(true);
    $mail->Subject = "Password reset";
    $mail->Body    = "<p>Click <a href='$link'>here</a> to reset.</p>";
    $mail->AltBody = "Open this link to reset: $link";
    $mail->send();
} catch (Exception $e) {
    error_log("Mail error: " . $mail->ErrorInfo);
}
```
Para sa testing nang walang totoong email: gumamit ng *Mailpit* o *MailHog* (local fake SMTP server na may web inbox).
"""),
dict(title="Laravel: intro sa PHP framework", body="""
Ang **Laravel** ay framework na may handang routing, database (Eloquent ORM), authentication, validation at templating (Blade).
```bash
composer create-project laravel/laravel school-app
cd school-app
php artisan serve                     # http://127.0.0.1:8000
php artisan make:model Student -mcr   # model + migration + controller (resource)
php artisan migrate                   # gawin ang tables mula sa migrations
```
**Route → Controller → Model → View:**
```php
<?php
// routes/web.php
use App\\Http\\Controllers\\StudentController;
Route::resource('students', StudentController::class);

// app/Http/Controllers/StudentController.php
public function index() {
    $students = Student::orderBy('name')->paginate(10);
    return view('students.index', compact('students'));
}
public function store(Request $request) {
    $data = $request->validate([
        'name'  => 'required|max:100',
        'email' => 'required|email|unique:students',
    ]);
    Student::create($data);
    return redirect()->route('students.index')->with('ok', 'Saved!');
}
```
```php
{{-- resources/views/students/index.blade.php --}}
@foreach ($students as $s)
    <p>{{ $s->name }}</p>         {{-- awtomatikong naka-escape (iwas XSS) --}}
@endforeach
{{ $students->links() }}
```
Lahat ng natutunan mo (forms, sessions, PDO, MVC, security) ay ginagawa ng Laravel para sa iyo — kaya mas madali itong maintindihan kapag alam mo na ang plain PHP.
"""),
dict(title="Testing gamit ang PHPUnit", body="""
```bash
composer require --dev phpunit/phpunit
```
```php
<?php
// src/Grade.php
namespace App;
class Grade {
    public static function remark(float $gpa): string {
        if ($gpa < 1.0 || $gpa > 5.0) throw new \\InvalidArgumentException("Invalid GPA");
        return $gpa <= 3.0 ? "Passed" : "Failed";
    }
}
```
```php
<?php
// tests/GradeTest.php
use PHPUnit\\Framework\\TestCase;
use App\\Grade;

final class GradeTest extends TestCase {
    public function testPassing(): void {
        $this->assertSame("Passed", Grade::remark(1.5));
    }
    public function testFailing(): void {
        $this->assertSame("Failed", Grade::remark(5.0));
    }
    public function testInvalid(): void {
        $this->expectException(\\InvalidArgumentException::class);
        Grade::remark(7);
    }
}
```
```bash
vendor/bin/phpunit tests
```
**Debugging:** `var_dump()` + `exit;`, `error_log()` (tingnan ang Apache/PHP error log sa XAMPP), o **Xdebug** + VS Code para sa breakpoints.
"""),
dict(title="Deployment: paglalagay ng PHP site online", body="""
**Option 1 — Shared hosting** (Hostinger, etc. o libreng hosting para sa practice):
1. I-export ang database mula phpMyAdmin (**Export → SQL**).
2. Sa hosting panel: gumawa ng MySQL database at user, tapos **Import** ang `.sql`.
3. I-upload ang files sa `public_html/` (File Manager o FTP gamit ang FileZilla).
4. Palitan ang database credentials sa `db.php` (mas mabuti: sa config file na hindi naka-commit).
5. I-off ang `display_errors`; i-enable ang **HTTPS** (libreng SSL sa karamihan ng hosting).

**Option 2 — Sariling Linux server (VPS):** Nginx/Apache + PHP-FPM + MySQL (tingnan ang Linux guide).

**Checklist:**
- Walang hardcoded na password sa code na nasa GitHub.
- Ang `includes/`, `vendor/`, `.env` ay hindi direktang ma-access mula sa browser (ang `public/` lang ang document root, o lagyan ng `.htaccess` na `Deny from all`).
- Tama ang file permissions (folders 755, files 644; ang `uploads/` lang ang writable).
- Na-test ang lahat ng forms at login sa live site.
"""),
]

EXTRA["sql"] = [
dict(title="Stored procedures at functions (MySQL)", body="""
Ang **stored procedure** ay naka-save na grupo ng SQL statements sa loob ng database — tinatawag na parang function.
```sql
DELIMITER //

CREATE PROCEDURE enroll_student(IN p_student INT, IN p_subject INT)
BEGIN
    IF EXISTS (SELECT 1 FROM enrollments WHERE student_id = p_student AND subject_id = p_subject) THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Already enrolled';
    END IF;
    INSERT INTO enrollments (student_id, subject_id) VALUES (p_student, p_subject);
END //

CREATE FUNCTION remark(g DECIMAL(3,2)) RETURNS VARCHAR(10) DETERMINISTIC
BEGIN
    RETURN IF(g <= 3.00, 'Passed', 'Failed');
END //

DELIMITER ;

CALL enroll_student(1, 2);
SELECT name, remark(gpa) FROM students;
```
- Ang `DELIMITER //` ay kailangan para hindi maputol ang procedure sa unang `;`.
- Hindi sinusuportahan ng **SQLite** ang stored procedures — doon, sa application code (Python/PHP) ginagawa ang logic.
"""),
dict(title="Triggers", body="""
Ang **trigger** ay awtomatikong tumatakbo kapag may `INSERT`, `UPDATE` o `DELETE` sa isang table — magandang gamitin sa audit logs at automatic na pag-update.
```sql
-- SQLite
CREATE TABLE audit_log (id INTEGER PRIMARY KEY, action TEXT, info TEXT, at DATETIME DEFAULT CURRENT_TIMESTAMP);

CREATE TRIGGER log_gpa_change
AFTER UPDATE OF gpa ON students
BEGIN
    INSERT INTO audit_log (action, info)
    VALUES ('gpa_update', NEW.name || ': ' || OLD.gpa || ' -> ' || NEW.gpa);
END;
```
```sql
-- MySQL
DELIMITER //
CREATE TRIGGER reduce_stock
AFTER INSERT ON order_items
FOR EACH ROW
BEGIN
    UPDATE products SET stock = stock - NEW.qty WHERE id = NEW.product_id;
END //
DELIMITER ;
```
`OLD` = value bago ang pagbabago, `NEW` = value pagkatapos. Ingat: ang triggers ay "nakatagong" logic — idokumento ito para hindi malito ang ibang developer.
"""),
dict(title="Pagkonekta ng SQL sa mga programming language", body="""
Ang parehong pattern sa lahat ng language: **connect → prepare (may placeholders) → execute → fetch → close**.

| Language | Library | Placeholder |
|---|---|---|
| Python | `sqlite3`, `mysql-connector-python`, `psycopg` | `?` (sqlite) / `%s` (mysql) |
| PHP | PDO | `?` o `:name` |
| Java | JDBC (`PreparedStatement`) | `?` |
| JavaScript (Node) | `better-sqlite3`, `mysql2` | `?` |
| C/C++ | `sqlite3.h` C API | `?` |

```python
import sqlite3
con = sqlite3.connect("school.db")
con.row_factory = sqlite3.Row
rows = con.execute("SELECT name, gpa FROM students WHERE course = ?", ("BSIT",)).fetchall()
for r in rows:
    print(r["name"], r["gpa"])
with con:                          # transaction: auto-commit o rollback
    con.execute("UPDATE students SET gpa = ? WHERE id = ?", (1.25, 3))
con.close()
```
Tingnan ang PHP guide (PDO) at Java guide (JDBC) para sa buong halimbawa.

**ORMs** — nagma-map ng tables sa classes para hindi na magsulat ng raw SQL: SQLAlchemy (Python), Eloquent (Laravel), Hibernate/JPA (Java), Prisma (Node). Matuto muna ng SQL — lahat ng ORM ay gumagawa ng SQL sa ilalim, at kakailanganin mo ito sa debugging.
"""),
dict(title="Backup, restore at import/export", body="""
```bash
# MySQL / MariaDB
mysqldump -u root -p school > school_backup.sql          # backup ng buong database
mysqldump -u root -p school students > students.sql     # isang table lang
mysql -u root -p school < school_backup.sql              # restore

# SQLite
sqlite3 school.db ".backup school_backup.db"
sqlite3 school.db .dump > school.sql                     # bilang SQL text
sqlite3 new.db < school.sql

# CSV export/import (SQLite CLI)
sqlite3 -header -csv school.db "SELECT * FROM students;" > students.csv
sqlite3 school.db
sqlite> .mode csv
sqlite> .import students.csv students_import
```
Sa phpMyAdmin: **Export** / **Import** tabs. Sa DB Browser for SQLite: **File → Export / Import**.

> Ang backup na hindi pa na-test i-restore ay hindi pa tunay na backup. Subukan paminsan-minsan na i-restore sa ibang database.
"""),
dict(title="NoSQL: kailan hindi SQL ang sagot", body="""
| | Relational (SQL) | Document (MongoDB) | Key-value (Redis) |
|---|---|---|---|
| Istruktura | tables, fixed columns | JSON-like documents, flexible | key → value |
| Relationships | JOINs, foreign keys | naka-embed o references | wala |
| Lakas | consistency, complex queries, transactions | mabilis magbago ng schema | sobrang bilis (cache, sessions) |
| Halimbawa ng gamit | enrollment, POS, banking | content, logs, catalogs | cache, leaderboards |

```text
// MongoDB document
{ "_id": 1, "name": "Ana", "course": "BSIT",
  "subjects": [ { "code": "Math 101", "grade": 1.5 } ] }
```
Para sa karamihan ng school at business systems, **SQL ang tamang default**. Matutunan ang NoSQL kapag may partikular na pangangailangan.
"""),
]
