"""Gurukul NOTES – Std 10 Mathematics Part 2 (Geometry), Ch 3 Circle."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from notes import Notes
from qbank import ROOT
import ng03_figs as F
import sympy as sp

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
R = sp.sqrt; Q = sp.Rational
S_ = sp.Symbol

# ---------------- verification ----------------
assert R(10 ** 2 - 8 ** 2) == 6 and R(10 ** 2 + 12 ** 2) == 2 * R(61)                      # recall activities I, II
assert R(36 + 36) == 6 * R(2) and R(100 - 25) == 5 * R(3) and sp.asin(Q(5, 10)) == sp.pi / 6   # PS 3.1 Q1, Q2
assert Q(48, 10) - Q(35, 10) == Q(13, 10) and Q(55, 10) + Q(42, 10) == Q(97, 10)             # PS 3.2 Q1, Q2
assert 4 + Q(28, 10) == Q(68, 10) and 4 - Q(28, 10) == Q(12, 10)                              # Q3
assert 180 - 35 - 35 == 110 and R(10 ** 2 - 2 ** 2) == 4 * R(6)                               # Q4(3), Q5
assert 200 - 70 + 0 == 130 and 360 - 200 == 160 and 160 - 70 == 90                            # PS 3.3 Q1
assert 360 // 3 == 120 and 2 * 120 == 240                                                     # Q2
assert (60 // 2, 360 - 60) == (30, 300)                                                       # PS 3.4 Q1
assert 180 - 110 == 70 and 2 * 110 == 220 and 220 - 110 == 110 and 110 // 2 == 55             # Q2
sol = sp.solve((5 * S_("x") - 13) + (4 * S_("x") + 4) - 180, S_("x"))[0]; assert sol == 21 and (5 * sol - 13, 4 * sol + 4) == (92, 88)   # Q3
assert Fr(125 - 37, 2) == 44 and 2 * 108 - 95 == 121                                          # Q7, Q8
assert Fr(12 ** 2, 8) == 18 and 18 - 8 == 10                                                  # PS 3.5 Q1
assert Fr(15 * 4, 8) == Fr(15, 2) and sorted(sp.solve(S_("d") ** 2 - 18 * S_("d") + 72)) == [6, 12]   # Q2
assert Fr(12 ** 2, 8) == 18 and 18 - 8 == 10 and Fr(10, 2) == 5                               # Q3 : AD, DC, DE
assert Fr(6 * 16, 8) == 12 and 12 - 8 == 4                                                    # Q4
# Problem set 3
assert Q(55, 10) + Q(33, 10) == Q(88, 10) and Q(55, 10) - Q(33, 10) == Q(22, 10)              # Q1(1)
assert R(Q(125, 10) ** 2 - 12 ** 2) == Q(7, 2)                                                # Q1(4) : radius 3.5, diameter 7
assert 360 - 2 * 65 == 230 and Fr(56, 10) * 10 / 8 == 7                                       # Q1(6),(7)
assert sp.solve([2 * S_("a") - 3 * S_("c"), S_("a") + S_("c") - 180], [S_("a"), S_("c")]) == {S_("a"): 108, S_("c"): 72}   # Q1(8)
assert R(144 - 108) == 6 and sp.asin(Q(6, 12)) == sp.pi / 6                                   # Q3
assert Q(45, 10) + Q(55, 10) == 10                                                            # Q5
assert Q(9) - Q(25, 10) == Q(65, 10) and R(Q(65, 10) ** 2 - Q(25, 10) ** 2) == 6 and 9 - 6 == 3   # Q6
assert sp.solve(6 ** 2 + (S_("r", positive=True) / 2) ** 2 - S_("r", positive=True) ** 2, S_("r", positive=True)) == [4 * R(3)]   # Q9
assert R(15 ** 2 - 9 ** 2) == 12                                                              # Q2(3)
assert 180 - (42 + 58) == 80 and 180 - 80 == 100                                              # Q13(5)
assert 360 - 70 - 80 - 80 == 130 and 130 + 80 == 210                                          # Q14
assert Fr(68 + 44, 2) == 56 and Fr(48, 10) * 8 / Fr(64, 10) == 6                              # Q15
assert sorted(sp.solve(S_("w") * (25 - S_("w")) - 8 * 18)) == [9, 16] and 26 - 8 == 18        # Q15(3)
assert Fr(54 - 23, 2) == Fr(31, 2) and Fr(42, 10) * Fr(96, 10) / 12 == Fr(336, 100) and Fr(36, 10) * 9 / Fr(54, 10) == 6   # Q16
assert Fr(140 - 2 * 36) == 68 and Fr(72, 10) ** 2 / Fr(32, 10) == Fr(162, 10) and Fr(162, 10) - Fr(32, 10) == 13          # Q18
assert Fr(25, 2) - 9 == Fr(7, 2) and Fr(25, 2) ** 2 + (5 ** 2 - Fr(7, 2) ** 2) == 169                                   # Q21
# arcs/inscribed angle - numeric check
import numpy as np
def ang(P, Q_, R_): u, v = np.subtract(P, Q_), np.subtract(R_, Q_); return np.degrees(np.arccos(u @ v / np.hypot(*u) / np.hypot(*v)))
th = lambda d: (np.cos(np.radians(d)), np.sin(np.radians(d)))
assert abs(ang(th(210), (0, 0), th(330)) - 120) < 1e-9 and abs(ang(th(210), th(90), th(330)) - 60) < 1e-9
# chords intersecting inside: 1/2(arc AC + arc DB)
A_, B_, C_, D_ = th(150), th(350), th(55), th(250)
from ng01_figs import line_int
E_ = line_int(A_, np.subtract(B_, A_), C_, np.subtract(D_, C_)); assert abs(ang(A_, E_, C_) - (95 + 100) / 2) < 1e-6      # arc AC = 95, arc DB = 100
Ee = (4.3, 0.0)                                                                                           # outside angle
def sec_(E, deg):
    u = np.array(th(deg)); f = np.array(E); b = f @ u; d = np.sqrt(b * b - (f @ f - 1)); return tuple(E + (-b - d) * u), tuple(E + (-b + d) * u)
a1, b1 = sec_(np.array(Ee), 180 - 6); c1, d1 = sec_(np.array(Ee), 180 + 6)
arc = lambda P, Q__: abs((np.degrees(np.arctan2(P[1], P[0])) - np.degrees(np.arctan2(Q__[1], Q__[0])) + 180) % 360 - 180)
assert abs(ang(b1, Ee, d1) - (arc(b1, d1) - arc(a1, c1)) / 2) < 1e-6
EA, EB_ = np.hypot(*np.subtract(a1, Ee)), np.hypot(*np.subtract(b1, Ee)); EC, ED = np.hypot(*np.subtract(c1, Ee)), np.hypot(*np.subtract(d1, Ee)); assert abs(EA * EB_ - EC * ED) < 1e-9 and abs(EA * EB_ - (np.hypot(*Ee) ** 2 - 1)) < 1e-9

N = Notes("MATHEMATICS – II (GEOMETRY)", "Ch3", class_label="10")
N.title("Chapter 3 : Circle", "Complete notes for SSC Board  •  tangents, touching circles, arcs, inscribed angle, cyclic quadrilateral, tangent–secant angle, theorems on chord and secant segments")
N.box("key", "Chapter at a glance", ["<b>Tangent ⟂ radius</b> at the point of contact; two tangent segments from an outside point are equal", "<b>Touching circles:</b> contact point lies on the line of centres; d = r₁ + r₂ (external), d = r₁ − r₂ (internal)",
      "<b>Arc measure</b> = central angle;  <b>inscribed angle = ½ intercepted arc</b>;  angle in a semicircle = 90°", "<b>Cyclic quadrilateral:</b> opposite angles add to 180° (and the converse)", "<b>Angle between two chords/secants:</b> ½(sum) inside, ½(difference) outside",
      "<b>Lengths:</b> AE × EB = CE × ED;  tangent–secant: ET² = EA × EB"])

N.h1("1. Recall – Chords and Points")
N.bullets(["Perpendicular drawn from the centre to a chord <b>bisects</b> the chord; the line from the centre to the midpoint of a chord is perpendicular to it.", "Equal chords are equidistant from the centre, and chords equidistant from the centre are equal.", "Congruent circles = equal radii; concentric circles = same centre."])
N.example("Activity I – chord DE = 16 in a circle of diameter 20; CF ⟂ DE. Find CF.", ["Radius 10; CF bisects DE → DF = 8.", "CF² = 10² − 8² = 36"], "CF = 6")
N.example("Activity II – chord QR = 24, P its midpoint, OP = 10. Find the radius.", ["OP ⟂ QR (centre to midpoint), QP = 12", "r² = 10² + 12² = 244"], "r = 2√61")
N.box("key", "How many circles?", ["Through <b>one</b> point – infinitely many.  Through <b>two</b> points A, B – infinitely many; their centres lie on the <b>perpendicular bisector</b> of AB.", "Through <b>three non-collinear</b> points – exactly <b>one</b> circle (circumcircle).  Through three <b>collinear</b> points – <b>none</b>."])

N.h1("2. Secant and Tangent")
N.para("A line meeting a circle in <b>two</b> points is a <b>secant</b>; in <b>exactly one</b> point it is a <b>tangent</b>, and that point is the <b>point of contact</b>; a line with no common point is outside the circle.")
N.figure(fig["tangent"], 13.5, "Left: tangent is perpendicular to the radius.  Right: two tangents from an external point")
N.box("def", "Tangent theorem", ["A tangent at any point of a circle is <b>perpendicular to the radius</b> through the point of contact."])
N.derivation("Proof (indirect)", ["Given: line l touches the circle (centre O) at A.  To prove: l ⟂ OA.", "Suppose l is not ⟂ OA. Draw OB ⟂ l (B ≠ A) and take C on l with A-B-C, BC = BA.", "ΔOBA ≅ ΔOBC (SAS) → OC = OA = radius, so C is also on the circle.",
              "Then l meets the circle in two points A and C – contradicting that l is a tangent. So l ⟂ OA.  ∎"])
N.box("def", "Converse of the tangent theorem", ["A line <b>perpendicular to a radius at its end on the circle</b> is a tangent to the circle."])
N.derivation("Proof", ["Let l ⟂ radius MN at N. Take any other point P on l; MP is the hypotenuse of right ΔMNP, so MP > MN = radius.", "Hence P lies outside the circle – N is the only common point, so l is a tangent.  ∎"])
N.box("def", "Tangent segment theorem", ["Tangent segments drawn from an <b>external point</b> to a circle are <b>congruent</b>:  DP = DQ."])
N.derivation("Proof", ["Draw radii AP, AQ.  In ΔPAD and ΔQAD: PA = QA (radii), AD = AD (common), ∠APD = ∠AQD = 90° (tangent theorem).", "ΔPAD ≅ ΔQAD (hypotenuse–side) → DP = DQ.  ∎  Also AD bisects ∠PDQ and ∠PAQ (proved in Practice Set 3.1 Q3)."])
N.box("remember", "Facts to remember", ["From a point <b>inside</b> a circle no tangent can be drawn; <b>on</b> the circle exactly one; <b>outside</b> exactly two.", "Distance between two parallel tangents = diameter.", "Tangent length t = √(d² − r²) where d = distance of the external point from the centre."])
N.example("Circle with centre D touches the sides of ∠ACB at A and B; ∠ACB = 52°. Find ∠ADB.", ["DA ⟂ CA, DB ⟂ CB (tangent theorem); in quadrilateral ACBD: 52° + 90° + 90° + ∠ADB = 360°"], "∠ADB = 128°")
N.example("Parallel tangents a and b touch the circle (centre O) at P and Q. Prove PQ is a diameter.", ["Draw line c through O parallel to a (hence to b). OP ⟂ a gives ∠SOP = 90° and OQ ⟂ b gives ∠SOQ = 90°.", "∠SOP + ∠SOQ = 180°, so rays OP, OQ are opposite → P, O, Q collinear → PQ is a diameter.  ∎"], "proved")
N.h2("Practice Set 3.1 – answers")
N.table([["Q", "Working", "Answer"], ["1", "(1) tangent ⟂ radius; (2) distance of C from line AB = CA = radius; (3) BC² = 6² + 6²; (4) ΔCAB right-isosceles", "(1) 90°  (2) 6 cm  (3) 6√2 cm  (4) 45°"],
         ["2", "RM = √(10² − 5²); sin ∠MRO = 5/10 → ∠MRO = 30°; ∠MRN = 2 × 30°", "(1) 5√3 cm  (2) 30°  (3) 60°"], ["3", "ΔOMR ≅ ΔONR (OM = ON, OR common, right angles) → ∠MRO = ∠NRO and ∠MOR = ∠NOR", "proved"], ["4", "parallel tangents are at the two ends of a diameter: 2 × 4.5", "9 cm"]], widths=[1.1, 11.4, 4.5]); N.shade_header()

N.h1("3. Touching Circles")
N.figure(fig["touching"], 13.5, "Externally and internally touching circles with the common tangent")
N.para("Two coplanar circles that meet a line in the <b>same single point</b> are <b>touching circles</b>; the line is their <b>common tangent</b> and the common point is the <b>point of contact</b>. They touch <b>externally</b> (centres on opposite sides of the tangent) or <b>internally</b> (same side).")
N.box("def", "Theorem of touching circles", ["If two circles touch each other, their <b>point of contact lies on the line joining their centres</b>."])
N.derivation("Proof", ["Let l be the common tangent at C. Then AC ⟂ l and BC ⟂ l (tangent theorem).", "Only one perpendicular to l can be drawn through C, so C, A, B are collinear.  ∎"])
N.box("key", "Distance between centres", ["Touching <b>externally</b>: d(A, B) = r₁ + r₂.     Touching <b>internally</b>: d(A, B) = r₁ − r₂ (bigger minus smaller).", "Length of the <b>direct common tangent</b> of two circles touching externally = 2√(r₁r₂) (Practice Set 3.2 Q5)."])
N.box("remember", "Number of common tangents", ["Two separate circles – 4;  touching externally – <b>3</b>;  intersecting in two points – 2;  touching internally – 1;  one inside the other – 0."])
N.h2("Practice Set 3.2 – answers")
N.table([["Q", "Working", "Answer"], ["1", "internal: 4.8 − 3.5", "1.3 cm"], ["2", "external: 5.5 + 4.2", "9.7 cm"], ["3", "radii 4 and 2.8: external d = 6.8 cm, internal d = 1.2 cm – draw two such pairs", "figures"],
         ["4", "P, R, Q collinear. ∠PAR = ∠PRA (PA = PR) and ∠QRB = ∠QBR (QR = QB); ∠PRA = ∠QRB (vertically opposite) → ∠PAR = ∠QBR → AP ∥ BQ (alternate angles on the secant AB); then ΔAPR ~ ΔRQB (AA); with ∠PAR = 35°: ∠RBQ = 35°, ∠QRB = 35°", "(3) ∠RQB = 180° − 70° = 110°"],
         ["5", "AB = 4 + 6 = 10; draw AF ⟂ BD from A: CD = AF, BF = 6 − 4 = 2; AF² = 10² − 2²", "CD = √96 = 4√6 cm"]], widths=[1.1, 11.4, 4.5]); N.shade_header()

N.h1("4. Arcs of a Circle")
N.para("A secant divides a circle into two <b>arcs</b>. If the centre lies on one side, that arc is the <b>major arc</b> and the other is the <b>minor arc</b> (a minor arc is named by its end points only, e.g. arc AB). A <b>central angle</b> has its vertex at the centre.")
N.box("def", "Measure of an arc", ["<b>Minor arc</b> = measure of its central angle θ;   <b>major arc</b> = 360° − θ;   <b>semicircle</b> = 180°;   <b>full circle</b> = 360°."])
N.box("key", "Congruent arcs and arc addition", ["Two arcs are congruent only if their <b>measures are equal and their radii are equal</b> (equal measure alone is not enough).", "If arcs ABC and CDE have <b>only the point C in common</b>:  m(arc ABC) + m(arc CDE) = m(arc ACE).  This fails when the arcs overlap."])
N.box("def", "Chord–arc theorems", ["Chords corresponding to <b>congruent arcs</b> of a circle (or congruent circles) are <b>congruent</b>.   Conversely, arcs corresponding to <b>congruent chords</b> are congruent.", "Proofs: join the centre to the end points; the triangles are congruent by SAS (arcs equal → central angles equal) or SSS (chords equal)."])
N.example("A, B, C on a circle, m(arc BC) = 110°, m(arc AB) = 125°. Find the other arcs.", ["arc ABC = 125° + 110° = 235°", "arc AC = 360° − 235° = 125°;  arc ACB = 360° − 125° = 235°;  arc BAC = 360° − 110° = 250°"], "arc ABC = 235°, arc AC = 125°, arc ACB = 235°, arc BAC = 250°")
N.example("Rectangle PQRS inscribed in a circle. Prove arc PQ ≅ arc SR and arc SPQ ≅ arc PQR.", ["PQ = SR (opposite sides) → arc PQ ≅ arc SR;  PS = QR → arc SP ≅ arc QR.", "m(arc SP) + m(arc PQ) = m(arc PQ) + m(arc QR) → m(arc SPQ) = m(arc PQR)."], "proved")
N.h2("Practice Set 3.3 – answers")
N.table([["Q", "Working", "Answer"], ["1", "m(arc EF) = ∠ECF = 70°; arc DEF = 360° − 200° = 160°; arc DE = 160° − 70°", "arc DE = 90°, arc DEF = 160°"],
         ["2", "ΔQRS equilateral → its sides (chords) are equal → arcs RS, QS, QR congruent; each = 360°/3 = 120°; arc QRS = 120° + 120°", "proved; 240°"],
         ["3", "chord AB ≅ chord CD → arc AB ≅ arc CD; arc AB = arc AD + arc DB and arc CD = arc CA + arc AD (arcs overlap only at A, D) → subtract the common arc AD", "arc AC ≅ arc BD"]], widths=[1.1, 11.4, 4.5]); N.shade_header()

N.h1("5. Inscribed Angle")
N.figure(fig["inscribed"], 14, "Inscribed angle theorem and its corollaries")
N.para("An <b>inscribed angle</b> has its vertex on the circle and both arms meeting it again. The arc lying in the interior of the angle is the <b>intercepted arc</b> (each arm must contain an end point of the arc).")
N.box("def", "Inscribed angle theorem", ["The measure of an inscribed angle is <b>half the measure of the arc it intercepts</b>:  ∠BAC = ½ m(arc BC).", "Equivalently, an arc subtends at the centre an angle <b>twice</b> the angle it subtends at any point of the remaining circle."])
N.derivation("Proof (centre on an arm, inside, outside)", ["<b>Case 1 – ray AO meets the circle at E (centre on arm AE):</b> OA = OC → ∠OAC = ∠OCA = x. Exterior angle ∠EOC = x + x = 2x, so m(arc EC) = 2x and ∠EAC = x = ½ m(arc EC).",
              "<b>Case 2 – centre inside the angle:</b> draw AO to meet the circle at E; ∠EAB = ½ m(arc BE) and ∠EAC = ½ m(arc EC). Add: ∠BAC = ½ [m(arc BE) + m(arc EC)] = ½ m(arc BEC).", "<b>Case 3 – centre outside:</b> ∠BAC = ∠BAE − ∠CAE = ½ m(arc BCE) − ½ m(arc CE) = ½ m(arc BC).  ∎"])
N.box("key", "Corollaries", ["<b>1.</b> Angles inscribed in the <b>same arc</b> (standing on the same arc) are congruent – each is half the same arc.", "<b>2.</b> The angle inscribed in a <b>semicircle</b> is a <b>right angle</b> (arc = 180°).", "<b>3.</b> The angle in the <b>minor segment</b> = 180° − angle in the major segment."])
N.example("Chord LM ≅ chord LN, ∠L = 35°. Find m(arc MN) and m(arc LN).", ["m(arc MN) = 2 × 35° = 70°.   m(arc MLN) = 360° − 70° = 290°.", "Equal chords → arc LM ≅ arc LN, and they add to 290°: each = 145°.", "(Check: ∠M = (180° − 35°)/2 = 72.5°, arc LN = 2 × 72.5° = 145°.)"], "arc MN = 70°, arc LN = 145°")

N.h1("6. Cyclic Quadrilateral")
N.figure(fig["cyclic"], 8.0, "Cyclic quadrilateral ABCD with exterior angle DCE")
N.box("def", "Definition and theorem", ["If all four vertices lie on a circle, the quadrilateral is <b>cyclic</b>.", "<b>Theorem:</b> opposite angles of a cyclic quadrilateral are <b>supplementary</b>:  ∠A + ∠C = 180°, ∠B + ∠D = 180°."])
N.derivation("Proof", ["Arc ABC is intercepted by inscribed ∠ADC → ∠ADC = ½ m(arc ABC).  ∠ABC intercepts arc ADC → ∠ABC = ½ m(arc ADC).", "∠ADC + ∠ABC = ½ [m(arc ABC) + m(arc ADC)] = ½ × 360° = 180°.  Similarly ∠A + ∠C = 180°.  ∎"])
N.box("key", "Corollary and converses", ["<b>Exterior angle</b> of a cyclic quadrilateral = the <b>interior opposite angle</b> (∠DCE = ∠A, because ∠DCE + ∠C = 180° = ∠A + ∠C).", "<b>Converse:</b> if a pair of opposite angles of a quadrilateral is supplementary, it is cyclic (proof by the indirect method).",
      "<b>Another test:</b> if two points B, C on the <b>same side</b> of line AD subtend equal angles at A and D (∠ABD = ∠ACD), then A, B, C, D are concyclic.", "Every triangle has a circumcircle, but a quadrilateral has one only when opposite angles are supplementary (a parallelogram is cyclic only if it is a rectangle)."])
N.box("exam", "Boards love this", ["Typical: cyclic quadrilateral with algebraic angles (5x − 13)° and (4x + 4)°; ‘prove ABCD is cyclic’ using equal angles / supplementary angles; ‘prove four points concyclic’ using two right angles on the same segment (circle on a hypotenuse as diameter)."])
N.h2("Practice Set 3.4 – answers")
N.table([["Q", "Working", "Answer"], ["1", "AB = OA = OB → ΔOAB equilateral; ∠ACB = ½ ∠AOB; major arc = 360° − 60°", "(1) 60°  (2) 30°  (3) 60°  (4) 300°"],
         ["2", "∠PQR = 180° − 110° = 70°;  m(arc PQR) = 2 × 110° = 220°; PQ = RQ → arc PQ = arc QR = 110°;  ∠PRQ = ½ m(arc PQ) = ½ × 110°", "(1) 70°  (2) 220°  (3) 110°  (4) 55°"], ["3", "(5x − 13) + (4x + 4) = 180 → 9x = 189 → x = 21", "∠R = 92°, ∠N = 88°"],
         ["4", "Let RT meet the circle at U. ∠RUS = 90° (semicircle) is an exterior angle of ΔUTS → ∠RTS = 90° − ∠UST < 90°", "∠RTS acute"], ["5", "rectangle: opposite angles 90° + 90° = 180° → cyclic", "proved"],
         ["6", "(1) ∠WZP = ∠WTP = 90° → opposite angles add to 180° → WZPT cyclic. (2) ∠XZY = ∠XTY = 90°: Z, T on the same side of XY subtend equal angles → X, Z, T, Y concyclic", "proved"],
         ["7", "M outside: ∠NMS = ½ [arc NS − arc EF] = ½ (125° − 37°)", "44°"], ["8", "∠ABE = ½ [arc AE + arc DC] → 108° × 2 = 95° + arc DC", "m(arc DC) = 121°"]], widths=[1.1, 11.4, 4.5]); N.shade_header()

N.h1("7. Angle between Chords, Secants and Tangent")
N.figure(fig["angles"], 14.5, "Angles formed by two chords (inside), two secants (outside) and a tangent with a chord")
N.box("key", "Three angle results", ["<b>Chords meet inside:</b> angle = ½ (sum of the arcs intercepted by the angle and by its vertically opposite angle).  ∠AEC = ½ [m(arc AC) + m(arc DB)].", "<b>Lines meet outside:</b> angle = ½ (difference of the intercepted arcs, bigger − smaller).  ∠BED = ½ [m(arc BD) − m(arc AC)].",
      "<b>Tangent and chord:</b> angle = ½ intercepted arc, and equals the inscribed angle in the opposite arc."])
N.derivation("Proof – chords meet inside", ["Join AD. ∠AEC is an exterior angle of ΔAED: ∠AEC = ∠EAD + ∠EDA (exterior angle theorem).", "∠EAD = ∠BAD = ½ m(arc DB) and ∠EDA = ∠CDA = ½ m(arc AC) (inscribed angles), so ∠AEC = ½ [m(arc AC) + m(arc DB)].  ∎  (Solved Ex. 2: ∠STQ = 58°, ∠PSR = 24° → arc SQ = 68°, arc PR = 48°, ½ (116°) = 58° ✓.)"])
N.derivation("Proof – lines meet outside", ["Chords AB and CD meet at E outside; join AD. ∠ADC is an exterior angle of ΔAED: ∠ADC = ∠AEC + ∠DAE.", "So ∠AEC = ∠ADC − ∠DAE = ½ m(arc AC) − ½ m(arc BD) = ½ [m(arc AC) − m(arc BD)].  ∎"])
N.box("def", "Theorem – tangent and chord (angle in alternate segment)", ["If the vertex of an angle lies on the circle, one arm is a tangent and the other a chord, the angle is <b>half the intercepted arc</b>:  ∠ABC = ½ m(arc ADB) = ∠ATB.", "<b>Converse:</b> if the angle between a chord and a line through its end equals half the arc, the line is a tangent (used to construct a tangent)."])
N.derivation("Proof of the theorem", ["<b>Case 1 – centre M on the chord BA:</b> ∠ABC = 90° (tangent) and arc ADB is a semicircle (180°) → ∠ABC = ½ m(arc ADB).", "<b>Case 2 – centre outside the angle:</b> MA = MB → ∠MBA = ∠MAB = x; ∠MBC = 90° = x + y, so 2x + 2y = 180°. In ΔAMB: 2x + ∠AMB = 180° → ∠AMB = 2y → y = ½ m(arc ADB).",
              "<b>Case 3 – obtuse angle:</b> use the linear pair with the opposite ray BE: ∠ABE = ½ m(arc AFB) (Case 2) → ∠ABC = 180° − ∠ABE = ½ m(arc ADB).  ∎"])

N.h1("8. Theorems on Chord and Secant Lengths")
N.figure(fig["products"], 14.5, "Products of segments: chords inside, secants outside, tangent–secant")
N.box("def", "Three theorems", ["<b>Chords intersecting inside:</b> AE × EB = CE × ED.", "<b>Secants meeting outside:</b> EA × EB = EC × ED (E outside).", "<b>Tangent–secant:</b> if ET is a tangent and a secant from E meets the circle at A, B then <b>ET² = EA × EB</b>."])
N.derivation("Proof (chords inside)", ["Join AC and DB. In ΔCAE and ΔBDE: ∠AEC = ∠DEB (vertically opposite), ∠CAE = ∠BDE (inscribed in the same arc CB).", "ΔCAE ~ ΔBDE (AA) → AE/DE = CE/BE → AE × EB = CE × ED.  ∎"])
N.derivation("Proof (secants outside)", ["Join AD and BC. In ΔADE and ΔCBE: ∠AED = ∠CEB (common), ∠DAE = ∠BCE (exterior angle of cyclic ABCD = opposite interior angle).", "ΔADE ~ ΔCBE → AE/CE = DE/BE → AE × EB = CE × ED.  ∎"])
N.derivation("Proof (tangent–secant)", ["Join TA and TB. In ΔEAT and ΔETB: ∠AET = ∠TEB (common), ∠ETA = ∠EBT (tangent–chord angle = inscribed angle).", "ΔEAT ~ ΔETB (AA) → ET/EB = EA/ET → <b>ET² = EA × EB</b>.  ∎"])
N.example("PS is a tangent segment, PR a secant, PQ = 3.6, QR = 6.4. Find PS.", ["PS² = PQ × PR = 3.6 × (3.6 + 6.4) = 36"], "PS = 6")
N.example("Chords MN and RS meet at P; PR = 6, PS = 4, MN = 11. Find PN.", ["PN × PM = PR × PS; let PN = x, PM = 11 − x:  x(11 − x) = 24", "x² − 11x + 24 = 0 → (x − 3)(x − 8) = 0"], "PN = 3 or 8")
N.example("Two circles meet at X and Y; from M on line XY tangents MP, MQ touch the circles. Prove PM = QM.", ["MX is a common secant: PM² = MY × MX (tangent–secant) and QM² = MY × MX. So PM² = QM² → PM = QM.  ∎"], "proved")
N.example("PQ is a diameter, R on the circle, RS ⟂ PQ. Prove SR² = PS × SQ.", ["Extend RS to meet the circle at T; the diameter ⟂ chord RT bisects it → RS = TS.", "Chords RT and PQ meet at S: RS × ST = PS × SQ → SR² = PS × SQ.  (Also: ΔPRQ is right-angled at R and SR is the altitude to the hypotenuse.)  ∎"], "proved")
N.h2("Practice Set 3.5 – answers")
N.table([["Q", "Working", "Answer"], ["1", "PQ² = PR × PS → 144 = 8 × PS → PS = 18; RS = 18 − 8", "PS = 18, RS = 10"], ["2", "(1) MD × DN = RD × DS → 8 × DN = 60 → DN = 7.5.  (2) (18 − DS) × DS = 9 × 8 = 72 → DS² − 18DS + 72 = 0", "(1) 7.5  (2) DS = 12 or 6"],
         ["3", "AB² = AC × AD → 144 = 8 × AD → AD = 18; DC = 18 − 8 = 10; OE ⟂ chord CD bisects it → DE = 5", "AD = 18, DC = 10, DE = 5"], ["4", "PQ × PR = PS × PT: 6 × 16 = 8 × PT → PT = 12; TS = 12 − 8", "TS = 4"],
         ["5", "EF is a diameter, so ∠EGF = 90°; ΔEGF ~ ΔEFD (common ∠E, right angles at G and F) → EG/EF = EF/ED → DE × GE = EF² = (2r)²", "DE × GE = 4r²"]], widths=[1.1, 11.4, 4.5]); N.shade_header()

N.h1("9. Problem Set 3 – Solutions")
N.h2("Q1 – multiple choice")
N.table([["No.", "Reason", "Ans."], ["1", "external 5.5 + 3.3 = 8.8; internal 5.5 − 3.3 = 2.2", "(D)"], ["2", "each circle passes through the other’s centre → radius = distance between centres", "(B) 12 cm"], ["3", "equal tangents force AB + CD = AD + BC; for a parallelogram this gives equal adjacent sides", "(B) rhombus"],
         ["4", "r = √(12.5² − 12²) = 3.5; diameter 7", "(C) 7 cm"], ["5", "touching externally – 3 common tangents (the key prints B; Three is correct)", "(C) three"], ["6", "∠ACB = 65° intercepts the arc not containing C = 130°, so arc ACB = 360° − 130°", "(D) 230°"],
         ["7", "5.6 × 10 = 8 × ED", "(A) 7"], ["8", "2A = 3C, A + C = 180° → C = 72°", "(B) 72"], ["9", "arc AB = arc BC = 120° so the third arc is also 120°: equal chords", "(A) equilateral"], ["10", "Y inside the circle on diameter XZ: angle XYZ is obtuse → (i), (ii), (iii) true; (iv) false", "(C) three"]], widths=[1.4, 11.6, 4.0]); N.shade_header()
N.h2("Q2 – Q12")
N.table([["Q", "Working", "Answer"], ["2", "(1) d(O,P) = radius = 9 cm.  (2) d(O,Q) = 8 < 9 → Q is inside.  (3) For R on l with d(O,R) = 15 (the printed ‘15’ is meant as OR): PR = √(15² − 9²) = 12, one on each side of P", "9 cm; interior; 2 locations, 12 cm each"],
         ["3", "radius ML = √(12² − (6√3)²) = √36 = 6; sin K = 6/12", "radius 6 cm; ∠K = 30°, ∠M = 60°"], ["4", "AB = AC = r, OB = OC = r, ∠B = ∠C = 90°: a rhombus with a right angle", "ABOC is a square"],
         ["5", "AH = AE = 4.5, BF = BE = 5.5 → AB = 10; a parallelogram circumscribing a circle is a rhombus, so AD = AB", "10"], ["6", "(1) MT = radius 9; (2) MN = 9 − 2.5 = 6.5; (3) NS ⟂ MR (tangent) → 90°; MS = √(6.5² − 2.5²) = 6, SR = 9 − 6 = 3", "9 cm; 6.5 cm; 90°; MS : SR = 2 : 1"],
         ["7", "X, Z, Y collinear. ∠XZA = ∠BZY = a (vertically opposite); XA = XZ → ∠XAZ = ∠XZA = a; YB = YZ → ∠YBZ = ∠YZB = a; so ∠XAZ = ∠YBZ → XA ∥ YB (alternate angles)", "proved"],
         ["8", "X, Y, Z collinear (touching circles). XA = XZ → ∠XAZ = ∠XZA; YB = YZ → ∠YBZ = ∠YZB; ∠XZA and ∠YZB are the same angle (same ray ZB) → ∠XAZ = ∠YBZ → AX ∥ BY (corresponding angles)", "proved"],
         ["9", "RS ∥ l and l ⟂ OP → RS ⟂ OP at Q, so RQ = 6; OQ = r/2: r² = 36 + r²/4 → r² = 48", "r = 4√3 cm"], ["10", "AP ∥ CT ∥ BQ (all ⟂ PQ). C is the midpoint of AB, so (intercept theorem) T is the midpoint of PQ and CT ⟂ PQ → CT is the perpendicular bisector of PQ", "CP = CQ"],
         ["11", "Centres A, B, C form an equilateral triangle of side 3 + 3 = 6 cm; draw circles of radius 3 cm on them", "figure"], ["12", "Three collinear points lie on a line, but a line meets a circle in at most two points; so no three points of a circle are collinear", "proved"]], widths=[1.1, 11.4, 4.5]); N.shade_header()
N.h2("Q13 – Q25")
N.table([["Q", "Working", "Answer"], ["13", "ATSQ is cyclic. (1) opposite angles; (2) tangent–chord and inscribed: ∠AQP = ∠ASQ = ∠ATQ; (3) ∠QTS = ∠SQR = ∠SAQ; (4) ∠TQS = ∠TAS = 65°, m(arc TS) = 130°; (5) ∠AQS = 180° − (42° + 58°) = 80°, so ∠ATS = 180° − 80°", "(1) 180°  (4) 65°, 130°  (5) 100°"],
         ["14", "(1) arc PR = ∠POR = 70°; chord PQ ≅ RS → arc PQ = 80°; (2) arc QS = 360° − 70° − 80° − 80°; (3) arc QSR = arc QS + arc SR", "(1) 70°  (2) 130°  (3) 210°"],
         ["15", "(1) ∠ZTX = ½ (44° + 68°); (2) WT × TX = YT × TZ → 4.8 × 8 = 6.4 × TZ; (3) TZ = 26 − 8 = 18, WT × (25 − WT) = 144 → WT² − 25 WT + 144 = 0", "(1) 56°  (2) 6  (3) 16 or 9"],
         ["16", "(1) ∠CAE = ½ (54° − 23°); (2) AC = 9.6, AB × AC = AD × AE → 4.2 × 9.6 = 12 AD; (3) AB × AC = AD × AE → 3.6 × 9 = 5.4 × AE", "(1) 15.5°  (2) 3.36  (3) 6"],
         ["17", "EF ∥ GH: ∠EFG = ∠FGH (alternate). ∠EFG = ½ m(arc EG), ∠FGH = ½ m(arc FH) → arc EG = arc FH → chord EG ≅ chord FH", "proved"],
         ["18", "(1) ∠POR = ½ [arc PR − arc PQ] → 36° = ½ (140° − x); (2) OP² = OQ × OR → 51.84 = 3.2 × OR, QR = OR − OQ; (3) OQ = 51.84/16.2 = 3.2, QR = 16.2 − 3.2", "(1) 68°  (2) OR = 16.2, QR = 13  (3) 13"],
         ["19", "D, E on the inner circle with centre C and ED a diameter of it → ∠EAD = 90° (D is the centre of the outer circle). DA ⟂ chord EB: the perpendicular from the centre bisects the chord", "EA = AB"],
         ["20", "∠ACB = 90° (semicircle); ∠DCB = 45°; arc DB = 90°; ∠DOB = 90°; OA = OB → OD is the perpendicular bisector of AB", "AD = BD"],
         ["21", "P midpoint of MN: MP = 12.5, LP = 12.5 − 9 = 3.5; OP² = 5² − 3.5² = 12.75; r² = 12.5² + 12.75 = 169", "r = 13"],
         ["22", "Tangent–chord: ∠QPR = ∠PSR (circle 1) and ∠PQR = ∠QSR (circle 2). In ΔPRQ: ∠PRQ = 180° − (∠PSR + ∠QSR) = 180° − ∠PSQ", "∠PRQ + ∠PSQ = 180°"],
         ["23", "RPNM cyclic: ∠RPN + ∠RMN = 180°; MNQS cyclic: ∠SMN + ∠SQN = 180°; ∠RMN + ∠SMN = 180° (linear pair) → ∠SQN = ∠RMN → ∠RPQ + ∠PQS = 180°", "SQ ∥ RP (co-interior angles)"],
         ["24", "Tangent–chord: ∠CBD = ∠BAE and ∠CDB = ∠EAD → ∠CBD + ∠CDB = ∠BAD. In ΔBCD: ∠C = 180° − ∠BAD", "∠A + ∠C = 180° → ABCD cyclic"],
         ["25", "BCEF cyclic (∠BEC = ∠BFC = 90°) → ∠FEB = ∠FCB; ABDE cyclic (∠ADB = ∠AEB = 90°) → ∠DEB = ∠DAB; ∠FCB = ∠DAB (both 90° − ∠B) → EB bisects ∠DEF; similarly DA, FC bisect the other angles", "O is the incentre of ΔDEF"]], widths=[1.1, 11.4, 4.5]); N.shade_header()

N.h1("Quick Revision")
N.table([["Topic", "Result"], ["Tangent", "⟂ radius at contact; tangent length = √(d² − r²); two equal tangents from an outside point"], ["Touching circles", "contact point on line of centres; d = r₁ ± r₂"], ["Arc", "minor = central angle; major = 360° − minor; semicircle 180°"], ["Inscribed angle", "= ½ arc; same arc → equal; semicircle → 90°"],
         ["Cyclic quadrilateral", "opposite angles supplementary; exterior = opposite interior"], ["Angle of chords / secants", "inside: ½(sum); outside: ½(difference)"], ["Tangent–chord angle", "= ½ intercepted arc = angle in alternate segment"], ["Lengths", "AE·EB = CE·ED;  EA·EB = EC·ED;  ET² = EA·EB"]], widths=[4.5, 12.5]); N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Radius of a circle is 8; a tangent from a point 17 from the centre has length", ["9", "15", "25", "√353"], "b"), ("Two circles of radii 7 and 3 touch externally. Distance between centres", ["4", "10", "21", "5"], "b"), ("Inscribed angle on an arc of 100° is", ["50°", "100°", "200°", "25°"], "a"),
        ("Opposite angles of a cyclic quadrilateral are", ["equal", "complementary", "supplementary", "none"], "c"), ("Chords AB, CD meet at E inside; AE = 4, EB = 6, CE = 3. ED =", ["6", "8", "2", "12"], "b"), ("A tangent from E has length 6 and a secant from E has outer part 4. Whole secant =", ["9", "5", "24", "10"], "a"),
        ("Angle in a semicircle", ["60°", "90°", "180°", "45°"], "b"), ("Number of circles through three non-collinear points", ["0", "1", "2", "infinite"], "b"), ("Two chords meet inside; the intercepted arcs are 70° and 50°. The angle is", ["120°", "60°", "10°", "20°"], "b"),
        ("Two tangents from a point enclose 60°. The angle at the centre between the radii to the contact points is", ["120°", "60°", "90°", "30°"], "a")])
assert R(17 ** 2 - 8 ** 2) == 15 and Fr(4 * 6, 3) == 8 and 6 ** 2 == 4 * 9 and 180 - 60 == 120 and Fr(70 + 50, 2) == 60
N.answer_key()
N.coverage(["Practice Set 3.1", "Practice Set 3.2", "Practice Set 3.3", "Practice Set 3.4", "Practice Set 3.5", "Problem Set 3", "Tangent theorem", "Tangent segment theorem", "touching circles", "Inscribed angle theorem", "cyclic quadrilateral", "Converse", "ET² = EA × EB", "semicircle", "Secant and Tangent"])
out = os.path.join(ROOT, "NOTES", "G3_Ch03_Circle", "G3_Ch03_Circle_Notes.docx")
print(N.save(out, "Circle – Notes"))
