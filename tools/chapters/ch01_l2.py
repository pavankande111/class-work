from l import *
import sympy as sp
x, t = sp.symbols("x t", positive=True)
assert sp.simplify(sp.diff(sp.sin(x**2), x) - 2 * x * sp.cos(x**2)) == 0
assert sp.simplify(sp.diff(sp.log(sp.sin(x)), x) - sp.cot(x)) == 0
assert sp.simplify(sp.diff(x**x, x) - x**x * (1 + sp.log(x))) == 0
assert sp.simplify(sp.diff(sp.asin(x**2), x) - 2 * x / sp.sqrt(1 - x**4)) == 0
assert sp.simplify(sp.diff(x * sp.log(x), x, 2) - 1 / x) == 0
assert sp.simplify(sp.diff(2 * t, t) / sp.diff(t**2, t) - 1 / t) == 0
# tangent/normal to y = x^2 at (1, 1): slope 2; tangent y = 2x - 1 ; normal y = -x/2 + 3/2  (x + 2y = 3)
assert 2 * 1 - 1 == 1 and -0.5 * 1 + 1.5 == 1
f, ax = canvas(4.2, 3.4)
axes(ax, (-2, 3), (-1, 5), grid=True)
xx = np.linspace(-2, 2.2, 200); ax.plot(xx, xx**2, color="#1F4E79", lw=2)
xt = np.array([0, 2.4]); ax.plot(xt, 2 * xt - 1, color="#C00000", lw=1.8)
xn = np.array([-1.2, 3]); ax.plot(xn, -0.5 * xn + 1.5, color="#548235", lw=1.8)
dot(ax, (1, 1), "P", off=(0.3, -0.35), c="#222")
txt(ax, (2.3, 4.0), "T", fs=13, color="#C00000", fontweight="bold"); txt(ax, (-1.3, 2.4), "N", fs=13, color="#548235", fontweight="bold")
txt(ax, (-1.4, 4.2), "y = x²", fs=11, color="#1F4E79")
for xv in range(-2, 4):
    if xv: ax.text(xv, -0.45, str(xv), ha="center", va="center", fontsize=7)
for yv in range(1, 6): ax.text(-0.3, yv, str(yv), ha="center", va="center", fontsize=7)
ax.set_xlim(-2.6, 3.9); ax.set_ylim(-1.1, 5.9)
f1 = save(f, "tan")
P = new2("Differentiation")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("If y = sin(x²), then dy/dx = ______.", ["2x cos(x²)", "cos(x²)", "2x sin(x²)", "–2x cos(x²)"])
P.Q("If y = log(sin x), then dy/dx = ______.", ["cot x", "tan x", "1/sin x", "cos x"])
P.Q("d/dx (sin<sup>–1</sup>x) = ______, for |x| < 1.", ["1/√(1 – x²)", "–1/√(1 – x²)", "1/(1 + x²)", "1/√(x² – 1)"])
P.Q("d/dx (tan<sup>–1</sup>x) = ______.", ["1/(1 + x²)", "–1/(1 + x²)", "1/(1 – x²)", "sec²x"])
P.Q("If y = e<sup>3x+2</sup>, then dy/dx = ______.", ["3e<sup>3x+2</sup>", "e<sup>3x+2</sup>", "(3x + 2)e<sup>3x+1</sup>", "3e<sup>x</sup>"])
P.Q("If x = t² and y = 2t, then dy/dx = ______.", ["1/t", "t", "2t", "1/(2t)"])
P.Q("If y = x<sup>4</sup>, then d²y/dx² = ______.", ["12x²", "4x³", "24x", "12x³"])
P.Q("For the curve x² + y² = 25, dy/dx at the point (3, 4) is ______.", ["–3/4", "3/4", "–4/3", "4/3"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The chain rule states that if y = f(u) and u = g(x), then dy/dx = ______.")
P.Q("The derivative of a<sup>x</sup> with respect to x is ______.")
P.Q("The technique used to differentiate functions of the type [f(x)]<sup>g(x)</sup> is called ______ differentiation.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The derivative of e<sup>x</sup> is e<sup>x</sup>.")
P.Q("The derivative of a constant function is 1.")
P.Q("If x = f(t) and y = g(t), then dy/dx = (dy/dt)/(dx/dt), provided dx/dt ≠ 0.")
P.sub("Match the pairs:")
P.Q("Match the functions in Column A with their derivatives in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. log x", "a. 1/x"), ("2. e<sup>2x</sup>", "b. 2e<sup>2x</sup>"), ("3. cos x", "c. –sin x"), ("4. x<sup>x</sup>", "d. x<sup>x</sup>(1 + log x)")])
P.sub("Name the following:")
P.Q("The geometrical meaning of the derivative dy/dx at a point of a curve.")
P.Q("The rule used to differentiate a function of a function.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows the curve y = x², the tangent T and the normal N at the point P(1, 1).", keep=True); P.picture(f1, 7.0)
P.parts(["(a) Find the slope of the tangent T at P.", "(b) Write the slope of the normal N.", "(c) Write the equations of the tangent and of the normal at P."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Differentiate sin(x²) with respect to x.",
          "Differentiate log(sin x) with respect to x.",
          "Differentiate e<sup>3x+2</sup> with respect to x.",
          "Differentiate tan<sup>–1</sup>(2x) with respect to x.",
          "If x² + y² = 25, find dy/dx at the point (3, 4).",
          "If x = t² and y = 2t, find dy/dx.",
          "If y = x log x, find d²y/dx².",
          "Differentiate sin<sup>–1</sup>(x²) with respect to x.",
          "If y = e<sup>2x</sup>, show that d²y/dx² = 4y."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Differentiate x<sup>x</sup> with respect to x.",
          "If y = sin<sup>–1</sup>(2x√(1 – x²)), find dy/dx for –1/√2 < x < 1/√2.",
          "If x = a(θ – sin θ) and y = a(1 – cos θ), find dy/dx.",
          "If x³ + y³ = 3axy, find dy/dx.",
          "Differentiate (sin x)<sup>x</sup> with respect to x.",
          "If y = A cos(log x) + B sin(log x), show that x² y″ + x y′ + y = 0.",
          "Find the derivative of tan<sup>–1</sup>((1 + x)/(1 – x)) with respect to x."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Find the equations of the tangent and the normal to the curve y = x² at the point (1, 1).",
          "Find the equations of the tangent and the normal to the curve x² + y² = 25 at the point (3, 4).",
          "Differentiate x<sup>x</sup> + (sin x)<sup>cos x</sup> with respect to x.",
          "If y = e<sup>ax</sup> cos bx, show that y″ – 2a y′ + (a² + b²) y = 0."]: P.Q(q)
done(P, "L2_Ch01_Differentiation", "Differentiation")
