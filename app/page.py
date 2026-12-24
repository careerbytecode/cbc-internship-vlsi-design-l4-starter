"""The page: a form, the answer and the last answers. Everything a user typed is escaped, so nobody can inject HTML."""
from html import escape

CSS = ("body{font-family:system-ui,sans-serif;margin:0;background:#f6f7fb;color:#111}main{max-width:720px;margin:auto;padding:16px}"
       "h1{font-size:22px}form{display:grid;gap:8px;background:#fff;padding:14px;border-radius:12px}label{display:grid;gap:4px;font-size:14px}"
       "input,select{padding:8px;border:1px solid #ccc;border-radius:8px;font-size:15px}button{padding:10px;border:0;border-radius:8px;background:#7B4DEB;color:#fff;font-size:15px}"
       ".ans{background:#fff;border-left:6px solid #16A34A;padding:12px;margin:12px 0;border-radius:8px}table{width:100%;border-collapse:collapse;background:#fff}"
       "td,th{padding:6px;border-bottom:1px solid #eee;text-align:left;font-size:13px}")


def field(name, f, value=""):
    v = escape(str(value), quote=True)
    if f["type"] == "choice":
        opts = "".join(f'<option{" selected" if str(c) == str(value) else ""}>{escape(str(c))}</option>' for c in f["choices"])
        return f'<label>{escape(name)}<select name="{escape(name)}">{opts}</select></label>'
    kind = "number" if f["type"] in ("int", "float") else "text"
    step = ' step="any"' if f["type"] == "float" else ""
    return f'<label>{escape(name)}<input name="{escape(name)}" type="{kind}"{step} value="{v}"></label>'


def render(title, fields, values=None, answer=None, errors=None, recent=()):
    values = values or {}
    parts = [f"<!doctype html><html lang=en><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'>"
             f"<title>{escape(title)}</title><style>{CSS}</style></head><body><main><h1>{escape(title)}</h1>"]
    if errors:
        parts.append('<div class="ans" style="border-color:#DC2626">' + "<br>".join(errors) + "</div>")
    if answer:
        parts.append(f'<div class="ans"><b>{escape(str(answer["label"]))}</b> (score {int(answer["score"])})<br>'
                     + "<br>".join(escape(w) for w in answer.get("why", [])) + "</div>")
    parts.append('<form method="post" action="/">' + "".join(field(n, f, values.get(n, "")) for n, f in fields.items()) + "<button>Check</button></form>")
    if recent:
        parts.append("<h2>Last answers</h2><table><tr><th>#</th><th>answer</th><th>score</th></tr>" + "".join(
            f"<tr><td>{r['id']}</td><td>{escape(str(r['output']['label']))}</td><td>{int(r['output']['score'])}</td></tr>" for r in recent) + "</table>")
    parts.append("<p><small>Made by a CareerByteCode intern. Practice data only.</small></p></main></body></html>")
    return "".join(parts)
