"""The app (WSGI: the standard way Python web apps talk to a server). Every route, every check, one place."""
import json
import os
from urllib.parse import parse_qs

from app.auth import RateLimit, key_hash, key_ok
from app.check import validate
from app.core import FIELDS, TITLE, predict
from app.obs import Metrics, timer
from app.page import render
from app.store import Store

MAX_BODY = 10_000        # bytes; bigger requests get 413


def make_app(db_path=None, keys=None, per_minute=30, clock=None):
    """keys = API keys allowed to call POST /api/predict (default: the APP_KEY environment variable)."""
    store = Store(db_path or os.environ.get("APP_DB", "data/app.db"))
    raw_keys = keys if keys is not None else os.environ.get("APP_KEY", "").split(",")
    hashes = [key_hash(k) for k in raw_keys]; limit = RateLimit(per_minute, clock); metrics = Metrics()

    def send(start, status, body, ctype="application/json"):
        data = (json.dumps(body) if ctype == "application/json" else body).encode("utf-8")
        start(f"{status} {_REASON.get(status, 'OK')}", [("Content-Type", ctype + "; charset=utf-8"), ("Content-Length", str(len(data))),
                                                        ("X-Content-Type-Options", "nosniff")])
        return [data], status

    def route(env, start):
        method, path = env.get("REQUEST_METHOD", "GET"), env.get("PATH_INFO", "/")
        size = int(env.get("CONTENT_LENGTH") or 0)
        if size > MAX_BODY:
            return send(start, 413, {"error": f"body too big (max {MAX_BODY} bytes)"})
        body = env["wsgi.input"].read(size) if size else b""
        if path == "/health" and method == "GET":
            return send(start, 200, {"ok": True, "answers": store.count()})
        if path == "/metrics" and method == "GET":
            return send(start, 200, metrics.as_dict())
        if path == "/api/recent" and method == "GET":
            return send(start, 200, {"recent": store.recent(10)})
        if path == "/api/predict" and method == "POST":
            key = env.get("HTTP_X_API_KEY", "")
            if not key_ok(key, hashes):
                return send(start, 401, {"error": "send your API key in the X-API-Key header"})
            if not limit.allow(key_hash(key)):
                return send(start, 429, {"error": "too many calls, wait a minute"})
            try:
                raw = json.loads(body or b"null")
            except ValueError:
                return send(start, 400, {"error": "the body is not JSON"})
            clean, errs = validate(raw, FIELDS)
            if errs:
                return send(start, 400, {"errors": errs})
            out = predict(clean); out["id"] = store.save(clean, out)
            return send(start, 200, out)
        if path == "/" and method in ("GET", "POST"):
            if method == "POST":
                form = {k: v[0] for k, v in parse_qs(body.decode("utf-8", "replace")).items()}
                clean, errs = validate(form, FIELDS)
                ans = None
                if not errs:
                    ans = predict(clean); store.save(clean, ans)
                return send(start, 400 if errs else 200, render(TITLE, FIELDS, form, ans, errs, store.recent(10)), "text/html")
            return send(start, 200, render(TITLE, FIELDS, recent=store.recent(10)), "text/html")
        return send(start, 404, {"error": "no such page"})

    def app(env, start):
        done = timer()
        try:
            out, status = route(env, start)
        except Exception as e:
            out, status = send(start, 500, {"error": f"{type(e).__name__}: {e}"})
        metrics.record(env.get("REQUEST_METHOD", "GET"), env.get("PATH_INFO", "/"), status, done())
        return out

    app.metrics = metrics; app.store = store
    return app


_REASON = {200: "OK", 400: "Bad Request", 401: "Unauthorized", 404: "Not Found", 413: "Payload Too Large", 429: "Too Many Requests", 500: "Internal Server Error"}
