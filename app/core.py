"""The core of the baud rate check: the clocks per bit (CPB) your Level 2 UART peripheral counts, and the timing error
of rounding it, in plain Python. No web code here."""
import random

import vlsi2_data as DD

from app.my_set import SET   # Day 1 writes app/my_set.py with your set number;      # your set number: the client
TITLE = "Baud rate check"
BAUDS = ["9600", "19200", "38400", "57600", "115200", "230400", "460800", "921600"]   # text, as a form sends it
FIELDS = {"clock_mhz": {"type": "int", "min": 1, "max": 500}, "baud": {"type": "choice", "choices": BAUDS}}


def predict(x):
    """x = clock_mhz and baud. Returns label, score (100 = no error, 0 = 5 percent or more) and the why."""
    clk = x["clock_mhz"] * 1_000_000; baud = int(x["baud"])
    cpb = max(1, round(clk / baud)); real = clk / cpb; err = abs(real - baud) / baud * 100
    label = "too far" if cpb < 4 or err > 3 else "marginal" if err > 1.5 else "ok"
    why = [f"set CPB = {cpb} (the counter of your uart_periph)", f"real rate {real:,.0f} baud, error {err:.2f} percent"]
    if cpb < 4:
        why.append("fewer than 4 clocks a bit: the receiver cannot find the middle of a bit")
    return {"label": label, "score": int(max(0, 100 - 20 * err)), "why": why}


def sample(s, k):
    """A real-looking question for set s: a board clock and a baud rate."""
    r = random.Random(5800 + 31 * s + k)
    return {"clock_mhz": r.choice([1, 4, 8, 12, 16, 25, 50, 100]), "baud": r.choice(BAUDS)}


CASES = [   # 8 cases the chip lead checked
    ({"clock_mhz": 50, "baud": "9600"}, "ok"), ({"clock_mhz": 100, "baud": "115200"}, "ok"),
    ({"clock_mhz": 48, "baud": "9600"}, "ok"), ({"clock_mhz": 25, "baud": "19200"}, "ok"),
    ({"clock_mhz": 1, "baud": "921600"}, "too far"), ({"clock_mhz": 2, "baud": "921600"}, "too far"),
    ({"clock_mhz": 1, "baud": "460800"}, "too far"), ({"clock_mhz": 1, "baud": "230400"}, "too far"),
]
