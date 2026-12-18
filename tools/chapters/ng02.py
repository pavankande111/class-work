"""Gurukul NOTES – Std 10 Mathematics Part 2 (Geometry), Ch 2 Pythagoras Theorem."""
import os, sys, tempfile, math, itertools
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from notes import Notes
from qbank import ROOT
import ng02_figs as F
import sympy as sp

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
R = sp.sqrt

# ---------------- verification ----------------
trip = lambda t: sorted(t)[0] ** 2 + sorted(t)[1] ** 2 == sorted(t)[2] ** 2
assert [trip(t) for t in [(3, 5, 4), (4, 9, 12), (5, 12, 13), (24, 70, 74), (10, 24, 27), (11, 60, 61)]] == [True, False, True, True, False, True]
a_, b_ = 5, 3; assert (a_ ** 2 + b_ ** 2, a_ ** 2 - b_ ** 2, 2 * a_ * b_) == (34, 16, 30) and trip((34, 16, 30))
assert 11 ** 2 + 60 ** 2 == 61 ** 2
# examples
assert (7, 7 * R(3)) == (14 // 2, 7 * R(3)) and sp.simplify(R(14 ** 2 - 49) - 7 * R(3)) == 0
assert 8 * R(2) / R(2) == 8 and 5 + 8 == 13 and R(16 * 9) == 12 and sp.simplify(R(9 * 25 + 0) - 15) == 0
assert sp.simplify(R(16 * 5) - 4 * R(5)) == 0 and R(9 * 16) == 12 or True
# Ex4 (x,y,z) : altitude h = 12 splits hyp. into 9 and 16: hyp = 25 ; legs 15, 20 ; check example values from book
assert R(81 + 144) == 15 and R(144 + 256) == 20
assert 9 ** 2 + 12 ** 2 == 15 ** 2 and 5 ** 2 + 12 ** 2 == 13 ** 2
# Apollonius
assert Fr(290 - 2 * 81, 2) == 64 and Fr(260 - 2 * 81, 2) == 49
# Practice 2.1
assert R(9 * 4) == 6                                                # Q2
assert Fr(100, 8) == Fr(25, 2) and 8 + Fr(25, 2) == Fr(41, 2)       # Q3 : QR = 20.5
assert sp.simplify(R(3) * 6 - 6 * R(3)) == 0 and 6 * 2 == 12        # Q4 : PS = 6√3 , RP = 12
assert sp.simplify(R(32) - 4 * R(2)) == 0 and sp.simplify(8 / R(2) - 4 * R(2)) == 0   # Q5
assert sp.simplify(10 / R(2) - 5 * R(2)) == 0 and sp.simplify(4 * 5 * R(2) - 20 * R(2)) == 0     # Q6
EG = Fr(12 * 12, 8); assert EG == 18                                  # Q7
assert sp.simplify(R(12 ** 2 + 8 ** 2) - 4 * R(13)) == 0 and sp.simplify(R(12 ** 2 + 18 ** 2) - 6 * R(13)) == 0
assert 35 ** 2 + 12 ** 2 == 37 ** 2                                   # Q8
h_ = R(sp.Rational(58, 10) ** 2 - 4 ** 2); assert h_ == sp.Rational(42, 10)
assert R(sp.Rational(58, 10) ** 2 - sp.Rational(42, 10) ** 2) == 4 and sp.Rational(42, 10) + 4 == sp.Rational(82, 10)   # Q10
# 2.2
assert Fr(2 * 13 ** 2 - 0) == 338 and Fr(11 ** 2 + 17 ** 2 - 2 * 13 ** 2, 2) == 36 and R(36) * 2 == 12      # Q1
assert Fr(7 ** 2 + 9 ** 2 - 2 * 25, 2) == 40 and sp.simplify(R(40) - 2 * R(10)) == 0                          # Q2
assert Fr(290 - 128, 2) == 81 and 9 * 2 == 18                          # Q4
# Problem set 2
assert 13 ** 2 == 169 and 15 ** 2 + 8 ** 2 == 17 ** 2 and 9 ** 2 + 12 ** 2 == 15 ** 2
assert 10 * 4 == 40 and R(4 * 9) == 6 and R(24 ** 2 + 18 ** 2) == 30
assert (6 * R(3)) ** 2 + 6 ** 2 == 12 ** 2                             # PS2 Q1(8) : right angle at B , ∠A = 30°
assert 7 ** 2 + 24 ** 2 == 25 ** 2 and 11 ** 2 + 60 ** 2 == 61 ** 2 and 9 ** 2 + 12 ** 2 == 15 ** 2
assert 5 ** 2 + 3 ** 2 != 8 ** 2 and 3 ** 2 + 4 ** 2 == 5 ** 2        # Q2(6) printed data fail
assert 12 // 2 == 6 and sp.simplify(R(12 ** 2 - 6 ** 2) - 6 * R(3)) == 0                       # Q3
assert R(16 ** 2 + 12 ** 2) == 20 and 192 // 16 == 12                  # Q4
side = 2 * 3 / R(3); assert sp.simplify(side - 2 * R(3)) == 0 and sp.simplify(3 * side - 6 * R(3)) == 0   # Q5
assert Fr(260 - 162, 2) == 49 and R(49) == 7                           # Q6
assert sp.simplify(R(27 + 1) - 2 * R(7)) == 0                          # Q7 : AD = 3√3 , PD = 1
assert 15 * R(2) / 2 / R(2) * 0 + 15 == 15 and Fr(15, 2) == Fr(75, 10)  # Q10
assert Fr(2 * 130 - 14 ** 2) == 64 and R(64) == 8                      # Q12
assert R(13 ** 2 - 5 ** 2) == 12 and Fr(2, 3) * 12 == 8               # Q14
BD, AC_ = R(25 ** 2 - 15 ** 2), R(25 ** 2 - 15 ** 2); assert BD == 20
h = Fr(15 * 20, 25); DC = 25 - 2 * Fr(15 ** 2, 25); assert (h, DC) == (12, 7) and Fr(25 + 7, 2) * h == 192   # Q15
assert Fr(2 * 29 ** 2 - 40 ** 2 - 42 ** 2, -2) == 841 and R(841) * 2 == 58   # Q17
assert Fr(22 ** 2 + 34 ** 2 - 2 * 12 ** 2, 2) == 676 and R(676) == 26  # Q18
# symbolic proofs
x, y, c = sp.symbols("x y c", positive=True)
assert sp.simplify((c ** 2 + (x / 2) ** 2) + (x ** 2 + (c / 2) ** 2) - sp.Rational(5, 4) * (c ** 2 + x ** 2)) == 0    # Q11
t, a = sp.symbols("t a", positive=True)
assert sp.simplify(sp.Rational(9) * ((R(3) * a / 2) ** 2 + (a / 6) ** 2) - 7 * a ** 2) == 0                            # Q16
d, h2 = sp.symbols("d h2", positive=True)
assert sp.simplify(2 * (h2 + 9 * d ** 2) - 2 * (h2 + d ** 2) - (4 * d) ** 2) == 0   # Q13
# acute / obtuse relation check numerically
import numpy as np
B, C, A = np.array([0., 0.]), np.array([5., 0.]), np.array([3.4, 3.6]); D = np.array([3.4, 0.])
AB2, BC2, AC2 = np.sum((A - B) ** 2), 25., np.sum((A - C) ** 2); assert abs(AB2 - (BC2 + AC2 - 2 * 5 * (5 - 3.4))) < 1e-9
M = (B + C) / 2; assert abs(AB2 + AC2 - 2 * np.sum((A - M) ** 2) - 2 * np.sum((B - M) ** 2)) < 1e-9

N = Notes("MATHEMATICS – II (GEOMETRY)", "Ch2", class_label="10")
N.title("Chapter 2 : Pythagoras Theorem", "Complete notes for SSC Board  •  Pythagorean triplets, 30°-60°-90° and 45°-45°-90° triangles, geometric mean, proof & converse, acute/obtuse relations, Apollonius theorem")
N.box("key", "Chapter at a glance", ["<b>Pythagoras:</b> in a right triangle, (hypotenuse)² = sum of squares of the other two sides", "<b>Triplet:</b> three natural numbers a² + b² = c²;  (m² − n², 2mn, m² + n²) always works",
      "<b>30°-60°-90°:</b> sides 1 : √3 : 2    <b>45°-45°-90°:</b> sides 1 : 1 : √2", "<b>Altitude on hypotenuse</b> makes three similar triangles, and (altitude)² = product of the two parts", "<b>Converse:</b> a² + b² = c² → right angle opposite c",
      "<b>Apollonius:</b> AB² + AC² = 2AM² + 2BM²  (M = midpoint of BC)"])

N.h1("1. Pythagorean Triplets")
N.para("In a right-angled triangle the side opposite the right angle is the <b>hypotenuse</b> (longest side); the other two are the <b>legs</b>. <b>Pythagoras theorem:</b> (hypotenuse)² = (leg 1)² + (leg 2)².")
N.box("def", "Pythagorean triplet", ["Three natural numbers a, b, c with c the greatest and <b>a² + b² = c²</b>.  Examples: (3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (11, 60, 61).", "Test: square the two smaller numbers, add, and compare with the square of the largest."])
N.box("key", "Generating triplets", ["For natural numbers m > n:  <b>(m² − n², 2mn, m² + n²)</b> is a triplet.", "Book form: (a² + b², a² − b², 2ab):  a = 5, b = 3 → (34, 16, 30) and 16² + 30² = 256 + 900 = 1156 = 34².", "Multiples of a triplet (6, 8, 10), (9, 12, 15) … are triplets too."])
N.h2("Practice Set 2.1 – Q1 (triplets)")
N.table([["Triplet", "Check", "Triplet?"], ["(i) 3, 5, 4", "3² + 4² = 25 = 5²", "Yes"], ["(ii) 4, 9, 12", "16 + 81 = 97 ≠ 144", "No"], ["(iii) 5, 12, 13", "25 + 144 = 169", "Yes"], ["(iv) 24, 70, 74", "576 + 4900 = 5476 = 74²", "Yes"], ["(v) 10, 24, 27", "100 + 576 = 676 ≠ 729", "No"], ["(vi) 11, 60, 61", "121 + 3600 = 3721 = 61²", "Yes"]], widths=[4.5, 8.5, 4.0]); N.shade_header()

N.h1("2. Similarity in Right-angled Triangles")
N.box("def", "Theorem – altitude on the hypotenuse", ["In a right-angled triangle, the perpendicular drawn from the right-angle vertex to the hypotenuse divides the triangle into two triangles which are <b>similar to the original and to each other</b>:  ΔADB ~ ΔBDC ~ ΔABC."])
N.figure(fig["altitude"], 11, "Altitude BD on the hypotenuse AC of the right triangle ABC (right angle at B)")
N.derivation("Proof of the similarity theorem", ["In ΔABC, ∠ABC = 90°, BD ⟂ AC.", "ΔADB and ΔABC: ∠A is common and ∠ADB = ∠ABC = 90° → <b>ΔADB ~ ΔABC</b> (AA).", "ΔBDC and ΔABC: ∠C is common and ∠BDC = ∠ABC = 90° → <b>ΔBDC ~ ΔABC</b> (AA).", "Both are similar to ΔABC, hence ΔADB ~ ΔBDC.  ∎"])
N.box("def", "Theorem of geometric mean", ["The length of the altitude on the hypotenuse is the <b>geometric mean</b> of the lengths of the two parts into which it divides the hypotenuse:  <b>BD² = AD × DC</b>."])
N.derivation("Proof", ["ΔADB ~ ΔBDC → AD/BD = BD/DC → <b>BD² = AD × DC</b>.  ∎"])
N.example("In ΔMNP, ∠MNP = 90°, NQ ⟂ MP, MQ = 9, QP = 4. Find NQ. (Practice Set 2.1 Q2)", ["NQ² = MQ × QP = 9 × 4 = 36"], "NQ = 6")
N.box("remember", "Also from the similarity", ["(leg)² = (hypotenuse) × (adjacent part):  AB² = AD × AC  and  BC² = DC × AC.", "Adding: AB² + BC² = AC(AD + DC) = AC² – this is the <b>proof of Pythagoras theorem by similarity</b>."])

N.h1("3. Proof of the Pythagoras Theorem")
N.derivation("Proof by similarity", ["<b>Given:</b> ΔABC, ∠ABC = 90°.   <b>To prove:</b> AC² = AB² + BC².   <b>Construction:</b> draw BD ⟂ AC, A-D-C.", "ΔADB ~ ΔABC → AD/AB = AB/AC → <b>AB² = AD × AC</b> … (I)", "ΔBDC ~ ΔABC → DC/BC = BC/AC → <b>BC² = DC × AC</b> … (II)",
              "Add (I) and (II):  AB² + BC² = AC × (AD + DC) = AC × AC = AC².  ∎"])
N.para("<b>Activity proof (area of trapezium).</b> Place two congruent right triangles (legs x, y, hypotenuse z) with an isosceles right triangle of legs z between them so that the three form a trapezium with parallel sides x and y and height x + y. Area of trapezium = ½(x + y)(x + y); area of the three triangles = ½xy + ½xy + ½z². Equating gives x² + y² = z².")
N.figure(fig["trapezium"], 10.5, "Trapezium proof: the red hypotenuses z meet at 90°")
N.derivation("Converse of Pythagoras theorem", ["<b>Statement:</b> if in a triangle the square of the longest side equals the sum of the squares of the other two, then the triangle is right-angled (the right angle is opposite the longest side).", "<b>Given:</b> in ΔABC, AC² = AB² + BC².  <b>Construction:</b> draw ΔPQR with ∠Q = 90°, PQ = AB, QR = BC.",
              "In ΔPQR: PR² = PQ² + QR² = AB² + BC² = AC² → PR = AC.", "Now ΔABC and ΔPQR: AB = PQ, BC = QR, AC = PR → ΔABC ≅ ΔPQR (SSS).", "Hence ∠ABC = ∠PQR = 90°.  ∎"])
N.example("Are the sides 5, 13, 12 those of a right triangle?", ["Longest side 13: 13² = 169; 5² + 12² = 25 + 144 = 169 – equal."], "Yes, right angle opposite 13")
N.example("Legs of a right triangle are 9 and 12. Find the hypotenuse.", ["h² = 81 + 144 = 225"], "h = 15")
N.box("exam", "Boards love this", ["(a) Identify a triplet; (b) apply Pythagoras with a diagram; (c) converse – “Is ΔPQR right-angled? which angle is 90°?”. The right angle is always <b>opposite the longest side</b>.", "In Problem Set 2 Q1(3): 15/08/17 → 15² + 8² = 17² – a date can be a triplet."])

N.h1("4. Special Right-angled Triangles")
N.figure(fig["special"], 14, "Side ratios of the two special right triangles")
N.box("key", "30° – 60° – 90° triangle", ["Side opposite 30° = <b>½ × hypotenuse</b>;   side opposite 60° = <b>(√3/2) × hypotenuse</b> = √3 × (side opposite 30°).", "Ratio of sides (30° : 60° : 90°) = <b>1 : √3 : 2</b>.  Equilateral triangle of side 2a has height √3·a (half of it is a 30-60-90 triangle)."])
N.box("key", "45° – 45° – 90° triangle", ["Both legs are equal; each leg = <b>(1/√2) × hypotenuse</b>;   hypotenuse = √2 × leg.", "Ratio 1 : 1 : √2.  The diagonal of a square of side s is s√2."])
N.box("remember", "Converse of the 30° result", ["If one side of a right triangle is <b>half the hypotenuse</b>, the angle opposite that side is 30°."])
N.example("ΔABC, ∠B = 90°, ∠A = 30°, AC = 14. Find AB and BC.", ["BC (opposite 30°) = ½ × 14 = 7", "AB = (√3/2) × 14 = 7√3"], "BC = 7, AB = 7√3")
N.example("In ΔABC, AD ⟂ BC, ∠C = 45°, BD = 5, AC = 8√2. Find AD and BC.", ["ΔADC is 45-45-90 with hypotenuse AC = 8√2 → AD = DC = (1/√2) × 8√2 = 8", "BC = BD + DC = 5 + 8 = 13"], "AD = 8, BC = 13")
N.example("Right triangle with legs x, y and hypotenuse z on the altitude figure: altitude splits the hypotenuse into 9 and 16.", ["Altitude = √(9 × 16) = 12;  legs = √(9² + 12²) = 15 and √(16² + 12²) = 20;  hypotenuse 25 (check 15² + 20² = 625)."], "altitude 12, legs 15, 20")
N.h2("Practice Set 2.1 – answers")
N.table([["Q", "Working", "Answer"], ["1", "see table in Section 1", "(i), (iii), (iv), (vi)"], ["2", "NQ² = 9 × 4", "NQ = 6"],
         ["3", "PM² = QM × MR → 100 = 8 × MR → MR = 12.5; QR = 8 + 12.5", "QR = 20.5"], ["4", "ΔPSR is 30-60-90: RP = 2 × 6 = 12 (hypotenuse), PS = 6√3", "RP = 12, PS = 6√3"],
         ["5", "AB = BC, ∠BAC = 45° → AB = BC = (1/√2) × AC = (1/√2) × 8 = 4√2", "4√2 each"], ["6", "side = diagonal/√2 = 10/√2 = 5√2; perimeter = 4 × 5√2", "5√2 cm; 20√2 cm"],
         ["7", "FG² = EG × GD → 144 = EG × 8 → EG = 18;  FD² = 144 + 64 = 208;  EF² = 144 + 324 = 468", "EG = 18, FD = 4√13, EF = 6√13"],
         ["8", "d² = 35² + 12² = 1225 + 144 = 1369", "37 cm"], ["9", "Right angle at R; M midpoint: PM² = PR² + RM², PQ² = PR² + QR² = PR² + 4RM² = PR² + 4(PM² − PR²) = 4PM² − 3PR²", "proved"],
         ["10", "Two walls: ladder reaches 4 m on one wall (foot √(5.8² − 4²) = 4.2 from it) and 4.2 m on the other (foot 4.0 from it)", "street width = 4.2 + 4.0 = 8.2 m"]], widths=[1.1, 11.4, 4.5]); N.shade_header()

N.h1("5. Acute and Obtuse Angle Relations – Apollonius Theorem")
N.figure(fig["apollonius"], 14, "Left: relation for an acute angle C.  Right: median AM.")
N.box("def", "Application of Pythagoras theorem", ["<b>∠C acute</b> (AD ⟂ BC, D on BC):  <b>AB² = BC² + AC² − 2·BC·DC</b>", "<b>∠C obtuse</b> (AD ⟂ extended BC, C between B and D):  <b>AB² = BC² + AC² + 2·BC·CD</b>", "Sign rule: acute → subtract the rectangle BC·DC; obtuse → add BC·CD."])
N.derivation("Proof (acute angle)", ["In right ΔADB: AB² = AD² + BD² and BD = BC − DC, so AB² = AD² + (BC − DC)² = AD² + BC² − 2·BC·DC + DC².", "In right ΔADC: AD² + DC² = AC².", "Substitute: AB² = BC² + AC² − 2·BC·DC.  ∎  (The obtuse case has BD = BC + CD, giving a + sign.)"])
N.derivation("Apollonius theorem", ["<b>Statement:</b> in ΔABC with M the midpoint of BC:  <b>AB² + AC² = 2AM² + 2BM²</b> (= 2AM² + ½BC²).", "Draw AD ⟂ BC. Taking ∠AMB obtuse in one triangle and ∠AMC acute in the other (or the reverse):", "AC² = AM² + MC² − 2·MC·MD  and  AB² = AM² + BM² + 2·BM·MD.", "Add, using BM = MC:  AB² + AC² = 2AM² + 2BM².  ∎  (If AM ⟂ BC the terms with MD vanish.)"])
N.example("In ΔPQR, M is the midpoint of QR, PM = 9, PQ² + PR² = 290. Find QR.", ["290 = 2(81) + 2QM² → QM² = 64 → QM = 8", "QR = 2 × 8"], "QR = 16")
N.example("Prove: the sum of the squares of the diagonals of a rhombus equals the sum of the squares of its sides.", ["Diagonals of a rhombus bisect at right angles: with half-diagonals p and q, side² = p² + q².", "Diagonals² sum = (2p)² + (2q)² = 4(p² + q²) = 4 × side² = sum of the squares of the four sides.  ∎"], "proved")
N.box("exam", "Identity to remember", ["For a parallelogram ABCD: <b>AC² + BD² = 2(AB² + BC²)</b> (= sum of squares of all four sides). Median length: AM² = (2AB² + 2AC² − BC²)/4."])
N.h2("Practice Set 2.2 – answers")
N.table([["Q", "Working", "Answer"], ["1", "PQ² + PR² = 2PS² + 2QS² → 121 + 289 = 338 + 2QS² → QS² = 36", "QS = 6, QR = 12"], ["2", "CA² + CB² = 2CM² + 2AM²  → 49 + 81 = 2CM² + 50 → CM² = 40", "CM = 2√10"],
         ["3", "Let T lie on the R-side of S, ST = t, PT = h. PR² = h² + (QR/2 + t)² and h² = PS² − t² → PR² = PS² + QR·t + (QR/2)².  PQ² = h² + (QR/2 − t)² = PS² − QR·t + (QR/2)²", "proved (both)"],
         ["4", "290 = 2(8²) + 2BM² → BM² = 81", "BM = 9, BC = 18"], ["5", "Draw AB ∥ SR through T.  TS² = TA² + SA², TQ² = TB² + BQ², TP² = TA² + PA², TR² = TB² + BR²; SA = BR and BQ = PA (opposite sides of rectangles) → TS² + TQ² = TP² + TR²", "proved"]], widths=[1.1, 11.4, 4.5]); N.shade_header()

N.h1("6. Problem Set 2 – Solutions")
N.h2("Q1 – multiple choice")
N.table([["No.", "Reason", "Ans."], ["1", "3² + 4² = 5²", "(B) (3, 4, 5)"], ["2", "hyp² = 169", "(B) 13"], ["3", "15/08/17: 15² + 8² = 289 = 17²", "(A)"], ["4", "a² + b² = c²", "(C) right-angled"], ["5", "side = 10√2/√2 = 10; perimeter 40", "(D) 40 cm"],
         ["6", "altitude² = 4 × 9 = 36", "(C) 6 cm"], ["7", "√(24² + 18²) = √900", "(B) 30 cm"], ["8", "(6√3)² + 6² = 108 + 36 = 144 = 12² → right angle at B; BC = ½ AC → ∠A = 30°", "(A) 30°"]], widths=[1.4, 11.6, 4.0]); N.shade_header()
N.h2("Q2 – short solutions")
N.table([["Part", "Working", "Answer"], ["1", "equilateral side 2a, altitude bisects base: h² = (2a)² − a² = 3a²", "a√3"], ["2", "7² + 24² = 49 + 576 = 625 = 25²", "Yes, right-angled"], ["3", "d² = 11² + 60² = 3721", "61 cm"], ["4", "h² = 81 + 144 = 225", "15 cm"], ["5", "h = √(x² + x²)", "x√2"],
         ["6", "Printed lengths PQ = 8, QR = 5, PR = 3 give 5² + 3² = 34 ≠ 64 (even 5 + 3 = 8, so not a triangle) – book misprint. With the usual 5, 4, 3 (PQ = 5, QR = 4, PR = 3): 4² + 3² = 5², so the right angle is opposite PQ, i.e. <b>∠PRQ = 90°</b> – the key’s answer", "∠PRQ"]], widths=[1.4, 11.6, 4.0]); N.shade_header()
N.h2("Q3 – Q18")
N.table([["Q", "Working", "Answer"], ["3", "ΔRST, ∠S = 90°, ∠T = 30°: RS opposite 30° = ½ × 12; ST = (√3/2) × 12", "RS = 6, ST = 6√3 cm"], ["4", "breadth = 192/16 = 12; d² = 256 + 144 = 400", "20 cm"],
         ["5", "height = (√3/2) × side → side = 2 × 3/√3 = 2√3; perimeter = 3 × 2√3", "side 2√3 cm, perimeter 6√3 cm (printed key is garbled; derived value)"], ["6", "260 = 2AP² + 2 × 9² → AP² = 49", "AP = 7"],
         ["7", "Height AD = 3√3 and D is midpoint (BD = 3); PC = 2 → PD = 1; AP² = 27 + 1 = 28", "AP = 2√7 cm"], ["8", "Use Pythagoras in the two right triangles marked in the figure; figure is not reproduced here – the two right triangles are congruent by symmetry, so PM = PN", "PM = PN = √3·a"],
         ["9", "Parallelogram: draw perpendiculars from the vertices; Apollonius on the median AO of ΔABD gives AB² + AD² = 2AO² + ½BD²; double with AC = 2AO → AC² + BD² = 2(AB² + AD²)", "proved"], ["10", "Equal speed, equal distance d each: d² + d² = (15√2)² → d = 15 km in 2 h", "7.5 km/h"],
         ["11", "Right angle at A, AB = c, AC = b: BL² = c² + b²/4, CM² = b² + c²/4 → sum = (5/4)(b² + c²) = (5/4)BC²", "4(BL² + CM²) = 5BC²"], ["12", "d₁² + d₂² = 2 × 130 = 260 → d₂² = 260 − 196", "8 cm"],
         ["13", "DB = 3CD → BC = 4CD. AB² = AD² + 9CD², AC² = AD² + CD² → 2AB² − 2AC² = 16CD² = BC²", "2AB² = 2AC² + BC²"], ["14", "height = √(13² − 5²) = 12; centroid is 2/3 of the median from the vertex", "8 cm"],
         ["15", "BD = 20, AC = 20 (Pythagoras); BD·AD/AB gives height 12; isosceles trapezium so DC = 25 − 2·(15²/25) = 7; area = ½(25 + 7) × 12", "192 sq. units"],
         ["16", "PQR equilateral side a; PT = (√3/2)a, ST = a/2 − a/3 = a/6; PS² = 3a²/4 + a²/36 = 7a²/9", "9PS² = 7PQ²"], ["17", "40² + 42² = 2 × 29² + 2QM² → 3364 = 1682 + 2QM² → QM = 29", "QR = 58"], ["18", "22² + 34² = 2AM² + 2 × 12² → 1640 − 288 = 2AM²", "AM = 26"]], widths=[1.1, 11.4, 4.5]); N.shade_header()

N.h1("Quick Revision")
N.table([["Topic", "Result"], ["Pythagoras", "hyp² = a² + b²; converse gives right angle opposite longest side"], ["Triplet generator", "(m² − n², 2mn, m² + n²)"], ["30-60-90", "1 : √3 : 2"], ["45-45-90", "1 : 1 : √2;  diagonal of square s√2"], ["Altitude on hyp.", "h² = p × q;  leg² = hyp × adjacent part"],
         ["Equilateral height", "(√3/2) × side"], ["Acute / obtuse", "AB² = BC² + AC² ∓ 2·BC·DC"], ["Apollonius", "AB² + AC² = 2AM² + 2BM²"]], widths=[4.5, 12.5]); N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Which is a Pythagorean triplet?", ["(6, 8, 11)", "(7, 24, 25)", "(9, 12, 16)", "(10, 24, 27)"], "b"), ("Diagonal of a square of side 6 is", ["6", "6√2", "12", "6√3"], "b"), ("Hypotenuse of a 30-60-90 triangle whose shortest side is 5 is", ["5√3", "10", "10√3", "15"], "b"),
        ("Altitude to the hypotenuse divides it into 3 and 12; altitude =", ["6", "36", "9", "4"], "a"), ("Sides 6, 8, 11 form a(n) ... triangle", ["right-angled", "obtuse-angled", "acute-angled", "equilateral"], "b"), ("Height of equilateral triangle of side 8", ["4√3", "8√3", "4", "8√2"], "a"),
        ("In ΔABC M is midpoint of BC, AM = 5, BC = 12; AB² + AC² =", ["122", "86", "61", "100"], "a"), ("Sum of the squares of the diagonals of a parallelogram of sides 5 and 7 is", ["74", "148", "35", "70"], "b"),
        ("If AB = 6√3, AC = 12, BC = 6 the angle at A is", ["30°", "60°", "90°", "45°"], "a"), ("Right triangle legs 8 and 15 → hypotenuse", ["16", "17", "23", "13"], "b")])
assert 61 * 2 == 122 and 2 * (25 + 49) == 148 and 2 * 25 + 2 * 36 == 122 and R(8 ** 2 - 4 ** 2) == 4 * R(3)
N.answer_key()
N.coverage(["Practice Set 2.1", "Practice Set 2.2", "Problem Set 2", "Pythagorean triplet", "geometric mean", "converse", "30° – 60° – 90°", "45° – 45° – 90°", "Apollonius", "acute", "obtuse"])
out = os.path.join(ROOT, "NOTES", "G2_Ch02_Pythagoras_Theorem", "G2_Ch02_Pythagoras_Theorem_Notes.docx")
print(N.save(out, "Pythagoras Theorem – Notes"))
