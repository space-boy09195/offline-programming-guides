# New sections + tips for Linux, C, C++ (bilingual)

NEW = {
"linux": [
("Easy", dict(title="Pag-edit ng files sa terminal: nano at vim", title_en="Editing files in the terminal: nano and vim",
body="""
Sa server, kadalasan walang VS Code. Kailangan mong mag-edit sa terminal mismo.

### nano: pinakamadali
```bash
nano notes.txt
```
Nasa ibaba ng screen ang mga shortcut (`^` = Ctrl):

| Shortcut | Ginagawa |
|---|---|
| `Ctrl+O`, Enter | save |
| `Ctrl+X` | exit (tatanungin kung ise-save) |
| `Ctrl+W` | hanapin |
| `Ctrl+K` / `Ctrl+U` | cut / paste ng buong linya |
| `Alt+U` | undo |

### vim: makikita mo sa halos lahat ng server
May **modes** ang vim. Ito ang dahilan kung bakit nalilito ang marami.
```bash
vim notes.txt
```
1. Pagbukas, nasa **Normal mode** ka (para sa mga command, hindi pag-type).
2. Pindutin ang `i` → **Insert mode**: puwede ka nang mag-type.
3. Pindutin ang `Esc` → balik sa Normal mode.
4. I-type ang `:wq` + Enter para mag-save at lumabas. `:q!` para lumabas nang **hindi** nagse-save.

| Sa Normal mode | Ginagawa |
|---|---|
| `dd` / `yy` / `p` | burahin / kopyahin / i-paste ang linya |
| `u` / `Ctrl+R` | undo / redo |
| `/word` + Enter, `n` | hanapin, susunod |
| `gg` / `G` | simula / dulo ng file |
| `:set number` | ipakita ang line numbers |
| `:%s/old/new/g` | palitan lahat |

- Natrap sa vim? `Esc` nang ilang beses, tapos `:q!` + Enter.
- Para gawing default editor ang nano (git, crontab): `export EDITOR=nano` sa `~/.bashrc`.
- Practice: `vimtutor` — 30 minutong interactive na tutorial na kasama na sa vim.
""",
body_en="""
On a server there's usually no VS Code. You need to edit right in the terminal.

### nano: the easiest
```bash
nano notes.txt
```
The shortcuts are listed at the bottom of the screen (`^` = Ctrl):

| Shortcut | What it does |
|---|---|
| `Ctrl+O`, Enter | save |
| `Ctrl+X` | exit (asks whether to save) |
| `Ctrl+W` | search |
| `Ctrl+K` / `Ctrl+U` | cut / paste a whole line |
| `Alt+U` | undo |

### vim: you'll find it on almost every server
vim has **modes**. That's why so many people get confused.
```bash
vim notes.txt
```
1. When it opens, you're in **Normal mode** (for commands, not typing).
2. Press `i` → **Insert mode**: now you can type.
3. Press `Esc` → back to Normal mode.
4. Type `:wq` + Enter to save and quit. `:q!` quits **without** saving.

| In Normal mode | What it does |
|---|---|
| `dd` / `yy` / `p` | delete / copy / paste a line |
| `u` / `Ctrl+R` | undo / redo |
| `/word` + Enter, `n` | search, next match |
| `gg` / `G` | start / end of the file |
| `:set number` | show line numbers |
| `:%s/old/new/g` | replace all |

- Stuck in vim? Press `Esc` a few times, then `:q!` + Enter.
- To make nano the default editor (git, crontab): `export EDITOR=nano` in `~/.bashrc`.
- Practice: `vimtutor` — a 30-minute interactive tutorial that comes with vim.
""")),
("Intermediate", dict(title="Mas mabilis sa terminal: history, aliases at shortcuts", title_en="Faster in the terminal: history, aliases and shortcuts",
body="""
### Keyboard shortcuts (Bash)
| Shortcut | Ginagawa |
|---|---|
| `Tab` / `Tab Tab` | auto-complete / ipakita ang pagpipilian |
| `↑` / `↓` | nakaraang / susunod na command |
| `Ctrl+R` | hanapin sa history (pindutin ulit para sa mas luma) |
| `Ctrl+A` / `Ctrl+E` | simula / dulo ng linya |
| `Ctrl+U` / `Ctrl+K` | burahin bago / pagkatapos ng cursor |
| `Ctrl+W` | burahin ang naunang salita |
| `Ctrl+L` | linisin ang screen |
| `Ctrl+C` / `Ctrl+D` | itigil ang command / exit sa shell |

### History
```bash
history | tail -5          # huling 5 commands
!42                        # patakbuhin ulit ang command #42
!!                         # ang huling command (hal. sudo !!)
!$                         # ang huling argument ng nakaraang command
mkdir project && cd !$     # cd project
```

### Aliases at functions sa ~/.bashrc
```bash
# ~/.bashrc
alias ll='ls -alh'
alias gs='git status -sb'
alias ..='cd ..'
alias update='sudo apt update && sudo apt upgrade -y'

mkcd() { mkdir -p "$1" && cd "$1"; }       # gumawa at pumasok
```
```bash
source ~/.bashrc     # i-load agad nang hindi nagsasara ng terminal
type ll              # ll is aliased to `ls -alh'
```

### Brace expansion
```bash
mkdir -p project/{src,docs,tests}
cp config.yml{,.bak}              # cp config.yml config.yml.bak
echo file{1..3}.txt               # file1.txt file2.txt file3.txt
```
""",
body_en="""
### Keyboard shortcuts (Bash)
| Shortcut | What it does |
|---|---|
| `Tab` / `Tab Tab` | auto-complete / show the options |
| `↑` / `↓` | previous / next command |
| `Ctrl+R` | search the history (press again for older matches) |
| `Ctrl+A` / `Ctrl+E` | start / end of the line |
| `Ctrl+U` / `Ctrl+K` | delete before / after the cursor |
| `Ctrl+W` | delete the previous word |
| `Ctrl+L` | clear the screen |
| `Ctrl+C` / `Ctrl+D` | stop the command / exit the shell |

### History
```bash
history | tail -5          # last 5 commands
!42                        # run command #42 again
!!                         # the last command (e.g. sudo !!)
!$                         # the last argument of the previous command
mkdir project && cd !$     # cd project
```

### Aliases and functions in ~/.bashrc
```bash
# ~/.bashrc
alias ll='ls -alh'
alias gs='git status -sb'
alias ..='cd ..'
alias update='sudo apt update && sudo apt upgrade -y'

mkcd() { mkdir -p "$1" && cd "$1"; }       # create and enter
```
```bash
source ~/.bashrc     # load it now without closing the terminal
type ll              # ll is aliased to `ls -alh'
```

### Brace expansion
```bash
mkdir -p project/{src,docs,tests}
cp config.yml{,.bak}              # cp config.yml config.yml.bak
echo file{1..3}.txt               # file1.txt file2.txt file3.txt
```
""")),
],

"c": [
("Easy", dict(title="Recursion", title_en="Recursion",
body="""
Ang **recursive function** ay function na tumatawag sa sarili nito. Laging dalawang bahagi:
1. **Base case** — kung kailan titigil.
2. **Recursive case** — tawagin ang sarili sa **mas maliit** na problema.

```c
#include <stdio.h>

long factorial(int n) {
    if (n <= 1) return 1;              // base case
    return n * factorial(n - 1);       // mas maliit na problema
}

int sum_digits(int n) {
    if (n < 10) return n;
    return n % 10 + sum_digits(n / 10);
}

void countdown(int n) {
    if (n == 0) { printf("Go!\\n"); return; }
    printf("%d ", n);
    countdown(n - 1);
}

int main(void) {
    printf("5! = %ld\\n", factorial(5));
    printf("digits of 9875: %d\\n", sum_digits(9875));
    countdown(3);
    return 0;
}
```

Ganito ang nangyayari sa `factorial(3)`:
```text
factorial(3) = 3 * factorial(2)
                   factorial(2) = 2 * factorial(1)
                                      factorial(1) = 1      <- base case
                   factorial(2) = 2 * 1 = 2
factorial(3) = 3 * 2 = 6
```

- Walang base case (o hindi lumiliit ang problema) → **stack overflow** at crash (`Segmentation fault`).
- Bawat tawag ay gumagamit ng stack memory. Para sa simpleng pag-ulit (hal. 1 hanggang 1,000,000), mas mabuti ang loop.
- Natural ang recursion sa mga istrukturang parang puno: folders, binary tree, at "hatiin at lutasin" na algorithms (merge sort, binary search).
""",
body_en="""
A **recursive function** is a function that calls itself. It always has two parts:
1. **Base case** — when to stop.
2. **Recursive case** — call itself on a **smaller** problem.

```c
#include <stdio.h>

long factorial(int n) {
    if (n <= 1) return 1;              // base case
    return n * factorial(n - 1);       // a smaller problem
}

int sum_digits(int n) {
    if (n < 10) return n;
    return n % 10 + sum_digits(n / 10);
}

void countdown(int n) {
    if (n == 0) { printf("Go!\\n"); return; }
    printf("%d ", n);
    countdown(n - 1);
}

int main(void) {
    printf("5! = %ld\\n", factorial(5));
    printf("digits of 9875: %d\\n", sum_digits(9875));
    countdown(3);
    return 0;
}
```

This is what happens in `factorial(3)`:
```text
factorial(3) = 3 * factorial(2)
                   factorial(2) = 2 * factorial(1)
                                      factorial(1) = 1      <- base case
                   factorial(2) = 2 * 1 = 2
factorial(3) = 3 * 2 = 6
```

- No base case (or a problem that doesn't shrink) → **stack overflow** and a crash (`Segmentation fault`).
- Every call uses stack memory. For simple repetition (e.g. 1 to 1,000,000), a loop is better.
- Recursion fits tree-like structures naturally: folders, binary trees, and "divide and conquer" algorithms (merge sort, binary search).
""",
ex=[dict(t="Power at palindrome", t_en="Power and palindrome",
 q="Gumawa ng recursive na `power(base, exp)` at `is_pal(s, lo, hi)` na nagche-check kung palindrome ang string.",
 q_en="Write a recursive `power(base, exp)` and `is_pal(s, lo, hi)` that checks whether a string is a palindrome.",
 hint="Para sa palindrome: kung `lo >= hi`, true. Kung magkaiba ang `s[lo]` at `s[hi]`, false. Kung hindi, suriin ang `lo+1` hanggang `hi-1`.",
 hint_en="For the palindrome: if `lo >= hi`, true. If `s[lo]` and `s[hi]` differ, false. Otherwise, check `lo+1` to `hi-1`.",
 sol="""```c
#include <stdio.h>
#include <string.h>

long power(long base, int exp) {
    if (exp == 0) return 1;
    return base * power(base, exp - 1);
}

int is_pal(const char *s, int lo, int hi) {
    if (lo >= hi) return 1;
    if (s[lo] != s[hi]) return 0;
    return is_pal(s, lo + 1, hi - 1);
}

int main(void) {
    printf("%ld\\n", power(2, 10));
    const char *w[] = {"racecar", "level", "hello"};
    for (int i = 0; i < 3; i++)
        printf("%s: %s\\n", w[i], is_pal(w[i], 0, (int)strlen(w[i]) - 1) ? "yes" : "no");
    return 0;
}
```""")])),
("Intermediate", dict(title="Scope, static at const", title_en="Scope, static and const",
body="""
```c
#include <stdio.h>

int total = 0;                 // global: nakikita ng lahat ng function (iwasan hangga't maaari)
static int hidden = 5;         // static global: nakikita lang sa file na ito

void add(int x) {
    int temp = x * 2;          // local: nawawala pagkatapos ng function
    total += temp;
}

int next_id(void) {
    static int id = 0;         // static local: naaalala ang value sa pagitan ng mga tawag
    return ++id;
}

double area(const double *r) {  // const: pangako na hindi babaguhin ang *r
    return 3.14159 * *r * *r;
}

int main(void) {
    add(3); add(4);
    printf("total = %d, hidden = %d\\n", total, hidden);
    printf("ids: %d %d %d\\n", next_id(), next_id(), next_id());

    const int MAX = 10;        // hindi na mababago
    double r = 2.0;
    printf("area = %.2f, MAX = %d\\n", area(&r), MAX);

    for (int i = 0; i < 2; i++) {
        int inside = i * 10;   // nakikita lang sa loob ng { }
        printf("inside = %d\\n", inside);
    }
    return 0;
}
```

| Uri | Saan nakikita | Gaano katagal |
|---|---|---|
| local | sa loob ng `{ }` | hanggang matapos ang block |
| `static` local | sa loob ng function | buong program |
| global | lahat ng file (gamit ang `extern`) | buong program |
| `static` global / function | sa file lang na ito | buong program |

- **Huwag mag-return ng pointer sa local variable** — nawawala ito pagkatapos ng function (dangling pointer).
- Ang `const char *s` sa parameter ay nagsasabi sa ibang programmer (at sa compiler) na hindi mo babaguhin ang string.
- Ang `static` sa function (`static void helper(void)`) ay ginagawa itong "private" sa file — magandang gawi sa multi-file programs.
""",
body_en="""
```c
#include <stdio.h>

int total = 0;                 // global: visible to every function (avoid when possible)
static int hidden = 5;         // static global: visible only in this file

void add(int x) {
    int temp = x * 2;          // local: gone after the function ends
    total += temp;
}

int next_id(void) {
    static int id = 0;         // static local: remembers its value between calls
    return ++id;
}

double area(const double *r) {  // const: a promise not to change *r
    return 3.14159 * *r * *r;
}

int main(void) {
    add(3); add(4);
    printf("total = %d, hidden = %d\\n", total, hidden);
    printf("ids: %d %d %d\\n", next_id(), next_id(), next_id());

    const int MAX = 10;        // can't be changed
    double r = 2.0;
    printf("area = %.2f, MAX = %d\\n", area(&r), MAX);

    for (int i = 0; i < 2; i++) {
        int inside = i * 10;   // visible only inside the { }
        printf("inside = %d\\n", inside);
    }
    return 0;
}
```

| Kind | Visible where | Lives how long |
|---|---|---|
| local | inside its `{ }` | until the block ends |
| `static` local | inside the function | the whole program |
| global | every file (with `extern`) | the whole program |
| `static` global / function | this file only | the whole program |

- **Never return a pointer to a local variable** — it disappears when the function ends (a dangling pointer).
- `const char *s` in a parameter tells other programmers (and the compiler) that you won't modify the string.
- `static` on a function (`static void helper(void)`) makes it "private" to the file — a good habit in multi-file programs.
""")),
],

"cpp": [
("Intermediate", dict(title="Exceptions at error handling", title_en="Exceptions and error handling",
body="""
```cpp
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;

double divide(double a, double b) {
    if (b == 0) throw invalid_argument("division by zero");
    return a / b;
}

int parseAge(const string& s) {
    int age = stoi(s);                       // nagtha-throw ng invalid_argument kapag hindi number
    if (age < 0 || age > 150) throw out_of_range("age out of range: " + s);
    return age;
}

int main() {
    try {
        cout << divide(10, 4) << "\\n";
        cout << divide(1, 0) << "\\n";        // hindi na ito aabot sa print
    } catch (const invalid_argument& e) {
        cout << "Error: " << e.what() << "\\n";
    }

    for (string s : {"20", "abc", "200"}) {
        try {
            cout << "age = " << parseAge(s) << "\\n";
        } catch (const out_of_range& e) {
            cout << "Range error: " << e.what() << "\\n";
        } catch (const exception& e) {        // lahat ng iba pang standard exception
            cout << "Bad input '" << s << "'\\n";
        }
    }

    vector<int> v{1, 2, 3};
    try { cout << v.at(5); }
    catch (const out_of_range&) { cout << "index 5 doesn't exist\\n"; }
}
```

- `throw` para mag-signal ng error; `try { } catch (const Type& e) { }` para hulihin. Laging hulihin **by const reference**.
- Mula sa pinaka-specific hanggang pinaka-general ang pagkakasunod ng `catch`.
- Gamitin ang exceptions para sa **tunay na hindi inaasahan** (sirang file, maling input mula sa labas). Para sa normal na "wala", mas simple ang `optional` o isang `bool` na return.
- Dahil sa RAII, kusang nalilinis ang `vector`, `string` at smart pointers kapag may exception — isa pang dahilan para iwasan ang raw `new`.
""",
body_en="""
```cpp
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;

double divide(double a, double b) {
    if (b == 0) throw invalid_argument("division by zero");
    return a / b;
}

int parseAge(const string& s) {
    int age = stoi(s);                       // throws invalid_argument if it's not a number
    if (age < 0 || age > 150) throw out_of_range("age out of range: " + s);
    return age;
}

int main() {
    try {
        cout << divide(10, 4) << "\\n";
        cout << divide(1, 0) << "\\n";        // this print is never reached
    } catch (const invalid_argument& e) {
        cout << "Error: " << e.what() << "\\n";
    }

    for (string s : {"20", "abc", "200"}) {
        try {
            cout << "age = " << parseAge(s) << "\\n";
        } catch (const out_of_range& e) {
            cout << "Range error: " << e.what() << "\\n";
        } catch (const exception& e) {        // every other standard exception
            cout << "Bad input '" << s << "'\\n";
        }
    }

    vector<int> v{1, 2, 3};
    try { cout << v.at(5); }
    catch (const out_of_range&) { cout << "index 5 doesn't exist\\n"; }
}
```

- `throw` signals an error; `try { } catch (const Type& e) { }` catches it. Always catch **by const reference**.
- Order your `catch` blocks from most specific to most general.
- Use exceptions for the **truly unexpected** (a broken file, bad outside input). For a normal "not found", `optional` or a `bool` return is simpler.
- Thanks to RAII, `vector`, `string` and smart pointers clean themselves up when an exception is thrown — one more reason to avoid raw `new`.
""")),
("Intermediate", dict(title="enum class, struct at namespaces", title_en="enum class, struct and namespaces",
body="""
```cpp
#include <iostream>
#include <string>
#include <vector>
using namespace std;

namespace school {                         // grupo ng pangalan
    enum class Year { First = 1, Second, Third, Fourth };

    struct Student {                        // struct = class na public ang default
        string name;
        Year year = Year::First;
        double gpa = 0.0;
    };

    string label(Year y) {
        switch (y) {
            case Year::First:  return "1st year";
            case Year::Second: return "2nd year";
            case Year::Third:  return "3rd year";
            case Year::Fourth: return "4th year";
        }
        return "?";
    }
}

int main() {
    using school::Student, school::Year;
    vector<Student> list{{"Ana", Year::Third, 1.5}, {"Ben", Year::First, 2.25}};
    list.push_back({"Cy"});                  // ang iba ay default values

    for (const auto& [name, year, gpa] : list)     // structured bindings (C++17)
        cout << name << " - " << school::label(year) << " - " << gpa << "\\n";

    cout << static_cast<int>(Year::Fourth) << "\\n";
}
```

- **`enum class`** (hindi lang `enum`): hindi kusang nagiging `int` at hindi nagbabanggaan ang mga pangalan. Kailangan ng `Year::First`.
- **`struct` vs `class`**: pareho lang, maliban na `public` ang default ng `struct`. Gamitin ang `struct` para sa simpleng data, `class` kapag may rules (private fields, invariants).
- **namespace**: iwas banggaan ng pangalan sa malalaking project. Sa headers, huwag isulat ang `using namespace std;`.
""",
body_en="""
```cpp
#include <iostream>
#include <string>
#include <vector>
using namespace std;

namespace school {                         // a naming group
    enum class Year { First = 1, Second, Third, Fourth };

    struct Student {                        // struct = a class that's public by default
        string name;
        Year year = Year::First;
        double gpa = 0.0;
    };

    string label(Year y) {
        switch (y) {
            case Year::First:  return "1st year";
            case Year::Second: return "2nd year";
            case Year::Third:  return "3rd year";
            case Year::Fourth: return "4th year";
        }
        return "?";
    }
}

int main() {
    using school::Student, school::Year;
    vector<Student> list{{"Ana", Year::Third, 1.5}, {"Ben", Year::First, 2.25}};
    list.push_back({"Cy"});                  // the rest use default values

    for (const auto& [name, year, gpa] : list)     // structured bindings (C++17)
        cout << name << " - " << school::label(year) << " - " << gpa << "\\n";

    cout << static_cast<int>(Year::Fourth) << "\\n";
}
```

- **`enum class`** (not plain `enum`): it doesn't silently turn into an `int` and its names don't clash. You write `Year::First`.
- **`struct` vs `class`**: the same, except a `struct` is `public` by default. Use `struct` for plain data and `class` when there are rules (private fields, invariants).
- **namespace**: avoids name clashes in big projects. Never write `using namespace std;` in headers.
""")),
],
}

TIPS = {
"linux": {
 "Navigation at ang file system": [("tip", "Pindutin ang **Tab** para i-auto-complete ang pangalan ng file o folder. Mas mabilis, at iwas typo.",
   "Press **Tab** to auto-complete file and folder names. It's faster and avoids typos.")],
 "Paggawa, pagkopya, paglipat, pagbura": [("warn", "Walang recycle bin ang `rm`. Bago ang `rm -r` o `rm` na may `*`, patakbuhin muna ang `ls` gamit ang parehong pattern para makita kung ano ang mabubura.",
   "`rm` has no recycle bin. Before `rm -r` or an `rm` with `*`, run `ls` with the same pattern first to see what will be deleted.")],
 "Bash scripting: basics": [("tip", "Simulan ang bawat script sa `set -euo pipefail` at i-check gamit ang `shellcheck script.sh` — nahuhuli nito ang karamihan ng bug sa quoting.",
   "Start every script with `set -euo pipefail` and check it with `shellcheck script.sh` — it catches most quoting bugs.")],
},
"c": {
 "Variables, types at printf": [("tip", "Laging mag-compile gamit ang `gcc -Wall -Wextra -g`. Ang mga warning ay kadalasang totoong bug na nahuli nang maaga.",
   "Always compile with `gcc -Wall -Wextra -g`. Warnings are usually real bugs caught early.")],
 "Arrays at strings": [("warn", "Huwag gamitin ang `gets()` at mag-ingat sa `strcpy`/`strcat` — hindi nila alam ang laki ng buffer. Gamitin ang `fgets(buf, sizeof buf, stdin)` at `snprintf`.",
   "Never use `gets()`, and be careful with `strcpy`/`strcat` — they don't know the buffer size. Use `fgets(buf, sizeof buf, stdin)` and `snprintf`.")],
 "Dynamic memory: malloc at free": [("tip", "I-compile gamit ang `-fsanitize=address` habang nagde-develop. Nahuhuli nito agad ang overflow, use-after-free at leaks, kasama ang eksaktong linya.",
   "Compile with `-fsanitize=address` while developing. It instantly catches overflows, use-after-free and leaks, with the exact line.")],
},
"cpp": {
 "vector (dynamic array)": [("tip", "Kung alam mo na ang dami, `v.reserve(n)` bago ang maraming `push_back` — iwas paulit-ulit na paglipat ng memory.",
   "If you know the count in advance, call `v.reserve(n)` before many `push_back`s — it avoids repeated memory moves.")],
 "Functions at references": [("tip", "Gabay sa parameters: maliit na type (`int`, `double`) → by value; malaking object na babasahin lang → `const T&`; babaguhin → `T&`.",
   "A guide for parameters: small types (`int`, `double`) → by value; a big object you only read → `const T&`; one you modify → `T&`.")],
 "Memory, RAII at smart pointers": [("why", "Ang patakaran sa modernong C++: halos hindi mo na kailangan ang `new` at `delete`. Hayaan ang mga object (`vector`, `unique_ptr`) ang mag-alaga ng memory.",
   "The rule in modern C++: you almost never need `new` and `delete`. Let objects (`vector`, `unique_ptr`) manage the memory.")],
},
}
