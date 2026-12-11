from m2 import *

# F1: right triangle with altitude BD on hypotenuse AC  (AD = 4, DC = 9, BD = 6)
f, ax = canvas(3.6, 2.8)
D = (0.0, 0.0); A = (-4.0, 0.0); C = (9.0, 0.0); B = (0.0, 6.0)
A, C, B, D = ((-4 / 1.6, 0), (9 / 1.6, 0), (0, 6 / 1.6), (0, 0))
for p, q in [(A, B), (B, C), (A, C), (B, D)]: seg(ax, p, q)
rt_mark(ax, B, A, C); rt_mark(ax, D, B, C)
pts(ax, dict(A=A, B=B, C=C, D=D), off=dict(A=(-.3, -.15), B=(0, .3), C=(.3, -.15), D=(0, -.32)))
perp_label(ax, A, D, "4", -1); perp_label(ax, D, C, "9", -1); perp_label(ax, B, D, "x", 1)
f1 = save(f, "gm")

# F2: Apollonius -- median AD, AB = 9, AC = 7, BC = 8
f, ax = canvas(3.8, 2.6)
A, B, C = tri_sides(8, 7, 9); D = (4.0, 0.0)
for p, q in [(A, B), (B, C), (C, A), (A, D)]: seg(ax, p, q)
pts(ax, dict(A=A, B=B, C=C, D=D), off=dict(A=(0, .3), B=(-.3, -.2), C=(.3, -.2), D=(0, -.32)))
perp_label(ax, A, B, "9", 1); perp_label(ax, A, C, "7", -1); perp_label(ax, B, D, "4", -1); perp_label(ax, D, C, "4", -1); perp_label(ax, A, D, "x", 1)
tick(ax, B, D, 1); tick(ax, D, C, 1)
f2 = save(f, "apol")

# F3: ladder against a wall (right triangle): wall 12 m, base 5 m, ladder x
f, ax = canvas(3.2, 3.0)
seg(ax, (0, 0), (0, 4.8), lw=4, c="#7F7F7F"); seg(ax, (0, 0), (2.0, 0), lw=1.6)
seg(ax, (2.0, 0), (0, 4.8), lw=2.2, c="#C55A11"); rt_mark(ax, (0, 0), (0, 4.8), (2.0, 0), .25)
txt(ax, (-0.55, 2.4), "12 m"); txt(ax, (1.0, -0.3), "5 m"); txt(ax, (1.4, 2.7), "x", fs=11)
ax.text(-0.3, 4.9, "Wall", fontsize=9, ha="right", style="italic"); ax.set_xlim(-1.3, 2.6)
f3 = save(f, "ladder")

# F4: equilateral triangle with altitude (side 10)
f, ax = canvas(3.4, 3.0)
A, B, C = (2.5, 4.33), (0.0, 0.0), (5.0, 0.0); D = (2.5, 0.0)
for p, q in [(A, B), (B, C), (C, A), (A, D)]: seg(ax, p, q)
rt_mark(ax, D, A, C, .25)
pts(ax, dict(A=A, B=B, C=C, D=D), off=dict(A=(0, .3), B=(-.3, -.2), C=(.3, -.2), D=(0, -.32)))
perp_label(ax, A, B, "10", 1); perp_label(ax, A, D, "h", 1); tick(ax, B, D, 1); tick(ax, D, C, 1)
f4 = save(f, "equi")

P = new("Pythagoras Theorem")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("Which of the following is a Pythagorean triplet?", ["(2, 3, 4)", "(5, 12, 13)", "(4, 5, 6)", "(6, 7, 8)"])
P.Q("In a right-angled triangle, the square of the hypotenuse is equal to ______.", ["the sum of the squares of the other two sides", "the difference of the squares of the other two sides", "the product of the other two sides", "twice the sum of the other two sides"])
P.Q("In ΔABC, ∠B = 90°, BD ⊥ AC. Then BD<sup>2</sup> = ______.", ["AD × DC", "AB × BC", "AD × AC", "AC<sup>2</sup>"])
P.Q("The diagonal of a square of side 5 cm is ______.", ["5 cm", "5√2 cm", "10 cm", "25 cm"])
P.Q("In a 30°–60°–90° triangle, the side opposite the 30° angle is ______ the hypotenuse.", ["half of", "√3/2 times", "equal to", "twice"])
P.Q("The sides of a triangle are 7 cm, 24 cm and 25 cm. The triangle is ______.", ["acute-angled", "right-angled", "obtuse-angled", "equilateral"])
P.Q("In a 45°–45°–90° triangle, if each equal side is a, the hypotenuse is ______.", ["a", "a√2", "a√3", "2a"])
P.Q("In ΔABC, AD is a median. By Apollonius theorem, AB<sup>2</sup> + AC<sup>2</sup> = ______.", ["2AD<sup>2</sup> + 2BD<sup>2</sup>", "AD<sup>2</sup> + BD<sup>2</sup>", "2AD<sup>2</sup> + BD<sup>2</sup>", "AD<sup>2</sup> + 2BD<sup>2</sup>"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("For the Pythagorean triplet (3, 4, 5), the next triplet obtained by multiplying every number by 2 is ______.")
P.Q("The altitude drawn on the hypotenuse of a right-angled triangle is the ______ mean of the two parts into which it divides the hypotenuse.")
P.Q("If the sides of a triangle satisfy a<sup>2</sup> + b<sup>2</sup> = c<sup>2</sup>, then the angle opposite to side c is ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("(8, 15, 17) is a Pythagorean triplet.")
P.Q("The altitude of an equilateral triangle of side a is a√3/2.")
P.Q("In a right-angled triangle, the hypotenuse is the shortest side.")
P.sub("Match the pairs:")
P.Q("Match the triangle in Column A with the ratio of its sides in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. 45°–45°–90° triangle", "a. 1 : √3 : 2"), ("2. 30°–60°–90° triangle", "b. 1 : 1 : √2"), ("3. Right-angled triangle with legs 3, 4", "c. 3 : 4 : 5")], widths=[7.0, 10.0])
P.sub("Observe the figure and answer:")
P.Q("In the figure, ∠ABC = 90° and BD ⊥ AC. AD = 4 and DC = 9.", keep=True); P.picture(f1, 6.0)
P.parts(["(a) Name the theorem used to find x.", "(b) Find the value of x."])
P.Q("A ladder leans against a vertical wall as shown in the figure.", keep=True); P.picture(f3, 4.5)
P.parts(["(a) Which side of the triangle formed is the hypotenuse?", "(b) Find the length x of the ladder."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["State the Pythagoras theorem.",
          "State the converse of the Pythagoras theorem.",
          "State the theorem of geometric mean (the altitude on the hypotenuse).",
          "Find the Pythagorean triplet in which the smallest number is 8.",
          "The sides of a triangle are 9 cm, 12 cm and 15 cm. Is it a right-angled triangle? Justify.",
          "Find the length of the diagonal of a rectangle whose sides are 24 cm and 7 cm.",
          "The side of an equilateral triangle is 8 cm. Find its altitude.",
          "In a right-angled triangle, the two sides containing the right angle are 5 cm and 12 cm. Find the length of the hypotenuse and the length of the altitude drawn on it.",
          "Find the side of a square whose diagonal is 10√2 cm."]: P.Q(q)
P.Q("In the figure, AD is the median of ΔABC. Find x.", keep=True); P.picture(f2, 6.2)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Prove that in a right-angled triangle, the square of the hypotenuse is equal to the sum of the squares of the other two sides (using the similarity of triangles).",
          "In ΔPQR, ∠Q = 90°, QS ⊥ PR. If PS = 9 and SR = 4, find QS and the sides PQ and QR.",
          "A 13 m long ladder is placed against a wall. The foot of the ladder is 5 m away from the wall. How high on the wall does the ladder reach? If the foot is then pulled so that it is 12 m from the wall, how high does the ladder reach now? (Assume the top slides down along the wall.)",
          "In ΔABC, seg AD ⊥ side BC and DB = 3CD. Prove that 2AB<sup>2</sup> = 2AC<sup>2</sup> + BC<sup>2</sup>.",
          "The sides of a rhombus are 10 cm each and one diagonal is 12 cm. Find the other diagonal and the area of the rhombus.",
          "Two poles of heights 6 m and 11 m stand on a plane ground. The distance between their feet is 12 m. Find the distance between their tops.",
          "In the figure of an equilateral triangle ABC with side 10 cm and altitude AD, find the length of AD and the area of the triangle."]: P.Q(q)
P.picture(f4, 5.2)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["State and prove the converse of the Pythagoras theorem.",
          "State and prove the Apollonius theorem.",
          "Prove that in a 30°–60°–90° triangle, the side opposite to 30° is half of the hypotenuse and the side opposite to 60° is (√3/2) times the hypotenuse.",
          "Prove that the sum of the squares of the diagonals of a rhombus is equal to four times the square of its side."]: P.Q(q)
done(P, "M2_Ch02_Pythagoras_Theorem", "Pythagoras Theorem")
