from common import logic_lesson
FILE, LANG, ICON, TITLE = "c", "c", "🔧", "C"
TIER = "hard"
BLURB = "Low-level: memory, pointers, at kung paano talaga gumagana ang computer."

PANES = [
dict(tab="Start Here", kind="other", track=False, number=False, lessons=[
dict(title="Setup: compiler at pag-run", body="""
Ang C ay **compiled** — isasalin muna ang code sa executable bago patakbuhin.

**Windows:** i-install ang **MSYS2** o **MinGW-w64** (gcc), o gumamit ng **Code::Blocks** (may kasamang compiler). **Linux:** `sudo apt install build-essential`.

```bash
gcc --version
gcc -Wall -Wextra -g hello.c -o hello   # compile (may warnings at debug info)
./hello                                  # run (Linux)
hello.exe                                # run (Windows)
```
**Hello World:**
```c
#include <stdio.h>

int main(void) {
    printf("Hello, World!\\n");
    return 0;   // 0 = successful
}
```
> **Laging gamitin ang `-Wall -Wextra`.** Maraming bug sa C ang nahuhuli ng compiler warnings bago pa tumakbo.
"""),
logic_lesson("C", """#include <stdio.h>

int main(void) {
    int numbers[] = {4, 17, 9, 23, 5};
    int n = sizeof(numbers) / sizeof(numbers[0]);
    int biggest = numbers[0];
    for (int i = 0; i < n; i++) {
        if (numbers[i] > biggest) {
            biggest = numbers[i];
        }
    }
    printf("%d\\n", biggest);  // 23
    return 0;
}"""),
]),

dict(tab="Easy", kind="easy", intro="Types, printf/scanf, conditions, loops, arrays, functions.", lessons=[
dict(title="Variables, types at printf", body="""
Sa C, **kailangan mong sabihin ang type** ng bawat variable.
```c
#include <stdio.h>

int main(void) {
    int age = 20;           // whole number
    double gpa = 1.75;      // decimal (mas precise kaysa float)
    char grade = 'A';       // isang character (single quotes)
    const int MAX = 100;    // hindi mababago

    printf("Age: %d\\n", age);
    printf("GPA: %.2f\\n", gpa);
    printf("Grade: %c\\n", grade);
    printf("Max: %d\\n", MAX);
    printf("Size of int: %zu bytes\\n", sizeof(int));
    return 0;
}
```
| Format | Type |
|---|---|
| `%d` | int |
| `%ld` | long |
| `%f` / `%.2f` | double/float |
| `%c` | char |
| `%s` | string (char array) |
| `%zu` | size_t (sizeof) |

**Integer division:** `7 / 2` ay `3` (parehong int). Para makakuha ng `3.5`: `7 / 2.0` o `(double)7 / 2`.
""", ex=[
dict(t="Seconds converter", q="`int total = 3725;` → i-print `1h 2m 5s`.",
     sol="""```c
#include <stdio.h>
int main(void) {
    int total = 3725;
    printf("%dh %dm %ds\\n", total / 3600, (total % 3600) / 60, total % 60);
    return 0;
}
```"""),
]),
dict(title="Input gamit ang scanf", body="""
```c
#include <stdio.h>

int main(void) {
    int age;
    double price;
    char name[50];

    printf("Name: ");
    scanf("%49s", name);          // walang & para sa array; limit para iwas overflow
    printf("Age: ");
    scanf("%d", &age);            // & = address ng variable
    printf("Price: ");
    scanf("%lf", &price);         // %lf para sa double sa scanf

    printf("%s, %d, %.2f\\n", name, age, price);
    return 0;
}
```
> Bakit `&age`? Kailangan ng `scanf` ang **address** kung saan isusulat ang value. Mas maiintindihan mo ito sa Pointers lesson.

Para sa buong linya na may spaces: `fgets(name, sizeof name, stdin);`
""", ex=[
dict(t="Rectangle", q="Humingi ng length at width (double), i-print ang area at perimeter.",
     sol="""```c
#include <stdio.h>
int main(void) {
    double l, w;
    printf("Length: "); scanf("%lf", &l);
    printf("Width: ");  scanf("%lf", &w);
    printf("Area: %.2f\\nPerimeter: %.2f\\n", l * w, 2 * (l + w));
    return 0;
}
```"""),
]),
dict(title="Conditions at switch", body="""
```c
int grade = 82;
if (grade >= 90) {
    printf("Excellent\\n");
} else if (grade >= 75) {
    printf("Passed\\n");
} else {
    printf("Failed\\n");
}

char op = '+';
switch (op) {
    case '+': printf("add\\n"); break;
    case '-': printf("subtract\\n"); break;
    default:  printf("unknown\\n");
}
```
Sa C, ang `0` ay **false** at lahat ng hindi zero ay **true**. Operators: `&& || !`.
> Classic bug: `if (x = 5)` (assignment!) imbes na `if (x == 5)`. Huhulihin ito ng `-Wall`.
""", ex=[
dict(t="Simple calculator", q="Humingi ng `a op b` (hal. `5 * 3`), i-compute gamit ang `switch`. I-handle ang division by zero.",
     sol="""```c
#include <stdio.h>
int main(void) {
    double a, b; char op;
    printf("Expr (e.g. 5 * 3): ");
    scanf("%lf %c %lf", &a, &op, &b);
    switch (op) {
        case '+': printf("%.2f\\n", a + b); break;
        case '-': printf("%.2f\\n", a - b); break;
        case '*': printf("%.2f\\n", a * b); break;
        case '/':
            if (b == 0) printf("Error: divide by zero\\n");
            else printf("%.2f\\n", a / b);
            break;
        default: printf("Unknown operator\\n");
    }
    return 0;
}
```"""),
]),
dict(title="Loops", body="""
```c
for (int i = 0; i < 5; i++) {
    printf("%d ", i);
}

int n = 3;
while (n > 0) {
    printf("%d\\n", n);
    n--;
}

int choice;
do {                          // tatakbo ng kahit isang beses
    printf("Enter 0 to quit: ");
    scanf("%d", &choice);
} while (choice != 0);
```
""", ex=[
dict(t="Sum ng digits", q="Humingi ng positive integer, i-print ang sum ng digits nito.",
     sol="""```c
#include <stdio.h>
int main(void) {
    int n, sum = 0;
    scanf("%d", &n);
    while (n > 0) { sum += n % 10; n /= 10; }
    printf("%d\\n", sum);
    return 0;
}
```"""),
dict(t="Pyramid", q="Humingi ng height `h`, i-print ang centered pyramid ng `*`.",
     hint="Sa row `i` (1..h): `h - i` spaces, tapos `2*i - 1` stars.",
     sol="""```c
#include <stdio.h>
int main(void) {
    int h; scanf("%d", &h);
    for (int i = 1; i <= h; i++) {
        for (int s = 0; s < h - i; s++) putchar(' ');
        for (int k = 0; k < 2 * i - 1; k++) putchar('*');
        putchar('\\n');
    }
    return 0;
}
```"""),
]),
dict(title="Arrays at strings", body="""
```c
int nums[5] = {5, 3, 9, 1, 7};
int len = sizeof(nums) / sizeof(nums[0]);   // 5 (gumagana lang sa totoong array)
for (int i = 0; i < len; i++) printf("%d ", nums[i]);

int grid[2][3] = {{1, 2, 3}, {4, 5, 6}};   // 2D array
printf("%d\\n", grid[1][2]);                // 6
```
**Strings** ay `char` arrays na nagtatapos sa `'\\0'` (null terminator).
```c
#include <string.h>
char name[20] = "Ana";
printf("%zu\\n", strlen(name));       // 3
strcpy(name, "Benjamin");             // copy (ingat sa size!)
strcat(name, "!");                    // append
if (strcmp(name, "Benjamin!") == 0)   // compare: 0 = pareho
    printf("same\\n");
```
> **Walang bounds checking ang C.** Ang `nums[10]` sa 5-element array ay hindi mag-e-error — babasahin nito ang random memory (undefined behavior). Ikaw ang responsable.
""", ex=[
dict(t="Reverse array", q="I-reverse ang array **in place** (walang ibang array).",
     hint="Two pointers: `i = 0`, `j = len - 1`, i-swap habang `i < j`.",
     sol="""```c
#include <stdio.h>
int main(void) {
    int a[] = {1, 2, 3, 4, 5};
    int n = sizeof a / sizeof a[0];
    for (int i = 0, j = n - 1; i < j; i++, j--) {
        int t = a[i]; a[i] = a[j]; a[j] = t;
    }
    for (int i = 0; i < n; i++) printf("%d ", a[i]);
    printf("\\n");
    return 0;
}
```"""),
dict(t="Count vowels", q="Bilangin ang vowels sa isang string gamit ang loop hanggang `'\\0'`.",
     sol="""```c
#include <stdio.h>
#include <ctype.h>
int main(void) {
    char s[] = "Programming in C";
    int count = 0;
    for (int i = 0; s[i] != '\\0'; i++) {
        char c = tolower(s[i]);
        if (c=='a'||c=='e'||c=='i'||c=='o'||c=='u') count++;
    }
    printf("%d\\n", count);
    return 0;
}
```"""),
]),
dict(title="Functions", body="""
```c
#include <stdio.h>

int add(int a, int b);            // prototype (declaration) bago gamitin

int is_even(int n) {
    return n % 2 == 0;
}

void print_line(int width) {      // void = walang return value
    for (int i = 0; i < width; i++) putchar('-');
    putchar('\\n');
}

double average(const int arr[], int size) {   // arrays ay ipinapasa kasama ang size
    int sum = 0;
    for (int i = 0; i < size; i++) sum += arr[i];
    return (double)sum / size;
}

int main(void) {
    int g[] = {80, 90, 75};
    print_line(20);
    printf("%d %d %.2f\\n", add(2, 3), is_even(4), average(g, 3));
    return 0;
}

int add(int a, int b) { return a + b; }
```
> Ang C ay **pass by value** — kopya ang natatanggap ng function. Para baguhin ang original, kailangan ng pointer (tingnan ang Pointers section).
""", ex=[
dict(t="is_prime at gcd", q="Gumawa ng `int is_prime(int n)` at `int gcd(int a, int b)` (Euclid: `gcd(a,b) = gcd(b, a % b)`, `gcd(a,0)=a`).",
     sol="""```c
#include <stdio.h>
int is_prime(int n) {
    if (n < 2) return 0;
    for (int i = 2; i * i <= n; i++)
        if (n % i == 0) return 0;
    return 1;
}
int gcd(int a, int b) {
    while (b != 0) { int t = a % b; a = b; b = t; }
    return a;
}
int main(void) {
    for (int i = 1; i <= 30; i++) if (is_prime(i)) printf("%d ", i);
    printf("\\ngcd(48, 18) = %d\\n", gcd(48, 18));
    return 0;
}
```"""),
]),
]),

dict(tab="Intermediate", kind="intermediate", intro="Pointers, dynamic memory, structs, files, multi-file programs.", lessons=[
dict(title="Pointers", body="""
Ang **pointer** ay variable na naglalaman ng **address** ng ibang variable.
```c
int x = 10;
int *p = &x;          // p = address ni x
printf("%d\\n", *p);  // 10   (*p = "ang value sa address na p")
*p = 20;              // binago si x sa pamamagitan ng p
printf("%d\\n", x);   // 20
```
**Swap gamit ang pointers** (dahil pass-by-value ang C):
```c
void swap(int *a, int *b) {
    int t = *a;
    *a = *b;
    *b = t;
}
int m = 1, n = 2;
swap(&m, &n);   // m = 2, n = 1
```
**Pointers at arrays** — ang pangalan ng array ay nagiging pointer sa unang element.
```c
int arr[] = {10, 20, 30};
int *q = arr;
printf("%d %d\\n", *(q + 1), q[2]);   // 20 30  (pointer arithmetic)
```
**Mental model:** isipin ang memory bilang mahabang hanay ng mga kahon na may numero (address). Ang pointer ay papel na may nakasulat na numero ng kahon.

> `NULL` = pointer na walang tinuturo. **Laging i-check bago i-dereference.**
""", ex=[
dict(t="min_max via pointers", q="Gumawa ng `void min_max(int arr[], int n, int *min, int *max)` na ibinabalik ang dalawang value sa pamamagitan ng pointers.",
     sol="""```c
#include <stdio.h>
void min_max(const int arr[], int n, int *min, int *max) {
    *min = *max = arr[0];
    for (int i = 1; i < n; i++) {
        if (arr[i] < *min) *min = arr[i];
        if (arr[i] > *max) *max = arr[i];
    }
}
int main(void) {
    int a[] = {4, 17, 9, 23, 5}, lo, hi;
    min_max(a, 5, &lo, &hi);
    printf("min=%d max=%d\\n", lo, hi);
    return 0;
}
```"""),
dict(t="my_strlen", q="Isulat ang sariling `strlen` gamit ang pointer arithmetic (walang index).",
     sol="""```c
#include <stddef.h>
size_t my_strlen(const char *s) {
    const char *p = s;
    while (*p) p++;
    return (size_t)(p - s);
}
```"""),
]),
dict(title="Dynamic memory: malloc at free", body="""
Kapag hindi mo alam ang size sa compile time, humingi ng memory sa **heap**.
```c
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int n;
    printf("How many? ");
    scanf("%d", &n);

    int *arr = malloc(n * sizeof *arr);
    if (arr == NULL) {               // laging i-check!
        fprintf(stderr, "Out of memory\\n");
        return 1;
    }
    for (int i = 0; i < n; i++) arr[i] = i * i;

    // palakihin
    int *bigger = realloc(arr, 2 * n * sizeof *arr);
    if (bigger) arr = bigger;

    free(arr);                       // ibalik ang memory
    arr = NULL;                      // iwas dangling pointer
    return 0;
}
```
| Bug | Ibig sabihin |
|---|---|
| Memory leak | nag-`malloc` pero hindi nag-`free` |
| Dangling pointer | gumamit ng pointer pagkatapos i-`free` |
| Double free | dalawang beses nag-`free` |
| Buffer overflow | sumulat lampas sa allocated size |

> Sa Linux, gamitin ang `valgrind ./program` para mahanap ang memory bugs. O i-compile gamit ang `-fsanitize=address`.
""", ex=[
dict(t="Dynamic grades", q="Humingi ng N, mag-`malloc` ng N doubles, basahin ang grades, i-print ang average at lahat ng above average, tapos `free`.",
     sol="""```c
#include <stdio.h>
#include <stdlib.h>
int main(void) {
    int n;
    if (scanf("%d", &n) != 1 || n <= 0) return 1;
    double *g = malloc(n * sizeof *g);
    if (!g) return 1;
    double sum = 0;
    for (int i = 0; i < n; i++) { scanf("%lf", &g[i]); sum += g[i]; }
    double avg = sum / n;
    printf("Average: %.2f\\nAbove: ", avg);
    for (int i = 0; i < n; i++) if (g[i] > avg) printf("%.2f ", g[i]);
    printf("\\n");
    free(g);
    return 0;
}
```"""),
]),
dict(title="Structs, typedef at enum", body="""
```c
#include <stdio.h>
#include <string.h>

typedef enum { ACTIVE, INACTIVE } Status;

typedef struct {
    int id;
    char name[50];
    double gpa;
    Status status;
} Student;

void print_student(const Student *s) {         // pointer para hindi makopya ang buong struct
    printf("%d %-10s %.2f %s\\n", s->id, s->name, s->gpa,
           s->status == ACTIVE ? "active" : "inactive");
}

int main(void) {
    Student list[3] = {
        {1, "Ana", 1.50, ACTIVE},
        {2, "Ben", 2.25, ACTIVE},
        {3, "Cy",  1.75, INACTIVE},
    };
    strcpy(list[1].name, "Benjie");
    for (int i = 0; i < 3; i++) print_student(&list[i]);
    return 0;
}
```
`.` para sa struct mismo, `->` para sa pointer to struct (`s->id` ay pareho ng `(*s).id`).
""", ex=[
dict(t="Best student", q="Mula sa array ng `Student`, ibalik ang **pointer** sa may pinakamababang (pinakamagaling) GPA.",
     sol="""```c
const Student *best(const Student arr[], int n) {
    const Student *b = &arr[0];
    for (int i = 1; i < n; i++)
        if (arr[i].gpa < b->gpa) b = &arr[i];
    return b;
}
```"""),
]),
dict(title="File I/O", body="""
```c
#include <stdio.h>

int main(void) {
    FILE *f = fopen("scores.txt", "w");        // "r" read, "w" write, "a" append
    if (!f) { perror("fopen"); return 1; }
    fprintf(f, "Ana 90\\nBen 85\\n");
    fclose(f);

    f = fopen("scores.txt", "r");
    if (!f) { perror("fopen"); return 1; }
    char name[50];
    int score;
    while (fscanf(f, "%49s %d", name, &score) == 2) {
        printf("%s -> %d\\n", name, score);
    }
    fclose(f);
    return 0;
}
```
Line by line: `char line[256]; while (fgets(line, sizeof line, f)) { ... }`.
Binary: `fwrite(&student, sizeof student, 1, f)` at `fread(...)`.
""", ex=[
dict(t="Line, word, char counter", q="Gumawa ng mini `wc`: basahin ang file at i-print ang bilang ng lines, words, at characters.",
     hint="Basahin char by char gamit ang `fgetc`. Bagong word kapag galing sa space at ngayon ay non-space.",
     sol="""```c
#include <stdio.h>
#include <ctype.h>
int main(int argc, char *argv[]) {
    if (argc < 2) { fprintf(stderr, "usage: %s file\\n", argv[0]); return 1; }
    FILE *f = fopen(argv[1], "r");
    if (!f) { perror("fopen"); return 1; }
    long lines = 0, words = 0, chars = 0;
    int c, in_word = 0;
    while ((c = fgetc(f)) != EOF) {
        chars++;
        if (c == '\\n') lines++;
        if (isspace(c)) in_word = 0;
        else if (!in_word) { in_word = 1; words++; }
    }
    fclose(f);
    printf("%ld %ld %ld\\n", lines, words, chars);
    return 0;
}
```"""),
]),
dict(title="Multi-file programs at Makefile", body="""
**math_utils.h**
```c
#ifndef MATH_UTILS_H
#define MATH_UTILS_H
int add(int a, int b);
int square(int x);
#endif
```
**math_utils.c**
```c
#include "math_utils.h"
int add(int a, int b) { return a + b; }
int square(int x) { return x * x; }
```
**main.c**
```c
#include <stdio.h>
#include "math_utils.h"
int main(void) { printf("%d\\n", square(add(2, 3))); return 0; }
```
```bash
gcc -Wall main.c math_utils.c -o app
```
**Makefile** (para `make` na lang ang i-type):
```text
CC=gcc
CFLAGS=-Wall -Wextra -g
app: main.o math_utils.o
	$(CC) $(CFLAGS) -o app main.o math_utils.o
clean:
	rm -f *.o app
```
> Sa Makefile, ang indentation ay dapat **TAB**, hindi spaces.
"""),
]),

dict(tab="Hard", kind="hard", intro="Linked lists, data structures, function pointers, bit manipulation, debugging.", lessons=[
dict(title="Linked list", body="""
```c
#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int data;
    struct Node *next;
} Node;

Node *push_front(Node *head, int value) {
    Node *n = malloc(sizeof *n);
    if (!n) exit(1);
    n->data = value;
    n->next = head;
    return n;                      // bagong head
}

void push_back(Node **head, int value) {     // pointer-to-pointer para mabago ang head
    Node *n = malloc(sizeof *n);
    if (!n) exit(1);
    n->data = value; n->next = NULL;
    if (*head == NULL) { *head = n; return; }
    Node *cur = *head;
    while (cur->next) cur = cur->next;
    cur->next = n;
}

void delete_value(Node **head, int value) {
    Node **pp = head;
    while (*pp && (*pp)->data != value) pp = &(*pp)->next;
    if (*pp) { Node *dead = *pp; *pp = dead->next; free(dead); }
}

void print_list(const Node *h) {
    for (; h; h = h->next) printf("%d -> ", h->data);
    printf("NULL\\n");
}

void free_list(Node *h) {
    while (h) { Node *next = h->next; free(h); h = next; }
}

int main(void) {
    Node *list = NULL;
    list = push_front(list, 2);
    list = push_front(list, 1);
    push_back(&list, 3);
    delete_value(&list, 2);
    print_list(list);        // 1 -> 3 -> NULL
    free_list(list);
    return 0;
}
```
> Iguhit sa papel ang mga box at arrow bago mag-code ng linked list operations. Seryoso — ito ang paraan ng mga pro.
""", ex=[
dict(t="Reverse linked list", q="Gumawa ng `Node *reverse(Node *head)` na nire-reverse ang list in place.",
     hint="Tatlong pointer: `prev = NULL`, `cur = head`, `next`. Sa bawat hakbang, ibaligtad ang arrow ni `cur`.",
     sol="""```c
Node *reverse(Node *head) {
    Node *prev = NULL, *cur = head;
    while (cur) {
        Node *next = cur->next;
        cur->next = prev;
        prev = cur;
        cur = next;
    }
    return prev;
}
```"""),
]),
dict(title="Stack, queue at binary search tree", body="""
**Stack gamit ang array:**
```c
#define CAP 100
typedef struct { int items[CAP]; int top; } Stack;
void init(Stack *s) { s->top = -1; }
int push(Stack *s, int v) { if (s->top == CAP - 1) return 0; s->items[++s->top] = v; return 1; }
int pop(Stack *s, int *out) { if (s->top < 0) return 0; *out = s->items[s->top--]; return 1; }
```
**Binary Search Tree:**
```c
typedef struct Tree { int key; struct Tree *left, *right; } Tree;

Tree *insert(Tree *root, int key) {
    if (!root) {
        Tree *t = calloc(1, sizeof *t);
        t->key = key;
        return t;
    }
    if (key < root->key) root->left = insert(root->left, key);
    else if (key > root->key) root->right = insert(root->right, key);
    return root;
}

void inorder(const Tree *t) {           // sorted output
    if (!t) return;
    inorder(t->left);
    printf("%d ", t->key);
    inorder(t->right);
}

void free_tree(Tree *t) {
    if (!t) return;
    free_tree(t->left); free_tree(t->right); free(t);
}
```
""", ex=[
dict(t="Tree height at search", q="Gumawa ng `int height(const Tree *t)` at `int contains(const Tree *t, int key)`.",
     sol="""```c
int height(const Tree *t) {
    if (!t) return 0;
    int l = height(t->left), r = height(t->right);
    return 1 + (l > r ? l : r);
}
int contains(const Tree *t, int key) {
    while (t) {
        if (key == t->key) return 1;
        t = key < t->key ? t->left : t->right;
    }
    return 0;
}
```"""),
]),
dict(title="Sorting at function pointers", body="""
**Function pointer** — variable na tumuturo sa function. Ginagamit ito ng `qsort`.
```c
#include <stdio.h>
#include <stdlib.h>

int cmp_asc(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return (x > y) - (x < y);
}

void apply(int *arr, int n, int (*fn)(int)) {    // tumatanggap ng function
    for (int i = 0; i < n; i++) arr[i] = fn(arr[i]);
}
int dbl(int x) { return x * 2; }

int main(void) {
    int a[] = {5, 2, 9, 1, 3};
    qsort(a, 5, sizeof a[0], cmp_asc);
    apply(a, 5, dbl);
    for (int i = 0; i < 5; i++) printf("%d ", a[i]);   // 2 4 6 10 18
    printf("\\n");
    return 0;
}
```
**Insertion sort (sarili mong gawa):**
```c
void insertion_sort(int a[], int n) {
    for (int i = 1; i < n; i++) {
        int key = a[i], j = i - 1;
        while (j >= 0 && a[j] > key) { a[j + 1] = a[j]; j--; }
        a[j + 1] = key;
    }
}
```
""", ex=[
dict(t="Sort students", q="Gamit ang `qsort`, i-sort ang array ng `Student` (mula sa Intermediate) ayon sa GPA, tapos ayon sa name kung pareho.",
     sol="""```c
int cmp_student(const void *a, const void *b) {
    const Student *x = a, *y = b;
    if (x->gpa < y->gpa) return -1;
    if (x->gpa > y->gpa) return 1;
    return strcmp(x->name, y->name);
}
/* qsort(list, n, sizeof list[0], cmp_student); */
```"""),
]),
dict(title="Bit manipulation, macros at debugging", body="""
```c
unsigned flags = 0;
#define READ  (1u << 0)   // 001
#define WRITE (1u << 1)   // 010
#define EXEC  (1u << 2)   // 100

flags |= READ | WRITE;        // set bits
flags &= ~WRITE;              // clear bit
int can_read = flags & READ;  // check bit
flags ^= EXEC;                // toggle bit

int is_power_of_two(unsigned x) { return x && !(x & (x - 1)); }
int count_bits(unsigned x) { int c = 0; while (x) { x &= x - 1; c++; } return c; }
```
(Ganito rin gumagana ang Linux file permissions — `rwx` = 3 bits!)

**Debugging gamit ang gdb:**
```bash
gcc -g -Wall prog.c -o prog
gdb ./prog
(gdb) break main        # huminto sa main
(gdb) run
(gdb) next              # susunod na line
(gdb) step              # pumasok sa function
(gdb) print x           # tingnan ang value
(gdb) backtrace         # saan nag-crash
```
**Segmentation fault** = nag-access ng memory na hindi sa iyo (NULL pointer, lampas sa array, freed memory). Gamitin ang `-fsanitize=address -g` para malaman agad kung saan.
""", ex=[
dict(t="Binary printer", q="Gumawa ng `print_binary(unsigned char x)` na nagpi-print ng 8 bits (hal. 5 → `00000101`).",
     sol="""```c
#include <stdio.h>
void print_binary(unsigned char x) {
    for (int i = 7; i >= 0; i--) putchar((x >> i) & 1 ? '1' : '0');
    putchar('\\n');
}
```"""),
]),
dict(title="Susunod na hakbang: project ideas", body="""
1. **Student records system** — structs, dynamic array (realloc), save/load sa binary file, search at sort.
2. **Mini shell** — basahin ang command, gamitin ang `fork()` + `execvp()` + `wait()` (Linux).
3. **Hash table** — string keys, chaining gamit ang linked lists, resize kapag puno.
4. **Text-based bank system** — accounts, transactions log file, PIN validation.
5. **Matrix calculator** — dynamic 2D arrays, add/multiply/transpose.

Checklist bago sabihing tapos: walang warning sa `-Wall -Wextra`, malinis sa `valgrind` / `-fsanitize=address`, lahat ng `malloc` may `free`, lahat ng `fopen` may `fclose`.
"""),
]),

dict(tab="Cheat Sheet", kind="other", track=False, number=False, lessons=[
dict(title="C quick reference", cheat=True, body="""
| Syntax | Ibig sabihin |
|---|---|
| `#include <stdio.h>` | standard I/O |
| `int double char` / `long unsigned` | basic types |
| `printf("%d %.2f %c %s\\n", ...)` | output |
| `scanf("%d", &x)` / `"%lf"` para double | input |
| `fgets(buf, sizeof buf, stdin)` | buong linya |
| `(double)x` | cast |
| `if / else if / else`, `switch` | conditions |
| `for(;;) while() do{}while();` | loops |
| `int a[5]; sizeof a / sizeof a[0]` | array at length |
| `strlen strcpy strncpy strcat strcmp` | `<string.h>` |
| `int *p = &x; *p = 5;` | pointer |
| `p->field` = `(*p).field` | struct pointer |
| `malloc calloc realloc free` | `<stdlib.h>` heap memory |
| `typedef struct { ... } Name;` | struct type |
| `FILE *f = fopen(p, "r"); fclose(f);` | files |
| `fprintf fscanf fgets fgetc` | file I/O |
| `int main(int argc, char *argv[])` | command-line args |
| `#define NAME value` | macro |
| `& \\| ^ ~ << >>` | bitwise |
| `gcc -Wall -Wextra -g f.c -o f` | compile |
| `gdb ./f` / `valgrind ./f` | debug |
"""),
]),
]
