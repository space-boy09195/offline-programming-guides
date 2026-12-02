# Batch 3: deeper explanations for the thinnest sections (bilingual)
NEW = {}

TIPS = {
"sql": {
 "Paglalagay ng data (INSERT)": [
  ("why", "Laging isulat ang listahan ng columns (`INSERT INTO students (name, course) VALUES ...`). Kapag nadagdagan ng column ang table balang araw, hindi masisira ang query mo, at malinaw kung aling value ang napupunta saan.",
   "Always list the columns (`INSERT INTO students (name, course) VALUES ...`). If the table gains a column someday, your query won't break, and it's clear which value goes where."),
  ("tip", "Kapag maraming rows, ilagay sa iisang `INSERT` na may maraming `VALUES (...), (...)`, o balutin ng transaction (`BEGIN` … `COMMIT`). Mas mabilis ito nang malaki kaysa isa-isang insert.",
   "For many rows, put them in one `INSERT` with several `VALUES (...), (...)`, or wrap them in a transaction (`BEGIN` … `COMMIT`). It's much faster than inserting one at a time.")],
 "Mga madalas na functions": [
  ("why", "Magkakaiba ang pangalan ng ilang function sa bawat database: sa SQLite `||` at `substr()`, sa MySQL `CONCAT()` at `SUBSTRING()`, sa PostgreSQL pareho ang `||` at `substring()`. Kapag may error na \"no such function\", tingnan muna ang bersyon ng SQL na gamit mo.",
   "Some function names differ between databases: SQLite uses `||` and `substr()`, MySQL uses `CONCAT()` and `SUBSTRING()`, PostgreSQL uses both `||` and `substring()`. When you get \"no such function\", check which SQL dialect you're using first."),
  ("tip", "Gamitin ang `COALESCE(column, 'default')` para palitan ang `NULL` sa resulta, at `ROUND(AVG(gpa), 2)` para hindi mahaba ang decimals sa report.",
   "Use `COALESCE(column, 'default')` to replace `NULL` in results, and `ROUND(AVG(gpa), 2)` so reports don't show long decimals.")],
 "Backup, restore at import/export": [
  ("why", "Ang backup na hindi mo pa nasusubukang i-restore ay hindi pa tunay na backup. Paminsan-minsan, i-restore ito sa bagong database at tingnan kung kumpleto ang data.",
   "A backup you've never restored isn't really a backup yet. Every so often, restore it into a fresh database and check that the data is complete.")],
},
"php": {
 "Variables, types at operators": [
  ("why", "Ang PHP ay **loosely typed**: kusang kino-convert ang type kapag kailangan (`\"5\" + 3` ay `8`). Maginhawa ito, pero puwedeng magdulot ng sorpresa. Kaya gamitin ang `===` (pareho ang value **at** type) at, sa mga function, mga type declaration gaya ng `function add(int $a, int $b): int`.",
   "PHP is **loosely typed**: it converts types automatically when needed (`\"5\" + 3` is `8`). Convenient, but it can surprise you. So use `===` (same value **and** type) and, in functions, type declarations like `function add(int $a, int $b): int`."),
  ("tip", "Ilagay ang `declare(strict_types=1);` sa pinakataas ng file para mag-error ang PHP kapag maling type ang ipinasa sa function, sa halip na tahimik na i-convert ito.",
   "Put `declare(strict_types=1);` at the very top of a file so PHP errors when a function gets the wrong type, instead of silently converting it.")],
 "Strings": [
  ("why", "Ang single quotes (`'...'`) ay literal: walang variable at walang `\\n`. Ang double quotes (`\"...\"`) ay pinapalitan ang `$variable` at nauunawaan ang `\\n`. Gamitin ang single kapag plain text lang, at double o `sprintf` kapag may values.",
   "Single quotes (`'...'`) are literal: no variables and no `\\n`. Double quotes (`\"...\"`) replace `$variable` and understand `\\n`. Use single quotes for plain text, and double quotes or `sprintf` when you have values."),
  ("tip", "Para sa text na may `ñ`, accent o emoji, gamitin ang `mb_` functions (`mb_strlen`, `mb_substr`, `mb_strtoupper`). Ang `strlen(\"Señor\")` ay 6, pero ang `mb_strlen(\"Señor\")` ay 5.",
   "For text with `ñ`, accents or emoji, use the `mb_` functions (`mb_strlen`, `mb_substr`, `mb_strtoupper`). `strlen(\"Señor\")` is 6, but `mb_strlen(\"Señor\")` is 5.")],
 "Conditions": [
  ("why", "Ang `match` (PHP 8) ay mas ligtas kaysa `switch`: gumagamit ito ng `===`, walang `break` na makakalimutan, at nag-e-error kapag walang tumugma at walang `default`. Gamitin ang `switch` lang kapag maraming statement ang bawat kaso.",
   "`match` (PHP 8) is safer than `switch`: it uses `===`, has no `break` to forget, and errors when nothing matches and there's no `default`. Use `switch` only when each case runs several statements."),
  ("tip", "Para hindi lumalim ang `if` sa loob ng `if`, gumamit ng **early return**: suriin muna ang mga maling kaso at `return` agad, tapos isulat ang normal na daloy sa ibaba.",
   "To avoid `if` inside `if` inside `if`, use an **early return**: check the bad cases first and `return` right away, then write the normal flow below.")],
 "Loops": [
  ("tip", "Ang `foreach ($arr as &$value)` (may `&`) ay binabago ang original na array. Pagkatapos ng loop, `unset($value);` — kung hindi, puwedeng magulo ang susunod na loop na gumagamit ng parehong pangalan.",
   "`foreach ($arr as &$value)` (with `&`) changes the original array. After the loop, `unset($value);` — otherwise a later loop using the same name can corrupt the array.")],
},
"linux": {
 "Archives, compression at environment": [
  ("why", "Magkaiba ang **archive** at **compression**: pinagsasama ng `tar` ang maraming file sa isa (archive), at pinapaliit ito ng `gzip`/`xz` (compression). Kaya `.tar.gz` — ginawa ng `tar -czf` ang dalawa nang sabay. Ang `.zip` ay gumagawa ng pareho sa isang hakbang at mas madaling buksan sa Windows.",
   "An **archive** and **compression** are different: `tar` bundles many files into one (archive), and `gzip`/`xz` make it smaller (compression). That's why it's `.tar.gz` — `tar -czf` does both at once. `.zip` does both in one step and is easier to open on Windows."),
  ("tip", "Para sa environment variables: ang `VAR=value` ay para lang sa kasalukuyang shell; ang `export VAR=value` ay nakikita rin ng mga program na pinapatakbo mo; ilagay sa `~/.bashrc` para permanente.",
   "For environment variables: `VAR=value` is only for the current shell; `export VAR=value` is also visible to programs you run; put it in `~/.bashrc` to make it permanent.")],
 "Disks at storage": [
  ("why", "Sa Linux, walang `C:` o `D:`. Lahat ay nasa iisang puno na nagsisimula sa `/`, at ang bawat disk o USB ay \"ikinakabit\" (**mount**) sa isang folder, hal. `/mnt/usb`. Kaya ang `df -h` ay nagpapakita kung aling folder ang nasa aling disk.",
   "Linux has no `C:` or `D:`. Everything lives in one tree starting at `/`, and each disk or USB drive is attached (**mounted**) to a folder, e.g. `/mnt/usb`. That's why `df -h` shows which folder lives on which disk."),
  ("warn", "Laging i-`umount` (o i-eject) ang USB bago tanggalin. Puwedeng hindi pa naisusulat ang huling data, at masira ang mga file.",
   "Always `umount` (or eject) a USB drive before unplugging it. The last data may not be written yet, and files can get corrupted.")],
 "Shell scripting: advanced na techniques": [
  ("why", "Ang `trap` ay nagpapatakbo ng cleanup kahit mabigo o ma-Ctrl+C ang script, kaya hindi naiiwan ang temporary files. Ang `getopts` naman ay ang standard na paraan ng pagbasa ng mga option tulad ng `-v` at `-o file`, para kumilos ang script mo gaya ng ibang Linux commands.",
   "`trap` runs cleanup even when the script fails or gets Ctrl+C, so temporary files aren't left behind. `getopts` is the standard way to read options like `-v` and `-o file`, so your script behaves like other Linux commands."),
  ("tip", "Kapag lumampas na sa ~100 lines ang Bash script o kailangan na ng komplikadong data (lists ng objects, JSON), madalas mas madali na itong isulat sa Python.",
   "Once a Bash script passes ~100 lines or needs complex data (lists of objects, JSON), it's usually easier to write it in Python.")],
},
"javascript": {
 "Dates at numbers": [
  ("why", "Ang JavaScript ay may iisang uri ng number (64-bit floating point), kaya `0.1 + 0.2` ay `0.30000000000000004`. Para sa pera, magbilang sa **centavos** bilang integer, o gamitin ang `toFixed(2)` sa pag-display lang.",
   "JavaScript has one number type (64-bit floating point), so `0.1 + 0.2` is `0.30000000000000004`. For money, count in **centavos** as integers, or use `toFixed(2)` only for display."),
  ("warn", "Sa `new Date(2026, 0, 15)`, ang buwan ay nagsisimula sa **0** (0 = January). Pero ang `new Date(\"2026-01-15\")` ay binabasa bilang UTC. Para sa seryosong gawain sa petsa, isang maliit na library (hal. date-fns) ang mas ligtas.",
   "In `new Date(2026, 0, 15)`, months start at **0** (0 = January). But `new Date(\"2026-01-15\")` is parsed as UTC. For serious date work, a small library (e.g. date-fns) is safer.")],
},
"css": {
 "Backgrounds, borders at shadows": [
  ("why", "Magaan ang mga shadow kapag maliit at malambot (`0 2px 8px rgba(0,0,0,.08)`). Ang malalaki at madidilim na shadow ay mukhang luma at mabigat. Puwedeng pagsamahin ang ilang shadow gamit ang comma para mas natural.",
   "Shadows look best when small and soft (`0 2px 8px rgba(0,0,0,.08)`). Big, dark shadows look dated and heavy. You can stack several shadows with commas for a more natural look."),
  ("tip", "Para sa background image na may text sa ibabaw, maglagay ng madilim na gradient para mabasa ang text: `background: linear-gradient(rgba(0,0,0,.5), rgba(0,0,0,.5)), url(hero.jpg) center / cover;`.",
   "For a background image with text on top, add a dark gradient so the text stays readable: `background: linear-gradient(rgba(0,0,0,.5), rgba(0,0,0,.5)), url(hero.jpg) center / cover;`.")],
 "CSS variables (custom properties)": [
  ("why", "Ang CSS variables ay **live**: kapag binago mo ang value (sa media query, sa class, o gamit ang JavaScript), agad na nagbabago ang lahat ng gumagamit nito. Ito ang dahilan kung bakit madali ang dark mode at themes.",
   "CSS variables are **live**: when you change the value (in a media query, on a class, or with JavaScript), everything using it updates immediately. That's why dark mode and themes are easy."),
  ("tip", "Magbigay ng fallback: `color: var(--brand, #4f46e5);` — gagamitin ang pangalawang value kapag hindi naka-define ang variable.",
   "Provide a fallback: `color: var(--brand, #4f46e5);` — the second value is used when the variable isn't defined.")],
},
"html": {
 "Media: audio, video, iframe": [
  ("why", "Ang `controls` ang nagpapakita ng play/pause. Halos lahat ng browser ay hindi nag-a-autoplay ng video na may tunog; kung kailangan ng autoplay, lagyan ng `muted` at `playsinline`.",
   "`controls` shows the play/pause buttons. Almost every browser blocks autoplay for video with sound; if you need autoplay, add `muted` and `playsinline`."),
  ("tip", "Lagyan ng `title` ang bawat `<iframe>` (para sa screen readers) at `loading=\"lazy\"` para hindi bumagal ang page dahil sa embedded map o video.",
   "Give every `<iframe>` a `title` (for screen readers) and `loading=\"lazy\"` so an embedded map or video doesn't slow the page down.")],
},
"java": {
 "Concurrency basics": [
  ("why", "Kapag sabay na binabago ng dalawang thread ang iisang variable, puwedeng mawala ang ilang update (**race condition**) — at hindi palaging nangyayari, kaya mahirap hanapin. Gumamit ng `synchronized`, `AtomicInteger`, o mga thread-safe na collection gaya ng `ConcurrentHashMap`.",
   "When two threads change the same variable at once, some updates can be lost (a **race condition**) — and not every time, which makes it hard to find. Use `synchronized`, `AtomicInteger`, or thread-safe collections like `ConcurrentHashMap`."),
  ("tip", "Sa halip na gumawa ng `new Thread()` nang mano-mano, gumamit ng `ExecutorService` (o virtual threads sa Java 21: `Executors.newVirtualThreadPerTaskExecutor()`). Mas madaling pamahalaan at isara.",
   "Instead of creating `new Thread()` by hand, use an `ExecutorService` (or virtual threads in Java 21: `Executors.newVirtualThreadPerTaskExecutor()`). Much easier to manage and shut down.")],
},
"git": {
 "Tags, releases at semantic versioning": [
  ("why", "Sa **semantic versioning** (`MAJOR.MINOR.PATCH`, hal. `2.4.1`): dagdagan ang PATCH para sa bug fix, ang MINOR para sa bagong feature na hindi sumisira sa luma, at ang MAJOR kapag may pagbabagong sisira sa code ng mga gumagamit nito.",
   "With **semantic versioning** (`MAJOR.MINOR.PATCH`, e.g. `2.4.1`): bump PATCH for a bug fix, MINOR for a new feature that doesn't break anything, and MAJOR when a change will break code that depends on it."),
  ("tip", "Hindi kasama sa `git push` ang tags. Gamitin ang `git push origin v1.0.0` (isa) o `git push --tags` (lahat).",
   "`git push` doesn't include tags. Use `git push origin v1.0.0` (one) or `git push --tags` (all).")],
 "Pagtingin ng mga pagbabago at history": [
  ("tip", "Para makita kung kailan at bakit nabago ang isang linya: `git log -S \"salita\"` (hinahanap ang commit na nagdagdag/nagtanggal nito) at `git blame file` (sino ang huling nagbago sa bawat linya).",
   "To find when and why a line changed: `git log -S \"word\"` (finds the commit that added/removed it) and `git blame file` (who last changed each line).")],
},
}
