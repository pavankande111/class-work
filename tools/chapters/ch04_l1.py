from l import *
# pair of lines 2x^2 + 5xy + 2y^2 = 0  ->  (2x + y)(x + 2y) = 0  ->  y = -2x and y = -x/2
a_, h_, b_ = 2, 2.5, 2
for m in (-2, -0.5): assert abs(2 + 5 * m + 2 * m * m) < 1e-12 or abs(2 * 1 + 5 * m + 2 * m * m) < 1e-12
th = math.atan(abs(2 * math.sqrt(h_**2 - a_ * b_) / (a_ + b_))); assert abs(math.tan(th) - 0.75) < 1e-12
t1 = math.atan2(-2, 1) + math.pi; t2 = math.atan2(-0.5, 1) + math.pi; assert abs((t2 - t1) - th) < 1e-12 and abs(math.degrees(th) - 36.87) < 0.01
f, ax = canvas(3.8, 3.4)
axes(ax, (-3, 3), (-3, 3), grid=True)
x = np.array([-1.5, 1.5]); ax.plot(x, -2 * x, color="#1F4E79", lw=2); ax.plot([-3, 3], [1.5, -1.5], color="#C00000", lw=2)
ax.add_patch(Arc((0, 0), 2.0, 2.0, theta1=math.degrees(t1), theta2=math.degrees(t2), color="#548235", lw=1.8))
txt(ax, (-1.3, 0.85), "θ", fs=13, color="#548235", fontweight="bold")
txt(ax, (-0.8, 2.6), "L₁", fs=12, color="#1F4E79", fontweight="bold"); txt(ax, (-2.8, 1.85), "L₂", fs=12, color="#C00000", fontweight="bold")
ax.set_xlim(-3.5, 3.9); ax.set_ylim(-3.4, 3.7)
f1 = save(f, "pair")
# check the general second-degree example 2x^2+3xy-2y^2-x+3y-1 = 0
D = np.array([[2, 1.5, -0.5], [1.5, -2, 1.5], [-0.5, 1.5, -1]]); assert abs(np.linalg.det(D)) < 1e-12
P = new1("Pair of Straight Lines")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The equation ax² + 2hxy + by² = 0 represents a pair of lines through the origin. They are perpendicular if ______.", ["a + b = 0", "h² = ab", "a = b", "h = 0 and a = b"])
P.Q("The lines represented by ax² + 2hxy + by² = 0 are coincident if ______.", ["h² = ab", "h² > ab", "a + b = 0", "h = 0"])
P.Q("The combined equation of the lines x = 0 and y = 0 is ______.", ["xy = 0", "x + y = 0", "x² + y² = 0", "x² – y² = 0"])
P.Q("The combined equation of the lines x – y = 0 and x + y = 0 is ______.", ["x² – y² = 0", "x² + y² = 0", "xy = 0", "x² = 2y²"])
P.Q("The angle between the lines given by x² – y² = 0 is ______.", ["90°", "60°", "45°", "30°"])
P.Q("The acute angle θ between the lines ax² + 2hxy + by² = 0 is given by tan θ = ______.", ["|2√(h² – ab)/(a + b)|", "|(a + b)/2√(h² – ab)|", "|2h/(a + b)|", "|√(h² – ab)/(a – b)|"])
P.Q("The equation x² – 5xy + 6y² = 0 represents the lines ______.", ["x = 2y and x = 3y", "x = –2y and x = –3y", "x = 2y and x = –3y", "y = 2x and y = 3x"])
P.Q("The equation ax² + 2hxy + by² + 2gx + 2fy + c = 0 represents a pair of lines if ______.", ["abc + 2fgh – af² – bg² – ch² = 0", "abc + 2fgh = 0", "h² = ab", "a + b = 0"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The equation ax² + 2hxy + by² = 0 is a ______ equation of degree two in x and y.")
P.Q("If a pair of lines through the origin is x² – 3xy + 2y² = 0, then the lines are y = ______ and y = ______.")
P.Q("The product of the slopes of two perpendicular lines is ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The equation x² + y² = 0 represents a pair of real lines.")
P.Q("A homogeneous equation of degree two in x and y always represents a pair of lines through the origin (real or imaginary).")
P.Q("The lines x² + 2xy + y² = 0 are coincident.")
P.sub("Match the pairs:")
P.Q("Match the equations in Column A with the nature of the lines in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. x² – y² = 0", "a. Perpendicular lines"), ("2. x² – 2xy + y² = 0", "b. Coincident lines"), ("3. xy = 0", "c. Coordinate axes"), ("4. x² + y² = 0", "d. Imaginary lines")])
P.sub("Name the following:")
P.Q("The type of equation ax² + 2hxy + by² = 0.")
P.Q("The point of intersection of the lines represented by a homogeneous equation of degree two.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows the pair of lines L₁ and L₂ represented by 2x² + 5xy + 2y² = 0 and the angle θ between them.", keep=True); P.picture(f1, 6.0)
P.parts(["(a) Write the equations of L₁ and L₂ separately.", "(b) Find tan θ using the formula and verify using the slopes of L₁ and L₂.", "(c) Write the slope of each line."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Find the combined equation of the lines 2x + y = 0 and x – 3y = 0.",
          "Find the separate equations of the lines represented by x² – 5xy + 6y² = 0.",
          "Show that the lines represented by 3x² + 2xy – 3y² = 0 are perpendicular to each other.",
          "Find the acute angle between the lines represented by x² – 4xy + y² = 0.",
          "Find k if the equation kx² + 3xy + 2y² = 0 represents two coincident lines.",
          "Show that the equation x² + 2xy + y² = 0 represents two coincident lines.",
          "Find the value of k if the lines represented by kx² + 4xy – 3y² = 0 are perpendicular.",
          "Find the combined equation of the lines passing through the origin and having slopes 2 and –3.",
          "Find the equation of the lines through the origin which are parallel to the lines x – 2y + 3 = 0 and 2x + y – 5 = 0."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Show that the homogeneous equation ax² + 2hxy + by² = 0 represents a pair of lines through the origin and find their slopes.",
          "Find the acute angle between the lines represented by 2x² + 5xy + 2y² = 0.",
          "Show that 2x² + 3xy – 2y² – x + 3y – 1 = 0 represents a pair of straight lines.",
          "Find the separate equations of the lines represented by 2x² + 3xy – 2y² – x + 3y – 1 = 0 and the angle between them.",
          "Find the condition that the lines represented by ax² + 2hxy + by² = 0 are perpendicular to each other.",
          "Find the combined equation of the lines passing through the origin and perpendicular to the lines x² + 3xy + 2y² = 0.",
          "Find the combined equation of the pair of lines through the origin which make an angle of 45° with the X-axis."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Derive the formula for the acute angle between the lines ax² + 2hxy + by² = 0.",
          "Show that the lines x² – 4xy + y² = 0 and the line x + y = 1 form an equilateral triangle.",
          "Show that x² – 5xy + 4y² + x + 2y – 2 = 0 represents a pair of lines. Find their separate equations and their point of intersection.",
          "Find the values of k for which 2x² + kxy + 3y² = 0 represents two coincident lines and write the equation of the line for the positive value of k."]: P.Q(q)
done(P, "L1_Ch04_Pair_of_Straight_Lines", "Pair of Straight Lines")
