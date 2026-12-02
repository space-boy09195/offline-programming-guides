"""Real-world sections for Python, Java, Linux, C, C++."""

EXTRA = {}

EXTRA["python"] = [
dict(title="pip, virtual environments at requirements.txt", body="""
**pip** ang nag-i-install ng packages mula sa PyPI. **Virtual environment (venv)** — hiwalay na lalagyan ng packages kada project para hindi magbanggaan ang versions.
```bash
python3 -m venv .venv                    # gumawa (isang beses kada project)
source .venv/bin/activate                # Linux/Mac
.venv\\Scripts\\activate                   # Windows (PowerShell/cmd)
pip install requests flask               # (kailangan ng internet)
pip list
pip freeze > requirements.txt            # i-save ang listahan ng packages
pip install -r requirements.txt          # i-install sa ibang computer
deactivate
```
**Offline install:** habang may internet, i-download ang packages:
```bash
pip download -r requirements.txt -d wheels/
# sa offline na computer:
pip install --no-index --find-links wheels/ -r requirements.txt
```
> Idagdag ang `.venv/` sa `.gitignore`; ang `requirements.txt` ang i-commit.
"""),
dict(title="Regex at datetime", body="""
**Regular expressions (`re`):**
```python
import re
phone = re.compile(r"^09\\d{9}$")
print(bool(phone.match("09171234567")))                 # True

text = "Ana: 0917-123-4567, Ben: 0918-765-4321"
print(re.findall(r"\\d{4}-\\d{3}-\\d{4}", text))         # lahat ng tugma
m = re.search(r"STU-(\\d+)", "ID: STU-0042")
print(m.group(1))                                       # 0042
print(re.sub(r"\\s+", " ", "sobrang   daming    space")) # palitan
print(re.split(r"[,;]\\s*", "a, b;c"))                   # ['a', 'b', 'c']
```
Gumamit ng raw string `r"..."` para hindi na kailangang i-double ang backslash. (May buong section tungkol dito: **Regular expressions (re)**, sa Mas malalim na bahagi ng guide na ito.)

**datetime:**
```python
from datetime import datetime, date, timedelta
now = datetime.now()
d = date(2026, 12, 1)
print(now.strftime("%B %d, %Y %I:%M %p"))     # December 01, 2026 09:30 PM
deadline = d + timedelta(days=7)
print((deadline - d).days)                    # 7
parsed = datetime.strptime("2026-12-01 14:30", "%Y-%m-%d %H:%M")
print(d.weekday())                            # 0 = Monday
print(d.isoformat())                          # '2026-12-01'
```
| Code | Ibig sabihin |
|---|---|
| `%Y %m %d` | 2026, 12, 01 |
| `%H:%M:%S` | 24-hour time |
| `%I %p` | 12-hour + AM/PM |
| `%B %b %A` | December, Dec, Tuesday |
"""),
dict(title="GUI apps gamit ang Tkinter", body="""
Kasama na ang **Tkinter** sa Python — walang kailangang i-install.
```python
import tkinter as tk
from tkinter import ttk, messagebox

def add_item():
    name = entry.get().strip()
    if not name:
        messagebox.showwarning("Oops", "Walang laman")
        return
    listbox.insert(tk.END, name)
    entry.delete(0, tk.END)

def delete_item():
    for i in reversed(listbox.curselection()):
        listbox.delete(i)

root = tk.Tk()
root.title("To-do")
root.geometry("320x360")

frame = ttk.Frame(root, padding=12)
frame.pack(fill="both", expand=True)

entry = ttk.Entry(frame)
entry.grid(row=0, column=0, sticky="ew", padx=(0, 6))
entry.bind("<Return>", lambda e: add_item())
ttk.Button(frame, text="Add", command=add_item).grid(row=0, column=1)

listbox = tk.Listbox(frame, height=12)
listbox.grid(row=1, column=0, columnspan=2, sticky="nsew", pady=8)
ttk.Button(frame, text="Delete selected", command=delete_item).grid(row=2, column=0, columnspan=2, sticky="ew")

frame.columnconfigure(0, weight=1)
frame.rowconfigure(1, weight=1)
root.mainloop()
```
**Mga konsepto:** *widgets* (Label, Entry, Button, Listbox, ttk.Treeview para sa tables), *layout managers* (`pack`, `grid`, `place` — huwag paghaluin sa iisang container), *event loop* (`mainloop()`), *callbacks* (`command=`).

Iba pang GUI options: **CustomTkinter** (modern na itsura), **PySide6/PyQt** (mas malakas), **Kivy** (mobile).
"""),
dict(title="Web apps gamit ang Flask", body="""
```bash
pip install flask
```
```python
# app.py
from flask import Flask, render_template, request, redirect, url_for, jsonify
import sqlite3

app = Flask(__name__)

def db():
    con = sqlite3.connect("school.db")
    con.row_factory = sqlite3.Row
    return con

@app.route("/")
def index():
    with db() as con:
        students = con.execute("SELECT * FROM students ORDER BY name").fetchall()
    return render_template("index.html", students=students)

@app.route("/add", methods=["POST"])
def add():
    name = request.form.get("name", "").strip()
    if name:
        with db() as con:
            con.execute("INSERT INTO students (name) VALUES (?)", (name,))
    return redirect(url_for("index"))

@app.route("/api/students")
def api_students():
    with db() as con:
        return jsonify([dict(r) for r in con.execute("SELECT id, name FROM students")])

if __name__ == "__main__":
    with db() as con:
        con.execute("CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY, name TEXT NOT NULL)")
    app.run(debug=True)          # http://127.0.0.1:5000
```
```html
<!-- templates/index.html (Jinja2 template; awtomatikong naka-escape ang {{ }}) -->
<h1>Students</h1>
<form method="post" action="/add">
    <input name="name" required> <button>Add</button>
</form>
<ul>
    {% for s in students %}
        <li>{{ s.name }}</li>
    {% else %}
        <li>Wala pa.</li>
    {% endfor %}
</ul>
```
**Django** — mas malaking framework na may built-in na admin panel, ORM at auth (`pip install django`, `django-admin startproject mysite`). **FastAPI** — moderno at mabilis para sa APIs.
"""),
dict(title="Data analysis: pandas at matplotlib", body="""
```bash
pip install pandas matplotlib openpyxl
```
```python
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("grades.csv")           # o pd.read_excel("grades.xlsx")
print(df.head())                         # unang 5 rows
print(df.info())                         # columns at types
print(df.describe())                     # mean, min, max, atbp.

passed = df[df["grade"] >= 75]                             # filter
df["remark"] = df["grade"].apply(lambda g: "Passed" if g >= 75 else "Failed")
by_course = df.groupby("course")["grade"].agg(["count", "mean", "max"])
print(by_course.sort_values("mean", ascending=False))

df.to_csv("report.csv", index=False)
df.to_excel("report.xlsx", index=False)

by_course["mean"].plot(kind="bar", title="Average grade per course")
plt.ylabel("Grade")
plt.tight_layout()
plt.savefig("chart.png")                # o plt.show()
```
Ang pandas ay parang SQL + Excel sa Python: `df[cond]` ≈ `WHERE`, `groupby` ≈ `GROUP BY`, `merge` ≈ `JOIN`.
"""),
dict(title="Testing gamit ang pytest at debugging", body="""
```bash
pip install pytest
```
```python
# grades.py
def remark(gpa: float) -> str:
    if not 1.0 <= gpa <= 5.0:
        raise ValueError("invalid gpa")
    return "Passed" if gpa <= 3.0 else "Failed"
```
```python
# test_grades.py
import pytest
from grades import remark

def test_passed():
    assert remark(1.5) == "Passed"

def test_failed():
    assert remark(5.0) == "Failed"

@pytest.mark.parametrize("gpa", [0.5, 6, -1])
def test_invalid(gpa):
    with pytest.raises(ValueError):
        remark(gpa)
```
```bash
pytest -v
```
**Debugging:**
- `breakpoint()` sa code → hihinto at magbubukas ng `pdb`: `n` (next), `s` (step into), `p var` (print), `c` (continue), `q` (quit).
- VS Code: i-click ang gilid ng line number para sa breakpoint, tapos **Run → Start Debugging** (F5).
- `logging` imbes na `print` sa malalaking program:
```python
import logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logging.info("Loaded %d students", 42)
```
"""),
dict(title="Pag-package at pag-share ng Python program", body="""
**Command-line arguments gamit ang `argparse`:**
```python
import argparse
p = argparse.ArgumentParser(description="Grade report")
p.add_argument("file")
p.add_argument("--min", type=float, default=75)
args = p.parse_args()
print(args.file, args.min)          # python report.py grades.csv --min 80
```
**Gawing `.exe` (Windows) gamit ang PyInstaller:**
```bash
pip install pyinstaller
pyinstaller --onefile --windowed app.py      # --windowed = walang console (para sa GUI)
# resulta: dist/app.exe
```
**Project structure:**
```text
my_app/
├── .venv/              (hindi naka-commit)
├── app/
│   ├── __init__.py
│   ├── models.py
│   └── services.py
├── tests/
│   └── test_services.py
├── main.py
├── requirements.txt
└── README.md
```
Ang `if __name__ == "__main__":` ay nagsasabing "patakbuhin lang ito kapag direktang pinatakbo ang file, hindi kapag ini-import".
"""),
]

EXTRA["java"] = [
dict(title="Database gamit ang JDBC", body="""
Kailangan ng **JDBC driver** (`.jar`) ng database: MySQL Connector/J, o `sqlite-jdbc`. I-download habang may internet at idagdag sa classpath (o gamitin ang Maven — sunod na section).
```java
import java.sql.*;
import java.util.*;

public class StudentDao {
    private static final String URL = "jdbc:mysql://localhost:3306/school";   // o "jdbc:sqlite:school.db"
    private static final String USER = "root", PASS = "";

    private Connection connect() throws SQLException {
        return DriverManager.getConnection(URL, USER, PASS);
    }

    public void add(String name, String course) throws SQLException {
        String sql = "INSERT INTO students (name, course) VALUES (?, ?)";
        try (Connection c = connect(); PreparedStatement ps = c.prepareStatement(sql)) {
            ps.setString(1, name);
            ps.setString(2, course);
            ps.executeUpdate();
        }
    }

    public List<String> findByCourse(String course) throws SQLException {
        List<String> names = new ArrayList<>();
        String sql = "SELECT name FROM students WHERE course = ? ORDER BY name";
        try (Connection c = connect(); PreparedStatement ps = c.prepareStatement(sql)) {
            ps.setString(1, course);
            try (ResultSet rs = ps.executeQuery()) {
                while (rs.next()) names.add(rs.getString("name"));
            }
        }
        return names;
    }

    public void transfer(int from, int to, double amt) throws SQLException {
        try (Connection c = connect()) {
            c.setAutoCommit(false);                       // transaction
            try (PreparedStatement a = c.prepareStatement("UPDATE accounts SET balance = balance - ? WHERE id = ?");
                 PreparedStatement b = c.prepareStatement("UPDATE accounts SET balance = balance + ? WHERE id = ?")) {
                a.setDouble(1, amt); a.setInt(2, from); a.executeUpdate();
                b.setDouble(1, amt); b.setInt(2, to);   b.executeUpdate();
                c.commit();
            } catch (SQLException e) {
                c.rollback();
                throw e;
            }
        }
    }
}
```
```bash
javac StudentDao.java Main.java
java -cp ".:mysql-connector-j.jar" Main      # Windows: gamitin ang ; imbes na :
```
**DAO pattern** — isang class kada table na may lahat ng SQL; ang ibang bahagi ng app ay hindi na direktang gumagamit ng SQL.
"""),
dict(title="GUI gamit ang Swing", body="""
Kasama ang **Swing** sa JDK — walang kailangang i-download.
```java
import javax.swing.*;
import javax.swing.table.DefaultTableModel;
import java.awt.*;

public class StudentApp extends JFrame {
    private final DefaultTableModel model = new DefaultTableModel(new String[]{"Name", "Course"}, 0);
    private final JTextField nameField = new JTextField(12);
    private final JComboBox<String> courseBox = new JComboBox<>(new String[]{"BSIT", "BSCS"});

    public StudentApp() {
        super("Students");
        JPanel form = new JPanel(new FlowLayout(FlowLayout.LEFT));
        form.add(new JLabel("Name:"));
        form.add(nameField);
        form.add(courseBox);
        JButton add = new JButton("Add");
        form.add(add);

        JTable table = new JTable(model);
        JButton del = new JButton("Delete selected");

        add.addActionListener(e -> {
            String name = nameField.getText().trim();
            if (name.isEmpty()) {
                JOptionPane.showMessageDialog(this, "Name is required");
                return;
            }
            model.addRow(new Object[]{name, courseBox.getSelectedItem()});
            nameField.setText("");
        });
        del.addActionListener(e -> {
            int row = table.getSelectedRow();
            if (row >= 0) model.removeRow(row);
        });

        setLayout(new BorderLayout(8, 8));
        add(form, BorderLayout.NORTH);
        add(new JScrollPane(table), BorderLayout.CENTER);
        add(del, BorderLayout.SOUTH);
        setDefaultCloseOperation(EXIT_ON_CLOSE);
        setSize(420, 320);
        setLocationRelativeTo(null);
    }

    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> new StudentApp().setVisible(true));
    }
}
```
**Mga konsepto:** *components* (JLabel, JTextField, JButton, JTable), *containers* (JFrame, JPanel), *layout managers* (BorderLayout, FlowLayout, GridLayout), *event listeners* (`addActionListener`), at laging i-update ang UI sa *Event Dispatch Thread* (`SwingUtilities.invokeLater`).

May drag-and-drop GUI builder ang **NetBeans** para sa Swing. **JavaFX** ang mas modernong alternatibo (hiwalay na i-download ang OpenJFX).
"""),
dict(title="Maven at Gradle: build tools", body="""
Ang **Maven/Gradle** ang nagda-download ng libraries (dependencies), nagco-compile, nagpapatakbo ng tests at gumagawa ng `.jar`.
```bash
mvn archetype:generate -DgroupId=com.example -DartifactId=school-app \\
    -DarchetypeArtifactId=maven-archetype-quickstart -DinteractiveMode=false
cd school-app
mvn compile
mvn test
mvn package          # target/school-app-1.0-SNAPSHOT.jar
```
**Standard na folder structure:**
```text
school-app/
├── pom.xml
└── src/
    ├── main/java/com/example/App.java
    └── test/java/com/example/AppTest.java
```
**Pagdagdag ng dependency sa `pom.xml`:**
```xml
<dependencies>
    <dependency>
        <groupId>com.mysql</groupId>
        <artifactId>mysql-connector-j</artifactId>
        <version>9.1.0</version>
    </dependency>
    <dependency>
        <groupId>org.junit.jupiter</groupId>
        <artifactId>junit-jupiter</artifactId>
        <version>5.11.3</version>
        <scope>test</scope>
    </dependency>
</dependencies>
```
(Ang version numbers ay halimbawa lang — tingnan ang pinakabago sa Maven Central kapag may internet.) Pagkatapos ng unang download, naka-cache ito sa `~/.m2/` kaya gagana na offline.

Ang IntelliJ IDEA at NetBeans ay may built-in na Maven/Gradle support — **File → New Project → Maven**.
"""),
dict(title="Unit testing gamit ang JUnit 5", body="""
```java
// src/main/java/com/example/Grade.java
package com.example;
public class Grade {
    public static String remark(double gpa) {
        if (gpa < 1.0 || gpa > 5.0) throw new IllegalArgumentException("Invalid GPA");
        return gpa <= 3.0 ? "Passed" : "Failed";
    }
}
```
```java
// src/test/java/com/example/GradeTest.java
package com.example;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;
import static org.junit.jupiter.api.Assertions.*;

class GradeTest {
    @Test
    void passing() { assertEquals("Passed", Grade.remark(1.5)); }

    @Test
    void failing() { assertEquals("Failed", Grade.remark(5.0)); }

    @ParameterizedTest
    @ValueSource(doubles = {0.5, 6.0, -1})
    void invalid(double gpa) {
        assertThrows(IllegalArgumentException.class, () -> Grade.remark(gpa));
    }
}
```
```bash
mvn test
```
(Ang `@ParameterizedTest` ay nangangailangan ng `junit-jupiter-params`; kasama na ito kapag ginamit ang `junit-jupiter` dependency.)

**Debugging sa IDE:** i-click ang gilid ng line number para sa breakpoint → **Debug** (hindi Run) → gamitin ang Step Over (F8 sa IntelliJ), Step Into (F7), at tingnan ang Variables panel.
"""),
dict(title="Pag-package at pagpapatakbo ng Java app", body="""
**Runnable JAR nang walang Maven:**
```bash
javac -d out src/*.java
echo "Main-Class: Main" > manifest.txt
jar cfm app.jar manifest.txt -C out .
java -jar app.jar
```
**Java Records, sealed classes at iba pang modern features (Java 17–21):**
```java
sealed interface Shape permits Circle, Square {}
record Circle(double r) implements Shape {}
record Square(double side) implements Shape {}

static double area(Shape s) {
    return switch (s) {                       // pattern matching sa switch (Java 21)
        case Circle c -> Math.PI * c.r() * c.r();
        case Square sq -> sq.side() * sq.side();
    };
}

if (obj instanceof String str && !str.isBlank()) {   // pattern matching sa instanceof
    System.out.println(str.length());
}

String json = \"\"\"
    { "name": "Ana" }
    \"\"\";                                      // text block
```
**Saan ginagamit ang Java pagkatapos nito:** **Spring Boot** (web APIs at enterprise backend), **Android** (gamit ang Kotlin o Java sa Android Studio), desktop apps (JavaFX).
"""),
]

EXTRA["linux"] = [
dict(title="Web server: Nginx at pag-host ng site", body="""
```bash
sudo apt install nginx
sudo systemctl enable --now nginx
curl -I http://localhost           # dapat 200 OK
```
**Static site:**
```bash
sudo mkdir -p /var/www/mysite
sudo cp -r ~/my-site/* /var/www/mysite/
sudo chown -R www-data:www-data /var/www/mysite
```
```text
# /etc/nginx/sites-available/mysite
server {
    listen 80;
    server_name mysite.local;          # o ang domain/IP mo
    root /var/www/mysite;
    index index.html index.php;

    location / {
        try_files $uri $uri/ =404;
    }

    # PHP (kailangan ng: sudo apt install php-fpm php-mysql)
    location ~ \\.php$ {
        include snippets/fastcgi-php.conf;
        fastcgi_pass unix:/run/php/php-fpm.sock;
    }

    # Reverse proxy papunta sa Node/Flask app sa port 3000
    location /api/ {
        proxy_pass http://127.0.0.1:3000/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```
```bash
sudo ln -s /etc/nginx/sites-available/mysite /etc/nginx/sites-enabled/
sudo nginx -t                      # i-check ang config bago i-reload!
sudo systemctl reload nginx
sudo tail -f /var/log/nginx/error.log
```
**HTTPS (kapag may domain at internet):** `sudo apt install certbot python3-certbot-nginx && sudo certbot --nginx -d example.com`.

**LAMP/LEMP stack:** Linux + Apache/Nginx + MySQL/MariaDB (`sudo apt install mariadb-server && sudo mysql_secure_installation`) + PHP.
"""),
dict(title="Paggawa ng sariling systemd service", body="""
Para awtomatikong tumakbo ang app mo (Flask, Node, Java, script) sa boot at mag-restart kapag nag-crash:
```text
# /etc/systemd/system/schoolapp.service
[Unit]
Description=School App
After=network.target

[Service]
User=appuser
WorkingDirectory=/opt/schoolapp
ExecStart=/opt/schoolapp/.venv/bin/python app.py
Environment=APP_ENV=production
Restart=on-failure
RestartSec=5

[Install]
WantedBy=multi-user.target
```
```bash
sudo systemctl daemon-reload
sudo systemctl enable --now schoolapp
systemctl status schoolapp
journalctl -u schoolapp -f
```
**systemd timers** — modernong alternatibo sa cron (may logs at mas madaling i-monitor): gumawa ng `backup.service` + `backup.timer` na may `OnCalendar=daily`.
"""),
dict(title="Docker: containers", body="""
Ang **container** ay naka-package na app kasama ang lahat ng kailangan nito (runtime, libraries, config) — tumatakbo nang pareho saanman. Wala nang "gumagana sa laptop ko pero hindi sa server".
```bash
sudo apt install docker.io docker-compose-v2
sudo usermod -aG docker $USER          # para hindi na kailangan ng sudo (mag-logout/login)

docker run hello-world
docker run -d -p 8080:80 --name web nginx      # Nginx sa http://localhost:8080
docker ps                    # tumatakbong containers
docker logs web
docker exec -it web bash     # pumasok sa loob ng container
docker stop web && docker rm web
docker images                # na-download na images (gagana offline pagkatapos)
```
**Dockerfile** — recipe ng sariling image (halimbawa: Flask app):
```text
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python", "app.py"]
```
```bash
docker build -t schoolapp .
docker run -d -p 5000:5000 schoolapp
```
**docker-compose.yml** — maraming container nang sabay (app + database):
```text
services:
  db:
    image: mariadb:11
    environment:
      MARIADB_ROOT_PASSWORD: secret
      MARIADB_DATABASE: school
    volumes:
      - dbdata:/var/lib/mysql
  web:
    build: .
    ports:
      - "5000:5000"
    depends_on:
      - db
volumes:
  dbdata:
```
```bash
docker compose up -d
docker compose logs -f
docker compose down
```
| Termino | Ibig sabihin |
|---|---|
| Image | template / recipe (read-only) |
| Container | tumatakbong instance ng image |
| Volume | data na nananatili kahit burahin ang container |
| Port mapping `-p host:container` | buksan ang port ng container sa computer mo |
"""),
dict(title="Shell scripting: advanced na techniques", body="""
```bash
#!/usr/bin/env bash
set -euo pipefail

# Error handling at cleanup
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT            # laging lilinisin, kahit mag-error
trap 'echo "Error sa line $LINENO" >&2' ERR

# Command-line options
verbose=0; out="report.txt"
while getopts "vo:h" opt; do
    case $opt in
        v) verbose=1 ;;
        o) out="$OPTARG" ;;
        h) echo "Usage: $0 [-v] [-o file]"; exit 0 ;;
        *) exit 1 ;;
    esac
done

log() { (( verbose )) && echo "[$(date +%T)] $*" >&2 || true; }

# String manipulation
file="report.final.tar.gz"
echo "${file%%.*}"      # report          (tanggalin mula sa unang .)
echo "${file#*.}"       # final.tar.gz    (tanggalin hanggang unang .)
echo "${file^^}"        # UPPERCASE
echo "${#file}"         # haba
name="${USER:-unknown}" # default value

# Associative arrays
declare -A stock=([pen]=10 [book]=3)
for item in "${!stock[@]}"; do echo "$item: ${stock[$item]}"; done

# xargs: patakbuhin ang command sa bawat item (parallel: -P)
find . -name "*.png" -print0 | xargs -0 -P 4 -I{} echo "processing {}"

log "done"
```
**ShellCheck** — linter na humuhuli ng bugs sa Bash scripts: `sudo apt install shellcheck && shellcheck script.sh`.
"""),
dict(title="Performance at troubleshooting", body="""
| Sintomas | Mga command |
|---|---|
| Mabagal ang system | `htop` (CPU/RAM per process), `uptime` (load average), `vmstat 1` |
| Puno ang disk | `df -h`, `du -sh /* 2>/dev/null \\| sort -rh \\| head`, `ncdu` |
| Ubos ang memory | `free -h`, `ps aux --sort=-%mem \\| head` |
| Mabagal ang disk | `iostat -x 1` (package: sysstat), `iotop` |
| Network issue | `ip a`, `ping`, `ss -tulpn`, `traceroute`, `nload`/`iftop` |
| Ayaw mag-start ng service | `systemctl status svc`, `journalctl -u svc -b --no-pager` |
| Anong file ang bukas ng process | `lsof -p PID`, `lsof -i :80` |
| Ano ang ginagawa ng process | `strace -p PID` |
| Hardware/kernel errors | `dmesg -T \\| tail -50` |

**Paraan ng troubleshooting:**
1. Ano mismo ang sintomas at kailan nagsimula? Ano ang huling binago?
2. Basahin ang **logs** (`journalctl`, `/var/log/`).
3. I-check ang resources (CPU, memory, disk, network).
4. Bumuo ng hypothesis, subukan ang **isang** pagbabago, i-verify.
5. Isulat ang natuklasan at solusyon.
"""),
dict(title="Mga karagdagang security tools", body="""
**Scanning at auditing ng sariling system (sa sariling machine o may pahintulot lang):**
```bash
sudo apt install nmap lynis
nmap -sV localhost                 # anong ports/services ang bukas
sudo lynis audit system            # security audit na may recommendations
```
**File integrity at permissions:**
```bash
sha256sum file.iso                 # i-verify ang download laban sa published checksum
sudo find /etc -mmin -60           # anong config ang binago sa huling oras
```
**AppArmor/SELinux** — dagdag na proteksyon na naglilimita sa kayang gawin ng bawat program: `sudo aa-status`.

**Encryption:**
```bash
gpg -c secret.txt                  # i-encrypt gamit ang password -> secret.txt.gpg
gpg secret.txt.gpg                 # i-decrypt
```
**Backups (3-2-1 rule):** 3 kopya, 2 magkaibang storage, 1 nasa ibang lugar. Tool: `rsync -a --delete src/ /mnt/backup/`, o `restic`/`borg` para sa encrypted at deduplicated na backups.

> Gamitin lang ang scanning tools sa systems na pag-aari mo o may nakasulat na pahintulot — ilegal ang pag-scan ng systems ng iba nang walang permiso.
"""),
]

EXTRA["c"] = [
dict(title="Mga karaniwang library functions", body="""
```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <ctype.h>
#include <math.h>      // kailangan ng -lm sa pag-compile: gcc prog.c -lm
#include <time.h>
#include <stdbool.h>   // bool, true, false
#include <stdint.h>    // int32_t, uint8_t (eksaktong laki)

int main(void) {
    // String <-> number
    int n = atoi("42");
    long l = strtol("ff", NULL, 16);         // 255 (hex); mas ligtas kaysa atoi
    double d = strtod("3.14", NULL);
    char buf[32];
    snprintf(buf, sizeof buf, "%d-%s", 7, "abc");   // ligtas na formatting sa string

    // Math
    printf("%.2f %.2f %.2f\\n", sqrt(16.0), pow(2, 10), fabs(-3.5));

    // Random
    srand((unsigned)time(NULL));
    int dice = rand() % 6 + 1;

    // Characters
    printf("%d %d %c\\n", isdigit('5'), isalpha('x'), toupper('a'));

    // Memory helpers
    int arr[5];
    memset(arr, 0, sizeof arr);              // punuin ng 0
    int copy[5];
    memcpy(copy, arr, sizeof arr);

    // Time
    time_t now = time(NULL);
    printf("%s", ctime(&now));

    bool ok = true;
    printf("%d %ld %f %d %s %d %d\\n", n, l, d, dice, buf, ok, copy[0]);
    return 0;
}
```
**Ligtas na string input (iwas buffer overflow):**
```c
char line[100];
if (fgets(line, sizeof line, stdin)) {
    line[strcspn(line, "\\n")] = '\\0';      // tanggalin ang newline
}
```
Iwasan ang `gets()` (tinanggal na sa C11) at mag-ingat sa `strcpy`/`strcat` — gamitin ang `snprintf` o siguraduhing kasya.
"""),
dict(title="Threads (POSIX pthreads)", body="""
```c
#include <stdio.h>
#include <pthread.h>

#define N 4
long counter = 0;
pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;

void *work(void *arg) {
    int id = *(int *)arg;
    for (int i = 0; i < 100000; i++) {
        pthread_mutex_lock(&lock);       // isa lang ang papasok dito sa isang pagkakataon
        counter++;
        pthread_mutex_unlock(&lock);
    }
    printf("thread %d done\\n", id);
    return NULL;
}

int main(void) {
    pthread_t threads[N];
    int ids[N];
    for (int i = 0; i < N; i++) {
        ids[i] = i;
        pthread_create(&threads[i], NULL, work, &ids[i]);
    }
    for (int i = 0; i < N; i++) pthread_join(threads[i], NULL);
    printf("counter = %ld\\n", counter);   // 400000
    return 0;
}
```
```bash
gcc -Wall -pthread threads.c -o threads
```
Subukang tanggalin ang lock/unlock — makikita mong mas mababa sa 400000 ang resulta at nag-iiba-iba: iyan ang **race condition**.
"""),
dict(title="Networking: TCP sockets", body="""
**Simpleng echo server (Linux/POSIX):**
```c
#include <stdio.h>
#include <string.h>
#include <unistd.h>
#include <arpa/inet.h>

int main(void) {
    int server = socket(AF_INET, SOCK_STREAM, 0);
    int opt = 1;
    setsockopt(server, SOL_SOCKET, SO_REUSEADDR, &opt, sizeof opt);

    struct sockaddr_in addr = {0};
    addr.sin_family = AF_INET;
    addr.sin_addr.s_addr = htonl(INADDR_LOOPBACK);   // 127.0.0.1
    addr.sin_port = htons(9000);

    if (bind(server, (struct sockaddr *)&addr, sizeof addr) < 0) { perror("bind"); return 1; }
    listen(server, 5);
    printf("Listening on 127.0.0.1:9000\\n");

    for (;;) {
        int client = accept(server, NULL, NULL);
        if (client < 0) continue;
        char buf[256];
        ssize_t n;
        while ((n = read(client, buf, sizeof buf)) > 0) {
            write(client, buf, (size_t)n);           // ibalik ang natanggap
        }
        close(client);
    }
}
```
```bash
gcc -Wall server.c -o server && ./server
# sa ibang terminal:
nc 127.0.0.1 9000        # mag-type, ibabalik ng server
```
**Flow:** server: `socket → bind → listen → accept → read/write → close`. Client: `socket → connect → write/read → close`. Sa Windows, Winsock (`winsock2.h`, `WSAStartup`) ang ginagamit — halos pareho ang functions.
"""),
dict(title="Testing, CMake at magandang C project structure", body="""
**Simpleng tests gamit ang `assert`:**
```c
#include <assert.h>
#include <string.h>
#include "mystr.h"

int main(void) {
    assert(my_strlen("") == 0);
    assert(my_strlen("abc") == 3);
    assert(strcmp(reverse_copy("abc"), "cba") == 0);   // kung may ganitong function
    return 0;     // kapag walang nag-fail, tahimik lang
}
```
(Para sa mas malalaking project: **Unity** o **Check** testing frameworks.)

**CMake** — cross-platform build system (gumagawa ng Makefile o Visual Studio project):
```text
# CMakeLists.txt
cmake_minimum_required(VERSION 3.16)
project(school C)
set(CMAKE_C_STANDARD 11)
add_compile_options(-Wall -Wextra)
add_executable(school src/main.c src/student.c)
target_include_directories(school PRIVATE include)
```
```bash
cmake -S . -B build
cmake --build build
./build/school
```
**Structure:**
```text
school/
├── CMakeLists.txt
├── include/student.h
├── src/main.c
├── src/student.c
└── tests/test_student.c
```
**Static analysis:** `gcc -fanalyzer`, `cppcheck src/`, `clang-tidy`. **Format:** `clang-format -i src/*.c`.
"""),
dict(title="Saan ginagamit ang C pagkatapos nito", body="""
| Larangan | Ano ang aaralin |
|---|---|
| Embedded / IoT | Arduino (C/C++), microcontrollers (STM32, ESP32), registers, interrupts |
| Operating systems | Linux kernel modules, system calls (`fork`, `exec`, `pipe`, `mmap`) |
| Networking | sockets, protocols, `select`/`poll`/`epoll` |
| Security | buffer overflows, memory safety, reverse engineering (para maintindihan ang vulnerabilities) |
| Performance libraries | ang Python, PHP at maraming database ay nakasulat sa C |
| GUI | GTK (C), o lumipat sa C++ (Qt) |

**Libro/references na sulit (kung makakakuha ka ng kopya):** *The C Programming Language* (K&R), *C Programming: A Modern Approach* (K. N. King), at ang `man 3 <function>` pages sa Linux (offline!) — hal. `man 3 printf`.
"""),
]

EXTRA["cpp"] = [
dict(title="Modern C++ utilities: optional, variant, chrono, filesystem", body="""
```cpp
#include <iostream>
#include <optional>
#include <variant>
#include <chrono>
#include <filesystem>
#include <string>
#include <thread>
using namespace std;
namespace fs = std::filesystem;

optional<int> findIndex(const string& s, char c) {        // maaaring walang value
    auto pos = s.find(c);
    if (pos == string::npos) return nullopt;
    return static_cast<int>(pos);
}

int main() {
    if (auto i = findIndex("hello", 'l')) cout << "found at " << *i << "\\n";
    cout << findIndex("hello", 'z').value_or(-1) << "\\n";

    variant<int, string> v = "text";                      // isa sa ilang type
    if (holds_alternative<string>(v)) cout << get<string>(v) << "\\n";

    auto start = chrono::steady_clock::now();
    this_thread::sleep_for(chrono::milliseconds(50));
    auto ms = chrono::duration_cast<chrono::milliseconds>(chrono::steady_clock::now() - start).count();
    cout << "took " << ms << " ms\\n";

    for (const auto& entry : fs::directory_iterator(".")) {
        cout << entry.path().filename().string()
             << (entry.is_directory() ? "/" : "") << "\\n";
    }
    cout << fs::exists("data.txt") << "\\n";
}
```
**Structured bindings, `if` with initializer, `string_view`:**
```cpp
map<string, int> stock{{"pen", 10}};
for (const auto& [item, qty] : stock) { /* ... */ }
if (auto it = stock.find("pen"); it != stock.end()) { it->second--; }
void print(string_view sv);   // tumatanggap ng string nang walang kopya
```
"""),
dict(title="Concurrency: threads, mutex, async", body="""
```cpp
#include <iostream>
#include <thread>
#include <mutex>
#include <vector>
#include <future>
#include <numeric>
using namespace std;

int main() {
    int counter = 0;
    mutex m;
    vector<thread> workers;
    for (int t = 0; t < 4; t++) {
        workers.emplace_back([&] {
            for (int i = 0; i < 100000; i++) {
                lock_guard<mutex> lock(m);      // RAII: awtomatikong unlock sa dulo ng scope
                counter++;
            }
        });
    }
    for (auto& w : workers) w.join();
    cout << counter << "\\n";                   // 400000

    // async: patakbuhin sa background at kunin ang resulta mamaya
    vector<long long> data(1'000'000, 1);
    auto half = data.begin() + data.size() / 2;
    future<long long> a = async(launch::async, [&] { return accumulate(data.begin(), half, 0LL); });
    long long b = accumulate(half, data.end(), 0LL);
    cout << a.get() + b << "\\n";               // 1000000
}
```
```bash
g++ -std=c++17 -pthread conc.cpp -o conc
```
Iba pang tools: `atomic<int>` (walang lock para sa simpleng counters), `condition_variable` (maghintay ng signal), `jthread` (C++20, awtomatikong nagja-join).
"""),
dict(title="CMake at package managers", body="""
```text
# CMakeLists.txt
cmake_minimum_required(VERSION 3.16)
project(inventory CXX)
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
add_compile_options(-Wall -Wextra)

add_library(core src/product.cpp src/cart.cpp)
target_include_directories(core PUBLIC include)

add_executable(app src/main.cpp)
target_link_libraries(app PRIVATE core)
```
```bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Debug
cmake --build build -j
./build/app
```
**Package managers para sa C++ libraries:** **vcpkg** at **Conan** — nagda-download at nagbi-build ng libraries (fmt, nlohmann/json, SFML, Qt...). Halimbawa sa vcpkg:
```bash
vcpkg install nlohmann-json
```
Ang **Visual Studio** at **CLion** ay direktang nagbubukas ng CMake projects.
"""),
dict(title="Unit testing gamit ang GoogleTest o Catch2", body="""
```cpp
// tests/test_fraction.cpp (GoogleTest)
#include <gtest/gtest.h>
#include "fraction.h"

TEST(Fraction, AddsAndSimplifies) {
    EXPECT_EQ(Fraction(1, 2) + Fraction(1, 3), Fraction(5, 6));
}

TEST(Fraction, RejectsZeroDenominator) {
    EXPECT_THROW(Fraction(1, 0), std::invalid_argument);
}
```
```text
# idagdag sa CMakeLists.txt
find_package(GTest REQUIRED)            # sudo apt install libgtest-dev
add_executable(tests tests/test_fraction.cpp)
target_link_libraries(tests PRIVATE core GTest::gtest_main)
enable_testing()
add_test(NAME all COMMAND tests)
```
```bash
cmake --build build && ctest --test-dir build --output-on-failure
```
**Catch2** — mas simpleng syntax:
```cpp
#include <catch2/catch_test_macros.hpp>
TEST_CASE("fraction adds") { REQUIRE(Fraction(1, 2) + Fraction(1, 2) == Fraction(1, 1)); }
```
**Debugging:** `g++ -g -O0` + `gdb ./app` (o ang debugger ng VS Code/Visual Studio/CLion), at `-fsanitize=address,undefined` para sa memory bugs.
"""),
dict(title="GUI at games: Qt at SFML", body="""
**Qt** — pinakaginagamit na C++ GUI framework (desktop at embedded). I-install ang **Qt Creator** (may visual designer).
```cpp
#include <QApplication>
#include <QPushButton>
#include <QVBoxLayout>
#include <QLabel>
#include <QWidget>

int main(int argc, char *argv[]) {
    QApplication app(argc, argv);
    QWidget window;
    auto *label = new QLabel("Clicks: 0");
    auto *button = new QPushButton("Click me");
    auto *layout = new QVBoxLayout(&window);
    layout->addWidget(label);
    layout->addWidget(button);

    int clicks = 0;
    QObject::connect(button, &QPushButton::clicked, [&] {      // signal -> slot
        label->setText(QString("Clicks: %1").arg(++clicks));
    });
    window.show();
    return app.exec();
}
```
**SFML** — simpleng library para sa 2D games at multimedia:
```cpp
#include <SFML/Graphics.hpp>
int main() {
    sf::RenderWindow window(sf::VideoMode({400, 300}), "Game");
    sf::CircleShape ball(20.f);
    ball.setFillColor(sf::Color::Green);
    float x = 0;
    while (window.isOpen()) {
        while (const auto event = window.pollEvent())
            if (event->is<sf::Event::Closed>()) window.close();
        x += 0.1f; if (x > 400) x = 0;          // game loop: update -> draw
        ball.setPosition({x, 130.f});
        window.clear();
        window.draw(ball);
        window.display();
    }
}
```
(Ang SFML API ay nagbabago sa pagitan ng version 2 at 3 — tingnan ang docs ng version na na-install mo.)

**Iba pang direksyon:** Unreal Engine (games), competitive programming (Codeforces, AtCoder), embedded (Arduino), high-performance computing.
"""),
dict(title="Competitive programming template at tips", body="""
```cpp
#include <bits/stdc++.h>       // isinasama lahat (GCC lang; pang-contest lang, hindi pang-production)
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);   // mas mabilis na I/O
    cin.tie(nullptr);

    int t;
    cin >> t;
    while (t--) {
        int n;
        cin >> n;
        vector<ll> a(n);
        for (auto& x : a) cin >> x;
        sort(a.begin(), a.end());
        cout << a.back() - a.front() << "\\n";
    }
}
```
**Mga tip:**
- Tantyahin ang complexity: mga 10⁸ simpleng operations kada segundo. Kung n = 10⁵, O(n²) = 10¹⁰ → masyadong mabagal; kailangan ng O(n log n).
- Gumamit ng `long long` kapag puwedeng lumampas sa ~2×10⁹.
- Mga topic na sunod-sunod na aaralin: sorting at binary search → prefix sums → two pointers → greedy → BFS/DFS → dynamic programming → Dijkstra → segment trees.
"""),
]
