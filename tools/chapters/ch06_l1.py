from l import *
# plane 6x + 4y + 3z = 12  <=>  x/2 + y/3 + z/4 = 1
n = np.array([6, 4, 3]); assert n @ np.array([2, 0, 0]) == 12 and n @ np.array([0, 3, 0]) == 12 and n @ np.array([0, 0, 4]) == 12
assert abs(abs(n @ np.array([1, 2, 3]) - 12) / np.linalg.norm(n) - 11 / math.sqrt(61)) < 1e-12
b1, b2 = np.array([2, -1, 1]), np.array([3, -5, 2]); a1, a2 = np.array([1, 1, 0]), np.array([2, 1, -1])
d = abs((a2 - a1) @ np.cross(b1, b2)) / np.linalg.norm(np.cross(b1, b2)); assert abs(d - 10 / math.sqrt(59)) < 1e-12
def pr(x, y, z): return (y - 0.5 * x, z - 0.35 * x)
f, ax = plt.subplots(figsize=(4.6, 4.0), dpi=200); ax.set_aspect("equal"); ax.axis("off")
O = pr(0, 0, 0); X = pr(3, 0, 0); Y = pr(0, 4, 0); Z = pr(0, 0, 5)
for end, nm in [(X, "X"), (Y, "Y"), (Z, "Z")]:
    ax.annotate("", xy=end, xytext=O, arrowprops=dict(arrowstyle="-|>", lw=1.3, color=INK)); ax.text(end[0] + {"X": -0.15, "Y": 0.15, "Z": 0.15}[nm], end[1] + {"X": -0.3, "Y": 0.05, "Z": 0.1}[nm], nm, fontsize=11, fontweight="bold")
A, B, C = pr(2, 0, 0), pr(0, 3, 0), pr(0, 0, 4)
ax.add_patch(Polygon([A, B, C], fc="#9DC3E6", ec="#1F4E79", lw=1.6, alpha=0.55))
for p, nm, off in [(A, "A(2, 0, 0)", (-0.45, -0.5)), (B, "B(0, 3, 0)", (0.1, -0.5)), (C, "C(0, 0, 4)", (0.95, 0.0))]:
    ax.plot(*p, "o", color="#C00000", ms=4.5); ax.text(p[0] + off[0], p[1] + off[1], nm, fontsize=9, ha="center", va="center", bbox=dict(fc="white", ec="none", pad=0.6))
ax.text(O[0] - 0.15, O[1] - 0.2, "O", fontsize=9); ax.set_xlim(-2.2, 4.8); ax.set_ylim(-1.7, 5.2)
f1 = save(f, "plane")
P = new1("Line and Plane")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The vector equation of the line passing through the point with position vector a and parallel to the vector b is ______.", ["r = a + λb", "r = λa + b", "r · b = a", "r × b = a"])
P.Q("The direction ratios of the line (x – 1)/2 = (y + 3)/(–1) = (z – 5)/4 are ______.", ["2, –1, 4", "1, –3, 5", "2, 1, 4", "–2, 1, –4 only"])
P.Q("The direction cosines of the line with direction ratios 2, –1, 2 are ______.", ["2/3, –1/3, 2/3", "2, –1, 2", "2/9, –1/9, 2/9", "1/3, 1/3, 1/3"])
P.Q("The equation of a plane with the normal n and passing through the point a is ______.", ["(r – a) · n = 0", "(r – a) × n = 0", "r · a = n", "r = a + λn"])
P.Q("The distance of the plane 6x + 4y + 3z = 12 from the origin is ______.", ["12/√61", "12", "√61", "√61/12"])
P.Q("The angle between two planes is the angle between their ______.", ["normals", "direction ratios of the lines in them", "intercepts", "traces"])
P.Q("Two lines are skew if they ______.", ["are neither parallel nor intersecting", "are parallel", "intersect", "are perpendicular and intersecting"])
P.Q("The planes a₁x + b₁y + c₁z + d₁ = 0 and a₂x + b₂y + c₂z + d₂ = 0 are perpendicular if ______.", ["a₁a₂ + b₁b₂ + c₁c₂ = 0", "a₁/a₂ = b₁/b₂ = c₁/c₂", "a₁a₂ = b₁b₂ = c₁c₂", "a₁ + a₂ = 0"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The Cartesian equation of the line through (x₁, y₁, z₁) with direction ratios a, b, c is ______.")
P.Q("The intercept form of the equation of a plane is ______.")
P.Q("The shortest distance between two parallel lines r = a₁ + λb and r = a₂ + μb is ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The sum of the squares of the direction cosines of a line is 1.")
P.Q("Two intersecting lines are skew lines.")
P.Q("The plane x + y + z = 1 passes through the origin.")
P.sub("Match the pairs:")
P.Q("Match the planes in Column A with their normal vectors in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. x + y + z = 1", "a. i + j + k"), ("2. 2x – y + 3z = 5", "b. 2i – j + 3k"), ("3. z = 4", "c. k"), ("4. 6x + 4y + 3z = 12", "d. 6i + 4j + 3k")])
P.sub("Name the following:")
P.Q("The lines that are neither parallel nor intersecting.")
P.Q("The cosines of the angles made by a line with the coordinate axes.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows a plane meeting the coordinate axes at the points A, B and C.", keep=True); P.picture(f1, 7.5)
P.parts(["(a) Write the intercepts of the plane on the axes and its equation in the intercept form.", "(b) Convert it to the form ax + by + cz = d with integer coefficients.", "(c) Find the distance of the plane from the origin."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Find the vector equation of the line passing through A(1, 2, 3) and parallel to the vector 2i – j + k.",
          "Find the Cartesian equations of the line through the points (1, 2, 3) and (4, 6, 8) and write its direction ratios.",
          "Find the direction cosines of the line passing through the points (1, 2, 3) and (3, 1, 5).",
          "Find the equation of the plane passing through the point (1, 2, 3) with the normal vector 2i + j – k.",
          "Find the angle between the lines (x – 1)/1 = (y – 2)/1 = (z – 3)/0 and the X-axis.",
          "Find the distance of the point (1, 2, 3) from the plane 6x + 4y + 3z = 12.",
          "Write the equation of the plane passing through the points (1, 0, 0), (0, 1, 0) and (0, 0, 1).",
          "Show that the lines (x – 1)/2 = (y – 2)/3 = (z – 3)/4 and (x – 1)/4 = (y – 2)/6 = (z – 3)/8 are parallel.",
          "Find the intercepts made by the plane 6x + 4y + 3z = 12 on the coordinate axes."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Find the shortest distance between the skew lines r = (i + j) + λ(2i – j + k) and r = (2i + j – k) + μ(3i – 5j + 2k).",
          "Find the equation of the plane passing through the points A(1, 0, 0), B(0, 2, 0) and C(0, 0, 3).",
          "Find the angle between the planes x + y + z = 3 and x – y + z = 1.",
          "Find the equation of the plane passing through (1, 2, 3) and parallel to the plane 6x + 4y + 3z = 12.",
          "Find the distance between the parallel planes 2x + 2y – z = 3 and 2x + 2y – z = 9.",
          "Show that the lines (x – 1)/2 = (y – 2)/3 = (z – 3)/4 and (x – 2)/3 = (y – 3)/4 = (z – 4)/5 intersect and find the point of intersection.",
          "Find the vector equation of the line passing through the point (2, –1, 3) and perpendicular to the plane r · (i + 2j – k) = 5."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Derive the formula for the shortest distance between two skew lines.",
          "Find the equation of the plane through the line of intersection of the planes x + y + z = 1 and 2x + 3y + 4z = 5 and perpendicular to the plane x – y + z = 0.",
          "Derive the distance of a point P(x₁, y₁, z₁) from the plane ax + by + cz + d = 0.",
          "Find the equation of the plane containing the line r = (i + 2j + 3k) + λ(i + j + 2k) and the point (1, 1, 1)."]: P.Q(q)
done(P, "L1_Ch06_Line_and_Plane", "Line and Plane")
