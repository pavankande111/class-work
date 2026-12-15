"""Diagrams for Notes – Std 10 Science 2, Ch 10 Disaster Management."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Circle, Ellipse, Rectangle, FancyBboxPatch, Polygon, Wedge
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0"
Y, B, G, P, O, L = "#FFF2CC", "#DDEBF7", "#E2EFDA", "#FCE4EC", "#FBE5D6", "#EDE7F6"


def new(w, h):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_aspect("equal"); ax.axis("off"); return fig, ax


def edge(cx, cy, x, y, w, h):
    dx, dy = cx - x, cy - y
    k = min(w / 2 / abs(dx) if dx else 9, h / 2 / abs(dy) if dy else 9)
    return x + dx * k, y + dy * k


def types(path):
    fig, ax = new(10, 5.4)
    box(ax, 4.0, 4.6, 2.0, 0.6, "Types of disasters", P, 11)
    groups = [("Geophysical", 1.95, B, [("Geological", "earthquake, volcano,\ntsunami, landslides,\nland-fall, erosion,\nalkalization, flooding"),
                                        ("Atmospheric", "hot & cold waves,\nsnow-storms, snowfall,\ncyclones, hail storm,\ndrought, flood,\nmeteorite, sun spots")]),
              ("Biological", 5.0, G, [("Plant", "forest fire, fungal\ndisease (blister),\nweeds (aquatic,\ncarrot grass,\ncommon grass)"),
                                      ("Animal", "infectious viruses &\nbacteria (cholera,\nmalaria, hepatitis,\nplague), insects,\npoisonous bites")]),
              ("Man-made", 8.05, O, [("Unknown", "poisonous gases,\natomic test,\nunplanned action,\naccident"),
                                     ("International", "war, fire, bomb blast,\nforced migration,\nterrorism, rapes,\nchild labour")])]
    for name, gx, c, subs in groups:
        box(ax, gx - 0.9, 3.45, 1.8, 0.55, name, c, 10)
        arr(ax, (5.0, 4.6), (gx, 4.0), lw=1.2, ms=11)
        for j, (sn, ex) in enumerate(subs):
            sx = gx - 0.78 + j * 1.56
            box(ax, sx - 0.68, 2.45, 1.36, 0.48, sn, "white", 8.6, ec=GREY)
            arr(ax, (gx, 3.45), (sx, 2.93), lw=1.0, ms=9)
            box(ax, sx - 0.69, 0.0, 1.38, 2.25, ex, c, 7.0, bold=False, ec=GREY, lw=0.9)
    ax.set_xlim(-0.05, 10.05); ax.set_ylim(-0.1, 5.3); return save(fig, path)


def effects(path):
    fig, ax = new(10, 6.0)
    cx, cy = 5.0, 3.0
    ax.add_patch(Circle((cx, cy), 0.75, fc=P, ec=RED, lw=1.6)); ax.text(cx, cy, "Disaster", ha="center", va="center", fontsize=11.5, fontweight="bold", color=RED)
    items = [("Environmental", "collapse of buildings, drying /\ncontamination of water sources,\nstinking pollution from corpses", G),
             ("Social", "families broken, people displaced,\nloss of homes, orphans, social\nunrest, migration", Y),
             ("Professional", "loss of jobs & business, factories\nand shops closed, loss of\nincome / livelihood", B),
             ("Administrative", "stress on workers, collapse of\ntransport system, shortage\nof facilities", L),
             ("Political", "pressure on government, debates\nover relief, change of priorities,\nweak leadership → confusion", O),
             ("Medical", "injuries, emotional / mental\nstress, increase in epidemics,\ndeath of victims", P),
             ("Economic", "sudden increase in fund expenditure,\nshortage of funds for other sectors,\ndecrease in productivity", Y)]
    n = len(items); bw, bh = 2.75, 1.15
    for i, (h, s, c) in enumerate(items):
        a = math.pi / 2 - 2 * math.pi * i / n
        x, y = cx + 3.6 * math.cos(a), cy + 2.35 * math.sin(a)
        box(ax, x - bw / 2, y + 0.05, bw, 0.4, h, c, 9)
        box(ax, x - bw / 2, y - 0.7, bw, 0.75, s, "white", 7, bold=False)
        p1 = edge(cx, cy, x, y - 0.125, bw + 0.1, bh + 0.15)
        ang = math.atan2(p1[1] - cy, p1[0] - cx)
        arr(ax, (cx + 0.78 * math.cos(ang), cy + 0.78 * math.sin(ang)), p1, lw=1.1, ms=10)
    ax.set_xlim(-0.2, 10.2); ax.set_ylim(-0.05, 5.95); return save(fig, path)


def phases(path):
    fig, ax = new(10, 3.6)
    ph = ["1. Pre-disaster\nphase", "2. Warning\nphase", "3. Emergency\nphase", "4. Rehabilitation\nphase", "5. Recovery\nphase", "6. Reconstruction\nphase"]
    cols = [G, Y, P, B, L, O]
    for i, t in enumerate(ph):
        x = i * 1.7
        box(ax, x, 2.3, 1.45, 0.85, t, cols[i], 8.3)
        if i: arr(ax, (x - 0.25, 2.72), (x, 2.72), lw=1.3, ms=11)
    ax.text(5.0, 1.75, "Three phases important for common citizens", ha="center", fontsize=10, fontweight="bold", color=RED)
    c3 = [("Emergency phase", "search & rescue, first aid,\nmedical help, restore\ncommunication, evacuate;\nmaximum lives saved", P),
          ("Transitional phase", "rehabilitation – clear debris,\nrestore water supply, repair\nroads; permanent livelihood\n= true rehabilitation", B),
          ("Reconstruction phase", "most complicated & long –\nrebuild buildings, roads,\nwater supply; restart\nfarming", O)]
    for i, (h, s, c) in enumerate(c3):
        x = 0.35 + i * 3.25
        box(ax, x, 1.0, 2.85, 0.45, h, c, 9)
        box(ax, x, -0.1, 2.85, 1.1, s, "white", 7.6, bold=False)
        if i: arr(ax, (x - 0.38, 1.22), (x, 1.22), lw=1.3, ms=11)
    ax.set_xlim(-0.1, 10.1); ax.set_ylim(-0.2, 3.25); return save(fig, path)


def cycle(path):
    fig, ax = new(10, 6.0)
    cx, cy = 5.0, 3.0
    ax.add_patch(Circle((cx, cy), 0.95, fc=Y, ec=ORANGE, lw=1.6))
    ax.text(cx, cy, "Main aspects\nof disaster\nmanagement\ncycle", ha="center", va="center", fontsize=9.5, fontweight="bold")
    st = [("Preparation", "plan to minimise\ndestruction if a\ndisaster occurs", G), ("Redemption", "plan for minimising\ndamage to society\nand country", G),
          ("Preparedness", "plan for quick\nresponse of public\nand administration", G), ("Impact of disaster", "intensity of disaster\nand management\naspects reviewed", P),
          ("Response", "given immediately\nafter the incidence\n(disaster strike)", P), ("Resurgence", "link between emergency\nmeasures and national\nprogress; welfare", B),
          ("Restoration", "link between post-\ndisaster measures and\nnational development", B)]
    n = len(st); R1, R2 = 3.55, 2.3; bw, bh = 2.35, 1.2
    pts = []
    for i, (h, s, c) in enumerate(st):
        a = math.pi / 2 + math.pi / n - 2 * math.pi * i / n
        x, y = cx + R1 * math.cos(a), cy + R2 * math.sin(a); pts.append((x, y))
        box(ax, x - bw / 2, y + 0.07, bw, 0.4, h, c, 8.8)
        box(ax, x - bw / 2, y - 0.68, bw, 0.75, s, "white", 7.2, bold=False)
    for i in range(n):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
        p = edge(x1, y1 - 0.1, x0, y0 - 0.1, bw + 0.12, bh + 0.2); q = edge(x0, y0 - 0.1, x1, y1 - 0.1, bw + 0.12, bh + 0.2)
        arr(ax, p, q, c=ORANGE, lw=1.8, ms=13)
    ax.text(cx, -0.45, "Before disaster (green) → disaster (pink) → after disaster (blue) → cycle repeats", ha="center", fontsize=8.5, style="italic")
    ax.set_xlim(-0.1, 10.1); ax.set_ylim(-0.65, 6.0); return save(fig, path)


def prepost(path):
    fig, ax = new(10, 4.3)
    box(ax, 0.0, 3.6, 4.8, 0.55, "Pre-disaster management (preparation)", G, 10)
    box(ax, 5.2, 3.6, 4.8, 0.55, "Post-disaster management (help)", P, 10)
    pre = ["a. Identify disaster-prone areas", "b. Predictive intensity maps & hazard maps –\n    intensity and probable sites", "c. Special training for disaster management",
           "d. Public awareness – training\n    programmes, mass media"]
    post = ["1. All necessary help to victims", "2. Participation of local people saved from disaster", "3. Quick establishment of help / control centre",
            "4. Categorise & deliver help material; review", "5. Always be prepared for rescue"]
    y = 3.35
    for t in pre:
        h = 0.85 if "\n" in t else 0.55; y -= h + 0.08
        box(ax, 0.0, y, 4.8, h, t, "white", 8.6, bold=False, ec=GREEN)
    y = 3.35
    for t in post:
        y -= 0.55 + 0.08
        box(ax, 5.2, y, 4.8, 0.55, t, "white", 8.6, bold=False, ec=RED)
    ax.set_xlim(-0.1, 10.1); ax.set_ylim(-0.1, 4.25); return save(fig, path)


def authority(path):
    fig, ax = new(10, 5.6)
    lv = [("National Disaster Management Authority", "Chairman : Prime Minister", "#C6D9F1"), ("State Disaster Management Authority", "Chairman : Chief Minister", "#D9E8C6"),
          ("District Disaster Management Authority", "Chairman : Collector", Y), ("Taluka Disaster Management Authority", "Chairman : Tahsildar", O),
          ("Village Level Committee", "Chairman : Sarpanch", P)]
    for i, (a, c, fc) in enumerate(lv):
        y = 4.75 - i * 1.1
        box(ax, 3.0, y, 4.0, 0.8, a + "\n" + c, fc, 9)
        if i: arr(ax, (5.0, y + 1.1), (5.0, y + 0.8), lw=1.4, ms=12)
    box(ax, 0.0, 3.3, 2.3, 0.85, "Organisations providing\nprecautionary warning", B, 8.4)
    box(ax, 7.7, 3.3, 2.3, 0.85, "Other social / private\norganisations", G, 8.4)
    box(ax, 7.7, 0.25, 2.3, 0.95, "System involved in\nactual rescue and\nrehabilitation work", L, 8.4)
    box(ax, 0.0, 0.25, 2.3, 0.95, "General public", Y, 9)
    for (x0, y0), (x1, y1) in [((2.3, 3.72), (3.0, 4.0)), ((7.7, 3.72), (7.0, 4.0)), ((2.3, 3.72), (3.0, 2.95)), ((7.7, 3.72), (7.0, 2.95))]:
        arr(ax, (x0, y0), (x1, y1), lw=1.0, ms=9, ls="--")
    arr(ax, (3.0, 0.55), (2.3, 0.65), lw=1.2, ms=10)
    arr(ax, (7.0, 0.55), (7.7, 0.65), lw=1.2, ms=10)
    ax.text(5.0, -0.15, "Disaster Management Act, 2005", ha="center", fontsize=9.5, color=RED, fontweight="bold")
    ax.set_xlim(-0.1, 10.1); ax.set_ylim(-0.35, 5.65); return save(fig, path)


def firstaid(path):
    fig, ax = new(10, 3.4)
    box(ax, 3.6, 1.35, 2.8, 0.75, "Objectives of First Aid", P, 10.5)
    obj = [("Saving lives", 0.0, 2.55), ("Relieving the pains", 3.55, 2.65), ("Preventing deterioration\nof condition of victims", 7.1, 2.55),
           ("Attempt to improve\nthe condition", 0.0, 0.0), ("Giving confidence and\nmental support to victim", 3.55, -0.1), ("Getting medical help\nas early as possible", 7.1, 0.0)]
    for t, x, y in obj:
        box(ax, x, y, 2.9, 0.75, t, G if y > 1 else Y, 8.6)
        p1 = edge(5.0, 1.72, x + 1.45, y + 0.375, 3.0, 0.85); p0 = edge(x + 1.45, y + 0.375, 5.0, 1.72, 2.9, 0.85)
        arr(ax, p0, p1, lw=1.1, ms=10)
    ax.set_xlim(-0.1, 10.1); ax.set_ylim(-0.2, 3.45); return save(fig, path)


# ---------------- hazard symbols (GHS-style, simplified, self-drawn) ----------------
def diamond(ax, x, y, s=0.9):
    ax.add_patch(Polygon([(x, y + s), (x + s, y), (x, y - s), (x - s, y)], closed=True, fc="white", ec=RED, lw=3.2, joinstyle="miter"))


def flame(ax, x, y, s=1.0, c="black"):
    t = np.linspace(0, 1, 30)
    xs = list(x + s * (0.28 * np.sin(np.pi * t) * (1 - t) - 0.02)) + list(x + s * (-0.28 * np.sin(np.pi * t[::-1]) * (1 - t[::-1]) + 0.02))
    ys = list(y + s * (0.6 * t - 0.25)) + list(y + s * (0.6 * t[::-1] - 0.25))
    xs = [x - 0.2 * s, x - 0.27 * s, x - 0.17 * s, x - 0.12 * s, x - 0.03 * s, x + 0.02 * s, x + 0.1 * s, x + 0.14 * s, x + 0.25 * s, x + 0.27 * s, x + 0.18 * s]
    ys = [y - 0.25 * s, y - 0.02 * s, y + 0.12 * s, y + 0.02 * s, y + 0.35 * s, y + 0.18 * s, y + 0.3 * s, y + 0.05 * s, y + 0.15 * s, y - 0.08 * s, y - 0.25 * s]
    ax.add_patch(Polygon(list(zip(xs, ys)), closed=True, fc=c, ec=c, lw=0.5, joinstyle="round"))
    ax.add_patch(Rectangle((x - 0.3 * s, y - 0.33 * s), 0.6 * s, 0.06 * s, fc=c, ec=c))


def hazards(path):
    fig, ax = new(10, 4.9)
    items = ["Exclamation mark\n– harmful / irritant", "Skull & crossbones\n– toxic (poison)", "Dead tree & fish –\nhazardous to environment",
             "Health hazard –\ncancer, organ damage", "Corrosion – burns\nskin, eats metals", "Flame over circle –\noxidiser (fuels fire)",
             "Flame – flammable\n(catches fire easily)", "Exploding bomb –\nexplosive", "Gas cylinder – gas\nunder pressure"]
    for i, t in enumerate(items):
        x, y = 1.0 + (i % 5) * 2.0, 3.85 - (i // 5) * 2.6
        if i >= 5: x += 1.0
        diamond(ax, x, y, 0.78)
        k = i
        if k == 0:
            ax.add_patch(Polygon([(x - 0.09, y + 0.45), (x + 0.09, y + 0.45), (x + 0.05, y - 0.15), (x - 0.05, y - 0.15)], fc="black")); ax.add_patch(Circle((x, y - 0.32), 0.08, fc="black"))
        elif k == 1:
            ax.add_patch(Ellipse((x, y + 0.15), 0.42, 0.4, fc="black")); ax.add_patch(Rectangle((x - 0.12, y - 0.1), 0.24, 0.12, fc="black"))
            for dx in (-0.09, 0.09): ax.add_patch(Circle((x + dx, y + 0.15), 0.06, fc="white"))
            for s_ in (1, -1):
                ax.plot([x - 0.32, x + 0.32], [y - 0.38 * 1 if s_ == 1 else y - 0.15, y - 0.15 if s_ == 1 else y - 0.38], color="black", lw=3.5, solid_capstyle="round")
        elif k == 2:
            ax.plot([x - 0.35, x + 0.4], [y - 0.28, y - 0.28], color="black", lw=2)
            ax.plot([x - 0.18, x - 0.18], [y - 0.28, y + 0.35], color="black", lw=2.5)
            for dx, dy in ((-0.38, 0.22), (0.02, 0.3), (-0.32, 0.45), (0.0, 0.1)):
                ax.plot([x - 0.18, x + dx], [y + 0.1 + (0.1 if dy > 0.25 else 0), y + dy], color="black", lw=1.6)
            ax.add_patch(Ellipse((x + 0.18, y - 0.42), 0.32, 0.12, fc="black")); ax.add_patch(Polygon([(x + 0.34, y - 0.42), (x + 0.44, y - 0.35), (x + 0.44, y - 0.49)], fc="black"))
        elif k == 3:
            ax.add_patch(Circle((x, y + 0.35), 0.1, fc="black"))
            ax.add_patch(Polygon([(x - 0.3, y - 0.45), (x - 0.22, y + 0.2), (x + 0.22, y + 0.2), (x + 0.3, y - 0.45)], fc="black"))
            th = np.linspace(0, 2 * np.pi, 17)
            r = np.where(np.arange(17) % 2 == 0, 0.16, 0.07)
            ax.add_patch(Polygon(list(zip(x + r * np.sin(th), y - 0.08 + r * np.cos(th))), fc="white"))
        elif k == 4:
            for dx, ang in ((-0.18, 25), (0.18, -25)):
                t_ = math.radians(ang)
                cx_, cy_ = x + dx, y + 0.25
                pts = [(-0.06, -0.18), (0.06, -0.18), (0.06, 0.18), (-0.06, 0.18)]
                ax.add_patch(Polygon([(cx_ + px * math.cos(t_) - py * math.sin(t_), cy_ + px * math.sin(t_) + py * math.cos(t_)) for px, py in pts], fc="white", ec="black", lw=1.2))
                ax.plot([cx_ + 0.1 * (1 if dx > 0 else -1) * -1, cx_ + 0.1 * (1 if dx > 0 else -1) * -1], [y + 0.0, y - 0.15], color="black", lw=1.4, ls=":")
            ax.add_patch(Rectangle((x - 0.42, y - 0.35), 0.32, 0.08, fc="black"))
            ax.add_patch(Polygon([(x + 0.05, y - 0.27), (x + 0.42, y - 0.27), (x + 0.42, y - 0.42), (x + 0.05, y - 0.42)], fc="black"))
        elif k == 5:
            ax.add_patch(Circle((x, y - 0.25), 0.17, fc="none", ec="black", lw=2.5)); flame(ax, x, y + 0.22, 0.75)
        elif k == 6:
            flame(ax, x, y + 0.05, 1.1)
        elif k == 7:
            th = np.linspace(0, 2 * np.pi, 19); r = np.where(np.arange(19) % 2 == 0, 0.32, 0.14)
            ax.add_patch(Polygon(list(zip(x + 0.05 + r * np.sin(th), y + 0.05 + r * np.cos(th))), fc="black"))
            ax.add_patch(Circle((x - 0.2, y - 0.3), 0.12, fc="black"))
            for dx, dy in ((0.35, 0.3), (-0.35, 0.25), (0.38, -0.2)): ax.add_patch(Rectangle((x + dx - 0.03, y + dy - 0.03), 0.06, 0.06, fc="black"))
        elif k == 8:
            t_ = math.radians(30)
            pts = [(-0.4, -0.1), (0.3, -0.1), (0.3, 0.1), (-0.4, 0.1)]
            ax.add_patch(Polygon([(x + px * math.cos(t_) - py * math.sin(t_), y - 0.05 + px * math.sin(t_) + py * math.cos(t_)) for px, py in pts], fc="black"))
            ax.add_patch(Circle((x + 0.36 * math.cos(t_), y - 0.05 + 0.36 * math.sin(t_)), 0.06, fc="black"))
        ax.text(x, y - 1.02, t, ha="center", va="top", fontsize=8)
    ax.set_xlim(-0.05, 10.05); ax.set_ylim(-0.5, 4.75); return save(fig, path)


def transport(path):
    """Stick-figure schematics of patient-carrying methods."""
    fig, ax = new(10, 3.3)

    def person(x, y, s=1.0, lw=2.2, c=INK, lean=0.0):
        ax.add_patch(Circle((x + lean, y + 1.55 * s), 0.16 * s, fc="white", ec=c, lw=lw * 0.8))
        ax.plot([x + lean, x], [y + 1.38 * s, y + 0.75 * s], color=c, lw=lw)                         # trunk
        ax.plot([x, x - 0.18 * s], [y + 0.75 * s, y], color=c, lw=lw); ax.plot([x, x + 0.18 * s], [y + 0.75 * s, y], color=c, lw=lw)
        return (x + lean * 0.8, y + 1.25 * s)
    # A – carrying on back (piggy-back)
    sh = person(1.0, 0.3, lean=0.15)
    ax.add_patch(Circle((0.82, 2.05), 0.15, fc="#FCE4EC", ec=RED, lw=1.8))
    ax.plot([0.85, 0.9], [1.9, 1.15], color=RED, lw=2.2)
    ax.plot([0.9, 1.25, 1.2], [1.15, 1.05, 0.75], color=RED, lw=2.2)
    ax.plot([0.85, 1.25], [1.75, 1.6], color=RED, lw=2.2)
    ax.plot([1.08, 1.35, 1.25], [1.55, 1.25, 1.1], color=INK, lw=2.2)
    ax.text(1.0, -0.05, "A. Carrying on back\n(conscious victim, light injury)", ha="center", va="top", fontsize=8.3)
    # B – two-hand seat (two rescuers)
    person(3.75, 0.3); person(4.75, 0.3)
    ax.plot([3.75, 4.75], [0.95, 0.95], color=INK, lw=2.2); ax.plot([3.75, 4.75], [1.25, 1.25], color=INK, lw=1.4, ls="--")
    ax.add_patch(Circle((4.25, 2.0), 0.15, fc="#FCE4EC", ec=RED, lw=1.8))
    ax.plot([4.25, 4.25], [1.85, 1.0], color=RED, lw=2.2); ax.plot([4.25, 4.55, 4.55], [1.0, 1.0, 0.55], color=RED, lw=2.2)
    ax.plot([4.25, 3.85], [1.65, 1.4], color=RED, lw=2.0); ax.plot([4.25, 4.65], [1.65, 1.4], color=RED, lw=2.0)
    ax.text(4.25, -0.05, "B. Carrying on two hands\n(two-hand seat, two rescuers)", ha="center", va="top", fontsize=8.3)
    # C – cradle method
    person(7.6, 0.3)
    ax.plot([7.6, 7.95], [1.15, 1.0], color=INK, lw=2.2); ax.plot([7.6, 8.0], [1.25, 1.35], color=INK, lw=2.2)
    ax.add_patch(Circle((8.35, 1.6), 0.15, fc="#FCE4EC", ec=RED, lw=1.8))
    ax.plot([8.2, 7.9, 7.85], [1.45, 1.05, 1.0], color=RED, lw=2.2)
    ax.plot([7.9, 7.4, 7.35], [1.05, 1.0, 0.7], color=RED, lw=2.2)
    ax.text(7.75, -0.05, "C. Cradle method\n(child / light-weight victim)", ha="center", va="top", fontsize=8.3)
    ax.text(5.0, 2.55, "rescuer = black,  victim = red  (schematic)", ha="center", fontsize=8, color=GREY, style="italic")
    ax.set_xlim(-0.1, 10.1); ax.set_ylim(-0.75, 2.75); return save(fig, path)


ALL = dict(types=types, effects=effects, phases=phases, cycle=cycle, prepost=prepost, authority=authority, firstaid=firstaid, hazards=hazards)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    for k, f in ALL.items(): print(f(os.path.join(out, k + ".png")))
