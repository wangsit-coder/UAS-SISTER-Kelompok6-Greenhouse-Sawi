# Data SINTETIS 2 jam (seed tetap), diputar ulang ke empat varian kontroler
import csv, math, random, statistics
import matplotlib.pyplot as plt

random.seed(42)
truth = [82.5 + 12 * math.sin(2 * math.pi * i * 2 / 1800) for i in range(3600)]
raw = [min(100, max(0, x + random.gauss(0, 2) + (random.choice((-25, 25)) if random.random() < 0.02 else 0))) for x in truth]
filt = [statistics.mean(raw[max(0, i - 9):i + 1]) for i in range(len(raw))]

def switches(data, low, high):
    pump, n = False, 0
    for v in data:
        new = True if v < low else False if v >= high else pump
        n += new != pump
        pump = new
    return n

rows = [(name, switches(d, lo, hi) / 2, statistics.pstdev(a - b for a, b in zip(d, truth)))
        for name, d, lo, hi in (("tunggal", raw, 82.5, 82.5), ("tunggal+filter", filt, 82.5, 82.5),
                                ("hysteresis", raw, 75, 90), ("hysteresis+filter", filt, 75, 90))]
with open("data/e1_raw.csv", "w", newline="") as f:
    csv.writer(f).writerows([("asli", "mentah", "filter")] + list(zip(truth, raw, filt)))
with open("data/e1_hasil.csv", "w", newline="") as f:
    csv.writer(f).writerows([("varian", "switching_per_jam", "std_galat")] + rows)
for r in rows:
    print(r)
plt.bar([r[0] for r in rows], [r[1] for r in rows])
plt.ylabel("Switching per jam")
plt.tight_layout()
plt.savefig("data/e1_switching.png", dpi=200)