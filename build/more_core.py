# New sections + tips for Python, SQL, Git, Java (bilingual)

NEW = {
"python": [
("Intermediate", dict(title="Standard library toolbox: collections, itertools, math, random", title_en="Standard library toolbox: collections, itertools, math, random",
body="""
May "baterya" ang Python: maraming module na kasama na sa install. Bago gumawa ng sarili mong solusyon, tingnan muna kung meron na.

```python
from collections import Counter, defaultdict, deque

words = "the cat and the dog and the bird".split()
count = Counter(words)
print(count.most_common(2))          # 2 pinakamadalas

by_letter = defaultdict(list)        # walang KeyError: may default na []
for w in words:
    by_letter[w[0]].append(w)
print(dict(by_letter))

q = deque([1, 2, 3])
q.appendleft(0); q.append(4)
print(q.popleft(), list(q))          # mabilis sa magkabilang dulo
```

```python
import itertools, math, random

print(list(itertools.combinations("ABC", 2)))      # lahat ng pares
print(list(itertools.permutations([1, 2, 3], 2))[:4])
print(list(itertools.accumulate([5, 10, 15])))     # running total

print(math.sqrt(16), math.pi, math.ceil(4.1), math.gcd(12, 18))
print(math.isclose(0.1 + 0.2, 0.3))                # paghahambing ng float

random.seed(1)                                     # pareho ang resulta tuwing run
print(random.randint(1, 6), random.choice(["Ana", "Ben", "Cy"]))
nums = [1, 2, 3, 4, 5]; random.shuffle(nums); print(nums)
```

| Kailangan mo | Gamitin |
|---|---|
| Bilangin ang mga item | `collections.Counter` |
| Dict na may default | `collections.defaultdict` |
| Queue (FIFO) | `collections.deque` |
| Petsa at oras | `datetime` |
| Files at folders | `pathlib`, `shutil` |
| Command-line arguments | `argparse` |
| Random | `random` (laro), `secrets` (password/token) |
""",
body_en="""
Python comes with "batteries": many modules are already included in the install. Before writing your own solution, check whether one already exists.

```python
from collections import Counter, defaultdict, deque

words = "the cat and the dog and the bird".split()
count = Counter(words)
print(count.most_common(2))          # the 2 most common

by_letter = defaultdict(list)        # no KeyError: defaults to []
for w in words:
    by_letter[w[0]].append(w)
print(dict(by_letter))

q = deque([1, 2, 3])
q.appendleft(0); q.append(4)
print(q.popleft(), list(q))          # fast at both ends
```

```python
import itertools, math, random

print(list(itertools.combinations("ABC", 2)))      # every pair
print(list(itertools.permutations([1, 2, 3], 2))[:4])
print(list(itertools.accumulate([5, 10, 15])))     # running total

print(math.sqrt(16), math.pi, math.ceil(4.1), math.gcd(12, 18))
print(math.isclose(0.1 + 0.2, 0.3))                # comparing floats

random.seed(1)                                     # same result on every run
print(random.randint(1, 6), random.choice(["Ana", "Ben", "Cy"]))
nums = [1, 2, 3, 4, 5]; random.shuffle(nums); print(nums)
```

| You need | Use |
|---|---|
| Count items | `collections.Counter` |
| A dict with defaults | `collections.defaultdict` |
| A queue (FIFO) | `collections.deque` |
| Dates and times | `datetime` |
| Files and folders | `pathlib`, `shutil` |
| Command-line arguments | `argparse` |
| Random | `random` (games), `secrets` (passwords/tokens) |
""",
ex=[dict(t="Top 3 na grade", t_en="Top 3 grades",
 q="Mula sa listahan ng `(name, grade)`, i-print ang top 3 at ang average, gamit ang `sorted` at `statistics`.",
 q_en="From a list of `(name, grade)`, print the top 3 and the average, using `sorted` and `statistics`.",
 sol="""```python
import statistics

grades = [("Ana", 92), ("Ben", 78), ("Cy", 85), ("Di", 95), ("Eli", 70)]
top = sorted(grades, key=lambda g: g[1], reverse=True)[:3]
for rank, (name, g) in enumerate(top, 1):
    print(rank, name, g)
print("Average:", statistics.mean(g for _, g in grades))
```""")])),
("Hard", dict(title="Pag-aayos ng mas malaking program", title_en="Structuring a bigger program",
body="""
Habang lumalaki ang program, ang problema ay hindi na ang syntax kundi ang **kaayusan**. Ganito ang itsura ng maayos na script:

```python
\"\"\"Simple grade report.\"\"\"

PASSING = 75                     # constants: UPPER_CASE, nasa taas


def average(grades: list[float]) -> float:
    \"\"\"Return the average, or 0.0 for an empty list.\"\"\"
    return sum(grades) / len(grades) if grades else 0.0


def remark(avg: float) -> str:
    return "Passed" if avg >= PASSING else "Failed"


def main() -> None:
    students = {"Ana": [90, 88, 95], "Ben": [70, 72, 68], "Cy": []}
    for name, grades in students.items():
        avg = average(grades)
        print(f"{name:<5} {avg:6.2f}  {remark(avg)}")


if __name__ == "__main__":
    main()
```

- **Isang function = isang trabaho.** Kung kailangan mo ng "at" para ipaliwanag ito, hatiin.
- **Docstring** (`\"\"\"...\"\"\"`) sa ilalim ng `def`: ipinapakita ito ng `help(average)` at ng editor mo.
- **Type hints** (`grades: list[float] -> float`) — hindi pinipilit ng Python, pero nahuhuli ng editor ang mga mali.
- `if __name__ == "__main__":` — tumatakbo lang ang `main()` kapag direktang pinatakbo ang file, hindi kapag ini-`import` ito ng ibang file (hal. ng tests).
- Kapag lumampas na sa ~300 lines, hatiin sa modules: `grades.py` (logic), `main.py` (input/output), `test_grades.py` (tests).

```
grade_app/
├── main.py          # input/output lang
├── grades.py        # functions na walang print/input → madaling i-test
└── test_grades.py
```
""",
body_en="""
As a program grows, the problem is no longer syntax but **organization**. This is what a tidy script looks like:

```python
\"\"\"Simple grade report.\"\"\"

PASSING = 75                     # constants: UPPER_CASE, at the top


def average(grades: list[float]) -> float:
    \"\"\"Return the average, or 0.0 for an empty list.\"\"\"
    return sum(grades) / len(grades) if grades else 0.0


def remark(avg: float) -> str:
    return "Passed" if avg >= PASSING else "Failed"


def main() -> None:
    students = {"Ana": [90, 88, 95], "Ben": [70, 72, 68], "Cy": []}
    for name, grades in students.items():
        avg = average(grades)
        print(f"{name:<5} {avg:6.2f}  {remark(avg)}")


if __name__ == "__main__":
    main()
```

- **One function = one job.** If you need "and" to describe it, split it.
- A **docstring** (`\"\"\"...\"\"\"`) under `def` is shown by `help(average)` and by your editor.
- **Type hints** (`grades: list[float] -> float`) — Python doesn't enforce them, but your editor catches mistakes with them.
- `if __name__ == "__main__":` — `main()` only runs when the file is run directly, not when another file (e.g. your tests) imports it.
- Past ~300 lines, split into modules: `grades.py` (logic), `main.py` (input/output), `test_grades.py` (tests).

```
grade_app/
├── main.py          # input/output only
├── grades.py        # functions without print/input → easy to test
└── test_grades.py
```
""")),
],

"sql": [
("Easy", dict(title="Pagbabago ng table: ALTER TABLE at constraints", title_en="Changing a table: ALTER TABLE and constraints",
body="""
Bihirang tama agad ang disenyo ng table. Ang `ALTER TABLE` ay nagbabago ng table **nang hindi nabubura ang data**.

```sql
CREATE TABLE products (
    id     INTEGER PRIMARY KEY,
    name   TEXT    NOT NULL UNIQUE,          -- bawal walang laman, bawal ulit
    price  REAL    NOT NULL CHECK (price >= 0),
    stock  INTEGER NOT NULL DEFAULT 0
);
INSERT INTO products (name, price) VALUES ('Ballpen', 12.5), ('Notebook', 45);

ALTER TABLE products ADD COLUMN category TEXT DEFAULT 'school';
ALTER TABLE products RENAME COLUMN stock TO qty;

SELECT * FROM products;
```

| Constraint | Ibig sabihin |
|---|---|
| `NOT NULL` | dapat may value |
| `UNIQUE` | walang dalawang row na pareho ang value |
| `DEFAULT x` | ang value kapag hindi binigay |
| `CHECK (kondisyon)` | dapat totoo ang kondisyon |
| `PRIMARY KEY` | `NOT NULL` + `UNIQUE`, pangkilala sa row |
| `FOREIGN KEY ... REFERENCES` | dapat may katapat sa ibang table |

Kapag nilabag ang constraint, **tinatanggihan ng database ang buong statement**:
```sql
INSERT INTO products (name, price) VALUES ('Eraser', -5);
```
Error: `CHECK constraint failed`. Mas mabuting dito mahuli ang maling data kaysa sa code mo.

- Sa SQLite, limitado ang `ALTER TABLE` (walang `DROP CONSTRAINT`). Ang karaniwang paraan: gumawa ng bagong table, kopyahin ang data, burahin ang luma.
- Sa MySQL/PostgreSQL: `ALTER TABLE products MODIFY price DECIMAL(10,2);` (MySQL) o `ALTER COLUMN` (PostgreSQL).
""",
body_en="""
A table design is rarely right the first time. `ALTER TABLE` changes a table **without deleting its data**.

```sql
CREATE TABLE products (
    id     INTEGER PRIMARY KEY,
    name   TEXT    NOT NULL UNIQUE,          -- must have a value, no repeats
    price  REAL    NOT NULL CHECK (price >= 0),
    stock  INTEGER NOT NULL DEFAULT 0
);
INSERT INTO products (name, price) VALUES ('Ballpen', 12.5), ('Notebook', 45);

ALTER TABLE products ADD COLUMN category TEXT DEFAULT 'school';
ALTER TABLE products RENAME COLUMN stock TO qty;

SELECT * FROM products;
```

| Constraint | Meaning |
|---|---|
| `NOT NULL` | must have a value |
| `UNIQUE` | no two rows share the value |
| `DEFAULT x` | the value used when none is given |
| `CHECK (condition)` | the condition must be true |
| `PRIMARY KEY` | `NOT NULL` + `UNIQUE`; identifies the row |
| `FOREIGN KEY ... REFERENCES` | must match a row in another table |

When a constraint is violated, **the database rejects the whole statement**:
```sql
INSERT INTO products (name, price) VALUES ('Eraser', -5);
```
Error: `CHECK constraint failed`. It's better to catch bad data here than in your code.

- In SQLite, `ALTER TABLE` is limited (no `DROP CONSTRAINT`). The usual approach: create a new table, copy the data, drop the old one.
- In MySQL/PostgreSQL: `ALTER TABLE products MODIFY price DECIMAL(10,2);` (MySQL) or `ALTER COLUMN` (PostgreSQL).
""")),
("Intermediate", dict(title="Dates at oras sa SQL", title_en="Dates and times in SQL",
body="""
Sa SQLite, ang petsa ay sine-save bilang text na **`YYYY-MM-DD`** (ISO format). Dahil dito, tama ang pag-sort at pag-compare nito bilang text.

```sql
SELECT name, birthday,
       strftime('%Y', birthday)                 AS year,
       strftime('%m', birthday)                 AS month,
       date(birthday, '+18 years')              AS turns_18
FROM students
ORDER BY birthday;
```

```sql
-- Ilang taon na (approx.) noong 2026-12-01
SELECT name,
       CAST((julianday('2026-12-01') - julianday(birthday)) / 365.25 AS INTEGER) AS age
FROM students;

-- Ipinanganak noong 2004
SELECT name FROM students WHERE birthday BETWEEN '2004-01-01' AND '2004-12-31';

-- Ilan ang ipinanganak bawat taon
SELECT strftime('%Y', birthday) AS year, COUNT(*) AS n
FROM students GROUP BY year;
```

| Gusto mo | SQLite | MySQL |
|---|---|---|
| Ngayon | `date('now')`, `datetime('now')` | `CURDATE()`, `NOW()` |
| Kunin ang taon | `strftime('%Y', d)` | `YEAR(d)` |
| Dagdag na araw | `date(d, '+7 days')` | `DATE_ADD(d, INTERVAL 7 DAY)` |
| Pagitan (araw) | `julianday(a) - julianday(b)` | `DATEDIFF(a, b)` |

- Laging i-save sa ISO format (`2026-12-01`, `2026-12-01 14:30:00`), hindi `12/01/26`.
- Mag-ingat sa timezone: ang `'now'` sa SQLite ay **UTC**. Gamitin ang `datetime('now', 'localtime')` para sa oras ng computer.
""",
body_en="""
In SQLite, dates are stored as text in **`YYYY-MM-DD`** (ISO format). Because of that, they sort and compare correctly as text.

```sql
SELECT name, birthday,
       strftime('%Y', birthday)                 AS year,
       strftime('%m', birthday)                 AS month,
       date(birthday, '+18 years')              AS turns_18
FROM students
ORDER BY birthday;
```

```sql
-- Age (approx.) on 2026-12-01
SELECT name,
       CAST((julianday('2026-12-01') - julianday(birthday)) / 365.25 AS INTEGER) AS age
FROM students;

-- Born in 2004
SELECT name FROM students WHERE birthday BETWEEN '2004-01-01' AND '2004-12-31';

-- How many were born each year
SELECT strftime('%Y', birthday) AS year, COUNT(*) AS n
FROM students GROUP BY year;
```

| You want | SQLite | MySQL |
|---|---|---|
| Now | `date('now')`, `datetime('now')` | `CURDATE()`, `NOW()` |
| The year | `strftime('%Y', d)` | `YEAR(d)` |
| Add days | `date(d, '+7 days')` | `DATE_ADD(d, INTERVAL 7 DAY)` |
| Difference (days) | `julianday(a) - julianday(b)` | `DATEDIFF(a, b)` |

- Always store dates in ISO format (`2026-12-01`, `2026-12-01 14:30:00`), not `12/01/26`.
- Watch the timezone: SQLite's `'now'` is **UTC**. Use `datetime('now', 'localtime')` for the computer's local time.
""")),
],

"git": [
("Intermediate", dict(title="git stash: pansamantalang itabi ang trabaho", title_en="git stash: set work aside temporarily",
body="""
Sitwasyon: nasa gitna ka ng feature, tapos may urgent na bug sa `main`. Ayaw mo pang mag-commit ng hindi pa tapos. Dito pumapasok ang **stash**.

```bash
git status                       # may binagong files
git stash push -m "half-done login form"
git status                       # malinis na ulit
git switch main                  # ayusin ang bug, commit, push...
git switch feature/login
git stash list                   # stash@{0}: On feature/login: half-done login form
git stash pop                    # ibalik ang trabaho at alisin sa listahan
```

| Command | Ginagawa |
|---|---|
| `git stash push -m "msg"` | itabi ang changes (tracked files) |
| `git stash push -u` | kasama ang bagong (untracked) files |
| `git stash list` | listahan ng mga itinabi |
| `git stash show -p stash@{1}` | tingnan ang laman |
| `git stash apply` | ibalik pero **iwan** sa listahan |
| `git stash pop` | ibalik at **alisin** sa listahan |
| `git stash drop stash@{1}` | burahin ang isa |

- Puwedeng magka-conflict ang `pop` kung nagbago ang parehong lines; ayusin gaya ng merge conflict. Kapag may conflict, hindi inaalis ang stash — `git stash drop` pagkatapos mong ayusin.
- Pansamantala lang ang stash. Kapag matagal mo nang hindi bibalikan, mas mabuting gumawa ng branch at mag-commit: `git stash branch save-login`.
""",
body_en="""
Scenario: you're in the middle of a feature and an urgent bug shows up on `main`. You don't want to commit unfinished work yet. That's what **stash** is for.

```bash
git status                       # some files are modified
git stash push -m "half-done login form"
git status                       # clean again
git switch main                  # fix the bug, commit, push...
git switch feature/login
git stash list                   # stash@{0}: On feature/login: half-done login form
git stash pop                    # bring the work back and remove it from the list
```

| Command | What it does |
|---|---|
| `git stash push -m "msg"` | set changes aside (tracked files) |
| `git stash push -u` | include new (untracked) files |
| `git stash list` | list what's stashed |
| `git stash show -p stash@{1}` | view the contents |
| `git stash apply` | bring it back but **keep** it in the list |
| `git stash pop` | bring it back and **remove** it from the list |
| `git stash drop stash@{1}` | delete one |

- `pop` can conflict if the same lines changed; resolve it like a merge conflict. On a conflict the stash isn't removed — `git stash drop` after you fix it.
- A stash is temporary. If you won't come back to it soon, make a branch and commit instead: `git stash branch save-login`.
""")),
("Hard", dict(title="Git config, aliases at magandang gawi", title_en="Git config, aliases and good habits",
body="""
### Config na nakakatulong
```bash
git config --global pull.rebase true          # linear na history sa pull
git config --global fetch.prune true          # linisin ang luma at burado nang remote branches
git config --global core.autocrlf input       # (Linux/Mac) iwas problema sa line endings
git config --global init.defaultBranch main
git config --global --list                    # tingnan lahat
```

### Aliases: sariling maikling command
```bash
git config --global alias.st "status -sb"
git config --global alias.lg "log --oneline --graph --decorate --all"
git config --global alias.last "log -1 HEAD --stat"
git config --global alias.undo "reset --soft HEAD~1"

git st        # maikling status
git lg        # magandang graph ng history
git undo      # bawiin ang huling commit, pero iwan ang changes
```

### Mga gawi ng maayos na developer
- **Maliit at madalas na commits.** Isang commit = isang lohikal na pagbabago. Mas madaling i-review, i-revert at i-bisect.
- **Basahin ang diff bago mag-commit**: `git diff --staged`.
- **Huwag mag-commit ng sirang code sa `main`.** Gumawa ng branch para sa bawat feature o fix.
- **Pull bago magsimula** ng araw at bago mag-push.
- **Magandang message**: `Fix total when cart is empty`, hindi `fix`.
- **`.gitignore` muna** bago ang unang commit.
""",
body_en="""
### Helpful config
```bash
git config --global pull.rebase true          # linear history on pull
git config --global fetch.prune true          # clean up remote branches that were deleted
git config --global core.autocrlf input       # (Linux/Mac) avoid line-ending problems
git config --global init.defaultBranch main
git config --global --list                    # see everything
```

### Aliases: your own short commands
```bash
git config --global alias.st "status -sb"
git config --global alias.lg "log --oneline --graph --decorate --all"
git config --global alias.last "log -1 HEAD --stat"
git config --global alias.undo "reset --soft HEAD~1"

git st        # short status
git lg        # a nice graph of the history
git undo      # undo the last commit but keep the changes
```

### Habits of a tidy developer
- **Small, frequent commits.** One commit = one logical change. Easier to review, revert and bisect.
- **Read the diff before committing**: `git diff --staged`.
- **Never commit broken code to `main`.** Make a branch for every feature or fix.
- **Pull before you start** the day and before you push.
- **Good messages**: `Fix total when cart is empty`, not `fix`.
- **`.gitignore` first**, before the first commit.
""")),
],

"java": [
("Intermediate", dict(title="Enums at records", title_en="Enums and records",
body="""
### Enum: fixed na listahan ng values
Kapag may limitadong pagpipilian (araw, status, level), gumamit ng `enum` sa halip na string — nahuhuli ng compiler ang typo.

```java
public class Enums {
    enum Status { PENDING, PAID, SHIPPED, CANCELLED }

    enum Level {
        EASY(1), MEDIUM(2), HARD(3);
        final int points;
        Level(int points) { this.points = points; }
    }

    public static void main(String[] args) {
        Status s = Status.PAID;
        System.out.println(s + " " + s.ordinal());
        switch (s) {
            case PENDING -> System.out.println("Waiting for payment");
            case PAID -> System.out.println("Preparing order");
            default -> System.out.println("Other: " + s);
        }
        for (Level l : Level.values()) System.out.println(l + " = " + l.points);
        System.out.println(Level.valueOf("HARD").points);
    }
}
```

### Record: maikling class para sa data (Java 16+)
```java
import java.util.*;

public class Records {
    record Student(String name, String course, double gpa) {
        Student {                                    // validation
            if (gpa < 1.0 || gpa > 5.0) throw new IllegalArgumentException("bad gpa");
        }
        boolean honors() { return gpa <= 1.75; }
    }

    public static void main(String[] args) {
        var a = new Student("Ana", "BSIT", 1.5);
        System.out.println(a);
        System.out.println(a.name() + " honors? " + a.honors());
        System.out.println(a.equals(new Student("Ana", "BSIT", 1.5)));
        List<Student> list = List.of(a, new Student("Ben", "BSCS", 2.25));
        list.stream().filter(Student::honors).forEach(System.out::println);
    }
}
```
Awtomatikong ginagawa ng `record` ang constructor, getters (`name()`), `equals`, `hashCode` at `toString`. Hindi nababago ang fields nito (immutable).
""",
body_en="""
### Enum: a fixed list of values
When there's a limited set of choices (days, status, level), use an `enum` instead of a string — the compiler catches typos.

```java
public class Enums {
    enum Status { PENDING, PAID, SHIPPED, CANCELLED }

    enum Level {
        EASY(1), MEDIUM(2), HARD(3);
        final int points;
        Level(int points) { this.points = points; }
    }

    public static void main(String[] args) {
        Status s = Status.PAID;
        System.out.println(s + " " + s.ordinal());
        switch (s) {
            case PENDING -> System.out.println("Waiting for payment");
            case PAID -> System.out.println("Preparing order");
            default -> System.out.println("Other: " + s);
        }
        for (Level l : Level.values()) System.out.println(l + " = " + l.points);
        System.out.println(Level.valueOf("HARD").points);
    }
}
```

### Record: a short class for data (Java 16+)
```java
import java.util.*;

public class Records {
    record Student(String name, String course, double gpa) {
        Student {                                    // validation
            if (gpa < 1.0 || gpa > 5.0) throw new IllegalArgumentException("bad gpa");
        }
        boolean honors() { return gpa <= 1.75; }
    }

    public static void main(String[] args) {
        var a = new Student("Ana", "BSIT", 1.5);
        System.out.println(a);
        System.out.println(a.name() + " honors? " + a.honors());
        System.out.println(a.equals(new Student("Ana", "BSIT", 1.5)));
        List<Student> list = List.of(a, new Student("Ben", "BSCS", 2.25));
        list.stream().filter(Student::honors).forEach(System.out::println);
    }
}
```
A `record` automatically generates the constructor, getters (`name()`), `equals`, `hashCode` and `toString`. Its fields can't be changed (immutable).
""")),
("Intermediate", dict(title="Petsa at oras: java.time", title_en="Dates and times: java.time",
body="""
Gamitin ang `java.time` (Java 8+). Iwasan ang lumang `Date` at `Calendar`.

```java
import java.time.*;
import java.time.format.DateTimeFormatter;
import java.time.temporal.ChronoUnit;

public class Dates {
    public static void main(String[] args) {
        LocalDate enroll = LocalDate.of(2026, 6, 15);
        LocalDate due = enroll.plusDays(30).plusMonths(1);
        System.out.println(enroll + " -> " + due);
        System.out.println(enroll.getDayOfWeek() + ", leap year? " + enroll.isLeapYear());

        long days = ChronoUnit.DAYS.between(enroll, LocalDate.of(2026, 12, 25));
        System.out.println(days + " days until Christmas");

        Period age = Period.between(LocalDate.of(2005, 3, 14), LocalDate.of(2026, 12, 1));
        System.out.println("Age: " + age.getYears());

        var fmt = DateTimeFormatter.ofPattern("MMMM d, yyyy");
        System.out.println(enroll.format(fmt));
        System.out.println(LocalDate.parse("2026-02-01").isBefore(enroll));

        LocalTime start = LocalTime.of(7, 30);
        System.out.println(start.plusMinutes(90));
        Duration d = Duration.between(LocalTime.of(8, 0), LocalTime.of(17, 30));
        System.out.println(d.toHours() + "h " + d.toMinutesPart() + "m");
    }
}
```

| Class | Para sa |
|---|---|
| `LocalDate` | petsa lang (birthday, due date) |
| `LocalTime` | oras lang |
| `LocalDateTime` | petsa + oras, walang timezone |
| `ZonedDateTime` | may timezone (`ZoneId.of("Asia/Manila")`) |
| `Period` / `Duration` | haba ng panahon (taon/buwan/araw vs oras/minuto) |

Lahat ng ito ay **immutable**: ang `plusDays()` ay nagbabalik ng bagong object, kaya laging i-assign ang resulta.
""",
body_en="""
Use `java.time` (Java 8+). Avoid the old `Date` and `Calendar`.

```java
import java.time.*;
import java.time.format.DateTimeFormatter;
import java.time.temporal.ChronoUnit;

public class Dates {
    public static void main(String[] args) {
        LocalDate enroll = LocalDate.of(2026, 6, 15);
        LocalDate due = enroll.plusDays(30).plusMonths(1);
        System.out.println(enroll + " -> " + due);
        System.out.println(enroll.getDayOfWeek() + ", leap year? " + enroll.isLeapYear());

        long days = ChronoUnit.DAYS.between(enroll, LocalDate.of(2026, 12, 25));
        System.out.println(days + " days until Christmas");

        Period age = Period.between(LocalDate.of(2005, 3, 14), LocalDate.of(2026, 12, 1));
        System.out.println("Age: " + age.getYears());

        var fmt = DateTimeFormatter.ofPattern("MMMM d, yyyy");
        System.out.println(enroll.format(fmt));
        System.out.println(LocalDate.parse("2026-02-01").isBefore(enroll));

        LocalTime start = LocalTime.of(7, 30);
        System.out.println(start.plusMinutes(90));
        Duration d = Duration.between(LocalTime.of(8, 0), LocalTime.of(17, 30));
        System.out.println(d.toHours() + "h " + d.toMinutesPart() + "m");
    }
}
```

| Class | For |
|---|---|
| `LocalDate` | a date only (birthday, due date) |
| `LocalTime` | a time only |
| `LocalDateTime` | date + time, no timezone |
| `ZonedDateTime` | with a timezone (`ZoneId.of("Asia/Manila")`) |
| `Period` / `Duration` | a length of time (years/months/days vs hours/minutes) |

All of these are **immutable**: `plusDays()` returns a new object, so always assign the result.
""")),
],
}

TIPS = {
"python": {
 "Print, variables at data types": [("tip", "Gumamit ng malinaw na pangalan: `total_price`, hindi `tp` o `x`. Ang code ay mas madalas basahin kaysa isulat.",
   "Use clear names: `total_price`, not `tp` or `x`. Code is read far more often than it's written.")],
 "Lists": [("warn", "Ang `b = a` ay **hindi** kopya — iisang list ang tinuturo nila. Para kopyahin: `b = a.copy()` o `b = a[:]`.",
   "`b = a` is **not** a copy — both names point to the same list. To copy: `b = a.copy()` or `b = a[:]`.")],
 "Error handling (try/except)": [("warn", "Iwasan ang `except:` na walang type, o `except Exception: pass`. Itinatago nito pati ang mga bug mo. Hulihin lang ang error na inaasahan mo (`ValueError`, `FileNotFoundError`).",
   "Avoid a bare `except:` or `except Exception: pass`. It hides your bugs too. Catch only the errors you expect (`ValueError`, `FileNotFoundError`).")],
 "Files at modules": [("tip", "Laging gamitin ang `with open(...) as f:` — kusang isinasara ang file kahit magka-error. At ilagay ang `encoding=\"utf-8\"` para walang problema sa `ñ` at emoji sa Windows.",
   "Always use `with open(...) as f:` — the file closes automatically even on errors. And add `encoding=\"utf-8\"` so `ñ` and emoji work on Windows.")],
},
"sql": {
 "Pagkuha ng data (SELECT, WHERE)": [("tip", "Sa totoong app, iwasan ang `SELECT *`. Pangalanan ang mga column na kailangan mo — mas mabilis, at hindi nasisira ang code kapag nadagdagan ang table.",
   "In a real app, avoid `SELECT *`. Name the columns you need — it's faster, and your code won't break when the table gains columns.")],
 "Pagbabago at pagbura (UPDATE, DELETE)": [("warn", "Bago ang anumang `UPDATE` o `DELETE`, patakbuhin muna ang `SELECT` na may parehong `WHERE`. Kapag tama ang rows na lumabas, saka palitan.",
   "Before any `UPDATE` or `DELETE`, run a `SELECT` with the same `WHERE` first. Only once the right rows come back, change it.")],
 "JOINs: pagsasama ng tables": [("tip", "Gumamit ng maikling alias (`students s`, `courses c`) at laging isulat ang `table.column` kapag may JOIN, para malinaw kung saan galing ang bawat column.",
   "Use short aliases (`students s`, `courses c`) and always write `table.column` in a JOIN, so it's clear where each column comes from.")],
},
"git": {
 "Paggawa ng repository at unang commit": [("tip", "Ugaliing mag-`git status` bago at pagkatapos ng bawat command. Ito ang pinakamabilis na paraan para hindi maligaw.",
   "Make `git status` a habit before and after every command. It's the fastest way not to get lost.")],
 "Pag-undo ng mga pagkakamali": [("warn", "Ang `reset --hard` at `checkout -- file` ay **binubura** ang hindi pa naka-commit na trabaho at walang undo. Kung hindi sigurado, `git stash` muna.",
   "`reset --hard` and `checkout -- file` **delete** uncommitted work, with no undo. If you're unsure, `git stash` first.")],
 "Branches": [("tip", "Pangalanan ang branch ayon sa trabaho: `feature/login`, `fix/cart-total`, `docs/readme`. Madaling makita kung ano ang laman ng bawat isa.",
   "Name branches after the work: `feature/login`, `fix/cart-total`, `docs/readme`. It's easy to see what each one holds.")],
},
"java": {
 "Variables at data types": [("warn", "Ang `int` ay hanggang ~2.1 bilyon lang; lampas diyan, bumabalik ito sa negative (overflow). Gamitin ang `long` para sa malalaking numero at `BigDecimal` para sa pera.",
   "An `int` only goes up to ~2.1 billion; past that it wraps to negative (overflow). Use `long` for big numbers and `BigDecimal` for money.")],
 "Classes at objects": [("tip", "Gawing `private` ang fields at ilabas lang ang kailangan. Mas madaling baguhin ang loob ng class kapag walang ibang code na direktang gumagalaw dito.",
   "Make fields `private` and expose only what's needed. It's much easier to change a class's internals when no other code touches them directly.")],
 "Collections: ArrayList, HashMap, HashSet": [("tip", "I-declare gamit ang interface: `List<String> names = new ArrayList<>();`. Puwede mong palitan ang implementation mamaya nang hindi binabago ang ibang code.",
   "Declare with the interface: `List<String> names = new ArrayList<>();`. You can swap the implementation later without changing other code.")],
},
}
