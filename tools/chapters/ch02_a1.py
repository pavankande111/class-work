from a1 import *

# F1: parabola y = x^2 - 5x + 6, roots at 2 and 3
f, ax = canvas(4.0, 3.2)
grid(ax, (-1, 6), (-1, 7))
xs = np.linspace(-0.18, 5.18, 200); ax.plot(xs, xs**2 - 5 * xs + 6, color="#1F4E79", lw=2)
dot(ax, (2, 0), "A", (0.0, -0.55)); dot(ax, (3, 0), "B", (0.0, -0.55)); dot(ax, (0, 6), "C", (0.45, 0.2))
ax.text(4.1, 5.2, "y = x² – 5x + 6", fontsize=9, color="#1F4E79", fontweight="bold")
f1 = save(f, "para")

# F2: rectangle of area 60 sq m, length = breadth + 4
f, ax = canvas(3.6, 2.0)
ax.add_patch(plt.Rectangle((0, 0), 5.0, 2.4, fc="#E2F0D9", ec=INK, lw=1.6))
txt(ax, (2.5, -0.35), "x + 4"); txt(ax, (-0.55, 1.2), "x"); txt(ax, (2.5, 1.2), "Area = 60 m²", fs=10)
f2 = save(f, "rect")

P = new("Quadratic Equations")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("Which of the following is a quadratic equation?", ["x<sup>2</sup> + 2x + 1 = 0", "x<sup>3</sup> – x = 0", "2x + 3 = 0", "x + y = 0"])
P.Q("The standard form of a quadratic equation is ______.", ["ax<sup>2</sup> + bx + c = 0, a ≠ 0", "ax + b = 0", "ax<sup>3</sup> + bx<sup>2</sup> + c = 0", "ax<sup>2</sup> + bx + c = 0, a = 0"])
P.Q("The discriminant of ax<sup>2</sup> + bx + c = 0 is ______.", ["b<sup>2</sup> – 4ac", "b<sup>2</sup> + 4ac", "4ac – b<sup>2</sup>", "a<sup>2</sup> – 4bc"])
P.Q("If the discriminant is negative, the roots of the quadratic equation are ______.", ["real and distinct", "real and equal", "not real", "rational"])
P.Q("The roots of x<sup>2</sup> – 5x + 6 = 0 are ______.", ["2 and 3", "–2 and –3", "1 and 6", "–1 and –6"])
P.Q("The sum of the roots of x<sup>2</sup> – 7x + 12 = 0 is ______.", ["12", "7", "–7", "–12"])
P.Q("The product of the roots of 2x<sup>2</sup> – 5x + 3 = 0 is ______.", ["3/2", "5/2", "–3/2", "2/3"])
P.Q("The quadratic formula for ax<sup>2</sup> + bx + c = 0 is x = ______.", ["(–b ± √(b<sup>2</sup> – 4ac)) / 2a", "(b ± √(b<sup>2</sup> – 4ac)) / a", "(–b ± √(b<sup>2</sup> + 4ac)) / 2a", "(–b ± √(b<sup>2</sup> – 4ac)) / a"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The roots of the equation x<sup>2</sup> – 4 = 0 are ______.")
P.Q("A quadratic equation has at most ______ roots.")
P.Q("If b<sup>2</sup> – 4ac = 0, the roots of the equation are real and ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Every quadratic equation has two real roots.")
P.Q("The equation x<sup>2</sup> + 1 = 0 has real roots.")
P.Q("If α and β are the roots of ax<sup>2</sup> + bx + c = 0, then α + β = –b/a.")
P.sub("Match the pairs:")
P.Q("Match the discriminant in Column A with the nature of roots in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. b<sup>2</sup> – 4ac > 0", "a. Roots are not real"), ("2. b<sup>2</sup> – 4ac = 0", "b. Real and distinct roots"), ("3. b<sup>2</sup> – 4ac < 0", "c. Real and equal roots")])
P.sub("Observe the figure and answer:")
P.Q("The figure shows the graph of y = x<sup>2</sup> – 5x + 6.", keep=True); P.picture(f1, 6.0)
P.parts(["(a) Write the co-ordinates of the points A and B where the graph meets the X-axis.", "(b) Write the roots of the equation x<sup>2</sup> – 5x + 6 = 0."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Write the quadratic equation (x + 2)(x – 3) = 0 in the standard form and state a, b and c.",
          "Find the roots of x<sup>2</sup> – 5x + 6 = 0 by factorisation.",
          "Find the roots of 2x<sup>2</sup> – 7x + 3 = 0 by factorisation.",
          "Find the discriminant of 2x<sup>2</sup> – 4x + 3 = 0 and state the nature of its roots.",
          "Find the sum and the product of the roots of 3x<sup>2</sup> – 9x + 5 = 0.",
          "Form a quadratic equation whose roots are 3 and –4.",
          "Find the value of k for which the equation x<sup>2</sup> + kx + 9 = 0 has real and equal roots.",
          "Solve by completing the square: x<sup>2</sup> + 8x – 9 = 0.",
          "Check whether x = 2 is a root of x<sup>2</sup> – 3x + 2 = 0."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Solve x<sup>2</sup> – 6x + 4 = 0 using the quadratic formula.",
          "Solve 2x<sup>2</sup> + 5x – 3 = 0 using the quadratic formula.",
          "Solve x<sup>2</sup> – 4x – 1 = 0 by completing the square.",
          "Derive the quadratic formula by completing the square for ax<sup>2</sup> + bx + c = 0.",
          "The product of two consecutive positive integers is 306. Find the integers.",
          "The length of a rectangle exceeds its breadth by 4 m and its area is 60 m<sup>2</sup>. Find the length and the breadth (see figure).",
          "Find the values of k for which the equation kx<sup>2</sup> – 6x + 3 = 0 has two real and equal roots."]: P.Q(q)
P.picture(f2, 5.0)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["The sum of the squares of two consecutive odd positive integers is 290. Find the integers.",
          "A train travels 360 km at a uniform speed. If the speed had been 5 km/h more, it would have taken 1 hour less for the same journey. Find the speed of the train.",
          "The age of a father is 3 times the age of his son. The product of their ages is 147. Find their ages.",
          "If α and β are the roots of 2x<sup>2</sup> – 5x + 1 = 0, find α + β, αβ and α<sup>2</sup> + β<sup>2</sup>."]: P.Q(q)
done(P, "A1_Ch02_Quadratic_Equations", "Quadratic Equations")
