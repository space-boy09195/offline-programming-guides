from common import logic_lesson
FILE, LANG, ICON, TITLE = "javascript", "javascript", "🟨", "JavaScript"
TIER = "intermediate"
BLURB = "Language ng web. Tumatakbo sa browser at sa server (Node.js)."

PANES = [
dict(tab="Start Here", kind="other", track=False, number=False, lessons=[
dict(title="Setup: paano mag-run ng JavaScript offline", body="""
**Option A — Browser lang (walang install):** Buksan ang kahit anong page, pindutin ang `F12` → **Console** tab. I-type ang code doon.

**Option B — HTML file:** Gumawa ng `practice.html`:
```html
<!DOCTYPE html>
<html><body>
  <h1 id="title">Hello</h1>
  <script src="app.js"></script>
</body></html>
```
Ilagay ang code sa `app.js`, buksan ang HTML sa browser, tingnan ang output sa Console (`F12`).

**Option C — Node.js (recommended para sa pag-aaral):** I-install mula sa nodejs.org (LTS). Tapos:
```bash
node --version
node app.js
```
> Para sa `prompt()` (input) — gumagana lang ito sa browser. Sa Node, gagamitin natin ang `readline` (nasa section na "Error handling at input sa Node"). Sa mga unang section, puwede kang mag-hardcode ng values o gumamit ng browser console.
"""),
logic_lesson("JavaScript", """const numbers = [4, 17, 9, 23, 5];
let biggest = numbers[0];
for (const n of numbers) {
  if (n > biggest) {
    biggest = n;
  }
}
console.log(biggest); // 23"""),
]),

dict(tab="Easy", kind="easy", intro="Variables, types, conditions, loops, arrays, functions.", lessons=[
dict(title="Variables, types at console.log", body="""
```javascript
let age = 20;            // nababago
const name = "Juan";     // hindi na mare-reassign (default mo ito)
// var  -> luma, iwasan

console.log("Hello", name);
console.log(`Ako si ${name}, ${age} years old`);  // template literal (backtick)
console.log(typeof age);  // "number"
```
**Types:** `number` (integer at decimal, iisa lang), `string`, `boolean`, `undefined` (walang value pa), `null` (sadyang walang value), `object`, `array` (object din talaga).

**Operators:** `+ - * / % **`, at `++`/`--`.
```javascript
console.log(7 / 2);    // 3.5
console.log(Math.floor(7 / 2)); // 3
console.log(7 % 2);    // 1
console.log("5" + 3);  // "53"  (string concat!)
console.log("5" - 3);  // 2     (naging number)
console.log(Number("5") + 3); // 8
```
> **Laging gumamit ng `===`** (strict equality) hindi `==`. `"5" == 5` ay `true` pero `"5" === 5` ay `false`.
""", ex=[
dict(t="Seconds converter", q="Given `const total = 3725;`, i-log ang `1h 2m 5s`.",
     sol="""```javascript
const total = 3725;
const h = Math.floor(total / 3600);
const m = Math.floor((total % 3600) / 60);
const s = total % 60;
console.log(`${h}h ${m}m ${s}s`);
```"""),
]),
dict(title="Conditions", body="""
```javascript
const grade = 82;
if (grade >= 90) {
  console.log("Excellent");
} else if (grade >= 75) {
  console.log("Passed");
} else {
  console.log("Failed");
}

// Ternary
const status = grade >= 75 ? "Passed" : "Failed";

// Switch
const day = "Sat";
switch (day) {
  case "Sat":
  case "Sun":
    console.log("Weekend");
    break;
  default:
    console.log("Weekday");
}
```
Logical: `&&` (and), `||` (or), `!` (not).
**Truthy/Falsy:** falsy ang `0`, `""`, `null`, `undefined`, `NaN`, `false`. Lahat ng iba ay truthy.
""", ex=[
dict(t="Leap year", q="Gumawa ng logic para sa leap year (div by 4, hindi by 100, maliban kung by 400).",
     sol="""```javascript
const y = 2024;
const leap = (y % 4 === 0 && y % 100 !== 0) || y % 400 === 0;
console.log(leap ? "Leap year" : "Not leap year");
```"""),
dict(t="FizzBuzz", q="Para sa 1–30: i-log ang `Fizz` kung divisible by 3, `Buzz` kung by 5, `FizzBuzz` kung pareho, kung hindi ay ang number.",
     hint="Unahin ang check para sa **pareho** (divisible by 15). Bakit?",
     sol="""```javascript
for (let i = 1; i <= 30; i++) {
  if (i % 15 === 0) console.log("FizzBuzz");
  else if (i % 3 === 0) console.log("Fizz");
  else if (i % 5 === 0) console.log("Buzz");
  else console.log(i);
}
```"""),
]),
dict(title="Loops", body="""
```javascript
for (let i = 0; i < 5; i++) {      // classic for
  console.log(i);
}
const fruits = ["apple", "mango"];
for (const f of fruits) {          // for...of: values ng array/string
  console.log(f);
}
const person = { name: "Ana", age: 20 };
for (const key in person) {        // for...in: keys ng object
  console.log(key, person[key]);
}
let n = 3;
while (n > 0) {
  console.log(n);
  n--;
}
```
`break` at `continue` — pareho ng sa ibang language.
""", ex=[
dict(t="Sum ng digits", q="Given `n = 9875`, kunin ang sum ng digits (29) gamit ang `while` at `%`.",
     hint="`n % 10` = huling digit. `Math.floor(n / 10)` = tanggalin ang huling digit.",
     sol="""```javascript
let n = 9875, sum = 0;
while (n > 0) {
  sum += n % 10;
  n = Math.floor(n / 10);
}
console.log(sum); // 29
```"""),
dict(t="Triangle pattern", q="I-print ang:\n```text\n*\n**\n***\n****\n```",
     sol="""```javascript
for (let i = 1; i <= 4; i++) {
  console.log("*".repeat(i));
}
```"""),
]),
dict(title="Arrays", body="""
```javascript
const nums = [5, 3, 9];
nums.push(1);          // dagdag sa dulo
nums.pop();            // tanggal sa dulo
nums.unshift(0);       // dagdag sa simula
nums.shift();          // tanggal sa simula
console.log(nums.length, nums[0], nums.at(-1));
console.log(nums.includes(9), nums.indexOf(9));
console.log(nums.slice(0, 2));     // kopya ng part
nums.splice(1, 1);                 // tanggalin ang 1 item sa index 1
console.log(nums.join(", "));
const sorted = [...nums].sort((a, b) => a - b);  // numeric sort!
```
> **Gotcha:** `[10, 9, 1].sort()` → `[1, 10, 9]` dahil string sort ang default. Laging magbigay ng `(a, b) => a - b` para sa numbers.
""", ex=[
dict(t="Average, max, min", q="Given `const grades = [88, 92, 75, 64, 99];`, kunin ang average, max at min **gamit ang loop** (walang Math.max).",
     sol="""```javascript
const grades = [88, 92, 75, 64, 99];
let sum = 0, max = grades[0], min = grades[0];
for (const g of grades) {
  sum += g;
  if (g > max) max = g;
  if (g < min) min = g;
}
console.log(sum / grades.length, max, min);
```"""),
]),
dict(title="Functions", body="""
```javascript
function add(a, b) {           // function declaration
  return a + b;
}
const multiply = (a, b) => a * b;          // arrow function (maikli)
const greet = (name = "friend") => `Hi, ${name}!`;  // default param

console.log(add(2, 3), multiply(4, 5), greet());

function stats(...values) {    // rest parameter: kahit ilang argument
  return { count: values.length, total: values.reduce((s, v) => s + v, 0) };
}
console.log(stats(1, 2, 3));
```
**Scope:** ang `let`/`const` sa loob ng `{ }` ay makikita lang sa loob ng block na iyon.
""", ex=[
dict(t="isPrime", q="Gumawa ng `isPrime(n)` at i-log ang lahat ng prime 1–50.",
     sol="""```javascript
function isPrime(n) {
  if (n < 2) return false;
  for (let i = 2; i * i <= n; i++) {
    if (n % i === 0) return false;
  }
  return true;
}
const primes = [];
for (let i = 1; i <= 50; i++) if (isPrime(i)) primes.push(i);
console.log(primes);
```"""),
dict(t="Palindrome", q="`isPalindrome(\"Race car\")` → `true`.",
     hint="`.toLowerCase()`, `.replaceAll(\" \", \"\")`, `.split(\"\").reverse().join(\"\")`",
     sol="""```javascript
const isPalindrome = (s) => {
  const c = s.toLowerCase().replaceAll(" ", "");
  return c === c.split("").reverse().join("");
};
console.log(isPalindrome("Race car"));
```"""),
]),
]),

dict(tab="Intermediate", kind="intermediate", intro="Objects, array methods, DOM, errors, closures, Node input.", lessons=[
dict(title="Objects at JSON", body="""
```javascript
const student = {
  name: "Ana",
  age: 20,
  skills: ["html", "css"],
  greet() { return `Hi, I'm ${this.name}`; },
};
student.age = 21;
student.email = "ana@mail.com";
delete student.email;
console.log(student["name"], student.greet());

// Destructuring
const { name, age } = student;
const [first, second] = student.skills;

// Spread: kopya / merge
const copy = { ...student, age: 22 };

console.log(Object.keys(student), Object.entries(student));
console.log(student.address?.city);   // optional chaining -> undefined, hindi error

// JSON: string <-> object
const text = JSON.stringify(student);
const back = JSON.parse(text);
```
""", ex=[
dict(t="Word frequency", q="Bilangin ang bawat word sa `\"the cat and the dog and the bird\"` gamit ang object.",
     sol="""```javascript
const counts = {};
for (const w of "the cat and the dog and the bird".split(" ")) {
  counts[w] = (counts[w] || 0) + 1;
}
console.log(Object.entries(counts).sort((a, b) => b[1] - a[1]));
```"""),
]),
dict(title="Array methods: map, filter, reduce, find", body="""
Ito ang pinaka-gagamitin mo sa totoong JavaScript.
```javascript
const products = [
  { name: "Pen", price: 12, qty: 10 },
  { name: "Notebook", price: 45, qty: 3 },
  { name: "Bag", price: 550, qty: 1 },
];
const names = products.map(p => p.name);                 // transform bawat isa
const cheap = products.filter(p => p.price < 100);       // piliin
const total = products.reduce((sum, p) => sum + p.price * p.qty, 0);  // pagsamahin
const bag = products.find(p => p.name === "Bag");        // unang tugma
const anyExpensive = products.some(p => p.price > 500);
const allInStock = products.every(p => p.qty > 0);
products.forEach(p => console.log(`${p.name}: ₱${p.price}`));

// Chaining
const result = products
  .filter(p => p.qty > 1)
  .map(p => p.name.toUpperCase());
```
""", ex=[
dict(t="Class report", q="Given `const s = [{n:\"Ana\",g:90},{n:\"Ben\",g:70},{n:\"Cy\",g:85}]`: (1) names ng pumasa (≥75), (2) average, (3) top student.",
     sol="""```javascript
const s = [{n:"Ana",g:90},{n:"Ben",g:70},{n:"Cy",g:85}];
const passed = s.filter(x => x.g >= 75).map(x => x.n);
const avg = s.reduce((a, x) => a + x.g, 0) / s.length;
const top = s.reduce((best, x) => (x.g > best.g ? x : best));
console.log(passed, avg, top.n);
```"""),
]),
dict(title="DOM at events (browser)", body="""
Ang **DOM** ay ang HTML page bilang objects na kayang baguhin ng JavaScript.
```html
<input id="task" placeholder="New task">
<button id="add">Add</button>
<ul id="list"></ul>
<script>
  const input = document.querySelector("#task");
  const list = document.querySelector("#list");

  document.querySelector("#add").addEventListener("click", () => {
    const text = input.value.trim();
    if (!text) return;
    const li = document.createElement("li");
    li.textContent = text;          // ligtas; iwasan ang innerHTML sa user input
    li.addEventListener("click", () => li.classList.toggle("done"));
    list.appendChild(li);
    input.value = "";
  });
</script>
```
Iba pang madalas: `.style.color = "red"`, `.classList.add()`, `.setAttribute()`, `.remove()`, events: `input`, `submit`, `keydown`, `change`.

**localStorage** (pang-save sa browser): `localStorage.setItem("k", JSON.stringify(obj))` at `JSON.parse(localStorage.getItem("k"))`.
""", ex=[
dict(t="Counter app", q="Gumawa ng HTML page na may number display at buttons na `+`, `-`, `Reset`. Hindi dapat bumaba sa 0.",
     sol="""```html
<h1 id="n">0</h1>
<button id="dec">-</button><button id="inc">+</button><button id="reset">Reset</button>
<script>
  let count = 0;
  const show = () => (document.querySelector("#n").textContent = count);
  document.querySelector("#inc").onclick = () => { count++; show(); };
  document.querySelector("#dec").onclick = () => { if (count > 0) count--; show(); };
  document.querySelector("#reset").onclick = () => { count = 0; show(); };
</script>
```"""),
dict(t="To-do na naka-save", q="Dagdagan ang to-do example sa taas: i-save sa `localStorage` para hindi mawala kapag ni-refresh.",
     hint="Mag-keep ng array `todos`. Gumawa ng `render()` na binubuo ang `<ul>` mula sa array, at `save()` na tinatawag pagkatapos ng bawat pagbabago.",
     sol="""```html
<input id="task"><button id="add">Add</button><ul id="list"></ul>
<script>
  let todos = JSON.parse(localStorage.getItem("todos") || "[]");
  const list = document.querySelector("#list");
  const save = () => localStorage.setItem("todos", JSON.stringify(todos));
  function render() {
    list.innerHTML = "";
    todos.forEach((t, i) => {
      const li = document.createElement("li");
      li.textContent = t + " ";
      const del = document.createElement("button");
      del.textContent = "x";
      del.onclick = () => { todos.splice(i, 1); save(); render(); };
      li.appendChild(del);
      list.appendChild(li);
    });
  }
  document.querySelector("#add").onclick = () => {
    const v = document.querySelector("#task").value.trim();
    if (v) { todos.push(v); save(); render(); }
  };
  render();
</script>
```"""),
]),
dict(title="Error handling at input sa Node", body="""
```javascript
try {
  const data = JSON.parse("{bad json}");
} catch (err) {
  console.error("Invalid JSON:", err.message);
} finally {
  console.log("done");
}

function withdraw(balance, amount) {
  if (amount > balance) throw new Error("Insufficient funds");
  return balance - amount;
}
```
**User input sa Node.js:**
```javascript
const readline = require("readline/promises");
const rl = readline.createInterface({ input: process.stdin, output: process.stdout });

async function main() {
  const name = await rl.question("Name: ");
  const age = Number(await rl.question("Age: "));
  if (Number.isNaN(age)) console.log("Invalid age");
  else console.log(`Hi ${name}, next year ${age + 1} ka na.`);
  rl.close();
}
main();
```
""", ex=[
dict(t="Number guessing (Node)", q="Gumawa ng number guessing game sa Node na random ang secret (1–100) at binibilang ang tries.",
     sol="""```javascript
const readline = require("readline/promises");
const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
async function main() {
  const secret = Math.floor(Math.random() * 100) + 1;
  let tries = 0;
  while (true) {
    const g = Number(await rl.question("Hula: "));
    tries++;
    if (g > secret) console.log("Too high");
    else if (g < secret) console.log("Too low");
    else { console.log(`Tama! ${tries} tries`); break; }
  }
  rl.close();
}
main();
```"""),
]),
dict(title="Scope, closures at higher-order functions", body="""
**Closure** — naaalala ng function ang variables sa lugar kung saan ito ginawa.
```javascript
function makeCounter() {
  let count = 0;                // "private" variable
  return () => ++count;
}
const next = makeCounter();
console.log(next(), next(), next());  // 1 2 3

// Higher-order: function na tumatanggap o nagbabalik ng function
function repeat(n, action) {
  for (let i = 0; i < n; i++) action(i);
}
repeat(3, i => console.log("Round", i));
```
**`this`** — depende kung paano tinawag ang function. Ang arrow function ay walang sariling `this` (kinukuha sa labas) — kaya maganda ito sa callbacks.
""", ex=[
dict(t="once()", q="Gumawa ng `once(fn)` na nagbabalik ng function na tatakbo lang **isang beses**; sa mga susunod na tawag, ibabalik lang ang unang result.",
     sol="""```javascript
function once(fn) {
  let done = false, result;
  return (...args) => {
    if (!done) { result = fn(...args); done = true; }
    return result;
  };
}
const init = once(() => { console.log("init!"); return 42; });
console.log(init(), init()); // "init!" isang beses lang, 42 42
```"""),
]),
]),

dict(tab="Hard", kind="hard", intro="Async, classes, algorithms, Node.js, at projects.", lessons=[
dict(title="Asynchronous JS: callbacks, Promises, async/await", body="""
Ang JS ay **single-threaded** — hindi ito naghihintay sa mabagal na task (timer, network, file). Ginagamit ang **event loop**.
```javascript
console.log("1");
setTimeout(() => console.log("2 (after 1s)"), 1000);
console.log("3");
// Output: 1, 3, 2
```
**Promise** — "pangako" ng value sa hinaharap.
```javascript
const wait = (ms) => new Promise(resolve => setTimeout(resolve, ms));

function fakeFetchUser(id) {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      if (id > 0) resolve({ id, name: "User " + id });
      else reject(new Error("Invalid id"));
    }, 500);
  });
}

fakeFetchUser(1)
  .then(user => console.log(user))
  .catch(err => console.error(err.message));
```
**async/await** — mas madaling basahin:
```javascript
async function main() {
  try {
    const u = await fakeFetchUser(1);
    await wait(300);
    const [a, b] = await Promise.all([fakeFetchUser(2), fakeFetchUser(3)]); // sabay
    console.log(u.name, a.name, b.name);
  } catch (e) {
    console.error(e.message);
  }
}
main();
```
`fetch(url)` (kapag may internet) ay nagbabalik din ng Promise: `const data = await (await fetch(url)).json();`
""", ex=[
dict(t="Sequential vs parallel", q="Gumawa ng `task(name, ms)` na nagre-resolve pagkatapos ng `ms`. Patakbuhin ang 3 tasks (1000, 1000, 1000ms) nang **sunod-sunod** at nang **sabay**, at i-log kung gaano katagal bawat isa.",
     sol="""```javascript
const task = (name, ms) => new Promise(r => setTimeout(() => r(name), ms));
async function main() {
  let t = Date.now();
  await task("A", 1000); await task("B", 1000); await task("C", 1000);
  console.log("sequential:", Date.now() - t, "ms");  // ~3000
  t = Date.now();
  await Promise.all([task("A", 1000), task("B", 1000), task("C", 1000)]);
  console.log("parallel:", Date.now() - t, "ms");    // ~1000
}
main();
```"""),
]),
dict(title="Classes at OOP", body="""
```javascript
class BankAccount {
  #balance = 0;                    // tunay na private field
  static bankName = "JSBank";

  constructor(owner, initial = 0) {
    this.owner = owner;
    this.#balance = initial;
  }
  deposit(amount) {
    if (amount <= 0) throw new Error("Must be positive");
    this.#balance += amount;
    return this;                   // para ma-chain
  }
  get balance() { return this.#balance; }
  toString() { return `${this.owner}: ₱${this.#balance.toLocaleString()}`; }
}

class SavingsAccount extends BankAccount {
  constructor(owner, initial, rate) {
    super(owner, initial);
    this.rate = rate;
  }
  addInterest() { return this.deposit(this.balance * this.rate); }
}

const s = new SavingsAccount("Ana", 1000, 0.05);
s.deposit(500).addInterest();
console.log(String(s));   // Ana: ₱1,575
```
Sa ilalim, ang classes ay **prototypes** — bawat object ay may link sa prototype kung saan hinahanap ang methods.
""", ex=[
dict(t="Shapes", q="Gumawa ng base class `Shape` na may `area()`, at `Circle`, `Rect` na nag-o-override. Gumawa ng array ng shapes at kunin ang total area gamit ang `reduce`.",
     sol="""```javascript
class Shape { area() { throw new Error("not implemented"); } }
class Circle extends Shape { constructor(r){ super(); this.r = r; } area(){ return Math.PI * this.r ** 2; } }
class Rect extends Shape { constructor(w,h){ super(); this.w = w; this.h = h; } area(){ return this.w * this.h; } }
const shapes = [new Circle(1), new Rect(2, 3)];
console.log(shapes.reduce((s, sh) => s + sh.area(), 0).toFixed(2));
```"""),
]),
dict(title="Data structures at algorithms", body="""
**Map at Set** — mas angkop kaysa plain object para sa lookups:
```javascript
const m = new Map();
m.set("a", 1).set("b", 2);
console.log(m.get("a"), m.has("b"), m.size);
const unique = [...new Set([1, 2, 2, 3])];   // [1, 2, 3]
```
**Stack at Queue:**
```javascript
const stack = []; stack.push(1); stack.push(2);
console.log(stack.pop());   // 2  (LIFO: huling pumasok, unang lalabas)
const queue = []; queue.push(1); queue.push(2);
console.log(queue.shift()); // 1  (FIFO: unang pumasok, unang lalabas)
```
**Binary search at recursion:**
```javascript
function binarySearch(arr, target) {
  let lo = 0, hi = arr.length - 1;
  while (lo <= hi) {
    const mid = (lo + hi) >> 1;
    if (arr[mid] === target) return mid;
    if (arr[mid] < target) lo = mid + 1; else hi = mid - 1;
  }
  return -1;
}
const fib = (n, memo = {}) =>
  n < 2 ? n : (memo[n] ??= fib(n - 1, memo) + fib(n - 2, memo));
console.log(binarySearch([1, 3, 5, 7], 5), fib(60));
```
""", ex=[
dict(t="Balanced brackets", q="`isBalanced(\"{[()]}\")` → true, `isBalanced(\"([)]\")` → false.",
     hint="Gumamit ng stack. Opening bracket → push. Closing → dapat tugma sa pop.",
     sol="""```javascript
function isBalanced(s) {
  const pairs = { ")": "(", "]": "[", "}": "{" };
  const stack = [];
  for (const ch of s) {
    if ("([{".includes(ch)) stack.push(ch);
    else if (ch in pairs) {
      if (stack.pop() !== pairs[ch]) return false;
    }
  }
  return stack.length === 0;
}
console.log(isBalanced("{[()]}"), isBalanced("([)]"));
```"""),
dict(t="Two sum (O(n))", q="Given `nums` at `target`, ibalik ang indexes ng dalawang number na ang sum ay target, sa isang pass lang.",
     sol="""```javascript
function twoSum(nums, target) {
  const seen = new Map();
  for (let i = 0; i < nums.length; i++) {
    const need = target - nums[i];
    if (seen.has(need)) return [seen.get(need), i];
    seen.set(nums[i], i);
  }
  return null;
}
console.log(twoSum([2, 7, 11, 15], 9)); // [0, 1]
```"""),
]),
dict(title="Node.js: files, modules at simpleng server", body="""
```javascript
// math.js
export function add(a, b) { return a + b; }
// app.mjs  (o i-set ang "type": "module" sa package.json)
import { add } from "./math.js";
```
**Files:**
```javascript
const fs = require("fs/promises");
async function main() {
  await fs.writeFile("notes.txt", "Hello\\n");
  await fs.appendFile("notes.txt", "World\\n");
  const text = await fs.readFile("notes.txt", "utf8");
  console.log(text.split("\\n").filter(Boolean));
}
main();
```
**Simpleng HTTP server (walang install, gumagana offline sa localhost):**
```javascript
const http = require("http");
const todos = ["Learn JS"];
http.createServer((req, res) => {
  if (req.url === "/api/todos") {
    res.writeHead(200, { "Content-Type": "application/json" });
    res.end(JSON.stringify(todos));
  } else {
    res.writeHead(200, { "Content-Type": "text/html" });
    res.end("<h1>Hello from Node</h1>");
  }
}).listen(3000, () => console.log("http://localhost:3000"));
```
`npm init -y` para gumawa ng project; `npm install <pkg>` kapag may internet.
""", ex=[
dict(t="JSON notes CLI", q="Gumawa ng `notes.js` na: `node notes.js add \"text\"` ay nagdadagdag sa `notes.json`, at `node notes.js list` ay nagli-list.",
     hint="`process.argv` ay array: `[node, file, ...args]`.",
     sol="""```javascript
const fs = require("fs");
const FILE = "notes.json";
const notes = fs.existsSync(FILE) ? JSON.parse(fs.readFileSync(FILE, "utf8")) : [];
const [cmd, ...rest] = process.argv.slice(2);
if (cmd === "add") {
  notes.push({ text: rest.join(" "), at: new Date().toISOString() });
  fs.writeFileSync(FILE, JSON.stringify(notes, null, 2));
  console.log("Saved.");
} else if (cmd === "list") {
  notes.forEach((n, i) => console.log(`${i + 1}. ${n.text}`));
} else {
  console.log('Usage: node notes.js add "text" | list');
}
```"""),
]),
dict(title="Susunod na hakbang: project ideas", body="""
1. **Expense tracker (browser)** — form, table, filters by category, total, localStorage, at chart gamit ang `<canvas>`.
2. **Quiz/flashcard app** — sariling data sa JSON, random order, score.
3. **REST API sa Node** — CRUD sa `/api/items` gamit ang `http` module at JSON file storage.
4. **Snake o Tic-tac-toe game** — `<canvas>` o grid ng buttons, game loop gamit ang `setInterval`.
5. **Markdown previewer** — textarea → live HTML preview (gawin ang sariling mini-parser para sa `#`, `**bold**`).

Approach: data muna (anong itsura ng state?) → `render(state)` function → event handlers na nagbabago ng state at tumatawag ng render.
"""),
]),

dict(tab="Cheat Sheet", kind="other", track=False, number=False, lessons=[
dict(title="JavaScript quick reference", cheat=True, body="""
| Syntax | Ibig sabihin |
|---|---|
| `let x = 1; const y = 2;` | variables |
| `` `Hi ${name}` `` | template literal |
| `=== !==` | strict compare (laging gamitin) |
| `a ?? b` | b kung null/undefined ang a |
| `obj?.prop` | optional chaining |
| `cond ? a : b` | ternary |
| `for (const x of arr)` | loop values |
| `for (const k in obj)` | loop keys |
| `arr.push pop shift unshift splice slice` | array edit |
| `arr.map filter reduce find some every forEach` | array methods |
| `arr.sort((a,b) => a - b)` | numeric sort |
| `[...arr] {...obj}` | spread copy |
| `const {a, b} = obj; const [x, y] = arr;` | destructuring |
| `(a, b) => a + b` | arrow function |
| `JSON.stringify(o) / JSON.parse(s)` | JSON |
| `Number(s) String(n) parseInt(s, 10)` | conversion |
| `Math.floor round random max min` | math |
| `try {} catch (e) {} finally {}` | errors |
| `throw new Error("msg")` | sariling error |
| `class A extends B { constructor(){ super(); } }` | class |
| `new Promise((res, rej) => ...)` | promise |
| `async function f(){ await p; }` | async/await |
| `document.querySelector(sel)` | DOM select |
| `el.addEventListener("click", fn)` | event |
| `localStorage.setItem/getItem` | browser storage |
"""),
]),
]
