"""Tools for fixing: patch one exact piece of code, and run one user report in a fresh Python (so the fix is really loaded)."""
import importlib.util
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))


def patch(path, old, new):
    """Replace the buggy code (old) with the fix (new) in one file. Safe to run twice."""
    p = os.path.join(ROOT, path); s = open(p, encoding="utf-8").read()
    if new in s:
        return "already fixed"
    if old not in s:
        return "the code was changed by hand: fix it yourself, then run the report"
    open(p, "w", encoding="utf-8").write(s.replace(old, new, 1))
    try:   # drop the old compiled copy: a same-size edit in the same second could otherwise run the old code
        os.remove(importlib.util.cache_from_source(p))
    except OSError:
        pass
    return "fixed"


def report_ok(rid):
    """True when user report rid behaves right now (runs reports.py in a fresh Python)."""
    r = subprocess.run([sys.executable, os.path.join(ROOT, "reports.py"), rid], capture_output=True, text=True, cwd=ROOT)
    return r.returncode == 0
