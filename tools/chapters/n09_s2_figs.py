"""Diagrams for Notes – Std 10 Science 2, Ch 9 Social Health."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Circle, Ellipse, Rectangle, FancyBboxPatch, Polygon
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0"
Y, B, G, P, O, L = "#FFF2CC", "#DDEBF7", "#E2EFDA", "#FCE4EC", "#FBE5D6", "#EDE7F6"


def new(w, h):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_aspect("equal"); ax.axis("off"); return fig, ax


def wheel(ax, centre, items, rx, ry, bw, bh, fs, cfc, cw=2.6, ch=0.9, fcs=None):
    cx, cy = centre; t, sub = centre[2] if len(centre) > 2 else ("", "")
    n = len(items)
    for i, s in enumerate(items):
        a = math.pi / 2 - 2 * math.pi * i / n
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
        box(ax, x - bw / 2, y - bh / 2, bw, bh, s, (fcs[i % len(fcs)] if fcs else Y), fs)
        # arrow from centre-box edge to item-box edge (shortened)
        dx, dy = x - cx, y - cy; d = math.hypot(dx, dy)
        k0 = min(cw / 2 / abs(dx) if dx else 9, ch / 2 / abs(dy) if dy else 9) + 0.04
        k1 = 1 - min(bw / 2 / abs(dx) if dx else 9, bh / 2 / abs(dy) if dy else 9) - 0.04
        arr(ax, (cx + dx * k0, cy + dy * k0), (cx + dx * k1, cy + dy * k1), lw=1.1, ms=10)


def edge(cx, cy, x, y, w, h):
    """Point where the segment from (cx,cy) to box centre (x,y) meets the box of size w×h."""
    dx, dy = cx - x, cy - y
    k = min(w / 2 / abs(dx) if dx else 9, h / 2 / abs(dy) if dy else 9)
    return x + dx * k, y + dy * k


def factors(path):
    fig, ax = new(10, 6.2)
    cx, cy, cw, ch = 5.0, 3.0, 2.6, 0.9
    box(ax, cx - cw / 2, cy - ch / 2, cw, ch, "Factors affecting\nthe social health", P, 10.5)
    top = ["Basic needs – food,\nclothing, shelter,\nmedicines", "Education", "Financial status", "Gardens", "Social & physical\nconditions of\nsurroundings"]
    right = ["Social environment\nof surroundings", "Residential area", "Water"]
    bottom = ["Toilets", "Political conditions\n(views)", "Play grounds", "Social treatment"][::-1]
    left = ["Education & job\nopportunities", "Transport\nfacilities", "Social safety"]
    bw, bh = 1.8, 0.8; pos = []
    pos += [(0.05 + i * 2.0 + bw / 2, 5.6, t) for i, t in enumerate(top)]
    pos += [(9.0, 4.25 - i * 1.25, t) for i, t in enumerate(right)]
    pos += [(1.15 + i * 2.55, 0.4, t) for i, t in enumerate(bottom)]
    pos += [(1.0, 4.25 - i * 1.25, t) for i, t in enumerate(left)]
    cols = [B, G, Y, O]
    for i, (x, y, t) in enumerate(pos):
        box(ax, x - bw / 2, y - bh / 2, bw, bh, t, cols[i % 4], 7.8)
        p0 = edge(x, y, cx, cy, cw + 0.1, ch + 0.1); p1 = edge(cx, cy, x, y, bw + 0.12, bh + 0.12)
        arr(ax, p0, p1, lw=1.0, ms=9)
    ax.set_xlim(-0.1, 10.1); ax.set_ylim(-0.1, 6.1); return save(fig, path)


def disturb(path):
    fig, ax = new(10, 4.2)
    box(ax, 3.7, 3.25, 2.6, 0.75, "Factors disturbing\nsocial health", P, 10.5)
    items = [("Mental stress", "competition, nuclear\nfamily, loneliness,\ngender inequality,\ncrime & violence", B),
             ("Addiction", "peer pressure, ‘status’,\nimitation – tobacco,\ngutkha, alcohol, drugs", O),
             ("Chronic diseases", "neglect of AIDS, T.B.,\nleprosy, mental illness\npatients & old persons", G),
             ("Excess use of media\n& technology", "cell phone, internet,\ngames, selfies –\nsolitude, self-centred", Y),
             ("Cyber crimes", "fraud, hacking,\npiracy, fake accounts,\nderogatory messages", L)]
    for i, (h, s, c) in enumerate(items):
        x = i * 2.05
        box(ax, x, 1.75, 1.85, 0.8, h, c, 8.6)
        box(ax, x, 0.0, 1.85, 1.45, s, "white", 7.6, bold=False)
        arr(ax, (5.0, 3.25), (x + 0.93, 2.55), lw=1.1, ms=10)
        ax.plot([x + 0.93] * 2, [1.75, 1.45], color=GREY, lw=0.8)
    ax.set_xlim(-0.15, 10.15); ax.set_ylim(-0.1, 4.1); return save(fig, path)


def human(ax, x0, y0, s=1.0):
    """Simple front-view outline of a person; returns key points."""
    ax.add_patch(Circle((x0, y0 + 3.4 * s), 0.45 * s, fc="#F8E0C8", ec=INK, lw=1.2))
    ax.add_patch(FancyBboxPatch((x0 - 0.75 * s, y0 + 1.2 * s), 1.5 * s, 1.75 * s, boxstyle="round,pad=0.02,rounding_size=0.3", fc="#F8E0C8", ec=INK, lw=1.2))
    for dx in (-1, 1):
        ax.add_patch(FancyBboxPatch((x0 + dx * 0.95 * s - 0.15 * s, y0 + 1.35 * s), 0.3 * s, 1.5 * s, boxstyle="round,pad=0.02,rounding_size=0.12", fc="#F8E0C8", ec=INK, lw=1.2))
        ax.add_patch(FancyBboxPatch((x0 + dx * 0.38 * s - 0.2 * s, y0 - 0.4 * s), 0.4 * s, 1.55 * s, boxstyle="round,pad=0.02,rounding_size=0.12", fc="#F8E0C8", ec=INK, lw=1.2))


def addiction(path):
    fig, ax = new(10, 5.0)
    human(ax, 5.0, 0.4, 1.0)
    # organs
    ax.add_patch(Ellipse((5.0, 3.85), 0.55, 0.32, fc="#E8A0B0", ec=RED, lw=0.9))           # brain
    ax.add_patch(Ellipse((4.72, 2.55), 0.42, 0.62, fc="#F4B6C2", ec=INK, lw=0.8))          # lungs
    ax.add_patch(Ellipse((5.28, 2.55), 0.42, 0.62, fc="#F4B6C2", ec=INK, lw=0.8))
    ax.add_patch(Circle((5.12, 2.35), 0.14, fc=RED, ec=INK, lw=0.7))                      # heart
    ax.add_patch(Ellipse((4.78, 1.82), 0.55, 0.28, fc="#8B4513", ec=INK, lw=0.7))          # liver
    ax.plot([4.85, 5.15], [3.62, 3.62], color=RED, lw=1.3)                                # mouth
    L_ = [("Brain & nervous system – damaged permanently;\nbrain development & memory slowed (alcohol)", (5.0, 3.95), (5.9, 4.55)),
          ("Mouth – cancer (tobacco, gutkha)", (4.95, 3.62), (0.0, 4.1)),
          ("Lungs – cancer (cigarette smoking)", (4.65, 2.6), (0.0, 2.9)),
          ("Heart – damaged", (5.15, 2.35), (6.4, 2.75)),
          ("Liver – efficiency decreases (alcoholism)", (4.7, 1.82), (0.0, 1.6)),
          ("Muscle system – damaged", (5.85, 1.9), (6.4, 1.3))]
    for t, p, q in L_:
        ax.annotate(t, xy=p, xytext=q, fontsize=8.6, va="center", arrowprops=dict(arrowstyle="-", lw=0.6, color=GREY), bbox=dict(fc="white", ec="none", pad=0.5))
    ax.text(5.0, -0.25, "Result: life-span decreases; cannot think rationally → physical, mental, social and familial illness", ha="center", fontsize=9, color=RED, fontweight="bold")
    ax.set_xlim(-0.1, 10.2); ax.set_ylim(-0.5, 4.9); return save(fig, path)


def phone(path):
    fig, ax = new(10, 4.6)
    # phone
    ax.add_patch(FancyBboxPatch((4.35, 1.2), 1.3, 2.3, boxstyle="round,pad=0.02,rounding_size=0.18", fc="#333", ec=INK, lw=1.3))
    ax.add_patch(Rectangle((4.45, 1.5), 1.1, 1.8, fc="#9DC3E6", ec="none"))
    ax.add_patch(Circle((5.0, 1.35), 0.07, fc="#ddd", ec="none"))
    for r in (0.35, 0.6, 0.85):
        th = np.linspace(0.25 * np.pi, 0.75 * np.pi, 40)
        ax.plot(5.0 + r * np.cos(th), 3.55 + r * np.sin(th) * 0.8, color=ORANGE, lw=1.2)
    ax.text(5.0, 4.4, "radiation", ha="center", fontsize=8.5, color=ORANGE)
    left = [("Physical problems", "tiredness, headache, insomnia,\nforgetfulness, tinnitus,\njoint pains, vision problems", O),
            ("Children more at risk", "radiation penetrates bones of\nchildren more effectively\nthan of adults", P)]
    right = [("Social problems", "solitary, self-centred, autism,\nselfishness, less sensitive,\ndo not help others", B),
             ("Games / videos", "negative behaviour, time & money\nloss, poor concentration,\nmay prove fatal (selfiecide)", Y)]
    for i, (h, s, c) in enumerate(left):
        y = 2.6 - i * 2.0
        box(ax, 0.0, y + 0.85, 3.4, 0.5, h, c, 9); box(ax, 0.0, y, 3.4, 0.85, s, "white", 8, bold=False)
        arr(ax, (4.3, 2.35), (3.45, y + 0.8), lw=1.1, ms=10)
    for i, (h, s, c) in enumerate(right):
        y = 2.6 - i * 2.0
        box(ax, 6.6, y + 0.85, 3.4, 0.5, h, c, 9); box(ax, 6.6, y, 3.4, 0.85, s, "white", 8, bold=False)
        arr(ax, (5.7, 2.35), (6.55, y + 0.8), lw=1.1, ms=10)
    ax.set_xlim(-0.1, 10.1); ax.set_ylim(0.5, 4.6); return save(fig, path)


def cyber(path):
    fig, ax = new(10, 5.2)
    cx, cy = 5.0, 2.55
    box(ax, cx - 1.3, cy - 0.45, 2.6, 0.9, "Cyber crimes\n(IT Act-2000)", L, 10.5)
    items = ["Bank / ATM fraud –\nAadhaar, PAN, card\nnumber, PIN misuse", "Cheating consumers –\ninferior / impaired\nitems sold online", "Hacking – stealing\nconfidential\ninformation",
             "Fake social-media\naccounts – teasing,\nfinancial exploitation", "Piracy – illegal sale\nof others’ software,\nmusic, videos, books", "Derogatory messages,\nvulgar pictures,\ninflammatory statements",
             "Spread of personal\ndata – unwanted\nmessages, viruses"]
    wheel(ax, (cx, cy), items, 3.75, 2.05, 2.25, 0.9, 7.6, L, 2.6, 0.9, fcs=[Y, B, O, G, P])
    ax.set_xlim(-0.1, 10.1); ax.set_ylim(-0.05, 5.15); return save(fig, path)


def stress(path):
    fig, ax = new(10, 5.4)
    cx, cy = 5.0, 2.65
    ax.add_patch(Circle((cx, cy), 0.95, fc=G, ec=GREEN, lw=1.6))
    ax.text(cx, cy, "Stress\nmanagement", ha="center", va="center", fontsize=10.5, fontweight="bold")
    items = [("Communication", "talk to parents,\nfriends, teachers;\nwrite feelings"), ("Hobbies", "photography, reading,\ncooking, drawing,\nrangoli, dancing"),
             ("Music", "listening, singing –\nchanges mindset"), ("Outdoor games", "exercise, discipline,\nunity, removes\nloneliness"),
             ("Exercise & relaxation", "regular exercise,\nmassage, spa,\nlaughter club"), ("Yoga & meditation", "asanas, pranayam,\ndeep breathing, yogic\nsleep, concentration"),
             ("Nature", "gardening, bird\nwatching, pets"), ("Personality", "time management,\nplanning, decision\npower; counselling")]
    n = len(items)
    for i, (h, s) in enumerate(items):
        a = math.pi / 2 - 2 * math.pi * i / n
        x, y = cx + 3.75 * math.cos(a), cy + 2.05 * math.sin(a)
        box(ax, x - 1.05, y + 0.05, 2.1, 0.42, h, [Y, B, O, P][i % 4], 8.4)
        box(ax, x - 1.05, y - 0.62, 2.1, 0.67, s, "white", 7.2, bold=False)
        ex, ey = edge(cx, cy, x, y - 0.075, 2.3, 1.29)
        ax.plot([cx + 0.98 * math.cos(math.atan2(ey - cy, ex - cx)), ex], [cy + 0.98 * math.sin(math.atan2(ey - cy, ex - cx)), ey], color=GREEN, lw=1.2)
    ax.set_xlim(-0.2, 10.2); ax.set_ylim(-0.05, 5.25); return save(fig, path)


def timeuse(path):
    fig, axs = plt.subplots(1, 2, figsize=(10, 4.2))
    data = [("Healthy routine (example)", [8, 7, 2, 1.5, 1, 1, 2, 1.5], ["Sleep 8 h", "School 7 h", "Self-study 2 h", "Outdoor games 1.5 h", "Exercise/yoga 1 h", "Hobbies 1 h", "Meals & bath 2 h", "Family time 1.5 h"]),
            ("Unhealthy routine (example)", [6, 7, 1.5, 5, 2, 2.5], ["Sleep 6 h", "School 7 h", "Self-study 1.5 h", "Mobile / TV / games 5 h", "Meals & bath 2 h", "Others 2.5 h"])]
    cols = ["#9DC3E6", "#F4B183", "#FFD966", "#A9D18E", "#C9A0DC", "#F8CBAD", "#BDD7EE", "#E2EFDA"]
    for ax, (t, v, labs) in zip(axs, data):
        assert abs(sum(v) - 24) < 1e-9
        c = cols[:len(v)]
        if "Unhealthy" in t: c = ["#9DC3E6", "#F4B183", "#FFD966", "#E06666", "#BDD7EE", "#D9D9D9"]
        ax.pie(v, labels=labs, colors=c, startangle=90, counterclock=False, wedgeprops=dict(ec="white", lw=1.2), textprops=dict(fontsize=8.3))
        ax.set_title(t + " – 24 h", fontsize=10.5, fontweight="bold", color=GREEN if "Healthy" in t[:7] else RED)
        ax.set_aspect("equal")
    fig.tight_layout(); return save(fig, path)


ALL = dict(factors=factors, disturb=disturb, addiction=addiction, phone=phone, cyber=cyber, stress=stress, timeuse=timeuse)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    for k, f in ALL.items(): print(f(os.path.join(out, k + ".png")))
