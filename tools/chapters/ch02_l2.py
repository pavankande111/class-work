from l import *
import sympy as sp
x = sp.symbols("x"); fx = x**3 - 3 * x
assert sp.solve(sp.diff(fx, x), x) == [-1, 1] and fx.subs(x, -1) == 2 and fx.subs(x, 1) == -2 and sp.diff(fx, x, 2).subs(x, -1) < 0 and sp.diff(fx, x, 2).subs(x, 1) > 0
assert abs(math.sqrt(25.1) - 5.01) < 1e-3 and 2 * math.pi * 5 * 2 == 20 * math.pi
f, ax = canvas(4.4, 3.6)
axes(ax, (-2.5, 2.5), (-3, 3), grid=True)
xx = np.linspace(-2.1, 2.1, 300); ax.plot(xx, xx**3 - 3 * xx, color="#1F4E79", lw=2)
dot(ax, (-1, 2), "A", off=(-0.35, 0.3), c="#C00000"); dot(ax, (1, -2), "B", off=(0.35, -0.3), c="#C00000")
ax.plot([-1.6, -0.4], [2, 2], color="#999", lw=0.9, ls=":"); ax.plot([0.4, 1.6], [-2, -2], color="#999", lw=0.9, ls=":")
for xv in (-2, -1, 1, 2): ax.text(xv, -0.4 if xv != 1 else 0.4, str(xv), ha="center", va="center", fontsize=7)
for yv in (-2, 2): ax.text(-0.3, yv, str(yv), ha="center", va="center", fontsize=7)
ax.set_xlim(-3.0, 3.4); ax.set_ylim(-3.5, 3.8)
f1 = save(f, "cubic")
P = new2("Applications of Derivatives")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The slope of the tangent to the curve y = x² at the point (1, 1) is ______.", ["2", "1", "1/2", "–2"])
P.Q("A function f is increasing on an interval if f′(x) ______ on that interval.", ["> 0", "< 0", "= 0", "does not exist"])
P.Q("If f″(c) < 0 and f′(c) = 0, then f has a ______ at x = c.", ["local maximum", "local minimum", "point of inflection", "none of these"])
P.Q("The rate of change of the area of a circle with respect to its radius r is ______.", ["2πr", "πr²", "πr", "2π"])
P.Q("The slope of the normal to the curve y = x³ at (1, 1) is ______.", ["–1/3", "3", "1/3", "–3"])
P.Q("The approximate value of √25.1 is ______.", ["5.01", "5.1", "5.001", "5.05"])
P.Q("The function f(x) = x³ – 3x is decreasing in the interval ______.", ["(–1, 1)", "(1, ∞)", "(–∞, –1)", "(–∞, ∞)"])
P.Q("The minimum value of f(x) = x + 1/x for x > 0 is ______.", ["2", "1", "0", "1/2"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("If dy/dx is negative at a point, the function is ______ at that point.")
P.Q("A point at which f′(x) = 0 is called a ______ point.")
P.Q("The equation of the tangent to y = f(x) at (x₁, y₁) is ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The tangent and the normal to a curve at a point are perpendicular to each other.")
P.Q("A function can have only one local maximum.")
P.Q("If dy/dt is the rate of change of y with respect to time, then dy/dt = (dy/dx)(dx/dt).")
P.sub("Match the pairs:")
P.Q("Match the conditions in Column A with the conclusions in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. f′(x) > 0 on (a, b)", "a. f is increasing"), ("2. f′(x) < 0 on (a, b)", "b. f is decreasing"), ("3. f′(c) = 0, f″(c) > 0", "c. local minimum at c"), ("4. f′(c) = 0, f″(c) < 0", "d. local maximum at c")])
P.sub("Name the following:")
P.Q("The line through the point of contact of a curve, perpendicular to the tangent.")
P.Q("The value of a function at a local maximum point.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows the graph of f(x) = x³ – 3x with the points A and B where the tangent is horizontal.", keep=True); P.picture(f1, 7.0)
P.parts(["(a) Write the coordinates of A and B.", "(b) In which intervals is f increasing and in which is it decreasing?", "(c) State the nature (maximum/minimum) of f at A and at B."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Find the slope of the tangent to the curve y = x³ – 3x at x = 2.",
          "The radius of a circle increases at 2 cm/s. Find the rate of increase of its area when r = 5 cm.",
          "Find the approximate value of √25.1 using differentials.",
          "Find the intervals in which f(x) = x² – 4x is increasing.",
          "Find the equation of the tangent to the curve y = x³ at the point (1, 1).",
          "Find the critical points of f(x) = x³ – 3x.",
          "State the conditions for a function to have a local minimum at x = c (second derivative test).",
          "The side of a square increases at 3 cm/s. At what rate does its area increase when the side is 4 cm?",
          "Find the maximum value of f(x) = 3 – (x – 1)²."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Find the intervals in which f(x) = x³ – 3x is increasing and decreasing.",
          "Find the local maximum and local minimum values of f(x) = x³ – 3x.",
          "Find the equations of the tangent and the normal to y = x³ at (1, 1).",
          "The volume of a spherical balloon is increasing at 10 cm³/s. Find the rate of increase of the radius when r = 5 cm.",
          "Show that of all rectangles of perimeter 20 cm, the square has the maximum area.",
          "Find the approximate value of (1.02)<sup>5</sup> using differentials.",
          "A ladder 5 m long leans against a wall. Its foot slides away from the wall at 1 m/s. How fast is the top of the ladder sliding down the wall when the foot is 3 m from the wall?"]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["An open box is made from a square sheet of side 12 cm by cutting equal squares from the four corners and folding up the sides. Find the side of the square to be cut so that the volume of the box is maximum, and find the maximum volume.",
          "Find the maximum and minimum values of f(x) = 2x³ – 9x² + 12x + 5.",
          "Find the equations of the tangents to the curve y = x² – 4x + 3 which are parallel to the line 2x – y + 5 = 0.",
          "A wire of length 36 cm is cut into two pieces. One piece is bent into a square and the other into a circle. Find the length of each piece for which the sum of the areas is minimum."]: P.Q(q)
done(P, "L2_Ch02_Applications_of_Derivatives", "Applications of Derivatives")
