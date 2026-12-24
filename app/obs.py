"""Observability: one log line per request (with an id and the time it took) and simple counters for /metrics."""
import itertools
import json
import time

_ids = itertools.count(1)


class Metrics:
    def __init__(self):
        self.requests = 0; self.errors = 0; self.by_status = {}; self.slowest_ms = 0.0; self.lines = []

    def record(self, method, path, status, ms):
        self.requests += 1; self.errors += status >= 400; self.by_status[status] = self.by_status.get(status, 0) + 1
        self.slowest_ms = max(self.slowest_ms, ms)
        line = json.dumps({"id": next(_ids), "method": method, "path": path, "status": status, "ms": round(ms, 1)})
        self.lines.append(line)
        return line

    def as_dict(self):
        return {"requests": self.requests, "errors": self.errors, "by_status": {str(k): v for k, v in sorted(self.by_status.items())},
                "slowest_ms": round(self.slowest_ms, 1)}


def timer():
    t0 = time.perf_counter()
    return lambda: (time.perf_counter() - t0) * 1000
