FILE, LANG, ICON, TITLE = "linux", "bash", "🐧", "Linux"
TIER = "intermediate"
BLURB = "Terminal commands → permissions at processes → Bash scripting, networking, sysadmin at security."

PANES = [
dict(tab="Start Here", kind="other", track=False, number=False, lessons=[
dict(title="Setup: saan magpa-practice", body="""
| Option | Para kanino |
|---|---|
| **WSL2** (Windows Subsystem for Linux) | Windows user — sa PowerShell (admin): `wsl --install`, tapos restart. Ubuntu ang default. |
| **VirtualBox + Ubuntu ISO** | Gusto ng buong Linux desktop na hindi ginagalaw ang Windows. Ligtas mag-experiment. |
| **Dual boot / Live USB** | Mas advanced; gamit ang Rufus/Ventoy. |

I-download ang mga installer habang may internet; pagkatapos, lahat ng lesson dito ay gumagana offline.

> **Safety rule:** mag-practice sa VM o WSL. Ang mga command tulad ng `rm -rf` at `sudo` ay walang "undo".

**Paano basahin ang prompt:**
```text
juan@laptop:~/projects$
 |     |     |        └─ $ = normal user, # = root
 |     |     └─ current directory (~ = home)
 |     └─ hostname
 └─ username
```
"""),
dict(title="Paano mag-isip sa terminal (at paano maghanap ng sagot offline)", body="""
Ang Linux ay **maliliit na tools na pinagsasama**. Ang tanong lagi: *"Anong maliit na command ang gagawa ng isang hakbang, at paano ko sila pagdudugtungin?"*

**Workflow kapag may gustong gawin:**
1. Hatiin ang task: hal. "Ilang beses nag-fail ang login ngayong araw?" → *basahin ang log* → *salain ang "Failed"* → *bilangin*.
2. Hanapin ang tool sa bawat hakbang: `cat` → `grep` → `wc -l`.
3. Pagdugtungin gamit ang pipe `|`: `grep "Failed" /var/log/auth.log | wc -l`.
4. Subukan muna sa maliit/ligtas na data. Kapag nagde-delete, **i-`ls` muna** ang parehong pattern.

**Built-in na documentation (offline!):**
```bash
man ls          # buong manual (q para lumabas, /word para maghanap)
ls --help       # maikling help
whatis grep     # isang linyang description
apropos copy    # hanapin ang command ayon sa keyword
type cd         # builtin ba o program?
```
**Mga dapat ugaliin:**
- `Tab` — auto-complete (pindutin nang 2x para makita ang options).
- `↑` — nakaraang command. `Ctrl+R` — hanapin sa history.
- `Ctrl+C` — itigil ang tumatakbo. `Ctrl+L` / `clear` — linisin ang screen.
- Basahin ang error. `Permission denied` = kulang sa permiso; `No such file or directory` = mali ang path.
"""),
]),

dict(tab="Easy", kind="easy", intro="Navigation, files, viewing, permissions basics, at package management.", lessons=[
dict(title="Navigation at ang file system", body="""
```bash
pwd                 # nasaan ako? (print working directory)
ls                  # list files
ls -l               # long format (permissions, size, date)
ls -la              # kasama ang hidden files (nagsisimula sa .)
ls -lh /var/log     # human-readable sizes
cd Documents        # pumasok sa folder
cd ..               # umakyat ng isa
cd ~                # home directory (o "cd" lang)
cd -                # bumalik sa dating directory
cd /etc             # absolute path (mula sa root /)
```
**Absolute vs relative path:** `/home/juan/notes.txt` (mula sa `/`) vs `notes.txt` o `../notes.txt` (mula sa kasalukuyang folder).

| Directory | Laman |
|---|---|
| `/` | root ng lahat |
| `/home/<user>` | files mo |
| `/etc` | configuration files |
| `/var/log` | logs |
| `/bin`, `/usr/bin` | programs |
| `/tmp` | temporary files |
| `/root` | home ni root (admin) |
| `/dev`, `/proc` | devices at running processes (special) |
""", ex=[
dict(t="Explore", q="Pumunta sa `/etc`, i-list ang lahat ng files na may detalye at human-readable size, tapos bumalik sa home gamit ang pinakamaikling command.",
     sol="""```bash
cd /etc
ls -lh
cd
```"""),
]),
dict(title="Paggawa, pagkopya, paglipat, pagbura", body="""
```bash
mkdir practice                 # gumawa ng folder
mkdir -p a/b/c                 # gumawa pati ng parents
touch notes.txt                # gumawa ng empty file (o i-update ang timestamp)
cp notes.txt backup.txt        # copy
cp -r folder1 folder2          # copy ng folder (recursive)
mv backup.txt old.txt          # rename
mv old.txt practice/           # ilipat
rm old.txt                     # burahin ang file (WALANG recycle bin!)
rm -r practice                 # burahin ang folder at laman
rm -i *.txt                    # magtatanong bago burahin ang bawat isa
rmdir emptyfolder              # burahin ang empty folder lang
```
**Wildcards (globbing):**
```bash
ls *.txt          # lahat ng .txt
ls file?.log      # file1.log, fileA.log (isang character)
ls img[0-9].png   # img0.png hanggang img9.png
cp *.{jpg,png} pics/
```
> **Bago mag-`rm` gamit ang wildcard, i-`ls` muna ang parehong pattern** para makita kung ano ang mabubura.
""", ex=[
dict(t="Project folders", q="Sa isang command, gumawa ng `school/math101`, `school/prog1`, at `school/notes`. Tapos gumawa ng `todo.txt` sa loob ng `school/notes`, kopyahin ito sa `math101`, at i-rename ang kopya sa `tasks.txt`.",
     hint="`mkdir -p` at brace expansion `{a,b,c}`.",
     sol="""```bash
mkdir -p school/{math101,prog1,notes}
touch school/notes/todo.txt
cp school/notes/todo.txt school/math101/tasks.txt
ls -R school
```"""),
]),
dict(title="Pagbasa ng files", body="""
```bash
cat file.txt            # i-print ang buong file
less bigfile.log        # page by page (Space=next, b=back, /word=search, q=quit)
head -n 20 file.txt     # unang 20 lines
tail -n 20 file.txt     # huling 20 lines
tail -f app.log         # live na pagsunod sa file (Ctrl+C para tumigil)
wc -l file.txt          # bilang ng lines (-w words, -c bytes)
file mystery            # anong type ng file ito?
```
**Text editors sa terminal:**
- `nano file.txt` — pinakamadali. `Ctrl+O` save, `Ctrl+X` exit.
- `vim file.txt` — powerful pero may learning curve: `i` para mag-type, `Esc` para tumigil, `:wq` save at exit, `:q!` exit nang hindi nagse-save. (Practice: `vimtutor`)
""", ex=[
dict(t="Log peek", q="I-display ang huling 5 lines ng `/etc/passwd` at bilangin kung ilan lahat ng lines nito.",
     sol="""```bash
tail -n 5 /etc/passwd
wc -l /etc/passwd
```"""),
]),
dict(title="Permissions basics", body="""
```text
-rwxr-xr--  1 juan staff  1024 Dec 1 10:00 script.sh
│└┬┘└┬┘└┬┘     │    │
│ │  │  │      │    └─ group
│ │  │  │      └─ owner
│ │  │  └─ others: r-- (read lang)
│ │  └─ group:  r-x (read + execute)
│ └─ owner:     rwx (read + write + execute)
└─ type: - file, d directory, l link
```
| Letter | File | Directory |
|---|---|---|
| r (4) | basahin | i-list ang laman |
| w (2) | baguhin | gumawa/magbura sa loob |
| x (1) | patakbuhin | pumasok (`cd`) |

```bash
chmod +x script.sh          # gawing executable
chmod u+w,g-w,o-r file      # u=user g=group o=others a=all
chmod 755 script.sh         # rwx r-x r-x   (7=4+2+1, 5=4+1)
chmod 644 notes.txt         # rw- r-- r--
chmod 600 secret.key        # rw- --- ---   (owner lang)
```
""", ex=[
dict(t="Numeric permissions", q="Ano ang numeric value ng `rw-r-----`? I-set ito sa `grades.txt`.",
     sol="""rw- = 4+2 = 6, r-- = 4, --- = 0 → **640**
```bash
chmod 640 grades.txt
ls -l grades.txt
```"""),
]),
dict(title="sudo at package management", body="""
Ang **root** ang admin account. Ang `sudo` ay nagpapatakbo ng isang command bilang root.
```bash
whoami
sudo apt update             # i-refresh ang listahan ng packages (Debian/Ubuntu)
sudo apt upgrade            # i-update lahat
sudo apt install htop tree  # mag-install
sudo apt remove htop
apt search nmap
apt show git
```
| Distro | Package manager |
|---|---|
| Ubuntu / Debian / Mint | `apt` |
| Fedora / RHEL / Rocky | `dnf` |
| Arch | `pacman -S` |

**Offline tip:** i-download ang `.deb` habang may internet at i-install gamit ang `sudo apt install ./package.deb`.
> Huwag mag-`sudo` kung hindi kailangan. Kung "Permission denied", tanungin muna: *dapat ba talaga akong may access dito?*
"""),
]),

dict(tab="Intermediate", kind="intermediate", intro="Pipes at redirection, text processing, search, processes, users, archives.", lessons=[
dict(title="Redirection at pipes", body="""
Bawat command ay may 3 stream: **stdin (0)**, **stdout (1)**, **stderr (2)**.
```bash
ls > files.txt              # stdout papunta sa file (overwrite)
ls >> files.txt             # append
ls /nope 2> errors.txt      # stderr lang
cmd > out.txt 2>&1          # parehong stdout at stderr
cmd &> all.txt              # pareho (bash shortcut)
cmd > /dev/null             # itapon ang output
sort < names.txt            # stdin mula sa file

ls -l /etc | wc -l                  # pipe: output ng isa -> input ng susunod
cat /etc/passwd | cut -d: -f1 | sort
echo "hello" | tee copy.txt         # ipakita AT i-save
```
**Pagsasama ng commands:**
```bash
mkdir x && cd x        # tatakbo lang ang pangalawa kung nag-succeed ang una
cd x || echo "failed"  # tatakbo lang kung nag-fail
cmd1 ; cmd2            # sunod-sunod kahit ano ang mangyari
```
""", ex=[
dict(t="Top 5 biggest", q="I-list ang 5 pinakamalaking files sa `/var/log` (human-readable).",
     hint="`ls -lS` ay nag-so-sort ayon sa size. O `du -ah | sort -rh`.",
     sol="""```bash
ls -lhS /var/log | head -n 6
# o mas tumpak (kasama ang subfolders):
sudo du -ah /var/log 2>/dev/null | sort -rh | head -n 5
```"""),
]),
dict(title="Text processing: grep, cut, sort, uniq, sed, awk", body="""
```bash
grep "error" app.log            # lines na may "error"
grep -i "error" app.log         # case-insensitive
grep -n -r "TODO" ./src         # recursive, may line numbers
grep -v "^#" config.conf        # lines na HINDI nagsisimula sa #
grep -c "Failed" auth.log       # bilang lang
grep -E "[0-9]{3}-[0-9]{4}" f   # extended regex

cut -d, -f1,3 data.csv          # columns 1 at 3, comma-delimited
sort names.txt                  # alphabetical; -n numeric, -r reverse, -k2 by column 2
sort -u names.txt               # sort + unique
uniq -c                         # bilangin ang magkakasunod na duplicate (i-sort muna!)
tr 'a-z' 'A-Z' < f.txt          # translate characters

sed 's/old/new/g' file.txt      # palitan (ipinapakita lang)
sed -i 's/old/new/g' file.txt   # palitan mismo sa file
sed -n '10,20p' file.txt        # lines 10-20

awk '{print $1, $3}' file       # columns 1 at 3 (space-delimited)
awk -F, '$3 > 80 {print $1}' grades.csv     # condition
awk -F, '{sum += $3} END {print sum/NR}' grades.csv   # average
```
**Classic pattern — frequency count:**
```bash
cut -d' ' -f1 access.log | sort | uniq -c | sort -rn | head
```
""", ex=[
dict(t="Grades CSV", q="Given `grades.csv` na may format `name,course,grade`: (1) i-list ang pangalan ng may grade ≥ 90, (2) average grade, (3) ilang students bawat course.",
     sol="""```bash
awk -F, '$3 >= 90 {print $1}' grades.csv
awk -F, '{s += $3} END {print s / NR}' grades.csv
cut -d, -f2 grades.csv | sort | uniq -c
```"""),
dict(t="Users na may bash", q="Mula sa `/etc/passwd`, i-list ang usernames na ang shell ay `/bin/bash`.",
     sol="""```bash
grep "/bin/bash$" /etc/passwd | cut -d: -f1
# o
awk -F: '$7 == "/bin/bash" {print $1}' /etc/passwd
```"""),
]),
dict(title="Paghahanap ng files", body="""
```bash
find . -name "*.txt"                    # sa current folder pababa
find /home -iname "report*"             # case-insensitive
find . -type d -name "node_modules"     # directories lang
find . -size +100M                      # mas malaki sa 100MB
find . -mtime -7                        # binago sa huling 7 araw
find . -name "*.tmp" -delete            # hanapin at burahin (ingat!)
find . -name "*.sh" -exec chmod +x {} \\;   # gawin ang command sa bawat isa

which python3                           # nasaan ang program
locate nginx.conf                       # mabilis (gumagamit ng database; sudo updatedb)
du -sh *                                # size ng bawat item dito
df -h                                   # free space ng bawat disk
```
""", ex=[
dict(t="Cleanup finder", q="Hanapin lahat ng `.log` files sa home mo na mas malaki sa 10MB at mas luma sa 30 araw. I-list muna (huwag burahin).",
     sol="""```bash
find ~ -name "*.log" -size +10M -mtime +30 -exec ls -lh {} \\;
```"""),
]),
dict(title="Processes at jobs", body="""
```bash
ps aux                      # lahat ng running processes
ps aux | grep firefox
top                         # live view (q para lumabas); mas maganda: htop
pgrep -l ssh                # hanapin ang PID ayon sa pangalan
kill 1234                   # magalang na pakiusap na tumigil (SIGTERM)
kill -9 1234                # pilitin (SIGKILL) — last resort
pkill firefox
killall python3

sleep 100 &                 # patakbuhin sa background
jobs                        # background jobs ng shell na ito
fg %1                       # ibalik sa foreground
# Ctrl+Z = i-pause ang foreground job, tapos `bg` para ituloy sa background
nohup ./long_task.sh &      # tuloy kahit i-close ang terminal

free -h                     # memory usage
uptime                      # gaano katagal nang bukas, load average
```
""", ex=[
dict(t="Memory hog", q="I-list ang top 5 processes ayon sa memory usage.",
     sol="""```bash
ps aux --sort=-%mem | head -n 6
```"""),
]),
dict(title="Users, groups at ownership", body="""
```bash
id                          # user ID, groups mo
whoami; groups
sudo adduser juan           # gumawa ng user (interactive)
sudo passwd juan            # palitan ang password
sudo usermod -aG sudo juan  # idagdag sa group (-a append! kung wala, mabubura ang ibang groups)
sudo groupadd devs
sudo deluser juan
su - juan                   # lumipat ng user

sudo chown juan file.txt            # palitan ang owner
sudo chown juan:devs file.txt       # owner at group
sudo chown -R juan:devs /srv/app    # recursive
```
Mahahalagang files: `/etc/passwd` (users), `/etc/group` (groups), `/etc/shadow` (hashed passwords, root lang ang makakabasa), `/etc/sudoers` (i-edit **lang** gamit ang `sudo visudo`).
""", ex=[
dict(t="Shared folder", q="Gumawa ng group na `team`, folder na `/srv/team` na pag-aari ng group na ito, kung saan makakabasa at makakasulat ang members pero walang access ang iba.",
     sol="""```bash
sudo groupadd team
sudo usermod -aG team $USER
sudo mkdir -p /srv/team
sudo chown root:team /srv/team
sudo chmod 770 /srv/team
# (bonus) setgid para ang bagong files ay mag-inherit ng group:
sudo chmod g+s /srv/team
```"""),
]),
dict(title="Archives, compression at environment", body="""
```bash
tar -czvf backup.tar.gz folder/     # create (c), gzip (z), verbose (v), file (f)
tar -tzvf backup.tar.gz             # list ang laman
tar -xzvf backup.tar.gz             # extract
tar -xzvf backup.tar.gz -C /tmp     # extract sa ibang lugar
zip -r site.zip site/ ; unzip site.zip
gzip big.log ; gunzip big.log.gz
```
**Environment variables at aliases:**
```bash
echo $HOME $USER $PATH
export EDITOR=nano                  # para sa session na ito
alias ll='ls -lah'
# Para permanente: idagdag sa ~/.bashrc, tapos:
source ~/.bashrc
history | tail -20
!!                                  # ulitin ang huling command (sudo !! = may sudo)
```
"""),
]),

dict(tab="Hard", kind="hard", intro="Bash scripting, networking, services, scheduling, logs, at security hardening.", lessons=[
dict(title="Bash scripting: basics", body="""
**hello.sh**
```bash
#!/usr/bin/env bash
set -euo pipefail        # tumigil sa error, sa undefined variable, at sa failed pipe

name="${1:-World}"       # unang argument, default "World"
echo "Hello, $name!"
echo "Script: $0, args: $#, lahat: $@"

today=$(date +%F)        # command substitution
count=$((5 + 3))         # arithmetic
echo "Today is $today, count=$count"

read -rp "Edad mo? " age
if [[ "$age" -ge 18 ]]; then
    echo "Adult"
elif [[ "$age" -ge 13 ]]; then
    echo "Teen"
else
    echo "Kid"
fi
```
```bash
chmod +x hello.sh
./hello.sh Juan
```
**Tests:**
| Test | Ibig sabihin |
|---|---|
| `-eq -ne -lt -le -gt -ge` | number compare |
| `== !=` / `-z "$s"` / `-n "$s"` | string compare / empty / not empty |
| `-f file` / `-d dir` / `-e path` | file exists / dir exists / any exists |
| `-r -w -x` | readable / writable / executable |
| `&& \\|\\| !` | and / or / not |

> **Laging i-quote ang variables:** `"$file"`. Kung may space ang filename, masisira ang `$file` na walang quote.
""", ex=[
dict(t="File checker", q="Gumawa ng `check.sh <path>` na nagsasabi kung file, directory, o hindi exist — at kung file, ilang lines ito.",
     sol="""```bash
#!/usr/bin/env bash
path="${1:?Usage: $0 <path>}"
if [[ -f "$path" ]]; then
    echo "File, $(wc -l < "$path") lines"
elif [[ -d "$path" ]]; then
    echo "Directory, $(ls -1 "$path" | wc -l) items"
else
    echo "Not found"
    exit 1
fi
```"""),
]),
dict(title="Bash scripting: loops, functions, arrays", body="""
```bash
#!/usr/bin/env bash
for i in {1..5}; do echo "Item $i"; done

for f in *.txt; do
    [[ -e "$f" ]] || continue
    echo "$f has $(wc -l < "$f") lines"
done

count=0
while [[ $count -lt 3 ]]; do
    ((count++))
done

while IFS=, read -r name course grade; do     # basahin ang CSV line by line
    echo "$name -> $grade"
done < grades.csv

fruits=("apple" "banana" "mango")
echo "${fruits[1]} ${#fruits[@]}"
for f in "${fruits[@]}"; do echo "$f"; done

greet() {
    local who="$1"            # local variable
    echo "Hi $who"
    return 0                  # exit status lang (0 = success)
}
result=$(greet "Ana")         # para "makuha" ang output, i-echo sa function

case "$1" in
    start)   echo "Starting" ;;
    stop)    echo "Stopping" ;;
    *)       echo "Usage: $0 {start|stop}" ;;
esac
```
**Exit codes:** `$?` = status ng huling command (0 = success). Gamitin sa `if command; then ...`.
""", ex=[
dict(t="Backup script", q="Gumawa ng `backup.sh <folder>` na gumagawa ng `~/backups/<foldername>-YYYY-MM-DD_HHMM.tar.gz`, at nagtitira lang ng 5 pinakabagong backup.",
     hint="`date +%F_%H%M`, `basename`, at `ls -t ... | tail -n +6 | xargs rm`.",
     sol="""```bash
#!/usr/bin/env bash
set -euo pipefail
src="${1:?Usage: $0 <folder>}"
[[ -d "$src" ]] || { echo "Not a directory: $src"; exit 1; }
dest="$HOME/backups"
mkdir -p "$dest"
name=$(basename "$src")
file="$dest/${name}-$(date +%F_%H%M).tar.gz"
tar -czf "$file" -C "$(dirname "$src")" "$name"
echo "Created $file"
# Keep the 5 newest
ls -1t "$dest/${name}-"*.tar.gz | tail -n +6 | xargs -r rm --
```"""),
dict(t="Bulk rename", q="I-rename lahat ng `*.jpeg` sa folder bilang `*.jpg`.",
     sol="""```bash
for f in *.jpeg; do
    [[ -e "$f" ]] || continue
    mv -- "$f" "${f%.jpeg}.jpg"     # ${var%pattern} = tanggalin ang dulo
done
```"""),
]),
dict(title="Networking", body="""
```bash
ip a                         # IP addresses ng interfaces (dating ifconfig)
ip route                     # routing table / default gateway
ping -c 4 8.8.8.8            # may connection ba?
ping -c 4 google.com         # gumagana ba ang DNS?
traceroute google.com        # dinadaanan ng packets
dig google.com / nslookup    # DNS lookup
cat /etc/resolv.conf         # DNS servers
cat /etc/hosts               # local name overrides
ss -tulpn                    # anong ports ang nakikinig at anong process (dating netstat)
curl -I https://example.com  # HTTP headers
wget URL                     # download

ssh user@192.168.1.10        # remote login
ssh-keygen -t ed25519        # gumawa ng key pair
ssh-copy-id user@host        # i-copy ang public key (login na walang password)
scp file.txt user@host:/tmp/ # copy papunta sa remote
rsync -avz src/ user@host:dst/   # sync (mas efficient)
```
**Troubleshooting order:** may IP ba (`ip a`)? → maabot ba ang gateway (`ping <gateway>`)? → maabot ba ang internet (`ping 8.8.8.8`)? → gumagana ba ang DNS (`ping google.com`)? → bukas ba ang port/service (`ss -tulpn`)?
""", ex=[
dict(t="Port check", q="Alamin kung anong services ang nakikinig sa TCP ports sa machine mo at kung anong process ang gumagamit ng port 22.",
     sol="""```bash
sudo ss -tlpn
sudo ss -tlpn | grep ':22 '
```"""),
]),
dict(title="Services, scheduling at logs", body="""
**systemd services:**
```bash
systemctl status ssh
sudo systemctl start nginx
sudo systemctl stop nginx
sudo systemctl restart nginx
sudo systemctl enable nginx      # auto-start sa boot
systemctl list-units --type=service --state=running
```
**Logs:**
```bash
journalctl -u ssh                # logs ng isang service
journalctl -f                    # live
journalctl --since "1 hour ago" -p err
sudo tail -f /var/log/syslog     # Ubuntu
sudo tail -f /var/log/auth.log   # logins, sudo usage
dmesg | tail                     # kernel/hardware messages
```
**cron (scheduled tasks):**
```bash
crontab -e                       # i-edit ang schedule mo
crontab -l                       # tingnan
```
```text
# ┌ min (0-59)  ┌ hour (0-23)  ┌ day (1-31)  ┌ month  ┌ weekday (0=Sun)
# │             │              │             │        │
  30            2              *             *        *     /home/juan/backup.sh ~/school >> /home/juan/backup.log 2>&1
  */15          *              *             *        1-5   /home/juan/check.sh
```
(Unang linya: araw-araw 2:30 AM. Pangalawa: bawat 15 minutes, Lunes–Biyernes.)
""", ex=[
dict(t="Failed logins report", q="Gumawa ng one-liner na nagpapakita ng top IP addresses na may failed SSH login attempts.",
     sol="""```bash
sudo grep "Failed password" /var/log/auth.log | grep -oE "from [0-9.]+" | awk '{print $2}' | sort | uniq -c | sort -rn | head
```"""),
]),
dict(title="Disks at storage", body="""
```bash
lsblk                        # mga disk at partitions
df -h                        # gamit na space
du -sh /var/* | sort -rh     # alin ang malaki
sudo fdisk -l                # partition details
sudo mount /dev/sdb1 /mnt/usb
sudo umount /mnt/usb
cat /etc/fstab               # auto-mount sa boot
ln -s /long/path/file shortcut   # symbolic link (shortcut)
```
> Kapag puno ang disk: `df -h` para makita kung aling partition, tapos `du -sh /* 2>/dev/null | sort -rh | head` at bumaba nang bumaba hanggang makita ang salarin (madalas ay logs o caches).
"""),
dict(title="Security hardening basics", body="""
Mga karaniwang chine-check kapag sine-secure ang isang Linux server:

**1. Updates**
```bash
sudo apt update && sudo apt upgrade
sudo apt install unattended-upgrades    # automatic security updates
```
**2. Firewall (ufw)**
```bash
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow ssh                      # o: sudo ufw allow 22/tcp
sudo ufw enable
sudo ufw status verbose
```
**3. SSH hardening** — sa `/etc/ssh/sshd_config`:
```text
PermitRootLogin no
PasswordAuthentication no      # key-based login lang (siguraduhing gumagana ang key mo BAGO ito i-set!)
MaxAuthTries 3
```
```bash
sudo systemctl restart ssh
sudo apt install fail2ban              # auto-ban sa paulit-ulit na failed login
```
**4. Users at permissions audit**
```bash
awk -F: '$3 == 0 {print $1}' /etc/passwd     # sino ang may UID 0 (dapat root lang)
getent group sudo                             # sino ang may sudo
sudo find / -perm -4000 -type f 2>/dev/null   # SUID files (i-review)
find / -xdev -perm -o+w -type f 2>/dev/null   # world-writable files
last                                          # login history
sudo lastb | head                             # failed logins
```
**5. Services** — patayin ang hindi ginagamit:
```bash
sudo ss -tulpn
sudo systemctl disable --now <service>
```
**Checklist:** updated • firewall on • walang root SSH login • key-based SSH • least privilege (konti lang ang may sudo) • malakas na passwords • logs nire-review • backups na nate-test.
""", ex=[
dict(t="Mini audit script", q="Gumawa ng `audit.sh` na nagpi-print ng: users na may UID 0, members ng sudo group, listening ports, status ng ufw, at huling 5 failed logins.",
     sol="""```bash
#!/usr/bin/env bash
echo "== UID 0 accounts =="
awk -F: '$3 == 0 {print $1}' /etc/passwd
echo "== sudo group =="
getent group sudo | cut -d: -f4
echo "== Listening ports =="
ss -tulpn 2>/dev/null | awk 'NR == 1 || /LISTEN/'
echo "== Firewall =="
sudo ufw status 2>/dev/null | head -n 1
echo "== Last 5 failed logins =="
sudo lastb 2>/dev/null | head -n 5
```
Patakbuhin: `chmod +x audit.sh && sudo ./audit.sh`"""),
]),
dict(title="Susunod na hakbang: project ideas", body="""
1. **System info dashboard script** — CPU, memory, disk, uptime, top processes, naka-format nang maganda; patakbuhin bawat oras gamit ang cron at i-save sa log.
2. **Automated backup system** — rsync o tar, rotation (keep N), log file, email/notification kapag nag-fail.
3. **Log analyzer** — basahin ang `auth.log`/web server log, report ng top IPs, failed logins, busiest hours.
4. **Server setup script** — mag-install ng packages, gumawa ng users, mag-configure ng ufw at SSH nang awtomatiko (idempotent: puwedeng patakbuhin nang paulit-ulit nang walang sira).
5. **LAMP/LEMP stack sa VM** — Linux + Nginx/Apache + MySQL + PHP/Python, tapos i-host ang sarili mong project sa local network.
"""),
]),

dict(tab="Cheat Sheet", kind="other", track=False, number=False, lessons=[
dict(title="Linux quick reference", cheat=True, body="""
| Command | Ibig sabihin |
|---|---|
| `pwd ls -la cd` | navigation |
| `mkdir -p touch cp -r mv rm -r` | files |
| `cat less head tail -f wc -l` | view |
| `nano vim` | editors |
| `chmod 755 / chmod +x` | permissions |
| `chown user:group` | ownership |
| `sudo apt update/install/remove` | packages |
| `> >> 2> &> \\| tee` | redirect / pipe |
| `grep -rin "x" dir` | search text |
| `find . -name "*.txt"` | search files |
| `cut sort uniq -c tr sed awk` | text processing |
| `ps aux top htop kill pkill` | processes |
| `& jobs fg bg nohup` | jobs |
| `df -h du -sh free -h lsblk` | disk / memory |
| `tar -czvf / -xzvf` | archives |
| `id adduser usermod -aG passwd` | users |
| `ip a ping ss -tulpn dig curl` | network |
| `ssh scp rsync ssh-keygen` | remote |
| `systemctl status/start/enable` | services |
| `journalctl -u svc -f` | logs |
| `crontab -e` | scheduling |
| `ufw allow/enable/status` | firewall |
| `man cmd / cmd --help` | help |
| `$1 $# $@ $? $(cmd) $((x+1))` | bash variables |
| `[[ -f f ]] [[ $a -gt $b ]]` | bash tests |
"""),
]),
]
