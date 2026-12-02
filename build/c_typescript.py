from common import logic_lesson
FILE, LANG, ICON, TITLE = "typescript", "typescript", "🔷", "TypeScript"
TIER = "intermediate"
BLURB = "JavaScript na may types. Nahuhuli ang mga mali bago pa tumakbo ang code; gamit sa halos lahat ng modernong web at Node project."

def B(title, title_en, body, body_en, ex=None, cheat=False):
    d = dict(title=title, title_en=title_en, body=body, body_en=body_en)
    if ex: d["ex"] = ex
    if cheat: d["cheat"] = True
    return d

PANES = [
dict(tab="Start Here", kind="other", track=False, number=False, lessons=[
B("Setup: Node, tsc at tsconfig", "Setup: Node, tsc and tsconfig", """
Ang **TypeScript** ay JavaScript na may **types**. Hindi ito direktang tumatakbo: kino-compile muna ito ng `tsc` papuntang ordinaryong JavaScript. Kailangan mo munang matutunan ang basics ng JavaScript (variables, functions, arrays, objects) bago ito.

```bash
node --version                 # kailangan ang Node.js (LTS)
npm install -g typescript      # isang beses lang (kailangan ng internet)
tsc --version

mkdir ts-practice && cd ts-practice
tsc --init                     # gumagawa ng tsconfig.json
tsc app.ts                     # app.ts -> app.js
node app.js
```

```typescript
const name: string = "Juan";
const age: number = 19;
console.log(`Hello, ${name}! Next year you'll be ${age + 1}.`);
```

**Ano ang ginagawa ng types?** Nahuhuli ang mali habang nagta-type ka pa lang:
```typescript
let total: number = 100;
total = "one hundred";     // Error: hindi string ang total
```

### Mga mahalagang setting sa tsconfig.json
```text
{
  "compilerOptions": {
    "target": "ES2022",      // anong bersyon ng JS ang gagawin
    "module": "NodeNext",
    "strict": true,          // ✅ laging naka-on: pinakamaraming nahuhuling mali
    "outDir": "dist",        // dito ilalagay ang .js
    "rootDir": "src"
  }
}
```
- Sa VS Code, built-in na ang TypeScript: may pulang guhit agad ang mali, at lumalabas ang type kapag itinapat ang mouse.
- Mabilis na paraan para mag-run nang hindi nagko-compile: `npx tsx app.ts`. Sa Node 22.6+, `node --experimental-strip-types app.ts`.
- **Types are erased**: sa compile time lang tinitingnan ang types. Walang type checking habang tumatakbo ang program.
""", """
**TypeScript** is JavaScript with **types**. It doesn't run directly: `tsc` first compiles it into plain JavaScript. Learn the JavaScript basics (variables, functions, arrays, objects) before this.

```bash
node --version                 # you need Node.js (LTS)
npm install -g typescript      # once (needs internet)
tsc --version

mkdir ts-practice && cd ts-practice
tsc --init                     # creates tsconfig.json
tsc app.ts                     # app.ts -> app.js
node app.js
```

```typescript
const name: string = "Juan";
const age: number = 19;
console.log(`Hello, ${name}! Next year you'll be ${age + 1}.`);
```

**What do types do?** They catch mistakes while you're still typing:
```typescript
let total: number = 100;
total = "one hundred";     // Error: total isn't a string
```

### Important tsconfig.json settings
```text
{
  "compilerOptions": {
    "target": "ES2022",      // which JS version to output
    "module": "NodeNext",
    "strict": true,          // ✅ always on: catches the most mistakes
    "outDir": "dist",        // where the .js goes
    "rootDir": "src"
  }
}
```
- VS Code has TypeScript built in: mistakes get a red underline right away, and hovering shows the type.
- A quick way to run without compiling: `npx tsx app.ts`. On Node 22.6+, `node --experimental-strip-types app.ts`.
- **Types are erased**: they're only checked at compile time. There's no type checking while the program runs.
"""),
logic_lesson("TypeScript", """const nums: number[] = [4, 9, 2, 7];
let max = nums[0];
for (const n of nums) {
  if (n > max) max = n;
}
console.log(max);   // 9"""),
]),

dict(tab="Easy", kind="easy", lessons=[
B("Basic types at type annotations", "Basic types and type annotations", """
```typescript
let course: string = "BSIT";
let units: number = 21;
let enrolled: boolean = true;
let nothing: null = null;
let notYet: undefined = undefined;

// Type inference: hindi na kailangang isulat kapag halata
let year = 2;            // number
const school = "TNHS";   // literal type "TNHS" (const, hindi magbabago)

console.log(typeof course, typeof units, typeof enrolled);
console.log(`${school}: ${course} year ${year}, ${units} units`);

// any vs unknown
let a: any = "hello";
a = 5;                   // walang check — iwasan
let u: unknown = JSON.parse('{"x": 1}');
if (typeof u === "object" && u !== null && "x" in u) {
  console.log("has x");  // kailangan munang i-check bago gamitin
}
```

| Type | Halimbawa |
|---|---|
| `string` | `"Ana"`, `` `Hi ${name}` `` |
| `number` | `42`, `3.14` (iisang type para sa int at decimal) |
| `boolean` | `true`, `false` |
| `null`, `undefined` | walang value |
| `any` | kahit ano, **walang check** — iwasan |
| `unknown` | kahit ano, pero **dapat i-check** bago gamitin |
| `void` | walang ibinabalik ang function |
| `never` | hindi kailanman nangyayari (hal. function na laging nagtha-throw) |

- Hayaang hulaan ng TypeScript ang type ng local variables. Isulat ang type sa **function parameters** at sa mga public na data.
- Ang `any` ay pinapatay ang type checking. Kung hindi mo alam ang type, gamitin ang `unknown`.
""", """
```typescript
let course: string = "BSIT";
let units: number = 21;
let enrolled: boolean = true;
let nothing: null = null;
let notYet: undefined = undefined;

// Type inference: no need to write it when it's obvious
let year = 2;            // number
const school = "TNHS";   // literal type "TNHS" (const, never changes)

console.log(typeof course, typeof units, typeof enrolled);
console.log(`${school}: ${course} year ${year}, ${units} units`);

// any vs unknown
let a: any = "hello";
a = 5;                   // no checks — avoid it
let u: unknown = JSON.parse('{"x": 1}');
if (typeof u === "object" && u !== null && "x" in u) {
  console.log("has x");  // you must check it before using it
}
```

| Type | Example |
|---|---|
| `string` | `"Ana"`, `` `Hi ${name}` `` |
| `number` | `42`, `3.14` (one type for integers and decimals) |
| `boolean` | `true`, `false` |
| `null`, `undefined` | no value |
| `any` | anything, **no checks** — avoid it |
| `unknown` | anything, but you **must check it** before use |
| `void` | the function returns nothing |
| `never` | never happens (e.g. a function that always throws) |

- Let TypeScript infer the types of local variables. Write types on **function parameters** and on public data.
- `any` switches type checking off. If you don't know the type, use `unknown`.
"""),
B("Arrays, tuples at objects", "Arrays, tuples and objects", """
```typescript
const scores: number[] = [90, 75, 88];
const names: Array<string> = ["Ana", "Ben"];
scores.push(95);
console.log(scores, names.length);

// Tuple: fixed ang haba at type ng bawat posisyon
const point: [number, number] = [10, 20];
const entry: [string, number] = ["Ana", 92];
const [who, grade] = entry;
console.log(point, who, grade);

// Object type
const student: { name: string; age: number; email?: string } = {
  name: "Ana",
  age: 19,                  // email ay optional (?)
};
console.log(student.name, student.email ?? "no email");

// readonly
const days: readonly string[] = ["Mon", "Tue"];
const origin = { x: 0, y: 0 } as const;   // lahat ay readonly at literal
console.log(days[0], origin.x);
```

Ang compiler ang pumipigil sa maling paggamit:
```typescript
const nums: number[] = [1, 2, 3];
nums.push("4");           // Error: hindi number ang "4"

const p: [number, number] = [1, 2];
console.log(p[2]);        // Error: dalawa lang ang laman ng tuple
```
- `number[]` at `Array<number>` ay pareho. Mas karaniwan ang `number[]`.
- Ang `?` sa property ay nangangahulugang puwedeng wala ito (`undefined`).
""", """
```typescript
const scores: number[] = [90, 75, 88];
const names: Array<string> = ["Ana", "Ben"];
scores.push(95);
console.log(scores, names.length);

// Tuple: fixed length and a type for each position
const point: [number, number] = [10, 20];
const entry: [string, number] = ["Ana", 92];
const [who, grade] = entry;
console.log(point, who, grade);

// Object type
const student: { name: string; age: number; email?: string } = {
  name: "Ana",
  age: 19,                  // email is optional (?)
};
console.log(student.name, student.email ?? "no email");

// readonly
const days: readonly string[] = ["Mon", "Tue"];
const origin = { x: 0, y: 0 } as const;   // everything readonly and literal
console.log(days[0], origin.x);
```

The compiler stops misuse:
```typescript
const nums: number[] = [1, 2, 3];
nums.push("4");           // Error: "4" isn't a number

const p: [number, number] = [1, 2];
console.log(p[2]);        // Error: the tuple only has two items
```
- `number[]` and `Array<number>` are the same. `number[]` is more common.
- A `?` on a property means it may be missing (`undefined`).
"""),
B("Functions na may types", "Typed functions", """
```typescript
function add(a: number, b: number): number {
  return a + b;
}

const greet = (name: string, greeting = "Hello"): string => `${greeting}, ${name}!`;

function average(...values: number[]): number {     // rest parameter
  return values.length ? values.reduce((s, v) => s + v, 0) / values.length : 0;
}

function log(message: string, level?: "info" | "warn"): void {   // optional
  console.log(`[${level ?? "info"}] ${message}`);
}

// Function type
type MathOp = (a: number, b: number) => number;
const multiply: MathOp = (a, b) => a * b;            // a at b ay number na

function apply(x: number, f: (n: number) => number): number {
  return f(x);
}

console.log(add(3, 4));
console.log(greet("Ana"), greet("Ben", "Hi"));
console.log(average(90, 85, 77).toFixed(2));
log("Saved");
log("Low stock", "warn");
console.log(multiply(6, 7), apply(5, n => n * n));
```

```typescript
function add(a: number, b: number): number {
  return a + b;
}
add("3", 4);          // Error: string ang "3"
add(1);               // Error: kulang ang argument
```
- Laging lagyan ng type ang **parameters**. Ang return type ay kadalasang nahuhulaan, pero mabuting isulat sa mga exported na function.
- `(a: number) => number` ang paraan ng pagsulat ng type ng function.
""", """
```typescript
function add(a: number, b: number): number {
  return a + b;
}

const greet = (name: string, greeting = "Hello"): string => `${greeting}, ${name}!`;

function average(...values: number[]): number {     // rest parameter
  return values.length ? values.reduce((s, v) => s + v, 0) / values.length : 0;
}

function log(message: string, level?: "info" | "warn"): void {   // optional
  console.log(`[${level ?? "info"}] ${message}`);
}

// Function type
type MathOp = (a: number, b: number) => number;
const multiply: MathOp = (a, b) => a * b;            // a and b are already numbers

function apply(x: number, f: (n: number) => number): number {
  return f(x);
}

console.log(add(3, 4));
console.log(greet("Ana"), greet("Ben", "Hi"));
console.log(average(90, 85, 77).toFixed(2));
log("Saved");
log("Low stock", "warn");
console.log(multiply(6, 7), apply(5, n => n * n));
```

```typescript
function add(a: number, b: number): number {
  return a + b;
}
add("3", 4);          // Error: "3" is a string
add(1);               // Error: an argument is missing
```
- Always type the **parameters**. The return type is usually inferred, but it's good to write it on exported functions.
- `(a: number) => number` is how you write a function's type.
"""),
B("Union types at narrowing", "Union types and narrowing", """
Ang **union** (`A | B`) ay value na puwedeng isa sa ilang type. Bago gamitin, kailangang **paliitin** (narrow) kung alin talaga.

```typescript
function formatId(id: string | number): string {
  if (typeof id === "number") {
    return id.toString().padStart(5, "0");   // dito, number na si id
  }
  return id.toUpperCase();                    // dito, string na
}
console.log(formatId(42), formatId("ab-7"));

// Literal union: limitadong pagpipilian
type Status = "pending" | "paid" | "shipped";
function label(s: Status): string {
  switch (s) {
    case "pending": return "⏳ Waiting";
    case "paid":    return "💳 Paid";
    case "shipped": return "📦 On the way";
  }
}
console.log(label("paid"));

// null checks
function initials(name: string | null): string {
  if (!name) return "?";
  return name.split(" ").map(w => w[0]).join("");
}
console.log(initials("Juan Dela Cruz"), initials(null));

// Array.isArray at "in"
function count(x: string | string[]): number {
  return Array.isArray(x) ? x.length : 1;
}
console.log(count("a"), count(["a", "b", "c"]));
```

```typescript
type Status = "pending" | "paid" | "shipped";
const s: Status = "payed";            // Error: typo, hindi kasama sa pagpipilian
```

| Paraan ng narrowing | Halimbawa |
|---|---|
| `typeof` | `typeof x === "string"` |
| truthiness | `if (name) { ... }` |
| `Array.isArray` | `Array.isArray(x)` |
| `in` | `"email" in user` |
| `instanceof` | `err instanceof Error` |
| equality | `s === "paid"` |
""", """
A **union** (`A | B`) is a value that can be one of several types. Before using it, you have to **narrow** it down to which one it really is.

```typescript
function formatId(id: string | number): string {
  if (typeof id === "number") {
    return id.toString().padStart(5, "0");   // here, id is a number
  }
  return id.toUpperCase();                    // here, it's a string
}
console.log(formatId(42), formatId("ab-7"));

// Literal union: a limited set of choices
type Status = "pending" | "paid" | "shipped";
function label(s: Status): string {
  switch (s) {
    case "pending": return "⏳ Waiting";
    case "paid":    return "💳 Paid";
    case "shipped": return "📦 On the way";
  }
}
console.log(label("paid"));

// null checks
function initials(name: string | null): string {
  if (!name) return "?";
  return name.split(" ").map(w => w[0]).join("");
}
console.log(initials("Juan Dela Cruz"), initials(null));

// Array.isArray and "in"
function count(x: string | string[]): number {
  return Array.isArray(x) ? x.length : 1;
}
console.log(count("a"), count(["a", "b", "c"]));
```

```typescript
type Status = "pending" | "paid" | "shipped";
const s: Status = "payed";            // Error: a typo, not one of the choices
```

| Narrowing technique | Example |
|---|---|
| `typeof` | `typeof x === "string"` |
| truthiness | `if (name) { ... }` |
| `Array.isArray` | `Array.isArray(x)` |
| `in` | `"email" in user` |
| `instanceof` | `err instanceof Error` |
| equality | `s === "paid"` |
"""),
B("Interfaces at type aliases", "Interfaces and type aliases", """
```typescript
interface Student {
  id: number;
  name: string;
  course: string;
  gpa?: number;                 // optional
  readonly createdAt: string;   // hindi mababago
}

type Course = { code: string; title: string; units: number };

const ana: Student = { id: 1, name: "Ana", course: "BSIT", createdAt: "2026-06-15" };
const it101: Course = { code: "IT101", title: "Intro to Computing", units: 3 };

function describe(s: Student): string {
  return `${s.name} (${s.course}) GPA: ${s.gpa ?? "n/a"}`;
}
console.log(describe(ana));
console.log(`${it101.code}: ${it101.title}`);

// extends: pagpapalawak ng interface
interface Scholar extends Student {
  scholarship: string;
}
const ben: Scholar = { id: 2, name: "Ben", course: "BSCS", gpa: 1.5, createdAt: "2026-06-15", scholarship: "DOST" };
console.log(describe(ben), "-", ben.scholarship);

// type alias para sa union at intersection
type Id = number | string;
type WithTimestamps = { createdAt: string; updatedAt: string };
type Post = { title: string } & WithTimestamps;
const p: Post = { title: "Hello", createdAt: "2026-12-01", updatedAt: "2026-12-02" };
console.log(p.title, p.updatedAt);
```

```typescript
interface Student { id: number; name: string; readonly createdAt: string }
const s: Student = { id: 1, name: "Ana", createdAt: "2026-06-15" };
s.createdAt = "2027-01-01";   // Error: readonly
const t: Student = { id: 2, name: "Ben" };   // Error: kulang ang createdAt
```

| Gamitin ang | Kapag |
|---|---|
| `interface` | hugis ng object/class; puwedeng i-`extends` |
| `type` | union (`A \\| B`), intersection (`A & B`), tuple, function type |

Sa pang-araw-araw na code, halos pareho sila. Pumili ng isa at maging consistent.
""", """
```typescript
interface Student {
  id: number;
  name: string;
  course: string;
  gpa?: number;                 // optional
  readonly createdAt: string;   // can't be changed
}

type Course = { code: string; title: string; units: number };

const ana: Student = { id: 1, name: "Ana", course: "BSIT", createdAt: "2026-06-15" };
const it101: Course = { code: "IT101", title: "Intro to Computing", units: 3 };

function describe(s: Student): string {
  return `${s.name} (${s.course}) GPA: ${s.gpa ?? "n/a"}`;
}
console.log(describe(ana));
console.log(`${it101.code}: ${it101.title}`);

// extends: extending an interface
interface Scholar extends Student {
  scholarship: string;
}
const ben: Scholar = { id: 2, name: "Ben", course: "BSCS", gpa: 1.5, createdAt: "2026-06-15", scholarship: "DOST" };
console.log(describe(ben), "-", ben.scholarship);

// type alias for unions and intersections
type Id = number | string;
type WithTimestamps = { createdAt: string; updatedAt: string };
type Post = { title: string } & WithTimestamps;
const p: Post = { title: "Hello", createdAt: "2026-12-01", updatedAt: "2026-12-02" };
console.log(p.title, p.updatedAt);
```

```typescript
interface Student { id: number; name: string; readonly createdAt: string }
const s: Student = { id: 1, name: "Ana", createdAt: "2026-06-15" };
s.createdAt = "2027-01-01";   // Error: readonly
const t: Student = { id: 2, name: "Ben" };   // Error: createdAt is missing
```

| Use | When |
|---|---|
| `interface` | the shape of an object/class; can be `extends`ed |
| `type` | unions (`A \\| B`), intersections (`A & B`), tuples, function types |

In everyday code they're almost the same. Pick one and be consistent.
""", ex=[dict(t="Cart total", t_en="Cart total",
 q="Gumawa ng `interface CartItem` (name, price, qty) at function na `total(items)` na nagbabalik ng kabuuan, kasama ang 12% VAT.",
 q_en="Create an `interface CartItem` (name, price, qty) and a function `total(items)` that returns the total including 12% VAT.",
 hint="`items.reduce((sum, i) => sum + i.price * i.qty, 0)`, tapos `* 1.12`.",
 hint_en="`items.reduce((sum, i) => sum + i.price * i.qty, 0)`, then `* 1.12`.",
 sol="""```typescript
interface CartItem {
  name: string;
  price: number;
  qty: number;
}

function total(items: CartItem[], vat = 0.12): number {
  const subtotal = items.reduce((sum, i) => sum + i.price * i.qty, 0);
  return Math.round(subtotal * (1 + vat) * 100) / 100;
}

const cart: CartItem[] = [
  { name: "Notebook", price: 45, qty: 3 },
  { name: "Ballpen", price: 12, qty: 5 },
];
console.log(`Total: ₱${total(cart).toFixed(2)}`);
```""")]),
]),

dict(tab="Intermediate", kind="intermediate", lessons=[
B("Classes", "Classes", """
```typescript
class Account {
  private balance = 0;                       // sa loob lang ng class
  static count = 0;

  constructor(public readonly owner: string, initial = 0) {   // parameter property
    this.balance = initial;
    Account.count++;
  }

  deposit(amount: number): this {
    if (amount <= 0) throw new Error("Amount must be positive");
    this.balance += amount;
    return this;                             // para ma-chain
  }

  get current(): number {                    // getter
    return this.balance;
  }
}

class Savings extends Account {
  constructor(owner: string, private rate: number) {
    super(owner);
  }
  addInterest(): void {
    this.deposit(this.current * this.rate);
  }
}

const a = new Account("Ana", 500).deposit(250);
const s = new Savings("Ben", 0.05);
s.deposit(1000);
s.addInterest();
console.log(a.owner, a.current);
console.log(s.owner, s.current);
console.log("Accounts:", Account.count);

// implements: sundin ang interface
interface Shape { area(): number }
class Circle implements Shape {
  constructor(private r: number) {}
  area() { return Math.PI * this.r ** 2; }
}
console.log(new Circle(2).area().toFixed(2));
```

```typescript
class Account {
  private balance = 0;
}
const acc = new Account();
console.log(acc.balance);     // Error: private
```

| Modifier | Nakikita sa |
|---|---|
| `public` (default) | kahit saan |
| `private` | sa loob lang ng class (compile-time) |
| `protected` | sa class at sa mga subclass |
| `readonly` | puwedeng i-set sa constructor lang |
| `#field` | tunay na private kahit sa runtime (JavaScript feature) |

- **Parameter properties** (`constructor(public owner: string)`) ay maikling paraan ng pag-declare at pag-assign ng field nang sabay.
""", """
```typescript
class Account {
  private balance = 0;                       // only inside the class
  static count = 0;

  constructor(public readonly owner: string, initial = 0) {   // parameter property
    this.balance = initial;
    Account.count++;
  }

  deposit(amount: number): this {
    if (amount <= 0) throw new Error("Amount must be positive");
    this.balance += amount;
    return this;                             // so calls can be chained
  }

  get current(): number {                    // getter
    return this.balance;
  }
}

class Savings extends Account {
  constructor(owner: string, private rate: number) {
    super(owner);
  }
  addInterest(): void {
    this.deposit(this.current * this.rate);
  }
}

const a = new Account("Ana", 500).deposit(250);
const s = new Savings("Ben", 0.05);
s.deposit(1000);
s.addInterest();
console.log(a.owner, a.current);
console.log(s.owner, s.current);
console.log("Accounts:", Account.count);

// implements: follow an interface
interface Shape { area(): number }
class Circle implements Shape {
  constructor(private r: number) {}
  area() { return Math.PI * this.r ** 2; }
}
console.log(new Circle(2).area().toFixed(2));
```

```typescript
class Account {
  private balance = 0;
}
const acc = new Account();
console.log(acc.balance);     // Error: private
```

| Modifier | Visible in |
|---|---|
| `public` (default) | everywhere |
| `private` | inside the class only (compile-time) |
| `protected` | the class and its subclasses |
| `readonly` | can only be set in the constructor |
| `#field` | truly private, even at runtime (a JavaScript feature) |

- **Parameter properties** (`constructor(public owner: string)`) are a short way to declare and assign a field at once.
"""),
B("Generics", "Generics", """
Ang **generics** ay type na may parameter (`<T>`): iisang code na gumagana sa maraming type, pero type-safe pa rin.

```typescript
function first<T>(items: T[]): T | undefined {
  return items[0];
}
const n = first([3, 1, 2]);          // number | undefined
const s = first(["a", "b"]);         // string | undefined
console.log(n, s);

// Generic interface
interface ApiResponse<T> {
  ok: boolean;
  data: T;
  error?: string;
}
const res: ApiResponse<{ id: number; name: string }[]> = {
  ok: true,
  data: [{ id: 1, name: "Ana" }, { id: 2, name: "Ben" }],
};
console.log(res.data.map(u => u.name).join(", "));

// Constraint: T ay dapat may "length"
function longest<T extends { length: number }>(a: T, b: T): T {
  return a.length >= b.length ? a : b;
}
console.log(longest("apple", "fig"), longest([1, 2], [1, 2, 3]));

// Generic class
class Stack<T> {
  private items: T[] = [];
  push(x: T) { this.items.push(x); }
  pop(): T | undefined { return this.items.pop(); }
  get size() { return this.items.length; }
}
const undo = new Stack<string>();
undo.push("type A"); undo.push("type B");
console.log(undo.pop(), undo.size);

// keyof: pangalan ng property bilang type
function pluck<T, K extends keyof T>(objs: T[], key: K): T[K][] {
  return objs.map(o => o[key]);
}
console.log(pluck([{ id: 1, name: "Ana" }, { id: 2, name: "Ben" }], "name"));
```

```typescript
class Stack<T> { private items: T[] = []; push(x: T) { this.items.push(x); } }
const nums = new Stack<number>();
nums.push("3");        // Error: number lang ang tinatanggap
```
- Kapag nakita mo ang `Array<T>`, `Promise<T>`, `Map<K, V>` — generics iyan.
- Kadalasan hindi mo na kailangang isulat ang `<T>` sa pagtawag; nahuhulaan ito mula sa argument.
""", """
**Generics** are types with a parameter (`<T>`): one piece of code that works with many types, while staying type-safe.

```typescript
function first<T>(items: T[]): T | undefined {
  return items[0];
}
const n = first([3, 1, 2]);          // number | undefined
const s = first(["a", "b"]);         // string | undefined
console.log(n, s);

// Generic interface
interface ApiResponse<T> {
  ok: boolean;
  data: T;
  error?: string;
}
const res: ApiResponse<{ id: number; name: string }[]> = {
  ok: true,
  data: [{ id: 1, name: "Ana" }, { id: 2, name: "Ben" }],
};
console.log(res.data.map(u => u.name).join(", "));

// Constraint: T must have a "length"
function longest<T extends { length: number }>(a: T, b: T): T {
  return a.length >= b.length ? a : b;
}
console.log(longest("apple", "fig"), longest([1, 2], [1, 2, 3]));

// Generic class
class Stack<T> {
  private items: T[] = [];
  push(x: T) { this.items.push(x); }
  pop(): T | undefined { return this.items.pop(); }
  get size() { return this.items.length; }
}
const undo = new Stack<string>();
undo.push("type A"); undo.push("type B");
console.log(undo.pop(), undo.size);

// keyof: a property name as a type
function pluck<T, K extends keyof T>(objs: T[], key: K): T[K][] {
  return objs.map(o => o[key]);
}
console.log(pluck([{ id: 1, name: "Ana" }, { id: 2, name: "Ben" }], "name"));
```

```typescript
class Stack<T> { private items: T[] = []; push(x: T) { this.items.push(x); } }
const nums = new Stack<number>();
nums.push("3");        // Error: only numbers are accepted
```
- When you see `Array<T>`, `Promise<T>`, `Map<K, V>` — those are generics.
- Usually you don't need to write `<T>` when calling; it's inferred from the arguments.
"""),
B("Enums, literal types at as const", "Enums, literal types and as const", """
```typescript
// Enum
enum Role { Student, Teacher, Admin }
enum Color { Red = "RED", Green = "GREEN" }
console.log(Role.Teacher, Role[2], Color.Green);

// Kadalasang mas simple: literal union
type Size = "S" | "M" | "L";
const price: Record<Size, number> = { S: 79, M: 99, L: 119 };
console.log(price.M);

// as const: ginagawang readonly at literal ang data
const LEVELS = ["easy", "medium", "hard"] as const;
type Level = typeof LEVELS[number];          // "easy" | "medium" | "hard"
function points(l: Level): number {
  return (LEVELS.indexOf(l) + 1) * 10;
}
console.log(points("hard"));
for (const l of LEVELS) console.log(l, points(l));

// satisfies: i-check ang hugis pero panatilihin ang eksaktong type
const routes = {
  home: "/",
  about: "/about",
} satisfies Record<string, string>;
console.log(routes.about);
```

- Para sa bagong code, mas pinipili ng marami ang **literal union + `as const`** kaysa `enum`: walang dagdag na JavaScript na nagagawa, at mas simple.
- Ang `Record<K, V>` ay object na ang mga key ay `K` at ang mga value ay `V`.
""", """
```typescript
// Enum
enum Role { Student, Teacher, Admin }
enum Color { Red = "RED", Green = "GREEN" }
console.log(Role.Teacher, Role[2], Color.Green);

// Often simpler: a literal union
type Size = "S" | "M" | "L";
const price: Record<Size, number> = { S: 79, M: 99, L: 119 };
console.log(price.M);

// as const: makes data readonly and literal
const LEVELS = ["easy", "medium", "hard"] as const;
type Level = typeof LEVELS[number];          // "easy" | "medium" | "hard"
function points(l: Level): number {
  return (LEVELS.indexOf(l) + 1) * 10;
}
console.log(points("hard"));
for (const l of LEVELS) console.log(l, points(l));

// satisfies: check the shape but keep the exact type
const routes = {
  home: "/",
  about: "/about",
} satisfies Record<string, string>;
console.log(routes.about);
```

- For new code, many people prefer a **literal union + `as const`** over `enum`: no extra JavaScript is generated, and it's simpler.
- `Record<K, V>` is an object whose keys are `K` and whose values are `V`.
"""),
B("Utility types", "Utility types", """
May mga built-in na "pang-transform" ng types ang TypeScript. Iwas ulit-ulit na pagsulat ng halos parehong interface.

```typescript
interface User {
  id: number;
  name: string;
  email: string;
  password: string;
}

type UserUpdate = Partial<User>;                 // lahat ay optional
type PublicUser = Omit<User, "password">;        // tanggalin ang password
type Login = Pick<User, "email" | "password">;   // ito lang
type NewUser = Omit<User, "id">;
type FrozenUser = Readonly<User>;

function update(u: User, changes: UserUpdate): User {
  return { ...u, ...changes };
}
function toPublic({ password, ...rest }: User): PublicUser {
  return rest;
}

const u: User = { id: 1, name: "Ana", email: "ana@school.edu.ph", password: "s3cret" };
const u2 = update(u, { name: "Ana Santos" });
console.log(toPublic(u2));

const login: Login = { email: u.email, password: "s3cret" };
console.log(Object.keys(login));

// Record at ReturnType
const stock: Record<string, number> = { pen: 12, notebook: 5 };
function makeUser(name: string) { return { name, active: true }; }
type MadeUser = ReturnType<typeof makeUser>;     // { name: string; active: boolean }
const m: MadeUser = makeUser("Ben");
console.log(stock.pen, m);
```

| Utility | Ginagawa |
|---|---|
| `Partial<T>` | lahat ng property ay optional |
| `Required<T>` | lahat ay required |
| `Readonly<T>` | lahat ay readonly |
| `Pick<T, K>` | ilang property lang |
| `Omit<T, K>` | lahat maliban sa ilan |
| `Record<K, V>` | object na may key `K` at value `V` |
| `ReturnType<F>` / `Parameters<F>` | type ng return / parameters ng function |
| `NonNullable<T>` | tanggalin ang `null` at `undefined` |
""", """
TypeScript has built-in "type transformers". They save you from writing nearly identical interfaces over and over.

```typescript
interface User {
  id: number;
  name: string;
  email: string;
  password: string;
}

type UserUpdate = Partial<User>;                 // everything optional
type PublicUser = Omit<User, "password">;        // remove the password
type Login = Pick<User, "email" | "password">;   // only these
type NewUser = Omit<User, "id">;
type FrozenUser = Readonly<User>;

function update(u: User, changes: UserUpdate): User {
  return { ...u, ...changes };
}
function toPublic({ password, ...rest }: User): PublicUser {
  return rest;
}

const u: User = { id: 1, name: "Ana", email: "ana@school.edu.ph", password: "s3cret" };
const u2 = update(u, { name: "Ana Santos" });
console.log(toPublic(u2));

const login: Login = { email: u.email, password: "s3cret" };
console.log(Object.keys(login));

// Record and ReturnType
const stock: Record<string, number> = { pen: 12, notebook: 5 };
function makeUser(name: string) { return { name, active: true }; }
type MadeUser = ReturnType<typeof makeUser>;     // { name: string; active: boolean }
const m: MadeUser = makeUser("Ben");
console.log(stock.pen, m);
```

| Utility | What it does |
|---|---|
| `Partial<T>` | every property optional |
| `Required<T>` | every property required |
| `Readonly<T>` | every property readonly |
| `Pick<T, K>` | only some properties |
| `Omit<T, K>` | everything except some |
| `Record<K, V>` | an object with keys `K` and values `V` |
| `ReturnType<F>` / `Parameters<F>` | a function's return / parameter types |
| `NonNullable<T>` | removes `null` and `undefined` |
"""),
B("Async, Promises at types ng data mula sa labas", "Async, Promises and typing outside data", """
```typescript
interface Todo { id: number; title: string; done: boolean }

// Kunwari ay API: nagbabalik ng Promise<Todo[]>
function fetchTodos(): Promise<Todo[]> {
  return new Promise(resolve =>
    setTimeout(() => resolve([
      { id: 1, title: "Review notes", done: true },
      { id: 2, title: "Submit project", done: false },
    ]), 100));
}

async function main(): Promise<void> {
  const todos = await fetchTodos();               // Todo[]
  const pending = todos.filter(t => !t.done);
  console.log(`${pending.length} pending:`, pending.map(t => t.title));

  try {
    await Promise.reject(new Error("Network down"));
  } catch (err: unknown) {                         // ang catch ay laging unknown
    const msg = err instanceof Error ? err.message : String(err);
    console.log("Failed:", msg);
  }
}
main();

// Data mula sa labas (JSON, API, form): HUWAG basta pagkatiwalaan
function isTodo(x: unknown): x is Todo {          // type guard
  return typeof x === "object" && x !== null &&
    typeof (x as Todo).id === "number" &&
    typeof (x as Todo).title === "string" &&
    typeof (x as Todo).done === "boolean";
}
const raw: unknown = JSON.parse('[{"id":3,"title":"Buy load","done":false},{"id":"x"}]');
const valid = Array.isArray(raw) ? raw.filter(isTodo) : [];
console.log("valid:", valid.length);
```

- Ang `async` function ay laging nagbabalik ng `Promise<T>`.
- **Mahalagang paalala:** ang `as Todo[]` sa resulta ng `fetch().json()` ay *pangako* mo lang sa compiler — walang tunay na check. Para sa totoong app, i-validate gamit ang type guard o library tulad ng **Zod**.
""", """
```typescript
interface Todo { id: number; title: string; done: boolean }

// Pretend API: returns a Promise<Todo[]>
function fetchTodos(): Promise<Todo[]> {
  return new Promise(resolve =>
    setTimeout(() => resolve([
      { id: 1, title: "Review notes", done: true },
      { id: 2, title: "Submit project", done: false },
    ]), 100));
}

async function main(): Promise<void> {
  const todos = await fetchTodos();               // Todo[]
  const pending = todos.filter(t => !t.done);
  console.log(`${pending.length} pending:`, pending.map(t => t.title));

  try {
    await Promise.reject(new Error("Network down"));
  } catch (err: unknown) {                         // catch is always unknown
    const msg = err instanceof Error ? err.message : String(err);
    console.log("Failed:", msg);
  }
}
main();

// Outside data (JSON, APIs, forms): DON'T just trust it
function isTodo(x: unknown): x is Todo {          // type guard
  return typeof x === "object" && x !== null &&
    typeof (x as Todo).id === "number" &&
    typeof (x as Todo).title === "string" &&
    typeof (x as Todo).done === "boolean";
}
const raw: unknown = JSON.parse('[{"id":3,"title":"Buy load","done":false},{"id":"x"}]');
const valid = Array.isArray(raw) ? raw.filter(isTodo) : [];
console.log("valid:", valid.length);
```

- An `async` function always returns a `Promise<T>`.
- **Important:** `as Todo[]` on the result of `fetch().json()` is just *your promise* to the compiler — nothing is actually checked. For a real app, validate with a type guard or a library like **Zod**.
"""),
B("Modules at project setup", "Modules and project setup", """
```text
my-app/
├── package.json
├── tsconfig.json
└── src/
    ├── types.ts
    ├── grades.ts
    └── index.ts
```

```typescript
// src/types.ts
export interface Grade { name: string; score: number }

// src/grades.ts
import type { Grade } from "./types.js";
export function average(gs: Grade[]): number {
  return gs.reduce((s, g) => s + g.score, 0) / gs.length;
}
export default function best(gs: Grade[]): Grade {
  return gs.reduce((a, b) => (b.score > a.score ? b : a));
}

// src/index.ts
import best, { average } from "./grades.js";
const gs = [{ name: "Ana", score: 92 }, { name: "Ben", score: 85 }];
console.log(average(gs), best(gs).name);
```

```bash
npm init -y
npm install --save-dev typescript tsx @types/node
npx tsc --init
npx tsx src/index.ts           # run habang nagde-develop
npx tsc                        # compile lahat papunta sa dist/
node dist/index.js
```

- `import type` — para sa types lang; nabubura ito sa JavaScript.
- Sa `"module": "NodeNext"`, isulat ang `.js` sa import path kahit `.ts` ang file (dahil `.js` ang tatakbo).
- **`@types/...`** — mga type definition para sa JavaScript libraries (hal. `@types/node`, `@types/express`). Maraming bagong library ang may sarili nang types.
- Idagdag sa `package.json`: `"scripts": { "dev": "tsx watch src/index.ts", "build": "tsc", "start": "node dist/index.js" }`.
""", """
```text
my-app/
├── package.json
├── tsconfig.json
└── src/
    ├── types.ts
    ├── grades.ts
    └── index.ts
```

```typescript
// src/types.ts
export interface Grade { name: string; score: number }

// src/grades.ts
import type { Grade } from "./types.js";
export function average(gs: Grade[]): number {
  return gs.reduce((s, g) => s + g.score, 0) / gs.length;
}
export default function best(gs: Grade[]): Grade {
  return gs.reduce((a, b) => (b.score > a.score ? b : a));
}

// src/index.ts
import best, { average } from "./grades.js";
const gs = [{ name: "Ana", score: 92 }, { name: "Ben", score: 85 }];
console.log(average(gs), best(gs).name);
```

```bash
npm init -y
npm install --save-dev typescript tsx @types/node
npx tsc --init
npx tsx src/index.ts           # run while developing
npx tsc                        # compile everything into dist/
node dist/index.js
```

- `import type` — for types only; it's erased from the JavaScript.
- With `"module": "NodeNext"`, write `.js` in import paths even though the file is `.ts` (because `.js` is what runs).
- **`@types/...`** — type definitions for JavaScript libraries (e.g. `@types/node`, `@types/express`). Many newer libraries ship their own types.
- Add to `package.json`: `"scripts": { "dev": "tsx watch src/index.ts", "build": "tsc", "start": "node dist/index.js" }`.
"""),
]),

dict(tab="Hard", kind="hard", lessons=[
B("Discriminated unions at exhaustive checks", "Discriminated unions and exhaustive checks", """
Isa sa pinakamakapangyarihang pattern ng TypeScript: union ng mga object na may iisang "tag" na property.

```typescript
type Shape =
  | { kind: "circle"; radius: number }
  | { kind: "rect"; width: number; height: number }
  | { kind: "triangle"; base: number; height: number };

function area(s: Shape): number {
  switch (s.kind) {
    case "circle":   return Math.PI * s.radius ** 2;   // alam ng TS na may radius
    case "rect":     return s.width * s.height;
    case "triangle": return (s.base * s.height) / 2;
    default: {
      const never: never = s;      // kapag may nakalimutang kaso, magka-compile error dito
      return never;
    }
  }
}

const shapes: Shape[] = [
  { kind: "circle", radius: 1 },
  { kind: "rect", width: 2, height: 3 },
  { kind: "triangle", base: 4, height: 5 },
];
for (const s of shapes) console.log(s.kind.padEnd(9), area(s).toFixed(2));

// Para sa estado ng request
type Result<T> =
  | { status: "loading" }
  | { status: "ok"; data: T }
  | { status: "error"; message: string };

function render(r: Result<string[]>): string {
  if (r.status === "loading") return "Loading…";
  if (r.status === "error") return `Error: ${r.message}`;
  return r.data.join(", ");
}
console.log(render({ status: "ok", data: ["Ana", "Ben"] }));
console.log(render({ status: "error", message: "timeout" }));
```

- Ang `kind`/`status` ang **discriminant**: kapag na-check mo ito, alam na ng TypeScript ang buong hugis.
- Ang `never` sa `default` ay **exhaustive check**: kapag nagdagdag ka ng bagong uri ng `Shape` pero nakalimutang asikasuhin, mahuhuli ito ng compiler.
- Mas mabuti ito kaysa maraming optional na property (`data?`, `error?`) na puwedeng magsalungatan.
""", """
One of TypeScript's most powerful patterns: a union of objects that share one "tag" property.

```typescript
type Shape =
  | { kind: "circle"; radius: number }
  | { kind: "rect"; width: number; height: number }
  | { kind: "triangle"; base: number; height: number };

function area(s: Shape): number {
  switch (s.kind) {
    case "circle":   return Math.PI * s.radius ** 2;   // TS knows it has a radius
    case "rect":     return s.width * s.height;
    case "triangle": return (s.base * s.height) / 2;
    default: {
      const never: never = s;      // if a case is forgotten, this line won't compile
      return never;
    }
  }
}

const shapes: Shape[] = [
  { kind: "circle", radius: 1 },
  { kind: "rect", width: 2, height: 3 },
  { kind: "triangle", base: 4, height: 5 },
];
for (const s of shapes) console.log(s.kind.padEnd(9), area(s).toFixed(2));

// For the state of a request
type Result<T> =
  | { status: "loading" }
  | { status: "ok"; data: T }
  | { status: "error"; message: string };

function render(r: Result<string[]>): string {
  if (r.status === "loading") return "Loading…";
  if (r.status === "error") return `Error: ${r.message}`;
  return r.data.join(", ");
}
console.log(render({ status: "ok", data: ["Ana", "Ben"] }));
console.log(render({ status: "error", message: "timeout" }));
```

- `kind`/`status` is the **discriminant**: once you check it, TypeScript knows the whole shape.
- `never` in `default` is an **exhaustive check**: if you add a new kind of `Shape` but forget to handle it, the compiler catches it.
- This beats many optional properties (`data?`, `error?`) that can contradict each other.
"""),
B("Advanced types: keyof, mapped at conditional types", "Advanced types: keyof, mapped and conditional types", """
Hindi mo kailangan ang mga ito araw-araw, pero makikita mo sila sa mga library. Mabuting kaya mong basahin.

```typescript
interface Settings { theme: string; fontSize: number; sidebar: boolean }

// keyof: union ng mga pangalan ng property
type SettingKey = keyof Settings;               // "theme" | "fontSize" | "sidebar"

function setting<K extends keyof Settings>(s: Settings, key: K): Settings[K] {
  return s[key];                                // tama ang return type bawat key
}
const s: Settings = { theme: "dark", fontSize: 16, sidebar: true };
const size = setting(s, "fontSize");            // number
console.log(size + 2, setting(s, "theme"));

// Mapped type: gumawa ng bagong type mula sa bawat key
type Flags<T> = { [K in keyof T]: boolean };
const changed: Flags<Settings> = { theme: true, fontSize: false, sidebar: false };
console.log(changed);

type Getters<T> = { [K in keyof T as `get${Capitalize<string & K>}`]: () => T[K] };
const g: Getters<Settings> = { getTheme: () => "dark", getFontSize: () => 16, getSidebar: () => true };
console.log(g.getTheme());

// Conditional type
type IsString<T> = T extends string ? "yes" : "no";
const a: IsString<"hi"> = "yes";
const b: IsString<42> = "no";
console.log(a, b);

// Template literal types
type Event = `on${"Click" | "Hover"}`;          // "onClick" | "onHover"
const e: Event = "onHover";
console.log(e);
```

| Syntax | Ibig sabihin |
|---|---|
| `keyof T` | mga pangalan ng property ng `T` |
| `T[K]` | ang type ng property `K` |
| `{ [K in keyof T]: X }` | mapped type: bawat key → `X` |
| `A extends B ? X : Y` | conditional type |
| `` `prefix${T}` `` | template literal type |
| `typeof value` | type ng isang value |
""", """
You don't need these every day, but you'll see them in libraries. It's good to be able to read them.

```typescript
interface Settings { theme: string; fontSize: number; sidebar: boolean }

// keyof: a union of property names
type SettingKey = keyof Settings;               // "theme" | "fontSize" | "sidebar"

function setting<K extends keyof Settings>(s: Settings, key: K): Settings[K] {
  return s[key];                                // the right return type for each key
}
const s: Settings = { theme: "dark", fontSize: 16, sidebar: true };
const size = setting(s, "fontSize");            // number
console.log(size + 2, setting(s, "theme"));

// Mapped type: build a new type from every key
type Flags<T> = { [K in keyof T]: boolean };
const changed: Flags<Settings> = { theme: true, fontSize: false, sidebar: false };
console.log(changed);

type Getters<T> = { [K in keyof T as `get${Capitalize<string & K>}`]: () => T[K] };
const g: Getters<Settings> = { getTheme: () => "dark", getFontSize: () => 16, getSidebar: () => true };
console.log(g.getTheme());

// Conditional type
type IsString<T> = T extends string ? "yes" : "no";
const a: IsString<"hi"> = "yes";
const b: IsString<42> = "no";
console.log(a, b);

// Template literal types
type Event = `on${"Click" | "Hover"}`;          // "onClick" | "onHover"
const e: Event = "onHover";
console.log(e);
```

| Syntax | Meaning |
|---|---|
| `keyof T` | the property names of `T` |
| `T[K]` | the type of property `K` |
| `{ [K in keyof T]: X }` | a mapped type: every key → `X` |
| `A extends B ? X : Y` | a conditional type |
| `` `prefix${T}` `` | a template literal type |
| `typeof value` | the type of a value |
"""),
B("TypeScript sa browser (DOM)", "TypeScript in the browser (DOM)", """
```typescript
// Maaaring null ang querySelector, kaya kailangang i-check
const input = document.querySelector<HTMLInputElement>("#name");
const list = document.getElementById("list") as HTMLUListElement | null;
const form = document.querySelector("form");

form?.addEventListener("submit", (e: SubmitEvent) => {
  e.preventDefault();
  if (!input || !list) return;
  const li = document.createElement("li");
  li.textContent = input.value.trim();          // textContent: ligtas sa XSS
  list.append(li);
  input.value = "";
});

document.addEventListener("keydown", (e: KeyboardEvent) => {
  if (e.key === "Escape" && input) input.value = "";
});
```

```html
<form>
  <input id="name" placeholder="Name">
  <button>Add</button>
</form>
<ul id="list"></ul>
<script type="module" src="dist/app.js"></script>
```

- `querySelector<HTMLInputElement>(...)` — sinasabi kung anong element ito, para may `.value`.
- Ang `?.` at `if (!x) return;` ang paraan ng pag-asikaso sa posibleng `null`.
- Para sa totoong website, ginagamit ang **Vite**: `npm create vite@latest my-site -- --template vanilla-ts`, tapos `npm run dev`. Sila na ang bahala sa pag-compile.
""", """
```typescript
// querySelector may return null, so it has to be checked
const input = document.querySelector<HTMLInputElement>("#name");
const list = document.getElementById("list") as HTMLUListElement | null;
const form = document.querySelector("form");

form?.addEventListener("submit", (e: SubmitEvent) => {
  e.preventDefault();
  if (!input || !list) return;
  const li = document.createElement("li");
  li.textContent = input.value.trim();          // textContent: safe from XSS
  list.append(li);
  input.value = "";
});

document.addEventListener("keydown", (e: KeyboardEvent) => {
  if (e.key === "Escape" && input) input.value = "";
});
```

```html
<form>
  <input id="name" placeholder="Name">
  <button>Add</button>
</form>
<ul id="list"></ul>
<script type="module" src="dist/app.js"></script>
```

- `querySelector<HTMLInputElement>(...)` says which element it is, so it has `.value`.
- `?.` and `if (!x) return;` are how you deal with a possible `null`.
- For a real website, use **Vite**: `npm create vite@latest my-site -- --template vanilla-ts`, then `npm run dev`. It handles the compiling for you.
"""),
B("Practice project: typed grade book", "Practice project: a typed grade book", """
Gumawa ng grade book na type-safe: mga estudyante, subjects, grades, at ulat — kasama ang validation ng data mula sa JSON.

**Mga hakbang**
1. I-define ang mga type: `Student`, `GradeEntry`, at isang `Remark` na literal union.
2. Isulat ang `parseEntries(raw: unknown)` na nagva-validate at nagbabalik lang ng tamang entries.
3. `averageBy()` na generic: grupo ayon sa kahit anong key.
4. `remark()` na gumagamit ng exhaustive na pagpili.
5. I-print ang ulat at ang mga entry na tinanggihan.

```typescript
type Remark = "Excellent" | "Passed" | "Failed";

interface Student { id: number; name: string }
interface GradeEntry { studentId: number; subject: string; score: number }

const students: Student[] = [
  { id: 1, name: "Ana" }, { id: 2, name: "Ben" }, { id: 3, name: "Cy" },
];

const rawJson = `[
  {"studentId": 1, "subject": "Math", "score": 92},
  {"studentId": 1, "subject": "Science", "score": 88},
  {"studentId": 2, "subject": "Math", "score": 71},
  {"studentId": 2, "subject": "Science", "score": "eighty"},
  {"studentId": 3, "subject": "Math", "score": 79},
  {"studentId": 9, "subject": "Math", "score": 100}
]`;

function isEntry(x: unknown): x is GradeEntry {
  if (typeof x !== "object" || x === null) return false;
  const e = x as Record<string, unknown>;
  return typeof e.studentId === "number" && typeof e.subject === "string" &&
         typeof e.score === "number" && e.score >= 0 && e.score <= 100;
}

function parseEntries(raw: unknown): { valid: GradeEntry[]; rejected: number } {
  if (!Array.isArray(raw)) return { valid: [], rejected: 0 };
  const ids = new Set(students.map(s => s.id));
  const valid = raw.filter(isEntry).filter(e => ids.has(e.studentId));
  return { valid, rejected: raw.length - valid.length };
}

function averageBy<T, K extends PropertyKey>(items: T[], key: (x: T) => K, value: (x: T) => number): Map<K, number> {
  const sums = new Map<K, { total: number; n: number }>();
  for (const it of items) {
    const k = key(it);
    const cur = sums.get(k) ?? { total: 0, n: 0 };
    sums.set(k, { total: cur.total + value(it), n: cur.n + 1 });
  }
  return new Map([...sums].map(([k, v]) => [k, v.total / v.n] as [K, number]));
}

function remark(avg: number): Remark {
  if (avg >= 90) return "Excellent";
  if (avg >= 75) return "Passed";
  return "Failed";
}

const { valid, rejected } = parseEntries(JSON.parse(rawJson));
const byStudent = averageBy(valid, e => e.studentId, e => e.score);
const bySubject = averageBy(valid, e => e.subject, e => e.score);

for (const s of students) {
  const avg = byStudent.get(s.id);
  console.log(s.name.padEnd(5), avg === undefined ? "no grades" : `${avg.toFixed(2)}  ${remark(avg)}`);
}
for (const [subject, avg] of bySubject) console.log(`${subject}: ${avg.toFixed(2)}`);
console.log(`Rejected entries: ${rejected}`);
```

**Dagdag na hamon:** basahin ang JSON mula sa file gamit ang `fs` (`npm i -D @types/node`), at palitan ang `isEntry` ng isang **Zod** schema.
""", """
Build a type-safe grade book: students, subjects, grades and a report — including validation of data from JSON.

**Steps**
1. Define the types: `Student`, `GradeEntry`, and a `Remark` literal union.
2. Write `parseEntries(raw: unknown)` that validates and returns only the correct entries.
3. A generic `averageBy()`: group by any key.
4. `remark()` choosing exhaustively.
5. Print the report and the number of rejected entries.

```typescript
type Remark = "Excellent" | "Passed" | "Failed";

interface Student { id: number; name: string }
interface GradeEntry { studentId: number; subject: string; score: number }

const students: Student[] = [
  { id: 1, name: "Ana" }, { id: 2, name: "Ben" }, { id: 3, name: "Cy" },
];

const rawJson = `[
  {"studentId": 1, "subject": "Math", "score": 92},
  {"studentId": 1, "subject": "Science", "score": 88},
  {"studentId": 2, "subject": "Math", "score": 71},
  {"studentId": 2, "subject": "Science", "score": "eighty"},
  {"studentId": 3, "subject": "Math", "score": 79},
  {"studentId": 9, "subject": "Math", "score": 100}
]`;

function isEntry(x: unknown): x is GradeEntry {
  if (typeof x !== "object" || x === null) return false;
  const e = x as Record<string, unknown>;
  return typeof e.studentId === "number" && typeof e.subject === "string" &&
         typeof e.score === "number" && e.score >= 0 && e.score <= 100;
}

function parseEntries(raw: unknown): { valid: GradeEntry[]; rejected: number } {
  if (!Array.isArray(raw)) return { valid: [], rejected: 0 };
  const ids = new Set(students.map(s => s.id));
  const valid = raw.filter(isEntry).filter(e => ids.has(e.studentId));
  return { valid, rejected: raw.length - valid.length };
}

function averageBy<T, K extends PropertyKey>(items: T[], key: (x: T) => K, value: (x: T) => number): Map<K, number> {
  const sums = new Map<K, { total: number; n: number }>();
  for (const it of items) {
    const k = key(it);
    const cur = sums.get(k) ?? { total: 0, n: 0 };
    sums.set(k, { total: cur.total + value(it), n: cur.n + 1 });
  }
  return new Map([...sums].map(([k, v]) => [k, v.total / v.n] as [K, number]));
}

function remark(avg: number): Remark {
  if (avg >= 90) return "Excellent";
  if (avg >= 75) return "Passed";
  return "Failed";
}

const { valid, rejected } = parseEntries(JSON.parse(rawJson));
const byStudent = averageBy(valid, e => e.studentId, e => e.score);
const bySubject = averageBy(valid, e => e.subject, e => e.score);

for (const s of students) {
  const avg = byStudent.get(s.id);
  console.log(s.name.padEnd(5), avg === undefined ? "no grades" : `${avg.toFixed(2)}  ${remark(avg)}`);
}
for (const [subject, avg] of bySubject) console.log(`${subject}: ${avg.toFixed(2)}`);
console.log(`Rejected entries: ${rejected}`);
```

**Extra challenge:** read the JSON from a file with `fs` (`npm i -D @types/node`), and replace `isEntry` with a **Zod** schema.
"""),
B("Susunod na hakbang: project ideas", "Next steps: project ideas", """
| Antas | Project | Gagamitin mo |
|---|---|---|
| Madali | Unit converter (CLI) | functions na may types, union types |
| Madali | To-do list sa browser | DOM types, interfaces, `localStorage` |
| Katamtaman | Expense tracker na may JSON file | Node + `@types/node`, type guards, generics |
| Katamtaman | Quiz app na may scoring | discriminated unions, classes |
| Mahirap | REST API gamit ang **Express** o **Fastify** | typed routes, Zod validation, database |
| Mahirap | Web app gamit ang **React + TypeScript** (Vite) | typed props, hooks, API calls |
| Mahirap | Full-stack na **Next.js** app | server at client code na iisang language |

### Saan susunod
- **React + TypeScript** — `npm create vite@latest app -- --template react-ts`.
- **Zod** — pag-validate ng data na galing sa labas, at awtomatikong type mula sa schema.
- **Vitest** — testing: `npm i -D vitest`, tapos isulat ang `*.test.ts`.
- **ESLint + typescript-eslint** — mas maraming check sa kalidad ng code.
- Basahin ang **TypeScript Handbook** (typescriptlang.org/docs) — puwedeng i-download para offline sa DevDocs.
""", """
| Level | Project | You'll use |
|---|---|---|
| Easy | Unit converter (CLI) | typed functions, union types |
| Easy | A to-do list in the browser | DOM types, interfaces, `localStorage` |
| Medium | An expense tracker with a JSON file | Node + `@types/node`, type guards, generics |
| Medium | A quiz app with scoring | discriminated unions, classes |
| Hard | A REST API with **Express** or **Fastify** | typed routes, Zod validation, a database |
| Hard | A web app with **React + TypeScript** (Vite) | typed props, hooks, API calls |
| Hard | A full-stack **Next.js** app | server and client code in one language |

### Where to go next
- **React + TypeScript** — `npm create vite@latest app -- --template react-ts`.
- **Zod** — validating outside data, with types generated from the schema.
- **Vitest** — testing: `npm i -D vitest`, then write `*.test.ts` files.
- **ESLint + typescript-eslint** — more checks on code quality.
- Read the **TypeScript Handbook** (typescriptlang.org/docs) — you can download it for offline use in DevDocs.
"""),
]),

dict(tab="Cheat Sheet", kind="other", track=False, number=False, lessons=[
B("TypeScript quick reference", "TypeScript quick reference", """
| Gusto mo | TypeScript |
|---|---|
| Variable na may type | `let n: number = 5;` `const s = "hi";` |
| Array / tuple | `number[]` · `[string, number]` |
| Object type | `{ name: string; age?: number }` |
| Interface | `interface User { id: number; name: string }` |
| Type alias | `type Id = string \\| number;` |
| Function | `function add(a: number, b: number): number` |
| Arrow function type | `(x: number) => string` |
| Union / narrowing | `if (typeof x === "string") { ... }` |
| Literal union | `type Size = "S" \\| "M" \\| "L";` |
| Generic | `function first<T>(xs: T[]): T \\| undefined` |
| Class | `class A { constructor(private x: number) {} }` |
| Utility types | `Partial<T>` `Pick<T, K>` `Omit<T, K>` `Record<K, V>` |
| keyof / typeof | `keyof User` · `typeof config` |
| Type guard | `function isUser(x: unknown): x is User` |
| as const | `const xs = ["a", "b"] as const;` |
| Non-null | `el!.value` (iwasan; mas mabuti ang `if (el)`) |
| Async | `async function f(): Promise<User[]>` |

```bash
npm i -D typescript tsx @types/node    # sa project
npx tsc --init                         # tsconfig.json
npx tsc                                # compile
npx tsc --noEmit                       # type-check lang
npx tsx file.ts                        # run agad
```
""", """
| You want | TypeScript |
|---|---|
| A typed variable | `let n: number = 5;` `const s = "hi";` |
| Array / tuple | `number[]` · `[string, number]` |
| Object type | `{ name: string; age?: number }` |
| Interface | `interface User { id: number; name: string }` |
| Type alias | `type Id = string \\| number;` |
| Function | `function add(a: number, b: number): number` |
| Arrow function type | `(x: number) => string` |
| Union / narrowing | `if (typeof x === "string") { ... }` |
| Literal union | `type Size = "S" \\| "M" \\| "L";` |
| Generic | `function first<T>(xs: T[]): T \\| undefined` |
| Class | `class A { constructor(private x: number) {} }` |
| Utility types | `Partial<T>` `Pick<T, K>` `Omit<T, K>` `Record<K, V>` |
| keyof / typeof | `keyof User` · `typeof config` |
| Type guard | `function isUser(x: unknown): x is User` |
| as const | `const xs = ["a", "b"] as const;` |
| Non-null | `el!.value` (avoid; `if (el)` is better) |
| Async | `async function f(): Promise<User[]>` |

```bash
npm i -D typescript tsx @types/node    # in a project
npx tsc --init                         # tsconfig.json
npx tsc                                # compile
npx tsc --noEmit                       # type-check only
npx tsx file.ts                        # run right away
```
""", cheat=True),
]),
]
