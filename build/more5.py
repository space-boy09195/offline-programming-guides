# Batch 5: links from related lessons to the Diagrams guide
NEW = {}
D = "diagrams.html"
def tip(tl, en): return [("tip", tl, en)]
TIPS = {
"python": {"Paano mag-isip kapag nagco-code (Problem-solving)": tip(
  "Para matutong gumuhit ng **flowchart** at gumawa ng **trace table** (may interactive na halimbawa), tingnan ang **📐 Diagrams** guide sa home page.",
  "To learn how to draw a **flowchart** and build a **trace table** (with an interactive example), see the **📐 Diagrams** guide on the home page.")},
"sql": {"Normalization: paano magdisenyo ng database": tip(
  "Bago gumawa ng tables, iguhit muna ang **ERD**. May step-by-step at interactive na ERD sa **📐 Diagrams** guide.",
  "Before creating tables, draw an **ERD** first. There's a step-by-step, interactive ERD in the **📐 Diagrams** guide.")},
"java": {"Inheritance, abstract classes at interfaces": tip(
  "Ang ganitong mga relasyon ay ipinapakita gamit ang **UML class diagram**. Tingnan ang **📐 Diagrams** guide para sa mga simbolo (▷, ◇, ◆) at Mermaid code.",
  "These relationships are drawn with a **UML class diagram**. See the **📐 Diagrams** guide for the symbols (▷, ◇, ◆) and Mermaid code.")},
"csharp": {"Inheritance, interfaces at polymorphism": tip(
  "Para iguhit ang mga class at relasyon nila, gumamit ng **UML class diagram** — nasa **📐 Diagrams** guide.",
  "To draw classes and their relationships, use a **UML class diagram** — covered in the **📐 Diagrams** guide.")},
"php": {"Project structure at MVC idea": tip(
  "Para ipaliwanag ang daloy ng request sa iyong app (browser → controller → model → database), gumawa ng **sequence diagram** o **architecture diagram**. Tingnan ang **📐 Diagrams** guide.",
  "To explain how a request moves through your app (browser → controller → model → database), draw a **sequence diagram** or an **architecture diagram**. See the **📐 Diagrams** guide.")},
"html": {"Semantic HTML at page layout": tip(
  "Bago mag-code ng page, gumawa muna ng **wireframe**. May mga halimbawa at tips sa **📐 Diagrams** guide.",
  "Before coding a page, sketch a **wireframe** first. There are examples and tips in the **📐 Diagrams** guide.")},
"git": {"Group workflow: fork, pull request, code review": tip(
  "Puwedeng ilagay ang mga diagram bilang **Mermaid** code sa README — awtomatikong nagiging larawan ito sa GitHub. Tingnan ang **📐 Diagrams** guide.",
  "You can put diagrams in a README as **Mermaid** code — GitHub renders them as pictures automatically. See the **📐 Diagrams** guide.")},
}
