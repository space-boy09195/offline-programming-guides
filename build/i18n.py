"""Translation layer: prose segments (never code) are looked up by hash in tr/en_*.txt files."""
import glob, hashlib, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
LANG = "tl"                     # set by gen.py before rendering
TABLE = {}                      # hash -> english
MISSING = set()
FENCE = re.compile(r"(^```.*?^```[ \t]*$)", re.S | re.M)

def h(text):
    return hashlib.sha1(text.strip().encode()).hexdigest()[:12]

def segments(text):
    """Yield (is_code, chunk) parts of a markdown text."""
    pos = 0
    for m in FENCE.finditer(text):
        if m.start() > pos:
            yield False, text[pos:m.start()]
        yield True, m.group(0)
        pos = m.end()
    if pos < len(text):
        yield False, text[pos:]

def load():
    TABLE.clear()
    for f in glob.glob(os.path.join(HERE, "tr", "seg_*.json")):
        segs = json.load(open(f))
        en_file = f.replace("seg_", "en_").replace(".json", ".txt")
        if not os.path.exists(en_file):
            continue
        parts = re.split(r"^@@ *(\d+) *$", open(en_file, encoding="utf-8").read(), flags=re.M)
        for i in range(1, len(parts), 2):
            idx = int(parts[i])
            if idx < len(segs):
                TABLE[segs[idx]["hash"]] = parts[i + 1].strip("\n")

def T(text):
    """Translate a whole prose string (title or one prose chunk)."""
    if LANG == "tl" or not text or not text.strip():
        return text
    k = h(text)
    if k in TABLE:
        lead = text[:len(text) - len(text.lstrip())]
        trail = text[len(text.rstrip()):]
        return lead + TABLE[k] + trail
    MISSING.add(text.strip()[:80])
    return text

def TM(text):
    """Translate markdown that may contain code fences: only the prose parts."""
    if LANG == "tl":
        return text
    return "".join(chunk if is_code else T(chunk) for is_code, chunk in segments(text))

def L(tl, en):
    """Pick a UI string."""
    return en if LANG == "en" else tl
