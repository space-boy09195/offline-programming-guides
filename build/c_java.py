from common import logic_lesson
FILE, LANG, ICON, TITLE = "java", "java", "☕", "Java"
TIER = "intermediate"
BLURB = "Strongly-typed at OOP-focused. Gamit sa Android, enterprise, at maraming school subjects."

PANES = [
dict(tab="Start Here", kind="other", track=False, number=False, lessons=[
dict(title="Setup: JDK at pag-run", body="""
I-install ang **JDK 17 o 21** (Temurin / Oracle). IDE: **IntelliJ IDEA Community**, NetBeans, o VS Code + Java Extension Pack.
```bash
java --version
javac Main.java     # compile -> Main.class
java Main           # run
java Main.java      # (Java 11+) compile + run ng iisang file
```
```java
public class Main {
    public static void main(String[] args) {
        System.out.println("Hello, World!");
    }
}
```
> **Rule:** ang pangalan ng `public class` ay dapat **kapareho ng filename** (`Main` → `Main.java`). Case-sensitive!
"""),
logic_lesson("Java", """public class Main {
    public static void main(String[] args) {
        int[] numbers = {4, 17, 9, 23, 5};
        int biggest = numbers[0];
        for (int n : numbers) {
            if (n > biggest) {
                biggest = n;
            }
        }
        System.out.println(biggest); // 23
    }
}"""),
]),

dict(tab="Easy", kind="easy", intro="Types, Scanner, conditions, loops, arrays, methods.", lessons=[
dict(title="Variables at data types", body="""
```java
public class Main {
    public static void main(String[] args) {
        int age = 20;
        double gpa = 1.75;
        char grade = 'A';
        boolean enrolled = true;
        String name = "Juan";         // String ay class (capital S)
        long big = 9_000_000_000L;
        final double PI = 3.14159;    // constant
        var city = "Tanauan";         // Java 10+: type inference

        System.out.println("Name: " + name + ", age " + age);
        System.out.printf("GPA: %.2f%n", gpa);
        System.out.println(7 / 2);       // 3   (int division)
        System.out.println(7 / 2.0);     // 3.5
        System.out.println(7 % 2);       // 1
        System.out.println((double) 7 / 2); // casting
    }
}
```
**Primitive types:** `byte short int long float double char boolean`. Lahat ng iba (String, arrays, objects) ay **reference types**.
""", ex=[
dict(t="Seconds converter", q="`int total = 3725;` → `1h 2m 5s`.",
     sol="""```java
int total = 3725;
System.out.printf("%dh %dm %ds%n", total / 3600, total % 3600 / 60, total % 60);
```"""),
]),
dict(title="Input gamit ang Scanner", body="""
```java
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Name: ");
        String name = sc.nextLine();
        System.out.print("Age: ");
        int age = sc.nextInt();
        System.out.print("Price: ");
        double price = sc.nextDouble();
        sc.nextLine();   // kainin ang natirang newline bago ang susunod na nextLine()

        System.out.println(name + " " + age + " " + price);
        sc.close();
    }
}
```
> Ang `nextInt()` ay hindi kinukuha ang Enter. Kaya kapag `nextLine()` ang kasunod, magmumukhang "na-skip" ito — kaya may dagdag na `sc.nextLine()`.
""", ex=[
dict(t="BMI calculator", q="Humingi ng weight (kg) at height (m), i-print ang BMI na 2 decimal places.",
     sol="""```java
Scanner sc = new Scanner(System.in);
double w = sc.nextDouble(), h = sc.nextDouble();
System.out.printf("BMI: %.2f%n", w / (h * h));
```"""),
]),
dict(title="Conditions at switch", body="""
```java
int grade = 82;
if (grade >= 90) {
    System.out.println("Excellent");
} else if (grade >= 75) {
    System.out.println("Passed");
} else {
    System.out.println("Failed");
}

String result = grade >= 75 ? "Passed" : "Failed";

// Modern switch (Java 14+)
String day = "SAT";
String type = switch (day) {
    case "SAT", "SUN" -> "Weekend";
    default -> "Weekday";
};
```
> **Strings ay ikinukumpara gamit ang `.equals()`**, hindi `==`. Ang `==` ay nagche-check kung parehong object, hindi parehong text.
```java
String a = sc.nextLine();
if (a.equals("yes")) { ... }
if (a.equalsIgnoreCase("YES")) { ... }
```
""", ex=[
dict(t="Leap year", q="Leap year checker.",
     sol="""```java
int y = 2024;
boolean leap = (y % 4 == 0 && y % 100 != 0) || y % 400 == 0;
System.out.println(leap ? "Leap year" : "Not leap year");
```"""),
dict(t="Grade equivalent", q="Ipalit ang percentage sa PH college grade: 97–100 → 1.00, 94–96 → 1.25, 91–93 → 1.50, 88–90 → 1.75, 85–87 → 2.00, 75–84 → 3.00 (pinasimple), <75 → 5.00.",
     sol="""```java
int p = 92;
double g;
if (p >= 97) g = 1.00;
else if (p >= 94) g = 1.25;
else if (p >= 91) g = 1.50;
else if (p >= 88) g = 1.75;
else if (p >= 85) g = 2.00;
else if (p >= 75) g = 3.00;
else g = 5.00;
System.out.printf("%.2f%n", g);
```"""),
]),
dict(title="Loops", body="""
```java
for (int i = 0; i < 5; i++) System.out.print(i + " ");

int n = 3;
while (n > 0) System.out.println(n--);

Scanner sc = new Scanner(System.in);
int choice;
do {
    System.out.print("1-Play 0-Quit: ");
    choice = sc.nextInt();
} while (choice != 0);

String word = "hello";
for (char c : word.toCharArray()) System.out.print(c + "-");
```
""", ex=[
dict(t="Factorial at sum", q="Humingi ng N, i-print ang N! (gumamit ng `long`) at ang sum 1..N.",
     sol="""```java
int n = new Scanner(System.in).nextInt();
long fact = 1; int sum = 0;
for (int i = 1; i <= n; i++) { fact *= i; sum += i; }
System.out.println(fact + " " + sum);
```"""),
dict(t="Number guessing", q="Random 1–100 (`new Random().nextInt(100) + 1`), too high/low, bilang ng tries.",
     sol="""```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int secret = new Random().nextInt(100) + 1, tries = 0, g;
        do {
            System.out.print("Hula: ");
            g = sc.nextInt(); tries++;
            if (g > secret) System.out.println("Too high");
            else if (g < secret) System.out.println("Too low");
        } while (g != secret);
        System.out.println("Tama! " + tries + " tries");
    }
}
```"""),
]),
dict(title="Arrays", body="""
```java
int[] nums = {5, 3, 9, 1};
int[] scores = new int[5];          // lahat 0
System.out.println(nums.length);    // property, hindi method
nums[0] = 10;

for (int i = 0; i < nums.length; i++) System.out.println(nums[i]);
for (int x : nums) System.out.println(x);

import java.util.Arrays;
Arrays.sort(nums);
System.out.println(Arrays.toString(nums));   // [1, 3, 9, 10]

int[][] grid = {{1, 2, 3}, {4, 5, 6}};
System.out.println(grid[1][2]);              // 6
```
> Fixed ang size ng array. Kailangan ng lumalaking listahan? `ArrayList` (nasa Collections section). Out of range → `ArrayIndexOutOfBoundsException`.
""", ex=[
dict(t="Reverse at average", q="Basahin ang 5 integers sa array, i-print nang baligtad, at ang average.",
     sol="""```java
Scanner sc = new Scanner(System.in);
int[] a = new int[5]; int sum = 0;
for (int i = 0; i < a.length; i++) { a[i] = sc.nextInt(); sum += a[i]; }
for (int i = a.length - 1; i >= 0; i--) System.out.print(a[i] + " ");
System.out.println("\\nAverage: " + (double) sum / a.length);
```"""),
]),
dict(title="Methods", body="""
```java
public class Main {
    static int add(int a, int b) { return a + b; }
    static double add(double a, double b) { return a + b; }   // overloading

    static boolean isEven(int n) { return n % 2 == 0; }

    static void printLine(int width) {
        System.out.println("-".repeat(width));
    }

    static int sum(int... values) {     // varargs
        int t = 0;
        for (int v : values) t += v;
        return t;
    }

    public static void main(String[] args) {
        printLine(20);
        System.out.println(add(2, 3) + " " + isEven(4) + " " + sum(1, 2, 3));
    }
}
```
Bakit `static`? Dahil tinatawag natin ito mula sa `main` nang walang object. Sa OOP lesson, makikita mo ang non-static methods.
""", ex=[
dict(t="isPrime at reverse", q="Gumawa ng `static boolean isPrime(int n)` at `static String reverse(String s)` (gamit ang loop, hindi StringBuilder.reverse).",
     sol="""```java
static boolean isPrime(int n) {
    if (n < 2) return false;
    for (int i = 2; (long) i * i <= n; i++) if (n % i == 0) return false;
    return true;
}
static String reverse(String s) {
    String r = "";
    for (int i = s.length() - 1; i >= 0; i--) r += s.charAt(i);
    return r;
}
```"""),
]),
]),

dict(tab="Intermediate", kind="intermediate", intro="OOP basics, Strings, ArrayList/HashMap, exceptions, files.", lessons=[
dict(title="Classes at objects", body="""
**Student.java**
```java
public class Student {
    private String name;          // encapsulation: private fields
    private double gpa;
    private static int count = 0; // shared sa lahat ng Student

    public Student(String name, double gpa) {   // constructor
        this.name = name;
        setGpa(gpa);
        count++;
    }

    public String getName() { return name; }
    public double getGpa() { return gpa; }
    public void setGpa(double gpa) {             // validation sa setter
        if (gpa < 1.0 || gpa > 5.0) throw new IllegalArgumentException("Invalid GPA");
        this.gpa = gpa;
    }
    public static int getCount() { return count; }

    @Override
    public String toString() { return name + " (" + gpa + ")"; }
}
```
**Main.java**
```java
Student s = new Student("Ana", 1.5);
System.out.println(s);                   // tinatawag ang toString()
System.out.println(Student.getCount());
```
**Records (Java 16+)** — para sa simpleng data class:
```java
public record Point(int x, int y) {}
Point p = new Point(3, 4);
System.out.println(p.x() + " " + p);   // Point[x=3, y=4]
```
""", ex=[
dict(t="BankAccount", q="Gumawa ng `BankAccount` (owner, private balance) na may `deposit`, `withdraw` (throw kapag kulang), `getBalance`.",
     sol="""```java
public class BankAccount {
    private final String owner;
    private double balance;
    public BankAccount(String owner, double initial) { this.owner = owner; this.balance = initial; }
    public void deposit(double amt) {
        if (amt <= 0) throw new IllegalArgumentException("Must be positive");
        balance += amt;
    }
    public void withdraw(double amt) {
        if (amt > balance) throw new IllegalStateException("Insufficient funds");
        balance -= amt;
    }
    public double getBalance() { return balance; }
    public String getOwner() { return owner; }
}
```"""),
]),
dict(title="Strings at StringBuilder", body="""
```java
String s = "  Hello, World  ";
s.trim(); s.toUpperCase(); s.length();
s.charAt(2); s.indexOf("World"); s.substring(2, 7);
s.contains("Hello"); s.replace("World", "PH");
String[] parts = "a,b,c".split(",");
String joined = String.join("-", parts);
String f = String.format("%-10s|%5.2f", "Ana", 1.5);

// Strings ay immutable. Sa loop na maraming concat, gumamit ng StringBuilder:
StringBuilder sb = new StringBuilder();
for (int i = 0; i < 5; i++) sb.append(i).append(',');
sb.setLength(sb.length() - 1);
System.out.println(sb.reverse());
```
""", ex=[
dict(t="Palindrome at vowels", q="Gumawa ng `isPalindrome(String)` (ignore spaces/case) at `countVowels(String)`.",
     sol="""```java
static boolean isPalindrome(String s) {
    String c = s.replace(" ", "").toLowerCase();
    return new StringBuilder(c).reverse().toString().equals(c);
}
static int countVowels(String s) {
    int n = 0;
    for (char ch : s.toLowerCase().toCharArray()) if ("aeiou".indexOf(ch) >= 0) n++;
    return n;
}
```"""),
]),
dict(title="Collections: ArrayList, HashMap, HashSet", body="""
```java
import java.util.*;

List<String> names = new ArrayList<>();
names.add("Ana"); names.add("Ben"); names.add(0, "Cy");
names.remove("Ben");
names.get(0); names.size(); names.contains("Ana");
Collections.sort(names);
for (String n : names) System.out.println(n);

Map<String, Integer> stock = new HashMap<>();
stock.put("pen", 10);
stock.put("book", stock.getOrDefault("book", 0) + 3);
for (Map.Entry<String, Integer> e : stock.entrySet())
    System.out.println(e.getKey() + ": " + e.getValue());

Set<Integer> unique = new HashSet<>(List.of(1, 2, 2, 3));   // [1, 2, 3]
```
> Collections ay para lang sa **objects**: `ArrayList<Integer>` hindi `ArrayList<int>`. Awtomatikong nagko-convert (autoboxing).

`TreeMap` = sorted keys, `LinkedHashMap` = insertion order, `ArrayDeque` = stack/queue.
""", ex=[
dict(t="Word frequency", q="Bilangin ang words sa isang sentence gamit ang `HashMap`, i-print sorted alphabetically (`TreeMap`).",
     sol="""```java
String text = "the cat and the dog and the bird";
Map<String, Integer> freq = new TreeMap<>();
for (String w : text.split("\\\\s+")) freq.merge(w, 1, Integer::sum);
System.out.println(freq);
```"""),
dict(t="Student list menu", q="Menu: [1] Add student [2] List [3] Search by name [4] Remove [0] Exit — gamit ang `ArrayList<Student>`.",
     sol="""```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        List<Student> list = new ArrayList<>();
        while (true) {
            System.out.print("[1]Add [2]List [3]Search [4]Remove [0]Exit: ");
            String c = sc.nextLine();
            switch (c) {
                case "1" -> {
                    System.out.print("Name: "); String n = sc.nextLine();
                    System.out.print("GPA: "); double g = Double.parseDouble(sc.nextLine());
                    list.add(new Student(n, g));
                }
                case "2" -> list.forEach(System.out::println);
                case "3" -> {
                    String q = sc.nextLine();
                    list.stream().filter(s -> s.getName().equalsIgnoreCase(q)).forEach(System.out::println);
                }
                case "4" -> {
                    String q = sc.nextLine();
                    list.removeIf(s -> s.getName().equalsIgnoreCase(q));
                }
                case "0" -> { return; }
                default -> System.out.println("Invalid");
            }
        }
    }
}
```"""),
]),
dict(title="Exceptions", body="""
```java
try {
    int n = Integer.parseInt("abc");
    int r = 10 / 0;
} catch (NumberFormatException e) {
    System.out.println("Not a number: " + e.getMessage());
} catch (ArithmeticException e) {
    System.out.println("Math error");
} finally {
    System.out.println("Always runs");
}
```
**Checked vs unchecked:** ang checked exceptions (hal. `IOException`) ay *kailangang* i-catch o i-declare gamit ang `throws`. Ang unchecked (`RuntimeException` at mga anak nito) ay hindi.

**Custom exception:**
```java
public class InsufficientFundsException extends Exception {
    public InsufficientFundsException(String msg) { super(msg); }
}
// void withdraw(double amt) throws InsufficientFundsException { ... }
```
""", ex=[
dict(t="Safe integer input", q="Gumawa ng `static int readInt(Scanner sc, String prompt)` na paulit-ulit na humihingi hanggang valid integer.",
     sol="""```java
static int readInt(Scanner sc, String prompt) {
    while (true) {
        System.out.print(prompt);
        try {
            return Integer.parseInt(sc.nextLine().trim());
        } catch (NumberFormatException e) {
            System.out.println("Please enter a whole number.");
        }
    }
}
```"""),
]),
dict(title="File I/O", body="""
```java
import java.nio.file.*;
import java.io.*;
import java.util.List;

public class Main {
    public static void main(String[] args) throws IOException {
        Path p = Path.of("scores.csv");
        Files.writeString(p, "Ana,90\\nBen,85\\n");
        Files.writeString(p, "Cy,88\\n", StandardOpenOption.APPEND);

        List<String> lines = Files.readAllLines(p);
        for (String line : lines) {
            String[] parts = line.split(",");
            System.out.println(parts[0] + " -> " + Integer.parseInt(parts[1]));
        }

        // try-with-resources: awtomatikong nagsasara
        try (BufferedReader br = Files.newBufferedReader(p)) {
            String line;
            while ((line = br.readLine()) != null) System.out.println(line);
        }
    }
}
```
""", ex=[
dict(t="Save/load students", q="Idagdag sa student menu ang save sa `students.csv` sa pag-exit at load sa simula.",
     sol="""```java
static void save(List<Student> list) throws IOException {
    List<String> lines = new ArrayList<>();
    for (Student s : list) lines.add(s.getName() + "," + s.getGpa());
    Files.write(Path.of("students.csv"), lines);
}
static List<Student> load() throws IOException {
    List<Student> list = new ArrayList<>();
    Path p = Path.of("students.csv");
    if (!Files.exists(p)) return list;
    for (String line : Files.readAllLines(p)) {
        String[] x = line.split(",");
        list.add(new Student(x[0], Double.parseDouble(x[1])));
    }
    return list;
}
```"""),
]),
]),

dict(tab="Hard", kind="hard", intro="Inheritance, interfaces, generics, streams/lambdas, algorithms, concurrency.", lessons=[
dict(title="Inheritance, abstract classes at interfaces", body="""
```java
public abstract class Shape {
    public abstract double area();
    public String describe() { return getClass().getSimpleName() + " area=" + String.format("%.2f", area()); }
}

public class Circle extends Shape {
    private final double r;
    public Circle(double r) { this.r = r; }
    @Override public double area() { return Math.PI * r * r; }
}

public class Rect extends Shape {
    protected final double w, h;
    public Rect(double w, double h) { this.w = w; this.h = h; }
    @Override public double area() { return w * h; }
}

public class Square extends Rect {
    public Square(double s) { super(s, s); }
}

public interface Payable {
    double pay();
    default String currency() { return "PHP"; }   // default method
}

// Polymorphism:
List<Shape> shapes = List.of(new Circle(1), new Rect(2, 3), new Square(2));
for (Shape s : shapes) System.out.println(s.describe());
```
| | abstract class | interface |
|---|---|---|
| Ilan ang puwedeng i-extend/implement | isa | marami |
| May fields/state | oo | constants lang |
| Gamit | "is-a" na may shared code | "can-do" na kakayahan |
""", ex=[
dict(t="Payroll", q="Gumawa ng `Employee` (abstract, name) na `implements Payable`, at `FullTime` (salary) at `PartTime` (hours × rate). I-compute ang total payroll ng isang `List<Employee>`.",
     sol="""```java
abstract class Employee implements Payable {
    protected final String name;
    Employee(String name) { this.name = name; }
}
class FullTime extends Employee {
    private final double salary;
    FullTime(String n, double s) { super(n); salary = s; }
    public double pay() { return salary; }
}
class PartTime extends Employee {
    private final double hours, rate;
    PartTime(String n, double h, double r) { super(n); hours = h; rate = r; }
    public double pay() { return hours * rate; }
}
// double total = staff.stream().mapToDouble(Payable::pay).sum();
```"""),
]),
dict(title="Generics", body="""
```java
public class Box<T> {
    private T value;
    public Box(T value) { this.value = value; }
    public T get() { return value; }
}

public class Pair<K, V> {
    private final K key; private final V value;
    public Pair(K k, V v) { key = k; value = v; }
    public K getKey() { return key; }
    public V getValue() { return value; }
}

// Generic method na may bound
public static <T extends Comparable<T>> T max(List<T> list) {
    T best = list.get(0);
    for (T x : list) if (x.compareTo(best) > 0) best = x;
    return best;
}

Box<String> b = new Box<>("hi");
System.out.println(max(List.of(3, 9, 2)));      // 9
```
""", ex=[
dict(t="Generic Stack", q="Gumawa ng `Stack<T>` gamit ang `ArrayList<T>` na may `push`, `pop` (throw kapag empty), `peek`, `isEmpty`.",
     sol="""```java
import java.util.*;
public class Stack<T> {
    private final List<T> data = new ArrayList<>();
    public void push(T x) { data.add(x); }
    public T pop() {
        if (data.isEmpty()) throw new NoSuchElementException("empty");
        return data.remove(data.size() - 1);
    }
    public T peek() { return data.get(data.size() - 1); }
    public boolean isEmpty() { return data.isEmpty(); }
}
```"""),
]),
dict(title="Lambdas, Comparator at Streams", body="""
```java
import java.util.*;
import java.util.stream.*;

record Student(String name, String course, double gpa) {}

List<Student> list = List.of(
    new Student("Ana", "BSIT", 1.5), new Student("Ben", "BSCS", 2.25),
    new Student("Cy", "BSIT", 1.25), new Student("Di", "BSCS", 1.75));

List<Student> sorted = new ArrayList<>(list);
sorted.sort(Comparator.comparingDouble(Student::gpa).thenComparing(Student::name));

List<String> honors = list.stream()
    .filter(s -> s.gpa() <= 1.75)
    .map(Student::name)
    .sorted()
    .collect(Collectors.toList());

double avg = list.stream().mapToDouble(Student::gpa).average().orElse(0);

Map<String, List<Student>> byCourse = list.stream()
    .collect(Collectors.groupingBy(Student::course));

Optional<Student> top = list.stream().min(Comparator.comparingDouble(Student::gpa));
top.ifPresent(s -> System.out.println("Top: " + s.name()));
```
""", ex=[
dict(t="Average per course", q="Gamit ang streams, kunin ang average GPA bawat course: `Map<String, Double>`.",
     hint="`Collectors.groupingBy(Student::course, Collectors.averagingDouble(Student::gpa))`",
     sol="""```java
Map<String, Double> avgByCourse = list.stream()
    .collect(Collectors.groupingBy(Student::course, Collectors.averagingDouble(Student::gpa)));
System.out.println(avgByCourse);
```"""),
]),
dict(title="Algorithms at data structures", body="""
```java
static int binarySearch(int[] a, int target) {
    int lo = 0, hi = a.length - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;     // iwas overflow
        if (a[mid] == target) return mid;
        if (a[mid] < target) lo = mid + 1; else hi = mid - 1;
    }
    return -1;
}

static void quickSort(int[] a, int lo, int hi) {
    if (lo >= hi) return;
    int pivot = a[hi], i = lo;
    for (int j = lo; j < hi; j++) {
        if (a[j] < pivot) { int t = a[i]; a[i] = a[j]; a[j] = t; i++; }
    }
    int t = a[i]; a[i] = a[hi]; a[hi] = t;
    quickSort(a, lo, i - 1);
    quickSort(a, i + 1, hi);
}

// Linked list mula sa scratch
class Node<T> { T val; Node<T> next; Node(T v) { val = v; } }
```
**Gamitin ang tamang collection:** `ArrayDeque` (stack/queue), `PriorityQueue` (min-heap), `TreeMap` (sorted + floor/ceiling), `HashMap` (O(1) lookup).
""", ex=[
dict(t="Balanced brackets", q="`isBalanced(\"{[()]}\")` gamit ang `ArrayDeque<Character>`.",
     sol="""```java
static boolean isBalanced(String s) {
    Deque<Character> st = new ArrayDeque<>();
    for (char c : s.toCharArray()) {
        if ("([{".indexOf(c) >= 0) st.push(c);
        else if (")]}".indexOf(c) >= 0) {
            if (st.isEmpty()) return false;
            char o = st.pop();
            if ((c == ')' && o != '(') || (c == ']' && o != '[') || (c == '}' && o != '{')) return false;
        }
    }
    return st.isEmpty();
}
```"""),
dict(t="First non-repeating char", q="Ibalik ang unang character na isang beses lang lumabas (`\"swiss\"` → `w`). O(n).",
     sol="""```java
static Character firstUnique(String s) {
    Map<Character, Integer> freq = new LinkedHashMap<>();
    for (char c : s.toCharArray()) freq.merge(c, 1, Integer::sum);
    for (var e : freq.entrySet()) if (e.getValue() == 1) return e.getKey();
    return null;
}
```"""),
]),
dict(title="Concurrency basics", body="""
```java
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicInteger;

public class Main {
    public static void main(String[] args) throws Exception {
        // Thread
        Thread t = new Thread(() -> System.out.println("Hello from thread"));
        t.start();
        t.join();                                   // hintayin matapos

        // Thread pool + Future
        ExecutorService pool = Executors.newFixedThreadPool(4);
        Future<Integer> f = pool.submit(() -> {
            Thread.sleep(500);
            return 42;
        });
        System.out.println(f.get());                // naghihintay ng result

        // Race condition fix
        AtomicInteger counter = new AtomicInteger();
        for (int i = 0; i < 1000; i++) pool.submit(counter::incrementAndGet);
        pool.shutdown();
        pool.awaitTermination(5, TimeUnit.SECONDS);
        System.out.println(counter.get());          // 1000
    }
}
```
> **Race condition:** kapag dalawang thread ay sabay na binabago ang parehong data. Solusyon: `synchronized`, `Atomic*` classes, o `ConcurrentHashMap`.
"""),
dict(title="Susunod na hakbang: project ideas", body="""
1. **Student Information System** — classes + `ArrayList` + CSV save/load + search/sort gamit ang streams.
2. **Inventory/POS** — Product, Cart, Receipt, custom exceptions (OutOfStock), sales report.
3. **Library system** — abstract `Item` (Book, Magazine), interfaces (`Borrowable`), due dates gamit ang `java.time.LocalDate`.
4. **Bank simulator** — accounts, transactions, threads para sa sabay na transfers (synchronized).
5. **Swing/JavaFX GUI** — gawing GUI ang kahit isa sa taas.

Approach: idisenyo muna ang **classes** (UML sa papel: fields, methods, relationships) bago mag-code.
"""),
]),

dict(tab="Cheat Sheet", kind="other", track=False, number=False, lessons=[
dict(title="Java quick reference", cheat=True, body="""
| Syntax | Ibig sabihin |
|---|---|
| `public static void main(String[] args)` | entry point |
| `int double char boolean long` | primitives |
| `System.out.println / printf("%d %.2f %s%n")` | output |
| `new Scanner(System.in).nextInt() nextLine()` | input |
| `Integer.parseInt(s) Double.parseDouble(s)` | string → number |
| `s.equals(t)` (hindi `==`) | string compare |
| `int[] a = new int[n]; a.length` | array |
| `Arrays.sort(a) Arrays.toString(a)` | array helpers |
| `List<T> l = new ArrayList<>(); l.add get size remove` | list |
| `Map<K,V> m = new HashMap<>(); put get getOrDefault merge` | map |
| `for (T x : coll)` | enhanced for |
| `class A extends B implements I` | inheritance |
| `@Override` | override marker |
| `private / protected / public` | access |
| `record P(int x, int y) {}` | data class |
| `x -> x * 2` / `Type::method` | lambda / method ref |
| `list.stream().filter().map().collect(Collectors.toList())` | streams |
| `try { } catch (E e) { } finally { }` | exceptions |
| `try (var r = ...) { }` | try-with-resources |
| `Files.readAllLines(Path.of(f))` | read file |
| `javac Main.java && java Main` | compile/run |
"""),
]),
]
