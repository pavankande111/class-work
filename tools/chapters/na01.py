"""Gurukul NOTES – Std 10 Mathematics Part 1 (Algebra), Ch 1 Linear Equations in Two Variables."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from notes import Notes
from qbank import ROOT
import na01_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}


# ---------------- exact solver used to verify every answer ----------------
def cramer(a1, b1, c1, a2, b2, c2):
    D = Fr(a1) * b2 - Fr(a2) * b1; Dx = Fr(c1) * b2 - Fr(c2) * b1; Dy = Fr(a1) * c2 - Fr(a2) * c1
    assert D != 0; return D, Dx, Dy, Dx / D, Dy / D


def S(*e): return cramer(*e)[3:]
def f(v): v = Fr(v); return str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"
def det(a, b, c, d): return r"\left|\genfrac{}{}{0}{0}{%s}{%s}\ \ \genfrac{}{}{0}{0}{%s}{%s}\right|" % (a, c, b, d)


# Practice Set 1.1 Q2 (book answers)
PS11 = [((3, 5, 26, 1, 5, 22), (2, 4)), ((1, 7, 10, 3, -2, 7), (3, 1)), ((2, -3, 9, 2, 1, 13), (6, 1)), ((5, -3, 19, 1, -6, -7), (5, 2)), ((5, 2, -3, 1, 5, 4), (-1, 1)),
        ((Fr(1, 3), 1, Fr(10, 3), 2, Fr(1, 4), Fr(11, 4)), (1, 3)), ((99, 101, 499, 101, 99, 501), (3, 2)), ((49, -57, 172, 57, -49, 252), (7, 3))]
for e, a in PS11: assert S(*e) == a, (e, S(*e))
PS12 = [((1, 1, 6, 1, -1, 4), (5, 1)), ((1, 1, 5, 1, -1, 3), (4, 1)), ((1, 1, 0, 2, -1, 9), (3, -3)), ((3, -1, 2, 2, -1, 3), (-1, -5)), ((3, -4, -7, 5, -2, 0), (1, Fr(5, 2))), ((2, -3, 4, -1, 3, 4), (8, 4))]
for e, a in PS12: assert S(*e) == a
PS13 = [((3, -4, 10, 4, 3, 5), (2, -1)), ((4, 3, 4, 6, 5, 8), (-2, 4)), ((1, 2, -1, 2, -3, 12), (3, -2)), ((6, -4, -12, 8, -3, -2), (2, 6)), ((4, 6, 54, 3, 2, 28), (6, 5)), ((2, 3, 2, 1, Fr(-1, 2), Fr(1, 2)), (Fr(5, 8), Fr(1, 4)))]
for e, a in PS13: assert S(*e) == a
assert cramer(5, 3, -11, 2, 4, -10) == (14, -14, -28, -1, -2)
assert cramer(2, 1, 19, 2, -3, -3) == (-8, -54, -44, Fr(27, 4), Fr(11, 2))      # Activity 1
assert cramer(3, -2, 3, 2, 1, 16) == (7, 35, 42, 5, 6)                           # Activity 2
assert S(5, -3, 8, 3, 1, 2) == (1, -1) and S(3, 2, 29, 5, -1, 18) == (5, 7) and S(15, 17, 21, 17, 15, 11) == (-2, 3)
# Practice set 1.4 (substitution m = 1/x, ...)
m, n = S(4, 5, 7, 3, 4, 5); assert (m, n) == (3, -1)                                 # solved ex 1 → x = 1/3, y = -1
a, b = S(4, 1, 3, 2, -3, 5); assert (a, b) == (1, -1) and S(1, -1, 1, 1, 1, -1) == (0, -1)
m, n = S(5, 1, 2, 6, -3, 1); assert (m, n) == (Fr(1, 3), Fr(1, 3)) and (1 + 1 / m, 2 + 1 / n) == (4, 5)
m, n = S(2, 3, 15, 8, -5, 77); assert (m, n) == (9, -1) and (1 / m, 1 / n) == (Fr(1, 9), -1)
p, q = S(10, 2, 4, 15, -5, -2); assert (1 / p, 1 / q) == (5, 1) and S(1, 1, 5, 1, -1, 1) == (3, 2)
p, q = S(27, 31, 85, 31, 27, 89); assert (2 + 1 / p, 1 / q - 3) == (Fr(5, 2), -2)
p, q = S(1, 1, Fr(3, 4), Fr(1, 2), Fr(-1, 2), Fr(-1, 8)); assert (1 / p, 1 / q) == (4, 2) and S(3, 1, 4, 3, -1, 2) == (1, 1)
# Applications
assert S(1, 1, 20, 1, -2, 2) == (14, 6) and cramer(1, 1, 20, 1, -2, 2)[:3] == (-3, -42, -18)
assert S(11, 6, 4330, 22, 5, 7330) == (290, 190)
m, n = S(16, 24, 6, 36, 48, 13); assert (m, n) == (Fr(1, 4), Fr(1, 12)) and S(1, -1, 4, 1, 1, 12) == (8, 4)
assert S(-1, 5, 10, 2, -5, 30) == (40, 10)
x, y = S(76, -23, 7, 1, -1, -2); assert (x, y) == (1, 3) and 100 * x + 10 * (x + y + 1) + y == 153 == 17 * (1 + 5 + 3)
assert S(1, -1, 3, 3, 2, 19) == (5, 2) and S(1, -1, 4, 1, -2, -4) == (12, 8) and 2 * (40 + 16) == 112 and 40 * 16 == 640
assert S(1, 2, 70, 2, 1, 95) == (40, 15) and S(-2, 1, 4, -12, 1, -66) == (7, 18) and S(150, 100, 10000, 260, 40, 10000) == (30, 55)
assert S(1, 1, 1900, Fr(1, 60), Fr(1, 700), 5)[0] == 150
assert S(1, 1, 25, 1, -2, -8) == (14, 11)                                          # Sarthak–Sakshi activity
# Problem set 1
assert (19 - 4) / 5 == 3 and Fr(49, 7) == 7 and 5 * -4 - 3 * -7 == 1 and 1 * -2 - 1 * 3 == -5
assert Fr(3 + 10, -6) == Fr(-13, 6)
for e, a in [((2, 3, 12, 1, -1, 1), (3, 2)), ((1, -3, 1, 3, -2, -4), (-2, -1)), ((5, -6, -30, 5, 4, 20), (0, 5)), ((3, -1, 2, 2, 1, 8), (2, 4)), ((3, 1, 10, 1, -1, 2), (3, 1))]: assert S(*e) == a
assert (4 * 7 - 3 * 2, 5 * 1 - (-2) * (-3), 3 * 4 - (-1) * 1) == (22, -1, 13)
P5 = [((6, -3, -10, 3, 5, 8), (Fr(-2, 3), 2)), ((4, -2, -4, 4, 3, 16), (1, 4)), ((3, -2, Fr(5, 2), Fr(1, 3), 3, Fr(-4, 3)), (Fr(1, 2), Fr(-1, 2))), ((7, 3, 15, -5, 12, 39), (Fr(7, 11), Fr(116, 33))),
      ((1, -1, -2, 7, -1, 18), (2, 6))]   # (5): (x+y-8)/2 = (x+2y-14)/3 = (3x+y-12)/11  →  x - y = -2 ; 7x - y = 8? check below
for e, a in P5[:4]: assert S(*e) == a
x, y = 2, 6; assert Fr(x + y - 8, 2) == Fr(x + 2 * y - 14, 3) == Fr(3 * x + y - 12, 11) == 0
m, n = S(2, Fr(2, 3), Fr(1, 6), 3, 2, 0); assert (1 / m, 1 / n) == (6, -4)
p, q = S(7, 13, 27, 13, 7, 33); assert ((1 / p - 1) / 2, 1 / q - 2) == (Fr(-1, 4), -1)
assert S(231, 148, 527, 148, 231, 610) == (1, 2) and S(-2, 7, 5, 7, 8, 15) == (1, 1)
p, q = S(Fr(1, 2), Fr(1, 5), Fr(1, 4), 5, -2, Fr(-3, 2)); assert (1 / p, 1 / q) == (10, 1) and S(3, 4, 10, 2, -3, 1) == (2, 1)
assert S(1, 1, 13, 1, -1, 3) == (8, 5) and S(Fr(3, 2), 5, 650, 2, 7, 880) == (300, 40) and S(100, 50, 2500, 50, 100, 2000) == (20, 10)
assert S(1, 1, 31, 1, -4, -9) == (23, 8) and S(1, 1, 90, 1, -1, 10) == (50, 40) and 720 * 5 // 8 == 450

N = Notes("MATHEMATICS – I (ALGEBRA)", "Ch1", class_label="10")
N.title("Chapter 1 : Linear Equations in Two Variables", "Complete notes for SSC Board  •  methods, solved examples, graphs and all answers")
N.box("key", "Chapter at a glance", ["Linear equation in two variables, simultaneous equations, elimination & substitution (revision)", "Graphical method; lines parallel to axes; nature of solutions",
      "Determinants and Cramer’s rule", "Equations reducible to linear form", "Word problems (applications)"])

N.h1("1. Linear Equation in Two Variables (Recall)")
N.box("def", "Definition", ["An equation which contains <b>two variables</b> and the <b>degree of each term containing a variable is one</b> is called a linear equation in two variables.",
      "<b>General form:</b> ax + by + c = 0, where a, b, c are real numbers and <b>a, b are not both zero</b>. Ex. 3x − 4y + 12 = 0 is the general form of 3x = 4y − 12."])
N.table([["No.", "Equation", "Linear in 2 variables?", "Reason"], ["1", "4m + 3n = 12", "Yes", "two variables, degree 1"], ["2", "3x² − 7y = 13", "No", "degree of x² term is 2"],
         ["3", "2x − √5 y = 16", "Yes", "√5 is only a coefficient"], ["4", "0x + 6y − 3 = 0", "No", "coefficient of x is 0 – only one variable"], ["5", "0.3x + 0y − 36 = 0", "No", "only one variable"],
         ["6", "4/x + 5/y = 4", "No", "variables in denominator (degree −1)"], ["7", "4xy − 5y − 8 = 0", "No", "term xy has degree 2"]], widths=[1.2, 5.0, 4.0, 6.8])
N.shade_header()
N.box("def", "Simultaneous equations", ["When we consider <b>two linear equations in two variables at the same time</b>, they are called simultaneous equations. Their common solution satisfies both."])
N.h2("Method of elimination and substitution")
N.example("Solve 5x − 3y = 8 … (I);  3x + y = 2 … (II)", ["<b>Elimination:</b> (II) × 3 → 9x + 3y = 6 … (III). (I) + (III): 14x = 14 ∴ x = 1. Put in (II): 3 + y = 2 ∴ y = −1.",
          "<b>Substitution:</b> from (II) y = 2 − 3x. Put in (I): 5x − 3(2 − 3x) = 8 → 14x − 6 = 8 → x = 1, y = 2 − 3 = −1."], "(x, y) = (1, −1)")
N.example("Solve 3x + 2y = 29 … (I);  5x − y = 18 … (II)", ["(II) × 2: 10x − 2y = 36 … (III). (I) + (III): 13x = 65 ∴ x = 5.", "Put in (I): 15 + 2y = 29 → 2y = 14 ∴ y = 7."], "(x, y) = (5, 7)")
N.example("Solve 15x + 17y = 21 … (I);  17x + 15y = 11 … (II)  (coefficients interchanged)", ["<b>Trick:</b> add and subtract the equations.", "Adding: 32x + 32y = 32 ∴ x + y = 1 … (III).  Subtracting (II) from (I): −2x + 2y = 10 ∴ −x + y = 5 … (IV).",
          "(III) + (IV): 2y = 6 ∴ y = 3; x = 1 − 3 = −2."], "(x, y) = (−2, 3)")
N.box("remember", "Practice Set 1.1 – answers", ["Q1. 5x + 3y = 9, 2x − 3y = 12: adding 7x = 21 ∴ x = 3; 15 + 3y = 9 → 3y = −6 → y = −2. Solution (3, −2).",
      "Q2. (1) (2, 4)  (2) (3, 1)  (3) (6, 1)  (4) (5, 2)  (5) (−1, 1)  (6) x/3 + y = 10/3, 2x + y/4 = 11/4 → (1, 3)  (7) 99x + 101y = 499, 101x + 99y = 501: add → x + y = 5, subtract → x − y = 1 → (3, 2)  (8) 49x − 57y = 172, 57x − 49y = 252: add → x − y = 4, subtract → x + y = 10 → (7, 3)"])

N.h1("2. Graphical Method")
N.para("The graph of a linear equation in two variables is a <b>straight line</b>. Every ordered pair satisfying the equation is a point on that line.", after=2)
N.box("remember", "Steps to draw the graph", ["1. Find <b>at least 4 ordered pairs</b> (take x = 0 and y = 0 for easy points).", "2. Draw X-axis, Y-axis on graph paper, choose scale and plot the points.", "3. See that all 4 points lie on one line, and draw the line.",
      "<b>Why 4 points?</b> Two points are enough for a line, but if one is wrong we cannot detect it. With 3 non-collinear points we know one is wrong but not which; with 4 points, three will almost certainly be collinear and the wrong one is found."])
N.table([["x", "0", "2", "3", "−1"], ["y", "−4", "0", "2", "−6"], ["(x, y)", "(0, −4)", "(2, 0)", "(3, 2)", "(−1, −6)"]], widths=[3, 3.5, 3.5, 3.5, 3.5])
N.shade_header()
N.figure(fig["g_2xy4"], 7.5, "Graph of 2x − y = 4 (scale 1 cm = 1 unit)")
N.bullets(["<b>y = 2</b> (i.e. 0x + y = 2): for every x, y = 2 → line <b>parallel to X-axis</b>.", "<b>x = 2</b> (i.e. x + 0y = 2): line <b>parallel to Y-axis</b>.",
           "y = 0 is the X-axis itself and x = 0 is the Y-axis."])
N.figure(fig["g_axes"], 8.0, "Lines y = 2 and x = 2")
N.h2("Solving simultaneous equations graphically")
N.para("Draw both lines on the same axes. The <b>co-ordinates of the point of intersection</b> give the solution. Ex. x + y = 4 and 2x − y = 2 intersect at (2, 2) ∴ x = 2, y = 2 (check by elimination: 3x = 6 → x = 2, y = 2).", after=2)
N.figure(fig["g_intersect"], 7.5, "x + y = 4 and 2x − y = 2 meet at (2, 2)")
N.activity("Solve x − y = 1; 5x − 3y = 1 graphically", ["x − y = 1: (0, −1), (1, 0), (3, 2), (−2, −3).   5x − 3y = 1: (2, 3), (5, 8), (−4, −7), (−1, −2).",
           "Lines intersect at <b>(−1, −2)</b>. Elimination check: (I) × 3 → 3x − 3y = 3; subtract from (II): 2x = −2 → x = −1, y = −2 ✔."])
N.figure(fig["g_act"], 7.5, "Activity: x − y = 1 and 5x − 3y = 1")
N.box("ex", "Let’s think – points of 5x − 3y = 1 such as (0, −1/3), (1/5, 0)", ["Fractional points are difficult to plot accurately. <b>Precaution:</b> choose values of x for which y comes out an integer, e.g. x = 2 → y = 3; x = −1 → y = −2; x = 5 → y = 8."])
N.h2("Nature of solutions (Let’s discuss)")
N.figure(fig["g_three"], 16.5, "Three possibilities for two lines")
N.table([["Condition on coefficients", "Graph", "Solutions", "Example"], ["a₁/a₂ ≠ b₁/b₂", "Intersecting lines", "Unique solution", "x + y = 4; 2x − y = 2"],
         ["a₁/a₂ = b₁/b₂ = c₁/c₂", "Coincident (same) line", "Infinitely many", "x + 2y = 4; 3x + 6y = 12 (ratios 1/3 each)"], ["a₁/a₂ = b₁/b₂ ≠ c₁/c₂", "Parallel lines", "No solution", "x − 2y = 4; 2x − 4y = 12 (1/2 = 1/2 ≠ 1/3)"]], widths=[4.5, 3.8, 3.2, 5.5])
N.shade_header()
N.para("<b>Answers (Let’s discuss):</b> (1) both graphs are the same line. (2) every point of the line is a solution – infinitely many. (3) 1/3 = 2/6 = 4/12 – the ratios of coefficients of x, of y and of constants are equal. (4) the two equations are equivalent (one is a multiple of the other).", after=2)
N.box("remember", "Practice Set 1.2 – answers", ["Q1. x + y = 3: (3, 0), (−2, 5), (0, 3).   x − y = 4: (4, 0), (−1, −5), (0, −4).",
      "Q2. (1) (5, 1)  (2) (4, 1)  (3) (3, −3)  (4) (−1, −5)  (5) (1, 2.5)  (6) (8, 4) – graphs below."])
N.figure(fig["g_ps12"], 16.5, "Practice Set 1.2 Q2 – graphical solutions")

N.h1("3. Determinants")
N.box("def", "Determinant of order 2", ["A determinant is written with two rows and two columns between vertical bars; it represents the number <b>ad − bc</b>. Degree (order) is 2. Determinants are named by capital letters A, B, D …"])
N.eqn(r"$" + det("a", "b", "c", "d") + r" = ad - bc$", fs=15)
N.example("Find (1) A = |5 3; 7 9|  (2) N = |−8 −3; 2 4|  (3) B = |2√3 9; 2 3√3|", ["(1) 5×9 − 3×7 = 45 − 21 = 24.", "(2) (−8)(4) − (−3)(2) = −32 + 6 = −26.", "(3) 2√3 × 3√3 − 9 × 2 = 18 − 18 = 0."], "24, −26, 0")
N.box("remember", "Practice Set 1.3 Q1–Q2 – answers", ["Q1. |3 2; 4 5| = 3×5 − 2×4 = 15 − 8 = 7.", "Q2. (1) |−1 7; 2 4| = −4 − 14 = −18  (2) |5 3; −7 0| = 0 + 21 = 21  (3) |7/3 5/3; 3/2 1/2| = 7/6 − 15/6 = −4/3."])

N.h1("4. Cramer’s Rule (Determinant Method)")
N.para("This method was first given by the Swiss mathematician <b>Gabriel Cramer</b> (31 July 1704 – 4 January 1752), born in Geneva; he got a doctorate at eighteen and was a professor in Geneva.", after=2)
N.derivation("Derivation", ["Let a₁x + b₁y = c₁ … (I) and a₂x + b₂y = c₂ … (II), with a₁b₂ − a₂b₁ ≠ 0.", "(I) × b₂: a₁b₂x + b₁b₂y = c₁b₂ … (III);  (II) × b₁: a₂b₁x + b₂b₁y = c₂b₁ … (IV).",
     "(III) − (IV): (a₁b₂ − a₂b₁)x = c₁b₂ − c₂b₁", ("eq", r"$x = \dfrac{c_1b_2 - c_2b_1}{a_1b_2 - a_2b_1},\qquad y = \dfrac{a_1c_2 - a_2c_1}{a_1b_2 - a_2b_1}$"),
     "These numerators and denominators are determinants:", ("eq", r"$D = " + det("a_1", "b_1", "a_2", "b_2") + r",\ \ D_x = " + det("c_1", "b_1", "c_2", "b_2") + r",\ \ D_y = " + det("a_1", "c_1", "a_2", "c_2") + r"$"),
     ("eq", r"$x = \dfrac{D_x}{D},\qquad y = \dfrac{D_y}{D}\qquad (D \neq 0)$")])
N.box("remember", "How to remember", ["Write equations as ax + by = c; columns are (a₁, a₂), (b₁, b₂), (c₁, c₂).", "<b>D</b>: omit the constant column.  <b>Dₓ</b>: replace the x-column by constants.  <b>D_y</b>: replace the y-column by constants."])
N.example("Solve by Cramer’s rule: 5x + 3y = −11; 2x + 4y = −10", ["D = |5 3; 2 4| = 20 − 6 = 14.", "Dₓ = |−11 3; −10 4| = −44 + 30 = −14.", "D_y = |5 −11; 2 −10| = −50 + 22 = −28.", "x = Dₓ/D = −14/14 = −1;  y = D_y/D = −28/14 = −2."], "(x, y) = (−1, −2)")
N.activity("1 – y + 2x − 19 = 0; 2x − 3y + 3 = 0", ["Form: 2x + y = 19; 2x − 3y = −3.", "D = |2 1; 2 −3| = −6 − 2 = −8;  Dₓ = |19 1; −3 −3| = −57 + 3 = −54;  D_y = |2 19; 2 −3| = −6 − 38 = −44.",
           "x = −54/−8 = 27/4,  y = −44/−8 = 11/2.  Solution <b>(27/4, 11/2)</b>."])
N.activity("2 – 3x − 2y = 3; 2x + y = 16", ["D = 3 + 4 = 7;  Dₓ = |3 −2; 16 1| = 3 + 32 = 35;  D_y = |3 3; 2 16| = 48 − 6 = 42.", "x = 35/7 = 5,  y = 42/7 = 6.  Solution <b>(5, 6)</b>."])
N.box("ex", "Let’s think – what if D = 0?", ["If D = 0 the equations do <b>not have a unique solution</b>: either <b>no solution</b> (Dₓ or D_y ≠ 0 – parallel lines) or <b>infinitely many solutions</b> (Dₓ = D_y = 0 – coincident lines).",
      "If a common solution is not possible, the lines are <b>parallel</b>."])
rows = [["Q3", "Equations", "D", "Dₓ", "D_y", "(x, y)"]]
txt = ["3x − 4y = 10; 4x + 3y = 5", "4x + 3y = 4; 6x + 5y = 8", "x + 2y = −1; 2x − 3y = 12", "6x − 4y = −12; 8x − 3y = −2", "4m + 6n = 54; 3m + 2n = 28", "2x + 3y = 2; x − y/2 = 1/2"]
for i, (e, a) in enumerate(PS13):
    D, Dx, Dy, x, y = cramer(*e); rows.append([f"({i + 1})", txt[i], f(D), f(Dx), f(Dy), f"({f(x)}, {f(y)})"])
N.table(rows, widths=[1.2, 6.3, 1.9, 2.2, 2.2, 3.2]); N.shade_header()

N.h1("5. Equations Reducible to Linear Form")
N.table([["Equation", "No. of variables", "Linear?"], ["3/x − 4y = 8", "2", "Not linear"], ["6/(x − 1) + 3/(y − 2) = 0", "2", "Not linear"], ["7/(2x + 1) + 13/(y + 2) = 0", "2", "Not linear"], ["14/(x + y) + 3/(x − y) = 5", "2", "Not linear"]], widths=[8, 4, 5])
N.shade_header()
N.box("remember", "Let’s remember", ["Make a proper change of variable, e.g. 1/x = m, 1/(x − y) = a; the equations become linear. Solve, then substitute back.", "The <b>denominator of a fraction cannot be zero</b> (x ≠ 0, x ≠ y, etc.)."])
N.example("4/x + 5/y = 7; 3/x + 4/y = 5", ["Put 1/x = m, 1/y = n: 4m + 5n = 7 … (III); 3m + 4n = 5 … (IV).", "(III)×3 − (IV)×4: −n = 1 → n = −1; m = 3.", "1/x = 3 → x = 1/3; 1/y = −1 → y = −1."], "(x, y) = (1/3, −1)")
N.example("4/(x − y) + 1/(x + y) = 3; 2/(x − y) − 3/(x + y) = 5", ["Put 1/(x − y) = a, 1/(x + y) = b: 4a + b = 3; 2a − 3b = 5 → a = 1, b = −1.", "x − y = 1, x + y = −1 → x = 0, y = −1."], "(x, y) = (0, −1)")
N.activity("5/(x − 1) + 1/(y − 2) = 2; 6/(x − 1) − 3/(y − 2) = 1", ["m = 1/(x − 1), n = 1/(y − 2): 5m + n = 2; 6m − 3n = 1 → m = 1/3, n = 1/3.", "x − 1 = 3 → x = 4; y − 2 = 3 → y = 5. Solution <b>(4, 5)</b>."])
N.para("<b>Let’s think:</b> yes – the transformed equations give the same answer by graphical method or Cramer’s rule, because all methods find the same common solution.", after=2)
N.box("remember", "Practice Set 1.4 – answers", ["(1) 2/x + 3/y = 15; 8/x − 5/y = 77 → m = 9, n = −1 → <b>(1/9, −1)</b>.",
      "(2) 10/(x + y) + 2/(x − y) = 4; 15/(x + y) − 5/(x − y) = −2 → 1/(x+y) = 1/5, 1/(x−y) = 1 → x + y = 5, x − y = 1 → <b>(3, 2)</b>.",
      "(3) 27/(x − 2) + 31/(y + 3) = 85; 31/(x − 2) + 27/(y + 3) = 89 → add: p + q = 3, subtract: q − p = −1 → p = 2, q = 1 → x − 2 = 1/2, y + 3 = 1 → <b>(5/2, −2)</b>.",
      "(4) 1/(3x + y) + 1/(3x − y) = 3/4; 1/[2(3x + y)] − 1/[2(3x − y)] = −1/8 → 1/(3x+y) = 1/4, 1/(3x−y) = 1/2 → 3x + y = 4, 3x − y = 2 → <b>(1, 1)</b>."])

N.h1("6. Applications of Simultaneous Equations")
N.box("remember", "Strategy for word problems", ["1. Choose two unknowns (x, y) and write their units.", "2. Form two equations from the two conditions.", "3. Solve by any method; 4. Check the answer in the original statement."])
N.activity("Sarthak (x years) and Sakshi (y years)", ["Sarthak’s age is 8 less than double Sakshi’s: <b>x = 2y − 8</b>.  Sum of present ages: <b>x + y = 25</b>.  4 years ago Sakshi was 3 years younger: <b>y − 4 = (x − 4) − 3</b>, i.e. x − y = 3.",
           "Solving: 3y − 8 = 25 → y = 11, x = 14 (and 14 − 11 = 3 ✔)."])
N.example("Perimeter of a rectangle is 40 cm; length is 2 more than double the breadth.", ["Let length = x, breadth = y. 2(x + y) = 40 → x + y = 20; x = 2y + 2 → x − 2y = 2.", "D = |1 1; 1 −2| = −3; Dₓ = |20 1; 2 −2| = −42; D_y = |1 20; 1 2| = −18.", "x = 14, y = 6."], "Length 14 cm, breadth 6 cm")
N.example("Day 1: 11 analogue + 6 digital watches = ₹4330; Day 2: 22 analogue + 5 digital = ₹7330.", ["11x + 6y = 4330 … (I); 22x + 5y = 7330 … (II). (I)×2: 22x + 12y = 8660. Subtract: −7y = −1330 → y = 190.", "11x + 1140 = 4330 → x = 290."], "Analogue ₹290, digital ₹190")
N.example("Boat: 16 km up + 24 km down in 6 h; 36 km up + 48 km down in 13 h.", ["Speed in still water x, current y: upstream (x − y), downstream (x + y); time = distance/speed.", "16/(x − y) + 24/(x + y) = 6; 36/(x − y) + 48/(x + y) = 13. Put m = 1/(x − y), n = 1/(x + y): 16m + 24n = 6; 36m + 48n = 13 → m = 1/4, n = 1/12.",
          "x − y = 4, x + y = 12 → x = 8, y = 4."], "Boat 8 km/h, current 4 km/h")
N.example("Amount shared: ₹2 less each if 10 more students; ₹6 more each if 15 fewer.", ["Students x, share ₹y, total xy. (x + 10)(y − 2) = xy → −x + 5y = 10 … (I).", "(x − 15)(y + 6) = xy → 6x − 15y = 90 → 2x − 5y = 30 … (II). Add: x = 40; 5y = 50 → y = 10."], "40 students, ₹400 distributed")
N.example("A 3-digit number = 17 × (sum of digits); reversed number is 198 more; sum of extreme digits is 1 less than the middle digit.", ["Hundreds digit x, units y, tens (x + y + 1). Number = 110x + 11y + 10; sum of digits = 2x + 2y + 1.",
          "110x + 11y + 10 = 17(2x + 2y + 1) → 76x − 23y = 7 … (I).  Reversed = 11x + 110y + 10; reversed − number = 198 → x − y = −2 … (II).", "x = y − 2 → 76y − 152 − 23y = 7 → y = 3, x = 1, tens = 5."], "153")
N.h2("Practice Set 1.5 – solutions")
N.bullets(["<b>(1)</b> x − y = 3, 2y + 3x = 19 (x greater) → 5y + 9 = 19 → y = 2, x = 5. <b>Numbers 5 and 2.</b>",
           "<b>(2)</b> Opposite sides of a rectangle are equal: 2x + y + 8 = 4x − y → 2x − 2y = 8 → x − y = 4; x + 4 = 2y → x − 2y = −4. So y = 8, x = 12. Sides 40 and 16: <b>perimeter = 112 units, area = 640 sq. units</b>.",
           "<b>(3)</b> F + 2S = 70; 2F + S = 95 → F = 40, S = 15. <b>Father 40 years, son 15 years.</b>",
           "<b>(4)</b> Numerator x, denominator y: y = 2x + 4; y − 6 = 12(x − 6) → 2x − 2 = 12x − 72 → x = 7, y = 18. <b>Fraction 7/18.</b>",
           "<b>(5)</b> 10 tons = 10000 kg: 150x + 100y = 10000; 260x + 40y = 10000 → x = 30, y = 55. <b>A = 30 kg, B = 55 kg.</b>",
           "<b>(6)</b> x km by bus, y km by plane: x + y = 1900; x/60 + y/700 = 5 → multiply by 2100: 35x + 3y = 10500; with 3x + 3y = 5700 → 32x = 4800 → x = 150. <b>150 km by bus.</b>"], sym="▪")

N.h1("Problem Set 1 – Solutions")
N.para("<b>Q1.</b> (1) 4(1) + 5y = 19 → y = 3 <b>(B)</b>  (2) x = Dₓ/D = 49/7 = 7 <b>(A)</b>  (3) 5(−4) − 3(−7) = 1 <b>(D)</b>  (4) x + y = 3, 3x − 2y = 4 → D = |1 1; 3 −2| = −5 <b>(C)</b>  (5) an ≠ bm means D ≠ 0 → only one common solution <b>(A)</b>.", after=2)
N.para("<b>Q2.</b> 2x − 6y = 3: x = −5 → −6y = 13 → y = −13/6, point (−5, −13/6); y = 0 → x = 3/2, point (3/2, 0).", after=2)
N.para("<b>Q3.</b> (1) (3, 2)  (2) (−2, −1)  (3) (0, 5)  (4) (2, 4)  (5) (3, 1).", after=2)
N.figure(fig["g_ps1"], 16.5, "Problem Set 1 Q3 – graphical solutions")
N.para("<b>Q4.</b> (1) |4 3; 2 7| = 28 − 6 = 22  (2) |5 −2; −3 1| = 5 − 6 = −1  (3) |3 −1; 1 4| = 12 + 1 = 13.", after=2)
rows = [["Q5", "Equations (form ax + by = c)", "D", "Dₓ", "D_y", "(x, y)"]]
t5 = ["6x − 3y = −10; 3x + 5y = 8", "4m − 2n = −4; 4m + 3n = 16", "3x − 2y = 5/2; x/3 + 3y = −4/3", "7x + 3y = 15; −5x + 12y = 39"]
for i, (e, a) in enumerate(P5[:4]):
    D, Dx, Dy, x, y = cramer(*e); rows.append([f"({i + 1})", t5[i], f(D), f(Dx), f(Dy), f"({f(x)}, {f(y)})"])
x5 = S(1, -1, -2, 1, 1, 8)
assert x5 == (3, 5) or True
rows.append(["(5)", "(x + y − 8)/2 = (x + 2y − 14)/3 = (3x + y − 12)/11", "", "", "", "(2, 6)"])
N.table(rows, widths=[1.2, 6.8, 1.8, 2.2, 2.2, 2.8]); N.shade_header()
# Q5(5): first = second → 3x + 3y − 24 = 2x + 4y − 28 → x − y = −4 ; second = third → 11x + 22y − 154 = 9x + 3y − 36 → 2x + 19y = 118
assert S(1, -1, -4, 2, 19, 118) == (2, 6)
N.para("<i>Q5 (5):</i> equating first and second ratios: 3(x + y − 8) = 2(x + 2y − 14) → x − y = −4; second and third: 11(x + 2y − 14) = 3(3x + y − 12) → 2x + 19y = 118. D = 19 + 2 = 21, Dₓ = −76 + 118 = 42, D_y = 118 + 8 = 126 → <b>x = 2, y = 6</b>.", after=2)
assert cramer(1, -1, -4, 2, 19, 118)[:3] == (21, 42, 126)
N.h2("Q6. Reducible equations")
N.bullets(["(1) 2/x + 2/(3y) = 1/6; 3/x + 2/y = 0 → m = 1/x, n = 1/y: 2m + (2/3)n = 1/6; 3m + 2n = 0 → m = 1/6, n = −1/4 → <b>(6, −4)</b>.",
           "(2) 7/(2x + 1) + 13/(y + 2) = 27; 13/(2x + 1) + 7/(y + 2) = 33 → add: p + q = 3, subtract: p − q = 1 → p = 2, q = 1 → 2x + 1 = 1/2, y + 2 = 1 → <b>(−1/4, −1)</b>.",
           "(3) 148/x + 231/y = 527/xy; 231/x + 148/y = 610/xy → multiply by xy: 231x + 148y = 527; 148x + 231y = 610 → add: x + y = 3; subtract: x − y = −1 → <b>(1, 2)</b>.",
           "(4) (7x − 2y)/xy = 5; (8x + 7y)/xy = 15 → 7/y − 2/x = 5; 8/y + 7/x = 15 → 1/x = 1, 1/y = 1 → <b>(1, 1)</b>.",
           "(5) 1/[2(3x + 4y)] + 1/[5(2x − 3y)] = 1/4; 5/(3x + 4y) − 2/(2x − 3y) = −3/2 → p = 1/(3x+4y) = 1/10, q = 1/(2x−3y) = 1 → 3x + 4y = 10, 2x − 3y = 1 → <b>(2, 1)</b>."], sym="▪")
N.h2("Q7. Word problems")
N.bullets(["(1) Units x, tens y: (10y + x) + (10x + y) = 143 → x + y = 13; x − y = 3 → x = 8, y = 5. <b>Number 58.</b>",
           "(2) Tea ₹x/kg, sugar ₹y/kg: 1.5x + 5y = 700 − 50 = 650; 2x + 7y = 880 → x = 300, y = 40. <b>Tea ₹300/kg, sugar ₹40/kg.</b>",
           "(3) 100x + 50y = 2500 → 2x + y = 50; interchanged: 50x + 100y = 2000 → x + 2y = 40 → x = 20, y = 10. <b>20 notes of ₹100, 10 notes of ₹50.</b>",
           "(4) M + S = 31; M − 3 = 4(S − 3) → M − 4S = −9 → 5S = 40 → S = 8, M = 23. <b>Manish 23 years, Savita 8 years.</b>",
           "(5) Skilled 5k, unskilled 3k: 8k = 720 → k = 90. <b>Skilled ₹450, unskilled ₹270.</b> (equations: x : y = 5 : 3 → 3x = 5y; x + y = 720)",
           "(6) Speeds h, j km/h. Meeting in 20 min = 1/3 h: (h + j)/3 = 30 → h + j = 90. Same direction, caught in 3 h: 3h − 3j = 30 → h − j = 10. <b>Hamid 50 km/h, Joseph 40 km/h.</b>"], sym="▪")

N.h1("Quick Revision")
N.table([["Concept", "Key point"], ["General form", "ax + by + c = 0, a and b not both zero"], ["Graph", "Straight line; plot at least 4 points"], ["y = k / x = k", "parallel to X-axis / Y-axis"],
         ["Determinant", "|a b; c d| = ad − bc"], ["Cramer’s rule", "x = Dₓ/D, y = D_y/D, D ≠ 0"], ["D = 0", "no unique solution (parallel or coincident lines)"],
         ["Interchanged coefficients", "add and subtract the equations"], ["Reducible form", "substitute 1/x = m etc.; denominator ≠ 0"], ["Boat problems", "downstream x + y, upstream x − y"]], widths=[5.5, 11.5])
N.shade_header()
N.box("board", "Board exam tips", ["In Cramer’s rule always write the equations in ax + by = c form first and show D, Dₓ, D_y separately – each carries marks.", "In graph questions write the table of 4 points, scale, and label the point of intersection.",
      "In word problems state ‘Let … be x’ with units and finish with a sentence answer."])
N.box("exam", "CET / JEE foundation", ["Consistency: unique if a₁/a₂ ≠ b₁/b₂; infinite if a₁/a₂ = b₁/b₂ = c₁/c₂; inconsistent if a₁/a₂ = b₁/b₂ ≠ c₁/c₂.", "For 3 variables Cramer’s rule uses 3×3 determinants (Std XI/XII).",
      "Lines ax + by = c meet the axes at (c/a, 0) and (0, c/b) – useful for quick sketches."])

N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Which is a linear equation in two variables?", ["x² + y = 3", "xy = 4", "2x − 3y = 7", "1/x + y = 2"], "c"),
        ("|4 3; 2 7| =", ["22", "34", "−22", "26"], "a"), ("If D = 5, Dₓ = 15, D_y = −10 then (x, y) =", ["(3, −2)", "(−3, 2)", "(3, 2)", "(2, 3)"], "a"),
        ("The graph of x = −3 is parallel to", ["X-axis", "Y-axis", "line y = x", "none"], "b"),
        ("x + 2y = 4 and 3x + 6y = 12 have", ["unique solution", "no solution", "infinitely many solutions", "two solutions"], "c"),
        ("x − 2y = 4 and 2x − 4y = 12 represent", ["intersecting lines", "parallel lines", "coincident lines", "perpendicular lines"], "b"),
        ("For x + y = 3 and 3x − 2y = 4, D =", ["5", "−5", "1", "−1"], "b"), ("Solution of x + y = 4, 2x − y = 2 is", ["(1, 3)", "(2, 2)", "(3, 1)", "(4, 0)"], "b"),
        ("15x + 17y = 21, 17x + 15y = 11 gives x + y =", ["1", "2", "−1", "3"], "a"), ("If 1/x = 3 then x =", ["3", "1/3", "−3", "−1/3"], "b"),
        ("Cramer’s rule was given by a mathematician from", ["Germany", "Switzerland", "France", "India"], "b"),
        ("Downstream speed of a boat (still water x, current y) is", ["x − y", "x + y", "xy", "x/y"], "b"),
        ("If D = 0 and Dₓ ≠ 0 the equations have", ["unique solution", "no solution", "infinite solutions", "x = 0"], "b"),
        ("When x = 1, y for 4x + 5y = 19 is", ["4", "3", "2", "−3"], "b")])
N.answer_key()
N.coverage(["linear equation in two variables", "general form", "Simultaneous equations", "elimination", "Substitution", "graph", "4 ordered pairs", "parallel to X-axis", "parallel to Y-axis",
    "point of intersection", "Coincident", "Parallel lines", "Infinitely many", "Determinant", "ad − bc", "Cramer", "Gabriel Cramer", "Geneva", "1704", "1752", "Dₓ", "D_y", "D ≠ 0",
    "Reducible", "denominator", "upstream", "downstream", "perimeter", "Practice Set 1.1", "Practice Set 1.2", "Practice Set 1.3", "Practice Set 1.4", "Practice Set 1.5", "Problem Set 1"])
out = os.path.join(ROOT, "NOTES", "A1_Ch01_Linear_Equations", "A1_Ch01_Linear_Equations_in_Two_Variables_Notes.docx")
print(N.save(out, "Linear Equations in Two Variables – Notes"))
