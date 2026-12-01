FILE, LANG, ICON, TITLE = "git", "bash", "🌿", "Git & GitHub"
TIER = "easy"
BLURB = "Version control: i-save ang history ng code mo, bumalik sa dati, at makipag-collab sa group."

PANES = [
dict(tab="Start Here", lessons=[
dict(title="Ano ang Git at bakit kailangan mo ito", body="""
Ang **Git** ay *version control system*: nire-record nito ang bawat pagbabago sa project mo bilang **snapshot** (commit). Puwede kang bumalik sa kahit anong snapshot, makita kung sino ang nagbago ng ano, at sabay-sabay na magtrabaho ang group nang hindi nag-o-overwrite ng code ng isa't isa.

| Walang Git | May Git |
|---|---|
| `final.zip`, `final2.zip`, `final_talaga.zip` | isang folder, buong history sa loob |
| "Sino nagbura ng function ko?!" | `git log` / `git blame` |
| nagpapasahan ng files sa Messenger | `git push` / `git pull` |
| nasira ang code, hindi alam ibalik | `git restore` / `git revert` |

**Git vs GitHub:** ang **Git** ay ang tool sa computer mo (gumagana offline!). Ang **GitHub** (o GitLab, Bitbucket) ay website kung saan naka-host ang kopya ng repository para sa backup at collaboration.

**Install:** git-scm.com (Windows — kasama na ang *Git Bash*), `sudo apt install git` (Linux).
```bash
git --version
git config --global user.name "Juan Dela Cruz"
git config --global user.email "email@example.com"
git config --global init.defaultBranch main
git config --global core.editor "code --wait"     # VS Code bilang editor (optional)
```
"""),
dict(title="Paano mag-isip sa Git: ang 3 lugar", body="""
```text
 Working directory  ──git add──►  Staging area  ──git commit──►  Repository (.git)
 (mga file na            (mga pagbabagong            (permanenteng history
  ine-edit mo)            isasama sa susunod           ng snapshots)
                          na commit)
                                                         │ git push
                                                         ▼
                                                  Remote (GitHub)
```
- **Working directory** — ang mga file na nakikita at ine-edit mo.
- **Staging area** — "shopping cart": pinipili mo kung aling pagbabago ang isasama sa snapshot.
- **Repository** — ang history, nakatago sa `.git/` folder.
- **Remote** — kopya sa ibang lugar (GitHub).

**Ang araw-araw na cycle:** `edit` → `git status` → `git add` → `git commit` → (`git push`). Iyan ang 90% ng paggamit ng Git.

> **Ugali:** mag-commit nang madalas, maliit, at may malinaw na message. Isang commit = isang lohikal na pagbabago ("Add login form validation"), hindi "updates".
"""),
]),

dict(tab="Easy", lessons=[
dict(title="Paggawa ng repository at unang commit", body="""
```bash
mkdir my-project && cd my-project
git init                          # gawing Git repository (gumagawa ng .git/)
echo "# My Project" > README.md
git status                        # ano ang nagbago? (laging tingnan ito)
git add README.md                 # i-stage ang isang file
git add .                         # i-stage LAHAT ng pagbabago sa folder
git commit -m "Initial commit"    # i-save ang snapshot
git log --oneline                 # history
```
**Kumuha ng existing na project mula GitHub:**
```bash
git clone https://github.com/user/repo.git
cd repo
```
**Magandang commit message:**
```text
Add student search by name           <- maikling summary, imperative, ~50 chars

Search is case-insensitive and ignores leading spaces.   <- (optional) detalye kung bakit
```
"""),
dict(title=".gitignore: mga file na hindi dapat i-commit", body="""
Gumawa ng file na `.gitignore` sa root ng project:
```text
# Dependencies (puwedeng i-install ulit)
node_modules/
vendor/
venv/
__pycache__/

# Build output
*.o
*.class
*.exe
build/
dist/

# Secrets at local config — HUWAG I-COMMIT
.env
config.local.php
*.key

# OS/editor files
.DS_Store
Thumbs.db
.vscode/
```
> **Kapag na-commit mo na ang password o API key, ituring itong nakompromiso** — palitan ang password, kahit burahin mo pa ang file sa susunod na commit (nasa history pa rin ito).

Kung na-commit na ang file bago mo nalagay sa `.gitignore`:
```bash
git rm --cached secret.env      # tanggalin sa Git pero iwan ang file sa computer
git commit -m "Stop tracking secret.env"
```
"""),
dict(title="Pagtingin ng mga pagbabago at history", body="""
```bash
git status                     # buod: anong nabago, naka-stage, untracked
git diff                       # pagbabagong HINDI pa naka-stage
git diff --staged              # pagbabagong naka-stage na (isasama sa commit)
git log                        # buong history
git log --oneline --graph --all   # maikling history na may branch diagram
git log -p file.py             # history ng isang file, kasama ang diff
git show a1b2c3d               # detalye ng isang commit
git blame file.py              # sino at kailan binago ang bawat linya
```
Ang bawat commit ay may **hash** (hal. `a1b2c3d`) — ang ID nito. Sapat na ang unang 7 characters.
"""),
dict(title="Pag-undo ng mga pagkakamali", body="""
| Sitwasyon | Command |
|---|---|
| Gusto kong itapon ang pagbabago sa file (hindi pa naka-stage) | `git restore file.py` |
| Na-stage ko pero ayaw ko pa isama | `git restore --staged file.py` |
| Mali ang message ng huling commit / may nakalimutang file | `git add nakalimutan.py` tapos `git commit --amend` |
| I-undo ang huling commit pero itago ang changes | `git reset --soft HEAD~1` |
| I-undo ang commit na na-push na (ligtas) | `git revert a1b2c3d` (gumagawa ng bagong commit na baligtad) |
| Bumalik pansamantala sa lumang version para tingnan | `git switch --detach a1b2c3d`, tapos `git switch main` |
| Itago muna ang hindi pa tapos na trabaho | `git stash`, tapos `git stash pop` |
| "Nawala" ang commit ko | `git reflog` — listahan ng lahat ng pinuntahan ng HEAD |

> **Babala:** ang `git reset --hard` ay nagbubura ng hindi pa naka-commit na pagbabago nang walang undo. At **huwag** mag-`reset`/`--amend` ng commits na na-push na sa shared branch — gumamit ng `revert`.
"""),
]),

dict(tab="Intermediate", lessons=[
dict(title="Branches", body="""
Ang **branch** ay hiwalay na linya ng development. Gumawa ka ng feature sa sariling branch nang hindi ginagalaw ang gumaganang `main`.
```text
main:     A───B───────────E (merge)
               \\         /
feature:        C───D───
```
```bash
git branch                       # listahan (* = kasalukuyan)
git switch -c feature/login      # gumawa at lumipat sa bagong branch
# ... edit, add, commit ...
git switch main                  # bumalik sa main
git merge feature/login          # isama ang feature sa main
git branch -d feature/login      # burahin ang branch (tapos na)
```
**Naming:** `feature/search`, `fix/login-crash`, `docs/readme`.

**Rule para sa group projects:** walang direktang nagco-commit sa `main`. Lahat dumadaan sa branch → Pull Request → review → merge.
"""),
dict(title="Merge conflicts", body="""
Nangyayari ang **conflict** kapag binago ng dalawang branch ang **parehong linya**. Hindi alam ni Git kung alin ang tama, kaya ikaw ang magpapasya.
```text
<<<<<<< HEAD
$price = $base * 1.12;
=======
$price = $base + $tax;
>>>>>>> feature/tax
```
**Paano ayusin:**
1. `git status` — makikita kung aling files ang may conflict.
2. Buksan ang file, hanapin ang `<<<<<<<`. Ang taas ay sa branch mo (`HEAD`), ang baba ay sa papasok na branch.
3. I-edit para matira ang tamang code, **burahin ang `<<<<<<<`, `=======`, `>>>>>>>` markers**.
4. `git add file.php` → `git commit`.

May magandang conflict tool ang VS Code ("Accept Current / Incoming / Both").
Kung gusto mong umatras: `git merge --abort`.

> Iwas conflict: mag-`git pull` bago magsimula, maliliit at madalas na commits, at hatiin ang trabaho ng group ayon sa files/features.
"""),
dict(title="GitHub: remote, push, pull", body="""
```bash
# Ikonekta ang local repo sa bagong (empty) GitHub repo
git remote add origin https://github.com/username/my-project.git
git push -u origin main           # unang push; -u = tandaan ang upstream
git push                          # mga susunod na push

git pull                          # kunin at isama ang bagong commits mula sa remote
git fetch                         # kunin lang, huwag pang isama (para tingnan muna)
git remote -v                     # tingnan ang remotes
git push -u origin feature/login  # i-push ang branch
```
**Authentication:** hindi na tinatanggap ng GitHub ang password sa command line. Gumamit ng:
- **SSH key** (recommended):
```bash
ssh-keygen -t ed25519 -C "email@example.com"
cat ~/.ssh/id_ed25519.pub         # kopyahin, idikit sa GitHub → Settings → SSH keys
git remote set-url origin git@github.com:username/my-project.git
```
- o **Personal Access Token** bilang password, o ang **GitHub Desktop** / **GitHub CLI** (`gh auth login`).
"""),
dict(title="Group workflow: fork, pull request, code review", body="""
**Workflow para sa group project (iisang repo, maraming collaborator):**
1. Ang leader ay gumagawa ng repo at ina-add ang members (Settings → Collaborators).
2. Bawat member: `git clone` ng repo.
3. Bago magsimula: `git switch main && git pull`.
4. Gumawa ng branch: `git switch -c feature/inventory-page`.
5. Mag-commit nang paunti-unti, tapos `git push -u origin feature/inventory-page`.
6. Sa GitHub: **Compare & pull request** → isulat kung ano ang ginawa → humingi ng reviewer.
7. Ang reviewer ay nagbabasa, nagko-comment, nag-a-approve.
8. **Merge** sa GitHub → lahat ay mag-`git pull` sa main.

**Fork workflow** (open source / walang write access): Fork sa GitHub → clone ng fork mo → branch → push sa fork → Pull Request papunta sa original.

**Iba pang GitHub features:** *Issues* (task/bug tracking), *Projects* (kanban board), *README.md* (front page ng repo, nakasulat sa Markdown), *Releases*, *GitHub Pages* (libreng hosting ng static website).
"""),
]),

dict(tab="Hard", lessons=[
dict(title="Rebase, cherry-pick at malinis na history", body="""
**Rebase** — ilipat ang commits mo sa ibabaw ng pinakabagong `main` (linear na history imbes na merge commit):
```bash
git switch feature/login
git fetch origin
git rebase origin/main            # i-replay ang commits mo sa ibabaw ng main
# kapag may conflict: ayusin, git add, git rebase --continue (o --abort)
git push --force-with-lease       # kailangan dahil nagbago ang history ng branch mo
```
**Interactive rebase** — linisin ang sariling commits bago mag-PR (pagsamahin, palitan ang message, ayusin ang order):
```bash
git rebase -i HEAD~3              # pick / squash / reword / drop
```
**Cherry-pick** — kopyahin ang isang partikular na commit papunta sa kasalukuyang branch:
```bash
git cherry-pick a1b2c3d
```
> **Golden rule ng rebase:** huwag i-rebase ang commits na ginagamit na ng ibang tao (hal. `main`). Sariling feature branch lang.
"""),
dict(title="Tags, releases at semantic versioning", body="""
```bash
git tag v1.0.0                       # lightweight tag
git tag -a v1.1.0 -m "Add reports"   # annotated tag (recommended)
git push origin --tags
git switch --detach v1.0.0           # tingnan ang code sa version na iyon
```
**Semantic versioning: `MAJOR.MINOR.PATCH`**
| Palitan | Kapag... |
|---|---|
| MAJOR (2.0.0) | may breaking change (hindi na compatible sa luma) |
| MINOR (1.1.0) | may bagong feature, compatible pa rin |
| PATCH (1.0.1) | bug fix lang |
"""),
dict(title="Debugging gamit ang Git: bisect", body="""
Gumagana kahapon, sira ngayon, at 40 commits ang pagitan? Ang `git bisect` ay gumagawa ng **binary search** sa history para hanapin ang commit na sumira.
```bash
git bisect start
git bisect bad                 # sira ang kasalukuyang version
git bisect good v1.0.0         # gumagana ito noon
# Ililipat ka ni Git sa commit sa gitna. I-test, tapos sabihin:
git bisect good                # o: git bisect bad
# ...ulitin hanggang ituro ang salarin...
git bisect reset               # bumalik sa dati
```
40 commits → mga 6 na test lang (log₂ 40). Ito ang binary search na natutunan mo sa algorithms!
"""),
dict(title="Mga karaniwang problema at solusyon", body="""
| Problema | Solusyon |
|---|---|
| `rejected ... fetch first` sa push | may bagong commits sa remote: `git pull` (ayusin ang conflict kung meron), saka `git push` |
| `not a git repository` | wala ka sa folder ng project, o hindi pa `git init` |
| Nag-commit sa `main` imbes na branch | `git switch -c feature/x` (dala ang commits), tapos `git switch main && git reset --hard origin/main` |
| Napakalaking file / na-commit ang `node_modules` | idagdag sa `.gitignore`, `git rm -r --cached node_modules`, commit |
| `detached HEAD` | `git switch main` (o `git switch -c bagong-branch` para i-save ang ginawa mo roon) |
| Line endings na nagbabago sa Windows | `git config --global core.autocrlf true` |
| Nakalimutan kung nasaan ka | `git status` at `git log --oneline --graph --all` |
"""),
dict(title="Susunod na hakbang", body="""
1. Ilagay sa Git **lahat** ng projects mo mula ngayon — kahit solo.
2. Gumawa ng **GitHub profile** na may README at mga maayos na repo (portfolio ito para sa OJT/trabaho).
3. Sa susunod na group project, gamitin ang branch → Pull Request → review workflow.
4. I-host ang HTML/CSS site mo sa **GitHub Pages** (Settings → Pages → piliin ang branch).
5. Subukan ang **GitHub Actions** para awtomatikong mag-run ng tests sa bawat push (tingnan sa ibaba).

```text
# .github/workflows/test.yml — halimbawa para sa Python project
name: tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: "3.12" }
      - run: pip install -r requirements.txt pytest
      - run: pytest
```
"""),
]),

dict(tab="Cheat Sheet", lessons=[
dict(title="Git quick reference", cheat=True, body="""
| Command | Gamit |
|---|---|
| `git init` / `git clone URL` | gumawa / kumopya ng repo |
| `git status` | ano ang nagbago |
| `git add file` / `git add .` | i-stage |
| `git commit -m "msg"` | i-save ang snapshot |
| `git log --oneline --graph --all` | history |
| `git diff` / `git diff --staged` | tingnan ang pagbabago |
| `git restore file` | itapon ang pagbabago |
| `git restore --staged file` | i-unstage |
| `git commit --amend` | ayusin ang huling commit |
| `git revert HASH` | ligtas na i-undo ang commit |
| `git reset --soft HEAD~1` | i-undo ang huling commit, itago ang changes |
| `git stash` / `git stash pop` | itago / ibalik ang hindi pa tapos |
| `git branch` / `git switch -c name` | branches |
| `git merge branch` | pagsamahin |
| `git rebase main` | ilipat sa ibabaw ng main |
| `git remote add origin URL` | ikonekta sa GitHub |
| `git push -u origin branch` / `git push` | i-upload |
| `git pull` / `git fetch` | kunin ang bago |
| `git tag -a v1.0.0 -m ""` | version tag |
| `git reflog` | hanapin ang "nawalang" commit |
| `git bisect` | hanapin ang commit na sumira |
"""),
]),
]
