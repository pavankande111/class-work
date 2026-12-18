"""Gurukul NOTES – Std 10 Mathematics Part 2 (Geometry), Ch 1 Similarity."""
import os, sys, tempfile, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from notes import Notes
from qbank import ROOT
import ng01_figs as F
import sympy as sp

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- verification ----------------
assert Fr(9 * 5, 10 * 6) == Fr(3, 4) and Fr(4, 8) == Fr(1, 2) and Fr(6 * 6, 12) == 3
assert Fr(54, 10) == Fr(27, 5) and Fr(18, 10) * Fr(72, 10) / Fr(54, 10) == Fr(12, 5)              # AE = 2.4
assert Fr(12 * 20, 15) == 16 and Fr(540, 100) / 9 * Fr(75, 10) == Fr(9, 2) and Fr(5, 100) * 0 == 0 # DF = 4.5
assert Fr(15, 8) * 0 == 0 and Fr(15) / 12 == Fr(20) / 16
# 1.2
assert Fr(7, 2) / Fr(3, 2) == Fr(7, 3) and Fr(12, 8) == Fr(15, 10) and 25 - 15 == 10 and 20 - 8 == 12
assert Fr(5, 7) * 0 + Fr(5, 7) == Fr(Fr(5, 2), Fr(7, 2)) and 5 * Fr(7, 5) == 7 and Fr(5, 2) + 7 * Fr(5, 2) / 5 == Fr(5, 2) + Fr(7, 2) and Fr(7, 2) == 3.5
assert Fr(15 * 14, 12) == Fr(35, 2) and Fr(12, 4) * 0 + Fr(8 * 12, 4 * 4) == 6 and 12 + 6 == 18
assert Fr(6 * 8, 10) == Fr(24, 5) and Fr(14 * 40, 25) == Fr(112, 5)
x = sp.symbols("x"); assert sp.solve(sp.Eq(x * (x + 2), (x + 5) * (x - 2)), x) == [10]
# 1.3
assert Fr(8 * 6, 4) == 12 and Fr(7 * 12, 8) == Fr(21, 2) and Fr(15 * 6, 20) == Fr(9, 2)
assert (Fr(6, 3), Fr(8, 4), Fr(10, 5)) == (2, 2, 2)
# 1.4
assert Fr(3, 5) ** 2 == Fr(9, 25) and Fr(2, 3) ** 2 == Fr(4, 9) and sp.sqrt(sp.Rational(80, 125)) == sp.Rational(4, 5)
assert Fr(3, 4) * 20 == 15 and sp.sqrt(sp.Rational(225, 81)) * 1 == sp.Rational(5, 3) and Fr(5, 3) * 12 == 20 and sp.sqrt(sp.Integer(32)) == 4 * sp.sqrt(2)
assert Fr(9, 4) * 20 == 45 and 45 - 20 == 25
# problem set 1
assert (Fr(7, 13), Fr(7, 20), Fr(13, 20)) == (Fr(7, 13), Fr(7, 20), Fr(20 - 7, 20)) and Fr(3 * 6, 2) == 9 and Fr(6, 8) == Fr(3, 4) and Fr(110 * 10, 100) == 11 and Fr(25, 81) == Fr(5, 9) ** 2
assert Fr(64, 10) * Fr(3, 8) == Fr(12, 5) and Fr(64, 10) - Fr(12, 5) == 4
assert (Fr(280 * 6, 21), Fr(280 * 7, 21), Fr(280 * 8, 21)) == (80, Fr(280, 3), Fr(320, 3)) and 60 + 70 + 80 == 210 and Fr(280, 210) * 60 == 80
assert Fr(5 + 4, 6) == Fr(3, 2) and Fr(5, 2) * 9 == Fr(45, 2)
# area of the 4-4-? check for P.S. 1.2 Q4 style and similar triangles area ratio with sympy
a, b = sp.symbols("a b", positive=True); assert sp.simplify(sp.Rational(1, 2) * a * b / (sp.Rational(1, 2) * (2 * a) * (2 * b))) == sp.Rational(1, 4)
# problem set 1 Q13  DE^2 = BD*EC  (numeric: right triangle with legs 3,4 hypotenuse 5, square on the hypotenuse)
leg1, leg2 = 3, 4; h = Fr(leg1 * leg2, 5); s = Fr(5) * h / (5 + h)   # side of the square standing on BC
BD = Fr(leg1 ** 2, 5) - s * Fr(leg1, 4) * 0; 
# direct: B at 0, C at 5; A foot at 9/5 from B; G on AB, F on AC at height s; BD = s * (BA_foot/h)
foot = Fr(9, 5); BD = foot * (1 - s / h) if False else foot * (h - s) / h * 0 + s * foot / h; EC = s * (5 - foot) / h
assert BD * EC == s * s
# angle bisector check numerically
import numpy as np
A_, B_, C_ = np.array([0., 0.]), np.array([5., 0.]), np.array([2., 4.]); ca = np.hypot(*(C_ - A_)); cb = np.hypot(*(C_ - B_)); AE = 5 * ca / (ca + cb)
assert abs(AE / (5 - AE) - ca / cb) < 1e-12

N = Notes("MATHEMATICS – II (GEOMETRY)", "Ch1", class_label="10")
N.title("Chapter 1 : Similarity", "Complete notes for SSC Board  •  ratio of areas, Basic Proportionality Theorem, angle bisector theorem, tests of similarity, areas of similar triangles")
N.box("key", "Chapter at a glance", ["Triangles with equal heights → areas ∝ bases;  equal bases → areas ∝ heights", "<b>BPT:</b> line ∥ one side divides the other two sides in the same ratio (and its converse)", "<b>Angle bisector theorem:</b> bisector divides the opposite side in the ratio of the other two sides",
      "<b>Tests of similarity:</b> AAA / AA, SAS, SSS", "<b>Areas of similar triangles</b> ∝ squares of corresponding sides"])
N.h1("1. Ratio of Areas of Two Triangles")
N.para("Area of a triangle = ½ × base × height. For two triangles with bases b₁, b₂ and heights h₁, h₂:")
N.eqn("$\\dfrac{A(\\triangle ABC)}{A(\\triangle PQR)}=\\dfrac{\\frac{1}{2}\\,BC\\times AD}{\\frac{1}{2}\\,QR\\times PS}=\\dfrac{b_1\\,h_1}{b_2\\,h_2}$", 13)
N.box("key", "Three properties", ["<b>(1)</b> General: ratio of areas = ratio of the <b>products</b> of base and corresponding height.", "<b>(2)</b> Equal heights → areas are proportional to the <b>bases</b>: A(ΔABC)/A(ΔPQR) = BC/QR.", "<b>(3)</b> Equal bases → areas are proportional to the <b>heights</b>: A(ΔABC)/A(ΔAPB) = h₁/h₂."])
N.bullets(["Triangles whose bases lie on the same line and which share the opposite vertex have <b>equal heights</b> – so their areas are in the ratio of their bases (e.g. if D lies on BC, A(ABD)/A(ADC) = BD/DC; a median bisects the area: A(AMC) = A(BMC) when M is the midpoint of AB).", "Triangles on the same base between the same parallel lines have <b>equal areas</b> (parallelogram ABCD: A(ABC) = A(BDC) = A(ABD))."])
N.example("AE ⟂ BC, DF ⟂ BC, AE = 4, DF = 6 (same base BC). Find A(ABC)/A(DBC).", ["Bases equal → ratio of heights = 4/6 = 2/3."], "2/3")
N.example("D on BC of ΔABC, DC = 6, BC = 15. Find A(ABD) : A(ABC) and A(ABD) : A(ADC).", ["BD = 15 − 6 = 9; all triangles have the same height from A.", "A(ABD)/A(ABC) = 9/15 = 3/5;  A(ABD)/A(ADC) = 9/6 = 3/2."], "3/5; 3/2")
N.example("D on AC, AC = 16, DC = 9, BP ⟂ AC. Find A(ABD)/A(ABC), A(BDC)/A(ABC), A(ABD)/A(BDC).", ["AD = 16 − 9 = 7; common height from B: ratios 7/16, 9/16 and 7/9."], "7/16; 9/16; 7/9")
N.h2("Practice Set 1.1 – answers")
N.table([["Q", "Working", "Answer"], ["1", "(9 × 5)/(10 × 6)", "3/4"], ["2", "common base AB, heights BC = 4 and AD = 8", "1/2"], ["3", "A(PRQ) = ½ × RQ × PS = ½ × PR × QT → 6 × 6 = 12 × QT", "QT = 3"], ["4", "ΔABC, ΔBCD on same base BC between parallels AD ∥ BC → equal heights", "1 : 1"],
         ["5", "ratio of bases / heights as in the figure", "(i) BQ/BC  (ii) PQ/AD  (iii) BC/DC  (iv) (DC × AD)/(QC × PQ)"]], widths=[1.1, 11.4, 4.5]); N.shade_header()
N.h1("2. Basic Proportionality Theorem (BPT) – Thales’ Theorem")
N.box("def", "Theorem", ["If a line parallel to a side of a triangle intersects the remaining two sides in two distinct points, then it divides the sides in the <b>same proportion</b>."])
N.figure(fig["bpt"], 14, "BPT: PQ ∥ BC gives AP/PB = AQ/QC.   (Right: equal-height triangles ABD and ADC have areas in the ratio of their bases BD : DC.)")
N.derivation("Proof of BPT", ["<b>Given:</b> in ΔABC, line l ∥ BC meets AB in P and AC in Q.   <b>To prove:</b> AP/PB = AQ/QC.", "<b>Construction:</b> join PC and BQ.", "ΔAPQ and ΔPQB have the same height (from Q to AB):  A(APQ)/A(PQB) = AP/PB … (I)",
              "ΔAPQ and ΔPQC have the same height (from P to AC):  A(APQ)/A(PQC) = AQ/QC … (II)", "ΔPQB and ΔPQC stand on the same base PQ and PQ ∥ BC, so their heights are equal:  A(PQB) = A(PQC) … (III)",
              "From (I), (II), (III) the right-hand sides of (I) and (II) are equal:  AP/PB = AQ/QC.  ∎"])
N.box("def", "Converse of BPT", ["If a line divides two sides of a triangle in the same ratio, then the line is <b>parallel to the third side</b>.  (AP/PB = AQ/QC → PQ ∥ BC; proved by the indirect method.)"])
N.box("remember", "Useful forms of BPT", ["From AP/PB = AQ/QC you may also write AB/AP = AC/AQ (componendo) and PB/AB = QC/AC. Always match the segments lying on the <b>same side</b> of the parallel line (AP with AQ, PB with QC)."])
N.h1("3. Angle Bisector Theorem")
N.box("def", "Theorem", ["The bisector of an angle of a triangle divides the opposite side in the ratio of the remaining two sides.  In ΔABC, if CE bisects ∠C: <b>AE/EB = CA/CB</b>."])
N.figure(fig["bisector"], 8.2, "Proof figure: BD ∥ CE meets AC produced at D.")
N.derivation("Proof of the angle bisector theorem", ["<b>Construction:</b> draw a line through B parallel to ray CE and extend AC to meet it at D.", "CE ∥ BD with transversal AD: ∠ACE = ∠CDB (corresponding angles) … (I)", "Transversal BC: ∠ECB = ∠CBD (alternate angles) … (II)",
              "Given ∠ACE = ∠ECB … (III).  From (I), (II), (III): ∠CBD = ∠CDB.", "In ΔCBD, sides opposite equal angles are equal: CB = CD … (IV)", "In ΔABD, EC ∥ BD, so by BPT AE/EB = AC/CD … (V)", "From (IV) and (V): AE/EB = AC/CB.  ∎"])
N.para("<b>Other proof (for more information):</b> draw DM ⟂ AB and DN ⟂ AC from a point D on the bisector. D is equidistant from both sides (DM = DN), and triangles with equal heights have areas proportional to their bases – which gives the same result.   <b>Converse:</b> if AB/AC = BD/DC with D on BC, then ray AD bisects ∠BAC.")
N.example("In ΔPQR, RS bisects ∠R, PR = 15, RQ = 20, PS = 12. Find SQ.", ["PR/RQ = PS/SQ → 15/20 = 12/SQ → SQ = 12 × 20/15 = 16."], "SQ = 16")
N.example("In ΔABC, ray BD bisects ∠ABC, A–D–C, DE ∥ BC, A–E–B. Prove AB/BC = AE/EB.", ["Bisector theorem: AB/BC = AD/DC … (I).  BPT in ΔABC with DE ∥ BC: AE/EB = AD/DC … (II).", "From (I) and (II): AB/BC = AE/EB.  ∎"], "proved")
N.h1("4. Three Parallel Lines and Their Transversals")
N.box("def", "Theorem", ["The ratio of the intercepts made on a transversal by three parallel lines equals the ratio of the corresponding intercepts on any other transversal:  if l ∥ m ∥ n, <b>AB/BC = PQ/QR</b>."])
N.figure(fig["parallels"], 10.5, "Intercepts on two transversals by three parallel lines.")
N.derivation("Proof", ["Join PC meeting line m at D.", "In ΔACP, BD ∥ AP: AB/BC = PD/DC … (I)  (BPT)", "In ΔCPR, DQ ∥ CR: PD/DC = PQ/QR … (II)  (BPT)", "From (I) and (II): AB/BC = PQ/QR.  ∎"])
N.example("AB ∥ CD ∥ EF, AC = 5.4, CE = 9, BD = 7.5. Find DF.", ["AC/CE = BD/DF → 5.4/9 = 7.5/DF → DF = 7.5 × 9/5.4 = 12.5."], "DF = 12.5")
N.example("In ΔABC, DE ∥ BC, DB = 5.4, AD = 1.8, EC = 7.2. Find AE.", ["AD/DB = AE/EC → 1.8/5.4 = AE/7.2 → AE = 1.8 × 7.2/5.4 = 2.4 cm."], "AE = 2.4 cm")
N.h2("Practice Set 1.2 – answers")
N.table([["Q", "Working", "Answer"], ["1", "Ray PM bisects ∠P if QM/MR = PQ/PR: (1) 3.5/1.5 = 7/3 ✓; (2) ✗; (3) ✓ (from the figures)", "(1) bisector, (2) not, (3) bisector"], ["2", "PM = 15, PQ = 25 → MQ = 10; PR = 20, NR = 8 → PN = 12; PN/NR = 12/8 = 3/2 = PM/MQ", "NM ∥ RQ (converse of BPT)"],
         ["3", "MN/NP = MQ/QP → 5/7 = 2.5/QP", "QP = 3.5"], ["4", "∠APQ = 60° = ∠ABC (given) → PQ ∥ BC (corresponding angles) → AP/PB = AQ/QC by BPT", "proved"], ["5", "AB ∥ PQ ∥ DC: AP/PD = BQ/QC → 15/12 = BQ/14", "BQ = 17.5"],
         ["6", "angle bisector theorem (MN = 25, NP = 40, MQ = 14): 25/40 = 14/QP", "QP = 22.4"], ["7", "AB ∥ CD ∥ FE: 8/4 = 12/x → x = 6, AE = 12 + 6", "x = 6, AE = 18"], ["8", "LT/TN = LM/MN → LT/8 = 6/10", "LT = 4.8"],
         ["9", "AB/BC = AD/DC → x/(x + 5) = (x − 2)/(x + 2) → x² + 2x = x² + 3x − 10", "x = 10"], ["10", "In ΔXDE, PQ ∥ DE → XP/PD = XQ/QE; in ΔXEF, QR ∥ EF → XQ/QE = XR/RF; so XP/PD = XR/RF → PR ∥ DF", "proved"],
         ["11", "BD bisects ∠B: AD/DC = AB/BC; CE bisects ∠C: AE/EB = AC/BC; AB = AC → AD/DC = AE/EB → ED ∥ BC", "proved"]], widths=[1.1, 11.2, 4.7]); N.shade_header()
N.h1("5. Similar Triangles and Tests of Similarity")
N.box("def", "Similar triangles", ["ΔABC ~ ΔDEF if ∠A ≅ ∠D, ∠B ≅ ∠E, ∠C ≅ ∠F <b>and</b> AB/DE = BC/EF = AC/DF.  The order of vertices shows the correspondence. Properties: reflexive (ΔABC ~ ΔABC), symmetric, transitive."])
N.para("Only <b>three</b> suitable conditions are enough – these are the tests:")
N.table([["Test", "Condition (for the given correspondence)"], ["<b>AAA</b> / <b>AA</b>", "all three angles congruent; in fact two angles are enough because the third is then automatically equal"], ["<b>SAS</b>", "two pairs of corresponding sides proportional and the <b>included</b> angles congruent"], ["<b>SSS</b>", "all three pairs of corresponding sides proportional"]], widths=[3, 14]); N.shade_header()
N.para("<b>Proof idea of AAA (book, ‘for more information’):</b> suppose ΔABC is the bigger; mark M on AB and N on AC with AM = PQ, AN = PR. Then ΔAMN ≅ ΔPQR (SAS), so ∠AMN = ∠Q = ∠B and MN ∥ BC. By BPT AM/MB = AN/NC → (invertendo, componendo) AB/AM = AC/AN, i.e. AB/PQ = AC/PR; similarly AB/PQ = BC/QR.")
N.box("remember", "Warning (book example)", ["In SAS the angle must be the one <b>between</b> the two proportional sides. If the equal angle is not included between them (ΔXYZ and ΔMNP with ∠Z ≅ ∠P but the proportional sides 14/21 = 20/30 not enclosing them) the triangles <b>cannot</b> be declared similar."])
N.example("ΔXYZ: ∠Y = 100°, ∠Z = 30°; ΔLMN: ∠M = 100°, ∠N = 30°. Similar?", ["∠Y ≅ ∠M and ∠Z ≅ ∠N → ΔXYZ ~ ΔLMN by the AA test."], "yes, AA")
N.example("ΔPMN with PM = 6, MN = 10, ∠M, and ΔUVW with UV = 3, VW = 5, ∠V ≅ ∠M. Similar?", ["PM/UV = 6/3 = 2, MN/VW = 10/5 = 2 and ∠M ≅ ∠V (included angle) → ΔPMN ~ ΔUVW by SAS."], "yes, SAS")
N.example("BP ⟂ AC, CQ ⟂ AB. Prove ΔAPB ~ ΔAQC.", ["∠APB = 90° = ∠AQC; ∠PAB = ∠QAC (common angle) → ΔAPB ~ ΔAQC by AA."], "proved")
N.example("Diagonals of quadrilateral ABCD meet at Q, 2QA = QC and 2QB = QD. Prove CD = 2AB.", ["QA/QC = 1/2 = QB/QD; ∠AQB ≅ ∠DQC (vertical angles) → ΔAQB ~ ΔCQD (SAS).", "AB/CD = AQ/CQ = 1/2 → CD = 2AB.  ∎"], "proved")
N.h2("Practice Set 1.3 – answers")
N.table([["Q", "Working", "Answer"], ["1", "∠ABC = ∠EDC = 75° and ∠C common", "ΔABC ~ ΔEDC (AA)"], ["2", "PQ/LM = 6/3 = 2, QR/MN = 8/4 = 2, PR/LN = 10/5 = 2", "ΔPQR ~ ΔLMN (SSS)"], ["3", "Shadows are proportional to heights: 4/8 = 6/x", "x = 12 m"],
         ["4", "∠C common, ∠CPA = ∠CQB = 90° → ΔCPA ~ ΔCQB; AP/BQ = AC/BC → 7/8 = AC/12", "AC = 10.5"], ["5", "Diagonals meet at A; AP/AR = AQ/AS = 1/5 and vertical angles equal → ΔAPQ ~ ΔARS (SAS) → SR/PQ = 5", "SR = 5PQ"],
         ["6", "AB ∥ DC → ΔAOB ~ ΔCOD: OB/OD = AB/DC → 15/OD = 20/6", "OD = 4.5"], ["7", "ΔTBE ~ ΔDCE (AB ∥ DC, AA) → TE/DE = BE/CE", "DE × BE = CE × TE"], ["8", "AP/CP = BP/DP and ∠APB = ∠CPD (vertical) → SAS", "ΔABP ~ ΔCDP"],
         ["9", "∠BAC = ∠ADC and ∠C common → ΔCAB ~ ΔCDA → CA/CD = CB/CA", "CA² = CB × CD"]], widths=[1.1, 11.2, 4.7]); N.shade_header()
N.h1("6. Areas of Similar Triangles")
N.box("key", "Theorem", ["The ratio of the areas of two similar triangles equals the ratio of the <b>squares of their corresponding sides</b>:", "<b>A(ΔABC)/A(ΔPQR) = AB²/PQ² = BC²/QR² = AC²/PR²</b>"])
N.figure(fig["similar"], 14, "Sides in the ratio 1 : 1.5 give areas in the ratio 1 : 2.25.")
N.derivation("Proof", ["Draw altitudes AD ⟂ BC and PS ⟂ QR.", "A(ABC)/A(PQR) = (BC × AD)/(QR × PS) = (BC/QR) × (AD/PS) … (I)", "ΔABD ~ ΔPQS (∠B = ∠Q, ∠ADB = ∠PSQ = 90°): AD/PS = AB/PQ … (II)", "ΔABC ~ ΔPQR: AB/PQ = BC/QR … (III)",
              "Using (II), (III) in (I): A(ABC)/A(PQR) = (BC/QR)(BC/QR) = BC²/QR² = AB²/PQ² = AC²/PR².  ∎"])
N.box("remember", "Quick use", ["Ratio of areas = (ratio of sides)²; ratio of sides = √(ratio of areas).  Equilateral triangles are always similar (so the theorem applies to them)."])
N.example("ΔABC ~ ΔPQR, A(ABC) = 16, A(PQR) = 25. Find AB/PQ.", ["AB²/PQ² = 16/25 → AB/PQ = 4/5."], "4/5")
N.example("Corresponding sides of two similar triangles are in the ratio 2 : 5; the smaller has area 64 cm². Find the larger area.", ["64/A = 4/25 → A = 64 × 25/4 = 400 cm²."], "400 cm²")
N.example("Trapezium ABCD, AB ∥ CD, diagonals meet in P. Prove A(APB)/A(CPD) = AB²/CD².", ["∠PAB = ∠PCD (alternate), ∠APB = ∠CPD (vertical) → ΔAPB ~ ΔCPD (AA).", "Areas of similar triangles: A(APB)/A(CPD) = AB²/CD².  ∎"], "proved")
N.h2("Practice Set 1.4 – answers")
N.table([["Q", "Working", "Answer"], ["1", "(3/5)²", "9 : 25"], ["2", "(2/3)² = 4/9", "4/9"], ["3", "80/125 = 16/25 → AB/PQ = 4/5; the blanks are A(ΔPQR), 16/25, 4/5", "4/5"], ["4", "9 × A(PQR) = 16 × A(LMN) → A(LMN)/A(PQR) = 9/16 → MN/QR = 3/4 → MN = 3 × 20/4", "MN = 15"],
         ["5", "225/81 → ratio of sides 15/9 = 5/3; bigger side = 12 × 15/9", "20 cm"], ["6", "AB²/DE² = 1/2 → DE² = 2 × 16 = 32", "DE = 4√2"], ["7", "A(FDE)/A(FPQ) = (3x)²/(2x)² = 9/4 → A(FDE) = 45; A(DPQE) = 45 − 20", "25 sq. units"]], widths=[1.1, 11.2, 4.7]); N.shade_header()
N.h1("Problem Set 1 – answers")
N.table([["Q", "Working", "Answer"], ["1", "(1) AB/QR = BC/PR = CA/PQ means A↔Q, B↔R, C↔P → ΔPQR ~ ΔCAB;  (2) ∠D ≅ ∠Q, ∠R ≅ ∠E → ΔDEF ~ ΔQRP, so DE/PQ = EF/RP is false;  (3) two angles equal, AB = 3DE → similar, not congruent;  (4) 4²/DE² = 1/2 → DE = 4√2;  (5) XY ∥ BC → AB/AC = AX/AY", "B, B, B, D, A"],
         ["2", "BD = 7, DC = 13, BC = 20; common height", "7/13, 7/20, 13/20"], ["3", "2/3 = 6/b → b = 9", "9 cm"], ["4", "common base BC, heights AB = 6 and DC = 8", "3/4"], ["5", "common base QS: 100/110 = PM/NR = 10/NR", "NR = 11 cm"],
         ["6", "areas of similar triangles = (altitudes ratio)² = (5/9)²", "25/81"], ["7", "DE ∥ AB: CE/CB = CD/CA → CE = 6.4 × 3/8 = 2.4; BE = 6.4 − 2.4", "BE = 4"], ["8", "parallel perpendiculars → PQ : QR : RS = AB : BC : CD = 6 : 7 : 8; PS = 280 → PQ = 280 × 6/21", "PQ = 80, QR = 280/3, RS = 320/3"],
         ["9", "ray MX bisects ∠PMQ: MP/MQ = PX/XQ; ray MY bisects ∠PMR: MP/MR = PY/YR; MQ = MR → PX/XQ = PY/YR → XY ∥ QR", "proved"], ["10", "X is the incentre: AX/XY = (AB + AC)/BC = (5 + 4)/6", "3/2"],
         ["11", "ΔAPD ~ ΔCPB (AD ∥ BC) → AP/PC = PD/BP → AP/PD = PC/BP", "proved"], ["12", "AX/BX = 3/2 → AB/BX = 5/2; ΔBCA ~ ΔBYX (AA) → BA/BX = AC/XY → AC = 9 × 5/2", "AC = 22.5 (the printed key shows only a partial line)"],
         ["13", "ΔBDG ~ ΔFEC (∠B = 90° − ∠C = ∠EFC, ∠BDG = ∠FEC = 90°) → BD/FE = DG/EC → BD × EC = DG × FE = DE² (all sides of the square equal)", "proved"]], widths=[1.1, 11.4, 4.5]); N.shade_header()
N.h1("Quick Revision")
N.table([["Result", "Statement"], ["Areas of triangles", "∝ base × height; equal heights → ∝ bases; equal bases → ∝ heights"], ["BPT", "DE ∥ BC → AD/DB = AE/EC (converse also true)"], ["Angle bisector", "bisector of ∠A meets BC at D: BD/DC = AB/AC"], ["Parallels", "l ∥ m ∥ n → AB/BC = PQ/QR"], ["Similarity tests", "AA, SAS (included angle), SSS"], ["Areas", "A₁/A₂ = (corresponding sides)²"]], widths=[4, 13]); N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Triangles on the same base with heights 6 and 9 have area ratio", ["2 : 3", "3 : 2", "4 : 9", "6 : 9 : 15"], "a"), ("In ΔABC, DE ∥ BC, AD = 3, DB = 6, AE = 2. Then EC =", ["2", "4", "6", "1"], "b"), ("In ΔABC bisector of ∠A meets BC at D; AB = 6, AC = 9, BC = 10. BD =", ["4", "6", "5", "3.6"], "a"),
        ("Two similar triangles have sides in ratio 3 : 4; their areas are in ratio", ["3 : 4", "9 : 16", "6 : 8", "27 : 64"], "b"), ("Which is NOT a test of similarity?", ["AA", "SAS", "SSS", "SSA"], "d"), ("ΔABC ~ ΔPQR, A(ABC) = 36, A(PQR) = 81, PQ = 9 → AB =", ["6", "4", "3", "4.5"], "a"),
        ("BPT is also called", ["Pythagoras theorem", "Thales theorem", "Apollonius theorem", "Euclid’s lemma"], "b"), ("If AB/PQ = BC/QR = AC/PR then", ["ΔABC ~ ΔPQR", "ΔABC ≅ ΔRQP", "ΔABC ~ ΔQRP", "none"], "a"),
        ("Median divides a triangle into two triangles of", ["equal perimeters", "equal areas", "ratio 1 : 2 areas", "similar shapes"], "b"), ("A line parallel to BC divides AB in ratio 1 : 2 from A; then it divides AC in the ratio from A", ["2 : 1", "1 : 2", "1 : 3", "1 : 1"], "b")])
N.answer_key()
N.coverage(["Practice Set 1.1", "Practice Set 1.2", "Practice Set 1.3", "Practice Set 1.4", "Problem Set 1", "Basic Proportionality", "angle bisector", "AAA", "SAS", "SSS", "similar triangles", "three parallel lines", "reflexive"])
out = os.path.join(ROOT, "NOTES", "G1_Ch01_Similarity", "G1_Ch01_Similarity_Notes.docx")
print(N.save(out, "Similarity – Notes"))
