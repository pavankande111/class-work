"""Shared helpers for chapter NOTES: diagram primitives + chemical-equation balance checker / formatter."""
import re
from collections import Counter
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
plt.rcParams["font.family"] = ["Liberation Serif", "DejaVu Serif"]
plt.rcParams["mathtext.fontset"] = "stix"
INK = "#222"


def save(fig, path):
    fig.savefig(path, bbox_inches="tight", pad_inches=0.06, dpi=200); plt.close(fig); return path


def box(ax, x, y, w, h, s, fc, fs=12, bold=True, ec="#444", lw=1.4):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.15", fc=fc, ec=ec, lw=lw))
    ax.text(x + w / 2, y + h / 2, s, ha="center", va="center", fontsize=fs, fontweight="bold" if bold else "normal")


def arr(ax, p, q, c=INK, lw=1.6, ls="-", rad=0.0, ms=15, style="-|>"):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=ms, lw=lw, color=c, linestyle=ls,
                                 connectionstyle=f"arc3,rad={rad}"))


# ---------------- chemistry ----------------
def _atoms(f):
    """Atom counts + charge of one species such as 'Al2O3·2H2O', 'Cu(NO3)2', 'Al^3+', 'e^-'."""
    f, charge = (f.split("^") + [""])[:2]
    charge = re.sub(r"\((aq|s|l|g)\)$", "", charge)
    q = 0
    if charge:
        m = re.fullmatch(r"(\d*)([+-])", charge); q = int(m.group(1) or 1) * (1 if m.group(2) == "+" else -1)
    tot = Counter()
    for part in f.split("·"):
        m = re.match(r"(\d*)(.*)", part); k = int(m.group(1) or 1); s = m.group(2)
        if s == "e": continue
        stack = [Counter()]
        for tok in re.findall(r"[A-Z][a-z]?|\(|\)\d*|\d+", s):
            if tok == "(": stack.append(Counter())
            elif tok.startswith(")"):
                n = int(tok[1:] or 1); top = stack.pop()
                for a, c in top.items(): stack[-1][a] += c * n
            elif tok.isdigit():
                last = stack[-1]["_last"]; stack[-1][last] += int(tok) - 1
            else:
                stack[-1][tok] += 1; stack[-1]["_last"] = tok
        top = stack[0]; top.pop("_last", None)
        for a, c in top.items():
            if not a.startswith("_"): tot[a] += c * k
    return tot, q


def _side(species):
    tot, q = Counter(), 0
    for sp in species:
        m = re.match(r"^(\d*)(.+)$", sp); k = int(m.group(1) or 1); a, c = _atoms(m.group(2))
        for el, n in a.items(): tot[el] += n * k
        q += c * k
    return tot, q


def check(lhs, rhs):
    L, R = _side(lhs), _side(rhs)
    assert L == R, f"unbalanced: {lhs} -> {rhs}: {L} vs {R}"


def rich(sp):
    """'2Al2O3·2H2O' -> '2Al<sub>2</sub>O<sub>3</sub>·2H<sub>2</sub>O'; 'Al^3+' -> 'Al<sup>3+</sup>'."""
    sp, ch = (sp.split("^") + [""])[:2]
    st = re.search(r"\((aq|s|l|g)\)$", ch); state = st.group(0) if st else ""
    ch = ch[:len(ch) - len(state)]
    m = re.match(r"^(\d*)(.*)$", sp); coef, body = m.group(1), m.group(2)
    body = re.sub(r"(?<=[A-Za-z\)])(\d+)", r"<sub>\1</sub>", body)
    return coef + body + (f"<sup>{ch}</sup>" if ch else "") + state


def eq(lhs, rhs, cond="", note=""):
    """Check balance and return a rich-text equation."""
    check(lhs, rhs)
    arrow = f" —{cond}→ " if cond else " → "
    s = " + ".join(rich(x) for x in lhs) + arrow + " + ".join(rich(x) for x in rhs)
    return s + (f"   <i>({note})</i>" if note else "")


def mt(sp):
    """matplotlib mathtext version of a formula."""
    sp, ch = (sp.split("^") + [""])[:2]
    s = re.sub(r"(?<=[A-Za-z\)])(\d+)", r"$_{\1}$", sp)
    return s + (f"$^{{{ch}}}$" if ch else "")


if __name__ == "__main__":
    check(["Al2O3·2H2O", "2NaOH"], ["2NaAlO2", "3H2O"]); check(["3Cu", "8HNO3"], ["3Cu(NO3)2", "2NO", "4H2O"])
    check(["Al^3+", "3e^-"], ["Al"])
    try: check(["Zn", "HCl"], ["ZnCl2", "H2"]); raise SystemExit("checker failed")
    except AssertionError: pass
    print(rich("Al2O3·2H2O"), rich("Cu(NO3)2"), rich("O^2-"), "OK")
