# Batch 2 (part B): one more topic + one practice project for Git, Java, Linux, C, C++, C#

NEW = {
"git": [
("Intermediate", dict(title="README at Markdown para sa GitHub", title_en="READMEs and Markdown for GitHub",
body="""
Ang `README.md` ang unang nakikita sa repo mo. Isinusulat ito sa **Markdown** — simpleng text na nagiging magandang page sa GitHub.

```text
# Grade Calculator

Computes averages and remarks from a CSV file of grades.

## Features
- Reads `grades.csv`
- Average per student and per course
- Exports an HTML report

## How to run
1. Install Python 3.10+
2. Run `python main.py grades.csv`

## Screenshot
![Report screenshot](docs/report.png)

## License
MIT — see [LICENSE](LICENSE).
```

| Markdown | Resulta |
|---|---|
| `# Title`, `## Section` | headings |
| `**bold**`, `*italic*`, `` `code` `` | formatting |
| `- item` / `1. item` | listahan |
| `[text](https://...)` | link |
| `![alt](path.png)` | larawan |
| ` ``` ` sa simula at dulo | code block (puwedeng may language: ` ```python `) |
| `> note` | quote |
| `- [ ] task` / `- [x] done` | checklist (sa GitHub) |

### Ano ang dapat nasa README
1. **Ano ito** — isang pangungusap.
2. **Paano i-install at patakbuhin** — eksaktong mga command.
3. **Halimbawa o screenshot.**
4. **Paano mag-ambag** (o link sa `CONTRIBUTING.md`) at **license**.

```bash
git add README.md
git commit -m "Add README with setup steps"
git push
```
- Puwede ring may `README.md` sa bawat folder; ipinapakita ito ng GitHub kapag binuksan ang folder.
""",
body_en="""
`README.md` is the first thing people see in your repo. It's written in **Markdown** — plain text that GitHub renders as a nice page.

```text
# Grade Calculator

Computes averages and remarks from a CSV file of grades.

## Features
- Reads `grades.csv`
- Average per student and per course
- Exports an HTML report

## How to run
1. Install Python 3.10+
2. Run `python main.py grades.csv`

## Screenshot
![Report screenshot](docs/report.png)

## License
MIT — see [LICENSE](LICENSE).
```

| Markdown | Result |
|---|---|
| `# Title`, `## Section` | headings |
| `**bold**`, `*italic*`, `` `code` `` | formatting |
| `- item` / `1. item` | lists |
| `[text](https://...)` | a link |
| `![alt](path.png)` | an image |
| ` ``` ` at the start and end | a code block (can name a language: ` ```python `) |
| `> note` | a quote |
| `- [ ] task` / `- [x] done` | a checklist (on GitHub) |

### What a README should contain
1. **What it is** — one sentence.
2. **How to install and run it** — the exact commands.
3. **An example or a screenshot.**
4. **How to contribute** (or a link to `CONTRIBUTING.md`) and the **license**.

```bash
git add README.md
git commit -m "Add README with setup steps"
git push
```
- Every folder can have its own `README.md`; GitHub shows it when you open the folder.
""")),
("Hard", dict(title="Practice project: team workflow simulation", title_en="Practice project: a team workflow simulation",
body="""
I-practice ang buong daloy ng isang team gamit lang ang sariling computer: dalawang "developer", isang shared na repo, branches, at isang conflict.

**Mga hakbang**
1. Gumawa ng **bare repo** na magsisilbing "GitHub".
2. I-clone ito nang dalawang beses: `ana/` at `ben/`.
3. Si Ana: unang commit sa `main`, push.
4. Pareho silang gagawa ng branch at babaguhin ang **parehong linya**.
5. I-merge ang kay Ana; magka-conflict ang kay Ben — ayusin.
6. Tingnan ang history gamit ang `git log --graph`.

```bash
mkdir team-demo && cd team-demo
git init --bare server.git                 # kunwari ay GitHub

git clone server.git ana && cd ana
git switch -c main
echo "Welcome to the class site" > index.txt
git add index.txt && git commit -m "Add index page"
git push -u origin main
cd ..

git clone server.git ben
cd ana && git switch -c feature/title
echo "Welcome to BSIT 2A" > index.txt
git commit -am "Change title to section name" && git push -u origin feature/title
git switch main && git merge feature/title && git push
cd ../ben && git switch -c feature/greeting
echo "Hello and welcome, everyone" > index.txt
git commit -am "Make greeting friendlier"
git pull origin main                        # CONFLICT sa index.txt
```

Ayusin ang conflict:
```bash
cat index.txt                               # makikita ang <<<<<<< ======= >>>>>>>
echo "Hello and welcome, BSIT 2A" > index.txt   # pagsamahin ang dalawang ideya
git add index.txt
git commit -m "Merge main into feature/greeting"
git switch main && git pull && git merge feature/greeting && git push
git log --oneline --graph --all
```

**Ano ang dapat mong napansin:** ang conflict ay hindi error — tanong ito ni Git: *"alin ang tama?"*. Kapag madalas mag-`pull` at maliit ang mga branch, bihira at madali ang conflicts.

**Dagdag na hamon:** gawin ulit gamit ang `git pull --rebase`, at ikumpara ang hitsura ng `git log --graph`.
""",
body_en="""
Practice a whole team workflow on your own computer: two "developers", one shared repo, branches, and a conflict.

**Steps**
1. Create a **bare repo** to act as "GitHub".
2. Clone it twice: `ana/` and `ben/`.
3. Ana: first commit on `main`, push.
4. Both create a branch and change **the same line**.
5. Merge Ana's; Ben's will conflict — resolve it.
6. Look at the history with `git log --graph`.

```bash
mkdir team-demo && cd team-demo
git init --bare server.git                 # pretend this is GitHub

git clone server.git ana && cd ana
git switch -c main
echo "Welcome to the class site" > index.txt
git add index.txt && git commit -m "Add index page"
git push -u origin main
cd ..

git clone server.git ben
cd ana && git switch -c feature/title
echo "Welcome to BSIT 2A" > index.txt
git commit -am "Change title to section name" && git push -u origin feature/title
git switch main && git merge feature/title && git push
cd ../ben && git switch -c feature/greeting
echo "Hello and welcome, everyone" > index.txt
git commit -am "Make greeting friendlier"
git pull origin main                        # CONFLICT in index.txt
```

Resolve the conflict:
```bash
cat index.txt                               # you'll see <<<<<<< ======= >>>>>>>
echo "Hello and welcome, BSIT 2A" > index.txt   # combine both ideas
git add index.txt
git commit -m "Merge main into feature/greeting"
git switch main && git pull && git merge feature/greeting && git push
git log --oneline --graph --all
```

**What you should notice:** a conflict isn't an error — it's Git asking *"which one is right?"*. When you pull often and keep branches small, conflicts are rare and easy.

**Extra challenge:** do it again with `git pull --rebase`, and compare how `git log --graph` looks.
""")),
],

"java": [
("Hard", dict(title="Optional at pag-iwas sa null", title_en="Optional and avoiding null",
body="""
Ang `NullPointerException` ang pinakakaraniwang crash sa Java. Ang `Optional<T>` ay paraan para sabihing "puwedeng walang laman ito" — at pilitin ang tumatawag na asikasuhin iyon.

```java
import java.util.*;

public class Opt {
    record Student(String name, String email) {}

    static final List<Student> DB = List.of(
        new Student("Ana", "ana@school.edu.ph"),
        new Student("Ben", null));

    static Optional<Student> find(String name) {
        return DB.stream().filter(s -> s.name().equalsIgnoreCase(name)).findFirst();
    }

    public static void main(String[] args) {
        System.out.println(find("ana").map(Student::email).orElse("not found"));
        System.out.println(find("zed").map(Student::email).orElse("not found"));

        find("Ben").ifPresentOrElse(
            s -> System.out.println("Found " + s.name()),
            () -> System.out.println("No Ben"));

        String email = find("Ben")
            .map(Student::email)                  // Optional.empty kapag null ang email
            .orElse("(no email)");
        System.out.println(email);

        Optional<String> maybe = Optional.ofNullable(System.getenv("NO_SUCH_VAR"));
        System.out.println(maybe.isPresent() + " " + maybe.orElseGet(() -> "default"));

        String name = null;
        System.out.println(Objects.requireNonNullElse(name, "Guest"));
    }
}
```

- Gamitin ang `Optional` bilang **return type** ng mga method na puwedeng walang resulta (`find...`). Huwag itong gamitin sa fields o parameters.
- `orElse(x)` / `orElseGet(() -> x)` / `orElseThrow()` para kunin ang value.
- Huwag gamitin ang `optional.get()` nang hindi nagche-check — iyon din ang problema ng `null`.
- Para sa listahan, ibalik ang **empty list** (`List.of()`) sa halip na `null`.
""",
body_en="""
`NullPointerException` is the most common crash in Java. `Optional<T>` is a way to say "this might be empty" — and to force the caller to deal with it.

```java
import java.util.*;

public class Opt {
    record Student(String name, String email) {}

    static final List<Student> DB = List.of(
        new Student("Ana", "ana@school.edu.ph"),
        new Student("Ben", null));

    static Optional<Student> find(String name) {
        return DB.stream().filter(s -> s.name().equalsIgnoreCase(name)).findFirst();
    }

    public static void main(String[] args) {
        System.out.println(find("ana").map(Student::email).orElse("not found"));
        System.out.println(find("zed").map(Student::email).orElse("not found"));

        find("Ben").ifPresentOrElse(
            s -> System.out.println("Found " + s.name()),
            () -> System.out.println("No Ben"));

        String email = find("Ben")
            .map(Student::email)                  // Optional.empty when the email is null
            .orElse("(no email)");
        System.out.println(email);

        Optional<String> maybe = Optional.ofNullable(System.getenv("NO_SUCH_VAR"));
        System.out.println(maybe.isPresent() + " " + maybe.orElseGet(() -> "default"));

        String name = null;
        System.out.println(Objects.requireNonNullElse(name, "Guest"));
    }
}
```

- Use `Optional` as the **return type** of methods that might have no result (`find...`). Don't use it for fields or parameters.
- `orElse(x)` / `orElseGet(() -> x)` / `orElseThrow()` to get the value.
- Don't call `optional.get()` without checking — that's the same problem as `null`.
- For lists, return an **empty list** (`List.of()`) instead of `null`.
""")),
("Hard", dict(title="Practice project: bank account system", title_en="Practice project: a bank account system",
body="""
Gumawa ng maliit na bank system na may savings at checking accounts, transaction history, at tamang error handling.

**Mga hakbang**
1. `abstract class Account` na may `id`, `owner`, `balance` (BigDecimal) at listahan ng transactions.
2. `deposit()` at `withdraw()` na nagva-validate at nagtha-throw ng sariling exception.
3. Dalawang subclass: `Savings` (may interest) at `Checking` (may overdraft limit) — iba ang rule ng `withdraw`.
4. `Bank` class na may `Map<String, Account>` at `transfer()`.
5. Sa `main`, subukan ang normal at maling kaso, at i-print ang statement.

```java
import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.*;

public class BankApp {
    static class InsufficientFundsException extends Exception {
        InsufficientFundsException(String msg) { super(msg); }
    }

    record Tx(String type, BigDecimal amount, BigDecimal balanceAfter) {}

    static abstract class Account {
        final String id, owner;
        protected BigDecimal balance = BigDecimal.ZERO;
        final List<Tx> history = new ArrayList<>();

        Account(String id, String owner) { this.id = id; this.owner = owner; }

        void deposit(BigDecimal amt) {
            if (amt.signum() <= 0) throw new IllegalArgumentException("Amount must be positive");
            balance = balance.add(amt);
            history.add(new Tx("DEP", amt, balance));
        }

        void withdraw(BigDecimal amt) throws InsufficientFundsException {
            if (amt.signum() <= 0) throw new IllegalArgumentException("Amount must be positive");
            if (!canWithdraw(amt)) throw new InsufficientFundsException(id + ": insufficient funds for " + amt);
            balance = balance.subtract(amt);
            history.add(new Tx("WD", amt, balance));
        }

        abstract boolean canWithdraw(BigDecimal amt);

        void printStatement() {
            System.out.println("== " + id + " (" + owner + ", " + getClass().getSimpleName() + ")");
            for (Tx t : history) System.out.printf("%-4s %10s %12s%n", t.type(), t.amount(), t.balanceAfter());
        }
    }

    static class Savings extends Account {
        Savings(String id, String owner) { super(id, owner); }
        boolean canWithdraw(BigDecimal amt) { return balance.compareTo(amt) >= 0; }
        void addInterest(BigDecimal rate) {
            BigDecimal interest = balance.multiply(rate).setScale(2, RoundingMode.HALF_UP);
            deposit(interest);
        }
    }

    static class Checking extends Account {
        final BigDecimal overdraft = new BigDecimal("500");
        Checking(String id, String owner) { super(id, owner); }
        boolean canWithdraw(BigDecimal amt) { return balance.add(overdraft).compareTo(amt) >= 0; }
    }

    static class Bank {
        final Map<String, Account> accounts = new LinkedHashMap<>();
        void open(Account a) { accounts.put(a.id, a); }
        void transfer(String from, String to, String amount) throws InsufficientFundsException {
            BigDecimal amt = new BigDecimal(amount);
            accounts.get(from).withdraw(amt);
            accounts.get(to).deposit(amt);
        }
    }

    public static void main(String[] args) {
        Bank bank = new Bank();
        Savings s = new Savings("S-001", "Ana");
        Checking c = new Checking("C-001", "Ana");
        bank.open(s); bank.open(c);

        s.deposit(new BigDecimal("5000"));
        c.deposit(new BigDecimal("200"));
        try {
            bank.transfer("S-001", "C-001", "1500");
            c.withdraw(new BigDecimal("2100"));        // ok dahil sa overdraft
            s.withdraw(new BigDecimal("9999"));        // hindi puwede
        } catch (InsufficientFundsException e) {
            System.out.println("Declined: " + e.getMessage());
        }
        try {
            s.deposit(new BigDecimal("-5"));
        } catch (IllegalArgumentException e) {
            System.out.println("Error: " + e.getMessage());
        }
        s.addInterest(new BigDecimal("0.0125"));
        bank.accounts.values().forEach(Account::printStatement);
    }
}
```

**Dagdag na hamon:** i-save ang accounts sa CSV, magdagdag ng menu gamit ang `Scanner`, at gumawa ng JUnit tests para sa `withdraw`.
""",
body_en="""
Build a small bank system with savings and checking accounts, a transaction history, and proper error handling.

**Steps**
1. An `abstract class Account` with `id`, `owner`, `balance` (BigDecimal) and a list of transactions.
2. `deposit()` and `withdraw()` that validate and throw a custom exception.
3. Two subclasses: `Savings` (with interest) and `Checking` (with an overdraft limit) — each has its own `withdraw` rule.
4. A `Bank` class with a `Map<String, Account>` and `transfer()`.
5. In `main`, try normal and invalid cases, and print the statements.

```java
import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.*;

public class BankApp {
    static class InsufficientFundsException extends Exception {
        InsufficientFundsException(String msg) { super(msg); }
    }

    record Tx(String type, BigDecimal amount, BigDecimal balanceAfter) {}

    static abstract class Account {
        final String id, owner;
        protected BigDecimal balance = BigDecimal.ZERO;
        final List<Tx> history = new ArrayList<>();

        Account(String id, String owner) { this.id = id; this.owner = owner; }

        void deposit(BigDecimal amt) {
            if (amt.signum() <= 0) throw new IllegalArgumentException("Amount must be positive");
            balance = balance.add(amt);
            history.add(new Tx("DEP", amt, balance));
        }

        void withdraw(BigDecimal amt) throws InsufficientFundsException {
            if (amt.signum() <= 0) throw new IllegalArgumentException("Amount must be positive");
            if (!canWithdraw(amt)) throw new InsufficientFundsException(id + ": insufficient funds for " + amt);
            balance = balance.subtract(amt);
            history.add(new Tx("WD", amt, balance));
        }

        abstract boolean canWithdraw(BigDecimal amt);

        void printStatement() {
            System.out.println("== " + id + " (" + owner + ", " + getClass().getSimpleName() + ")");
            for (Tx t : history) System.out.printf("%-4s %10s %12s%n", t.type(), t.amount(), t.balanceAfter());
        }
    }

    static class Savings extends Account {
        Savings(String id, String owner) { super(id, owner); }
        boolean canWithdraw(BigDecimal amt) { return balance.compareTo(amt) >= 0; }
        void addInterest(BigDecimal rate) {
            BigDecimal interest = balance.multiply(rate).setScale(2, RoundingMode.HALF_UP);
            deposit(interest);
        }
    }

    static class Checking extends Account {
        final BigDecimal overdraft = new BigDecimal("500");
        Checking(String id, String owner) { super(id, owner); }
        boolean canWithdraw(BigDecimal amt) { return balance.add(overdraft).compareTo(amt) >= 0; }
    }

    static class Bank {
        final Map<String, Account> accounts = new LinkedHashMap<>();
        void open(Account a) { accounts.put(a.id, a); }
        void transfer(String from, String to, String amount) throws InsufficientFundsException {
            BigDecimal amt = new BigDecimal(amount);
            accounts.get(from).withdraw(amt);
            accounts.get(to).deposit(amt);
        }
    }

    public static void main(String[] args) {
        Bank bank = new Bank();
        Savings s = new Savings("S-001", "Ana");
        Checking c = new Checking("C-001", "Ana");
        bank.open(s); bank.open(c);

        s.deposit(new BigDecimal("5000"));
        c.deposit(new BigDecimal("200"));
        try {
            bank.transfer("S-001", "C-001", "1500");
            c.withdraw(new BigDecimal("2100"));        // ok thanks to the overdraft
            s.withdraw(new BigDecimal("9999"));        // not allowed
        } catch (InsufficientFundsException e) {
            System.out.println("Declined: " + e.getMessage());
        }
        try {
            s.deposit(new BigDecimal("-5"));
        } catch (IllegalArgumentException e) {
            System.out.println("Error: " + e.getMessage());
        }
        s.addInterest(new BigDecimal("0.0125"));
        bank.accounts.values().forEach(Account::printStatement);
    }
}
```

**Extra challenge:** save the accounts to CSV, add a menu with `Scanner`, and write JUnit tests for `withdraw`.
""")),
],

"linux": [
("Intermediate", dict(title="SSH nang mas malalim: keys, config, scp at rsync", title_en="SSH in depth: keys, config, scp and rsync",
body="""
```bash
# 1. Gumawa ng key pair (isang beses lang)
ssh-keygen -t ed25519 -C "juan@laptop"
# ~/.ssh/id_ed25519      <- PRIVATE: huwag ibigay kahit kanino
# ~/.ssh/id_ed25519.pub  <- public: ito ang ibinibigay

# 2. Ilagay ang public key sa server
ssh-copy-id juan@192.168.1.50
ssh juan@192.168.1.50            # wala nang password
```

### ~/.ssh/config: mga shortcut
```text
Host lab
    HostName 192.168.1.50
    User juan
    Port 22
    IdentityFile ~/.ssh/id_ed25519

Host github.com
    IdentityFile ~/.ssh/id_ed25519
```
```bash
ssh lab                          # sa halip na ssh juan@192.168.1.50
ssh lab "df -h && uptime"        # isang command lang, tapos lalabas
```

### Paglipat ng files
```bash
scp report.pdf lab:~/docs/                  # papunta sa server
scp lab:~/logs/app.log .                    # mula sa server
scp -r website/ lab:/var/www/               # buong folder

rsync -avz --progress website/ lab:/var/www/website/   # kinokopya lang ang nagbago
rsync -avz --delete backup/ /mnt/usb/backup/           # gawing kapareho (ingat sa --delete!)
rsync -avzn website/ lab:/var/www/website/             # -n = dry run: ipakita lang
```

### Tunnel at tuloy-tuloy na session
```bash
ssh -L 8080:localhost:80 lab     # buksan ang http://localhost:8080 = port 80 ng server
tmux new -s work                 # session na hindi namamatay kapag naputol ang SSH
tmux attach -t work              # balikan ito mamaya
```

- `chmod 700 ~/.ssh` at `chmod 600 ~/.ssh/id_ed25519` — tumatanggi ang SSH kapag masyadong bukas ang permissions.
- Ang trailing `/` sa rsync ay mahalaga: `website/` = ang laman; `website` = ang folder mismo.
""",
body_en="""
```bash
# 1. Create a key pair (only once)
ssh-keygen -t ed25519 -C "juan@laptop"
# ~/.ssh/id_ed25519      <- PRIVATE: never give it to anyone
# ~/.ssh/id_ed25519.pub  <- public: this is what you share

# 2. Put the public key on the server
ssh-copy-id juan@192.168.1.50
ssh juan@192.168.1.50            # no password anymore
```

### ~/.ssh/config: shortcuts
```text
Host lab
    HostName 192.168.1.50
    User juan
    Port 22
    IdentityFile ~/.ssh/id_ed25519

Host github.com
    IdentityFile ~/.ssh/id_ed25519
```
```bash
ssh lab                          # instead of ssh juan@192.168.1.50
ssh lab "df -h && uptime"        # run one command, then exit
```

### Moving files
```bash
scp report.pdf lab:~/docs/                  # to the server
scp lab:~/logs/app.log .                    # from the server
scp -r website/ lab:/var/www/               # a whole folder

rsync -avz --progress website/ lab:/var/www/website/   # copies only what changed
rsync -avz --delete backup/ /mnt/usb/backup/           # make an exact mirror (careful with --delete!)
rsync -avzn website/ lab:/var/www/website/             # -n = dry run: just show
```

### Tunnels and persistent sessions
```bash
ssh -L 8080:localhost:80 lab     # open http://localhost:8080 = the server's port 80
tmux new -s work                 # a session that survives a dropped SSH connection
tmux attach -t work              # come back to it later
```

- `chmod 700 ~/.ssh` and `chmod 600 ~/.ssh/id_ed25519` — SSH refuses keys with permissions that are too open.
- The trailing `/` in rsync matters: `website/` = its contents; `website` = the folder itself.
""")),
("Hard", dict(title="Practice project: backup script na may rotation", title_en="Practice project: a backup script with rotation",
body="""
Gumawa ng script na nagba-backup ng isang folder bilang `.tar.gz` na may petsa, nagtatabi lang ng huling N backups, at nagla-log ng resulta. Patakbuhin ito araw-araw gamit ang cron.

**Mga hakbang**
1. Simulan sa `set -euo pipefail` at mga variable na may default (`${1:-...}`).
2. I-check na may source folder; gumawa ng destination kung wala pa.
3. Gumawa ng archive na may timestamp sa pangalan.
4. Burahin ang pinakalumang backups lampas sa `KEEP`.
5. Mag-log sa file, at mag-exit na may tamang code kapag may error.
6. I-schedule gamit ang `crontab -e`.

```bash
#!/usr/bin/env bash
# backup.sh — usage: ./backup.sh [source] [dest] [keep]
set -euo pipefail

SRC="${1:-$HOME/projects}"
DEST="${2:-$HOME/backups}"
KEEP="${3:-7}"
LOG="$DEST/backup.log"
STAMP="$(date +%Y-%m-%d_%H%M)"
NAME="$(basename "$SRC")_$STAMP.tar.gz"

log() { echo "$(date '+%F %T') $*" | tee -a "$LOG"; }

[[ -d "$SRC" ]] || { echo "Source not found: $SRC" >&2; exit 1; }
mkdir -p "$DEST"

log "Backing up $SRC -> $DEST/$NAME"
tar -czf "$DEST/$NAME" \\
    --exclude='node_modules' --exclude='.venv' --exclude='*.tmp' \\
    -C "$(dirname "$SRC")" "$(basename "$SRC")"
log "Done: $(du -h "$DEST/$NAME" | cut -f1)"

# rotation: itabi lang ang pinakabagong $KEEP
mapfile -t old < <(ls -1t "$DEST"/"$(basename "$SRC")"_*.tar.gz | tail -n +"$((KEEP + 1))")
for f in "${old[@]}"; do
    rm -- "$f"
    log "Removed old backup $(basename "$f")"
done
log "Backups kept: $(ls -1 "$DEST"/*.tar.gz | wc -l)"
```

```bash
chmod +x backup.sh
./backup.sh ~/projects ~/backups 7
tar -tzf ~/backups/projects_*.tar.gz | head     # tingnan ang laman
crontab -e
# 30 2 * * * /home/juan/bin/backup.sh >> /home/juan/backups/cron.log 2>&1
```

**I-test ang restore** (hindi backup ang hindi pa nasusubukang i-restore!):
```bash
mkdir /tmp/restore && tar -xzf ~/backups/projects_2026-12-01_0230.tar.gz -C /tmp/restore
diff -r ~/projects /tmp/restore/projects && echo "Restore OK"
```

**Dagdag na hamon:** kopyahin din sa ibang computer gamit ang `rsync`, at magpadala ng notification kapag nabigo.
""",
body_en="""
Write a script that backs up a folder as a dated `.tar.gz`, keeps only the last N backups, and logs the result. Run it daily with cron.

**Steps**
1. Start with `set -euo pipefail` and variables with defaults (`${1:-...}`).
2. Check that the source exists; create the destination if needed.
3. Create an archive with a timestamp in its name.
4. Delete the oldest backups beyond `KEEP`.
5. Log to a file, and exit with the right code on errors.
6. Schedule it with `crontab -e`.

```bash
#!/usr/bin/env bash
# backup.sh — usage: ./backup.sh [source] [dest] [keep]
set -euo pipefail

SRC="${1:-$HOME/projects}"
DEST="${2:-$HOME/backups}"
KEEP="${3:-7}"
LOG="$DEST/backup.log"
STAMP="$(date +%Y-%m-%d_%H%M)"
NAME="$(basename "$SRC")_$STAMP.tar.gz"

log() { echo "$(date '+%F %T') $*" | tee -a "$LOG"; }

[[ -d "$SRC" ]] || { echo "Source not found: $SRC" >&2; exit 1; }
mkdir -p "$DEST"

log "Backing up $SRC -> $DEST/$NAME"
tar -czf "$DEST/$NAME" \\
    --exclude='node_modules' --exclude='.venv' --exclude='*.tmp' \\
    -C "$(dirname "$SRC")" "$(basename "$SRC")"
log "Done: $(du -h "$DEST/$NAME" | cut -f1)"

# rotation: keep only the newest $KEEP
mapfile -t old < <(ls -1t "$DEST"/"$(basename "$SRC")"_*.tar.gz | tail -n +"$((KEEP + 1))")
for f in "${old[@]}"; do
    rm -- "$f"
    log "Removed old backup $(basename "$f")"
done
log "Backups kept: $(ls -1 "$DEST"/*.tar.gz | wc -l)"
```

```bash
chmod +x backup.sh
./backup.sh ~/projects ~/backups 7
tar -tzf ~/backups/projects_*.tar.gz | head     # look inside
crontab -e
# 30 2 * * * /home/juan/bin/backup.sh >> /home/juan/backups/cron.log 2>&1
```

**Test the restore** (a backup you've never restored isn't a backup!):
```bash
mkdir /tmp/restore && tar -xzf ~/backups/projects_2026-12-01_0230.tar.gz -C /tmp/restore
diff -r ~/projects /tmp/restore/projects && echo "Restore OK"
```

**Extra challenge:** also copy it to another computer with `rsync`, and send a notification when it fails.
""")),
],

"c": [
("Intermediate", dict(title="Command-line arguments at exit codes", title_en="Command-line arguments and exit codes",
body="""
Puwedeng tumanggap ang program ng input mula sa command line: `./calc 12 + 5`.

```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(int argc, char *argv[]) {
    // argc = ilan ang argument (kasama ang pangalan ng program)
    // argv = array ng strings: argv[0] = "./calc", argv[1] = "12", ...
    printf("argc = %d\\n", argc);
    for (int i = 0; i < argc; i++)
        printf("argv[%d] = \\"%s\\"\\n", i, argv[i]);

    if (argc != 4) {
        fprintf(stderr, "Usage: %s <num> <+|-|x|/> <num>\\n", argv[0]);
        return 1;                                  // non-zero = error
    }

    char *end;
    double a = strtod(argv[1], &end);
    if (*end != '\\0') { fprintf(stderr, "Not a number: %s\\n", argv[1]); return 2; }
    double b = strtod(argv[3], &end);
    if (*end != '\\0') { fprintf(stderr, "Not a number: %s\\n", argv[3]); return 2; }

    char op = argv[2][0];
    double r;
    switch (op) {
        case '+': r = a + b; break;
        case '-': r = a - b; break;
        case 'x': r = a * b; break;
        case '/':
            if (b == 0) { fprintf(stderr, "Division by zero\\n"); return 3; }
            r = a / b; break;
        default: fprintf(stderr, "Unknown operator %s\\n", argv[2]); return 1;
    }
    printf("%g %c %g = %g\\n", a, op, b, r);
    return 0;                                      // 0 = success
}
```

```bash
gcc calc.c -o calc
./calc 12 + 5          # 12 + 5 = 17
./calc 7 / 0; echo "exit code: $?"
./calc 3 x 4 && echo "ok"      # tumatakbo lang ang echo kapag 0 ang exit code
```

- Ang `x` ang gamit para sa multiplication dahil ang `*` ay nagiging listahan ng files sa shell (o i-quote: `'*'`).
- Ang **stderr** (`fprintf(stderr, ...)`) ay para sa error messages; ang **stdout** ay para sa tunay na output. Kaya puwedeng `./calc 1 + 2 > out.txt` nang hindi nahahalo ang errors.
- `strtod`/`strtol` na may `end` pointer — mas ligtas kaysa `atoi`, dahil nalalaman mo kung may maling character.
""",
body_en="""
A program can take input from the command line: `./calc 12 + 5`.

```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(int argc, char *argv[]) {
    // argc = number of arguments (including the program name)
    // argv = array of strings: argv[0] = "./calc", argv[1] = "12", ...
    printf("argc = %d\\n", argc);
    for (int i = 0; i < argc; i++)
        printf("argv[%d] = \\"%s\\"\\n", i, argv[i]);

    if (argc != 4) {
        fprintf(stderr, "Usage: %s <num> <+|-|x|/> <num>\\n", argv[0]);
        return 1;                                  // non-zero = error
    }

    char *end;
    double a = strtod(argv[1], &end);
    if (*end != '\\0') { fprintf(stderr, "Not a number: %s\\n", argv[1]); return 2; }
    double b = strtod(argv[3], &end);
    if (*end != '\\0') { fprintf(stderr, "Not a number: %s\\n", argv[3]); return 2; }

    char op = argv[2][0];
    double r;
    switch (op) {
        case '+': r = a + b; break;
        case '-': r = a - b; break;
        case 'x': r = a * b; break;
        case '/':
            if (b == 0) { fprintf(stderr, "Division by zero\\n"); return 3; }
            r = a / b; break;
        default: fprintf(stderr, "Unknown operator %s\\n", argv[2]); return 1;
    }
    printf("%g %c %g = %g\\n", a, op, b, r);
    return 0;                                      // 0 = success
}
```

```bash
gcc calc.c -o calc
./calc 12 + 5          # 12 + 5 = 17
./calc 7 / 0; echo "exit code: $?"
./calc 3 x 4 && echo "ok"      # echo only runs when the exit code is 0
```

- `x` is used for multiplication because the shell expands `*` into a list of files (or quote it: `'*'`).
- **stderr** (`fprintf(stderr, ...)`) is for error messages; **stdout** is for the real output. So `./calc 1 + 2 > out.txt` works without mixing in errors.
- `strtod`/`strtol` with an `end` pointer are safer than `atoi`, because you can tell when there's a bad character.
""")),
("Hard", dict(title="Practice project: student records", title_en="Practice project: student records",
body="""
Gumawa ng program na nag-iimbak ng student records sa array ng structs, nagse-save sa file, nagbabasa pabalik, at nagso-sort.

**Mga hakbang**
1. `struct Student` na may id, name (char array) at gpa.
2. `add_student()` na may bounds check (hindi lalampas sa `MAX`).
3. `save()` at `load()` gamit ang text file (isang linya bawat student).
4. `qsort` na may comparator para i-sort ayon sa GPA.
5. Function na naghahanap ayon sa id (linear search).
6. Laging i-check ang `fopen` at ang return value ng `fscanf`.

```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX 50
#define FILE_NAME "students.txt"

typedef struct {
    int id;
    char name[40];
    double gpa;
} Student;

static int add_student(Student list[], int *count, int id, const char *name, double gpa) {
    if (*count >= MAX) return 0;
    Student *s = &list[(*count)++];
    s->id = id;
    snprintf(s->name, sizeof s->name, "%s", name);
    s->gpa = gpa;
    return 1;
}

static int save(const Student list[], int count) {
    FILE *f = fopen(FILE_NAME, "w");
    if (!f) { perror("save"); return 0; }
    for (int i = 0; i < count; i++)
        fprintf(f, "%d|%s|%.2f\\n", list[i].id, list[i].name, list[i].gpa);
    fclose(f);
    return 1;
}

static int load(Student list[]) {
    FILE *f = fopen(FILE_NAME, "r");
    if (!f) { perror("load"); return 0; }
    int n = 0;
    while (n < MAX && fscanf(f, "%d|%39[^|]|%lf\\n", &list[n].id, list[n].name, &list[n].gpa) == 3)
        n++;
    fclose(f);
    return n;
}

static int by_gpa(const void *a, const void *b) {
    double x = ((const Student *)a)->gpa, y = ((const Student *)b)->gpa;
    return (x > y) - (x < y);                  // mas mababa = mas magaling
}

static const Student *find(const Student list[], int count, int id) {
    for (int i = 0; i < count; i++)
        if (list[i].id == id) return &list[i];
    return NULL;
}

static void print_all(const Student list[], int count) {
    printf("%-4s %-15s %s\\n", "ID", "Name", "GPA");
    for (int i = 0; i < count; i++)
        printf("%-4d %-15s %.2f\\n", list[i].id, list[i].name, list[i].gpa);
}

int main(void) {
    Student list[MAX];
    int count = 0;
    add_student(list, &count, 101, "Ana Santos", 1.50);
    add_student(list, &count, 102, "Ben Reyes", 2.25);
    add_student(list, &count, 103, "Cy Garcia", 1.25);
    add_student(list, &count, 104, "Di Mendoza", 1.75);

    if (!save(list, count)) return 1;
    Student loaded[MAX];
    int n = load(loaded);
    printf("Loaded %d students from %s\\n", n, FILE_NAME);

    qsort(loaded, n, sizeof loaded[0], by_gpa);
    print_all(loaded, n);

    const Student *s = find(loaded, n, 102);
    printf("Find 102: %s\\n", s ? s->name : "not found");
    printf("Find 999: %s\\n", find(loaded, n, 999) ? "found" : "not found");
    return 0;
}
```

**Dagdag na hamon:** gawing dynamic ang array (`malloc`/`realloc`), magdagdag ng menu gamit ang `fgets`, at gumamit ng binary file (`fwrite`/`fread`).
""",
body_en="""
Write a program that stores student records in an array of structs, saves them to a file, reads them back, and sorts them.

**Steps**
1. A `struct Student` with id, name (a char array) and gpa.
2. `add_student()` with a bounds check (never past `MAX`).
3. `save()` and `load()` using a text file (one line per student).
4. `qsort` with a comparator to sort by GPA.
5. A function that searches by id (linear search).
6. Always check `fopen` and the return value of `fscanf`.

```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX 50
#define FILE_NAME "students.txt"

typedef struct {
    int id;
    char name[40];
    double gpa;
} Student;

static int add_student(Student list[], int *count, int id, const char *name, double gpa) {
    if (*count >= MAX) return 0;
    Student *s = &list[(*count)++];
    s->id = id;
    snprintf(s->name, sizeof s->name, "%s", name);
    s->gpa = gpa;
    return 1;
}

static int save(const Student list[], int count) {
    FILE *f = fopen(FILE_NAME, "w");
    if (!f) { perror("save"); return 0; }
    for (int i = 0; i < count; i++)
        fprintf(f, "%d|%s|%.2f\\n", list[i].id, list[i].name, list[i].gpa);
    fclose(f);
    return 1;
}

static int load(Student list[]) {
    FILE *f = fopen(FILE_NAME, "r");
    if (!f) { perror("load"); return 0; }
    int n = 0;
    while (n < MAX && fscanf(f, "%d|%39[^|]|%lf\\n", &list[n].id, list[n].name, &list[n].gpa) == 3)
        n++;
    fclose(f);
    return n;
}

static int by_gpa(const void *a, const void *b) {
    double x = ((const Student *)a)->gpa, y = ((const Student *)b)->gpa;
    return (x > y) - (x < y);                  // lower = better
}

static const Student *find(const Student list[], int count, int id) {
    for (int i = 0; i < count; i++)
        if (list[i].id == id) return &list[i];
    return NULL;
}

static void print_all(const Student list[], int count) {
    printf("%-4s %-15s %s\\n", "ID", "Name", "GPA");
    for (int i = 0; i < count; i++)
        printf("%-4d %-15s %.2f\\n", list[i].id, list[i].name, list[i].gpa);
}

int main(void) {
    Student list[MAX];
    int count = 0;
    add_student(list, &count, 101, "Ana Santos", 1.50);
    add_student(list, &count, 102, "Ben Reyes", 2.25);
    add_student(list, &count, 103, "Cy Garcia", 1.25);
    add_student(list, &count, 104, "Di Mendoza", 1.75);

    if (!save(list, count)) return 1;
    Student loaded[MAX];
    int n = load(loaded);
    printf("Loaded %d students from %s\\n", n, FILE_NAME);

    qsort(loaded, n, sizeof loaded[0], by_gpa);
    print_all(loaded, n);

    const Student *s = find(loaded, n, 102);
    printf("Find 102: %s\\n", s ? s->name : "not found");
    printf("Find 999: %s\\n", find(loaded, n, 999) ? "found" : "not found");
    return 0;
}
```

**Extra challenge:** make the array dynamic (`malloc`/`realloc`), add a menu using `fgets`, and use a binary file (`fwrite`/`fread`).
""")),
],

"cpp": [
("Hard", dict(title="optional, variant at chrono", title_en="optional, variant and chrono",
body="""
```cpp
#include <chrono>
#include <iostream>
#include <map>
#include <optional>
#include <string>
#include <variant>
#include <vector>
using namespace std;

// optional: "baka walang resulta"
optional<int> findAge(const map<string, int>& ages, const string& name) {
    auto it = ages.find(name);
    if (it == ages.end()) return nullopt;
    return it->second;
}

// variant: isa sa ilang type (type-safe na union)
using Value = variant<int, double, string>;

string describe(const Value& v) {
    if (holds_alternative<int>(v))    return "int " + to_string(get<int>(v));
    if (holds_alternative<double>(v)) return "double " + to_string(get<double>(v));
    return "string \\"" + get<string>(v) + "\\"";
}

int main() {
    map<string, int> ages{{"Ana", 19}, {"Ben", 20}};
    for (string n : {"Ana", "Zed"}) {
        auto a = findAge(ages, n);
        cout << n << ": " << (a ? to_string(*a) : "unknown") << "\\n";
    }
    cout << findAge(ages, "Zed").value_or(-1) << "\\n";

    vector<Value> cells{42, 3.5, string("hello")};
    for (const auto& c : cells) cout << describe(c) << "\\n";

    // chrono: pagsukat ng oras ng code
    auto start = chrono::steady_clock::now();
    long long sum = 0;
    for (int i = 0; i < 5'000'000; i++) sum += i % 7;
    auto ms = chrono::duration_cast<chrono::milliseconds>(chrono::steady_clock::now() - start);
    cout << "sum = " << sum << (ms.count() < 2000 ? " (fast)" : " (slow)") << "\\n";

    using namespace chrono_literals;
    auto timeout = 1500ms;
    cout << chrono::duration_cast<chrono::seconds>(timeout).count() << "s\\n";
}
```

- **`optional<T>`** — mas malinaw kaysa magbalik ng `-1` o `nullptr` bilang "wala". `value_or(default)` para sa default.
- **`variant<A, B>`** — isang value na isa sa ilang type; mas ligtas kaysa `union`. Gamitin ang `std::visit` para sa mas malaking kaso.
- **`chrono`** — para sa oras at tagal. Gamitin ang `steady_clock` sa pagsukat (hindi naaapektuhan ng pagbabago ng orasan).
""",
body_en="""
```cpp
#include <chrono>
#include <iostream>
#include <map>
#include <optional>
#include <string>
#include <variant>
#include <vector>
using namespace std;

// optional: "there might be no result"
optional<int> findAge(const map<string, int>& ages, const string& name) {
    auto it = ages.find(name);
    if (it == ages.end()) return nullopt;
    return it->second;
}

// variant: one of several types (a type-safe union)
using Value = variant<int, double, string>;

string describe(const Value& v) {
    if (holds_alternative<int>(v))    return "int " + to_string(get<int>(v));
    if (holds_alternative<double>(v)) return "double " + to_string(get<double>(v));
    return "string \\"" + get<string>(v) + "\\"";
}

int main() {
    map<string, int> ages{{"Ana", 19}, {"Ben", 20}};
    for (string n : {"Ana", "Zed"}) {
        auto a = findAge(ages, n);
        cout << n << ": " << (a ? to_string(*a) : "unknown") << "\\n";
    }
    cout << findAge(ages, "Zed").value_or(-1) << "\\n";

    vector<Value> cells{42, 3.5, string("hello")};
    for (const auto& c : cells) cout << describe(c) << "\\n";

    // chrono: timing your code
    auto start = chrono::steady_clock::now();
    long long sum = 0;
    for (int i = 0; i < 5'000'000; i++) sum += i % 7;
    auto ms = chrono::duration_cast<chrono::milliseconds>(chrono::steady_clock::now() - start);
    cout << "sum = " << sum << (ms.count() < 2000 ? " (fast)" : " (slow)") << "\\n";

    using namespace chrono_literals;
    auto timeout = 1500ms;
    cout << chrono::duration_cast<chrono::seconds>(timeout).count() << "s\\n";
}
```

- **`optional<T>`** — clearer than returning `-1` or `nullptr` to mean "nothing". `value_or(default)` gives a default.
- **`variant<A, B>`** — a value that's one of several types; safer than a `union`. Use `std::visit` for bigger cases.
- **`chrono`** — for times and durations. Use `steady_clock` for measuring (it isn't affected by clock changes).
""")),
("Hard", dict(title="Practice project: inventory manager", title_en="Practice project: an inventory manager",
body="""
Gumawa ng inventory manager na gumagamit ng class, `map`, algorithms at file I/O.

**Mga hakbang**
1. `struct Item` (sku, name, qty, price) at isang `Inventory` class na may `map<string, Item>`.
2. Mga method: `add`, `sell` (nagtha-throw kapag kulang ang stock), `restock`.
3. `lowStock(threshold)` na nagbabalik ng `vector<Item>` na naka-sort.
4. `totalValue()` gamit ang `accumulate`.
5. `save`/`load` sa CSV gamit ang `ofstream`/`ifstream` at `getline`.
6. Sa `main`, subukan lahat at i-print ang ulat.

```cpp
#include <algorithm>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <map>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;

struct Item {
    string sku, name;
    int qty = 0;
    double price = 0;
};

class Inventory {
    map<string, Item> items;
public:
    void add(const Item& it) { items[it.sku] = it; }

    void sell(const string& sku, int n) {
        auto it = items.find(sku);
        if (it == items.end()) throw invalid_argument("no such SKU: " + sku);
        if (it->second.qty < n) throw runtime_error("not enough " + it->second.name);
        it->second.qty -= n;
    }

    void restock(const string& sku, int n) { items.at(sku).qty += n; }

    vector<Item> lowStock(int threshold) const {
        vector<Item> out;
        for (const auto& [sku, it] : items)
            if (it.qty <= threshold) out.push_back(it);
        sort(out.begin(), out.end(), [](const Item& a, const Item& b) { return a.qty < b.qty; });
        return out;
    }

    double totalValue() const {
        return accumulate(items.begin(), items.end(), 0.0,
                          [](double sum, const auto& p) { return sum + p.second.qty * p.second.price; });
    }

    void save(const string& path) const {
        ofstream f(path);
        for (const auto& [sku, it] : items) f << sku << ',' << it.name << ',' << it.qty << ',' << it.price << '\\n';
    }

    void load(const string& path) {
        ifstream f(path);
        if (!f) throw runtime_error("cannot open " + path);
        items.clear();
        string line;
        while (getline(f, line)) {
            stringstream ss(line);
            Item it; string qty, price;
            getline(ss, it.sku, ','); getline(ss, it.name, ',');
            getline(ss, qty, ','); getline(ss, price, ',');
            it.qty = stoi(qty); it.price = stod(price);
            items[it.sku] = it;
        }
    }

    void print() const {
        cout << left << setw(6) << "SKU" << setw(10) << "Item" << right << setw(5) << "Qty" << setw(10) << "Price" << "\\n";
        for (const auto& [sku, it] : items)
            cout << left << setw(6) << sku << setw(10) << it.name << right << setw(5) << it.qty
                 << setw(10) << fixed << setprecision(2) << it.price << "\\n";
    }
};

int main() {
    Inventory inv;
    inv.add({"P-01", "Ballpen", 120, 12});
    inv.add({"N-01", "Notebook", 8, 45});
    inv.add({"M-01", "Marker", 4, 35});

    try {
        inv.sell("P-01", 20);
        inv.sell("M-01", 10);              // kulang ang stock
    } catch (const exception& e) {
        cout << "Error: " << e.what() << "\\n";
    }
    inv.restock("N-01", 12);

    inv.save("inventory.csv");
    Inventory copy;
    copy.load("inventory.csv");
    copy.print();
    cout << "Total value: " << fixed << setprecision(2) << copy.totalValue() << "\\n";
    for (const auto& it : copy.lowStock(10)) cout << "LOW: " << it.name << " (" << it.qty << ")\\n";
}
```

**Dagdag na hamon:** magdagdag ng command loop (`add`, `sell`, `report`, `quit`) gamit ang `getline(cin, ...)`, at mag-log ng bawat benta na may oras gamit ang `chrono`.
""",
body_en="""
Build an inventory manager that uses a class, `map`, algorithms and file I/O.

**Steps**
1. A `struct Item` (sku, name, qty, price) and an `Inventory` class with a `map<string, Item>`.
2. Methods: `add`, `sell` (throws when stock is short), `restock`.
3. `lowStock(threshold)` returning a sorted `vector<Item>`.
4. `totalValue()` using `accumulate`.
5. `save`/`load` to CSV with `ofstream`/`ifstream` and `getline`.
6. In `main`, try everything and print a report.

```cpp
#include <algorithm>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <map>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;

struct Item {
    string sku, name;
    int qty = 0;
    double price = 0;
};

class Inventory {
    map<string, Item> items;
public:
    void add(const Item& it) { items[it.sku] = it; }

    void sell(const string& sku, int n) {
        auto it = items.find(sku);
        if (it == items.end()) throw invalid_argument("no such SKU: " + sku);
        if (it->second.qty < n) throw runtime_error("not enough " + it->second.name);
        it->second.qty -= n;
    }

    void restock(const string& sku, int n) { items.at(sku).qty += n; }

    vector<Item> lowStock(int threshold) const {
        vector<Item> out;
        for (const auto& [sku, it] : items)
            if (it.qty <= threshold) out.push_back(it);
        sort(out.begin(), out.end(), [](const Item& a, const Item& b) { return a.qty < b.qty; });
        return out;
    }

    double totalValue() const {
        return accumulate(items.begin(), items.end(), 0.0,
                          [](double sum, const auto& p) { return sum + p.second.qty * p.second.price; });
    }

    void save(const string& path) const {
        ofstream f(path);
        for (const auto& [sku, it] : items) f << sku << ',' << it.name << ',' << it.qty << ',' << it.price << '\\n';
    }

    void load(const string& path) {
        ifstream f(path);
        if (!f) throw runtime_error("cannot open " + path);
        items.clear();
        string line;
        while (getline(f, line)) {
            stringstream ss(line);
            Item it; string qty, price;
            getline(ss, it.sku, ','); getline(ss, it.name, ',');
            getline(ss, qty, ','); getline(ss, price, ',');
            it.qty = stoi(qty); it.price = stod(price);
            items[it.sku] = it;
        }
    }

    void print() const {
        cout << left << setw(6) << "SKU" << setw(10) << "Item" << right << setw(5) << "Qty" << setw(10) << "Price" << "\\n";
        for (const auto& [sku, it] : items)
            cout << left << setw(6) << sku << setw(10) << it.name << right << setw(5) << it.qty
                 << setw(10) << fixed << setprecision(2) << it.price << "\\n";
    }
};

int main() {
    Inventory inv;
    inv.add({"P-01", "Ballpen", 120, 12});
    inv.add({"N-01", "Notebook", 8, 45});
    inv.add({"M-01", "Marker", 4, 35});

    try {
        inv.sell("P-01", 20);
        inv.sell("M-01", 10);              // not enough stock
    } catch (const exception& e) {
        cout << "Error: " << e.what() << "\\n";
    }
    inv.restock("N-01", 12);

    inv.save("inventory.csv");
    Inventory copy;
    copy.load("inventory.csv");
    copy.print();
    cout << "Total value: " << fixed << setprecision(2) << copy.totalValue() << "\\n";
    for (const auto& it : copy.lowStock(10)) cout << "LOW: " << it.name << " (" << it.qty << ")\\n";
}
```

**Extra challenge:** add a command loop (`add`, `sell`, `report`, `quit`) with `getline(cin, ...)`, and log every sale with a timestamp using `chrono`.
""")),
],

"csharp": [
("Hard", dict(title="Delegates, events at lambdas", title_en="Delegates, events and lambdas",
body="""
Ang **delegate** ay variable na naglalaman ng **method**. Dito nakabase ang lambdas, LINQ at events (hal. pag-click ng button sa UI).

```csharp
// Mga built-in na delegate type: Func (may return) at Action (walang return)
Func<int, int, int> add = (a, b) => a + b;
Func<double, double> square = x => x * x;
Action<string> shout = msg => Console.WriteLine(msg.ToUpper() + "!");
Predicate<int> isEven = n => n % 2 == 0;

Console.WriteLine(add(3, 4));
Console.WriteLine(square(1.5));
shout("hello");
Console.WriteLine(isEven(10));

// Pagpasa ng function sa function
int Apply(int x, Func<int, int> f) => f(x);
Console.WriteLine(Apply(5, n => n * 10));

// Events: "ipaalam sa lahat ng nakikinig"
var timer = new Countdown();
timer.Tick += n => Console.WriteLine($"tick {n}");
timer.Finished += () => Console.WriteLine("Done!");
timer.Run(3);

class Countdown
{
    public event Action<int> Tick;       // may parameter
    public event Action Finished;        // walang parameter

    public void Run(int from)
    {
        for (int i = from; i > 0; i--)
            Tick?.Invoke(i);             // ?. = tawagin lang kung may nakikinig
        Finished?.Invoke();
    }
}
```

| Type | Ibig sabihin | Halimbawa |
|---|---|---|
| `Action` | walang input, walang output | `() => Console.WriteLine("hi")` |
| `Action<T>` | may input, walang output | `s => Console.WriteLine(s)` |
| `Func<T, TResult>` | may input at output | `x => x * 2` |
| `Predicate<T>` | input → `bool` | `n => n > 0` |

- Ang `+=` ay nagdadagdag ng "listener"; ang `-=` ay nag-aalis. Ganito gumagana ang `button.Click += ...` sa WinForms/WPF at ang mga event sa Unity.
- Ang `event` ay nagpoprotekta sa delegate: ang labas ng class ay puwede lang mag-`+=`/`-=`, hindi mag-invoke o magpalit nang buo.
""",
body_en="""
A **delegate** is a variable that holds a **method**. Lambdas, LINQ and events (e.g. a button click in a UI) are built on it.

```csharp
// Built-in delegate types: Func (returns a value) and Action (returns nothing)
Func<int, int, int> add = (a, b) => a + b;
Func<double, double> square = x => x * x;
Action<string> shout = msg => Console.WriteLine(msg.ToUpper() + "!");
Predicate<int> isEven = n => n % 2 == 0;

Console.WriteLine(add(3, 4));
Console.WriteLine(square(1.5));
shout("hello");
Console.WriteLine(isEven(10));

// Passing a function to a function
int Apply(int x, Func<int, int> f) => f(x);
Console.WriteLine(Apply(5, n => n * 10));

// Events: "notify everyone who's listening"
var timer = new Countdown();
timer.Tick += n => Console.WriteLine($"tick {n}");
timer.Finished += () => Console.WriteLine("Done!");
timer.Run(3);

class Countdown
{
    public event Action<int> Tick;       // with a parameter
    public event Action Finished;        // without a parameter

    public void Run(int from)
    {
        for (int i = from; i > 0; i--)
            Tick?.Invoke(i);             // ?. = call only if someone is listening
        Finished?.Invoke();
    }
}
```

| Type | Meaning | Example |
|---|---|---|
| `Action` | no input, no output | `() => Console.WriteLine("hi")` |
| `Action<T>` | input, no output | `s => Console.WriteLine(s)` |
| `Func<T, TResult>` | input and output | `x => x * 2` |
| `Predicate<T>` | input → `bool` | `n => n > 0` |

- `+=` adds a "listener"; `-=` removes one. That's how `button.Click += ...` works in WinForms/WPF and how events work in Unity.
- `event` protects the delegate: code outside the class can only `+=`/`-=`, not invoke or replace it.
""")),
("Hard", dict(title="Practice project: to-do app na naka-save sa JSON", title_en="Practice project: a to-do app saved to JSON",
body="""
Gumawa ng command-based na to-do app: magdagdag, tapusin, burahin, at ilista — at naka-save lahat sa `todos.json`.

**Mga hakbang**
1. `record TodoItem(int Id, string Title, bool Done, DateOnly? Due)`.
2. `TodoStore` class na nagbabasa/nagsusulat ng JSON (`System.Text.Json`).
3. Mga method: `Add`, `Complete`, `Remove`, `List` — ibinabalik ang `bool` kung nagtagumpay.
4. Isang `Run(string command)` na nagpa-parse ng utos gaya ng `add Review notes`.
5. Sa totoong app, babasahin ang mga utos mula sa `Console.ReadLine()` sa loob ng loop. Dito, isang listahan ng utos ang ginamit para makita agad ang resulta.

```csharp
using System.Text.Json;

var store = new TodoStore("todos.json");
store.Clear();
string[] commands =
{
    "add Review notes for IT 413",
    "add Submit project due:2026-12-05",
    "add Buy load",
    "done 1",
    "remove 3",
    "done 9",
    "list"
};
foreach (string cmd in commands)
{
    Console.WriteLine($"> {cmd}");
    Console.WriteLine(store.Run(cmd));
}

record TodoItem(int Id, string Title, bool Done, DateOnly? Due);

class TodoStore
{
    private readonly string path;
    private List<TodoItem> items;

    public TodoStore(string path)
    {
        this.path = path;
        items = File.Exists(path)
            ? JsonSerializer.Deserialize<List<TodoItem>>(File.ReadAllText(path)) ?? new()
            : new();
    }

    public void Clear() { items.Clear(); Save(); }

    private void Save() =>
        File.WriteAllText(path, JsonSerializer.Serialize(items, new JsonSerializerOptions { WriteIndented = true }));

    public string Run(string command)
    {
        string[] parts = command.Split(' ', 2);
        string verb = parts[0].ToLower();
        string arg = parts.Length > 1 ? parts[1] : "";
        return verb switch
        {
            "add" => Add(arg),
            "done" when int.TryParse(arg, out int id) => Complete(id) ? $"Completed #{id}" : $"No task #{id}",
            "remove" when int.TryParse(arg, out int id) => Remove(id) ? $"Removed #{id}" : $"No task #{id}",
            "list" => List(),
            _ => "Unknown command"
        };
    }

    private string Add(string text)
    {
        DateOnly? due = null;
        int i = text.IndexOf(" due:");
        if (i >= 0 && DateOnly.TryParse(text[(i + 5)..], out var d)) { due = d; text = text[..i]; }
        int id = items.Count == 0 ? 1 : items.Max(t => t.Id) + 1;
        items.Add(new TodoItem(id, text.Trim(), false, due));
        Save();
        return $"Added #{id}";
    }

    private bool Complete(int id)
    {
        int i = items.FindIndex(t => t.Id == id);
        if (i < 0) return false;
        items[i] = items[i] with { Done = true };
        Save();
        return true;
    }

    private bool Remove(int id)
    {
        bool ok = items.RemoveAll(t => t.Id == id) > 0;
        if (ok) Save();
        return ok;
    }

    private string List() => string.Join("\\n", items.Select(t =>
        $"[{(t.Done ? "x" : " ")}] #{t.Id} {t.Title}{(t.Due is { } d ? $" (due {d:yyyy-MM-dd})" : "")}"));
}
```

**Dagdag na hamon:** palitan ang listahan ng utos ng `while ((line = Console.ReadLine()) != "quit")`, magdagdag ng `undo` gamit ang `Stack`, at gawin itong Web API gamit ang ASP.NET Core Minimal API.
""",
body_en="""
Build a command-based to-do app: add, complete, remove and list tasks — all saved to `todos.json`.

**Steps**
1. `record TodoItem(int Id, string Title, bool Done, DateOnly? Due)`.
2. A `TodoStore` class that reads/writes JSON (`System.Text.Json`).
3. Methods: `Add`, `Complete`, `Remove`, `List` — returning a `bool` for success.
4. A `Run(string command)` that parses commands like `add Review notes`.
5. In a real app, the commands would come from `Console.ReadLine()` in a loop. Here a list of commands is used so you can see the result right away.

```csharp
using System.Text.Json;

var store = new TodoStore("todos.json");
store.Clear();
string[] commands =
{
    "add Review notes for IT 413",
    "add Submit project due:2026-12-05",
    "add Buy load",
    "done 1",
    "remove 3",
    "done 9",
    "list"
};
foreach (string cmd in commands)
{
    Console.WriteLine($"> {cmd}");
    Console.WriteLine(store.Run(cmd));
}

record TodoItem(int Id, string Title, bool Done, DateOnly? Due);

class TodoStore
{
    private readonly string path;
    private List<TodoItem> items;

    public TodoStore(string path)
    {
        this.path = path;
        items = File.Exists(path)
            ? JsonSerializer.Deserialize<List<TodoItem>>(File.ReadAllText(path)) ?? new()
            : new();
    }

    public void Clear() { items.Clear(); Save(); }

    private void Save() =>
        File.WriteAllText(path, JsonSerializer.Serialize(items, new JsonSerializerOptions { WriteIndented = true }));

    public string Run(string command)
    {
        string[] parts = command.Split(' ', 2);
        string verb = parts[0].ToLower();
        string arg = parts.Length > 1 ? parts[1] : "";
        return verb switch
        {
            "add" => Add(arg),
            "done" when int.TryParse(arg, out int id) => Complete(id) ? $"Completed #{id}" : $"No task #{id}",
            "remove" when int.TryParse(arg, out int id) => Remove(id) ? $"Removed #{id}" : $"No task #{id}",
            "list" => List(),
            _ => "Unknown command"
        };
    }

    private string Add(string text)
    {
        DateOnly? due = null;
        int i = text.IndexOf(" due:");
        if (i >= 0 && DateOnly.TryParse(text[(i + 5)..], out var d)) { due = d; text = text[..i]; }
        int id = items.Count == 0 ? 1 : items.Max(t => t.Id) + 1;
        items.Add(new TodoItem(id, text.Trim(), false, due));
        Save();
        return $"Added #{id}";
    }

    private bool Complete(int id)
    {
        int i = items.FindIndex(t => t.Id == id);
        if (i < 0) return false;
        items[i] = items[i] with { Done = true };
        Save();
        return true;
    }

    private bool Remove(int id)
    {
        bool ok = items.RemoveAll(t => t.Id == id) > 0;
        if (ok) Save();
        return ok;
    }

    private string List() => string.Join("\\n", items.Select(t =>
        $"[{(t.Done ? "x" : " ")}] #{t.Id} {t.Title}{(t.Due is { } d ? $" (due {d:yyyy-MM-dd})" : "")}"));
}
```

**Extra challenge:** replace the command list with `while ((line = Console.ReadLine()) != "quit")`, add `undo` using a `Stack`, and turn it into a Web API with an ASP.NET Core Minimal API.
""")),
],
}

TIPS = {
"git": {
 "Pagtingin ng mga pagbabago at history": [("tip", "Ang `git log --oneline --graph --all` ang pinakamabilis na paraan para makita ang buong larawan ng branches. Gawin itong alias: `git config --global alias.lg \"log --oneline --graph --all\"`.",
   "`git log --oneline --graph --all` is the fastest way to see the whole picture of your branches. Make it an alias: `git config --global alias.lg \"log --oneline --graph --all\"`.")],
 "Merge conflicts": [("tip", "Gumamit ng editor na may conflict view (VS Code: \"Accept Current / Incoming / Both\"). Pagkatapos, laging patakbuhin at i-test ang code bago mag-commit ng merge.",
   "Use an editor with a conflict view (VS Code: \"Accept Current / Incoming / Both\"). Afterwards, always run and test the code before committing the merge.")],
 "Rebase, cherry-pick at malinis na history": [("warn", "Huwag mag-rebase ng commits na na-push na at ginagamit na ng iba. Ang rebase ay para sa sarili mong local na branch bago mo ito i-share.",
   "Never rebase commits that are already pushed and used by others. Rebase is for your own local branch before you share it.")],
},
"java": {
 "Strings at StringBuilder": [("warn", "Ang `==` sa String ay nagko-compare ng reference, hindi ng laman. Laging `a.equals(b)` — o `\"text\".equals(input)` para iwas `NullPointerException` kapag `null` ang input.",
   "`==` on Strings compares references, not contents. Always use `a.equals(b)` — or `\"text\".equals(input)` to avoid a `NullPointerException` when the input is `null`.")],
 "Exceptions": [("tip", "Huwag mag-`catch (Exception e) {}` na walang laman. Kahit papaano, i-log ang error (`e.printStackTrace()` habang nag-aaral) para makita mo kung ano ang nangyari.",
   "Never write an empty `catch (Exception e) {}`. At least log the error (`e.printStackTrace()` while learning) so you can see what happened.")],
 "Lambdas, Comparator at Streams": [("tip", "Ang streams ay para sa pagbabago ng data (filter → map → collect). Para sa simpleng loop na may side effects (pag-print, pag-save), mas malinaw pa rin ang ordinaryong `for`.",
   "Streams are for transforming data (filter → map → collect). For a simple loop with side effects (printing, saving), a plain `for` is still clearer.")],
},
"linux": {
 "Permissions basics": [("warn", "Huwag kailanman gamitin ang `chmod 777` para \"ayusin\" ang permission error. Hanapin kung sino ang dapat may-ari (`chown`) at bigyan lang ng kailangang permission (`644` sa files, `755` sa folders at scripts).",
   "Never use `chmod 777` to \"fix\" a permission error. Figure out who should own it (`chown`) and grant only what's needed (`644` for files, `755` for folders and scripts).")],
 "Redirection at pipes": [("tip", "Bumuo ng pipeline nang paisa-isa: patakbuhin ang unang command, tingnan ang output, saka idagdag ang `| susunod`. Mas madaling makita kung saan nagkamali.",
   "Build pipelines one step at a time: run the first command, look at the output, then add `| next`. It's much easier to see where it went wrong.")],
 "Processes at jobs": [("tip", "Unahin ang `kill PID` (SIGTERM) para makapaglinis ang program. Gamitin lang ang `kill -9` kapag talagang ayaw tumigil.",
   "Try `kill PID` (SIGTERM) first so the program can clean up. Use `kill -9` only when it really won't stop.")],
},
"c": {
 "Pointers": [("tip", "I-initialize ang bawat pointer — sa tamang address o sa `NULL` — at i-check bago gamitin. Ang hindi na-initialize na pointer ay tumuturo sa random na lugar.",
   "Initialize every pointer — to a real address or to `NULL` — and check it before use. An uninitialized pointer points somewhere random.")],
 "Structs, typedef at enum": [("tip", "Ipasa ang malalaking struct bilang pointer (`const Student *s`) para hindi kinokopya ang buong struct sa bawat tawag.",
   "Pass large structs by pointer (`const Student *s`) so the whole struct isn't copied on every call.")],
 "File I/O": [("warn", "Laging i-check kung `NULL` ang `fopen` (wala ang file, walang permission) at isara ang bawat file gamit ang `fclose`. Gamitin ang `perror(\"fopen\")` para makita ang dahilan.",
   "Always check whether `fopen` returned `NULL` (missing file, no permission) and close every file with `fclose`. Use `perror(\"fopen\")` to see the reason.")],
},
"cpp": {
 "std::string": [("tip", "Gamitin ang `std::string` at hindi `char[]` sa C++. Para sa parameter na babasahin lang, `const std::string&` o `std::string_view`.",
   "Use `std::string`, not `char[]`, in C++. For a parameter you only read, use `const std::string&` or `std::string_view`.")],
 "Classes at objects": [("tip", "I-initialize ang members gamit ang **member initializer list** (`Student(string n) : name(std::move(n)) {}`) o default values sa declaration (`int year = 1;`).",
   "Initialize members with a **member initializer list** (`Student(string n) : name(std::move(n)) {}`) or default values in the declaration (`int year = 1;`).")],
 "Lambdas at algorithms": [("tip", "Bago magsulat ng sariling loop, tingnan kung may algorithm na: `sort`, `find_if`, `count_if`, `accumulate`, `any_of`. Mas maikli at mas mahirap magkamali.",
   "Before writing your own loop, check for an algorithm: `sort`, `find_if`, `count_if`, `accumulate`, `any_of`. Shorter and harder to get wrong.")],
},
"csharp": {
 "Variables, types at Console": [("tip", "Gamitin ang `var` kapag halata ang type (`var list = new List<string>();`). Isulat nang buo ang type kapag hindi halata (`decimal total = GetTotal();`).",
   "Use `var` when the type is obvious (`var list = new List<string>();`). Write the type out when it isn't (`decimal total = GetTotal();`).")],
 "Input at type conversion": [("warn", "Ang `Console.ReadLine()` ay puwedeng magbalik ng `null` (hal. kapag pinindot ang Ctrl+Z/Ctrl+D). Ang `TryParse` ay ligtas dito — nagbabalik lang ito ng `false`.",
   "`Console.ReadLine()` can return `null` (e.g. when Ctrl+Z/Ctrl+D is pressed). `TryParse` handles that safely — it just returns `false`.")],
 "Classes, objects at properties": [("tip", "Sundin ang naming convention ng C#: `PascalCase` para sa classes, methods at properties (`GetTotal`, `Name`); `camelCase` para sa local variables at parameters (`total`, `name`); `_camelCase` para sa private fields.",
   "Follow C# naming conventions: `PascalCase` for classes, methods and properties (`GetTotal`, `Name`); `camelCase` for locals and parameters (`total`, `name`); `_camelCase` for private fields.")],
 "LINQ: pag-query ng data": [("why", "Ang LINQ ay nagpapakita ng **ano** ang gusto mo (`Where`, `OrderBy`), hindi **paano** (mga loop at temporary list). Kaya mas maikli at mas madaling basahin.",
   "LINQ describes **what** you want (`Where`, `OrderBy`), not **how** (loops and temporary lists). That's why it's shorter and easier to read.")],
},
}
