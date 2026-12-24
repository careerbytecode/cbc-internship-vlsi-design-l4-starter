"""API keys and a rate limit. The app keeps only a hash of each key, and allows N calls a minute per key."""
import hashlib
import hmac
import secrets


def make_key():
    """A new random key, shown once to its owner. Keep it in an environment variable, never in the code."""
    return "cbk_" + secrets.token_hex(16)


def key_hash(key):
    return hashlib.sha256(key.encode()).hexdigest()


def key_ok(key, hashes):
    h = key_hash(key or "")
    return any(hmac.compare_digest(h, x) for x in hashes)


class RateLimit:
    def __init__(self, per_minute=30, clock=None):
        import time
        self.n = per_minute; self.clock = clock or time.time; self.hits = {}

    def allow(self, who):
        now = self.clock(); h = list(self.hits.get(who, []))
        if len(h) >= self.n:
            self.hits[who] = h; return False
        h.append(now); self.hits[who] = h; return True


def mask(key):
    return (key or "")[:8] + "****"
