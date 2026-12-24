"""Run the app for real on your laptop or a free host: python -m app.serve (PORT and APP_KEY come from the environment)."""
import os
from wsgiref.simple_server import WSGIRequestHandler, make_server

from app.web import make_app


class Quiet(WSGIRequestHandler):
    def log_message(self, *args):          # the app logs every request itself (Day 7)
        pass


def server(port=None, **kw):
    port = int(port if port is not None else os.environ.get("PORT", "8000"))
    return make_server("0.0.0.0", port, make_app(**kw), handler_class=Quiet)


if __name__ == "__main__":
    if not os.environ.get("APP_KEY"):
        print("Set APP_KEY first (Day 6 made one), for example: APP_KEY=cbk_... python -m app.serve")
    os.makedirs("data", exist_ok=True)
    s = server(); print(f"Open http://localhost:{s.server_port}/  (Ctrl+C stops it)"); s.serve_forever()
