"""Shared lessons used by every programming track."""

TAGS = {"Python": "python", "JavaScript": "javascript", "C": "c", "C++": "cpp", "Java": "java", "PHP": "php", "C#": "csharp", "TypeScript": "typescript"}

def logic_lesson(lang, example_code):
    return dict(title="Paano mag-isip kapag nagco-code (Problem-solving)", body=f"""
Ang programming ay **hindi pagmememorize ng syntax** — pag-iisip ito ng *steps*. Ang syntax ay hahanapin mo lang sa cheat sheet. Ito ang workflow na gamitin mo sa **bawat** problem na sosolusyonan mo:

| Step | Gagawin | Tanong sa sarili |
|---|---|---|
| 1. Intindihin | Basahin ang problem nang 2x. Isulat ang **input** at **output**. | "Ano ang ibinibigay sa akin? Ano ang dapat kong ilabas?" |
| 2. Example by hand | Gumawa ng 2–3 sample input at solve **sa papel**. | "Kung ako ang computer, ano ang gagawin ko step by step?" |
| 3. Pseudocode | Isulat ang steps sa Tagalog/English, hindi pa code. | "Anong mga hakbang ang inuulit? Anong desisyon ang ginagawa?" |
| 4. Code nang paunti-unti | I-code ang isang step, **i-run**, i-check, saka sunod. | "Gumagana na ba itong maliit na piraso?" |
| 5. Test | Subukan ang normal, empty/zero, negative, at malaking input. | "Saan ito pwedeng masira?" |
| 6. Linisin | Ayusin ang variable names, alisin ang duplicate code. | "Maiintindihan ba ito ng ibang tao?" |

### Ang 4 na building blocks ng lahat ng program
1. **Sequence** — sunod-sunod na utos.
2. **Selection** — `if / else` (pagdedesisyon).
3. **Repetition** — `loop` (pag-uulit).
4. **Abstraction** — `function` (pagbibigay ng pangalan sa isang grupo ng steps).

Halos lahat ng problem ay kombinasyon lang nito. Kapag na-stuck ka, itanong: *"Saan dito ang desisyon? Saan ang inuulit?"*

### Halimbawa: "Hanapin ang pinakamalaking number sa listahan"
**Pseudocode:**
```text
max = unang item
para sa bawat item sa listahan:
    kung item > max:
        max = item
ibalik ang max
```
**Sa {lang}:**
```{TAGS[lang]}
{example_code}
```

### Common patterns na paulit-ulit mong gagamitin
- **Accumulator** — `total = 0`, tapos sa loop `total = total + x` (sum, count, product).
- **Max/Min tracker** — tulad ng nasa taas.
- **Counter / frequency map** — bilangin kung ilang beses lumabas ang bawat item.
- **Flag** — `found = false` (sa Python: `False`), gawing `true` kapag may nahanap.
- **Two pointers** — isang index sa simula, isa sa dulo, palapitin (hal. palindrome check).
- **Divide the problem** — hatiin sa maliliit na functions.

### Kapag may error (debugging)
1. **Basahin ang error message** — sinasabi nito ang *line number* at uri ng error.
2. **Print debugging** — mag-print ng values sa gitna ng code para makita kung saan nag-iba sa inaasahan mo.
3. **Rubber duck** — ipaliwanag ang code line by line nang malakas. Madalas makikita mo ang mali habang nagpapaliwanag.
4. **Bawasan ang problem** — i-comment out ang parts hanggang mahanap kung aling line ang may problema.
5. Kung 30+ minutes ka nang stuck, magpahinga muna. Seryoso — gumagana ito.

> **Golden rule:** Mag-code araw-araw kahit 30 minutes. Mas mabuti ang consistent kaysa sa isang mahabang session kada linggo.
""")
