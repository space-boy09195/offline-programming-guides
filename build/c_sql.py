FILE, LANG, ICON, TITLE = "sql", "sql", "🗄️", "SQL"
TIER = "easy"
BLURB = "Wika ng databases: pag-imbak, paghahanap, at pag-uugnay ng data."

PANES = [
dict(tab="Start Here", lessons=[
dict(title="Ano ang SQL at paano mag-setup offline", body="""
Ang **SQL (Structured Query Language)** ay ginagamit para makipag-usap sa **relational database** — data na nakaayos sa mga **tables** (parang spreadsheet) na magkakaugnay.

```text
students                              enrollments
┌────┬────────┬────────┐              ┌────┬────────────┬───────────┐
│ id │ name   │ course │              │ id │ student_id │ subject   │
├────┼────────┼────────┤              ├────┼────────────┼───────────┤
│ 1  │ Ana    │ BSIT   │◄─────────────│ 1  │ 1          │ Math 101  │
│ 2  │ Ben    │ BSCS   │              │ 2  │ 1          │ Prog 1    │
└────┴────────┴────────┘              └────┴────────────┴───────────┘
  row = isang record    column = isang field
```
**Mga database na puwedeng gamitin offline:**
| Tool | Bakit |
|---|---|
| **SQLite** + *DB Browser for SQLite* | pinakamadali: isang file lang ang database, walang server |
| **XAMPP** (MySQL/MariaDB + phpMyAdmin) | karaniwan sa school projects na may PHP |
| **MySQL Workbench** / **PostgreSQL + pgAdmin** | mas pang-professional |

Mabilis na paraan: may built-in na SQLite ang Python:
```bash
python3 -c "import sqlite3"        # walang error = meron ka
sqlite3 school.db                  # kung naka-install ang sqlite3 CLI
```
> Ang mga example dito ay standard SQL na gumagana sa SQLite at MySQL. Kapag may pagkakaiba, nakasulat ito.
"""),
dict(title="Paano basahin ang SQL at paano mag-isip sa SQL", body="""
```sql
SELECT name, course        -- ANONG columns ang gusto ko
FROM students              -- MULA SA anong table
WHERE course = 'BSIT'      -- ANONG rows lang (filter)
ORDER BY name;             -- PAANO ayusin
```
- Ang SQL keywords ay hindi case-sensitive (`select` = `SELECT`), pero kaugalian na naka-UPPERCASE ang keywords para madaling basahin.
- Ang text ay naka-**single quotes**: `'BSIT'`.
- Nagtatapos ang bawat statement sa `;`.
- Comments: `-- isang linya` at `/* marami */`.

**Ang SQL ay *declarative*:** sinasabi mo kung **ANO** ang gusto mo, hindi kung **PAANO** ito kukunin. Kaya ang paraan ng pag-iisip:
1. **Anong output ang gusto ko?** Iguhit ang result table: anong columns, ilang rows humigit-kumulang.
2. **Saang table(s) galing ang data?** → `FROM` / `JOIN`.
3. **Anong rows ang kasama?** → `WHERE`.
4. **Kailangan bang pagsama-samahin (bawat course, bawat buwan)?** → `GROUP BY` + `COUNT/SUM/AVG`.
5. **Filter sa resulta ng grupo?** → `HAVING`.
6. **Ayos at limit?** → `ORDER BY`, `LIMIT`.

**Pagkakasunod kung paano talaga pinoproseso ng database ang query** (iba sa pagkakasulat!):
`FROM → JOIN → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT`

Kaya hindi mo magagamit sa `WHERE` ang alias na ginawa mo sa `SELECT` — hindi pa ito umiiral sa puntong iyon.
"""),
dict(title="Sample database na gagamitin sa guide", body="""
Lahat ng example sa guide na ito ay pinatakbo sa sample database na ito, kaya **pareho ang makikita mong resulta** kung gagamitin mo rin ito.

**Paano i-setup (SQLite):**
1. Buksan ang **DB Browser for SQLite** → **New Database** → i-save bilang `school.db`.
2. Pumunta sa tab na **Execute SQL**, i-paste ang buong script sa ibaba, at pindutin ang ▶ (Execute all).
3. **Write Changes** (Ctrl+S).

O sa terminal: i-save ang script bilang `sample.sql`, tapos `sqlite3 school.db < sample.sql`.

**MySQL/phpMyAdmin:** gumawa ng database na `school`, buksan ang **SQL** tab, i-paste ang script, pero palitan muna ang `AUTOINCREMENT` ng `AUTO_INCREMENT`.

```sql
-- Sample database na ginagamit ng mga example sa guide na ito
CREATE TABLE courses (
    id    INTEGER PRIMARY KEY,
    code  VARCHAR(10) UNIQUE NOT NULL,
    title VARCHAR(100)
);
CREATE TABLE students (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    name       VARCHAR(100) NOT NULL,
    email      VARCHAR(150) UNIQUE,
    course     VARCHAR(20) DEFAULT 'BSIT',
    course_id  INTEGER REFERENCES courses(id),
    gpa        DECIMAL(3,2),
    birthday   DATE,
    phone      VARCHAR(15),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE subjects (
    id    INTEGER PRIMARY KEY,
    code  VARCHAR(20) NOT NULL,
    units INTEGER DEFAULT 3
);
CREATE TABLE enrollments (
    student_id INTEGER REFERENCES students(id),
    subject_id INTEGER REFERENCES subjects(id),
    grade      DECIMAL(3,2),
    PRIMARY KEY (student_id, subject_id)
);
CREATE TABLE accounts (
    id      INTEGER PRIMARY KEY,
    owner   VARCHAR(100),
    balance DECIMAL(10,2)
);

INSERT INTO courses (id, code, title) VALUES
    (1, 'BSIT', 'BS Information Technology'),
    (2, 'BSCS', 'BS Computer Science'),
    (3, 'BSIS', 'BS Information Systems');

INSERT INTO students (name, email, course, course_id, gpa, birthday, phone) VALUES
    ('Ana Santos',  'ana@mail.com', 'BSIT', 1, 1.50, '2005-03-14', '09171234567'),
    ('Ben Reyes',   'ben@mail.com', 'BSCS', 2, 2.25, '2004-11-02', NULL),
    ('Cy Garcia',   'cy@mail.com',  'BSIT', 1, 1.75, '2005-07-21', '09181112222'),
    ('Di Mendoza',  'di@mail.com',  'BSIS', 3, 2.00, '2004-01-30', NULL),
    ('Eli Cruz',    'eli@gmail.com','BSIT', NULL, 3.25, '2005-09-09', '09199998888');

INSERT INTO subjects (id, code, units) VALUES
    (1, 'Math 101', 3), (2, 'Prog 1', 3), (3, 'Web Dev', 3);

INSERT INTO enrollments (student_id, subject_id, grade) VALUES
    (1, 1, 1.25), (1, 2, 1.50), (2, 1, 2.50), (3, 2, 1.75), (3, 3, 2.00), (4, 1, 2.00);

INSERT INTO accounts (id, owner, balance) VALUES (1, 'Ana', 1000), (2, 'Ben', 500);
```

> Kung masira mo ang data habang nag-e-experiment, burahin lang ang `school.db` at ulitin ang setup. Iyan ang ganda ng sample database — walang mawawala.
"""),
]),

dict(tab="Easy", lessons=[
dict(title="Paggawa ng table (CREATE TABLE) at data types", body="""
```sql
CREATE TABLE students (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,   -- MySQL: INT PRIMARY KEY AUTO_INCREMENT
    name        VARCHAR(100) NOT NULL,
    email       VARCHAR(150) UNIQUE,
    course      VARCHAR(20)  DEFAULT 'BSIT',
    gpa         DECIMAL(3,2),
    birthday    DATE,
    created_at  DATETIME DEFAULT CURRENT_TIMESTAMP
);
```
| Type | Para sa |
|---|---|
| `INT` / `INTEGER` | buong numero |
| `DECIMAL(p,s)` | eksaktong decimal (pera, grades) — `DECIMAL(10,2)` = hanggang 99999999.99 |
| `FLOAT` / `REAL` | approximate decimal (scientific) |
| `VARCHAR(n)` | text na may max length |
| `TEXT` | mahabang text |
| `DATE` / `DATETIME` | petsa / petsa at oras (`'2026-12-01'`) |
| `BOOLEAN` | true/false (sa MySQL ay `TINYINT(1)`) |

**Constraints (rules ng data):**
| Constraint | Ibig sabihin |
|---|---|
| `PRIMARY KEY` | natatanging ID ng bawat row |
| `NOT NULL` | bawal walang laman |
| `UNIQUE` | bawal ang duplicate |
| `DEFAULT x` | value kapag hindi binigay |
| `CHECK (gpa BETWEEN 1 AND 5)` | dapat totoo ang condition |
| `FOREIGN KEY` | dapat umiiral sa ibang table (makikita sa Relationships) |

```sql
DROP TABLE IF EXISTS old_table;          -- burahin ang buong table
ALTER TABLE students ADD COLUMN address VARCHAR(200);
```
"""),
dict(title="Paglalagay ng data (INSERT)", body="""
```sql
INSERT INTO students (name, email, course, gpa)
VALUES ('Ana Santos', 'ana@mail.com', 'BSIT', 1.50);

-- Maraming rows nang sabay
INSERT INTO students (name, email, course, gpa) VALUES
    ('Ben Reyes',  'ben@mail.com', 'BSCS', 2.25),
    ('Cy Garcia',  'cy@mail.com',  'BSIT', 1.75),
    ('Di Mendoza', 'di@mail.com',  'BSIS', 2.00);
```
- Ilista ang columns para malinaw at hindi masira kapag nagdagdag ng column sa table.
- Ang `id` ay kusang napupunan dahil sa AUTOINCREMENT.
- Ang hindi nabanggit na columns ay magiging `DEFAULT` o `NULL`.
"""),
dict(title="Pagkuha ng data (SELECT, WHERE)", body="""
```sql
SELECT * FROM students;                         -- lahat ng columns (ok sa pag-explore)
SELECT name, gpa FROM students;                 -- piling columns
SELECT name AS student_name, gpa * 10 AS score  -- alias at expressions
FROM students;
SELECT DISTINCT course FROM students;           -- walang duplicate
```
**WHERE — pag-filter ng rows:**
```sql
SELECT * FROM students WHERE course = 'BSIT';
SELECT * FROM students WHERE gpa <= 1.75;
SELECT * FROM students WHERE course = 'BSIT' AND gpa <= 2.0;
SELECT * FROM students WHERE course = 'BSIT' OR course = 'BSCS';
SELECT * FROM students WHERE course IN ('BSIT', 'BSCS');      -- mas maikli
SELECT * FROM students WHERE gpa BETWEEN 1.0 AND 2.0;         -- kasama ang dulo
SELECT * FROM students WHERE name LIKE 'A%';                   -- nagsisimula sa A
SELECT * FROM students WHERE email LIKE '%@gmail.com';         -- nagtatapos sa
SELECT * FROM students WHERE name LIKE '_e%';                  -- pangalawang letra ay e
SELECT * FROM students WHERE phone IS NULL;                    -- walang laman
SELECT * FROM students WHERE phone IS NOT NULL;
```
| Operator | Ibig sabihin |
|---|---|
| `= <> != < > <= >=` | paghahambing |
| `AND OR NOT` | pagsasama ng conditions |
| `LIKE` | pattern: `%` = kahit ilang characters, `_` = isang character |
| `IN (...)` | kasama sa listahan |
| `BETWEEN a AND b` | nasa range |
| `IS NULL` | walang value (**hindi** `= NULL`) |

> Ang `NULL` ay "hindi alam", hindi zero at hindi empty string. Kaya ang `phone = NULL` ay laging hindi totoo — gamitin ang `IS NULL`.
"""),
dict(title="Pag-aayos at paglilimita (ORDER BY, LIMIT)", body="""
```sql
SELECT name, gpa FROM students ORDER BY gpa;             -- ascending (default)
SELECT name, gpa FROM students ORDER BY gpa DESC;        -- descending
SELECT * FROM students ORDER BY course, name;            -- una ayon sa course, tapos name
SELECT * FROM students ORDER BY gpa LIMIT 3;             -- top 3 (pinakamababang GPA = pinakamagaling)
SELECT * FROM students ORDER BY id LIMIT 10 OFFSET 20;   -- page 3 kung 10 kada page (pagination)
```
(SQL Server: `SELECT TOP 3 ...` ang katumbas ng `LIMIT`.)
"""),
dict(title="Pagbabago at pagbura (UPDATE, DELETE)", body="""
```sql
UPDATE students
SET gpa = 1.25, course = 'BSCS'
WHERE id = 3;

UPDATE students SET gpa = gpa - 0.25 WHERE course = 'BSIT';   -- base sa lumang value

DELETE FROM students WHERE id = 4;
```
> ⚠️ **Ang `UPDATE` o `DELETE` na walang `WHERE` ay tatama sa LAHAT ng rows.**
> Ugali ng mga pro: isulat muna bilang `SELECT` gamit ang parehong `WHERE`, tingnan kung tama ang rows, saka palitan ng `UPDATE`/`DELETE`.
```sql
SELECT * FROM students WHERE course = 'BSIS';   -- 1. tingnan muna
DELETE FROM students WHERE course = 'BSIS';     -- 2. saka burahin
```
"""),
]),

dict(tab="Intermediate", lessons=[
dict(title="Aggregate functions at GROUP BY", body="""
Ang aggregate functions ay nagbubuod ng maraming rows sa isang value.
```sql
SELECT COUNT(*) FROM students;                       -- ilan lahat
SELECT COUNT(phone) FROM students;                   -- ilan ang may phone (hindi binibilang ang NULL)
SELECT AVG(gpa), MIN(gpa), MAX(gpa), SUM(gpa) FROM students;
SELECT ROUND(AVG(gpa), 2) AS avg_gpa FROM students;
```
**GROUP BY — buod kada grupo:**
```sql
SELECT course, COUNT(*) AS total, ROUND(AVG(gpa), 2) AS avg_gpa
FROM students
GROUP BY course
ORDER BY total DESC;
```
```text
course | total | avg_gpa
BSIT   |   2   |  1.63
BSCS   |   1   |  2.25
```
**HAVING — filter pagkatapos mag-group** (ang `WHERE` ay bago mag-group):
```sql
SELECT course, COUNT(*) AS total
FROM students
WHERE gpa IS NOT NULL          -- filter ng rows
GROUP BY course
HAVING COUNT(*) >= 2;          -- filter ng grupo
```
> **Rule:** bawat column sa `SELECT` na hindi naka-aggregate (`COUNT`, `AVG`...) ay dapat nasa `GROUP BY`.
"""),
dict(title="Relationships, primary keys at foreign keys", body="""
Hindi inilalagay ang lahat sa iisang table. Hinahati ito para walang paulit-ulit na data, at pinag-uugnay gamit ang **keys**.

| Relationship | Halimbawa | Paano gawin |
|---|---|---|
| One-to-many | isang course → maraming students | foreign key sa "many" side (`students.course_id`) |
| Many-to-many | maraming students ↔ maraming subjects | **junction table** (`enrollments`) na may dalawang foreign key |
| One-to-one | isang user → isang profile | foreign key na `UNIQUE` |

```sql
CREATE TABLE courses (
    id    INTEGER PRIMARY KEY,
    code  VARCHAR(10) UNIQUE NOT NULL,
    title VARCHAR(100)
);

CREATE TABLE students (
    id        INTEGER PRIMARY KEY,
    name      VARCHAR(100) NOT NULL,
    course_id INTEGER,
    FOREIGN KEY (course_id) REFERENCES courses(id)
);

CREATE TABLE subjects (
    id    INTEGER PRIMARY KEY,
    code  VARCHAR(20) NOT NULL,
    units INTEGER DEFAULT 3
);

CREATE TABLE enrollments (                  -- many-to-many
    student_id INTEGER,
    subject_id INTEGER,
    grade      DECIMAL(3,2),
    PRIMARY KEY (student_id, subject_id),   -- composite key: walang dobleng enrollment
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
    FOREIGN KEY (subject_id) REFERENCES subjects(id)
);
```
`ON DELETE CASCADE` — kapag binura ang student, kusang mabubura ang enrollments niya.
(Sa SQLite, i-on ang foreign keys gamit ang `PRAGMA foreign_keys = ON;`.)
"""),
dict(title="JOINs: pagsasama ng tables", body="""
```sql
-- INNER JOIN: rows na may tugma sa DALAWANG table lang
SELECT s.name, c.code
FROM students AS s
INNER JOIN courses AS c ON s.course_id = c.id;

-- LEFT JOIN: LAHAT ng students, kahit walang course (NULL ang c.code)
SELECT s.name, c.code
FROM students s
LEFT JOIN courses c ON s.course_id = c.id;

-- Hanapin ang WALANG tugma (students na walang course)
SELECT s.name
FROM students s
LEFT JOIN courses c ON s.course_id = c.id
WHERE c.id IS NULL;

-- Tatlong table: pangalan, subject at grade
SELECT s.name, sub.code, e.grade
FROM enrollments e
JOIN students s   ON e.student_id = s.id
JOIN subjects sub ON e.subject_id = sub.id
ORDER BY s.name;
```
```text
INNER JOIN         LEFT JOIN          RIGHT JOIN         FULL OUTER JOIN
  A ∩ B            lahat ng A         lahat ng B         lahat ng A at B
  (gitna lang)     + tugma sa B       + tugma sa A
```
**Paano mag-isip sa JOIN:** *"Anong column ang nagdudugtong sa dalawang table?"* Halos lagi ito ay `foreign_key = primary_key`. Gumamit ng maikling alias (`s`, `c`) para hindi humaba ang query.
"""),
dict(title="Subqueries at CASE", body="""
**Subquery** — query sa loob ng query.
```sql
-- Students na mas magaling sa average (mas mababang GPA)
SELECT name, gpa FROM students
WHERE gpa < (SELECT AVG(gpa) FROM students);

-- Students na naka-enroll sa Math 101
SELECT name FROM students
WHERE id IN (
    SELECT student_id FROM enrollments e
    JOIN subjects sub ON e.subject_id = sub.id
    WHERE sub.code = 'Math 101'
);

-- EXISTS: may kahit isang enrollment ba?
SELECT name FROM students s
WHERE EXISTS (SELECT 1 FROM enrollments e WHERE e.student_id = s.id);
```
**CASE** — parang if/else sa loob ng SQL:
```sql
SELECT name, gpa,
    CASE
        WHEN gpa <= 1.50 THEN 'Excellent'
        WHEN gpa <= 2.50 THEN 'Good'
        WHEN gpa <= 3.00 THEN 'Passed'
        ELSE 'Failed'
    END AS remark
FROM students;
```
"""),
dict(title="Mga madalas na functions", body="""
```sql
-- Text
SELECT UPPER(name), LOWER(email), LENGTH(name) FROM students;
SELECT name || ' (' || course || ')' FROM students;     -- SQLite/PostgreSQL concat
SELECT CONCAT(name, ' (', course, ')') FROM students;   -- MySQL concat
SELECT TRIM('  hi  '), REPLACE(email, '@mail.com', '@school.edu') FROM students;
SELECT SUBSTR(name, 1, 3) FROM students;                -- unang 3 letra

-- Numbers
SELECT ROUND(3.14159, 2), ABS(-5), 10 % 3;

-- NULL handling
SELECT name, COALESCE(phone, 'walang phone') FROM students;   -- unang hindi NULL

-- Dates (SQLite)
SELECT DATE('now'), DATE('now', '-7 days'), STRFTIME('%Y', birthday) FROM students;
-- Dates (MySQL)
SELECT CURDATE(), DATE_SUB(CURDATE(), INTERVAL 7 DAY), YEAR(birthday) FROM students;
```
"""),
]),

dict(tab="Hard", lessons=[
dict(title="Normalization: paano magdisenyo ng database", body="""
Ang **normalization** ay paghahati ng data sa tamang tables para walang paulit-ulit at walang inconsistent na data.

**Masamang design:**
```text
orders
| id | customer | customer_phone | items                  |
| 1  | Ana      | 0917...        | Pen, Notebook, Bag     |   <- maraming value sa isang cell
| 2  | Ana      | 0918...        | Pen                    |   <- ibang phone? alin ang tama?
```
**1NF** — isang value lang kada cell, walang paulit-ulit na column groups.
**2NF** — bawat column ay nakadepende sa *buong* primary key (mahalaga kapag composite key).
**3NF** — walang column na nakadepende sa ibang non-key column (hal. `customer_phone` ay nakadepende sa customer, hindi sa order).

**Maayos na design:**
```text
customers(id, name, phone)
products(id, name, price)
orders(id, customer_id → customers, order_date)
order_items(order_id → orders, product_id → products, qty, price_at_purchase)
```
**Proseso ng pagdidisenyo:**
1. Ilista ang mga **nouns** sa system (customer, order, product) → candidate tables.
2. Ilista ang attributes ng bawat isa → columns.
3. Tukuyin ang relationships (1-to-many? many-to-many?) → foreign keys / junction tables.
4. Iguhit ang **ERD** (Entity Relationship Diagram) bago mag-`CREATE TABLE`.
5. Subukan: *"Kung magbago ang phone ng customer, ilang rows ang kailangang baguhin?"* Dapat **isa** lang.
"""),
dict(title="Indexes at performance", body="""
Ang **index** ay parang index sa dulo ng libro — mabilis na hanapin ang rows nang hindi binabasa ang buong table.
```sql
CREATE INDEX idx_students_name ON students(name);
CREATE UNIQUE INDEX idx_students_email ON students(email);
CREATE INDEX idx_enroll_student ON enrollments(student_id, subject_id);   -- composite
DROP INDEX idx_students_name;
```
**Kailan maglalagay ng index:** columns na madalas sa `WHERE`, `JOIN ... ON`, at `ORDER BY`. Ang primary keys ay may index na awtomatiko.

**Trade-off:** mas mabilis ang `SELECT`, pero mas mabagal nang kaunti ang `INSERT/UPDATE/DELETE` at gumagamit ng storage.

**Tingnan kung paano tatakbo ang query:**
```sql
EXPLAIN QUERY PLAN SELECT * FROM students WHERE name = 'Ana';   -- SQLite
EXPLAIN SELECT * FROM students WHERE name = 'Ana';              -- MySQL
```
Kapag nakita mong "SCAN" (binabasa lahat) sa malaking table, kandidato iyon para sa index.

**Mga tip:** iwasan ang `SELECT *` sa production; ang `WHERE LOWER(name) = 'ana'` ay hindi makakagamit ng index sa `name`; ang `LIKE '%ana'` (may `%` sa simula) ay hindi rin.
"""),
dict(title="Transactions", body="""
Ang **transaction** ay grupo ng statements na **lahat-o-wala**: kung may isang pumalya, ibabalik sa dati ang lahat.
```sql
BEGIN TRANSACTION;                 -- MySQL: START TRANSACTION;

UPDATE accounts SET balance = balance - 500 WHERE id = 1;
UPDATE accounts SET balance = balance + 500 WHERE id = 2;

COMMIT;        -- i-save ang lahat
-- o kung may mali:
ROLLBACK;      -- ibalik sa dati
```
**ACID** — mga pangako ng transaction:
| | Ibig sabihin |
|---|---|
| **A**tomicity | lahat o wala |
| **C**onsistency | sumusunod sa lahat ng rules/constraints |
| **I**solation | hindi nagbabanggaan ang sabay-sabay na transactions |
| **D**urability | kapag na-commit, permanente na kahit mag-brownout |

Gamitin ito sa pera, inventory, enrollment — anumang operasyon na maraming hakbang.
"""),
dict(title="Views, window functions at CTEs", body="""
**View** — naka-save na query na parang table:
```sql
CREATE VIEW student_report AS
SELECT s.name, c.code AS course, ROUND(AVG(e.grade), 2) AS gwa
FROM students s
JOIN courses c ON s.course_id = c.id
LEFT JOIN enrollments e ON e.student_id = s.id
GROUP BY s.id, s.name, c.code;

SELECT * FROM student_report WHERE gwa <= 1.75;
```
**CTE (WITH)** — pangalanan ang subquery para mas madaling basahin:
```sql
WITH course_avg AS (
    SELECT course_id, AVG(gpa) AS avg_gpa FROM students GROUP BY course_id
)
SELECT s.name, s.gpa, ca.avg_gpa
FROM students s
JOIN course_avg ca ON s.course_id = ca.course_id
WHERE s.gpa < ca.avg_gpa;
```
**Window functions** — kalkulasyon sa bawat row habang tinitingnan ang ibang rows (MySQL 8+, SQLite 3.25+):
```sql
SELECT name, course_id, gpa,
    RANK() OVER (PARTITION BY course_id ORDER BY gpa) AS rank_in_course,
    AVG(gpa) OVER (PARTITION BY course_id)            AS course_avg
FROM students;
```
Hindi tulad ng `GROUP BY`, hindi nito pinagsasama ang rows — nananatili ang bawat student pero may dagdag na impormasyon.
"""),
dict(title="Security: SQL injection at users", body="""
**SQL injection** — kapag idinikit ang input ng user nang direkta sa query:
```text
Input ng user:   ' OR '1'='1
Query na nabuo:  SELECT * FROM users WHERE username = '' OR '1'='1' AND ...
                 -> babalik ang LAHAT ng users; makakapag-login nang walang password
```
**Solusyon: prepared statements / parameterized queries** — hiwalay ang SQL at ang data. Ganito sa Python at PHP:
```python
cur.execute("SELECT * FROM users WHERE username = ?", (username,))
```
```php
$stmt = $pdo->prepare("SELECT * FROM users WHERE username = ?");
$stmt->execute([$username]);
```
**Iba pang security practices:**
- Huwag mag-imbak ng plain-text passwords — i-hash (hal. `password_hash()` sa PHP, bcrypt).
- Gumawa ng hiwalay na database user para sa app na may **pinakakaunting permissions** na kailangan:
```sql
-- MySQL
CREATE USER 'appuser'@'localhost' IDENTIFIED BY 'malakas_na_password';
GRANT SELECT, INSERT, UPDATE ON school.* TO 'appuser'@'localhost';
REVOKE UPDATE ON school.* FROM 'appuser'@'localhost';
```
- Regular na **backups** (`mysqldump school > backup.sql`, o kopyahin lang ang `.db` file sa SQLite).
"""),
dict(title="Susunod na hakbang: mga database na puwede mong idisenyo", body="""
1. **Library system** — books, authors (many-to-many), members, loans na may due date.
2. **Sari-sari store / POS** — products, sales, sale_items; report ng benta kada araw at top-selling products.
3. **Enrollment system** — students, courses, subjects, sections, enrollments, grades; compute ng GWA gamit ang view.
4. **Fleet/vehicle tracker** — vehicles, drivers, trips, maintenance logs; ilang trips kada driver ngayong buwan.
5. **Personal expense tracker** — categories, expenses; buwanang buod gamit ang `GROUP BY` at date functions.

Sa bawat isa: ERD sa papel → `CREATE TABLE` → sample `INSERT`s → isulat ang 10 tanong na gusto mong sagutin, at sagutin ang bawat isa gamit ang query.

Pagkatapos: ikonekta ang database sa **PHP** o **Python** para makagawa ng totoong app.
"""),
]),

dict(tab="Cheat Sheet", lessons=[
dict(title="SQL quick reference", cheat=True, body="""
| Syntax | Gamit |
|---|---|
| `CREATE TABLE t (id INTEGER PRIMARY KEY, ...)` | gumawa ng table |
| `ALTER TABLE t ADD COLUMN c TYPE` | dagdag column |
| `DROP TABLE IF EXISTS t` | burahin ang table |
| `INSERT INTO t (a, b) VALUES (1, 'x')` | dagdag row |
| `SELECT a, b FROM t WHERE ... ORDER BY ... LIMIT n` | kunin ang data |
| `SELECT DISTINCT a FROM t` | walang duplicate |
| `UPDATE t SET a = 1 WHERE id = 5` | baguhin (huwag kalimutan ang WHERE!) |
| `DELETE FROM t WHERE id = 5` | burahin (huwag kalimutan ang WHERE!) |
| `= <> < > IN BETWEEN LIKE IS NULL` | conditions |
| `% _` | LIKE wildcards |
| `COUNT SUM AVG MIN MAX` | aggregates |
| `GROUP BY a HAVING COUNT(*) > 1` | grupo at filter ng grupo |
| `JOIN t2 ON t1.fk = t2.id` | inner join |
| `LEFT JOIN` | lahat sa kaliwa |
| `WHERE x IN (SELECT ...)` | subquery |
| `CASE WHEN ... THEN ... ELSE ... END` | if/else |
| `COALESCE(a, 'default')` | palitan ang NULL |
| `FOREIGN KEY (a) REFERENCES t(id)` | relationship |
| `CREATE INDEX idx ON t(col)` | index |
| `BEGIN; ... COMMIT; / ROLLBACK;` | transaction |
| `CREATE VIEW v AS SELECT ...` | view |
| `WITH x AS (SELECT ...) SELECT ...` | CTE |
| `RANK() OVER (PARTITION BY a ORDER BY b)` | window function |
"""),
]),
]
