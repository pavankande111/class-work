from l import *
import sympy as sp
x, a, b = sp.symbols("x a b", positive=True)
A1 = sp.integrate(2 * sp.sqrt(x) - x, (x, 0, 4)); assert A1 == sp.Rational(8, 3)
assert sp.integrate(x - x**2, (x, 0, 1)) == sp.Rational(1, 6) and sp.integrate(sp.sin(x), (x, 0, sp.pi)) == 2
assert sp.simplify(4 * sp.integrate(sp.sqrt(4 - x**2), (x, 0, 2)) - 4 * sp.pi) == 0
assert sp.simplify(4 * sp.integrate(3 * sp.sqrt(1 - x**2 / 4), (x, 0, 2)) - 6 * sp.pi) == 0
f, ax = canvas(4.2, 3.8)
axes(ax, (-1, 6), (-1, 5), grid=True)
xs_ = np.linspace(0, 4, 200); ax.fill_between(xs_, xs_, 2 * np.sqrt(xs_), color="#9DC3E6", alpha=0.7, zorder=1)
xx = np.linspace(0, 4.6, 200); ax.plot(xx, 2 * np.sqrt(xx), color="#1F4E79", lw=2); ax.plot(xx, -2 * np.sqrt(xx), color="#1F4E79", lw=2, ls=":")
ax.plot([-0.5, 4.8], [-0.5, 4.8], color="#C00000", lw=1.8)
dot(ax, (0, 0), "O", off=(-0.3, -0.3), c="#222"); dot(ax, (4, 4), "P", off=(0.0, 0.4), c="#222")
txt(ax, (2.6, 3.9), "C₁", fs=12, color="#1F4E79", fontweight="bold"); txt(ax, (4.8, 5.1), "L", fs=12, color="#C00000", fontweight="bold"); txt(ax, (2.6, 2.1), "S", fs=13, fontweight="bold")
for xv in range(1, 6): ax.text(xv, -0.4, str(xv), ha="center", va="center", fontsize=7)
for yv in range(1, 5): ax.text(-0.3, yv, str(yv), ha="center", va="center", fontsize=7)
ax.set_xlim(-1.4, 6.9); ax.set_ylim(-1.2, 5.9)
f1 = save(f, "areabtw")
P = new2("Application of Definite Integration")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The area of the region bounded by the curve y = f(x) ≥ 0, the X-axis and the lines x = a and x = b is ______.", ["∫<sub>a</sub><sup>b</sup> f(x) dx", "∫<sub>a</sub><sup>b</sup> x dy", "f(b) – f(a)", "(b – a)f(a)"])
P.Q("The area of the circle x² + y² = a² is ______.", ["πa²", "2πa", "πa", "2πa²"])
P.Q("The area of the ellipse x²/a² + y²/b² = 1 is ______.", ["πab", "π(a + b)", "2πab", "π(a² + b²)"])
P.Q("The area bounded by y = sin x, the X-axis and the lines x = 0, x = π is ______.", ["2", "1", "0", "π"])
P.Q("The area enclosed by y = x and y = x² is ______.", ["1/6", "1/3", "1/2", "1/4"])
P.Q("The area bounded by the curve x = g(y), the Y-axis and the lines y = c, y = d is ______.", ["∫<sub>c</sub><sup>d</sup> g(y) dy", "∫<sub>c</sub><sup>d</sup> g(x) dx", "g(d) – g(c)", "(d – c) g(c)"])
P.Q("The area between the parabola y² = 4x and the line y = x is ______.", ["8/3", "16/3", "4/3", "32/3"])
P.Q("The area of the region bounded by y = x², the X-axis and the lines x = 0 and x = 2 is ______.", ["8/3", "4", "8", "2/3"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The area under the curve y = f(x) ≥ 0 between x = a and x = b is given by the definite integral ______.")
P.Q("The area of the region bounded by two curves y = f(x) and y = g(x), with f(x) ≥ g(x), between x = a and x = b is ______.")
P.Q("The area of a circle of radius 2 is ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The area under a curve is always negative if the curve lies below the X-axis, and the area must be taken as its absolute value.")
P.Q("The area of the ellipse x²/9 + y²/4 = 1 is 6π.")
P.Q("The curves y = x² and y = x intersect at the points (0, 0) and (1, 1).")
P.sub("Match the pairs:")
P.Q("Match the regions in Column A with their areas in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Circle x² + y² = 4", "a. 4π"), ("2. Ellipse x²/4 + y²/1 = 1", "b. 2π"), ("3. Region between y = x and y = x²", "c. 1/6"), ("4. Region under y = sin x from 0 to π", "d. 2")])
P.sub("Name the following:")
P.Q("The curve y² = 4ax.")
P.Q("The points where the line y = x meets the parabola y² = 4x.")
P.sub("Observe the figure and answer:")
P.Q("The shaded region S is bounded by the parabola C₁: y² = 4x (upper half) and the line L: y = x.", keep=True); P.picture(f1, 7.0)
P.parts(["(a) Find the coordinates of the point P.", "(b) Write the definite integral for the area of S.", "(c) Evaluate the area of S."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Find the area of the region bounded by y = x², the X-axis and the lines x = 0 and x = 2.",
          "Find the area under the curve y = sin x from x = 0 to x = π.",
          "Find the area of the region bounded by the line y = 2x, the X-axis and the line x = 3.",
          "Find the area of the circle x² + y² = 4.",
          "Find the area of the region between the curves y = x and y = x².",
          "Find the area bounded by the curve y = 1/x, the X-axis and the lines x = 1 and x = e.",
          "Find the area of the region bounded by x = y², the Y-axis and the lines y = 0 and y = 2.",
          "Find the area of the ellipse x²/9 + y²/4 = 1.",
          "Find the area enclosed by the line x + y = 2 and the coordinate axes."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Find the area of the region bounded by the parabola y² = 4x and the line y = x.",
          "Find the area of the region enclosed between the curves y = x² and y = x.",
          "Derive the area of the circle x² + y² = a² using integration.",
          "Find the area of the region bounded by y = |x| and y = 2.",
          "Find the area bounded by the curve y = x³, the X-axis and the lines x = –1 and x = 1.",
          "Find the area of the region bounded by the parabola y² = 4ax and its latus rectum.",
          "Find the area of the triangle formed by the lines y = x, y = 2x and x = 2."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Derive the formula for the area of the ellipse x²/a² + y²/b² = 1.",
          "Find the area common to the parabolas y² = 4x and x² = 4y.",
          "Find the area of the region between the parabola y = x² and the line y = 4.",
          "Find the area of the region bounded by the circle x² + y² = 4 and the line x + y = 2 (the smaller part)."]: P.Q(q)
done(P, "L2_Ch05_Application_of_Definite_Integration", "Application of Definite Integration")
