from l import *
import sympy as sp
x = sp.symbols("x")
chk = lambda F, f: sp.simplify(sp.diff(F, x) - f) == 0
assert chk(sp.exp(x) * sp.sin(x), sp.exp(x) * (sp.sin(x) + sp.cos(x)))
assert chk((x - 1) * sp.exp(x), x * sp.exp(x)) and chk(x * sp.log(x) - x, sp.log(x))
assert chk(sp.Rational(1, 2) * sp.log((x - 1) / (x + 1)), 1 / (x**2 - 1)) and chk(sp.atan(x / 2) / 2, 1 / (x**2 + 4))
assert chk(sp.log(sp.log(x)), 1 / (x * sp.log(x))) and chk(-sp.cos(x)**3 / 3, sp.sin(x) * sp.cos(x)**2)
assert chk(sp.sin(x) - sp.sin(x)**3 / 3, sp.cos(x)**3) and chk(sp.log(sp.sec(x) + sp.tan(x)), sp.sec(x))
f, ax = canvas(4.4, 3.8)
axes(ax, (-3, 3), (-2, 6), grid=True)
xx = np.linspace(-2.0, 2.0, 200)
for c, col, nm in [(-1, "#548235", "A"), (0, "#1F4E79", "B"), (1, "#C00000", "C"), (2, "#7030A0", "D")]:
    ax.plot(xx, xx**2 + c, color=col, lw=1.8); txt(ax, (2.35, 4 + c), nm, fs=12, color=col, fontweight="bold")
ax.set_xlim(-3.4, 3.8); ax.set_ylim(-2.6, 6.9)
for xv in (-2, -1, 1, 2): ax.text(xv, -0.35, str(xv), ha="center", va="center", fontsize=7)
f1 = save(f, "fam")
P = new2("Indefinite Integration")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("∫ x<sup>n</sup> dx = ______, n ≠ –1.", ["x<sup>n+1</sup>/(n + 1) + c", "x<sup>n–1</sup>/(n – 1) + c", "n x<sup>n–1</sup> + c", "x<sup>n+1</sup> + c"])
P.Q("∫ (1/x) dx = ______.", ["log|x| + c", "1/x² + c", "–1/x² + c", "x + c"])
P.Q("∫ e<sup>x</sup> dx = ______.", ["e<sup>x</sup> + c", "e<sup>x+1</sup>/(x + 1) + c", "x e<sup>x</sup> + c", "e<sup>–x</sup> + c"])
P.Q("∫ sin x dx = ______.", ["–cos x + c", "cos x + c", "sin x + c", "–sin x + c"])
P.Q("∫ 1/(1 + x²) dx = ______.", ["tan<sup>–1</sup>x + c", "sin<sup>–1</sup>x + c", "log(1 + x²) + c", "1/(1 + x²) + c"])
P.Q("∫ e<sup>x</sup>[f(x) + f′(x)] dx = ______.", ["e<sup>x</sup> f(x) + c", "e<sup>x</sup> f′(x) + c", "f(x) + c", "e<sup>x</sup> + f(x) + c"])
P.Q("∫ x e<sup>x</sup> dx = ______.", ["(x – 1)e<sup>x</sup> + c", "(x + 1)e<sup>x</sup> + c", "x e<sup>x</sup> + c", "x²e<sup>x</sup>/2 + c"])
P.Q("∫ sec x dx = ______.", ["log|sec x + tan x| + c", "log|sec x – tan x| + c", "sec x tan x + c", "tan x + c"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("∫ cos x dx = ______.")
P.Q("If ∫ f(x) dx = F(x) + c, then d/dx[F(x)] = ______.")
P.Q("The formula for integration by parts is ∫ u v dx = ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The integral of a function is unique, without any constant.")
P.Q("∫ (f(x) + g(x)) dx = ∫ f(x) dx + ∫ g(x) dx.")
P.Q("∫ tan x dx = log|cos x| + c.")
P.sub("Match the pairs:")
P.Q("Match the integrals in Column A with their values in Column B (constants of integration omitted).", keep=True)
P.table([("Column A", "Column B"), ("1. ∫ 2x dx", "a. x²"), ("2. ∫ e<sup>x</sup> dx", "b. e<sup>x</sup>"), ("3. ∫ log x dx", "c. x log x – x"), ("4. ∫ 1/(1 + x²) dx", "d. tan<sup>–1</sup>x")])
P.sub("Name the following:")
P.Q("The arbitrary constant added to an indefinite integral.")
P.Q("The method of integration used for ∫ x e<sup>x</sup> dx.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows four curves A, B, C and D, members of the family of the integral curves of f(x) = 2x. The curve B passes through the origin.", keep=True); P.picture(f1, 7.0)
P.parts(["(a) Write the equation of the family of curves obtained by integrating 2x.", "(b) Write the equations of the curves B and A, if A is 1 unit below B.", "(c) Is the slope of the curves the same at x = 1? Give its value."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Evaluate ∫ (3x² + 2x + 1) dx.",
          "Evaluate ∫ (sin x + cos x) dx.",
          "Evaluate ∫ e<sup>2x</sup> dx.",
          "Evaluate ∫ dx/(x² + 4).",
          "Evaluate ∫ (1/(x log x)) dx.",
          "Evaluate ∫ x e<sup>x</sup> dx.",
          "Evaluate ∫ log x dx.",
          "Evaluate ∫ sin x cos²x dx.",
          "Evaluate ∫ dx/(x² – 1)."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Evaluate ∫ e<sup>x</sup>(sin x + cos x) dx.",
          "Evaluate ∫ cos³x dx.",
          "Evaluate ∫ sec x dx.",
          "Evaluate ∫ x² e<sup>x</sup> dx.",
          "Evaluate ∫ (x + 1)/(x² + 2x + 5) dx.",
          "Evaluate ∫ dx/(x(x + 1)) using partial fractions.",
          "Evaluate ∫ tan<sup>–1</sup>x dx."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Evaluate ∫ (2x + 3)/((x – 1)(x + 2)) dx using partial fractions.",
          "Evaluate ∫ e<sup>x</sup> sin x dx.",
          "Evaluate ∫ dx/√(x² + 4x + 13).",
          "Derive the formula ∫ dx/(a² – x²) = (1/2a) log|(a + x)/(a – x)| + c."]: P.Q(q)
done(P, "L2_Ch03_Indefinite_Integration", "Indefinite Integration")
