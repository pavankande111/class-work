from l import *
# F1: triangle with a=BC=7, b=CA=8, c=AB=5  (angle A = 60 degrees)
a_, b_, c_ = 7, 8, 5
assert abs((b_**2 + c_**2 - a_**2) / (2 * b_ * c_) - 0.5) < 1e-12
s = (a_ + b_ + c_) / 2; assert abs(math.sqrt(s * (s - a_) * (s - b_) * (s - c_)) - 10 * math.sqrt(3)) < 1e-9
B = (0, 0); C = (7, 0); x = (c_**2 - b_**2 + a_**2) / (2 * a_); Ay = math.sqrt(c_**2 - x**2); A = (x, Ay)
assert abs(math.dist(A, C) - 8) < 1e-9 and abs(math.dist(A, B) - 5) < 1e-9
f, ax = canvas(3.6, 2.6)
ax.add_patch(Polygon([A, B, C], fc="#F2F7FC", ec=INK, lw=1.8))
for p, n, off in [(A, "A", (0, 0.35)), (B, "B", (-0.35, -0.2)), (C, "C", (0.35, -0.2))]: txt(ax, (p[0] + off[0], p[1] + off[1]), n, fs=13, fontweight="bold")
txt(ax, (3.5, -0.4), "a = 7", fs=11); txt(ax, (1.7, 2.7), "c = 5", fs=11, ha="center"); txt(ax, (6.3, 2.7), "b = 8", fs=11)
ax.set_xlim(-1, 8); ax.set_ylim(-1, 5.8)
f1 = save(f, "tri")
# F2: graphs of the principal branches of sin^-1 and cos^-1
f, axs = plt.subplots(1, 2, figsize=(6.6, 2.7), dpi=200)
xx = np.linspace(-1, 1, 400); pi = math.pi
for a, fn, name, rng in [(axs[0], np.arcsin, "Graph P", (-pi / 2, pi / 2)), (axs[1], np.arccos, "Graph Q", (0, pi))]:
    a.plot(xx, fn(xx), color="#1F4E79", lw=2); a.axhline(0, color=INK, lw=0.8); a.axvline(0, color=INK, lw=0.8)
    a.set_title(name, fontsize=10, fontweight="bold"); a.set_xticks([-1, 0, 1]); a.set_xlabel("x", fontsize=9)
    a.set_yticks([-pi / 2, 0, pi / 2, pi]); a.set_yticklabels(["–π/2", "0", "π/2", "π"]); a.set_ylabel("y", fontsize=9); a.tick_params(labelsize=8); a.set_ylim(-1.9, 3.4)
    for s_ in ("top", "right"): a.spines[s_].set_visible(False)
axs[0].plot([0.5], [pi / 6], "o", color="#C00000", ms=4); axs[0].plot([0], [0], "o", color="#C00000", ms=4)
axs[1].plot([0], [pi / 2], "o", color="#C00000", ms=4)
f.tight_layout(); f2 = save(f, "inv")
P = new1("Trigonometric Functions")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The general solution of sin θ = 0 is ______.", ["θ = nπ", "θ = 2nπ", "θ = (2n + 1)π/2", "θ = nπ/2"])
P.Q("The general solution of cos θ = 1/2 is ______.", ["θ = 2nπ ± π/3", "θ = nπ ± π/3", "θ = nπ + π/6", "θ = 2nπ ± π/6"])
P.Q("The principal value of sin<sup>–1</sup>(1/2) is ______.", ["π/6", "π/3", "π/4", "5π/6"])
P.Q("The range of the principal value branch of cos<sup>–1</sup>x is ______.", ["[0, π]", "[–π/2, π/2]", "(0, π)", "[0, 2π]"])
P.Q("sin<sup>–1</sup>x + cos<sup>–1</sup>x = ______ for x ∈ [–1, 1].", ["π/2", "π", "0", "π/4"])
P.Q("In a triangle ABC, a/sin A = ______.", ["b/sin B", "b/cos B", "b sin B", "sin B/b"])
P.Q("In a triangle ABC, cos A = ______.", ["(b² + c² – a²)/2bc", "(b² + c² + a²)/2bc", "(a² + c² – b²)/2ac", "(b² – c² + a²)/2bc"])
P.Q("The principal value of tan<sup>–1</sup>(1) is ______.", ["π/4", "π/3", "π/6", "π/2"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The general solution of tan θ = tan α is θ = ______.")
P.Q("The domain of the function sin<sup>–1</sup>x is ______.")
P.Q("The polar coordinates (r, θ) of a point (x, y) are related by x = ______ and y = ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The principal value of cos<sup>–1</sup>(–1) is π.")
P.Q("sin<sup>–1</sup>(sin x) = x for all real x.")
P.Q("In any triangle ABC, a = b cos C + c cos B (projection rule).")
P.sub("Match the pairs:")
P.Q("Match the equations in Column A with the general solutions in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. sin θ = 1/2", "a. θ = nπ + (–1)<sup>n</sup> π/6"), ("2. cos θ = 1/2", "b. θ = 2nπ ± π/3"), ("3. tan θ = √3", "c. θ = nπ + π/3"), ("4. sin θ = 0", "d. θ = nπ")])
P.sub("Name the following:")
P.Q("The rule that relates the sides of a triangle to the sines of their opposite angles.")
P.Q("The value of the inverse trigonometric function lying in the restricted range.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows the graphs P and Q of two inverse trigonometric functions on [–1, 1].", keep=True); P.picture(f2, 12.5)
P.parts(["(a) Identify the functions represented by the graphs P and Q.", "(b) Write the range of each function.", "(c) What is the value of Q at x = 0?"])
P.Q("The figure shows a triangle ABC with the lengths of its sides.", keep=True); P.picture(f1, 5.5)
P.parts(["(a) Find cos A using the cosine rule and hence the angle A.", "(b) Find the area of the triangle."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Find the general solution of sin θ = 1/2.",
          "Find the general solution of tan θ = √3.",
          "Find the principal values of (a) sin<sup>–1</sup>(–1/2)  (b) cos<sup>–1</sup>(–1/2).",
          "Write the polar coordinates of the point (1, 1).",
          "Prove that tan<sup>–1</sup>(1/2) + tan<sup>–1</sup>(1/3) = π/4.",
          "In a triangle ABC, if a = 3, b = 4 and c = 5, find the angle C.",
          "State the sine rule and the cosine rule for a triangle ABC.",
          "Find the value of sin(2 sin<sup>–1</sup>(3/5)).",
          "Find the Cartesian coordinates of the point whose polar coordinates are (2, π/3)."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Find the general solution of 2 cos²θ + 3 sin θ – 3 = 0.",
          "Prove the projection rule: a = b cos C + c cos B in a triangle ABC.",
          "In a triangle ABC, a = 7, b = 8, c = 5. Find the angle A and the circumradius R.",
          "Prove that sin<sup>–1</sup>(3/5) + sin<sup>–1</sup>(4/5) = π/2.",
          "Prove that tan<sup>–1</sup>x + tan<sup>–1</sup>y = tan<sup>–1</sup>((x + y)/(1 – xy)) for xy < 1.",
          "A tower subtends an angle of 60° at a point 30 m from its foot on level ground. Find the height of the tower. (√3 = 1.73)",
          "Prove that sin<sup>–1</sup>x + cos<sup>–1</sup>x = π/2."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Prove the sine rule: a/sin A = b/sin B = c/sin C = 2R for any triangle ABC.",
          "Prove the cosine rule: a² = b² + c² – 2bc cos A.",
          "In a triangle ABC, a = 7, b = 8, c = 5. Find the area of the triangle in two ways: (i) ½ bc sin A  (ii) Heron’s formula, and verify that they are equal.",
          "Two ships leave a port at the same time. One goes 24 km/h in the direction N 38° E and the other 32 km/h in the direction S 52° E. Find the distance between the ships after 3 hours."]: P.Q(q)
done(P, "L1_Ch03_Trigonometric_Functions", "Trigonometric Functions")
