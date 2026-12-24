"""The 10 reports users sent about the Level 3 app. Each check returns True when the app behaves right.
Run all: python reports.py   One: python reports.py B3   (exit code 0 = behaves right)."""
import os
import sys
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
os.chdir(ROOT)
import app.web as W
from app.auth import RateLimit, make_key
from app.check import validate
from app.client import call
from app.core import FIELDS, sample
from app.my_set import SET
from app.obs import Metrics
from app.store import Store


def fresh(path):
    os.makedirs("data", exist_ok=True)
    if os.path.exists(path):
        os.remove(path)
    return path


def r_type():                # B1: a list or true/false must be refused
    x = sample(SET, 0)
    pick = [n for n, f in FIELDS.items() if f["type"] == "str"]
    if pick:
        return bool(validate(dict(x, **{pick[0]: [1, 2]}), FIELDS)[1])
    pick = [n for n, f in FIELDS.items() if f["type"] in ("int", "float") and f["min"] <= 1 <= f["max"]]
    return bool(validate(dict(x, **{pick[0]: True}), FIELDS)[1])


def r_page():                # B2: whatever a user typed (even a field name) is shown as text
    app = W.make_app(fresh("data/rep.db"), keys=[make_key()])
    form = dict(sample(SET, 1), **{"<b>x</b>": "1"})
    return "<b>x</b>" not in call(app, "POST", "/", form, form=True)[2]


def r_nokey():               # B3: no APP_KEY set must never mean "no key needed"
    old = os.environ.pop("APP_KEY", None); os.environ["APP_KEY"] = ""
    try:
        app = W.make_app(fresh("data/rep.db"))
        return call(app, "POST", "/api/predict", sample(SET, 2))[0] == 401
    finally:
        os.environ.pop("APP_KEY", None)
        if old is not None:
            os.environ["APP_KEY"] = old


def r_window():              # B4: the limit is per minute: a minute later the key works again
    t = [0.0]; rl = RateLimit(3, clock=lambda: t[0])
    first = [rl.allow("k") for _ in range(4)]
    t[0] = 61.0
    return first == [True, True, True, False] and rl.allow("k")


def r_sql():                 # B5: a label with a quote is just text, never SQL
    st = Store(fresh("data/rep.db")); x = sample(SET, 3)
    st.save(x, {"label": "a", "score": 0}); st.save(x, {"label": "b", "score": 0})
    return st.count("x' OR '1'='1") == 0 and st.count("a") == 1


def r_newest():              # B6: Last answers = the newest first
    st = Store(fresh("data/rep.db")); x = sample(SET, 4)
    for k in range(3):
        st.save(x, {"label": str(k), "score": 0})
    return st.recent(1)[0]["id"] == 3


def r_errors():              # B7: only 5xx are server errors
    m = Metrics(); m.record("GET", "/nope", 404, 1.0); m.record("POST", "/api/predict", 400, 1.0)
    return m.as_dict()["errors"] == 0


def r_leak():                # B8: a crash shows a plain message, never the error text
    key = make_key(); app = W.make_app(fresh("data/rep.db"), keys=[key]); real = W.predict

    def boom(x):
        raise RuntimeError("db password hunter2 at /srv/app/data")
    W.predict = boom
    try:
        status, _, text = call(app, "POST", "/api/predict", sample(SET, 5), {"X-API-Key": key})
    finally:
        W.predict = real
    return status == 500 and "hunter2" not in text and "RuntimeError" not in text


def r_limit():               # N1: the 31st call in a minute gets 429 (that is the rule, not a bug)
    key = make_key(); app = W.make_app(fresh("data/rep.db"), keys=[key]); x = sample(SET, 6)
    got = [call(app, "POST", "/api/predict", x, {"X-API-Key": key})[0] for _ in range(31)]
    return got[29] == 200 and got[30] == 429


def r_big():                 # N2: a body over 10,000 bytes gets 413 (that is the rule, not a bug)
    key = make_key(); app = W.make_app(fresh("data/rep.db"), keys=[key])
    return call(app, "POST", "/api/predict", "x" * 20000, {"X-API-Key": key})[0] == 413


REPORTS = [  # (id, what the user wrote, check, is it a real bug?)
    ("B1", "I sent a list (or true) as a field and it was accepted", r_type, True),
    ("B2", "A field named <b>x</b> showed bold text on the page", r_page, True),
    ("B3", "Our test server had no APP_KEY and a call without a key got 200", r_nokey, True),
    ("B4", "After 30 calls my key stayed blocked, even an hour later", r_window, True),
    ("B5", "The count for a label with a quote in it gave every row", r_sql, True),
    ("B6", "Last answers shows the oldest answers, not the newest", r_newest, True),
    ("B7", "/metrics says server errors but the server never failed", r_errors, True),
    ("B8", "A crash showed an error with a password in it", r_leak, True),
    ("N1", "My 31st call in one minute got 429", r_limit, False),
    ("N2", "I sent 20,000 bytes and got 413", r_big, False),
]


def run(rid):
    for i, _, fn, _ in REPORTS:
        if i == rid:
            try:
                return bool(fn())
            except Exception:
                return False
    raise SystemExit(f"no report {rid}")


if __name__ == "__main__":
    ids = sys.argv[1:] or [r[0] for r in REPORTS]
    res = {i: run(i) for i in ids}
    for i in ids:
        print(("OK   " if res[i] else "BUG  ") + i)
    sys.exit(0 if all(res.values()) else 1)
