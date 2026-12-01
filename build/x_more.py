# Aggregates the new sections (NEW) and Tip/Watch-out boxes (TIPS) for every guide.
import more_web, more_core, more_sys

NEW, TIPS = {}, {}
for _m in (more_web, more_core, more_sys):
    NEW.update(_m.NEW)
    TIPS.update(_m.TIPS)

CSS = """
.callout{margin:14px 0;padding:10px 14px 4px;border:1px solid var(--line);border-left:4px solid var(--easy);border-radius:10px;background:var(--accent-soft)}
.callout.warn{border-left-color:#e5a50a;background:rgba(229,165,10,.08)}
.callout.why{border-left-color:#8b5cf6;background:rgba(139,92,246,.08)}
.callout .co-h{font-weight:700;font-size:13px;letter-spacing:.03em;margin-bottom:2px}
.callout p{margin:4px 0 8px}
"""
