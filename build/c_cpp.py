from common import logic_lesson
FILE, LANG, ICON, TITLE = "cpp", "cpp", "⚙️", "C++"
TIER = "hard"
BLURB = "C na may OOP, STL at modern features. Gamit sa games, competitive programming, systems."

PANES = [
dict(tab="Start Here", kind="other", track=False, number=False, lessons=[
dict(title="Setup: compiler at pag-run", body="""
**Windows:** MSYS2/MinGW-w64 (`g++`), Code::Blocks, o Visual Studio Community. **Linux:** `sudo apt install build-essential`.
```bash
g++ --version
g++ -std=c++17 -Wall -Wextra -g main.cpp -o main
./main
```
```cpp
#include <iostream>

int main() {
    std::cout << "Hello, World!\\n";
    return 0;
}
```
> Gagamit tayo ng **C++17**. Sa maliliit na program, puwede ang `using namespace std;` para maikli; sa malalaking project, iwasan ito sa header files.
"""),
logic_lesson("C++", """#include <iostream>
#include <vector>
using namespace std;

int main() {
    vector<int> numbers = {4, 17, 9, 23, 5};
    int biggest = numbers[0];
    for (int n : numbers) {
        if (n > biggest) {
            biggest = n;
        }
    }
    cout << biggest << "\\n";  // 23
}"""),
]),

dict(tab="Easy", kind="easy", intro="cout/cin, types, string, conditions, loops, vector, functions.", lessons=[
dict(title="Variables, cout at cin", body="""
```cpp
#include <iostream>
#include <string>
using namespace std;

int main() {
    string name;
    int age;
    double gpa = 1.75;
    bool enrolled = true;
    auto city = "Tanauan";        // auto: compiler ang hula ng type

    cout << "Name: ";
    getline(cin, name);           // buong linya (may spaces)
    cout << "Age: ";
    cin >> age;

    cout << "Hi " << name << ", " << age << " years old\\n";
    cout << "City: " << city << "\\n";
    cout << "GPA: " << gpa << ", enrolled: " << boolalpha << enrolled << "\\n";
    return 0;
}
```
Formatting ng decimals:
```cpp
#include <iomanip>
cout << fixed << setprecision(2) << 3.14159 << "\\n";   // 3.14
```
> Kapag naghalo ang `cin >> x` at `getline`, may naiiwang newline. Lagyan ng `cin.ignore();` bago ang `getline`.
""", ex=[
dict(t="Seconds converter", q="Humingi ng seconds, i-print bilang `Xh Ym Zs`.",
     sol="""```cpp
#include <iostream>
using namespace std;
int main() {
    int t; cin >> t;
    cout << t / 3600 << "h " << t % 3600 / 60 << "m " << t % 60 << "s\\n";
}
```"""),
]),
dict(title="Conditions at loops", body="""
```cpp
int grade = 82;
if (grade >= 90) cout << "Excellent\\n";
else if (grade >= 75) cout << "Passed\\n";
else cout << "Failed\\n";

string status = grade >= 75 ? "Passed" : "Failed";

for (int i = 0; i < 5; i++) cout << i << " ";
int n = 3;
while (n > 0) cout << n-- << "\\n";
do { /* tatakbo ng kahit isang beses */ } while (false);

string word = "hello";
for (char c : word) cout << c << "-";    // range-based for
```
""", ex=[
dict(t="FizzBuzz", q="1–30: Fizz (÷3), Buzz (÷5), FizzBuzz (pareho).",
     sol="""```cpp
#include <iostream>
using namespace std;
int main() {
    for (int i = 1; i <= 30; i++) {
        if (i % 15 == 0) cout << "FizzBuzz\\n";
        else if (i % 3 == 0) cout << "Fizz\\n";
        else if (i % 5 == 0) cout << "Buzz\\n";
        else cout << i << "\\n";
    }
}
```"""),
dict(t="Number guessing", q="Random secret 1–100, sabihin kung too high/low, bilangin ang tries.",
     hint="`#include <random>`: `mt19937 rng(random_device{}()); uniform_int_distribution<int> d(1, 100); int secret = d(rng);`",
     sol="""```cpp
#include <iostream>
#include <random>
using namespace std;
int main() {
    mt19937 rng(random_device{}());
    int secret = uniform_int_distribution<int>(1, 100)(rng);
    int guess, tries = 0;
    do {
        cout << "Hula: "; cin >> guess; tries++;
        if (guess > secret) cout << "Too high\\n";
        else if (guess < secret) cout << "Too low\\n";
    } while (guess != secret);
    cout << "Tama! " << tries << " tries\\n";
}
```"""),
]),
dict(title="std::string", body="""
```cpp
#include <iostream>
#include <string>
#include <algorithm>
using namespace std;

int main() {
    string s = "Hello World";
    cout << s.length() << "\\n";         // 11
    cout << s.substr(0, 5) << "\\n";     // "Hello"
    cout << s.find("World") << "\\n";    // 6  (string::npos kung wala)
    s += "!";                           // concat
    s[0] = 'h';                         // nababago (hindi tulad ng Python/Java)
    cout << s << "\\n";
    reverse(s.begin(), s.end());
    cout << s << "\\n";
    transform(s.begin(), s.end(), s.begin(), ::toupper);
    cout << s << "\\n";
    int n = stoi("42");                 // string -> int
    string t = to_string(3.5);          // number -> string
    cout << n + 1 << " " << t << "\\n";
}
```
""", ex=[
dict(t="Palindrome", q="`isPalindrome(\"Race car\")` → true (ignore spaces at case).",
     sol="""```cpp
#include <iostream>
#include <string>
#include <cctype>
using namespace std;
bool isPalindrome(const string& s) {
    string c;
    for (char ch : s) if (ch != ' ') c += tolower(ch);
    return c == string(c.rbegin(), c.rend());
}
int main() { cout << boolalpha << isPalindrome("Race car") << "\\n"; }
```"""),
]),
dict(title="vector (dynamic array)", body="""
Gamitin ang `vector` imbes na raw array halos lagi.
```cpp
#include <vector>
#include <algorithm>
#include <numeric>
vector<int> v = {5, 3, 9};
v.push_back(1);
v.pop_back();
cout << v.size() << " " << v[0] << " " << v.back() << "\\n";
// v.at(10);                   // may bounds check: magtha-throw ng exception (mas ligtas kaysa v[10])

sort(v.begin(), v.end());                       // ascending
sort(v.rbegin(), v.rend());                     // descending
int total = accumulate(v.begin(), v.end(), 0);
int mx = *max_element(v.begin(), v.end());
bool has9 = find(v.begin(), v.end(), 9) != v.end();

vector<vector<int>> grid(3, vector<int>(4, 0));  // 3x4 na puro 0
```
""", ex=[
dict(t="Grades", q="Basahin ang N grades sa vector, i-print ang average, highest, lowest, at ilan ang pumasa (≥75).",
     sol="""```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <numeric>
using namespace std;
int main() {
    int n; cin >> n;
    vector<double> g(n);
    for (auto& x : g) cin >> x;
    double avg = accumulate(g.begin(), g.end(), 0.0) / n;
    auto [lo, hi] = minmax_element(g.begin(), g.end());
    long passed = count_if(g.begin(), g.end(), [](double x){ return x >= 75; });
    cout << avg << " " << *hi << " " << *lo << " " << passed << "\\n";
}
```"""),
]),
dict(title="Functions at references", body="""
```cpp
#include <iostream>
#include <string>
using namespace std;

int add(int a, int b) { return a + b; }
double add(double a, double b) { return a + b; }   // overloading: parehong pangalan, ibang params

void greet(const string& name = "friend") {        // default arg
    cout << "Hi " << name << "\\n";
}

void doubleIt(int& x) { x *= 2; }   // & = reference: binabago ang original

int main() {
    int n = 5;
    doubleIt(n);       // n = 10
    greet();
}
```
**Kailan gagamit ng ano:**
| Parameter | Gamit |
|---|---|
| `int x` | maliit na value, kopya lang |
| `const string& s` | malaking object, read-only (walang kopya) |
| `vector<int>& v` | gusto mong baguhin ang original |
""", ex=[
dict(t="swap at stats", q="Gumawa ng sariling `void mySwap(int& a, int& b)` at `void stats(const vector<int>& v, double& avg, int& mx)`.",
     sol="""```cpp
void mySwap(int& a, int& b) { int t = a; a = b; b = t; }
void stats(const vector<int>& v, double& avg, int& mx) {
    long sum = 0; mx = v[0];
    for (int x : v) { sum += x; if (x > mx) mx = x; }
    avg = static_cast<double>(sum) / v.size();
}
```"""),
]),
]),

dict(tab="Intermediate", kind="intermediate", intro="Classes, STL containers, file streams, exceptions, lambdas.", lessons=[
dict(title="Classes at objects", body="""
```cpp
#include <iostream>
#include <string>
#include <stdexcept>
using namespace std;

class BankAccount {
private:
    string owner;
    double balance;
public:
    BankAccount(string o, double b = 0) : owner(std::move(o)), balance(b) {}  // initializer list

    void deposit(double amt) {
        if (amt <= 0) throw invalid_argument("Amount must be positive");
        balance += amt;
    }
    void withdraw(double amt) {
        if (amt > balance) throw runtime_error("Insufficient funds");
        balance -= amt;
    }
    double getBalance() const { return balance; }   // const = hindi binabago ang object
    const string& getOwner() const { return owner; }
};

int main() {
    BankAccount acc("Ana", 1000);
    acc.deposit(500);
    try {
        acc.withdraw(5000);
    } catch (const exception& e) {
        cout << "Error: " << e.what() << "\\n";
    }
    cout << acc.getOwner() << ": " << acc.getBalance() << "\\n";
}
```
`struct` = class na `public` by default. Gamitin ang `struct` para sa simpleng data, `class` kapag may invariants/rules.
""", ex=[
dict(t="Rectangle class", q="Gumawa ng `Rectangle` na may private width/height, constructor na nagre-reject ng negative, at `area()`, `perimeter()`, `isSquare()`.",
     sol="""```cpp
class Rectangle {
    double w, h;
public:
    Rectangle(double w, double h) : w(w), h(h) {
        if (w < 0 || h < 0) throw invalid_argument("negative size");
    }
    double area() const { return w * h; }
    double perimeter() const { return 2 * (w + h); }
    bool isSquare() const { return w == h; }
};
```"""),
]),
dict(title="STL containers: map, set, unordered_map, pair", body="""
```cpp
#include <map>
#include <unordered_map>
#include <set>
#include <queue>
#include <stack>

map<string, int> stock;              // sorted by key
stock["pen"] = 10;
stock["book"] += 3;                  // nagiging 0 muna kung wala, tapos +3
for (const auto& [item, qty] : stock) cout << item << ": " << qty << "\\n";
if (stock.count("pen")) cout << "may pen\\n";
stock.erase("pen");

unordered_map<string, int> freq;     // mas mabilis, hindi sorted
set<int> s = {3, 1, 3, 2};           // {1, 2, 3}, walang duplicate

pair<string, int> p = {"Ana", 90};
cout << p.first << " " << p.second << "\\n";

stack<int> st; st.push(1); st.top(); st.pop();
queue<int> q;  q.push(1); q.front(); q.pop();
priority_queue<int> pq; pq.push(5); pq.push(9); pq.top();   // 9 (max-heap)
```
| Container | Gamit |
|---|---|
| `vector` | default na listahan |
| `map` / `set` | sorted, O(log n) |
| `unordered_map` / `unordered_set` | pinakamabilis na lookup, O(1) average |
| `stack` / `queue` | LIFO / FIFO |
| `priority_queue` | laging kunin ang max/min |
""", ex=[
dict(t="Word frequency", q="Basahin ang words mula sa input hanggang EOF, i-print ang bawat word at count, sorted alphabetically.",
     hint="`while (cin >> w)` ay tatakbo hanggang EOF (Ctrl+D sa Linux, Ctrl+Z+Enter sa Windows).",
     sol="""```cpp
#include <iostream>
#include <map>
using namespace std;
int main() {
    map<string, int> freq;
    string w;
    while (cin >> w) freq[w]++;
    for (const auto& [word, c] : freq) cout << word << " " << c << "\\n";
}
```"""),
]),
dict(title="Lambdas at algorithms", body="""
```cpp
#include <algorithm>
struct Student { string name; double gpa; };
vector<Student> list = {{"Ana", 1.5}, {"Ben", 2.25}, {"Cy", 1.25}};

sort(list.begin(), list.end(), [](const Student& a, const Student& b) {
    return a.gpa < b.gpa;
});

double cutoff = 2.0;
auto good = count_if(list.begin(), list.end(),
                     [cutoff](const Student& s) { return s.gpa <= cutoff; });  // [cutoff] = capture

auto it = find_if(list.begin(), list.end(), [](const auto& s) { return s.name == "Ben"; });
if (it != list.end()) cout << it->gpa << "\\n";

vector<int> v = {1, 2, 3, 4};
transform(v.begin(), v.end(), v.begin(), [](int x) { return x * x; });
v.erase(remove_if(v.begin(), v.end(), [](int x) { return x % 2; }), v.end());  // tanggalin ang odd
```
""", ex=[
dict(t="Top 3", q="Mula sa vector ng `Student`, i-print ang top 3 (pinakamababang GPA) gamit ang `sort` at lambda.",
     sol="""```cpp
sort(list.begin(), list.end(), [](const auto& a, const auto& b){ return a.gpa < b.gpa; });
for (size_t i = 0; i < min<size_t>(3, list.size()); i++)
    cout << list[i].name << " " << list[i].gpa << "\\n";
```"""),
]),
dict(title="File streams at stringstream", body="""
```cpp
#include <fstream>
#include <sstream>

ofstream out("scores.csv");
out << "Ana,90\\nBen,85\\n";
out.close();

ifstream in("scores.csv");
if (!in) { cerr << "Cannot open\\n"; return 1; }
string line;
while (getline(in, line)) {
    stringstream ss(line);
    string name, scoreStr;
    getline(ss, name, ',');
    getline(ss, scoreStr, ',');
    cout << name << " -> " << stoi(scoreStr) << "\\n";
}
```
""", ex=[
dict(t="CSV average", q="Basahin ang `scores.csv` (name,score), i-print ang average at ang pangalan ng may pinakamataas.",
     sol="""```cpp
#include <iostream>
#include <fstream>
#include <sstream>
using namespace std;
int main() {
    ifstream in("scores.csv");
    string line, bestName; int best = -1, sum = 0, n = 0;
    while (getline(in, line)) {
        stringstream ss(line); string name, sc;
        getline(ss, name, ','); getline(ss, sc);
        int s = stoi(sc); sum += s; n++;
        if (s > best) { best = s; bestName = name; }
    }
    if (n) cout << "Avg: " << double(sum) / n << ", Top: " << bestName << "\\n";
}
```"""),
]),
dict(title="Inheritance at polymorphism", body="""
```cpp
#include <iostream>
#include <memory>
#include <string>
#include <vector>
using namespace std;

class Shape {
public:
    virtual double area() const = 0;     // pure virtual -> abstract class
    virtual string name() const { return "Shape"; }
    virtual ~Shape() = default;          // laging virtual destructor sa base class!
};

class Circle : public Shape {
    double r;
public:
    explicit Circle(double r) : r(r) {}
    double area() const override { return 3.14159 * r * r; }
    string name() const override { return "Circle"; }
};

class Rect : public Shape {
    double w, h;
public:
    Rect(double w, double h) : w(w), h(h) {}
    double area() const override { return w * h; }
    string name() const override { return "Rect"; }
};

int main() {
    vector<unique_ptr<Shape>> shapes;
    shapes.push_back(make_unique<Circle>(2));
    shapes.push_back(make_unique<Rect>(3, 4));
    for (const auto& s : shapes) cout << s->name() << ": " << s->area() << "\\n";
}
```
`virtual` + pointer/reference sa base = tatawagin ang tamang version (dynamic dispatch).
""", ex=[
dict(t="Employees", q="Base `Employee` (name, `virtual double pay()`), `FullTime` (monthly salary) at `PartTime` (hours × rate). I-compute ang total payroll.",
     sol="""```cpp
class Employee {
protected: string name;
public:
    explicit Employee(string n) : name(std::move(n)) {}
    virtual double pay() const = 0;
    virtual ~Employee() = default;
};
class FullTime : public Employee {
    double salary;
public:
    FullTime(string n, double s) : Employee(std::move(n)), salary(s) {}
    double pay() const override { return salary; }
};
class PartTime : public Employee {
    double hours, rate;
public:
    PartTime(string n, double h, double r) : Employee(std::move(n)), hours(h), rate(r) {}
    double pay() const override { return hours * rate; }
};
// vector<unique_ptr<Employee>> staff; ... total += e->pay();
```"""),
]),
]),

dict(tab="Hard", kind="hard", intro="Memory at RAII, smart pointers, templates, operator overloading, algorithms.", lessons=[
dict(title="Memory, RAII at smart pointers", body="""
**RAII** (Resource Acquisition Is Initialization): ang resource ay kinukuha sa constructor at ibinabalik sa destructor — awtomatiko.
```cpp
#include <iostream>
#include <memory>
using namespace std;

struct Node {
    int value;
    explicit Node(int v) : value(v) { cout << "create " << v << "\\n"; }
    ~Node() { cout << "destroy " << value << "\\n"; }
};

int main() {
    {
        auto a = make_unique<Node>(1);      // iisang may-ari
        auto b = std::move(a);              // inilipat ang ownership; a = nullptr na
        auto s1 = make_shared<Node>(2);     // shared ownership (reference counted)
        {
            auto s2 = s1;
            cout << s1.use_count() << "\\n"; // 2
        }
    }   // dito awtomatikong nade-destroy lahat — walang delete!
}
```
| Gamit | Kailan |
|---|---|
| Value / `vector` | default — pinakasimple |
| `unique_ptr` | isang may-ari, polymorphism |
| `shared_ptr` | maraming may-ari (bihira talaga kailangan) |
| raw `new/delete` | halos hindi na kailangan sa modern C++ |

**Rule of zero:** kung gumagamit ka ng `vector`, `string`, smart pointers sa members, hindi mo na kailangang sumulat ng destructor/copy constructor.
""", ex=[
dict(t="Linked list gamit ang unique_ptr", q="Gumawa ng singly linked list na `push_front`, `print`, at walang manual `delete`.",
     sol="""```cpp
#include <iostream>
#include <memory>
using namespace std;
struct Node { int val; unique_ptr<Node> next; };
class List {
    unique_ptr<Node> head;
public:
    void push_front(int v) { head = make_unique<Node>(Node{v, std::move(head)}); }
    void print() const {
        for (Node* p = head.get(); p; p = p->next.get()) cout << p->val << " -> ";
        cout << "null\\n";
    }
};
int main() { List l; l.push_front(3); l.push_front(2); l.push_front(1); l.print(); }
```"""),
]),
dict(title="Templates (generic programming)", body="""
```cpp
#include <iostream>
#include <string>
#include <vector>
#include <stdexcept>
using namespace std;

template <typename T>
T maxOf(const T& a, const T& b) { return a > b ? a : b; }

template <typename T>
class Stack {
    vector<T> data;
public:
    void push(const T& v) { data.push_back(v); }
    T pop() {
        if (data.empty()) throw out_of_range("empty stack");
        T v = data.back(); data.pop_back(); return v;
    }
    bool empty() const { return data.empty(); }
    size_t size() const { return data.size(); }
};

int main() {
    cout << maxOf(3, 7) << " " << maxOf<string>("apple", "mango") << "\\n";
    Stack<string> s; s.push("a"); s.push("b");
    cout << s.pop() << "\\n";   // b
}
```
Ito mismo ang paraan kung paano ginawa ang `vector<T>`, `map<K,V>`, atbp.
""", ex=[
dict(t="Generic Pair at findMax", q="Gumawa ng `template<typename T> T findMax(const vector<T>& v)` na nag-throw kapag empty.",
     sol="""```cpp
template <typename T>
T findMax(const vector<T>& v) {
    if (v.empty()) throw invalid_argument("empty");
    T best = v[0];
    for (const auto& x : v) if (x > best) best = x;
    return best;
}
```"""),
]),
dict(title="Operator overloading", body="""
```cpp
#include <iostream>
using namespace std;

struct Vec2 {
    double x = 0, y = 0;
    Vec2 operator+(const Vec2& o) const { return {x + o.x, y + o.y}; }
    Vec2 operator*(double k) const { return {x * k, y * k}; }
    bool operator==(const Vec2& o) const { return x == o.x && y == o.y; }
    Vec2& operator+=(const Vec2& o) { x += o.x; y += o.y; return *this; }
};
ostream& operator<<(ostream& os, const Vec2& v) {
    return os << "(" << v.x << ", " << v.y << ")";
}

int main() {
    Vec2 a{1, 2}, b{3, 4};
    a += b;
    cout << a + b * 2 << "\\n";   // (10, 14)
}
```
Para magamit ang sariling type sa `sort`/`set`/`map`, i-define ang `operator<`.
""", ex=[
dict(t="Fraction class", q="Gumawa ng `Fraction` (num/den) na naka-simplify palagi (gumamit ng `std::gcd` mula `<numeric>`), may `+`, `*`, `==`, at `<<`.",
     sol="""```cpp
#include <iostream>
#include <numeric>
using namespace std;
class Fraction {
    long n, d;
    void norm() { if (d < 0) { n = -n; d = -d; } long g = gcd(n, d); if (g) { n /= g; d /= g; } }
public:
    Fraction(long n, long d = 1) : n(n), d(d) { if (d == 0) throw invalid_argument("zero den"); norm(); }
    Fraction operator+(const Fraction& o) const { return {n * o.d + o.n * d, d * o.d}; }
    Fraction operator*(const Fraction& o) const { return {n * o.n, d * o.d}; }
    bool operator==(const Fraction& o) const { return n == o.n && d == o.d; }
    friend ostream& operator<<(ostream& os, const Fraction& f) { return os << f.n << "/" << f.d; }
};
int main() { cout << Fraction(1, 2) + Fraction(1, 3) << "\\n"; }  // 5/6
```"""),
]),
dict(title="Algorithms: recursion, sorting, graphs", body="""
**Merge sort:**
```cpp
void mergeSort(vector<int>& a, int l, int r) {
    if (r - l <= 1) return;
    int m = (l + r) / 2;
    mergeSort(a, l, m); mergeSort(a, m, r);
    vector<int> tmp;
    int i = l, j = m;
    while (i < m && j < r) tmp.push_back(a[i] <= a[j] ? a[i++] : a[j++]);
    while (i < m) tmp.push_back(a[i++]);
    while (j < r) tmp.push_back(a[j++]);
    copy(tmp.begin(), tmp.end(), a.begin() + l);
}
```
**Graph BFS (shortest path sa unweighted graph):**
```cpp
vector<int> bfs(const vector<vector<int>>& adj, int start) {
    vector<int> dist(adj.size(), -1);
    queue<int> q;
    dist[start] = 0; q.push(start);
    while (!q.empty()) {
        int u = q.front(); q.pop();
        for (int v : adj[u]) {
            if (dist[v] == -1) { dist[v] = dist[u] + 1; q.push(v); }
        }
    }
    return dist;
}
```
**DFS (recursive):**
```cpp
void dfs(int u, const vector<vector<int>>& adj, vector<bool>& seen) {
    seen[u] = true;
    for (int v : adj[u]) if (!seen[v]) dfs(v, adj, seen);
}
```
""", ex=[
dict(t="Count islands", q="Given ang grid ng `'1'` (land) at `'0'` (water), bilangin ang islands (magkakadikit na `1` pataas/pababa/kaliwa/kanan).",
     hint="I-scan ang grid. Kapag nakakita ng `1` na hindi pa nabibisita: +1 island, tapos DFS para markahan lahat ng kadikit.",
     sol="""```cpp
void sink(vector<string>& g, int r, int c) {
    if (r < 0 || c < 0 || r >= (int)g.size() || c >= (int)g[0].size() || g[r][c] != '1') return;
    g[r][c] = '0';
    sink(g, r + 1, c); sink(g, r - 1, c); sink(g, r, c + 1); sink(g, r, c - 1);
}
int islands(vector<string> g) {
    int count = 0;
    for (int r = 0; r < (int)g.size(); r++)
        for (int c = 0; c < (int)g[0].size(); c++)
            if (g[r][c] == '1') { count++; sink(g, r, c); }
    return count;
}
// islands({"11000","11000","00100","00011"}) == 3
```"""),
dict(t="Dynamic programming: coin change", q="Given coins `{1, 5, 10, 25}` at amount, ano ang minimum na bilang ng coins?",
     hint="`dp[x]` = min coins para sa x. `dp[0] = 0`. Para sa bawat x at coin c: `dp[x] = min(dp[x], dp[x-c] + 1)`.",
     sol="""```cpp
int minCoins(const vector<int>& coins, int amount) {
    const int INF = 1e9;
    vector<int> dp(amount + 1, INF);
    dp[0] = 0;
    for (int x = 1; x <= amount; x++)
        for (int c : coins)
            if (c <= x && dp[x - c] + 1 < dp[x]) dp[x] = dp[x - c] + 1;
    return dp[amount] >= INF ? -1 : dp[amount];
}
```"""),
]),
dict(title="Susunod na hakbang: project ideas", body="""
1. **Inventory/POS system** — classes (Product, Cart, Receipt), `map` para sa stock, save/load sa CSV.
2. **Library management** — polymorphism (Book, Magazine, DVD), `unique_ptr`, search at sort gamit ang lambdas.
3. **Console game (Snake/Tetris)** — game loop, 2D grid, collision.
4. **Graph pathfinder** — basahin ang map mula sa file, BFS/Dijkstra (`priority_queue`) para sa shortest path.
5. **Matrix class** — templates + operator overloading (`+`, `*`, `<<`).

Before submitting: walang warnings sa `-Wall -Wextra`, malinis sa `-fsanitize=address`, consistent na `const`, walang raw `new/delete`.
"""),
]),

dict(tab="Cheat Sheet", kind="other", track=False, number=False, lessons=[
dict(title="C++ quick reference", cheat=True, body="""
| Syntax | Ibig sabihin |
|---|---|
| `#include <iostream> <string> <vector>` | common headers |
| `cout << x << "\\n"; cin >> x;` | I/O |
| `getline(cin, s)` | buong linya |
| `auto x = ...;` | type inference |
| `for (auto& x : v)` | range-based loop |
| `vector<int> v; v.push_back(x); v.size()` | dynamic array |
| `sort(v.begin(), v.end(), cmp)` | sort |
| `map<K,V> m; m[k] = v; m.count(k)` | sorted map |
| `unordered_map / set / unordered_set` | hash containers |
| `stack queue priority_queue` | adapters |
| `[&](int x){ return ...; }` | lambda |
| `void f(const T& x)` / `void f(T& x)` | pass by reference |
| `class A { public: A(int x) : x_(x) {} };` | class + init list |
| `virtual ... override` / `= 0` | polymorphism / abstract |
| `make_unique<T>() make_shared<T>()` | smart pointers |
| `template <typename T>` | generic |
| `try {} catch (const exception& e) { e.what(); }` | exceptions |
| `ifstream ofstream stringstream` | streams |
| `stoi stod to_string` | conversions |
| `g++ -std=c++17 -Wall -Wextra -g` | compile |
"""),
]),
]
