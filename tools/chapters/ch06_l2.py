from l import *
import sympy as sp
x = sp.symbols("x"); y = sp.Function("y")
# verification of the standard solutions used in the questions
chk = lambda ode, sol: sp.simplify(ode.lhs.subs(y(x), sol).doit() - ode.rhs.subs(y(x), sol).doit()) == 0
assert chk(sp.Eq(y(x).diff(x) + y(x), sp.exp(-x)), (x + 3) * sp.exp(-x))
assert chk(sp.Eq(y(x).diff(x), (x + y(x)) / x), x * sp.log(x) + 2 * x)
assert chk(sp.Eq(y(x).diff(x, 2), 4 * y(x)), 3 * sp.exp(2 * x) + sp.exp(-2 * x))
assert abs(0.5 ** (30 / 10) - 1 / 8) < 1e-12
f, ax = canvas(3.6, 3.6)
axes(ax, (-3.5, 3.5), (-3.5, 3.5), grid=True)
for r, col in [(1, "#C00000"), (2, "#1F4E79"), (3, "#548235")]: ax.add_patch(Circle((0, 0), r, fc="none", ec=col, lw=1.8))
ax.plot([0, 1.414], [0, 1.414], color="#777", lw=1.0, ls="--"); txt(ax, (0.55, 1.05), "r", fs=11, fontstyle="italic")
for xv in (-3, -2, -1, 1, 2, 3): ax.text(xv, -0.35, str(xv), ha="center", va="center", fontsize=7)
for yv in (-3, -2, -1, 1, 2, 3): ax.text(-0.3, yv, str(yv), ha="center", va="center", fontsize=7)
ax.set_xlim(-4, 4.3); ax.set_ylim(-4, 4.3)
f1 = save(f, "circ")
P = new2("Differential Equations")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The order of the differential equation d²y/dx² + (dy/dx)³ + y = 0 is ______.", ["2", "3", "1", "0"])
P.Q("The degree of the differential equation (d²y/dx²)³ + dy/dx = 0 is ______.", ["3", "2", "1", "not defined"])
P.Q("The general solution of dy/dx = 2x is ______.", ["y = x² + c", "y = 2x² + c", "y = x + c", "y = 2x + c"])
P.Q("The number of arbitrary constants in the general solution of a differential equation of order n is ______.", ["n", "n + 1", "n – 1", "2n"])
P.Q("The integrating factor of dy/dx + y = e<sup>–x</sup> is ______.", ["e<sup>x</sup>", "e<sup>–x</sup>", "x", "1/x"])
P.Q("The solution of dy/dx = y/x is ______.", ["y = cx", "y = x + c", "y = c/x", "xy = c"])
P.Q("The differential equation of the family of circles x² + y² = r² (r varying) is ______.", ["x + y dy/dx = 0", "x dy/dx + y = 0 only", "dy/dx = x/y", "x dy – y dx = 0"])
P.Q("The differential equation dy/dx = (x + y)/x is ______.", ["homogeneous", "of second degree", "not of the first order", "exact only"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The order of the highest derivative present in a differential equation is called its ______.")
P.Q("The general solution of dy/dx = k y (k constant) is y = ______.")
P.Q("A differential equation of the form dy/dx + P y = Q, where P and Q are functions of x, is called a ______ differential equation.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The general solution of a differential equation of order 2 contains two arbitrary constants.")
P.Q("The degree of the differential equation y″ + sin y′ = 0 is 1.")
P.Q("dy/dx = f(x)·g(y) is a variable separable equation.")
P.sub("Match the pairs:")
P.Q("Match the equations in Column A with their solutions in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. dy/dx = 2x", "a. y = x² + c"), ("2. dy/dx = y", "b. y = c e<sup>x</sup>"), ("3. y″ = 0", "c. y = ax + b"), ("4. dy/dx = –x/y", "d. x² + y² = c")])
P.sub("Name the following:")
P.Q("The solution of a differential equation containing no arbitrary constant.")
P.Q("The factor by which a linear differential equation is multiplied so that its left side becomes the derivative of a product.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows three members of a family of curves with the centre at the origin.", keep=True); P.picture(f1, 6.0)
P.parts(["(a) Write the equation of the family, with r as the parameter.", "(b) Form the differential equation of the family by eliminating r.", "(c) State its order and degree."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Write the order and degree of: (a) y″ + 3y′ + 2y = 0  (b) (y′)² + y = x.",
          "Form the differential equation of the family of curves y = mx, where m is an arbitrary constant.",
          "Form the differential equation of y = A e<sup>2x</sup>.",
          "Verify that y = 3e<sup>2x</sup> + e<sup>–2x</sup> is a solution of y″ = 4y.",
          "Solve dy/dx = 2x.",
          "Solve dy/dx = y/x.",
          "Find the integrating factor of dy/dx + (2/x) y = x.",
          "Solve dy/dx = e<sup>x</sup>.",
          "Find the order and degree of the differential equation of the family of straight lines y = mx + c."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Solve dy/dx = x/y.",
          "Solve dy/dx = e<sup>x+y</sup>.",
          "Solve dy/dx + y = e<sup>–x</sup>.",
          "Solve dy/dx = (x + y)/x.",
          "Form the differential equation of the family of parabolas y = a x², where a is an arbitrary constant.",
          "The rate of growth of a population is proportional to the population present. Write the differential equation and solve it.",
          "Form the differential equation of the family y = A cos x + B sin x."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Solve the differential equation dy/dx + y cot x = 2 cos x.",
          "A radioactive substance has a half-life of 10 years. If the initial amount is N₀, find the amount left after 30 years using N = N₀e<sup>–kt</sup>.",
          "Solve the homogeneous differential equation (x² + y²) dx = 2xy dy.",
          "Solve: x dy/dx + 2y = x², given y = 1 when x = 1."]: P.Q(q)
done(P, "L2_Ch06_Differential_Equations", "Differential Equations")
