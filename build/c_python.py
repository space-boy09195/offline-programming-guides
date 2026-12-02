from common import logic_lesson
FILE, LANG, ICON, TITLE = "python", "python", "🐍", "Python"
TIER = "easy"
BLURB = "Pinaka-beginner-friendly. Magandang unang language para matutunan ang logic."

PANES = [
dict(tab="Start Here", kind="other", track=False, number=False, lessons=[
dict(title="Setup: paano mag-install at mag-run", body="""
**Install (Windows):** i-download ang installer sa python.org (gawin habang may internet), tapos **i-check ang "Add Python to PATH"** bago i-click ang Install.
**Linux:** kadalasan naka-install na. I-check: `python3 --version`.

**Editor:** VS Code + Python extension, o kahit IDLE (kasama na sa Python).

**Pag-run ng file:**
```bash
python3 hello.py      # Linux/Mac
python hello.py       # Windows
```
**Interactive mode (REPL)** — magandang pang-experiment:
```bash
python3
>>> 2 + 3
5
>>> exit()
```
> Tip: Gumawa ng isang folder na `practice/` at doon i-save ang mga sinusubukan mo, isang file kada topic (`01_variables.py`, `02_input.py`, atbp.).
"""),
logic_lesson("Python", """numbers = [4, 17, 9, 23, 5]
biggest = numbers[0]
for n in numbers:
    if n > biggest:
        biggest = n
print(biggest)  # 23"""),
]),

dict(tab="Easy", kind="easy", intro="Basics: variables, input/output, conditions, loops, lists, functions.", lessons=[
dict(title="Print, variables at data types", body="""
Ang **variable** ay pangalan na tumuturo sa isang value. Hindi mo kailangang sabihin ang type — si Python na ang bahala.
```python
name = "Juan"        # str  (text)
age = 20             # int  (whole number)
gpa = 1.75           # float (may decimal)
is_enrolled = True   # bool (True/False)

print("Hello,", name)
print(f"{name} is {age} years old")   # f-string: pinakamadaling paraan mag-format
print(type(gpa))                       # <class 'float'>
```
**Operators:** `+ - * /` (division laging float), `//` (floor division), `%` (remainder/modulo), `**` (power).
```python
print(7 / 2)   # 3.5
print(7 // 2)  # 3
print(7 % 2)   # 1  -> gamit para malaman kung odd/even
print(2 ** 10) # 1024
```
> Naming rule: gumamit ng `snake_case`, malinaw na pangalan (`total_price`, hindi `tp`).
""", ex=[
dict(t="Personal card", q="Gumawa ng variables para sa pangalan, edad, at course mo, tapos i-print sa isang linya gamit ang f-string.",
     sol="""```python
name = "Juan"
age = 20
course = "BSIT"
print(f"Ako si {name}, {age} taong gulang, {course}.")
```"""),
dict(t="Seconds converter", q="Given `total = 3725` seconds, i-print kung ilang hours, minutes, at seconds iyon. Expected: `1h 2m 5s`.",
     hint="Gamitin ang `//` at `%`. Ilang seconds ang 1 hour? Ano ang matitira pagkatapos kunin ang hours?",
     sol="""```python
total = 3725
h = total // 3600
m = (total % 3600) // 60
s = total % 60
print(f"{h}h {m}m {s}s")
```"""),
]),
dict(title="Input at type conversion", body="""
Ang `input()` ay **laging nagbabalik ng string**. Kailangan mong i-convert kung number ang kailangan.
```python
name = input("Pangalan: ")
age = int(input("Edad: "))          # str -> int
price = float(input("Presyo: "))    # str -> float
print(f"Next year, {age + 1} ka na, {name}.")
```
Common error: `"5" + 3` → **TypeError**. Kaya `int("5") + 3`.
Conversions: `int()`, `float()`, `str()`, `bool()`.
""", ex=[
dict(t="Area ng rectangle", q="Humingi ng length at width (puwedeng may decimal), i-print ang area at perimeter.",
     sol="""```python
l = float(input("Length: "))
w = float(input("Width: "))
print("Area:", l * w)
print("Perimeter:", 2 * (l + w))
```"""),
]),
dict(title="Conditions: if / elif / else", body="""
```python
grade = int(input("Grade: "))
if grade >= 90:
    print("Excellent")
elif grade >= 75:
    print("Passed")
else:
    print("Failed")
```
- Ang **indentation (4 spaces)** ang nagsasabi kung ano ang nasa loob ng `if`. Mahalaga ito sa Python!
- Comparison: `== != < > <= >=`
- Logical: `and`, `or`, `not`
```python
age = 19
has_id = True
if age >= 18 and has_id:
    print("Pwede pumasok")
```
""", ex=[
dict(t="Odd or even", q="Humingi ng number, i-print kung `Even` o `Odd`.", hint="Ano ang `n % 2` kapag even?",
     sol="""```python
n = int(input("Number: "))
print("Even" if n % 2 == 0 else "Odd")   # ternary / one-line if
```"""),
dict(t="Leap year", q="Ang year ay leap year kung divisible by 4, **pero hindi** by 100, **maliban** kung divisible by 400. (2000 = leap, 1900 = hindi, 2024 = leap)",
     hint="Isulat muna ang condition sa salita, tapos isalin sa `and`/`or`.",
     sol="""```python
y = int(input("Year: "))
if (y % 4 == 0 and y % 100 != 0) or y % 400 == 0:
    print("Leap year")
else:
    print("Not leap year")
```"""),
]),
dict(title="Loops: for at while", body="""
**for** — kapag alam mo kung ilang beses o may listahang iikutin.
```python
for i in range(5):        # 0,1,2,3,4
    print(i)
for i in range(1, 11, 2): # start, stop (hindi kasama), step -> 1,3,5,7,9
    print(i)
for ch in "hello":
    print(ch)
```
**while** — kapag uulit *habang* totoo ang condition (hindi mo alam kung ilan).
```python
pin = ""
while pin != "1234":
    pin = input("PIN: ")
print("Welcome!")
```
`break` — lumabas agad sa loop. `continue` — laktawan ang natitira at pumunta sa susunod na ikot.

> Ingat sa **infinite loop**: siguraduhing nagbabago ang variable sa condition. Pindutin ang `Ctrl+C` para itigil.
""", ex=[
dict(t="Sum 1 to N", q="Humingi ng N, i-print ang 1 + 2 + ... + N gamit ang loop.", hint="Accumulator pattern: `total = 0` bago ang loop.",
     sol="""```python
n = int(input("N: "))
total = 0
for i in range(1, n + 1):
    total += i
print(total)
```"""),
dict(t="Multiplication table", q="I-print ang 1–10 multiplication table ng isang number (hal. `7 x 3 = 21`).",
     sol="""```python
n = int(input("Number: "))
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")
```"""),
dict(t="Number guessing", q="Ang secret number ay 7. Paulit-ulit na humingi ng hula hanggang tama. Sabihin kung `Too high` o `Too low`. Sa dulo, i-print kung ilang tries.",
     sol="""```python
secret = 7
tries = 0
while True:
    guess = int(input("Hula: "))
    tries += 1
    if guess > secret:
        print("Too high")
    elif guess < secret:
        print("Too low")
    else:
        print(f"Tama! {tries} tries")
        break
```"""),
]),
dict(title="Lists", body="""
Ang **list** ay ordered collection na puwedeng baguhin.
```python
fruits = ["apple", "banana", "mango"]
print(fruits[0])     # apple  (index nagsisimula sa 0)
print(fruits[-1])    # mango  (negative = mula sa dulo)
fruits.append("kiwi")
fruits.remove("banana")
print(len(fruits))   # 3
print(fruits[0:2])   # slicing: ['apple', 'mango']

for f in fruits:
    print(f.upper())

nums = [5, 3, 9, 1]
print(sum(nums), max(nums), min(nums), sorted(nums))
if 9 in nums:
    print("May 9")
```
Kailangan ang index habang umiikot? Gamitin ang `enumerate`:
```python
for i, f in enumerate(fruits):
    print(i, f)
```
""", ex=[
dict(t="Average ng grades", q="Mag-input ng 5 grades sa loop, i-store sa list, tapos i-print ang average, highest, at lowest.",
     sol="""```python
grades = []
for i in range(5):
    grades.append(float(input(f"Grade {i+1}: ")))
print("Average:", sum(grades) / len(grades))
print("Highest:", max(grades), "Lowest:", min(grades))
```"""),
dict(t="Bilangin ang even", q="Given `nums = [3, 8, 12, 5, 6, 7]`, bilangin kung ilan ang even **nang hindi gumagamit ng built-in na count**.",
     sol="""```python
nums = [3, 8, 12, 5, 6, 7]
count = 0
for n in nums:
    if n % 2 == 0:
        count += 1
print(count)  # 3
```"""),
]),
dict(title="Functions", body="""
Ang **function** ay pinangalanang grupo ng steps na puwedeng gamitin nang paulit-ulit.
```python
def greet(name):
    print(f"Hi, {name}!")

def area(length, width=1):     # default parameter
    return length * width      # return = ibabalik ang value

greet("Ana")
a = area(5, 3)
print(a)          # 15
print(area(4))    # 4
```
- **Parameter** — variable sa definition (`name`). **Argument** — ang aktwal na value na ipinasa (`"Ana"`).
- `print` ≠ `return`. Ang `print` ay nagpapakita lang; ang `return` ay nagbibigay ng value na magagamit mo ulit.
- Variables sa loob ng function ay **local** — hindi makikita sa labas.

> Rule of thumb: kung kinopya mo ang parehong code nang 2+ beses, gawing function.
""", ex=[
dict(t="is_prime", q="Gumawa ng `is_prime(n)` na nagre-return ng `True`/`False`. I-print lahat ng prime mula 1 hanggang 50.",
     hint="Ang prime ay > 1 at walang divisor mula 2 hanggang √n. Kapag may nakitang divisor, `return False` agad.",
     sol="""```python
def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

print([x for x in range(1, 51) if is_prime(x)])
```"""),
dict(t="Celsius ↔ Fahrenheit", q="Gumawa ng `c_to_f(c)` at `f_to_c(f)`. F = C × 9/5 + 32.",
     sol="""```python
def c_to_f(c):
    return c * 9 / 5 + 32
def f_to_c(f):
    return (f - 32) * 5 / 9
print(c_to_f(100), f_to_c(98.6))
```"""),
]),
]),

dict(tab="Intermediate", kind="intermediate", intro="Data structures, strings, files, errors, at mas malinis na Python.", lessons=[
dict(title="Strings nang mas malalim", body="""
```python
s = "  Hello, World  "
s.strip()            # 'Hello, World'
s.lower(), s.upper()
s.replace("World", "PH")
"a,b,c".split(",")   # ['a', 'b', 'c']
"-".join(["a", "b"]) # 'a-b'
"hello"[::-1]        # 'olleh'  (reverse)
"py" in "python"     # True
"abc".isalpha(), "123".isdigit()
f"{3.14159:.2f}"     # '3.14'
f"{42:>5}"           # '   42' (right-align, width 5)
```
Strings ay **immutable** — hindi mo mababago ang isang character; gagawa ka ng bago.
""", ex=[
dict(t="Palindrome", q="Gumawa ng `is_palindrome(s)` na hindi pinapansin ang spaces at capitalization. `\"Race car\"` → True.",
     sol="""```python
def is_palindrome(s):
    clean = s.replace(" ", "").lower()
    return clean == clean[::-1]
print(is_palindrome("Race car"))
```"""),
dict(t="Vowel counter", q="Bilangin ang vowels sa isang sentence.",
     sol="""```python
text = input("Text: ").lower()
print(sum(1 for ch in text if ch in "aeiou"))
```"""),
]),
dict(title="Dictionaries, tuples at sets", body="""
**Dictionary** — key → value. Pinakamabilis na paraan maghanap gamit ang pangalan/ID.
```python
student = {"name": "Ana", "age": 20, "course": "BSIT"}
print(student["name"])
student["age"] = 21                  # update
student["email"] = "ana@mail.com"    # add
print(student.get("phone", "N/A"))   # safe get, may default
for key, value in student.items():
    print(key, "=", value)
```
**Tuple** — parang list pero hindi nababago: `point = (3, 4)`; `x, y = point` (unpacking).

**Set** — walang duplicate, walang order:
```python
s = set([1, 2, 2, 3])     # {1, 2, 3}
a, b = {1, 2, 3}, {2, 3, 4}
a & b   # {2, 3} intersection
a | b   # {1, 2, 3, 4} union
a - b   # {1}
```
| Kailangan mo... | Gamitin |
|---|---|
| Ordered, nababago | list |
| Hindi nagbabago, pang-return ng maraming value | tuple |
| Hanapin gamit ang key | dict |
| Walang duplicate / mabilis na `in` check | set |
""", ex=[
dict(t="Word frequency", q="Given ang isang sentence, bilangin kung ilang beses lumabas ang bawat word (dict). I-print mula pinakamarami.",
     hint="Frequency map pattern: `counts[w] = counts.get(w, 0) + 1`. Para mag-sort: `sorted(counts.items(), key=lambda kv: kv[1], reverse=True)`.",
     sol="""```python
text = "the cat and the dog and the bird"
counts = {}
for w in text.split():
    counts[w] = counts.get(w, 0) + 1
for word, c in sorted(counts.items(), key=lambda kv: kv[1], reverse=True):
    print(word, c)
```"""),
dict(t="Phonebook", q="Gumawa ng simpleng menu: [1] Add contact [2] Search [3] List all [4] Exit, gamit ang dict.",
     sol="""```python
book = {}
while True:
    choice = input("[1]Add [2]Search [3]List [4]Exit: ")
    if choice == "1":
        name = input("Name: ")
        book[name] = input("Number: ")
    elif choice == "2":
        print(book.get(input("Name: "), "Not found"))
    elif choice == "3":
        for n, num in book.items():
            print(f"{n}: {num}")
    elif choice == "4":
        break
```"""),
]),
dict(title="List comprehension, lambda at built-ins", body="""
```python
squares = [x * x for x in range(10)]
evens   = [x for x in range(20) if x % 2 == 0]
names   = ["ana", "ben"]
caps    = [n.title() for n in names]
lookup  = {n: len(n) for n in names}       # dict comprehension

people = [("Ana", 22), ("Ben", 19), ("Cy", 25)]
people.sort(key=lambda p: p[1])            # sort by age
print(list(map(str.upper, names)))
print(list(filter(lambda x: x > 2, [1, 2, 3, 4])))
print(list(zip(["a", "b"], [1, 2])))       # [('a', 1), ('b', 2)]
print(any(x > 3 for x in [1, 5]), all(x > 0 for x in [1, 5]))
```
> Huwag gawing sobrang haba ang comprehension. Kung mahirap basahin, gumamit ng normal na loop.
""", ex=[
dict(t="Filter at transform", q="Mula sa mga number na 1 hanggang 30, gumawa ng list ng squares ng mga number na divisible by 3, gamit ang **isang** comprehension.",
     sol="""```python
print([x * x for x in range(1, 31) if x % 3 == 0])
```"""),
]),
dict(title="Error handling (try/except)", body="""
```python
try:
    n = int(input("Number: "))
    print(100 / n)
except ValueError:
    print("Hindi number iyan.")
except ZeroDivisionError:
    print("Bawal ang zero.")
else:
    print("Walang error!")
finally:
    print("Laging tatakbo ito.")
```
Sariling error: `raise ValueError("Negative age")`.

Pattern para sa **validated input**:
```python
def ask_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Number lang, please.")
```
""", ex=[
dict(t="Safe calculator", q="Gumawa ng calculator (+ - * /) na hindi nag-crash kahit mali ang input o division by zero.",
     sol="""```python
try:
    a = float(input("a: "))
    op = input("op (+ - * /): ")
    b = float(input("b: "))
    ops = {"+": a + b, "-": a - b, "*": a * b}
    if op == "/":
        print(a / b)
    elif op in ops:
        print(ops[op])
    else:
        print("Unknown operator")
except ValueError:
    print("Invalid number")
except ZeroDivisionError:
    print("Cannot divide by zero")
```"""),
]),
dict(title="Files at modules", body="""
```python
# Write (overwrite) at append
with open("notes.txt", "w") as f:
    f.write("Line 1\\n")
with open("notes.txt", "a") as f:
    f.write("Line 2\\n")

# Read
with open("notes.txt") as f:
    for line in f:
        print(line.strip())
```
Ang `with` ay awtomatikong nagsasara ng file.

**CSV at JSON:**
```python
import csv, json
with open("grades.csv", newline="") as f:
    for row in csv.DictReader(f):      # bawat row ay dict
        print(row["name"], row["grade"])

data = {"name": "Ana", "skills": ["python", "sql"]}
with open("data.json", "w") as f:
    json.dump(data, f, indent=2)
with open("data.json") as f:
    print(json.load(f)["skills"])
```
**Modules:** `import math`, `import random`, `from datetime import date`. Ang sarili mong file na `utils.py` ay puwedeng `import utils`.
""", ex=[
dict(t="To-do app na naka-save", q="Gumawa ng to-do list (add, list, remove) na naka-save sa `todo.json` para hindi mawala pag sinara ang program.",
     hint="Sa simula, i-load ang file kung meron (`try/except FileNotFoundError`). Pagkatapos ng bawat pagbabago, i-save.",
     sol="""```python
import json
FILE = "todo.json"
try:
    with open(FILE) as f:
        todos = json.load(f)
except FileNotFoundError:
    todos = []

def save():
    with open(FILE, "w") as f:
        json.dump(todos, f, indent=2)

while True:
    c = input("[a]dd [l]ist [r]emove [q]uit: ")
    if c == "a":
        todos.append(input("Task: ")); save()
    elif c == "l":
        for i, t in enumerate(todos, 1):
            print(i, t)
    elif c == "r":
        i = int(input("Number: ")) - 1
        if 0 <= i < len(todos):
            todos.pop(i); save()
    elif c == "q":
        break
```"""),
]),
]),

dict(tab="Hard", kind="hard", intro="OOP, recursion, algorithms, at mas advanced na Python features.", lessons=[
dict(title="Object-Oriented Programming (OOP)", body="""
Ang **class** ay blueprint; ang **object** ay ginawa mula rito.
```python
class BankAccount:
    bank_name = "PyBank"                 # class attribute (shared)

    def __init__(self, owner, balance=0):  # constructor
        self.owner = owner
        self._balance = balance            # _ = "private" by convention

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self._balance += amount

    def withdraw(self, amount):
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount

    @property
    def balance(self):                    # read-only access
        return self._balance

    def __str__(self):
        return f"{self.owner}: ₱{self._balance:,.2f}"

acct = BankAccount("Ana", 1000)
acct.deposit(500)
print(acct)            # Ana: ₱1,500.00
```
**Inheritance at polymorphism:**
```python
class Shape:
    def area(self):
        raise NotImplementedError

class Circle(Shape):
    def __init__(self, r): self.r = r
    def area(self): return 3.14159 * self.r ** 2

class Rect(Shape):
    def __init__(self, w, h): self.w, self.h = w, h
    def area(self): return self.w * self.h

for s in [Circle(2), Rect(3, 4)]:
    print(type(s).__name__, s.area())   # parehong method, ibang behavior
```
**4 pillars:** Encapsulation (itago ang data), Inheritance (magmana), Polymorphism (parehong interface, ibang behavior), Abstraction (ipakita lang ang kailangan).
""", ex=[
dict(t="Library system", q="Gumawa ng `Book` (title, author, is_borrowed) at `Library` (list ng books) na may `add_book`, `borrow(title)`, `return_book(title)`, at `available()`.",
     sol="""```python
class Book:
    def __init__(self, title, author):
        self.title, self.author, self.is_borrowed = title, author, False

class Library:
    def __init__(self):
        self.books = []
    def add_book(self, book):
        self.books.append(book)
    def _find(self, title):
        for b in self.books:
            if b.title.lower() == title.lower():
                return b
        return None
    def borrow(self, title):
        b = self._find(title)
        if b and not b.is_borrowed:
            b.is_borrowed = True
            return True
        return False
    def return_book(self, title):
        b = self._find(title)
        if b: b.is_borrowed = False
    def available(self):
        return [b.title for b in self.books if not b.is_borrowed]

lib = Library()
lib.add_book(Book("Noli", "Rizal")); lib.add_book(Book("Fili", "Rizal"))
lib.borrow("noli")
print(lib.available())  # ['Fili']
```"""),
]),
dict(title="Recursion", body="""
Ang **recursive function** ay tumatawag sa sarili. Kailangan ng dalawa:
1. **Base case** — kailan titigil.
2. **Recursive case** — paliitin ang problem at tawagin ulit.
```python
def factorial(n):
    if n <= 1:            # base case
        return 1
    return n * factorial(n - 1)

def fib(n, memo={}):      # memoization: i-save ang nakalkula na
    if n < 2:
        return n
    if n not in memo:
        memo[n] = fib(n - 1) + fib(n - 2)
    return memo[n]

def sum_nested(items):    # recursion para sa nested data
    total = 0
    for x in items:
        total += sum_nested(x) if isinstance(x, list) else x
    return total

print(factorial(5), fib(50), sum_nested([1, [2, [3, 4]], 5]))
```
> Paano mag-isip: *"Kung alam ko na ang sagot para sa mas maliit na version, paano ko makukuha ang sagot para sa buong problem?"*
""", ex=[
dict(t="Power at reverse", q="Gumawa ng recursive `power(b, e)` at recursive `reverse(s)` (string).",
     sol="""```python
def power(b, e):
    return 1 if e == 0 else b * power(b, e - 1)
def reverse(s):
    return s if len(s) <= 1 else reverse(s[1:]) + s[0]
print(power(2, 10), reverse("python"))
```"""),
dict(t="Permutations", q="I-print lahat ng permutations ng `\"abc\"` nang walang `itertools`.",
     hint="Para sa bawat character: kunin ito bilang una, tapos i-permute ang natitira.",
     sol="""```python
def perms(s):
    if len(s) <= 1:
        return [s]
    out = []
    for i, ch in enumerate(s):
        for p in perms(s[:i] + s[i+1:]):
            out.append(ch + p)
    return out
print(perms("abc"))
```"""),
]),
dict(title="Algorithms: searching, sorting, Big-O", body="""
**Big-O** — gaano bumabagal ang algorithm habang lumalaki ang input (n).

| Big-O | Pangalan | Halimbawa |
|---|---|---|
| O(1) | constant | `d[key]`, `lst[i]` |
| O(log n) | logarithmic | binary search |
| O(n) | linear | isang loop |
| O(n log n) | linearithmic | `sorted()`, merge sort |
| O(n²) | quadratic | nested loops, bubble sort |

```python
def binary_search(arr, target):      # arr ay dapat sorted
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

def merge_sort(a):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left, right = merge_sort(a[:mid]), merge_sort(a[mid:])
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    return out + left[i:] + right[j:]

print(binary_search([1, 3, 5, 7, 9], 7), merge_sort([5, 2, 9, 1, 3]))
```
**Optimization trick:** palitan ang nested loop ng `set`/`dict` lookup.
```python
# May dalawang number ba na ang sum ay target?
# Nested loop = O(n^2). Gamit ang dict = O(n):
def two_sum(nums, target):
    seen = {}
    for i, n in enumerate(nums):        # O(n)
        if target - n in seen:
            return seen[target - n], i
        seen[n] = i

print(two_sum([2, 7, 11, 15], 9))   # (0, 1)
```
""", ex=[
dict(t="Bubble sort", q="I-implement ang bubble sort mula sa scratch, at gawing optimized: tumigil kapag walang na-swap sa isang pass.",
     sol="""```python
def bubble_sort(a):
    a = a[:]
    for end in range(len(a) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                swapped = True
        if not swapped:
            break
    return a
print(bubble_sort([5, 1, 4, 2, 8]))
```"""),
dict(t="Anagram groups", q="Given `[\"eat\",\"tea\",\"tan\",\"ate\",\"nat\",\"bat\"]`, i-group ang mga anagram. Target: O(n·k log k).",
     hint="Ano ang pareho sa lahat ng anagram? Ang `sorted` letters nila — gamitin iyon bilang dict key.",
     sol="""```python
from collections import defaultdict
def group_anagrams(words):
    groups = defaultdict(list)
    for w in words:
        groups["".join(sorted(w))].append(w)
    return list(groups.values())
print(group_anagrams(["eat","tea","tan","ate","nat","bat"]))
```"""),
]),
dict(title="Advanced features: generators, decorators, dataclasses, typing", body="""
**Generator** — gumagawa ng values isa-isa (tipid sa memory).
```python
def countdown(n):
    while n > 0:
        yield n
        n -= 1
for x in countdown(3):
    print(x)
```
**Decorator** — function na bumabalot sa ibang function.
```python
import time
def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        print(f"{func.__name__} took {time.time() - start:.4f}s")
        return result
    return wrapper

@timer
def slow_sum(n):
    return sum(range(n))
slow_sum(10_000_000)
```
**Dataclass + type hints:**
```python
from dataclasses import dataclass, field

@dataclass
class Item:
    name: str
    price: float
    tags: list[str] = field(default_factory=list)

def total(items: list[Item]) -> float:
    return sum(i.price for i in items)

print(total([Item("pen", 12.5), Item("book", 150)]))
```
**Useful standard library:** `collections` (Counter, defaultdict, deque), `itertools`, `pathlib`, `datetime`, `re` (regex), `sqlite3` (built-in database!).
""", ex=[
dict(t="Mini project: Inventory with SQLite", q="Gumawa ng inventory program gamit ang `sqlite3`: table `items(id, name, qty, price)`, may add, list, update qty, at total value.",
     sol="""```python
import sqlite3
db = sqlite3.connect("inventory.db")
db.execute("CREATE TABLE IF NOT EXISTS items(id INTEGER PRIMARY KEY, name TEXT, qty INTEGER, price REAL)")

def add(name, qty, price):
    db.execute("INSERT INTO items(name, qty, price) VALUES (?, ?, ?)", (name, qty, price))
    db.commit()

def list_items():
    for row in db.execute("SELECT id, name, qty, price FROM items"):
        print(row)

def update_qty(item_id, qty):
    db.execute("UPDATE items SET qty = ? WHERE id = ?", (qty, item_id))
    db.commit()

def total_value():
    return db.execute("SELECT COALESCE(SUM(qty * price), 0) FROM items").fetchone()[0]

add("Ballpen", 50, 12.0)
add("Notebook", 20, 45.0)
list_items()
print("Total:", total_value())
```
Pansinin ang `?` placeholders — **laging gamitin ito** para iwas SQL injection."""),
]),
dict(title="Susunod na hakbang: project ideas", body="""
Gawin ang mga ito **mag-isa**. Ito ang tunay na test kung natuto ka na.
1. **Student Grade Manager** — CRUD ng students, compute GWA, save sa JSON/SQLite, export sa CSV.
2. **Text adventure game** — rooms bilang dict, inventory, save/load.
3. **Expense tracker** — categories, monthly summary, gamit ang `datetime`.
4. **File organizer** — i-sort ang files sa folder ayon sa extension gamit ang `pathlib` at `shutil`.
5. **Tic-tac-toe na may simpleng AI** — subukan ang minimax algorithm (recursion!).

**Paano simulan ang project:** isulat muna ang features bilang listahan → idisenyo ang data (anong classes/dicts?) → gawin ang pinakamaliit na gumaganang version → dagdagan nang paunti-unti.
"""),
]),

dict(tab="Cheat Sheet", kind="other", track=False, number=False, lessons=[
dict(title="Python quick reference", cheat=True, body="""
| Syntax | Ibig sabihin |
|---|---|
| `x = 5` | variable |
| `int() float() str() bool()` | type conversion |
| `input("? ")` | input (laging str) |
| `print(a, b, sep=", ", end="")` | print na may options |
| `f"{x:.2f}"` | format 2 decimals |
| `if / elif / else` | condition |
| `for i in range(a, b, step)` | count loop |
| `while cond:` | condition loop |
| `break / continue / pass` | loop control / placeholder |
| `lst.append(x) .pop() .insert(i,x) .remove(x) .sort()` | list methods |
| `lst[a:b] lst[::-1]` | slicing / reverse |
| `d.get(k, default) d.items() d.keys() d.values()` | dict |
| `s.split() s.strip() s.join() s.replace()` | string |
| `len() sum() max() min() sorted() enumerate() zip()` | built-ins |
| `[x for x in it if cond]` | list comprehension |
| `lambda x: x * 2` | anonymous function |
| `def f(a, b=1, *args, **kwargs):` | function |
| `try / except E / else / finally` | error handling |
| `with open(p, "r/w/a") as f:` | files |
| `class C: def __init__(self):` | class |
| `class B(A): super().__init__()` | inheritance |
| `import m` / `from m import x` | modules |
| `yield` | generator |
| `@decorator` | decorator |
"""),
]),
]
