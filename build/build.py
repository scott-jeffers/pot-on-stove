"""Build site/index.html and analysis.md. Usage: python3 build/build.py (standard library only)."""
import html
import math
import os

from content import CLAIMS, SOURCES
from model import cases, gain

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SITE = "https://scott-jeffers.github.io/pot-on-stove/"
RAW = "https://raw.githubusercontent.com/scott-jeffers/pot-on-stove/main/analysis.md"
C = cases()
NUM = {k: i + 1 for i, k in enumerate(SOURCES)}
POTS = [("big", "Big pot"), ("small", "Small pot"), ("none", "No pot")]
KNOBS = [("left", "Left: inner ring"), ("right", "Right: both rings")]

GOOD, HOT = "#2fd3c6", "#ff6a3d"

# ---------- photo geometry ----------
# Camera fits: pitch, roll, ring centre x/y, outer radius (camera height = 1), photo size, crop offset
CAM = {
    "big": ((0.804, 0.028, -0.072, 0.913, 0.434), (2000, 1500), (300, 400)),
    "small": ((0.586, -0.027, -0.076, 1.184, 0.479), (2000, 1500), (400, 540)),
    "none": ((0.875, 0.033, 0.014, 1.105, 0.509), (1500, 2000), (180, 470)),
}
FOCAL, INNER_RATIO = 1387, 0.778
SILHOUETTE = {
    "big": "M468 657 A407 222 0 0 1 1282 657 L1238 850 L1212 985 C1190 1060 1080 1156 885 1156 C700 1154 612 1050 585 975 L530 835 Z",
    "small": "M678 773 A246 146 0 0 1 1170 773 L1150 890 L1126 972 C1105 1040 1000 1076 905 1076 C810 1072 735 1020 722 965 L700 880 Z",
}


def ring(photo, ratio):
    (pitch, roll, x0, y0, r), (w, h), (ox, oy) = CAM[photo]
    cp, sp, cr, sr = math.cos(pitch), math.sin(pitch), math.cos(roll), math.sin(roll)
    pts = []
    for i in range(72):
        a = 2 * math.pi * i / 72
        x, y = x0 + r * ratio * math.cos(a), y0 + r * ratio * math.sin(a)
        down = -sp * y + cp
        depth = cp * y + sp
        u, v = cr * x + sr * down, -sr * x + cr * down
        pts.append(f"{FOCAL * u / depth + w / 2 - ox:.0f} {FOCAL * v / depth + h / 2 - oy:.0f}")
    return "M" + "L".join(pts) + "Z"


def arrow(x1, y1, x2, y2, width, color, wavy=False):
    """A tapered arrow; `width` is the shaft width, which carries the watts."""
    ang = math.atan2(y2 - y1, x2 - x1)
    head = max(width * 1.25, 16)
    bx, by = x2 - head * math.cos(ang), y2 - head * math.sin(ang)
    nx, ny = -math.sin(ang), math.cos(ang)
    hw = max(width * 1.05, 13)
    tip = f"M{x2:.0f} {y2:.0f}L{bx + nx * hw:.0f} {by + ny * hw:.0f}L{bx - nx * hw:.0f} {by - ny * hw:.0f}Z"
    if wavy:
        ln = math.hypot(bx - x1, by - y1)
        amp = 9
        q = [(x1 + (bx - x1) * t + nx * s * amp, y1 + (by - y1) * t + ny * s * amp) for t, s in ((.25, 1), (.75, -1))]
        d = f"M{x1:.0f} {y1:.0f}C{q[0][0]:.0f} {q[0][1]:.0f} {q[1][0]:.0f} {q[1][1]:.0f} {bx:.0f} {by:.0f}" if ln else ""
    else:
        d = f"M{x1:.0f} {y1:.0f}L{bx:.0f} {by:.0f}"
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width:.1f}"/><path d="{tip}" fill="{color}"/>'


def label(x, y, text, color="#fff", anchor="middle", size=46):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}" class="lab">{html.escape(text)}</text>'


def watts(v):
    """Round to 10 W; the model is not better than that."""
    return f"{round(v, -1):,.0f}"


uid = 0


def photo(pot, knob, goal):
    """One annotated photo. goal: speed, safety, wear or fit."""
    global uid
    uid += 1
    ox, oy = CAM[pot][2]
    r = C[pot, knob]
    sil = f'<path transform="translate({-ox} {-oy})" d="{SILHOUETTE[pot]}" fill="#000"/>' if pot in SILHOUETTE else ""
    inner, outer = ring(pot, INNER_RATIO), ring(pot, 1)
    lit = outer if knob == "right" else inner
    body = [f'<mask id="m{uid}"><rect width="1160" height="870" fill="#fff"/>{sil}</mask>',
            f'<image href="img/{pot}.jpg" width="1160" height="870"/>']
    g = []
    if goal == "fit":
        g += [f'<path d="{outer}" fill="none" stroke="#ffd166" stroke-width="7"/>',
              f'<path d="{inner}" fill="none" stroke="#fff" stroke-width="7" stroke-dasharray="22 14"/>']
    else:
        op = {"speed": .34, "safety": .62, "wear": .4}[goal]
        color = "#c77dff" if goal == "wear" else HOT
        g.append(f'<path d="{lit}" fill="{color}" fill-opacity="{op}" stroke="{color}" stroke-width="6"/>')
        if knob == "right":
            g.append(f'<path d="{inner}" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="4" stroke-dasharray="16 12"/>')
    body.append(f'<g mask="url(#m{uid})">{"".join(g)}</g>')
    cx = {"big": 580, "small": 520, "none": 568}[pot]
    alt = ""
    if goal == "fit":
        d = {"big": "8.7 in pot", "small": "5.6 in pot", "none": "Bare rings"}[pot]
        body += [label(cx, {"big": 560, "small": 440, "none": 400}[pot], d),
                 label(40, 830, "dashed: 9 in", "#fff", "start"), label(1120, 830, "solid: 12 in", "#ffd166", "end")]
        alt = f"{d} with the 9 inch inner ring and 12 inch outer ring drawn on"
    elif goal == "speed":
        w = r["to_pot"][1]
        if pot != "none":
            n, base, top = (3, 690, 330) if pot == "big" else (2, 500, 300)
            gap = 150 if pot == "big" else 130
            for i in range(n):
                x = cx + (i - (n - 1) / 2) * gap
                body.append(arrow(x, base, x, top, w * .11 / n, GOOD))
            body.append(label(cx, base + 62 if pot == "big" else 105, f"{watts(w)} W into the pot", GOOD, size=50))
        else:
            body.append(label(cx, 420, "0 W into water", GOOD, size=54))
        width = r["exposed_w"] * .05 / 2
        if r["exposed_w"] > 0:
            xs = {("big", "left"): (165, 1010), ("big", "right"): (150, 1050),
                  ("small", "left"): (235, 800), ("small", "right"): (150, 900),
                  ("none", "left"): (300, 840), ("none", "right"): (180, 960)}[pot, knob]
            y = {"big": 640, "small": 560, "none": 640}[pot]
            for x, dx in zip(xs, (-45, 45)):
                body.append(arrow(x, y, x + dx, y - 190, max(width, 7), HOT, True))
        body.append(label(580, 840, f"{watts(r['exposed_w'])} W under bare glass", "#ffb59c"))
        alt = f"about {w:.0f} watts into the pot, {r['exposed_w']:.0f} watts under bare glass"
    elif goal == "safety":
        a = r["exposed_in2"]
        body += [label(580, 840, f"{a:.0f} sq in of bare hot glass", "#ffb59c", size=52)]
        if (pot, knob) == ("small", "right"):
            body += [f'<path d="M830 175 L1155 150" stroke="#ffd166" stroke-width="10" stroke-dasharray="20 12"/>',
                     label(1140, 285, "grip over hot ring", "#ffd166", "end", 42)]
        if pot == "none":
            body.append(label(cx, 420, "Nothing covers it", size=54))
        alt = f"about {a:.0f} square inches of bare hot glass"
    else:
        cyc = {"big": ("few on/off cycles", "more bare glass"), "small": ("more on/off cycles", "more on/off cycles"),
               "none": ("constant cycling", "constant cycling")}[pot][knob == "right"]
        coil = "outer coil resting" if knob == "left" else "both coils wearing"
        body += [label(580, 775, cyc, "#e6c8ff"), label(580, 840, coil, "#fff" if knob == "right" else "#9df0e8")]
        alt = f"{cyc}, {coil}"
    names = dict(POTS)
    return (f'<svg viewBox="0 0 1160 870" role="img" aria-label="{names[pot]}, knob {knob}: {alt}">{"".join(body)}</svg>')


# ---------- cutaway heat-flow diagrams ----------
def cutaway(pot, knob):
    s, mid, glass = 42, 360, 318
    r = C[pot, knob]
    w = r["to_pot"][1]
    lost = r["rated"] - w
    under = r["rated"] - r["exposed_w"] - w
    o = ['<rect width="720" height="470" fill="#101a24"/>']
    lit_r = 4.5 if knob == "left" else 6
    # coils
    for i in range(-11, 12):
        x = i * .52
        if abs(x) > 5.9:
            continue
        on = abs(x) <= lit_r
        o.append(f'<circle cx="{mid + x * s:.0f}" cy="{glass + 44}" r="8" fill="{"#ff8a3d" if on else "#33424f"}"/>')
    o.append(f'<rect x="60" y="{glass}" width="600" height="16" rx="2" fill="#8fa3b3"/>')
    o.append(f'<rect x="{mid - lit_r * s}" y="{glass}" width="{2 * lit_r * s}" height="16" fill="{HOT}"/>')
    half = {"big": 4.35, "small": 2.8, "none": 0}[pot] * s
    h = {"big": 4.5, "small": 3.0, "none": 0}[pot] * s
    if pot != "none":
        top = glass - h
        o.append(f'<rect x="{mid - half + 6}" y="{top + h * .28:.0f}" width="{2 * half - 12:.0f}" height="{h * .72 - 8:.0f}" fill="#1f6f86"/>')
        o.append(f'<path d="M{mid - half + 4} {top}V{glass - 5}H{mid + half - 4}V{top}" fill="none" stroke="#dfe7ec" stroke-width="9"/>')
        n = 3 if pot == "big" else 2
        gap = 95
        for i in range(n):
            x = mid + (i - (n - 1) / 2) * gap
            o.append(arrow(x, glass + 28, x, glass - h * .52, w * .075 / n, GOOD))
        o.append(f'<text x="{mid}" y="{top - 16:.0f}" text-anchor="middle" fill="{GOOD}" class="cut">{watts(w)} W into pot</text>')
        inner = half
    else:
        inner = 0
        o.append(f'<text x="{mid}" y="80" text-anchor="middle" fill="{GOOD}" class="cut">0 W into water</text>')
    # bare-glass losses: arrow width carries watts
    each = r["exposed_w"] / 2 * .05
    x = (inner + lit_r * s) / 2
    if pot == "none":
        for dx in (-.66, -.22, .22, .66):
            o.append(arrow(mid + dx * lit_r * s, glass - 4, mid + dx * lit_r * s, glass - 160, each / 2, HOT, True))
    else:
        for sign in (-1, 1):
            o.append(arrow(mid + sign * max(x, half + 14), glass - 4, mid + sign * max(x + 18, half + 34), glass - 145, max(each, 5), HOT, True))
    # losses under and inside the glass
    if under > 0:
        for sign in (-1, 1):
            o.append(arrow(mid + sign * 60, glass + 62, mid + sign * 60, glass + 108, under / 2 * .05, "#ffb347"))
        o.append(f'<text x="{mid}" y="{glass + 140}" text-anchor="middle" fill="#ffb347" class="cut">{watts(under)} W other losses</text>')
    o.append(f'<text x="26" y="40" fill="#ff9d7d" class="cut">{watts(r["exposed_w"])} W</text><text x="26" y="70" fill="#ff9d7d" class="cut2">under bare glass</text>')
    share = 100 * w / r["rated"]
    name = f"{dict(POTS)[pot]}, knob {knob}"
    return (f'<figure><h4>{dict(POTS)[pot]} <span class="knob {knob}">{knob}</span></h4>'
            f'<svg viewBox="0 0 720 470" role="img" aria-label="Side view. {name}: about {w:.0f} of {r["rated"]} watts reach the pot">{"".join(o)}</svg>'
            f'<div class="split" aria-hidden="true"><i style="width:{share:.0f}%"></i></div>'
            f'<figcaption><b>{share:.0f}%</b> of {r["rated"]:,} rated watts reaches the pot.</figcaption></figure>')


PHOTOS = [("big", "Big pot on the burner"), ("small", "Small pot on the burner"), ("none", "Bare burner"), ("knob-left", "Knob turned left"), ("knob-right", "Knob turned right")]


# ---------- text helpers ----------
def refs(keys):
    return "".join(f'<a class="ref" href="#s{NUM[k]}">{NUM[k]}</a>' for k in keys)


def claims(section):
    out = []
    for grade, text, why, keys in CLAIMS[section]:
        src = refs(keys) or '<span class="own">our own estimate or photo reading</span>'
        out.append(f'<li class="claim {grade.lower()}"><span class="grade">{grade}</span><p class="what">{html.escape(text)}</p>'
                   f'<p class="why">{html.escape(why)}</p><p class="src">Sources: {src}</p></li>')
    return f'<ul class="claims">{"".join(out)}</ul>'


def mins(v):
    return f"{v:.0f}"


CAPTION = {
    ("safety", "big", "left"): ("Best", "The pot hides almost all of the lit ring."),
    ("safety", "big", "right"): ("Worse", "A 1.6 inch band of hot glass surrounds the pot."),
    ("safety", "small", "left"): ("Fair", "A wide band of hot glass is still exposed."),
    ("safety", "small", "right"): ("Poor", "Most of the lit area is bare, and the grip sits over it."),
    ("safety", "none", "left"): ("Avoid", "The whole inner ring is a bare burn hazard."),
    ("safety", "none", "right"): ("Worst", "The largest bare hot area this burner can make."),
    ("wear", "big", "left"): ("Best", "The pot soaks up heat across the ring, and the outer coil stays off."),
    ("wear", "big", "right"): ("Slightly worse", "The outer coil runs under bare glass for little benefit."),
    ("wear", "small", "left"): ("Fair", "Bare glass inside the ring trips the limiter more often."),
    ("wear", "small", "right"): ("Poor", "More bare glass, plus hours on the outer coil."),
    ("wear", "none", "left"): ("Avoid", "Only the limiter holds the glass temperature down."),
    ("wear", "none", "right"): ("Worst", "Both coils heat bare glass with nothing to absorb it."),
}


def speed_caption(pot, knob):
    r = C[pot, knob]
    if pot == "none":
        return "Never boils", "There is no water, so all of the heat goes into the glass and the room."
    hi, mid, lo = r["t_3cups"]
    tag = {("big", "right"): "Fastest, barely", ("big", "left"): "Nearly tied", ("small", "right"): "Slow", ("small", "left"): "Slowest"}[pot, knob]
    return tag, f"About {mid:.1f} minutes for 3 cups. Likely range {mins(lo)} to {mins(hi)}."


def goal_grid(goal):
    out = []
    for pot, pname in POTS:
        cards = []
        for knob, kname in KNOBS:
            tag, text = speed_caption(pot, knob) if goal == "speed" else CAPTION[goal, pot, knob]
            cards.append(f'<figure>{photo(pot, knob, goal)}<figcaption><span class="knob {knob}">{kname}</span>'
                         f'<b>{tag}.</b> {text}</figcaption></figure>')
        out.append(f'<h3>{pname}</h3><div class="pair">{"".join(cards)}</div>')
    return "".join(out)


def time_chart():
    rows, top = [], 14
    for pot, knob in (("big", "right"), ("big", "left"), ("small", "right"), ("small", "left")):
        hi, mid, lo = C[pot, knob]["t_3cups"]
        rows.append(f'<div class="row"><span>{dict(POTS)[pot]}, {knob}</span><em>{mid:.1f} min</em><div class="track">'
                    f'<i style="left:{100 * lo / top:.1f}%;width:{100 * (hi - lo) / top:.1f}%"></i>'
                    f'<b style="left:{100 * mid / top:.1f}%"></b></div></div>')
    return ('<figure class="chart"><h4>Minutes to boil 3 cups on Hi</h4>' + "".join(rows) +
            '<figcaption>The line is our middle estimate and the bar is the likely range. Both assume a warm element, no lid '
            'and a limiter that does not cut in. The left and right ranges overlap almost completely, so the knob is nearly a tie.</figcaption></figure>')


def score_table():
    rows = [("Big pot, left", "2nd, close", "Best", "Best"), ("Big pot, right", "1st, barely", "Worse", "Slightly worse"),
            ("Small pot, left", "4th", "Fair", "Fair"), ("Small pot, right", "3rd", "Poor", "Poor"),
            ("No pot, left", "Never", "Avoid", "Avoid"), ("No pot, right", "Never", "Worst", "Worst")]
    return rows


bl, br, sl, sr = (C[k] for k in (("big", "left"), ("big", "right"), ("small", "left"), ("small", "right")))
kwh = lambda r, t: r["rated"] * r[t][1] / 60 / 1000
EXTRA_BIG = 100 * (kwh(br, "t_2l") / kwh(bl, "t_2l") - 1)
GB, GS = gain("big"), gain("small")

VERDICT = [
    ("Fastest boil", "Big pot, turned right, but only just",
     f"The pot matters far more than the knob. Right may save about half a minute on 3 cups, or nothing. It could use around {EXTRA_BIG:.0f}% more electricity to do it."),
    ("Safest", "Big pot, turned left",
     "It leaves about 4 square inches of bare hot glass instead of 54. With no pot, the only safe setting is Off."),
    ("Least wear", "Big pot, turned left",
     "The pot absorbs the heat and the outer coil rests. The direction is sensible, but the size of the benefit is unproven."),
]
MATTERS = [
    ("For speed, hardly.", "The difference is about 10% by our estimate and could be zero."),
    ("For safety, somewhat.", "Turning right leaves much more bare hot glass, but the overall risk is low and nobody has shown that it causes more injuries. It matters most around small children."),
    ("For wear, probably a little.", "Left is the sensible choice, but nobody has measured the difference."),
]
FLIP = "Turn right when the pan's flat base is wider than about 10 inches. Kenmore allows half an inch of overhang all round, so the 9 inch ring suits pans up to about 10 inches. Beyond that, the outer ring has something to heat."
TEST = ["Put 3 cups of cold tap water in the big pot and center it.", "Start with a cool burner. Turn left to Hi and time it to a rolling boil.",
        "Let everything cool fully, refill with fresh cold water, then repeat turned right.",
        "If right wins by more than 30%, our model is wrong. Under a minute means the knob hardly matters."]
LIMITS = ["We don't know the exact model or its wattages.", "Nothing here was timed or measured on this stove.",
          "Pot sizes come from photos, and wall heights and weights are estimates.",
          "The middle times ignore the first minute or so while the element warms up, so real times will run longer.",
          "Limiter behavior varies. If it cuts in with the small pot, real times would be longer than shown."]

CSS = """
:root{color-scheme:light;--ink:#14202b;--soft:#4f6070;--line:#d5dde3;--bg:#eef2f4;--card:#fff;--hot:#c9401a;--good:#0b7a72;--glass:#101a24}
*{box-sizing:border-box}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
main,.in{max-width:1000px;margin:0 auto;padding:0 18px}
h1,h2,h3{line-height:1.1;letter-spacing:-.02em;text-wrap:balance;margin:0}
h1{font-size:clamp(2.5rem,11vw,4.6rem);font-weight:800}
h2{font-size:clamp(1.8rem,7vw,2.6rem);font-weight:800;margin-bottom:12px}
h3{font-size:1.35rem;margin:30px 0 10px}h4{font-size:1.05rem;margin:0 0 8px}
p{margin:0 0 14px;max-width:66ch}a{color:#0b5f8a}
svg{display:block;width:100%;height:auto}
.lab{font-weight:800;paint-order:stroke;stroke:#0b1218;stroke-width:12px;stroke-linejoin:round}
.cut{font-size:30px;font-weight:700}.cut2{font-size:24px}
header{background:var(--glass);color:#fff;padding:30px 0 34px}
header p{color:#c9d5de;font-size:1.12rem}header .q{color:#fff;margin-bottom:8px;font-weight:600}
.hero{max-width:680px;margin:20px 0 0;border-radius:10px;overflow:hidden}
.answers{display:grid;gap:12px;margin-top:20px}
.answers div{border-top:3px solid #ff6a3d;padding-top:10px}
.answers b{display:block;font-size:1.2rem;line-height:1.25;margin:2px 0 4px}.answers p{font-size:1rem;margin:0}
.answers span{color:#ff9d7d;font-weight:600}
nav{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid var(--line)}
nav .in{display:flex;overflow-x:auto;scrollbar-width:none;padding:0 8px}
nav a{padding:13px 11px;white-space:nowrap;text-decoration:none;color:var(--ink);font-weight:600;font-size:.95rem}
section{padding:48px 0 6px;scroll-margin-top:36px}
.lede{font-size:1.12rem;color:var(--soft)}
figure{margin:0;background:var(--card);border-radius:10px;overflow:hidden}
figcaption{padding:11px 14px 14px;font-size:1rem}
.pair,.trio,.six{display:grid;gap:14px}
.six figure h4{padding:12px 14px 0}
.knob{display:inline-block;border-radius:4px;padding:1px 8px;font-size:.88rem;font-weight:700;color:#fff;background:#0b7a72;margin-right:7px}
.knob.right{background:#a8370f}
.pair .knob{display:table;margin-bottom:6px}
.split{height:12px;background:#f2b8a3;margin:12px 14px 0;border-radius:3px;overflow:hidden}.split i{display:block;height:100%;background:var(--good)}
.key{display:flex;flex-wrap:wrap;gap:6px 18px;padding:0;margin:0 0 16px;list-style:none;font-size:1rem}
.key i{display:inline-block;width:14px;height:14px;border-radius:3px;margin-right:7px;vertical-align:-2px}
.claims{list-style:none;padding:0;margin:14px 0 0;display:grid;gap:12px}
.claim{background:var(--card);border-radius:10px;padding:14px 16px}
.claim p{margin:0;max-width:72ch}.what{font-weight:700;font-size:1.08rem;margin:7px 0 5px!important;line-height:1.35}
.why{color:#33434f}.src{font-size:.92rem;color:var(--soft);margin-top:8px!important}
.grade{display:inline-block;font-weight:700;font-size:.92rem;padding:2px 10px;border-radius:4px}
.strong .grade{background:#0b5f58;color:#fff}.moderate .grade{background:#ffe08a;color:#3d2f00}.weak .grade{background:#fff;color:#8a2a0c;outline:2px dashed #c9401a;outline-offset:-2px}
.ref{display:inline-block;min-width:28px;text-align:center;padding:2px 6px;margin-right:5px;background:#e3edf3;border-radius:4px;text-decoration:none;font-weight:700}
.chart{padding:16px}.chart figcaption{padding:10px 0 0;color:var(--soft)}
.row{display:grid;grid-template-columns:1fr auto;gap:2px 10px;margin:10px 0}.row em{font-style:normal;font-weight:700}
.track{grid-column:1/3;position:relative;height:20px;background:#e9eef1;border-radius:3px}
.track i{position:absolute;top:0;height:100%;background:#8fd0c9;border-radius:3px}.track b{position:absolute;top:-3px;height:26px;width:4px;margin-left:-2px;background:var(--ink)}
table{width:100%;border-collapse:collapse;background:var(--card);border-radius:10px;overflow:hidden;font-size:.97rem}
th,td{text-align:left;padding:10px 9px;border-bottom:1px solid var(--line);vertical-align:top}thead th{background:var(--glass);color:#fff}
tr.win{background:#d9f1ee}
.call{background:var(--glass);color:#fff;border-radius:10px;padding:22px 20px;margin:18px 0}.call h3{margin:0 0 8px;font-size:1.6rem}.call p:last-child{margin:0}
.plain li{margin:0 0 9px;max-width:66ch}.sources li{margin:0 0 13px;overflow-wrap:anywhere;scroll-margin-top:60px}.sources small{color:var(--soft);font-size:.92rem;display:block}
.sources li:target{background:#fff3c9}
.debate{background:#fff;border-radius:10px;padding:20px 18px;margin-bottom:46px}
.debate textarea,.debate input{width:100%;font:15px/1.45 ui-monospace,Menlo,Consolas,monospace;padding:12px;border:1px solid #9fb0bc;border-radius:6px;background:#f6f9fa;color:var(--ink);margin:0 0 10px}
button{font:inherit;font-weight:700;border:0;border-radius:6px;padding:13px 20px;background:var(--ink);color:#fff;min-height:48px;cursor:pointer}
header button{background:#fff;color:var(--ink);margin-top:22px}
:focus-visible{outline:3px solid #2a8fd0;outline-offset:2px}
@media(min-width:680px){.pair{grid-template-columns:1fr 1fr}.trio,.answers{grid-template-columns:repeat(3,1fr)}.six{grid-template-columns:1fr 1fr}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""

JS = """
const say=(b,t)=>{const o=b.dataset.t||(b.dataset.t=b.textContent);b.textContent=t;setTimeout(()=>b.textContent=o,2000)};
document.querySelectorAll('[data-copy]').forEach(b=>b.addEventListener('click',async()=>{
  const f=document.getElementById(b.dataset.copy);
  try{await navigator.clipboard.writeText(f.value);say(b,'Copied')}
  catch(e){f.focus();f.select();say(b,document.execCommand('copy')?'Copied':'Selected, now copy')}}));
const s=document.getElementById('share');
s.addEventListener('click',async()=>{
  const d={title:document.title,url:'%s'};
  if(navigator.share){try{await navigator.share(d)}catch(e){}}
  else{try{await navigator.clipboard.writeText(d.url);say(s,'Link copied')}catch(e){say(s,d.url)}}});
""" % SITE


def knob_photo(side):
    if side == "left":
        marks = ('<circle cx="190" cy="196" r="42" fill="none" stroke="#2fd3c6" stroke-width="9"/>' + label(250, 62, "one dot: inner ring", GOOD, "start"))
    else:
        marks = ('<circle cx="778" cy="103" r="46" fill="none" stroke="#ff6a3d" stroke-width="9"/>' + label(1140, 210, "ringed dot:", "#ffb59c", "end") +
                 label(1140, 262, "both rings", "#ffb59c", "end") + label(1140, 700, "", "#fff", "end"))
    return f'<svg viewBox="0 0 1160 870" role="img" aria-label="Knob turned {side}"><image href="img/knob-{side}.jpg" width="1160" height="870"/>{marks}</svg>'


def page():
    ans = "".join(f"<div><span>{a}</span><b>{b}</b><p>{t}</p></div>" for a, b, t in VERDICT)
    fits = "".join(f'<figure>{photo(p, "left", "fit")}<figcaption>{t}</figcaption></figure>' for p, t in (
        ("big", "<b>Big pot.</b> It covers 93% of the inner ring when centered. Here it sits about an inch too far forward."),
        ("small", "<b>Small pot.</b> It covers 39% of the inner ring and 22% of both rings."),
        ("none", "<b>No pot.</b> The dashed ring is the inner zone. The solid ring is the outer zone.")))
    six = "".join(cutaway(p, k) for p, _ in POTS for k, _ in KNOBS)
    table = "".join(f'<tr{" class=win" if i == 0 else ""}><th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for i, r in enumerate(score_table()))
    src = "".join(f'<li id="s{NUM[k]}">{html.escape(a)}. <a href="{html.escape(u)}">{html.escape(t)}</a>.<small>{html.escape(kind)}</small></li>' for k, (a, t, kind, u) in SOURCES.items())
    li = lambda xs: "".join(f"<li>{html.escape(x)}</li>" for x in xs)
    key = ('<ul class="key"><li><i style="background:#2fd3c6"></i>Heat reaching the pot</li><li><i style="background:#ff6a3d"></i>Heat under bare glass</li>'
           '<li><i style="background:#ffb347"></i>Other losses, or power the limiter cuts</li></ul>')
    desc = "Left or right on a dual-ring stove knob? Heat-flow diagrams on real photos, with every claim graded and sourced."
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Pot on Stove: turn the knob left or right?</title><meta name="description" content="{desc}">
<meta property="og:title" content="Pot on Stove: turn the knob left or right?"><meta property="og:description" content="{desc}">
<meta property="og:type" content="website"><meta property="og:url" content="{SITE}"><meta property="og:image" content="{SITE}img/share.jpg">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#101a24">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Ccircle cx='16' cy='16' r='15' fill='%23101a24'/%3E%3Ccircle cx='16' cy='16' r='8' fill='%23ff6a3d'/%3E%3C/svg%3E">
<style>{CSS}</style></head><body>
<header><div class="in"><p class="q">One burner, two rings, two pots. Which way should the knob go?</p>
<h1>Turn it left.</h1>
<p style="margin-top:14px">Use the big pot, centered on the inner ring. It is the safest choice and probably the gentlest on the stove. It boils almost as fast as running both rings.</p>
<div class="hero">{photo("none", "left", "fit")}</div>
<div class="answers">{ans}</div><button id="share">Share this page</button></div></header>
<nav aria-label="Sections"><div class="in"><a href="#setup">Setup</a><a href="#heat">Heat flow</a><a href="#speed">Speed</a><a href="#safety">Safety</a><a href="#wear">Wear</a><a href="#verdict">Verdict</a><a href="#sources">Sources</a><a href="#debate">Debate it</a></div></nav>
<main>
<section id="setup"><h2>What the knob does</h2>
<p class="lede">The left-hand knob turns two ways, and each way lights a different part of the same burner.</p>
<div class="pair"><figure>{knob_photo("left")}<figcaption><span class="knob left">Left</span>Only the 9 inch inner ring heats.</figcaption></figure>
<figure>{knob_photo("right")}<figcaption><span class="knob right">Right</span>The inner ring and the 12 inch outer ring both heat.</figcaption></figure></div>
<h3>How the pots fit the rings</h3><p>Both pots fit inside the inner ring. That one fact drives most of this page.</p>
<div class="trio">{fits}</div>
<h3>How to read the grades</h3>
<ul class="plain"><li><b>Strong:</b> several good sources agree, or it is simple geometry.</li><li><b>Moderate:</b> good reasoning or one decent source, with a gap we name.</li><li><b>Weak:</b> mostly our estimate. Treat it as a best guess.</li></ul>
{claims("setup")}</section>
<section id="heat"><h2>Where the heat goes</h2>
<p class="lede">These are side views of the burner on Hi. Wider arrows carry more heat.</p>{key}
<div class="six">{six}</div>{claims("heat")}</section>
<section id="speed"><h2>Fastest boil</h2>
<p class="lede">The big pot wins easily. The knob barely changes the result.</p>{time_chart()}{goal_grid("speed")}
<h3>How strong is this?</h3>{claims("speed")}</section>
<section id="safety"><h2>Safest</h2>
<p class="lede">The less bare hot glass, the better. Orange marks glass that is lit with nothing on it.</p>{goal_grid("safety")}
<h3>How strong is this?</h3><p>Two of the photos show a red Hot Surface light with nothing glowing. The glass can be hot when it looks cold, so trust that light.</p>{claims("safety")}</section>
<section id="wear"><h2>Least wear and tear</h2>
<p class="lede">Bare glass gets hotter, so the limiter cycles more. Purple marks the lit glass that takes that stress.</p>{goal_grid("wear")}
<h3>How strong is this?</h3>{claims("wear")}</section>
<section id="verdict"><h2>So which is best?</h2>
<table><thead><tr><th scope="col">Setup</th><th scope="col">Speed</th><th scope="col">Safety</th><th scope="col">Wear</th></tr></thead><tbody>{table}</tbody></table>
<div class="call"><h3>Big pot, centered, turned left</h3><p>It wins on safety and wear, and gives up perhaps half a minute on 3 cups of water.</p></div>
<h3>Does it really matter?</h3><ul class="plain">{"".join(f"<li><b>{a}</b> {b}</li>" for a, b in MATTERS)}</ul>
<h3>When to turn right</h3><p>{FLIP}</p>
<h3>Settle it yourself</h3><ol class="plain">{li(TEST)}</ol>
<h3>What we don't know</h3><ul class="plain">{li(LIMITS)}</ul></section>
<section id="sources"><h2>Sources</h2><p>Manuals and patents describe similar stoves, not necessarily this one. Our heat model is <a href="https://github.com/scott-jeffers/pot-on-stove/blob/main/build/model.py">public code</a> that you can check.</p><ol class="sources">{src}</ol></section>
<section id="debate"><div class="debate"><h2>Want to debate this page?</h2>
<p>Copy this URL into your Claude, then ask any question you want.</p>
<label for="raw"><b>The full analysis as plain text</b></label><textarea id="raw" rows="3" readonly>{RAW}</textarea>
<button data-copy="raw">Copy URL</button></div></section>
</main><script>{JS}</script></body></html>
"""


def markdown():
    o = ["# Pot on Stove: turn the knob left or right?", "",
         f"Plain-text version of {SITE} with the same claims, grades and sources.", "",
         "**Short answer:** use the big pot, centered on the inner ring, with the knob turned left.", "",
         "Setup: the front-left burner of a Kenmore Elite glass-top electric range. Turning the knob left lights the inner ring. Turning it right lights both rings.", "",
         "## Verdict", ""]
    o += [f"- **{a}: {b}.** {t}" for a, b, t in VERDICT]
    o += ["", "| Setup | Speed | Safety | Wear |", "|---|---|---|---|"] + ["| " + " | ".join(r) + " |" for r in score_table()]
    o += ["", "### Does it really matter?", ""] + [f"- **{a}** {b}" for a, b in MATTERS] + ["", FLIP, "",
          "## Numbers from our heat model", "", "These are estimates, not measurements. Ranges are low to high.", "",
          "| Setup | Rated W | W into pot, middle (range) | W under bare glass | Bare hot glass, sq in | Minutes for 3 cups, middle (range) | Minutes for 2 litres, middle |", "|---|---|---|---|---|---|---|"]
    for p, pn in POTS:
        for k, _ in KNOBS:
            r = C[p, k]
            a, b, c = r["to_pot"]
            t = "never" if p == "none" else f'{r["t_3cups"][1]:.1f} ({r["t_3cups"][2]:.1f} to {r["t_3cups"][0]:.1f})'
            t2 = "never" if p == "none" else f'{r["t_2l"][1]:.1f}'
            o.append(f'| {pn}, {k} | {r["rated"]} | {b:.0f} ({a:.0f} to {c:.0f}) | {r["exposed_w"]:.0f} | {r["exposed_in2"]:.0f} | {t} | {t2} |')
    o += ["", f"Speed gain from turning right: big pot {GB[1]:.1f}% (range {GB[0]:.0f} to {GB[2]:.0f}%), small pot {GS[1]:.0f}% (range {GS[0]:.0f} to {GS[2]:.0f}%).", "",
          "Method: heat into the pot = (share of rated watts that a matched pot receives: 0.5, 0.6 or 0.7) x (inner-ring watts under the pot) + "
          "(share of bare-glass rays that hit the pot wall) x (share the wall absorbs: 0, 0.35 or 0.8). Boiling means 20 to 100 °C, including heating the pot. "
          "Code: https://github.com/scott-jeffers/pot-on-stove/blob/main/build/model.py", "",
          "## Claims, graded", "", "Strong: several good sources agree, or it is simple geometry. Moderate: good reasoning or one decent source, with a named gap. Weak: mostly our estimate.", ""]
    for key, name in (("setup", "The setup"), ("heat", "Where the heat goes"), ("speed", "Fastest boil"), ("safety", "Safest"), ("wear", "Least wear and tear")):
        o += [f"### {name}", ""]
        for g, t, why, ks in CLAIMS[key]:
            o.append(f"- **[{g}] {t}** {why} Sources: " + (", ".join(f"[{NUM[k]}]" for k in ks) or "our own estimate or photo reading") + ".")
        o.append("")
    o += ["## Test it yourself", ""] + [f"{i}. {t}" for i, t in enumerate(TEST, 1)]
    o += ["", "## What we don't know", ""] + [f"- {t}" for t in LIMITS] + ["", "## Photos", ""] + [f"- {t}: {SITE}img/{n}.jpg" for n, t in PHOTOS] + ["", "## Sources", ""]
    o += [f"{NUM[k]}. {a}. {t}. ({kind}) {u}" for k, (a, t, kind, u) in SOURCES.items()]
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    with open(os.path.join(ROOT, "site", "index.html"), "w", encoding="utf-8") as f:
        f.write(page())
    with open(os.path.join(ROOT, "analysis.md"), "w", encoding="utf-8") as f:
        f.write(markdown())
