# Batch 4: TypeScript tips
NEW = {}
TIPS = {
"typescript": {
 "Setup: Node, tsc at tsconfig": [("tip", "Laging naka-`\"strict\": true`. Sa simula parang mas maraming error, pero halos lahat sila ay totoong bug na nahuli nang maaga.",
   "Always keep `\"strict\": true`. It feels like more errors at first, but almost all of them are real bugs caught early.")],
 "Basic types at type annotations": [("why", "Ang layunin ng TypeScript ay hindi para lagyan ng type ang bawat linya. Hayaan itong manghula sa loob ng function, at isulat lang ang types sa \"hangganan\": parameters, return ng exported functions, at data mula sa labas.",
   "TypeScript's goal isn't to annotate every line. Let it infer inside functions, and write types only at the \"edges\": parameters, returns of exported functions, and outside data.")],
 "Union types at narrowing": [("tip", "Kapag may pulang guhit na \"possibly undefined\", huwag agad lagyan ng `!`. Itanong muna: ano ang dapat mangyari kapag wala talaga ito? Isulat ang check na iyon.",
   "When you see a red \"possibly undefined\", don't reach for `!` right away. First ask: what should happen when it's really missing? Then write that check.")],
 "Generics": [("tip", "Gumamit ng maikling pangalan (`T`, `K`, `V`) para sa simpleng generics, at malinaw na pangalan (`TItem`, `TResponse`) kapag marami o mahirap sundan.",
   "Use short names (`T`, `K`, `V`) for simple generics, and descriptive ones (`TItem`, `TResponse`) when there are several or they're hard to follow.")],
 "Async, Promises at types ng data mula sa labas": [("warn", "Ang `const data = await res.json() as User[]` ay hindi nagche-check ng kahit ano. Kapag nagbago ang API, tahimik itong masisira. I-validate ang data sa hangganan.",
   "`const data = await res.json() as User[]` checks nothing. If the API changes, it breaks silently. Validate data at the boundary.")],
},
"javascript": {
 "Objects at JSON": [("tip", "Kapag kumportable ka na sa JavaScript, subukan ang **TypeScript** guide: parehong code, pero nahuhuli ang mga typo at maling type bago pa tumakbo.",
   "Once you're comfortable with JavaScript, try the **TypeScript** guide: the same code, but typos and wrong types are caught before it runs.")],
},
}
