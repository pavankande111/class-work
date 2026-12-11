from l import *
import sympy as sp
x = sp.symbols("x")
I = lambda f, a, b: sp.integrate(f, (x, a, b))
assert I(x**2, 0, 2) == sp.Rational(8, 3) and I(sp.sin(x), 0, sp.pi) == 2 and sp.simplify(I(sp.exp(x), 0, 1) - (sp.E - 1)) == 0
assert I(x**3, -1, 1) == 0 and sp.simplify(I(sp.sin(x)**2, 0, sp.pi / 2) - sp.pi / 4) == 0 and sp.simplify(I(1 / x, 1, 2) - sp.log(2)) == 0
assert sp.simplify(I(sp.sin(x) / (sp.sin(x) + sp.cos(x)), 0, sp.pi / 2) - sp.pi / 4) == 0 and I(3 * x**2 + 1, 0, 1) == 2
f, ax = canvas(4.2, 3.4)
axes(ax, (-0.5, 3), (-0.5, 5), grid=True)
xx = np.linspace(0, 2.4, 200); xs_ = np.linspace(0, 2, 100)
ax.fill_between(xs_, 0, xs_**2, color="#9DC3E6", alpha=0.7, zorder=1); ax.plot(xx, xx**2, color="#1F4E79", lw=2, zorder=3)
ax.plot([2, 2], [0, 4], color="#C00000", lw=1.6, ls="--"); dot(ax, (2, 4), "P", off=(-0.3, 0.25), c="#222")
txt(ax, (1.1, 1.2), "S", fs=13, fontweight="bold", color="#1F4E79"); txt(ax, (2.0, -0.5), "2", fs=9); txt(ax, (0.0, -0.5), "", fs=1)
txt(ax, (0.6, 3.7), "y = x²", fs=11, color="#1F4E79")
ax.set_xlim(-1.0, 3.9); ax.set_ylim(-1.0, 5.9)
for yv in range(1, 5): ax.text(-0.3, yv, str(yv), ha="center", va="center", fontsize=7)
f1 = save(f, "area")
P = new2("Definite Integration")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("∫<sub>0</sub><sup>2</sup> x² dx = ______.", ["8/3", "4", "2/3", "8"])
P.Q("∫<sub>0</sub><sup>π</sup> sin x dx = ______.", ["2", "0", "1", "–2"])
P.Q("∫<sub>–a</sub><sup>a</sup> f(x) dx = 0, if f is ______.", ["an odd function", "an even function", "a constant", "periodic"])
P.Q("∫<sub>a</sub><sup>b</sup> f(x) dx = ______.", ["–∫<sub>b</sub><sup>a</sup> f(x) dx", "∫<sub>b</sub><sup>a</sup> f(x) dx", "f(b) – f(a) only", "0"])
P.Q("∫<sub>0</sub><sup>a</sup> f(x) dx = ∫<sub>0</sub><sup>a</sup> ______ dx.", ["f(a – x)", "f(a + x)", "f(x – a)", "–f(x)"])
P.Q("∫<sub>0</sub><sup>1</sup> e<sup>x</sup> dx = ______.", ["e – 1", "e", "1 – e", "e + 1"])
P.Q("∫<sub>1</sub><sup>2</sup> (1/x) dx = ______.", ["log 2", "1/2", "log 1", "2"])
P.Q("∫<sub>0</sub><sup>π/2</sup> sin x/(sin x + cos x) dx = ______.", ["π/4", "π/2", "0", "1"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The fundamental theorem of integral calculus states that ∫<sub>a</sub><sup>b</sup> f(x) dx = ______, where F′(x) = f(x).")
P.Q("∫<sub>–1</sub><sup>1</sup> x³ dx = ______.")
P.Q("∫<sub>0</sub><sup>a</sup> f(x) dx is the area under the curve y = f(x) from x = 0 to x = ______ (for f(x) ≥ 0).")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("A definite integral is always a function of x.")
P.Q("∫<sub>a</sub><sup>b</sup> f(x) dx = ∫<sub>a</sub><sup>b</sup> f(a + b – x) dx.")
P.Q("∫<sub>0</sub><sup>2a</sup> f(x) dx = 2∫<sub>0</sub><sup>a</sup> f(x) dx whenever f(2a – x) = f(x).")
P.sub("Match the pairs:")
P.Q("Match the definite integrals in Column A with their values in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. ∫<sub>0</sub><sup>1</sup> 2x dx", "a. 1"), ("2. ∫<sub>0</sub><sup>π</sup> sin x dx", "b. 2"), ("3. ∫<sub>1</sub><sup>2</sup> (1/x) dx", "c. log 2"), ("4. ∫<sub>0</sub><sup>2</sup> x² dx", "d. 8/3")])
P.sub("Name the following:")
P.Q("The theorem that connects differentiation and integration.")
P.Q("The property ∫<sub>a</sub><sup>b</sup> f(x) dx = ∫<sub>a</sub><sup>c</sup> f(x) dx + ∫<sub>c</sub><sup>b</sup> f(x) dx.")
P.sub("Observe the figure and answer:")
P.Q("The shaded region S in the figure is bounded by the curve y = x², the X-axis and the line x = 2.", keep=True); P.picture(f1, 7.0)
P.parts(["(a) Write the definite integral that gives the area of S.", "(b) Evaluate it.", "(c) Find the coordinates of the point P."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Evaluate ∫<sub>0</sub><sup>1</sup> (3x² + 1) dx.",
          "Evaluate ∫<sub>0</sub><sup>π</sup> sin x dx.",
          "Evaluate ∫<sub>1</sub><sup>2</sup> (1/x) dx.",
          "Evaluate ∫<sub>–1</sub><sup>1</sup> x³ dx without integrating, giving the reason.",
          "Evaluate ∫<sub>0</sub><sup>1</sup> e<sup>x</sup> dx.",
          "State any four properties of definite integrals.",
          "Evaluate ∫<sub>0</sub><sup>π/2</sup> sin²x dx.",
          "If ∫<sub>0</sub><sup>a</sup> (2x + 1) dx = 6, find a (a > 0).",
          "Evaluate ∫<sub>0</sub><sup>2</sup> |x – 1| dx."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Prove that ∫<sub>0</sub><sup>a</sup> f(x) dx = ∫<sub>0</sub><sup>a</sup> f(a – x) dx.",
          "Evaluate ∫<sub>0</sub><sup>π/2</sup> sin x/(sin x + cos x) dx.",
          "Evaluate ∫<sub>0</sub><sup>π/2</sup> cos²x dx.",
          "Evaluate ∫<sub>1</sub><sup>e</sup> log x dx.",
          "Evaluate ∫<sub>0</sub><sup>1</sup> x e<sup>x</sup> dx.",
          "Evaluate ∫<sub>–π/2</sub><sup>π/2</sup> sin³x dx.",
          "Evaluate ∫<sub>0</sub><sup>1</sup> dx/(1 + x²)."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Evaluate ∫<sub>0</sub><sup>π</sup> x sin x dx.",
          "Prove that ∫<sub>–a</sub><sup>a</sup> f(x) dx = 2∫<sub>0</sub><sup>a</sup> f(x) dx if f is even, and = 0 if f is odd.",
          "Evaluate ∫<sub>0</sub><sup>π/2</sup> √(sin x)/(√(sin x) + √(cos x)) dx.",
          "Evaluate ∫<sub>0</sub><sup>1</sup> (x + 1)/(x² + 2x + 5) dx."]: P.Q(q)
done(P, "L2_Ch04_Definite_Integration", "Definite Integration")
