from common import logic_lesson
FILE, LANG, ICON, TITLE = "csharp", "csharp", "🟪", "C#"
TIER = "intermediate"
BLURB = "Modern at strongly-typed na language ng Microsoft. Gamit sa Windows apps, Unity games, web (ASP.NET) at enterprise."

def B(title, title_en, body, body_en, ex=None, cheat=False):
    d = dict(title=title, title_en=title_en, body=body, body_en=body_en)
    if ex: d["ex"] = ex
    if cheat: d["cheat"] = True
    return d

PANES = [
dict(tab="Start Here", kind="other", track=False, number=False, lessons=[
B("Setup: .NET SDK at pag-run", "Setup: the .NET SDK and running code", """
I-install ang **.NET SDK 8** (o mas bago) mula sa dotnet.microsoft.com. Editor: **Visual Studio Community** (Windows), **VS Code + C# Dev Kit**, o **JetBrains Rider**.

```bash
dotnet --version              # tingnan kung naka-install
dotnet new console -o HelloApp
cd HelloApp
dotnet run                    # compile + run
```

Ito ang laman ng `Program.cs` na ginawa ng `dotnet new console`:
```csharp
Console.WriteLine("Hello, World!");
```

Simula C# 9, puwede nang isulat ang code nang diretso sa `Program.cs` (**top-level statements**). Ganito ang itsura ng parehong program sa "lumang" paraan na makikita mo pa rin sa maraming tutorial at school:
```csharp
using System;

namespace HelloApp
{
    class Program
    {
        static void Main(string[] args)
        {
            Console.WriteLine("Hello, World!");
        }
    }
}
```

- Pareho ang resulta. Sa guide na ito, gagamitin natin ang maikling paraan.
- **Case-sensitive** ang C#: `Console` ≠ `console`.
- Bawat statement ay nagtatapos sa `;` at ang mga block ay nasa `{ }`.
- Ang `dotnet new console` ay kailangan ng internet sa unang beses (para sa templates). Pagkatapos noon, gumagana na offline ang `dotnet run`.
""", """
Install the **.NET SDK 8** (or newer) from dotnet.microsoft.com. Editor: **Visual Studio Community** (Windows), **VS Code + C# Dev Kit**, or **JetBrains Rider**.

```bash
dotnet --version              # check that it's installed
dotnet new console -o HelloApp
cd HelloApp
dotnet run                    # compile + run
```

This is the `Program.cs` that `dotnet new console` creates:
```csharp
Console.WriteLine("Hello, World!");
```

Since C# 9, you can write code directly in `Program.cs` (**top-level statements**). Here's the same program written the "old" way, which you'll still see in many tutorials and schools:
```csharp
using System;

namespace HelloApp
{
    class Program
    {
        static void Main(string[] args)
        {
            Console.WriteLine("Hello, World!");
        }
    }
}
```

- The result is the same. This guide uses the short form.
- C# is **case-sensitive**: `Console` ≠ `console`.
- Every statement ends with `;` and blocks go inside `{ }`.
- `dotnet new console` needs internet the first time (for the templates). After that, `dotnet run` works offline.
"""),
logic_lesson("C#", """int[] nums = { 4, 9, 2, 7 };
int max = nums[0];
foreach (int n in nums)
{
    if (n > max) max = n;
}
Console.WriteLine(max);   // 9"""),
]),

dict(tab="Easy", kind="easy", lessons=[
B("Variables, types at Console", "Variables, types and the Console", """
```csharp
string name = "Juan";
int age = 19;
double gpa = 1.75;
decimal price = 49.99m;        // m = decimal (para sa pera)
bool enrolled = true;
char grade = 'A';
var course = "BSIT";           // var: ang compiler ang hihula ng type (string)

Console.WriteLine("Name: " + name);
Console.WriteLine($"{name} is {age} years old, GPA {gpa}");   // string interpolation
Console.WriteLine($"Price: ₱{price:N2}  |  Course: {course}");
Console.WriteLine($"Next year: {age + 1}");

const double PI = 3.14159;     // const: hindi na mababago
Console.WriteLine($"PI = {PI:F2}");
Console.WriteLine(int.MaxValue);
```

| Type | Halimbawa | Gamit |
|---|---|---|
| `int` | `42` | buong numero (±2.1 bilyon) |
| `long` | `5_000_000_000L` | malaking buong numero |
| `double` | `3.14` | decimal (mabilis, may maliit na rounding) |
| `decimal` | `19.99m` | pera (eksakto) |
| `bool` | `true` / `false` | oo o hindi |
| `char` | `'A'` | isang character (single quotes) |
| `string` | `"Hi"` | text (double quotes) |

- `Console.WriteLine` = may newline sa dulo; `Console.Write` = wala.
- Ang `$"..."` ay pinakamadaling paraan ng pag-format. Sa loob ng `{ }`, puwede ang expression at format: `{price:N2}` (2 decimal, may comma), `{gpa:F1}` (1 decimal), `{n:N0}` (may comma). Ang `{price:C}` ay currency ayon sa region ng computer.
- Strongly typed ang C#: ang `int age = "19";` ay **compile error**.
""", """
```csharp
string name = "Juan";
int age = 19;
double gpa = 1.75;
decimal price = 49.99m;        // m = decimal (for money)
bool enrolled = true;
char grade = 'A';
var course = "BSIT";           // var: the compiler infers the type (string)

Console.WriteLine("Name: " + name);
Console.WriteLine($"{name} is {age} years old, GPA {gpa}");   // string interpolation
Console.WriteLine($"Price: ₱{price:N2}  |  Course: {course}");
Console.WriteLine($"Next year: {age + 1}");

const double PI = 3.14159;     // const: can't be changed
Console.WriteLine($"PI = {PI:F2}");
Console.WriteLine(int.MaxValue);
```

| Type | Example | Use |
|---|---|---|
| `int` | `42` | whole numbers (±2.1 billion) |
| `long` | `5_000_000_000L` | big whole numbers |
| `double` | `3.14` | decimals (fast, tiny rounding errors) |
| `decimal` | `19.99m` | money (exact) |
| `bool` | `true` / `false` | yes or no |
| `char` | `'A'` | one character (single quotes) |
| `string` | `"Hi"` | text (double quotes) |

- `Console.WriteLine` adds a newline at the end; `Console.Write` doesn't.
- `$"..."` is the easiest way to format. Inside `{ }` you can put expressions and formats: `{price:N2}` (2 decimals, with commas), `{gpa:F1}` (1 decimal), `{n:N0}` (with commas). `{price:C}` formats currency based on the computer's region.
- C# is strongly typed: `int age = "19";` is a **compile error**.
"""),
B("Input at type conversion", "Input and type conversion", """
Ang `Console.ReadLine()` ay laging nagbabalik ng **string**. Kailangan mo itong i-convert kung number ang kailangan.

```csharp
Console.Write("Pangalan: ");
string name = Console.ReadLine();

Console.Write("Edad: ");
string text = Console.ReadLine();

if (int.TryParse(text, out int age))
{
    Console.WriteLine($"Hi {name}! Next year {age + 1} ka na.");
}
else
{
    Console.WriteLine("Hindi number iyan.");
}
```

| Paraan | Kapag mali ang input |
|---|---|
| `int.Parse("12")` | nagtha-throw ng `FormatException` (crash kung hindi hinuli) |
| `int.TryParse(s, out int n)` | nagbabalik ng `false`, walang crash ✅ |
| `Convert.ToInt32(s)` | parang `Parse`, pero `null` → 0 |
| `double.TryParse`, `decimal.TryParse` | pareho, para sa decimal |

```csharp
int a = 7, b = 2;
Console.WriteLine(a / b);          // 3   (int / int = int)
Console.WriteLine((double)a / b);  // 3.5 (cast muna)
Console.WriteLine(a % b);          // 1   (remainder)
Console.WriteLine(10.ToString() + "5");   // "105"
```
- Laging `TryParse` para sa input ng user — hindi mo alam kung ano ang ita-type nila.
- Ang `(double)a` ay **cast**: sinasabi sa compiler na gawing double ang value.
""", """
`Console.ReadLine()` always returns a **string**. You have to convert it when you need a number.

```csharp
Console.Write("Name: ");
string name = Console.ReadLine();

Console.Write("Age: ");
string text = Console.ReadLine();

if (int.TryParse(text, out int age))
{
    Console.WriteLine($"Hi {name}! Next year you'll be {age + 1}.");
}
else
{
    Console.WriteLine("That's not a number.");
}
```

| Method | When the input is wrong |
|---|---|
| `int.Parse("12")` | throws a `FormatException` (crashes if not caught) |
| `int.TryParse(s, out int n)` | returns `false`, no crash ✅ |
| `Convert.ToInt32(s)` | like `Parse`, but `null` → 0 |
| `double.TryParse`, `decimal.TryParse` | the same, for decimals |

```csharp
int a = 7, b = 2;
Console.WriteLine(a / b);          // 3   (int / int = int)
Console.WriteLine((double)a / b);  // 3.5 (cast first)
Console.WriteLine(a % b);          // 1   (remainder)
Console.WriteLine(10.ToString() + "5");   // "105"
```
- Always use `TryParse` for user input — you never know what they'll type.
- `(double)a` is a **cast**: it tells the compiler to treat the value as a double.
"""),
B("Conditions at switch", "Conditions and switch", """
```csharp
int grade = 86;

if (grade >= 90)
    Console.WriteLine("Excellent");
else if (grade >= 75)
    Console.WriteLine("Passed");
else
    Console.WriteLine("Failed");

bool hasId = true;
int age = 17;
if (age >= 18 && hasId) Console.WriteLine("Can enter");
if (age < 18 || !hasId) Console.WriteLine("Not allowed");

string result = grade >= 75 ? "PASS" : "FAIL";   // ternary
Console.WriteLine(result);

// switch expression (C# 8+): maikli at nagbabalik ng value
string remark = grade switch
{
    >= 90 => "A",
    >= 80 => "B",
    >= 75 => "C",
    _     => "F"            // _ = lahat ng iba (default)
};
Console.WriteLine(remark);

// klasikong switch statement
string day = "Sat";
switch (day)
{
    case "Sat":
    case "Sun":
        Console.WriteLine("Weekend");
        break;
    default:
        Console.WriteLine("Weekday");
        break;
}
```
- `==` para mag-compare, `=` para mag-assign. Sa C#, ang `if (x = 5)` ay compile error — buti na lang.
- Ang `&&` at `||` ay **short-circuit**: kapag alam na ang sagot, hindi na tinitingnan ang kanan.
- Sa klasikong `switch`, kailangan ng `break` (o `return`) sa dulo ng bawat `case`.
""", """
```csharp
int grade = 86;

if (grade >= 90)
    Console.WriteLine("Excellent");
else if (grade >= 75)
    Console.WriteLine("Passed");
else
    Console.WriteLine("Failed");

bool hasId = true;
int age = 17;
if (age >= 18 && hasId) Console.WriteLine("Can enter");
if (age < 18 || !hasId) Console.WriteLine("Not allowed");

string result = grade >= 75 ? "PASS" : "FAIL";   // ternary
Console.WriteLine(result);

// switch expression (C# 8+): short and returns a value
string remark = grade switch
{
    >= 90 => "A",
    >= 80 => "B",
    >= 75 => "C",
    _     => "F"            // _ = everything else (default)
};
Console.WriteLine(remark);

// classic switch statement
string day = "Sat";
switch (day)
{
    case "Sat":
    case "Sun":
        Console.WriteLine("Weekend");
        break;
    default:
        Console.WriteLine("Weekday");
        break;
}
```
- `==` compares, `=` assigns. In C#, `if (x = 5)` is a compile error — luckily.
- `&&` and `||` **short-circuit**: once the answer is known, the right side isn't checked.
- In a classic `switch`, every `case` needs a `break` (or `return`) at the end.
"""),
B("Loops", "Loops", """
```csharp
// for: kapag alam mo kung ilang beses
for (int i = 1; i <= 5; i++)
    Console.Write(i + " ");
Console.WriteLine();

// while: habang totoo ang kondisyon
int n = 10;
while (n > 0)
{
    Console.Write(n + " ");
    n -= 3;
}
Console.WriteLine();

// do-while: tumatakbo kahit isang beses
int tries = 0;
do { tries++; } while (tries < 3);
Console.WriteLine($"tries = {tries}");

// foreach: bawat item sa collection
string[] fruits = { "apple", "banana", "mango" };
foreach (string f in fruits)
    Console.WriteLine(f.ToUpper());

// break at continue
for (int i = 1; i <= 10; i++)
{
    if (i % 2 == 0) continue;   // laktawan ang even
    if (i > 7) break;           // tumigil na
    Console.Write(i + " ");
}
Console.WriteLine();

// accumulator
int total = 0;
for (int i = 1; i <= 100; i++) total += i;
Console.WriteLine($"1 + 2 + ... + 100 = {total}");
```
- Hindi puwedeng baguhin ang collection habang nasa `foreach` (magtha-throw). Gumamit ng `for` o gumawa ng bagong list.
- Infinite loop? Siguraduhing nagbabago ang variable na nasa kondisyon. Pindutin ang `Ctrl+C` para itigil.
""", """
```csharp
// for: when you know how many times
for (int i = 1; i <= 5; i++)
    Console.Write(i + " ");
Console.WriteLine();

// while: as long as the condition is true
int n = 10;
while (n > 0)
{
    Console.Write(n + " ");
    n -= 3;
}
Console.WriteLine();

// do-while: runs at least once
int tries = 0;
do { tries++; } while (tries < 3);
Console.WriteLine($"tries = {tries}");

// foreach: every item in a collection
string[] fruits = { "apple", "banana", "mango" };
foreach (string f in fruits)
    Console.WriteLine(f.ToUpper());

// break and continue
for (int i = 1; i <= 10; i++)
{
    if (i % 2 == 0) continue;   // skip the even ones
    if (i > 7) break;           // stop here
    Console.Write(i + " ");
}
Console.WriteLine();

// accumulator
int total = 0;
for (int i = 1; i <= 100; i++) total += i;
Console.WriteLine($"1 + 2 + ... + 100 = {total}");
```
- You can't change a collection while looping over it with `foreach` (it throws). Use `for` or build a new list.
- Infinite loop? Make sure the variable in the condition changes. Press `Ctrl+C` to stop it.
""", ex=[dict(t="Multiplication table", t_en="Multiplication table",
 q="I-print ang multiplication table ng 1 hanggang 5, naka-align ang mga column.",
 q_en="Print the multiplication table for 1 to 5, with aligned columns.",
 hint="Dalawang loop: ang labas para sa row, ang loob para sa column. Gamitin ang `{x,4}` para sa lapad na 4.",
 hint_en="Two loops: the outer one for rows, the inner one for columns. Use `{x,4}` for a width of 4.",
 sol="""```csharp
for (int r = 1; r <= 5; r++)
{
    for (int c = 1; c <= 5; c++)
        Console.Write($"{r * c,4}");
    Console.WriteLine();
}
```""")]),
B("Arrays at List", "Arrays and List", """
```csharp
// Array: fixed ang laki
int[] scores = { 90, 75, 88, 62 };
Console.WriteLine(scores[0]);          // 90 (index 0 ang simula)
Console.WriteLine(scores.Length);      // 4
scores[3] = 70;
Array.Sort(scores);
Console.WriteLine(string.Join(", ", scores));

string[] names = new string[3];        // [null, null, null]
names[0] = "Ana";

// List<T>: lumalaki at lumiliit
var todo = new List<string> { "Review", "Code" };
todo.Add("Sleep");
todo.Insert(0, "Eat");
todo.Remove("Code");
Console.WriteLine($"{todo.Count} items: {string.Join(" | ", todo)}");
Console.WriteLine(todo.Contains("Sleep"));
Console.WriteLine(todo.IndexOf("Sleep"));

// 2D array
int[,] grid = { { 1, 2, 3 }, { 4, 5, 6 } };
Console.WriteLine(grid[1, 2]);         // 6
Console.WriteLine($"{grid.GetLength(0)} rows x {grid.GetLength(1)} cols");
```
- **Array** kapag hindi magbabago ang dami; **`List<T>`** sa halos lahat ng iba.
- Ang `List<int>` ay list ng `int` lang — ang `<T>` ay ang uri ng laman (generics).
- `scores[4]` sa array na may 4 na item → `IndexOutOfRangeException`. Ang huling index ay `Length - 1` (o `scores[^1]`).
""", """
```csharp
// Array: fixed size
int[] scores = { 90, 75, 88, 62 };
Console.WriteLine(scores[0]);          // 90 (indexes start at 0)
Console.WriteLine(scores.Length);      // 4
scores[3] = 70;
Array.Sort(scores);
Console.WriteLine(string.Join(", ", scores));

string[] names = new string[3];        // [null, null, null]
names[0] = "Ana";

// List<T>: grows and shrinks
var todo = new List<string> { "Review", "Code" };
todo.Add("Sleep");
todo.Insert(0, "Eat");
todo.Remove("Code");
Console.WriteLine($"{todo.Count} items: {string.Join(" | ", todo)}");
Console.WriteLine(todo.Contains("Sleep"));
Console.WriteLine(todo.IndexOf("Sleep"));

// 2D array
int[,] grid = { { 1, 2, 3 }, { 4, 5, 6 } };
Console.WriteLine(grid[1, 2]);         // 6
Console.WriteLine($"{grid.GetLength(0)} rows x {grid.GetLength(1)} cols");
```
- Use an **array** when the count won't change; use **`List<T>`** for almost everything else.
- `List<int>` is a list of `int` only — `<T>` is the type of the contents (generics).
- `scores[4]` on a 4-item array → `IndexOutOfRangeException`. The last index is `Length - 1` (or `scores[^1]`).
"""),
B("Methods", "Methods", """
Ang **method** ay pinangalanang grupo ng code na puwedeng tawagin ulit.

```csharp
Console.WriteLine(Add(3, 4));
Console.WriteLine(Average(new[] { 90.0, 85, 77 }));
Greet("Ana");
Greet("Ben", "Magandang umaga");
Console.WriteLine(Square(9));

Swap(out int x, out int y);
Console.WriteLine($"{x} {y}");

int count = 5;
Increment(ref count);
Console.WriteLine(count);

int Add(int a, int b)
{
    return a + b;
}

double Average(double[] values)
{
    double sum = 0;
    foreach (double v in values) sum += v;
    return values.Length == 0 ? 0 : sum / values.Length;
}

void Greet(string name, string greeting = "Hello")   // default parameter
{
    Console.WriteLine($"{greeting}, {name}!");
}

int Square(int n) => n * n;                           // expression-bodied

void Swap(out int a, out int b) { a = 1; b = 2; }     // out: nagbabalik ng dagdag na value
void Increment(ref int n) { n++; }                    // ref: binabago ang original
```

- `void` = walang ibinabalik. Kung may type (`int`, `double`), kailangan ng `return`.
- **Parameter** ang nasa definition (`int a`); **argument** ang value na ipinapasa (`3`).
- Default ay **by value**: kopya ang natatanggap ng method. Gamitin ang `ref`/`out` kung kailangang baguhin ang original.
- Sa isang class, isinusulat ang method sa loob nito, kadalasang may `static` o access modifier (`public`, `private`).
""", """
A **method** is a named group of code you can call again.

```csharp
Console.WriteLine(Add(3, 4));
Console.WriteLine(Average(new[] { 90.0, 85, 77 }));
Greet("Ana");
Greet("Ben", "Good morning");
Console.WriteLine(Square(9));

Swap(out int x, out int y);
Console.WriteLine($"{x} {y}");

int count = 5;
Increment(ref count);
Console.WriteLine(count);

int Add(int a, int b)
{
    return a + b;
}

double Average(double[] values)
{
    double sum = 0;
    foreach (double v in values) sum += v;
    return values.Length == 0 ? 0 : sum / values.Length;
}

void Greet(string name, string greeting = "Hello")   // default parameter
{
    Console.WriteLine($"{greeting}, {name}!");
}

int Square(int n) => n * n;                           // expression-bodied

void Swap(out int a, out int b) { a = 1; b = 2; }     // out: returns extra values
void Increment(ref int n) { n++; }                    // ref: changes the original
```

- `void` = returns nothing. If there's a type (`int`, `double`), you need a `return`.
- A **parameter** is in the definition (`int a`); an **argument** is the value you pass (`3`).
- The default is **by value**: the method gets a copy. Use `ref`/`out` when you need to change the original.
- In a class, methods are written inside it, usually with `static` or an access modifier (`public`, `private`).
"""),
]),

dict(tab="Intermediate", kind="intermediate", lessons=[
B("Classes, objects at properties", "Classes, objects and properties", """
```csharp
var a = new Student("Ana", "BSIT");
a.AddGrade(92); a.AddGrade(88);
var b = new Student("Ben", "BSCS") { Year = 2 };     // object initializer
b.AddGrade(70);

Console.WriteLine(a);
Console.WriteLine(b);
Console.WriteLine($"Total students: {Student.Count}");

class Student
{
    public static int Count = 0;                  // pag-aari ng class, hindi ng object

    private readonly List<int> grades = new();    // private: sa loob lang ng class

    public string Name { get; }                   // read-only property
    public string Course { get; set; }
    public int Year { get; set; } = 1;            // may default

    public double Average => grades.Count == 0 ? 0 : grades.Average();   // computed property

    public Student(string name, string course)    // constructor
    {
        Name = name;
        Course = course;
        Count++;
    }

    public void AddGrade(int g)
    {
        if (g < 0 || g > 100) throw new ArgumentOutOfRangeException(nameof(g));
        grades.Add(g);
    }

    public override string ToString() => $"{Name} ({Course} {Year}) avg {Average:F1}";
}
```

- Ang **class** ay blueprint; ang **object** ay ginawa mula rito gamit ang `new`.
- **Property** (`{ get; set; }`) ang paraan sa C# para ilabas ang data. Ang **field** (`grades`) ay kadalasang `private`.
- `ToString()` ang tinatawag kapag ini-print mo ang object.
- Sa top-level program, ang mga class ay isinusulat **sa ilalim** ng mga statement (o sa sariling `.cs` file).
""", """
```csharp
var a = new Student("Ana", "BSIT");
a.AddGrade(92); a.AddGrade(88);
var b = new Student("Ben", "BSCS") { Year = 2 };     // object initializer
b.AddGrade(70);

Console.WriteLine(a);
Console.WriteLine(b);
Console.WriteLine($"Total students: {Student.Count}");

class Student
{
    public static int Count = 0;                  // belongs to the class, not each object

    private readonly List<int> grades = new();    // private: only inside the class

    public string Name { get; }                   // read-only property
    public string Course { get; set; }
    public int Year { get; set; } = 1;            // with a default

    public double Average => grades.Count == 0 ? 0 : grades.Average();   // computed property

    public Student(string name, string course)    // constructor
    {
        Name = name;
        Course = course;
        Count++;
    }

    public void AddGrade(int g)
    {
        if (g < 0 || g > 100) throw new ArgumentOutOfRangeException(nameof(g));
        grades.Add(g);
    }

    public override string ToString() => $"{Name} ({Course} {Year}) avg {Average:F1}";
}
```

- A **class** is a blueprint; an **object** is made from it with `new`.
- A **property** (`{ get; set; }`) is how C# exposes data. A **field** (`grades`) is usually `private`.
- `ToString()` is what gets called when you print the object.
- In a top-level program, classes go **below** the statements (or in their own `.cs` file).
"""),
B("Strings nang mas malalim", "Strings in depth", """
```csharp
string s = "  Hello, World  ";
Console.WriteLine(s.Trim());
Console.WriteLine(s.ToUpper().Trim());
Console.WriteLine(s.Contains("World"));
Console.WriteLine("report.pdf".EndsWith(".pdf"));
Console.WriteLine("banana".IndexOf('n'));
Console.WriteLine("banana".Replace("a", "o"));
Console.WriteLine("JavaScript".Substring(4));       // Script
Console.WriteLine("JavaScript"[..4]);               // Java (range)

string csv = "Ana,BSIT,1.5";
string[] parts = csv.Split(',');
Console.WriteLine($"{parts[0]} / {parts[1]}");
Console.WriteLine(string.Join(" - ", parts));

Console.WriteLine("abc".Equals("ABC", StringComparison.OrdinalIgnoreCase));
Console.WriteLine(string.IsNullOrWhiteSpace("   "));
Console.WriteLine("7".PadLeft(3, '0'));             // 007

string path = @"C:\\Users\\Juan\\notes.txt";            // verbatim: walang escape
string multi = \"\"\"
    Line 1
    Line 2
    \"\"\";                                           // raw string (C# 11)
Console.WriteLine(path);
Console.WriteLine(multi);
```

### StringBuilder: kapag maraming pagdugtong
```csharp
using System.Text;

var sb = new StringBuilder();
for (int i = 1; i <= 5; i++)
    sb.Append(i).Append(i < 5 ? "," : "");
Console.WriteLine(sb.ToString());
```
- **Immutable** ang `string`: bawat `+` ay gumagawa ng bagong string. Sa loop na may libo-libong dugtong, gamitin ang `StringBuilder`.
- Para sa pagkumpara na hindi case-sensitive, gamitin ang `StringComparison.OrdinalIgnoreCase`, hindi `ToLower()` sa magkabila.
""", """
```csharp
string s = "  Hello, World  ";
Console.WriteLine(s.Trim());
Console.WriteLine(s.ToUpper().Trim());
Console.WriteLine(s.Contains("World"));
Console.WriteLine("report.pdf".EndsWith(".pdf"));
Console.WriteLine("banana".IndexOf('n'));
Console.WriteLine("banana".Replace("a", "o"));
Console.WriteLine("JavaScript".Substring(4));       // Script
Console.WriteLine("JavaScript"[..4]);               // Java (range)

string csv = "Ana,BSIT,1.5";
string[] parts = csv.Split(',');
Console.WriteLine($"{parts[0]} / {parts[1]}");
Console.WriteLine(string.Join(" - ", parts));

Console.WriteLine("abc".Equals("ABC", StringComparison.OrdinalIgnoreCase));
Console.WriteLine(string.IsNullOrWhiteSpace("   "));
Console.WriteLine("7".PadLeft(3, '0'));             // 007

string path = @"C:\\Users\\Juan\\notes.txt";            // verbatim: no escapes
string multi = \"\"\"
    Line 1
    Line 2
    \"\"\";                                           // raw string (C# 11)
Console.WriteLine(path);
Console.WriteLine(multi);
```

### StringBuilder: for many concatenations
```csharp
using System.Text;

var sb = new StringBuilder();
for (int i = 1; i <= 5; i++)
    sb.Append(i).Append(i < 5 ? "," : "");
Console.WriteLine(sb.ToString());
```
- `string` is **immutable**: every `+` creates a new string. In a loop with thousands of concatenations, use `StringBuilder`.
- For case-insensitive comparisons, use `StringComparison.OrdinalIgnoreCase` rather than `ToLower()` on both sides.
"""),
B("Collections: List, Dictionary, HashSet, Queue", "Collections: List, Dictionary, HashSet, Queue", """
```csharp
// Dictionary<TKey, TValue>: key -> value
var stock = new Dictionary<string, int>
{
    ["pen"] = 12,
    ["notebook"] = 5
};
stock["eraser"] = 8;                 // magdagdag o palitan
stock["pen"] -= 2;

foreach (var (item, qty) in stock)
    Console.WriteLine($"{item,-10}{qty,3}");

if (stock.TryGetValue("ruler", out int r)) Console.WriteLine(r);
else Console.WriteLine("ruler: wala");

Console.WriteLine(stock.ContainsKey("pen"));
stock.Remove("eraser");
Console.WriteLine(stock.Count);

// HashSet<T>: walang duplicate, mabilis na Contains
var tags = new HashSet<string> { "csharp", "dotnet", "csharp" };
tags.Add("unity");
Console.WriteLine($"{tags.Count}: {string.Join(", ", tags)}");

// Queue (FIFO) at Stack (LIFO)
var line = new Queue<string>(new[] { "Ana", "Ben" });
line.Enqueue("Cy");
Console.WriteLine(line.Dequeue());   // Ana — unang pumasok, unang lalabas

var undo = new Stack<string>();
undo.Push("type A"); undo.Push("type B");
Console.WriteLine(undo.Pop());       // type B — huling pumasok, unang lalabas
```

| Kailangan mo | Gamitin |
|---|---|
| Listahan na may pagkakasunod | `List<T>` |
| Hanapin gamit ang key | `Dictionary<K,V>` |
| Unique na values | `HashSet<T>` |
| Pila (first-in, first-out) | `Queue<T>` |
| Undo / balik (last-in, first-out) | `Stack<T>` |

- Ang `stock["ruler"]` kapag walang `"ruler"` ay nagtha-throw ng `KeyNotFoundException`. Gamitin ang `TryGetValue` o `GetValueOrDefault`.
""", """
```csharp
// Dictionary<TKey, TValue>: key -> value
var stock = new Dictionary<string, int>
{
    ["pen"] = 12,
    ["notebook"] = 5
};
stock["eraser"] = 8;                 // add or replace
stock["pen"] -= 2;

foreach (var (item, qty) in stock)
    Console.WriteLine($"{item,-10}{qty,3}");

if (stock.TryGetValue("ruler", out int r)) Console.WriteLine(r);
else Console.WriteLine("ruler: none");

Console.WriteLine(stock.ContainsKey("pen"));
stock.Remove("eraser");
Console.WriteLine(stock.Count);

// HashSet<T>: no duplicates, fast Contains
var tags = new HashSet<string> { "csharp", "dotnet", "csharp" };
tags.Add("unity");
Console.WriteLine($"{tags.Count}: {string.Join(", ", tags)}");

// Queue (FIFO) and Stack (LIFO)
var line = new Queue<string>(new[] { "Ana", "Ben" });
line.Enqueue("Cy");
Console.WriteLine(line.Dequeue());   // Ana — first in, first out

var undo = new Stack<string>();
undo.Push("type A"); undo.Push("type B");
Console.WriteLine(undo.Pop());       // type B — last in, first out
```

| You need | Use |
|---|---|
| An ordered list | `List<T>` |
| Look up by key | `Dictionary<K,V>` |
| Unique values | `HashSet<T>` |
| A line (first-in, first-out) | `Queue<T>` |
| Undo / go back (last-in, first-out) | `Stack<T>` |

- `stock["ruler"]` when there's no `"ruler"` throws a `KeyNotFoundException`. Use `TryGetValue` or `GetValueOrDefault`.
""", ex=[dict(t="Bilangin ang mga salita", t_en="Count words",
 q="Bilangin kung ilang beses lumabas ang bawat salita (hindi case-sensitive) at i-print mula sa pinakamarami.",
 q_en="Count how many times each word appears (case-insensitive) and print them from most to least.",
 hint="`Dictionary<string,int>`; para sa bawat salita, `counts[w] = counts.GetValueOrDefault(w) + 1`. Para i-sort, `OrderByDescending`.",
 hint_en="`Dictionary<string,int>`; for each word, `counts[w] = counts.GetValueOrDefault(w) + 1`. To sort, `OrderByDescending`.",
 sol="""```csharp
string text = "The cat and the dog and THE bird";
var counts = new Dictionary<string, int>();
foreach (string w in text.ToLower().Split(' '))
    counts[w] = counts.GetValueOrDefault(w) + 1;

foreach (var (word, n) in counts.OrderByDescending(p => p.Value))
    Console.WriteLine($"{word,-6}{n}");
```""")]),
B("Exceptions", "Exceptions", """
```csharp
int[] data = { 10, 0, 5 };

foreach (string input in new[] { "2", "abc", "1", "9" })
{
    try
    {
        int i = int.Parse(input);
        int result = 100 / data[i];
        Console.WriteLine($"100 / data[{i}] = {result}");
    }
    catch (FormatException)
    {
        Console.WriteLine($"'{input}' is not a number");
    }
    catch (DivideByZeroException)
    {
        Console.WriteLine("Cannot divide by zero");
    }
    catch (IndexOutOfRangeException ex)
    {
        Console.WriteLine($"Bad index: {ex.Message}");
    }
    finally
    {
        Console.WriteLine("  (checked " + input + ")");
    }
}

// Sariling exception
try
{
    Withdraw(500, 1000);
}
catch (InvalidOperationException ex)
{
    Console.WriteLine("Error: " + ex.Message);
}

void Withdraw(decimal balance, decimal amount)
{
    if (amount > balance)
        throw new InvalidOperationException($"Insufficient balance ({balance:N2})");
}
```
- Ang **`finally`** ay laging tumatakbo — pang-cleanup (pagsara ng file, connection).
- Hulihin ang **specific** na exception muna, ang general (`Exception`) sa huli — o huwag na.
- Huwag gamitin ang exceptions para sa normal na daloy. Halimbawa, `TryParse` ang gamitin sa input, hindi `try/catch` sa `Parse`.
- `throw;` (walang laman) sa loob ng `catch` = ipasa ulit nang hindi nasisira ang stack trace.
""", """
```csharp
int[] data = { 10, 0, 5 };

foreach (string input in new[] { "2", "abc", "1", "9" })
{
    try
    {
        int i = int.Parse(input);
        int result = 100 / data[i];
        Console.WriteLine($"100 / data[{i}] = {result}");
    }
    catch (FormatException)
    {
        Console.WriteLine($"'{input}' is not a number");
    }
    catch (DivideByZeroException)
    {
        Console.WriteLine("Cannot divide by zero");
    }
    catch (IndexOutOfRangeException ex)
    {
        Console.WriteLine($"Bad index: {ex.Message}");
    }
    finally
    {
        Console.WriteLine("  (checked " + input + ")");
    }
}

// Your own exception
try
{
    Withdraw(500, 1000);
}
catch (InvalidOperationException ex)
{
    Console.WriteLine("Error: " + ex.Message);
}

void Withdraw(decimal balance, decimal amount)
{
    if (amount > balance)
        throw new InvalidOperationException($"Insufficient balance ({balance:N2})");
}
```
- **`finally`** always runs — use it for cleanup (closing a file or connection).
- Catch **specific** exceptions first and the general one (`Exception`) last — or not at all.
- Don't use exceptions for normal flow. For example, use `TryParse` on input, not `try/catch` around `Parse`.
- `throw;` (on its own) inside a `catch` rethrows without losing the stack trace.
"""),
B("Files: text, CSV at JSON", "Files: text, CSV and JSON", """
```csharp
using System.Text.Json;

// Text
File.WriteAllText("notes.txt", "First line\\n");
File.AppendAllText("notes.txt", "Second line\\n");
Console.Write(File.ReadAllText("notes.txt"));

foreach (string line in File.ReadLines("notes.txt"))
    Console.WriteLine("> " + line);

Console.WriteLine(File.Exists("missing.txt"));

// CSV (simple)
var lines = File.ReadAllLines("grades.csv");
foreach (string row in lines.Skip(1))            // laktawan ang header
{
    var cols = row.Split(',');
    Console.WriteLine($"{cols[0],-6} {cols[1],-5} {cols[2]}");
}

// JSON
var todos = new List<Todo> { new("Review notes", false), new("Submit project", true) };
string json = JsonSerializer.Serialize(todos, new JsonSerializerOptions { WriteIndented = true });
File.WriteAllText("todos.json", json);

var loaded = JsonSerializer.Deserialize<List<Todo>>(File.ReadAllText("todos.json"));
Console.WriteLine($"{loaded.Count} todos; done: {loaded.Count(t => t.Done)}");

record Todo(string Task, bool Done);
```

- `File.ReadAllText` / `ReadAllLines` — para sa maliit na file. `File.ReadLines` — linya-linya, para sa malaking file.
- Para sa mas kontrolado, gamitin ang `using var writer = new StreamWriter("out.txt");` — kusang nagsasara sa dulo ng block.
- Relative path ay relative sa **folder kung saan pinatakbo** ang program (sa `dotnet run`, ang folder ng project).
- Para sa totoong CSV (may comma sa loob ng quotes), gumamit ng library gaya ng CsvHelper.
""", """
```csharp
using System.Text.Json;

// Text
File.WriteAllText("notes.txt", "First line\\n");
File.AppendAllText("notes.txt", "Second line\\n");
Console.Write(File.ReadAllText("notes.txt"));

foreach (string line in File.ReadLines("notes.txt"))
    Console.WriteLine("> " + line);

Console.WriteLine(File.Exists("missing.txt"));

// CSV (simple)
var lines = File.ReadAllLines("grades.csv");
foreach (string row in lines.Skip(1))            // skip the header
{
    var cols = row.Split(',');
    Console.WriteLine($"{cols[0],-6} {cols[1],-5} {cols[2]}");
}

// JSON
var todos = new List<Todo> { new("Review notes", false), new("Submit project", true) };
string json = JsonSerializer.Serialize(todos, new JsonSerializerOptions { WriteIndented = true });
File.WriteAllText("todos.json", json);

var loaded = JsonSerializer.Deserialize<List<Todo>>(File.ReadAllText("todos.json"));
Console.WriteLine($"{loaded.Count} todos; done: {loaded.Count(t => t.Done)}");

record Todo(string Task, bool Done);
```

- `File.ReadAllText` / `ReadAllLines` — for small files. `File.ReadLines` — line by line, for big files.
- For more control, use `using var writer = new StreamWriter("out.txt");` — it closes automatically at the end of the block.
- A relative path is relative to the **folder the program runs from** (with `dotnet run`, the project folder).
- For real CSV (commas inside quotes), use a library such as CsvHelper.
"""),
]),

dict(tab="Hard", kind="hard", lessons=[
B("Inheritance, interfaces at polymorphism", "Inheritance, interfaces and polymorphism", """
```csharp
var shapes = new List<Shape> { new Circle(1), new Rectangle(2, 3), new Circle(2.5) };
foreach (Shape s in shapes)
    Console.WriteLine($"{s.Name,-10} area = {s.Area():F2}");   // polymorphism

Console.WriteLine($"Total: {shapes.Sum(s => s.Area()):F2}");

IPrintable p = new Rectangle(1, 1);
p.Print();

interface IPrintable                       // kontrata: "kaya kong mag-print"
{
    void Print();
}

abstract class Shape                       // hindi puwedeng i-new nang direkta
{
    public abstract string Name { get; }
    public abstract double Area();         // dapat i-implement ng bawat anak
}

class Circle : Shape
{
    private readonly double r;
    public Circle(double r) => this.r = r;
    public override string Name => "Circle";
    public override double Area() => Math.PI * r * r;
}

class Rectangle : Shape, IPrintable        // isang base class + kahit ilang interface
{
    public double W { get; }
    public double H { get; }
    public Rectangle(double w, double h) { W = w; H = h; }
    public override string Name => "Rectangle";
    public override double Area() => W * H;
    public void Print() => Console.WriteLine($"[{W} x {H}]");
}
```

- `: Shape` = **inheritance** (isa lang ang base class). `: IPrintable` = **interface** (puwedeng marami).
- `abstract` = walang laman, dapat i-`override`. `virtual` = may default, **puwedeng** i-`override`.
- **Polymorphism**: iisang tawag (`s.Area()`), iba-ibang behavior depende sa tunay na type.
- Kapag hindi sigurado: mas piliin ang **interface** at composition kaysa mahabang chain ng inheritance.
""", """
```csharp
var shapes = new List<Shape> { new Circle(1), new Rectangle(2, 3), new Circle(2.5) };
foreach (Shape s in shapes)
    Console.WriteLine($"{s.Name,-10} area = {s.Area():F2}");   // polymorphism

Console.WriteLine($"Total: {shapes.Sum(s => s.Area()):F2}");

IPrintable p = new Rectangle(1, 1);
p.Print();

interface IPrintable                       // a contract: "I can print"
{
    void Print();
}

abstract class Shape                       // can't be created with new directly
{
    public abstract string Name { get; }
    public abstract double Area();         // every child must implement it
}

class Circle : Shape
{
    private readonly double r;
    public Circle(double r) => this.r = r;
    public override string Name => "Circle";
    public override double Area() => Math.PI * r * r;
}

class Rectangle : Shape, IPrintable        // one base class + any number of interfaces
{
    public double W { get; }
    public double H { get; }
    public Rectangle(double w, double h) { W = w; H = h; }
    public override string Name => "Rectangle";
    public override double Area() => W * H;
    public void Print() => Console.WriteLine($"[{W} x {H}]");
}
```

- `: Shape` = **inheritance** (only one base class). `: IPrintable` = **interface** (you can have many).
- `abstract` = no body, must be `override`n. `virtual` = has a default, **may** be `override`n.
- **Polymorphism**: one call (`s.Area()`), different behavior depending on the real type.
- When unsure, prefer **interfaces** and composition over long inheritance chains.
"""),
B("LINQ: pag-query ng data", "LINQ: querying data", """
Ang **LINQ** ay paraan ng pag-filter, pag-sort at pag-group ng collections — parang SQL pero sa loob ng C#.

```csharp
var students = new List<Student>
{
    new("Ana", "BSIT", 1.50), new("Ben", "BSCS", 2.25), new("Cy", "BSIT", 1.75),
    new("Di", "BSCS", 1.25), new("Eli", "BSIT", 2.75)
};

var honors = students.Where(s => s.Gpa <= 1.75)
                     .OrderBy(s => s.Gpa)
                     .Select(s => $"{s.Name} ({s.Gpa})");
Console.WriteLine(string.Join(", ", honors));

Console.WriteLine(students.Average(s => s.Gpa).ToString("F2"));
Console.WriteLine(students.Count(s => s.Course == "BSIT"));
Console.WriteLine(students.Any(s => s.Gpa > 3.0));
Console.WriteLine(students.First(s => s.Course == "BSCS").Name);
Console.WriteLine(students.MinBy(s => s.Gpa).Name);

foreach (var g in students.GroupBy(s => s.Course))
    Console.WriteLine($"{g.Key}: {g.Count()} students, best {g.Min(s => s.Gpa)}");

// query syntax (parang SQL)
var names = from s in students
            where s.Course == "BSIT"
            orderby s.Name descending
            select s.Name;
Console.WriteLine(string.Join(" ", names));

int[] nums = { 5, 3, 8, 1, 9, 2 };
Console.WriteLine(string.Join(",", nums.Where(n => n % 2 == 1).Select(n => n * n)));
Console.WriteLine(string.Join(",", nums.OrderDescending().Take(3)));

record Student(string Name, string Course, double Gpa);
```

| LINQ | Katumbas sa SQL |
|---|---|
| `Where` | `WHERE` |
| `Select` | `SELECT` (pagbabago ng hugis) |
| `OrderBy` / `ThenBy` | `ORDER BY` |
| `GroupBy` | `GROUP BY` |
| `Count`, `Sum`, `Average`, `Min`, `Max` | aggregate functions |
| `Take` / `Skip` | `LIMIT` / `OFFSET` |

- **Lazy** ang LINQ: hindi tumatakbo ang `Where`/`Select` hangga't hindi mo ginagamit ang resulta. Gamitin ang `.ToList()` kung gusto mong "i-freeze" ang sagot.
- Ang `First` ay nagtha-throw kapag walang tugma; ang `FirstOrDefault` ay nagbabalik ng `null`/default.
""", """
**LINQ** is a way to filter, sort and group collections — like SQL, but inside C#.

```csharp
var students = new List<Student>
{
    new("Ana", "BSIT", 1.50), new("Ben", "BSCS", 2.25), new("Cy", "BSIT", 1.75),
    new("Di", "BSCS", 1.25), new("Eli", "BSIT", 2.75)
};

var honors = students.Where(s => s.Gpa <= 1.75)
                     .OrderBy(s => s.Gpa)
                     .Select(s => $"{s.Name} ({s.Gpa})");
Console.WriteLine(string.Join(", ", honors));

Console.WriteLine(students.Average(s => s.Gpa).ToString("F2"));
Console.WriteLine(students.Count(s => s.Course == "BSIT"));
Console.WriteLine(students.Any(s => s.Gpa > 3.0));
Console.WriteLine(students.First(s => s.Course == "BSCS").Name);
Console.WriteLine(students.MinBy(s => s.Gpa).Name);

foreach (var g in students.GroupBy(s => s.Course))
    Console.WriteLine($"{g.Key}: {g.Count()} students, best {g.Min(s => s.Gpa)}");

// query syntax (SQL-like)
var names = from s in students
            where s.Course == "BSIT"
            orderby s.Name descending
            select s.Name;
Console.WriteLine(string.Join(" ", names));

int[] nums = { 5, 3, 8, 1, 9, 2 };
Console.WriteLine(string.Join(",", nums.Where(n => n % 2 == 1).Select(n => n * n)));
Console.WriteLine(string.Join(",", nums.OrderDescending().Take(3)));

record Student(string Name, string Course, double Gpa);
```

| LINQ | SQL equivalent |
|---|---|
| `Where` | `WHERE` |
| `Select` | `SELECT` (reshaping) |
| `OrderBy` / `ThenBy` | `ORDER BY` |
| `GroupBy` | `GROUP BY` |
| `Count`, `Sum`, `Average`, `Min`, `Max` | aggregate functions |
| `Take` / `Skip` | `LIMIT` / `OFFSET` |

- LINQ is **lazy**: `Where`/`Select` don't run until you use the result. Call `.ToList()` when you want to "freeze" the answer.
- `First` throws when nothing matches; `FirstOrDefault` returns `null`/the default.
""", ex=[dict(t="Ulat ng benta", t_en="Sales report",
 q="Mula sa listahan ng benta `(Item, Qty, Price)`, i-print ang kabuuang kita bawat item mula sa pinakamalaki.",
 q_en="From a list of sales `(Item, Qty, Price)`, print the total revenue per item from highest to lowest.",
 hint="`GroupBy(s => s.Item)`, tapos `Sum(s => s.Qty * s.Price)` sa bawat group, saka `OrderByDescending`.",
 hint_en="`GroupBy(s => s.Item)`, then `Sum(s => s.Qty * s.Price)` per group, then `OrderByDescending`.",
 sol="""```csharp
var sales = new[]
{
    new Sale("Pen", 10, 12m), new Sale("Notebook", 3, 45m),
    new Sale("Pen", 5, 12m), new Sale("Folder", 8, 9.5m)
};

var report = sales.GroupBy(s => s.Item)
                  .Select(g => new { Item = g.Key, Total = g.Sum(s => s.Qty * s.Price) })
                  .OrderByDescending(x => x.Total);

foreach (var r in report)
    Console.WriteLine($"{r.Item,-10}{r.Total,10:N2}");

record Sale(string Item, int Qty, decimal Price);
```""")]),
B("Generics, records at enums", "Generics, records and enums", """
```csharp
// Generic method at class: gumagana sa kahit anong type
Console.WriteLine(Largest(new[] { 3, 9, 4 }));
Console.WriteLine(Largest(new[] { "pear", "apple", "mango" }));

var box = new Box<string>("gift");
Console.WriteLine(box);

// Record: maikling class para sa data
var p1 = new Point(1, 2);
var p2 = p1 with { Y = 5 };          // kopya na may binago
Console.WriteLine(p1);
Console.WriteLine(p2);
Console.WriteLine(p1 == new Point(1, 2));    // true: pinaghahambing ang laman

// Enum: fixed na listahan ng pagpipilian
var s = OrderStatus.Paid;
Console.WriteLine($"{s} = {(int)s}");
foreach (var st in Enum.GetValues<OrderStatus>()) Console.Write(st + " ");
Console.WriteLine();
Console.WriteLine(Enum.Parse<OrderStatus>("Shipped"));

// Nullable: value type na puwedeng walang laman
int? score = null;
Console.WriteLine(score ?? -1);
Console.WriteLine(score.HasValue);

T Largest<T>(T[] items) where T : IComparable<T>   // constraint
{
    T best = items[0];
    foreach (T x in items)
        if (x.CompareTo(best) > 0) best = x;
    return best;
}

class Box<T>
{
    public T Value { get; }
    public Box(T value) => Value = value;
    public override string ToString() => $"Box<{typeof(T).Name}>({Value})";
}

record Point(int X, int Y);
enum OrderStatus { Pending, Paid, Shipped, Cancelled }
```

- **Generics** (`<T>`): iisang code para sa maraming type, pero type-safe pa rin. Ito ang dahilan kung bakit may `List<int>` at `List<string>`.
- **record**: awtomatikong may constructor, properties, `Equals`, `ToString` at `with`. Bagay sa data na hindi nagbabago.
- **enum**: iwas typo sa mga string gaya ng `"payed"`.
- **`int?`** = `int` na puwedeng `null`. Ang `??` ay nagbibigay ng default.
""", """
```csharp
// A generic method and class: work with any type
Console.WriteLine(Largest(new[] { 3, 9, 4 }));
Console.WriteLine(Largest(new[] { "pear", "apple", "mango" }));

var box = new Box<string>("gift");
Console.WriteLine(box);

// Record: a short class for data
var p1 = new Point(1, 2);
var p2 = p1 with { Y = 5 };          // a copy with a change
Console.WriteLine(p1);
Console.WriteLine(p2);
Console.WriteLine(p1 == new Point(1, 2));    // true: the contents are compared

// Enum: a fixed list of choices
var s = OrderStatus.Paid;
Console.WriteLine($"{s} = {(int)s}");
foreach (var st in Enum.GetValues<OrderStatus>()) Console.Write(st + " ");
Console.WriteLine();
Console.WriteLine(Enum.Parse<OrderStatus>("Shipped"));

// Nullable: a value type that can be empty
int? score = null;
Console.WriteLine(score ?? -1);
Console.WriteLine(score.HasValue);

T Largest<T>(T[] items) where T : IComparable<T>   // constraint
{
    T best = items[0];
    foreach (T x in items)
        if (x.CompareTo(best) > 0) best = x;
    return best;
}

class Box<T>
{
    public T Value { get; }
    public Box(T value) => Value = value;
    public override string ToString() => $"Box<{typeof(T).Name}>({Value})";
}

record Point(int X, int Y);
enum OrderStatus { Pending, Paid, Shipped, Cancelled }
```

- **Generics** (`<T>`): one piece of code for many types, still type-safe. That's why `List<int>` and `List<string>` exist.
- **record**: automatically gets a constructor, properties, `Equals`, `ToString` and `with`. Great for data that doesn't change.
- **enum**: avoids typos in strings like `"payed"`.
- **`int?`** = an `int` that can be `null`. `??` supplies a default.
"""),
B("Async at await", "Async and await", """
Ang mabagal na gawain (pag-download, pagbasa ng malaking file, database) ay hindi dapat "mag-freeze" ng program. Dito ginagamit ang **`async`/`await`**.

```csharp
using System.Diagnostics;

var sw = Stopwatch.StartNew();

// Sunod-sunod: ~1.5s
string a = await Download("grades", 500);
string b = await Download("schedule", 500);
string c = await Download("announcements", 500);
Console.WriteLine($"Sequential: {a}, {b}, {c}");

// Sabay-sabay: ~0.5s
sw.Restart();
var tasks = new[] { Download("grades", 500), Download("schedule", 500), Download("announcements", 500) };
string[] all = await Task.WhenAll(tasks);
Console.WriteLine($"Parallel: {string.Join(", ", all)}");
Console.WriteLine(sw.ElapsedMilliseconds < 1000 ? "faster!" : "slow");

async Task<string> Download(string name, int ms)
{
    await Task.Delay(ms);            // kunwari ay network
    return name + " ✓";
}
```

- Ang `async` method ay nagbabalik ng `Task` (walang value) o `Task<T>` (may value).
- Ang `await` ay "hintayin ito, pero huwag i-block ang thread" — puwedeng gumawa ng iba ang app (hal. gumalaw ang UI).
- `Task.WhenAll` para patakbuhin nang sabay ang mga hindi magkadepende.
- Iwasan ang `.Result` at `.Wait()` — puwedeng mag-deadlock. "Async all the way": kung async ang tinatawag, gawin ding async ang tumatawag.
- Sa totoong app: `await httpClient.GetStringAsync(url)`, `await File.ReadAllTextAsync(path)`.
""", """
Slow work (downloading, reading a big file, a database) shouldn't "freeze" your program. That's what **`async`/`await`** is for.

```csharp
using System.Diagnostics;

var sw = Stopwatch.StartNew();

// One after another: ~1.5s
string a = await Download("grades", 500);
string b = await Download("schedule", 500);
string c = await Download("announcements", 500);
Console.WriteLine($"Sequential: {a}, {b}, {c}");

// All at once: ~0.5s
sw.Restart();
var tasks = new[] { Download("grades", 500), Download("schedule", 500), Download("announcements", 500) };
string[] all = await Task.WhenAll(tasks);
Console.WriteLine($"Parallel: {string.Join(", ", all)}");
Console.WriteLine(sw.ElapsedMilliseconds < 1000 ? "faster!" : "slow");

async Task<string> Download(string name, int ms)
{
    await Task.Delay(ms);            // pretend this is the network
    return name + " ✓";
}
```

- An `async` method returns a `Task` (no value) or a `Task<T>` (with a value).
- `await` means "wait for this, but don't block the thread" — the app can do other things (e.g. keep the UI responsive).
- `Task.WhenAll` runs independent tasks at the same time.
- Avoid `.Result` and `.Wait()` — they can deadlock. "Async all the way": if you call something async, make the caller async too.
- In a real app: `await httpClient.GetStringAsync(url)`, `await File.ReadAllTextAsync(path)`.
"""),
B("Susunod na hakbang: project ideas", "Next steps: project ideas", """
Pumili ng isa, tapusin, saka sunod. Mas marami kang matututunan sa isang tapos na project kaysa sa sampung tutorial.

| Antas | Project | Gagamitin mo |
|---|---|---|
| Madali | Grade calculator na may average at remarks | input, `TryParse`, conditions, loops |
| Madali | Number guessing game na may score | `Random`, `while`, methods |
| Katamtaman | To-do list na naka-save sa JSON | `List<T>`, classes, `System.Text.Json`, files |
| Katamtaman | Inventory / POS na may ulat | `Dictionary`, LINQ, records, CSV |
| Katamtaman | Library system (borrow/return) | classes, interfaces, exceptions |
| Mahirap | Web API (ASP.NET Core Minimal API) | `app.MapGet(...)`, JSON, dependency injection |
| Mahirap | Desktop app (WinForms o WPF) | events, UI, data binding |
| Mahirap | 2D game sa **Unity** | `MonoBehaviour`, `Update()`, physics |

### Saan susunod
- **ASP.NET Core** — web apps at APIs: `dotnet new webapi`.
- **Entity Framework Core** — database gamit ang C# classes sa halip na raw SQL.
- **Unity** — game development; C# ang scripting language nito.
- **xUnit** — pag-test: `dotnet new xunit`.
- **.NET MAUI** — iisang code para sa Android, iOS, Windows at macOS.
""", """
Pick one, finish it, then the next. You'll learn more from one finished project than from ten tutorials.

| Level | Project | You'll use |
|---|---|---|
| Easy | Grade calculator with average and remarks | input, `TryParse`, conditions, loops |
| Easy | Number guessing game with a score | `Random`, `while`, methods |
| Medium | To-do list saved to JSON | `List<T>`, classes, `System.Text.Json`, files |
| Medium | Inventory / POS with reports | `Dictionary`, LINQ, records, CSV |
| Medium | Library system (borrow/return) | classes, interfaces, exceptions |
| Hard | Web API (ASP.NET Core Minimal API) | `app.MapGet(...)`, JSON, dependency injection |
| Hard | Desktop app (WinForms or WPF) | events, UI, data binding |
| Hard | A 2D game in **Unity** | `MonoBehaviour`, `Update()`, physics |

### Where to go next
- **ASP.NET Core** — web apps and APIs: `dotnet new webapi`.
- **Entity Framework Core** — databases using C# classes instead of raw SQL.
- **Unity** — game development; C# is its scripting language.
- **xUnit** — testing: `dotnet new xunit`.
- **.NET MAUI** — one codebase for Android, iOS, Windows and macOS.
"""),
]),

dict(tab="Cheat Sheet", kind="other", track=False, number=False, lessons=[
B("C# quick reference", "C# quick reference", """
| Gusto mo | C# |
|---|---|
| Print | `Console.WriteLine($"Hi {name}");` |
| Input | `string s = Console.ReadLine();` |
| String → int | `int.TryParse(s, out int n)` |
| Variable | `int x = 5;` `var y = 2.5;` `const int MAX = 10;` |
| If | `if (a > b) { } else if (...) { } else { }` |
| Ternary | `var r = ok ? "yes" : "no";` |
| Switch expression | `x switch { 1 => "one", _ => "other" }` |
| For / foreach | `for (int i = 0; i < n; i++)` · `foreach (var x in list)` |
| Array | `int[] a = { 1, 2, 3 };` `a.Length` |
| List | `var l = new List<int>();` `l.Add(1);` `l.Count` |
| Dictionary | `var d = new Dictionary<string,int>();` `d["a"] = 1;` |
| Method | `int Add(int a, int b) => a + b;` |
| Class | `class Dog { public string Name { get; set; } }` |
| Record | `record Point(int X, int Y);` |
| Inheritance | `class Cat : Animal, IPet { public override ... }` |
| Exception | `try { } catch (FormatException e) { } finally { }` |
| LINQ | `list.Where(x => x > 2).OrderBy(x => x).ToList()` |
| File | `File.ReadAllLines("a.txt")` · `File.WriteAllText("a.txt", s)` |
| Async | `async Task<int> F() { await Task.Delay(100); return 1; }` |
| Null-safe | `obj?.Name ?? "none"` |

```bash
dotnet new console -o App     # bagong project
dotnet run                    # compile + run
dotnet build                  # compile lang
dotnet add package Name       # magdagdag ng library (NuGet)
dotnet test                   # patakbuhin ang tests
```
""", """
| You want | C# |
|---|---|
| Print | `Console.WriteLine($"Hi {name}");` |
| Input | `string s = Console.ReadLine();` |
| String → int | `int.TryParse(s, out int n)` |
| Variable | `int x = 5;` `var y = 2.5;` `const int MAX = 10;` |
| If | `if (a > b) { } else if (...) { } else { }` |
| Ternary | `var r = ok ? "yes" : "no";` |
| Switch expression | `x switch { 1 => "one", _ => "other" }` |
| For / foreach | `for (int i = 0; i < n; i++)` · `foreach (var x in list)` |
| Array | `int[] a = { 1, 2, 3 };` `a.Length` |
| List | `var l = new List<int>();` `l.Add(1);` `l.Count` |
| Dictionary | `var d = new Dictionary<string,int>();` `d["a"] = 1;` |
| Method | `int Add(int a, int b) => a + b;` |
| Class | `class Dog { public string Name { get; set; } }` |
| Record | `record Point(int X, int Y);` |
| Inheritance | `class Cat : Animal, IPet { public override ... }` |
| Exception | `try { } catch (FormatException e) { } finally { }` |
| LINQ | `list.Where(x => x > 2).OrderBy(x => x).ToList()` |
| File | `File.ReadAllLines("a.txt")` · `File.WriteAllText("a.txt", s)` |
| Async | `async Task<int> F() { await Task.Delay(100); return 1; }` |
| Null-safe | `obj?.Name ?? "none"` |

```bash
dotnet new console -o App     # new project
dotnet run                    # compile + run
dotnet build                  # compile only
dotnet add package Name       # add a library (NuGet)
dotnet test                   # run the tests
```
""", cheat=True),
]),
]
