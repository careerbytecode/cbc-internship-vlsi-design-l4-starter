"""Practice chip of the VLSI Digital Design & Verification internship, Level 2 Explorer (CareerByteCode). You write Verilog
designs and testbenches; they run unchanged on https://www.edaplayground.com (free, in the browser: pick Icarus Verilog) and
on the free Icarus Verilog simulator (Codespaces: sudo apt-get install -y iverilog; Colab: !apt-get -qq install -y iverilog).
This small Python helper (plain Python 3) writes your set's test data, runs the simulator and checks the answers against a
model in Python. Every set (1-20) is its own client and its own small peripheral chip (a UART with registers and a FIFO)."""
import os, random, shutil, subprocess, sys

CLIENTS = ["Fresh Mart", "Kumar Mobiles", "Green Leaf Cafe", "Sri Textiles", "Book Nook", "Spark Labs", "Glow Salon",
           "Fit Zone", "Paws Care", "Toy Planet", "Sweet Spot", "Print Hub", "Cycle World", "Herbal Care", "Pizza Hub",
           "Shoe Box", "Craft Studio", "Tech Fix", "Flower Bay", "Metro Rail"]
CITIES = ["Chennai", "Madurai", "Bengaluru", "Coimbatore", "Pune", "Hyderabad", "Kochi", "Mumbai", "Delhi", "Jaipur",
          "Lucknow", "Kolkata", "Ahmedabad", "Mysuru", "Trichy", "Chandigarh", "Indore", "Goa", "Vizag", "Puducherry"]


def shop(s):
    s = max(1, min(20, int(s)))
    return {"set": s, "biz": CLIENTS[s - 1], "city": CITIES[s - 1], "kind": "client that needs a small peripheral chip"}


def width(s):
    return 4 + int(s) % 5                     # day 1 adder width: 4 to 8 bits


def clks_per_bit(s):
    return 4 + int(s) % 5                     # UART clocks per bit (small, so simulation is quick)


def message(s):
    """Bytes the chip sends and receives: the client name, at most 12 characters."""
    return shop(s)["biz"][:12]


def alu_ref(op, a, b):
    """The 8-bit ALU of day 2: returns (y, carry, zero, overflow)."""
    if op == 0:
        t = a + b; y = t & 0xFF; c = t >> 8; v = int(((a ^ y) & (b ^ y) & 0x80) != 0)
    elif op == 1:
        t = a - b; y = t & 0xFF; c = int(a < b); v = int(((a ^ b) & (a ^ y) & 0x80) != 0)
    elif op == 2:
        y, c, v = a & b, 0, 0
    elif op == 3:
        y, c, v = a | b, 0, 0
    elif op == 4:
        y, c, v = a ^ b, 0, 0
    elif op == 5:
        y, c, v = (a << 1) & 0xFF, a >> 7, 0
    elif op == 6:
        y, c, v = a >> 1, a & 1, 0
    else:
        y, c, v = int(a < b), 0, 0
    return y, c, int(y == 0), v


def ops(s, n=200, seed=0):
    """A list of (push, pop, data) steps for the FIFO of day 4 (both may happen in the same clock)."""
    r = random.Random(9100 + int(s) * 10 + seed); out = []
    for i in range(n):
        phase = (i // 40) % 3                  # bursts: mostly push, mostly pop, mixed
        p = r.random() < (0.8, 0.2, 0.5)[phase]; q = r.random() < (0.2, 0.8, 0.5)[phase]
        out.append((int(p), int(q), r.randint(0, 255)))
    return out


def fifo_ref(steps, depth=8):
    """What a FIFO of `depth` must do: pops that happened, drops on push-when-full, refusals on pop-when-empty."""
    q, popped, drop, under, maxc = [], [], 0, 0, 0
    for p, g, d in steps:
        can_pop = g and len(q) > 0
        can_push = p and (len(q) < depth or can_pop)
        if g and not q:
            under += 1
        if p and not can_push:
            drop += 1
        if can_pop:
            popped.append(q.pop(0))
        if can_push:
            q.append(d)
        maxc = max(maxc, len(q))
    return popped, drop, under, maxc


def write_hex(path, values, digits=2):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w") as f:
        f.write("\n".join(format(v, f"0{digits}x") for v in values) + "\n")


def sim(files, defines=None, timeout=180):
    """Compile Verilog files with Icarus (iverilog -g2012) and run them (vvp). Returns (the $display lines, warnings)."""
    if not shutil.which("iverilog"):
        sys.exit("No Icarus Verilog found: in Codespaces run sudo apt-get install -y iverilog, in Colab !apt-get -qq install -y iverilog, or use EDA Playground.")
    os.makedirs("build", exist_ok=True)
    d = [f"-D{k}={v}" for k, v in (defines or {}).items()]
    c = subprocess.run(["iverilog", "-g2012", "-Wall", "-Wno-timescale", "-o", "build/sim.vvp"] + d + list(files), capture_output=True, text=True)
    if c.returncode != 0:
        print(c.stderr.strip()[:3000]); sys.exit("Fix the Verilog error above (EDA Playground shows the same line), then run again.")
    p = subprocess.run(["vvp", "-n", "build/sim.vvp"], capture_output=True, text=True, timeout=timeout)
    lines = [l for l in p.stdout.splitlines() if not l.startswith("VCD info") and "$finish" not in l]
    if p.returncode != 0:
        print("\n".join(lines[-40:])); sys.exit(f"The simulation stopped with an error (exit {p.returncode}).")
    return lines, c.stderr.strip()


def kv(lines):
    """key=value lines from your testbench, as a dict (other lines are printed as they are)."""
    out = {}
    for l in lines:
        if "=" in l and " " not in l.strip():
            k, v = l.strip().split("=", 1); out[k] = v
        else:
            print(l)
    return out


def check(got, want):
    ok = 0
    for k, w in want.items():
        g = got.get(k); good = str(g) == str(w); ok += good
        print(f"  {'OK  ' if good else 'FIX '} {k} = {g}" + ("" if good else f"   (expected {w})"))
    return ok
