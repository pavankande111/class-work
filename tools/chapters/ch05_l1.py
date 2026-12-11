from l import *
a = np.array([4, 3, 0]); b = np.array([5, 0, 0])
assert a @ b == 20 and np.linalg.norm(a) == 5 and abs(a @ b / np.linalg.norm(b) - 4) < 1e-12 and abs(math.degrees(math.acos(4 / 5)) - 36.87) < 0.01
u, v = np.array([1, 2, 3]), np.array([3, -1, 2]); assert np.allclose(np.cross(u, v), [7, 7, -7])
A_, B_, C_ = np.array([1, 1, 1]), np.array([1, 2, 3]), np.array([0, 1, -1]); vol = abs(np.linalg.det([A_, B_, C_])); assert abs(vol - 3) < 1e-9, vol
# F1: projection of a on b
f, ax = canvas(4.4, 3.2)
axes(ax, (-1, 6), (-1, 4), grid=True)
arrow(ax, (0, 0), (4, 3), lw=2, c="#C00000"); arrow(ax, (0, 0), (5, 0), lw=2, c="#1F4E79")
ax.plot([4, 4], [0, 3], color="#777", lw=1.2, ls="--"); ax.add_patch(Rectangle((3.75, 0), 0.25, 0.25, fc="none", ec=INK, lw=1)); dot(ax, (4, 0), "N", off=(0, -0.4))
txt(ax, (1.7, 2.0), "a", fs=14, color="#C00000", fontweight="bold"); txt(ax, (4.6, 0.35), "b", fs=14, color="#1F4E79", fontweight="bold")
ax.add_patch(Arc((0, 0), 1.6, 1.6, theta1=0, theta2=math.degrees(math.atan2(3, 4)), color="#548235", lw=1.6)); txt(ax, (1.1, 0.4), "θ", fs=12, color="#548235", fontweight="bold")
ax.set_xlim(-1.4, 6.8); ax.set_ylim(-1.3, 4.7)
f1 = save(f, "proj")
# F2: parallelogram ABCD with the diagonals
f, ax = canvas(3.8, 2.6)
A = (0, 0); B = (4, 0); D = (1.2, 2.2); C = (B[0] + D[0], B[1] + D[1])
ax.add_patch(Polygon([A, B, C, D], fc="#F2F7FC", ec=INK, lw=1.8)); ax.plot([A[0], C[0]], [A[1], C[1]], color="#C00000", lw=1.5); ax.plot([B[0], D[0]], [B[1], D[1]], color="#1F4E79", lw=1.5)
for p, n, off in [(A, "A", (-0.3, -0.2)), (B, "B", (0.3, -0.2)), (C, "C", (0.3, 0.2)), (D, "D", (-0.3, 0.2))]: txt(ax, (p[0] + off[0], p[1] + off[1]), n, fs=13, fontweight="bold")
dot(ax, (2.6, 1.1), "O", off=(0.0, -0.35), c=INK)
ax.set_xlim(-1, 6.2); ax.set_ylim(-0.9, 2.9)
f2 = save(f, "para")
P = new1("Vectors")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("If a = 2i + 3j + k and b = i – j + 2k, then a · b = ______.", ["1", "3", "–1", "7"])
P.Q("The angle between the vectors a and b is given by cos θ = ______.", ["(a · b)/(|a||b|)", "|a × b|/(|a||b|)", "(a · b)|a||b|", "|a||b|/(a · b)"])
P.Q("The vectors a and b are perpendicular if ______.", ["a · b = 0", "a × b = 0", "a = b", "a · b = |a||b|"])
P.Q("The area of a parallelogram whose adjacent sides are a and b is ______.", ["|a × b|", "|a · b|", "½|a × b|", "|a||b|"])
P.Q("The position vector of the midpoint of the segment joining A(a) and B(b) is ______.", ["(a + b)/2", "(a – b)/2", "a + b", "(2a + b)/3"])
P.Q("The scalar triple product [a b c] = 0 means that the vectors a, b, c are ______.", ["coplanar", "perpendicular", "parallel", "unit vectors"])
P.Q("The unit vector in the direction of a = 3i + 4j is ______.", ["(3i + 4j)/5", "(3i + 4j)/7", "3i + 4j", "(3i + 4j)/25"])
P.Q("i × j = ______.", ["k", "–k", "0", "1"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("If a · b = 0 and a, b are non-zero vectors, then the angle between them is ______.")
P.Q("The projection of a on b is ______.")
P.Q("The volume of a parallelepiped with coterminous edges a, b and c is ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The dot product of two vectors is a vector.")
P.Q("a × b = b × a for any two vectors a and b.")
P.Q("Three vectors are coplanar if their scalar triple product is zero.")
P.sub("Match the pairs:")
P.Q("Match the quantities in Column A with their formulas in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Magnitude of a = a₁i + a₂j + a₃k", "a. √(a₁² + a₂² + a₃²)"), ("2. Component of a along b (scalar projection)", "b. (a · b)/|b|"), ("3. Area of the triangle with sides a, b", "c. ½|a × b|"), ("4. Volume of the tetrahedron with edges a, b, c", "d. (1/6)|[a b c]|")])
P.sub("Name the following:")
P.Q("The product of two vectors which gives a scalar.")
P.Q("The vector that has magnitude 1.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows the vectors a = 4i + 3j and b = 5i. N is the foot of the perpendicular from the tip of a to the line of b.", keep=True); P.picture(f1, 7.0)
P.parts(["(a) Find |a| and |b|.", "(b) Find a · b and cos θ.", "(c) Find the length ON, which is the projection of a on b."])
P.Q("ABCD is a parallelogram. The diagonals AC and BD meet at O.", keep=True); P.picture(f2, 6.0)
P.parts(["(a) Express AC and BD in terms of AB and AD.", "(b) What is the position vector of O if the position vectors of A and C are a and c?"])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Find the unit vector in the direction of 3i + 4j + 12k.",
          "Find the angle between the vectors a = i + j and b = j + k.",
          "Find the projection of a = 2i + 3j + k on b = i – 2j + 2k.",
          "Find the position vector of the point P that divides the join of A(1, 2, 3) and B(4, 5, 6) internally in the ratio 2 : 1.",
          "Show that the vectors 2i – j + k, i – 3j – 5k and 3i – 4j – 4k form the sides of a right-angled triangle.",
          "Find a × b if a = i + 2j + 3k and b = 3i – j + 2k.",
          "Find the area of the parallelogram whose adjacent sides are a = i + 2j + 3k and b = 3i – j + 2k.",
          "Find λ so that the vectors 2i + λj + k and i – 2j + 3k are perpendicular.",
          "State the properties of the cross product of two vectors."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Prove that the diagonals of a parallelogram bisect each other, using vectors.",
          "Find the area of the triangle whose vertices are A(1, 0, 0), B(0, 1, 0) and C(0, 0, 1).",
          "Prove that the angle in a semicircle is a right angle using vectors.",
          "Find the volume of the parallelepiped whose coterminous edges are a = i + j + k, b = i + 2j + 3k and c = j – k.",
          "Show that the vectors i + j + k, 2i + j – k and 3i + 2j are coplanar.",
          "Prove the section formula for the internal division: the position vector of the point dividing AB internally in the ratio m : n is (m b + n a)/(m + n).",
          "Prove that (a × b)² = |a|²|b|² – (a · b)²."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Prove that the medians of a triangle are concurrent, using vectors, and find the position vector of the centroid.",
          "Prove that the altitudes of a triangle are concurrent using vectors.",
          "Show that [a + b, b + c, c + a] = 2[a b c].",
          "Find the area of the triangle with vertices A(1, 1, 1), B(1, 2, 3) and C(0, 1, –1) and the volume of the tetrahedron OABC, where O is the origin."]: P.Q(q)
done(P, "L1_Ch05_Vectors", "Vectors")
