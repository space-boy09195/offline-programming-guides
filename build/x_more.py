# Aggregates the new sections (NEW) and Tip/Watch-out boxes (TIPS) for every guide.
import more_web, more_core, more_sys, more2_a, more2_b, more3, more4, more5, more6

NEW, TIPS, EX = {}, {}, {}
for _m in (more_web, more_core, more_sys, more2_a, more2_b, more3, more4, more5, more6):
    for f, items in _m.NEW.items():
        NEW.setdefault(f, []).extend(items)
    for f, d in getattr(_m, "EX", {}).items():
        for title, exs in d.items():
            EX.setdefault(f, {}).setdefault(title, []).extend(exs)
    for f, d in _m.TIPS.items():
        for title, tips in d.items():
            TIPS.setdefault(f, {}).setdefault(title, []).extend(tips)

CSS = """
.callout{margin:14px 0;padding:10px 14px 4px;border:1px solid var(--line);border-left:4px solid var(--easy);border-radius:10px;background:var(--accent-soft)}
.callout.warn{border-left-color:#e5a50a;background:rgba(229,165,10,.08)}
.callout.why{border-left-color:#8b5cf6;background:rgba(139,92,246,.08)}
.callout .co-h{font-weight:700;font-size:13px;letter-spacing:.03em;margin-bottom:2px}
.callout p{margin:4px 0 8px}
"""
