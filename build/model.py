"""Simple heat budget for six cases: knob left/right x big pot/small pot/no pot.

Inputs marked ASSUMED are not measured on this stove. Standard library only.
"""
import math
import random

INNER_D, OUTER_D = 9.0, 12.0      # in. Printed rings; matches a 9/12 in dual element
BIG_D, SMALL_D = 8.7, 5.6         # in. Pot bases, scaled from the photos
BIG_H, SMALL_H = 4.5, 3.0         # in. ASSUMED wall heights
W_INNER, W_BOTH = 1700, 2700      # W. ASSUMED: ratings of a 9/12 in Frigidaire/Kenmore part

# Fraction of rated watts under the pan that ends up in pan + water.
# Frontier Energy (2019): 12 lb and 5 lb of water give 0.62 and 0.51 of rated watts.
ETA = (0.50, 0.60, 0.70)          # low, middle, high
ABSORB = (0.0, 0.35, 0.80)        # ASSUMED share of heat hitting the pot wall that sticks

CUPS3, TWO_L = 0.71, 2.0          # litres
DT = 80                           # K, 20 to 100 C
POT_J_K = {"big": 700, "small": 300}  # J/K, ASSUMED (about 1.4 kg and 0.6 kg of steel)


def area(d):
    return math.pi * d * d / 4


def wall_view(r1, r2, pot_r, pot_h, n=40000):
    """Share of diffuse rays leaving a glowing ring (r1..r2) that hit the pot wall."""
    rng = random.Random(1)
    hits = 0
    for _ in range(n):
        x = math.sqrt(rng.uniform(r1 * r1, r2 * r2))
        s = math.sqrt(rng.random())
        phi = rng.uniform(0, 2 * math.pi)
        dx, dy, dz = s * math.cos(phi), s * math.sin(phi), math.sqrt(1 - s * s)
        a, b, c = dx * dx + dy * dy, 2 * x * dx, x * x - pot_r ** 2
        disc = b * b - 4 * a * c
        if disc <= 0:
            continue
        t = (-b - math.sqrt(disc)) / (2 * a)
        if t > 0 and t * dz <= pot_h:
            hits += 1
    return hits / n


def cases():
    q_in = W_INNER / area(INNER_D)
    q_out = (W_BOTH - W_INNER) / (area(OUTER_D) - area(INNER_D))
    out = {}
    for pot, d, h in (("big", BIG_D, BIG_H), ("small", SMALL_D, SMALL_H), ("none", 0, 0)):
        for knob in ("left", "right"):
            zone = INNER_D if knob == "left" else OUTER_D
            rated = W_INNER if knob == "left" else W_BOTH
            covered = area(d) * q_in
            r = {"rated": rated, "exposed_in2": area(zone) - area(d),
                 "covered_pct": 100 * area(d) / area(zone),
                 "exposed_w": rated - covered}
            if d:
                f_in = wall_view(d / 2, INNER_D / 2, d / 2, h)
                f_out = wall_view(INNER_D / 2, OUTER_D / 2, d / 2, h)
                spill = (W_INNER - covered) * f_in
                if knob == "right":
                    spill += (W_BOTH - W_INNER) * f_out
                r["view_outer"] = f_out
                r["to_pot"] = [e * covered + a * spill for e, a in zip(ETA, ABSORB)]
                for name, litres in (("t_3cups", CUPS3), ("t_2l", TWO_L)):
                    joules = (litres * 4186 + POT_J_K[pot]) * DT
                    r[name] = [joules / w / 60 for w in r["to_pot"]]
            else:
                r["to_pot"] = [0, 0, 0]
            out[pot, knob] = r
    return out


def gain(pot):
    """Speed-up from turning right, as low / middle / high percent."""
    c = cases()
    left, right = c[pot, "left"], c[pot, "right"]
    lo = 0.0
    mid = right["to_pot"][1] / left["to_pot"][1] - 1
    covered = left["rated"] - left["exposed_w"]
    extra = 1000 * right["view_outer"] * ABSORB[2]
    hi = extra / (ETA[0] * covered)
    return [100 * v for v in (lo, mid, hi)]


if __name__ == "__main__":
    print("W/in2 inner, outer:", W_INNER / area(9), 1000 / (area(12) - area(9)))
    for k, v in cases().items():
        print(k, {a: ([round(x, 2) for x in b] if isinstance(b, list) else round(b, 2)) for a, b in v.items()})
    print("gain big", gain("big"), "small", gain("small"))
