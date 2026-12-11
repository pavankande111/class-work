from m2 import *

# F1: DE || BC in triangle ABC
f, ax = canvas(3.6, 2.8)
A, B, C = (2.4, 4.0), (0.0, 0.0), (6.0, 0.0)
D = (A[0] + 0.4 * (B[0] - A[0]), A[1] + 0.4 * (B[1] - A[1])); E = (A[0] + 0.4 * (C[0] - A[0]), A[1] + 0.4 * (C[1] - A[1]))
for p, q in [(A, B), (B, C), (C, A), (D, E)]: seg(ax, p, q)
pts(ax, dict(A=A, B=B, C=C, D=D, E=E), off=dict(A=(0, .3), B=(-.3, -.2), C=(.3, -.2), D=(-.35, 0), E=(.35, 0)))
perp_label(ax, A, D, "4", 1); perp_label(ax, D, B, "6", 1); perp_label(ax, A, E, "3", -1); perp_label(ax, E, C, "x", -1)
f1 = save(f, "bpt")

# F2: similar triangles ABC ~ PQR
f, ax = canvas(6.4, 2.6)
A1, B1, C1 = (0, 3), (0, 0), (4, 0)                      # 3-4-5, right angle at B (scaled x1)
s = 1.5; P1 = (6, 4.5 * 0 + 0); 
Pp, Qp, Rp = (6.0, 4.5), (6.0, 0.0), (12.0 * 0.5 + 6.0 + 0.0, 0.0)  # placeholder reassigned below
Pp = (6.0, 3 * s * 0.8 / 0.8 * 0.8); 
k = 0.8
Pp = (6.0, 6 * k); Qp = (6.0, 0.0); Rp = (6.0 + 8 * k, 0.0)
A1, B1, C1 = (0, 3 * 1.0 * 0.8 * 1.0), (0, 0), (4 * 0.8 * 1.0, 0)
A1, B1, C1 = (0.0, 6 * k * 0.0 + 2.4 * 1.0), (0.0, 0.0), (3.2, 0.0)  # 6 : 8 -> 2.4 : 3.2
Pp, Qp, Rp = (5.5, 3.6), (5.5, 0.0), (5.5 + 4.8, 0.0)             # 9 : 12 -> 3.6 : 4.8
for tri in [(A1, B1, C1), (Pp, Qp, Rp)]:
    for i in range(3): seg(ax, tri[i], tri[(i + 1) % 3])
rt_mark(ax, B1, A1, C1); rt_mark(ax, Qp, Pp, Rp)
pts(ax, dict(A=A1, B=B1, C=C1), off=dict(A=(0, .3), B=(-.25, -.2), C=(.25, -.2)))
pts(ax, dict(P=Pp, Q=Qp, R=Rp), off=dict(P=(0, .3), Q=(-.25, -.2), R=(.25, -.2)))
perp_label(ax, A1, B1, "6", 1); perp_label(ax, B1, C1, "8", -1); perp_label(ax, A1, C1, "10", -1)
perp_label(ax, Pp, Qp, "9", 1); perp_label(ax, Qp, Rp, "12", -1); perp_label(ax, Pp, Rp, "x", -1)
f2 = save(f, "sim")

# F3: angle bisector AD
f, ax = canvas(3.8, 2.7)
A, B, C = tri_sides(12, 14, 10)  # BC=12, CA=14, AB=10
D = (5.0, 0.0)  # BD = 5
for p, q in [(A, B), (B, C), (C, A), (A, D)]: seg(ax, p, q)
pts(ax, dict(A=A, B=B, C=C, D=D), off=dict(A=(0, .3), B=(-.3, -.2), C=(.3, -.2), D=(0, -.32)))
perp_label(ax, A, B, "10", 1); perp_label(ax, A, C, "14", -1); perp_label(ax, B, D, "5", -1); perp_label(ax, D, C, "x", -1)
# bisected angle arcs
ang_b = math.degrees(math.atan2(D[1] - A[1], D[0] - A[0])); a1 = math.degrees(math.atan2(B[1] - A[1], B[0] - A[0])); a2 = math.degrees(math.atan2(C[1] - A[1], C[0] - A[0]))
for lo, hi, r in [(a1, ang_b, 0.8), (ang_b, a2, 0.9)]:
    ax.add_patch(Arc(A, 2 * r, 2 * r, theta1=min(lo, hi), theta2=max(lo, hi), color=INK, lw=1.1))
f3 = save(f, "bis")

# F4: three parallel lines, two transversals
f, ax = canvas(4.4, 2.8)
ys = [3.0, 1.5, 0.0]; names = [("A", "D"), ("B", "E"), ("C", "F")]
t1 = lambda y: 1.0 + 0.25 * (3 - y) * 1.0; t2 = lambda y: 4.2 - 0.15 * (3 - y) * 1.0
for y in ys: seg(ax, (0, y), (5.4, y), lw=1.3)
seg(ax, (t1(3.1), 3.1), (t1(-0.1), -0.1)); seg(ax, (t2(3.1), 3.1), (t2(-0.1), -0.1))
for (n1, n2), y in zip(names, ys):
    pts(ax, {n1: (t1(y), y)}, off={n1: (-.3, .2)}); pts(ax, {n2: (t2(y), y)}, off={n2: (.3, .2)})
ax.text(5.5, 3.0, "l", fontsize=12, style="italic"); ax.text(5.5, 1.5, "m", fontsize=12, style="italic"); ax.text(5.5, 0.0, "n", fontsize=12, style="italic")
txt(ax, (t1(2.25) - 0.35, 2.25), "AB = 3"); txt(ax, (t1(0.75) - 0.35, 0.75), "BC = 5")
txt(ax, (t2(2.25) + 0.4, 2.25), "DE = 6"); txt(ax, (t2(0.75) + 0.4, 0.75), "EF = x")
f4 = save(f, "par")

P = new("Similarity")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The ratio of the areas of two triangles with equal heights is equal to the ratio of their ______.", ["corresponding sides", "bases", "perimeters", "angles"])
P.Q("In ΔABC, if DE ∥ BC with D on AB and E on AC, then ______.", ["AD/DB = AE/EC", "AD/DB = EC/AE", "AD/AB = EC/AC", "AD × DB = AE × EC"])
P.Q("ΔABC ~ ΔPQR. If the ratio of their corresponding sides is 2 : 3, the ratio of their areas is ______.", ["2 : 3", "4 : 9", "9 : 4", "3 : 2"])
P.Q("Which of the following is NOT a test of similarity of triangles?", ["AA", "SAS", "SSS", "SSA"])
P.Q("In ΔABC, AD is the bisector of ∠A and D lies on BC. Then BD/DC = ______.", ["AB/AC", "AC/AB", "AB/BC", "AD/DC"])
P.Q("The areas of two similar triangles are 25 cm<sup>2</sup> and 49 cm<sup>2</sup>. The ratio of their corresponding sides is ______.", ["25 : 49", "5 : 7", "7 : 5", "49 : 25"])
P.Q("If ΔABC ~ ΔDEF and ∠A = 50°, then ∠D = ______.", ["40°", "50°", "130°", "90°"])
P.Q("Three parallel lines are cut by two transversals. The intercepts on one transversal are in the ratio 2 : 3. The intercepts on the other transversal are in the ratio ______.", ["3 : 2", "2 : 3", "4 : 9", "1 : 1"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The ratio of the areas of two triangles with the same base is equal to the ratio of their ______.")
P.Q("If ΔABC ~ ΔPQR and AB/PQ = 3/4, then BC/QR = ______.")
P.Q("The line drawn parallel to one side of a triangle and intersecting the other two sides divides them in the same ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("All equilateral triangles are similar to each other.")
P.Q("If two triangles are similar, their areas are in the same ratio as their corresponding sides.")
P.Q("Every congruent pair of triangles is a similar pair.")
P.sub("Match the pairs:")
P.Q("Match the theorem/test in Column A with its statement in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Basic Proportionality Theorem", "a. Two angles of one triangle equal two angles of the other"), ("2. AA test", "b. A line parallel to a side divides the other two sides proportionally"), ("3. SAS test", "c. Two sides proportional and the included angles equal"), ("4. SSS test", "d. All three pairs of sides are proportional")], widths=[5.5, 11.5])
P.sub("Observe the figure and answer:")
P.Q("In ΔABC, DE ∥ BC. The lengths are given in the figure (in cm).", keep=True); P.picture(f1, 6.0)
P.parts(["(a) Write the proportion given by the Basic Proportionality Theorem for this figure.", "(b) Find the value of x."])
P.Q("ΔABC ~ ΔPQR. Observe the lengths given in the figure (in cm).", keep=True); P.picture(f2, 10.0)
P.parts(["(a) Write the three ratios of corresponding sides.", "(b) Find the value of x."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["State the Basic Proportionality Theorem.",
          "State the converse of the Basic Proportionality Theorem.",
          "State the AA test of similarity of triangles.",
          "The base and the height of ΔABC are 12 cm and 8 cm. The base and the height of ΔPQR are 6 cm and 10 cm. Find the ratio A(ΔABC) : A(ΔPQR).",
          "In ΔPQR, ST ∥ QR, with S on PQ and T on PR. If PS = 3 cm, SQ = 6 cm and PT = 2.5 cm, find TR.",
          "The sides of ΔABC are 6 cm, 8 cm and 10 cm. The shortest side of a similar ΔDEF is 9 cm. Find the other two sides of ΔDEF.",
          "The areas of two similar triangles are 81 cm<sup>2</sup> and 144 cm<sup>2</sup>. If a side of the smaller triangle is 9 cm, find the corresponding side of the larger triangle.",
          "In ΔABC, ∠A = 40° and ∠B = 60°. In ΔPQR, ∠P = 40° and ∠R = 80°. Are the triangles similar? Name the test and write the correspondence of vertices.",
          "In the figure, three parallel lines are cut by two transversals. Observe the lengths and find x."]: P.Q(q)
P.picture(f4, 7.2)
P.Q("In the figure, AD is the bisector of ∠A in ΔABC. Find x.", keep=True); P.picture(f3, 6.2)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Prove that the ratio of the areas of two triangles is equal to the ratio of the products of their bases and corresponding heights.",
          "In ΔABC, DE ∥ BC with D on AB and E on AC. If AD = 4 cm, DB = 6 cm and AC = 10 cm, find AE and EC.",
          "In ΔPQR, PM is the bisector of ∠QPR. If PQ = 8 cm, PR = 12 cm and QR = 10 cm, find QM and MR.",
          "In trapezium ABCD, side AB ∥ side DC. Diagonals AC and BD intersect at P. Prove that AP/PC = BP/PD.",
          "The areas of two similar triangles are 100 cm<sup>2</sup> and 64 cm<sup>2</sup>. If a median of the larger triangle is 5 cm, find the corresponding median of the smaller triangle.",
          "In ΔABC, points D and E are on AB and AC such that AD/DB = AE/EC. Prove that DE ∥ BC.",
          "In ΔABC, D lies on AB and E lies on AC with DE ∥ BC. If AD = 3 cm, DB = 5 cm and AE = 2.4 cm, find EC and the ratio AD : AB."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Prove that the bisector of an angle of a triangle divides the opposite side in the ratio of the remaining sides.",
          "Prove that the ratio of the areas of two similar triangles is equal to the square of the ratio of their corresponding sides.",
          "In ΔABC, seg DE ∥ side BC. If A(ΔADE) = 20 and A(quadrilateral DBCE) = 25 (square units), find DE : BC.",
          "Prove that if a line parallel to one side of a triangle intersects the other two sides at distinct points, then it divides the two sides in the same proportion."]: P.Q(q)
done(P, "M2_Ch01_Similarity", "Similarity")
