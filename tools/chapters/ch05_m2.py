from m2 import *
def grid(ax, xr, yr):
    for x in range(xr[0], xr[1] + 1): ax.plot([x, x], yr, color="#DDD", lw=0.7, zorder=0)
    for y in range(yr[0], yr[1] + 1): ax.plot(xr, [y, y], color="#DDD", lw=0.7, zorder=0)
    ax.annotate("", xy=(xr[1] + 0.4, 0), xytext=(xr[0] - 0.2, 0), arrowprops=dict(arrowstyle="-|>", lw=1.2, color=INK))
    ax.annotate("", xy=(0, yr[1] + 0.4), xytext=(0, yr[0] - 0.2), arrowprops=dict(arrowstyle="-|>", lw=1.2, color=INK))
    for x in range(xr[0], xr[1] + 1):
        if x: ax.text(x, -0.4, str(x), ha="center", va="center", fontsize=7)
    for y in range(yr[0], yr[1] + 1):
        if y: ax.text(-0.35, y, str(y), ha="center", va="center", fontsize=7)
    ax.text(xr[1] + 0.55, -0.35, "X", fontsize=9, fontweight="bold"); ax.text(-0.45, yr[1] + 0.55, "Y", fontsize=9, fontweight="bold")
def dot(ax, p, name, off=(0.0, 0.3)):
    ax.plot(*p, "o", ms=4.5, color="#C00000", zorder=5); ax.text(p[0] + off[0], p[1] + off[1], name, fontsize=10, fontweight="bold", ha="center", va="center")

# F1: distance AB, A(2,3) B(6,6)
f, ax = canvas(3.8, 3.0)
grid(ax, (0, 7), (0, 7)); A, B = (2, 3), (6, 6)
seg(ax, A, B, lw=2, c="#1F4E79"); seg(ax, A, (6, 3), lw=1, ls="--"); seg(ax, (6, 3), B, lw=1, ls="--")
dot(ax, A, "A (2, 3)", (-0.85, 0.1)); dot(ax, B, "B (6, 6)", (0.0, 0.45))
f1 = save(f, "dist")

# F2: slope of line through P(1,1) and Q(4,5)
f, ax = canvas(3.8, 3.0)
grid(ax, (0, 6), (0, 6)); P_, Q_ = (1, 1), (4, 5)
seg(ax, (0.2, 1 + (0.2 - 1) * 4 / 3), (4.8, 1 + (4.8 - 1) * 4 / 3), lw=2, c="#1F4E79")
dot(ax, P_, "P (1, 1)", (0.55, -0.4)); dot(ax, Q_, "Q (4, 5)", (-0.7, 0.2))
f2 = save(f, "slope")

# F3: section formula, A(1,2), B(7,8), P divides AB in 1:2
f, ax = canvas(3.8, 3.0)
grid(ax, (0, 8), (0, 9)); A, B, Pp = (1, 2), (7, 8), (3, 4)
seg(ax, A, B, lw=2, c="#1F4E79")
dot(ax, A, "A (1, 2)", (0.1, -0.45)); dot(ax, B, "B (7, 8)", (-0.2, 0.45)); dot(ax, Pp, "P", (0.35, -0.35))
f3 = save(f, "sec")

# F4: triangle ABC with vertices A(1,1) B(5,1) C(1,4)  (right triangle, 3-4-5)
f, ax = canvas(3.8, 2.8)
grid(ax, (0, 6), (0, 5)); A, B, C = (1, 1), (5, 1), (1, 4)
for p, q in [(A, B), (B, C), (C, A)]: seg(ax, p, q, lw=2, c="#1F4E79")
dot(ax, A, "A (1, 1)", (0.2, -0.45)); dot(ax, B, "B (5, 1)", (0.1, -0.45)); dot(ax, C, "C (1, 4)", (0.0, 0.4))
f4 = save(f, "tri")

P = new("Co-ordinate Geometry")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The distance of the point (3, 4) from the origin is ______.", ["3", "4", "5", "7"])
P.Q("The distance between the points A(x<sub>1</sub>, y<sub>1</sub>) and B(x<sub>2</sub>, y<sub>2</sub>) is ______.", ["√[(x<sub>2</sub> – x<sub>1</sub>)<sup>2</sup> + (y<sub>2</sub> – y<sub>1</sub>)<sup>2</sup>]", "(x<sub>2</sub> – x<sub>1</sub>) + (y<sub>2</sub> – y<sub>1</sub>)", "√[(x<sub>2</sub> + x<sub>1</sub>)<sup>2</sup> + (y<sub>2</sub> + y<sub>1</sub>)<sup>2</sup>]", "(x<sub>2</sub> – x<sub>1</sub>)(y<sub>2</sub> – y<sub>1</sub>)"])
P.Q("The midpoint of the segment joining A(2, 4) and B(6, 8) is ______.", ["(4, 6)", "(8, 12)", "(2, 2)", "(4, 12)"])
P.Q("The slope of the X-axis is ______.", ["0", "1", "–1", "undefined"])
P.Q("The slope of a line passing through (1, 2) and (3, 6) is ______.", ["1", "2", "1/2", "4"])
P.Q("The slope of a line parallel to the Y-axis is ______.", ["0", "1", "undefined", "–1"])
P.Q("A point which divides the segment joining (x<sub>1</sub>, y<sub>1</sub>) and (x<sub>2</sub>, y<sub>2</sub>) in the ratio m : n has x-co-ordinate ______.", ["(mx<sub>2</sub> + nx<sub>1</sub>)/(m + n)", "(mx<sub>1</sub> + nx<sub>2</sub>)/(m + n)", "(x<sub>1</sub> + x<sub>2</sub>)/(m + n)", "(mx<sub>2</sub> – nx<sub>1</sub>)/(m – n)"])
P.Q("The centroid of the triangle with vertices (0, 0), (6, 0) and (0, 9) is ______.", ["(2, 3)", "(3, 4.5)", "(6, 9)", "(2, 4)"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The distance of the point (–5, 12) from the origin is ______.")
P.Q("Two parallel lines have ______ slopes.")
P.Q("The co-ordinates of the midpoint of the segment joining (a, b) and (c, d) are ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The slope of a line making an angle of 45° with the positive direction of the X-axis is 1.")
P.Q("The points (1, 1), (2, 2) and (3, 3) are collinear.")
P.Q("The distance between (0, 0) and (a, 0) is –a if a is negative.")
P.sub("Match the pairs:")
P.Q("Match the item in Column A with the formula in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Distance between two points", "a. (y<sub>2</sub> – y<sub>1</sub>)/(x<sub>2</sub> – x<sub>1</sub>)"), ("2. Slope of a line", "b. √[(x<sub>2</sub> – x<sub>1</sub>)<sup>2</sup> + (y<sub>2</sub> – y<sub>1</sub>)<sup>2</sup>]"), ("3. Midpoint of a segment", "c. ((x<sub>1</sub> + x<sub>2</sub>)/2, (y<sub>1</sub> + y<sub>2</sub>)/2)")], widths=[6.5, 10.5])
P.sub("Observe the figure and answer:")
P.Q("In the figure, the points A(2, 3) and B(6, 6) are plotted.", keep=True); P.picture(f1, 6.2)
P.parts(["(a) Write the lengths of the horizontal and vertical dashed sides of the right-angled triangle formed.", "(b) Find the distance AB."])
P.Q("In the figure, the line passes through P(1, 1) and Q(4, 5).", keep=True); P.picture(f2, 6.2)
P.parts(["(a) Find the slope of line PQ.", "(b) Is the slope positive or negative? What does this show about the angle the line makes with the X-axis?"])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Write the distance formula and the midpoint formula.",
          "Write the section formula for a point dividing a segment internally in the ratio m : n.",
          "Find the distance between the points A(2, 3) and B(–2, –1).",
          "Find the midpoint of the segment joining P(–4, 6) and Q(8, –2).",
          "Find the slope of the line passing through A(–1, 3) and B(2, –3).",
          "Find the co-ordinates of the point which divides the segment joining A(1, 2) and B(7, 8) internally in the ratio 1 : 2.",
          "Find the value of k if the distance between the points (k, 2) and (5, 6) is 5.",
          "The slope of the line through (2, –1) and (k, 5) is 3. Find k.",
          "Show that the points A(1, 1), B(3, 3) and C(5, 5) are collinear using slopes."]: P.Q(q)
P.Q("In the figure, P divides segment AB in the ratio 1 : 2. Using the section formula, verify the co-ordinates of P.", keep=True); P.picture(f3, 6.2)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Derive the distance formula for the points A(x<sub>1</sub>, y<sub>1</sub>) and B(x<sub>2</sub>, y<sub>2</sub>) using the Pythagoras theorem.",
          "Show that the points A(0, 4), B(3, 0) and C(–3, 0) form an isosceles triangle.",
          "Find the co-ordinates of the point that divides the segment joining A(–3, 4) and B(6, –2) in the ratio 2 : 1.",
          "Find the co-ordinates of the centroid of ΔABC with vertices A(1, 4), B(5, 2) and C(3, 6).",
          "Show that the points A(–2, 0), B(0, 3), C(2, 0) and D(0, –3) are the vertices of a rhombus.",
          "Find the ratio in which the point P(3, 6) divides the segment joining A(–1, 2) and B(5, 8).",
          "Find the slope of each side of the triangle with vertices A(1, 1), B(5, 1) and C(1, 4) (see figure) and hence show that it is a right-angled triangle."]: P.Q(q)
P.picture(f4, 6.2)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Derive the section formula for a point P(x, y) dividing the segment joining A(x<sub>1</sub>, y<sub>1</sub>) and B(x<sub>2</sub>, y<sub>2</sub>) internally in the ratio m : n.",
          "Show that the points A(1, 2), B(5, 4), C(3, 8) and D(–1, 6) are the vertices of a square.",
          "Find the co-ordinates of the points of trisection of the segment joining A(2, –2) and B(–7, 4).",
          "The vertices of ΔABC are A(2, 1), B(4, 5) and C(6, 3). Show that ΔABC is isosceles and find the length of the median from A to BC."]: P.Q(q)
done(P, "M2_Ch05_Coordinate_Geometry", "Co-ordinate Geometry")
