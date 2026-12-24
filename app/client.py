"""A test client: call the app directly, no network, no server. Returns (status, headers, body text)."""
import io
import json


def call(app, method, path, body=None, headers=None, form=False):
    if body is None:
        data = b""
    elif form:
        from urllib.parse import urlencode
        data = urlencode(body).encode()
    else:
        data = (body if isinstance(body, (bytes, str)) else json.dumps(body))
        data = data.encode() if isinstance(data, str) else data
    env = {"REQUEST_METHOD": method, "PATH_INFO": path, "CONTENT_LENGTH": str(len(data)), "wsgi.input": io.BytesIO(data)}
    for k, v in (headers or {}).items():
        env["HTTP_" + k.upper().replace("-", "_")] = v
    got = {}

    def start(status, hdrs):
        got["status"] = int(status.split()[0]); got["headers"] = dict(hdrs)
    text = b"".join(app(env, start)).decode("utf-8")
    return got["status"], got["headers"], text


def js(text):
    return json.loads(text)
