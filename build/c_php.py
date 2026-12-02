from common import logic_lesson
FILE, LANG, ICON, TITLE = "php", "php", "🐘", "PHP"
TIER = "intermediate"
BLURB = "Server-side language: forms, login, at web apps na kumokonekta sa database."

PANES = [
dict(tab="Start Here", lessons=[
dict(title="Ano ang PHP at paano mag-setup offline", body="""
Ang **PHP** ay tumatakbo sa **server**, hindi sa browser. Ang server ang nagpapatakbo ng PHP code at nagpapadala lang ng resultang **HTML** sa browser.
```text
Browser ──request──► Web server (Apache) ──► PHP ──► MySQL
   ▲                                            │
   └────────────── HTML na resulta ◄────────────┘
```
**Setup gamit ang XAMPP (Windows/Linux/Mac):**
1. I-install ang **XAMPP** (may kasamang Apache, PHP, MySQL/MariaDB, phpMyAdmin).
2. Buksan ang XAMPP Control Panel → **Start** ang Apache at MySQL.
3. Ilagay ang project folder mo sa `C:\\xampp\\htdocs\\myapp\\`.
4. Buksan sa browser: `http://localhost/myapp/`.
5. Database: `http://localhost/phpmyadmin`.

**Walang XAMPP?** Kung naka-install ang PHP:
```bash
php -v
php -S localhost:8000        # built-in server sa kasalukuyang folder
php script.php               # patakbuhin sa terminal
```
> **Hindi gagana** kung i-double-click mo lang ang `.php` file. Dapat dumaan sa server (`http://localhost/...`).
"""),
dict(title="Paano basahin ang PHP syntax", body="""
```php
<?php
// Nagsisimula ang PHP code sa <?php
$name = "Juan";                // variables: laging may $
$age = 20;
echo "Hello, $name!";          // echo = i-output (magiging bahagi ng HTML)
echo 'Single quotes: $name';   // hindi papalitan ang variable sa single quotes
?>
```
**Paghahalo ng PHP at HTML:**
```php
<!DOCTYPE html>
<html>
<body>
    <h1>Hello, <?= htmlspecialchars($name) ?>!</h1>
    <?php if ($age >= 18): ?>
        <p>Adult ka na.</p>
    <?php else: ?>
        <p>Minor pa.</p>
    <?php endif; ?>
</body>
</html>
```
- Ang `<?= $x ?>` ay shortcut ng `<?php echo $x; ?>`.
- Bawat statement ay nagtatapos sa `;`.
- Comments: `// isang linya`, `# isang linya`, `/* marami */`.
- Sa file na purong PHP lang, puwedeng huwag nang isara ang `?>` sa dulo (iwas sa aksidenteng whitespace).
"""),
logic_lesson("PHP", """<?php
$numbers = [4, 17, 9, 23, 5];
$biggest = $numbers[0];
foreach ($numbers as $n) {
    if ($n > $biggest) {
        $biggest = $n;
    }
}
echo $biggest;  // 23"""),
]),

dict(tab="Easy", lessons=[
dict(title="Variables, types at operators", body="""
```php
<?php
$name = "Ana";          // string
$age = 20;              // int
$gpa = 1.75;            // float
$enrolled = true;       // bool
$nothing = null;
const SCHOOL = "My School";   // constant (walang $)

var_dump($gpa);         // float(1.75) — makikita ang type at value (pang-debug)
echo gettype($age);     // integer

// Operators
echo 7 / 2;             // 3.5
echo intdiv(7, 2);      // 3
echo 7 % 2;             // 1
echo 2 ** 10;           // 1024
echo "Hi " . $name;     // . = string concatenation (hindi +)
$age++;
$total = 0;
$total += 5;
$greeting = "Hi";
$greeting .= " there";  // append

// Comparison
var_dump("5" == 5);     // true  (loose: kino-convert ang type)
var_dump("5" === 5);    // false (strict: dapat parehong type) — ITO ang gamitin
$user = $_GET["user"] ?? "guest";   // null coalescing: default kung wala
```
"""),
dict(title="Strings", body="""
```php
<?php
$s = "  Hello World  ";
echo strlen($s);
echo trim($s);
echo strtoupper($s), strtolower($s), ucfirst("ana"), ucwords("ana santos");
echo str_replace("World", "PH", $s);
echo substr("Hello", 0, 3);             // Hel
echo strpos("Hello", "l");              // 2 (false kapag wala)
echo str_contains("Hello", "ell");      // PHP 8
$parts = explode(",", "a,b,c");         // string -> array
echo implode("-", $parts);              // array -> string
echo strrev("abc");
echo number_format(1234567.891, 2);     // 1,234,567.89
printf("%s is %d years old, GPA %.2f\\n", "Ana", 20, 1.5);
$text = sprintf("%05d", 42);            // 00042

// Heredoc: mahabang text na may variables
$html = <<<HTML
<div class="card">
    <h2>$name</h2>
</div>
HTML;
```
"""),
dict(title="Conditions", body="""
```php
<?php
$grade = 82;
if ($grade >= 90) {
    echo "Excellent";
} elseif ($grade >= 75) {
    echo "Passed";
} else {
    echo "Failed";
}

$status = $grade >= 75 ? "Passed" : "Failed";   // ternary

switch ($day) {
    case "Sat":
    case "Sun":
        echo "Weekend";
        break;
    default:
        echo "Weekday";
}

// match (PHP 8): mas maikli, strict comparison, nagbabalik ng value
$type = match ($day) {
    "Sat", "Sun" => "Weekend",
    default      => "Weekday",
};
```
Logical: `&&`, `||`, `!`. **Falsy values:** `false`, `0`, `0.0`, `""`, `"0"`, `[]`, `null`.
"""),
dict(title="Loops", body="""
```php
<?php
for ($i = 1; $i <= 5; $i++) {
    echo "$i ";
}

$n = 3;
while ($n > 0) {
    echo $n--;
}

do {
    echo "isang beses man lang";
} while (false);

$fruits = ["apple", "banana", "mango"];
foreach ($fruits as $fruit) {
    echo $fruit . "<br>";
}
foreach ($fruits as $index => $fruit) {
    echo "$index: $fruit<br>";
}
```
Halimbawa — gumawa ng HTML table mula sa loop:
```php
<table border="1">
<?php for ($i = 1; $i <= 10; $i++): ?>
    <tr><td>7 x <?= $i ?></td><td><?= 7 * $i ?></td></tr>
<?php endfor; ?>
</table>
```
"""),
dict(title="Arrays", body="""
PHP arrays ay puwedeng **indexed** (0, 1, 2...) o **associative** (key → value).
```php
<?php
// Indexed
$nums = [5, 3, 9];
$nums[] = 1;                  // dagdag sa dulo
echo count($nums);            // 4
echo $nums[0];

// Associative
$student = [
    "name"   => "Ana",
    "age"    => 20,
    "course" => "BSIT",
];
echo $student["name"];
$student["email"] = "ana@mail.com";
unset($student["age"]);
foreach ($student as $key => $value) {
    echo "$key: $value<br>";
}

// Multi-dimensional: listahan ng records (parang rows ng database)
$students = [
    ["name" => "Ana", "gpa" => 1.5],
    ["name" => "Ben", "gpa" => 2.25],
];
echo $students[1]["name"];    // Ben

print_r($students);           // pang-debug: ipakita ang buong array
```
**Mahahalagang array functions:**
```php
sort($nums); rsort($nums);                    // ayusin ang values
asort($a); ksort($a);                         // associative: ayon sa value / key
in_array(9, $nums);                           // may 9 ba?
array_key_exists("name", $student);
array_push($nums, 7); array_pop($nums);
array_sum($nums); max($nums); min($nums);
array_slice($nums, 0, 2);
array_merge($a, $b);
array_keys($student); array_values($student);
array_map(fn($x) => $x * 2, $nums);
array_filter($nums, fn($x) => $x > 3);
usort($students, fn($a, $b) => $a["gpa"] <=> $b["gpa"]);   // <=> spaceship operator
```
"""),
dict(title="Functions", body="""
```php
<?php
function greet(string $name = "friend"): string {
    return "Hi, $name!";
}

function add(int $a, int $b): int {
    return $a + $b;
}

function average(array $values): float {
    return count($values) ? array_sum($values) / count($values) : 0;
}

function addTax(float &$price): void {   // & = by reference: binabago ang original
    $price *= 1.12;
}

echo greet();
echo add(2, 3);
$p = 100;
addTax($p);       // $p = 112

// Arrow function at anonymous function
$double = fn($x) => $x * 2;
$square = function ($x) { return $x * $x; };
echo $double(4), $square(3);

// Named arguments (PHP 8)
echo greet(name: "Ben");
```
Ang type hints (`string`, `int`, `: float`) ay opsyonal pero nakakatulong mahuli ang bugs. Ilagay sa itaas ng file ang `declare(strict_types=1);` para mas mahigpit.

**Paghahati ng code sa files:**
```php
require_once "includes/db.php";        // fatal error kung wala
include "partials/header.php";         // warning lang kung wala
```
"""),
]),

dict(tab="Intermediate", lessons=[
dict(title="Forms: GET at POST", body="""
**form.html**
```html
<form action="process.php" method="post">
    <input type="text" name="name" required>
    <input type="email" name="email" required>
    <select name="course">
        <option value="BSIT">BSIT</option>
        <option value="BSCS">BSCS</option>
    </select>
    <button type="submit">Send</button>
</form>
```
**process.php**
```php
<?php
if ($_SERVER["REQUEST_METHOD"] !== "POST") {
    header("Location: form.html");
    exit;
}

$name   = trim($_POST["name"] ?? "");
$email  = trim($_POST["email"] ?? "");
$course = $_POST["course"] ?? "";

$errors = [];
if ($name === "") $errors[] = "Name is required.";
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) $errors[] = "Invalid email.";
if (!in_array($course, ["BSIT", "BSCS"], true)) $errors[] = "Invalid course.";

if ($errors) {
    foreach ($errors as $e) echo "<p style='color:red'>" . htmlspecialchars($e) . "</p>";
} else {
    echo "<p>Salamat, " . htmlspecialchars($name) . "!</p>";
}
```
| Superglobal | Laman |
|---|---|
| `$_GET` | data mula sa URL (`page.php?id=5`) |
| `$_POST` | data mula sa form na `method="post"` |
| `$_SERVER` | info tungkol sa request (method, URI, IP) |
| `$_SESSION` | data na naaalala sa pagitan ng pages |
| `$_COOKIE` | cookies |
| `$_FILES` | uploaded files |

> **Dalawang golden rule:**
>
> 1. **Huwag magtiwala sa input** — laging i-validate sa server, kahit may validation na sa HTML.
> 2. **Laging i-escape ang output** gamit ang `htmlspecialchars()` para iwas **XSS** (pag-inject ng script sa page mo).
"""),
dict(title="Sessions at cookies (login)", body="""
Ang HTTP ay "walang alaala" — bawat request ay hiwalay. Ang **session** ang paraan para maalala ang user.
```php
<?php
session_start();                       // dapat bago ang anumang output

$_SESSION["user_id"] = 5;              // i-save
$_SESSION["name"] = "Ana";

echo $_SESSION["name"] ?? "Guest";     // basahin sa ibang page (may session_start din)

unset($_SESSION["name"]);              // tanggalin ang isa
session_destroy();                     // logout: tanggalin lahat
```
**Pagprotekta ng page (auth guard):**
```php
<?php
// includes/auth.php — i-require sa bawat page na kailangang naka-login
session_start();
if (!isset($_SESSION["user_id"])) {
    header("Location: login.php");
    exit;
}
```
**Cookies** — maliit na data na naka-save sa browser:
```php
setcookie("theme", "dark", time() + 86400 * 30, "/");   // 30 araw
echo $_COOKIE["theme"] ?? "light";
```
> Huwag mag-imbak ng sensitibong data (password, role) sa cookie — kayang baguhin ng user. Gumamit ng session.
"""),
dict(title="Database gamit ang PDO (MySQL)", body="""
**includes/db.php**
```php
<?php
$dsn = "mysql:host=localhost;dbname=school;charset=utf8mb4";
try {
    $pdo = new PDO($dsn, "root", "", [                     // XAMPP default: root, walang password
        PDO::ATTR_ERRMODE            => PDO::ERRMODE_EXCEPTION,
        PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
    ]);
} catch (PDOException $e) {
    exit("Database connection failed.");
}
```
**CRUD gamit ang prepared statements:**
```php
<?php
require_once "includes/db.php";

// CREATE
$stmt = $pdo->prepare("INSERT INTO students (name, email, course) VALUES (?, ?, ?)");
$stmt->execute([$name, $email, $course]);
$newId = $pdo->lastInsertId();

// READ (marami)
$stmt = $pdo->prepare("SELECT id, name, course FROM students WHERE course = ? ORDER BY name");
$stmt->execute(["BSIT"]);
$rows = $stmt->fetchAll();

// READ (isa) gamit ang named parameter
$stmt = $pdo->prepare("SELECT * FROM students WHERE id = :id");
$stmt->execute(["id" => $id]);
$student = $stmt->fetch();          // false kapag wala

// UPDATE
$pdo->prepare("UPDATE students SET course = ? WHERE id = ?")->execute([$course, $id]);

// DELETE
$pdo->prepare("DELETE FROM students WHERE id = ?")->execute([$id]);
```
**Pagpapakita sa HTML:**
```php
<table>
    <tr><th>Name</th><th>Course</th><th></th></tr>
    <?php foreach ($rows as $r): ?>
    <tr>
        <td><?= htmlspecialchars($r["name"]) ?></td>
        <td><?= htmlspecialchars($r["course"]) ?></td>
        <td><a href="edit.php?id=<?= (int)$r["id"] ?>">Edit</a></td>
    </tr>
    <?php endforeach; ?>
</table>
```
> **Hindi kailanman** idikit ang `$_POST`/`$_GET` nang direkta sa SQL string (`"... WHERE id = $id"`). Laging `prepare` + `execute` — ito ang depensa laban sa SQL injection.
"""),
dict(title="Login system na ligtas", body="""
```php
<?php
// register.php — pag-save ng user
$hash = password_hash($_POST["password"], PASSWORD_DEFAULT);   // huwag kailanman i-save ang plain password
$stmt = $pdo->prepare("INSERT INTO users (username, password_hash) VALUES (?, ?)");
$stmt->execute([$_POST["username"], $hash]);
```
```php
<?php
// login.php
session_start();
require_once "includes/db.php";

$error = "";
if ($_SERVER["REQUEST_METHOD"] === "POST") {
    $stmt = $pdo->prepare("SELECT id, password_hash FROM users WHERE username = ?");
    $stmt->execute([$_POST["username"] ?? ""]);
    $user = $stmt->fetch();

    if ($user && password_verify($_POST["password"] ?? "", $user["password_hash"])) {
        session_regenerate_id(true);           // iwas session fixation
        $_SESSION["user_id"] = $user["id"];
        header("Location: dashboard.php");
        exit;
    }
    $error = "Mali ang username o password.";  // huwag sabihin kung alin ang mali
}
?>
<form method="post">
    <input name="username" required>
    <input name="password" type="password" required>
    <button>Login</button>
    <p><?= htmlspecialchars($error) ?></p>
</form>
```
```php
<?php
// logout.php
session_start();
session_destroy();
header("Location: login.php");
```
"""),
dict(title="File uploads", body="""
```html
<form action="upload.php" method="post" enctype="multipart/form-data">
    <input type="file" name="photo" accept="image/*" required>
    <button>Upload</button>
</form>
```
```php
<?php
$file = $_FILES["photo"] ?? null;
if (!$file || $file["error"] !== UPLOAD_ERR_OK) exit("Upload failed.");
if ($file["size"] > 2 * 1024 * 1024) exit("Max 2MB.");

$allowed = ["image/jpeg" => "jpg", "image/png" => "png"];
$mime = mime_content_type($file["tmp_name"]);      // tingnan ang totoong type, hindi ang filename
if (!isset($allowed[$mime])) exit("JPG/PNG lang.");

$newName = bin2hex(random_bytes(8)) . "." . $allowed[$mime];   // random na pangalan
move_uploaded_file($file["tmp_name"], __DIR__ . "/uploads/" . $newName);
echo "Saved as $newName";
```
"""),
]),

dict(tab="Hard", lessons=[
dict(title="OOP sa PHP", body="""
```php
<?php
declare(strict_types=1);

class BankAccount {
    private float $balance = 0;

    public function __construct(
        private string $owner,          // constructor property promotion (PHP 8)
        float $initial = 0
    ) {
        $this->balance = $initial;
    }

    public function deposit(float $amount): static {
        if ($amount <= 0) throw new InvalidArgumentException("Amount must be positive");
        $this->balance += $amount;
        return $this;                   // para ma-chain
    }

    public function getBalance(): float { return $this->balance; }
    public function getOwner(): string { return $this->owner; }
}

$acc = new BankAccount("Ana", 1000);
$acc->deposit(500)->deposit(250);       // -> para sa methods/properties
echo $acc->getBalance();
```
**Inheritance, abstract at interface:**
```php
<?php
interface Payable { public function pay(): float; }

abstract class Employee implements Payable {
    public function __construct(protected string $name) {}
    public function getName(): string { return $this->name; }
}

class FullTime extends Employee {
    public function __construct(string $name, private float $salary) {
        parent::__construct($name);
    }
    public function pay(): float { return $this->salary; }
}

class PartTime extends Employee {
    public function __construct(string $name, private float $hours, private float $rate) {
        parent::__construct($name);
    }
    public function pay(): float { return $this->hours * $this->rate; }
}

$staff = [new FullTime("Ana", 25000), new PartTime("Ben", 40, 150)];
$total = array_sum(array_map(fn(Payable $e) => $e->pay(), $staff));

foreach ($staff as $e) {
    printf("%-5s %-9s %10s\n", $e->getName(), get_class($e), number_format($e->pay(), 2));
}
echo "Total payroll: " . number_format($total, 2) . "\n";
```
`static` members: `self::$count`, `ClassName::method()`. Constants: `const MAX = 10;` → `self::MAX`.
"""),
dict(title="Error handling", body="""
```php
<?php
try {
    $result = divide(10, 0);
} catch (DivisionByZeroError $e) {
    echo "Bawal mag-divide sa zero.";
} catch (InvalidArgumentException | TypeError $e) {
    echo "Mali ang input: " . $e->getMessage();
} finally {
    // laging tatakbo
}

function divide(int $a, int $b): float {
    if ($b === 0) throw new DivisionByZeroError("zero");
    return $a / $b;
}

class InsufficientFundsException extends Exception {}
```
**Error display habang nagde-develop** (sa itaas ng file o sa `php.ini`):
```php
ini_set("display_errors", "1");
error_reporting(E_ALL);
```
> Sa **production** (totoong site), i-off ang `display_errors` at i-log na lang ang errors — ang detalye ng error ay puwedeng magbigay ng impormasyon sa attacker.
"""),
dict(title="Project structure at MVC idea", body="""
Habang lumalaki ang app, huwag ilagay ang lahat (HTML + SQL + logic) sa iisang file.
```text
myapp/
├── public/                 ← ito lang ang dapat ma-access ng browser
│   ├── index.php
│   ├── login.php
│   ├── css/  js/  uploads/
├── includes/               ← hindi direktang ina-access
│   ├── db.php
│   ├── auth.php
│   └── functions.php
├── templates/
│   ├── header.php
│   └── footer.php
└── src/                    ← classes (Models)
    ├── Student.php
    └── StudentRepository.php
```
**MVC (Model–View–Controller):**
| Bahagi | Trabaho | Halimbawa |
|---|---|---|
| **Model** | data at database | `StudentRepository::findAll()` |
| **View** | HTML lang, kaunting PHP para mag-echo | `templates/students.php` |
| **Controller** | tumatanggap ng request, tinatawag ang model, pinipili ang view | `public/students.php` |

```php
<?php
// src/StudentRepository.php
class StudentRepository {
    public function __construct(private PDO $pdo) {}
    public function findAll(): array {
        return $this->pdo->query("SELECT id, name, course FROM students ORDER BY name")->fetchAll();
    }
    public function find(int $id): ?array {
        $st = $this->pdo->prepare("SELECT * FROM students WHERE id = ?");
        $st->execute([$id]);
        return $st->fetch() ?: null;
    }
}
```
```php
<?php
// public/students.php (controller)
require __DIR__ . "/../includes/db.php";
require __DIR__ . "/../src/StudentRepository.php";
$students = (new StudentRepository($pdo))->findAll();
require __DIR__ . "/../templates/students.php";   // view na gumagamit ng $students
```
Ganito rin ang paraan ng frameworks tulad ng **Laravel** — mas madali mo silang matututunan kapag naiintindihan mo ito.
"""),
dict(title="JSON at simpleng API", body="""
```php
<?php
// api/students.php — nagbabalik ng JSON para sa JavaScript (fetch)
header("Content-Type: application/json");
require_once __DIR__ . "/../includes/db.php";

$method = $_SERVER["REQUEST_METHOD"];

if ($method === "GET") {
    $rows = $pdo->query("SELECT id, name, course FROM students")->fetchAll();
    echo json_encode($rows);
} elseif ($method === "POST") {
    $data = json_decode(file_get_contents("php://input"), true);   // basahin ang JSON body
    if (empty($data["name"])) {
        http_response_code(400);
        echo json_encode(["error" => "name is required"]);
        exit;
    }
    $pdo->prepare("INSERT INTO students (name, course) VALUES (?, ?)")
        ->execute([$data["name"], $data["course"] ?? "BSIT"]);
    http_response_code(201);
    echo json_encode(["id" => (int)$pdo->lastInsertId()]);
} else {
    http_response_code(405);
    echo json_encode(["error" => "Method not allowed"]);
}
```
Sa JavaScript:
```javascript
const res = await fetch("api/students.php");
const students = await res.json();
```
"""),
dict(title="Security checklist", body="""
| Banta | Depensa |
|---|---|
| **SQL injection** | laging PDO `prepare` + `execute` |
| **XSS** (script injection) | `htmlspecialchars()` sa bawat output ng user data |
| **CSRF** (pekeng form submission mula sa ibang site) | CSRF token sa bawat form (tingnan sa ibaba) |
| **Mahinang passwords** | `password_hash()` / `password_verify()` |
| **Session hijacking** | `session_regenerate_id(true)` pagka-login, HTTPS, `HttpOnly` cookies |
| **Mapanganib na uploads** | i-check ang MIME at size, random na filename, huwag payagan ang `.php` |
| **Info leak** | `display_errors` off sa production |
| **Broken access control** | i-check sa server ang login *at* ang role sa bawat page/action |

**CSRF token:**
```php
<?php
session_start();
$_SESSION["csrf"] ??= bin2hex(random_bytes(32));
?>
<form method="post">
    <input type="hidden" name="csrf" value="<?= $_SESSION["csrf"] ?>">
    ...
</form>
<?php
// pag-process:
if (!hash_equals($_SESSION["csrf"], $_POST["csrf"] ?? "")) {
    http_response_code(403);
    exit("Invalid request.");
}
```
"""),
dict(title="Susunod na hakbang: mga app na puwede mong gawin", body="""
1. **Guestbook** — form → MySQL → listahan ng messages (forms, PDO, `htmlspecialchars`).
2. **Student CRUD** — list, add, edit, delete na may search at pagination.
3. **Login + roles** — admin vs user; ang admin lang ang makakapag-delete.
4. **Inventory / POS** — products, sales, receipts, daily sales report.
5. **REST API + JavaScript frontend** — PHP JSON API at HTML/JS page na gumagamit ng `fetch`.

Pagkatapos nito: subukan ang **Composer** (package manager ng PHP) at isang framework tulad ng **Laravel**.
"""),
]),

dict(tab="Cheat Sheet", lessons=[
dict(title="PHP quick reference", cheat=True, body="""
| Syntax | Gamit |
|---|---|
| `<?php ... ?>` / `<?= $x ?>` | PHP block / echo shortcut |
| `$var = value;` | variable |
| `echo print_r() var_dump()` | output / debug |
| `.` / `.=` | string concat |
| `=== !==` | strict compare |
| `$a ?? "default"` | null coalescing |
| `if / elseif / else`, `match`, `switch` | conditions |
| `for while foreach ($arr as $k => $v)` | loops |
| `[1, 2]` / `["k" => "v"]` | indexed / associative array |
| `count in_array array_map array_filter usort` | array functions |
| `strlen str_replace explode implode substr trim` | string functions |
| `function f(int $a): int { }` | function |
| `fn($x) => $x * 2` | arrow function |
| `require_once "file.php"` | include file |
| `$_GET $_POST $_SESSION $_SERVER $_FILES` | superglobals |
| `htmlspecialchars($s)` | escape output (XSS) |
| `filter_var($e, FILTER_VALIDATE_EMAIL)` | validation |
| `session_start(); $_SESSION["k"]` | sessions |
| `header("Location: x.php"); exit;` | redirect |
| `new PDO($dsn, $user, $pass)` | DB connect |
| `$pdo->prepare($sql)->execute([$a])` | safe query |
| `fetch() fetchAll() lastInsertId()` | results |
| `password_hash() password_verify()` | passwords |
| `json_encode() json_decode($s, true)` | JSON |
| `class A extends B implements I` | OOP |
| `try { } catch (Exception $e) { }` | errors |
"""),
]),
]
