"""Gurukul NOTES – Std 10 Mathematics Part 1 (Algebra), Ch 3 Arithmetic Progression."""
import os, sys, tempfile, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from notes import Notes
from qbank import ROOT
import na03_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}


def tn(a, d, n): return a + (n - 1) * d
def sn(a, d, n): return Fr(n, 2) * (2 * a + (n - 1) * d)


# ---------------- verification ----------------
assert tn(5, 3, 100) == 302 and (61 - 5) % 3 != 0 and (92 - 5) % 3 == 0 and 87 // 3 + 1 == 30
assert tn(70, 10, 15) == 70 + 140 == 210                                     # Kabir (activity): 15 years
assert tn(3, 5, 30) == 148 and (560 - 2) // 9 + 1 == 63 and (301 - 5) % 6 != 0 and (96 - 12) // 4 + 1 == 22
d = (41 - 25) // 8; a = 25 - 9 * d; assert (d, a, tn(a, d, 38), (99 - a) // d + 1) == (2, 7, 81, 47)
assert sn(14, 2, 100) == 11300 and sum(range(1, 101)) == 5050 == 100 * 101 // 2
assert all(sn(1, 1, n) == n * (n + 1) // 2 and sn(2, 2, n) == n * (n + 1) and sn(1, 2, n) == n * n for n in range(1, 60))
assert sum(range(1, 150, 2)) == 5625 == sn(1, 2, 75) and (149 - 1) // 2 + 1 == 75
# Practice 3.1
assert [Fr(5, 2) - 2, Fr(3) - Fr(5, 2), Fr(7, 2) - 3] == [Fr(1, 2)] * 3 and 0.33 - 0.3 != 0.333 - 0.33
assert Fr(3, 4) - Fr(1, 4) == Fr(1, 2) and 132 - 127 == 5
# Practice 3.2
assert tn(-12, 7, 20) == 121 and tn(12, 4, 24) == 104 and tn(7, 6, 19) == 115 and tn(9, -5, 27) == -121
assert (995 - 100) // 5 + 1 == 180 and (248 - 12) // 4 + 1 == 60
d = Fr(29 - 16, 10); a = 16 - 10 * d; assert (d, a, tn(a, d, 41)) == (Fr(13, 10), 3, 55) and (-151 - 11) // -3 + 1 == 55
# Practice 3.3
assert sn(6, 3, 27) == 1215 and sn(2, 2, 123) == 15252 == 123 * 124 and sn(2, 2, 174) == 30450 and (348 - 2) // 2 + 1 == 174
d = Fr(128 - 52, 19); a = 52 - 18 * d; assert (d, a, sn(a, d, 56)) == (4, -20, 5040)
assert (136 - 4) // 4 + 1 == 34 and sn(4, 4, 34) == 2380
a, d = Fr(60) , 0                                                              # S55 = 55 t28 = 3300
assert 3300 / 55 == 60
assert [9 - 5, 9, 9 + 5] == [4, 9, 14] and 4 * 9 * 14 == 504 and 81 - 25 == 56
a, d = 1, 4; assert [a - d, a, a + d, a + 2 * d] == [-3, 1, 5, 9] and sum([-3, 1, 5, 9]) == 12 and 5 + 9 == 14
# a + 8d = 0 => t29 = a + 28d = 20 d; t19 = a + 18d = 10 d
assert all(tn(-8 * dd, dd, 29) == 2 * tn(-8 * dd, dd, 19) for dd in range(1, 9))
# application examples
d = Fr(700 - 600, 4); a = 600 - 2 * d; assert (d, a, tn(a, d, 10), sn(a, d, 7)) == (25, 550, 775, 4375)
assert sn(30500, -1500, 20) == 325000 and Fr(65, 3) != 20
assert tn(200, 50, 17) == 1000 and sn(200, 50, 17) == 10200
assert Fr(13, 2) * Fr(22, 7) * 7 == 143 and Fr(13, 2) * 7 * math.pi / math.pi == Fr(91, 2)
assert tn(4000, 400, 11) == 8000 and (250000 - 180000) // 10000 + 1 == 8
# Practice 3.4
assert sn(10, 1, 366) == 70455                                               # 2016 is a leap year
a = Fr(2 * 9360 // 12 + 440, 2); assert a == 1000 and tn(1000, -40, 12) == 560 and sn(1000, -40, 12) == 8000 + 1360
assert sn(5000, 2000, 12) == 192000 and tn(20, 2, 15) == 48 and sn(20, 2, 27) == 1242 and sn(1, 1, 25) == 325
temps = [-20, -25, -30, -35, -40, -45]; assert all(temps[i + 1] - temps[i] == -5 for i in range(5)) and temps[0] - temps[1] == 5 and temps[2] == -30
# Problem set 3
n = 16; assert tn(9, -2, n) == tn(24, -3, n) == -21 and all(tn(9, -2, k) != tn(24, -3, k) for k in range(1, 40) if k != 16)
a, d = 8, -1; assert tn(a, d, 3) + tn(a, d, 8) == 7 and tn(a, d, 7) + tn(a, d, 14) == -3 and tn(a, d, 10) == -1
n, d = 6, 10; assert Fr(n, 2) * (-5 + 45) == 120 and -5 + 5 * d == 45
assert sn(1, 1, 8) == 36 and 67 + 69 + 71 == 207 and 67 * 69 == 4623
a, d = 3, 4; assert 3 * tn(a, d, 19) == 225 and 3 * tn(a, d, 36) == 429 and tn(a, d, 37) == 147 and tn(a, d, 18) + tn(a, d, 19) + tn(a, d, 20) == 225
assert [1000 * 10 * k // 100 for k in range(1, 21)][-1] == 2000 and tn(100, 100, 20) == 2000
# proofs by random numeric check
import random
for _ in range(200):
    a, d, p = Fr(random.randint(-9, 9)), Fr(random.randint(1, 9)), random.randint(2, 9); q = random.randint(2, 9)
    if p == q: continue
    # (11) S = (a + c)(b + c - 2a) / 2(b - a)
    n = random.randint(2, 12); c = tn(a, d, n); b = a + d
    assert sn(a, d, n) == (a + c) * (b + c - 2 * a) / (2 * (b - a))
    # (12) Sp = Sq  =>  S(p+q) = 0   (choose a so that equality holds)
    a2 = -(d * (p + q - 1)) / 2
    assert sn(a2, d, p) == sn(a2, d, q) and sn(a2, d, p + q) == 0
    # (13) m*t_m = n*t_n  =>  t(m+n) = 0
    a3 = -d * (p + q - 1)
    assert p * tn(a3, d, p) == q * tn(a3, d, q) and tn(a3, d, p + q) == 0

N = Notes("MATHEMATICS – I (ALGEBRA)", "Ch3", class_label="10")
N.title("Chapter 3 : Arithmetic Progression", "Complete notes for SSC Board  •  sequences, nth term, sum of n terms, applications and all answers")
N.box("key", "Chapter at a glance", ["Sequence, terms tₙ; arithmetic progression and common difference d", "nth term  tₙ = a + (n − 1)d", "Sum of n terms  Sₙ = n/2 [2a + (n − 1)d] = n/2 (t₁ + tₙ)",
      "Sums of n natural, even and odd numbers; three-term / four-term tricks; word problems"])
N.h1("1. Sequence")
N.para("A set of numbers written in a definite order, so that every number has a fixed position, is a <b>sequence</b>: natural numbers 1, 2, 3, …; squares 1, 4, 9, 16, 25, …. The terms are written t₁, t₂, t₃, …, tₙ, … (or a₁, a₂, …); tₙ is the term at the nth place and the sequence is written {tₙ}. We study only sequences in which a <b>rule</b> gives the next term, e.g. 4, 8, 12, 16 …; 2, 4, 8, 16, 32 …; 1/5, 1/10, 1/15, … (a random list like 2, 11, −6, 0, 5, … has no rule).")
N.table([["Sequence", "How the next term is obtained", "Kind"], ["1, 4, 7, 10, 13, …", "add 3", "A.P. (d = 3)"], ["6, 12, 18, 24, …", "add 6", "A.P. (d = 6)"], ["3, 3, 3, 3, …", "add 0", "A.P. (d = 0)"], ["−1, −1.5, −2, −2.5, …", "add −0.5", "A.P. (d = −0.5)"],
         ["4, 16, 64, 256, …", "<b>multiply</b> by 4", "Geometric progression (G.P.)"], ["13, 23, 33, 43, …", "—", "neither A.P. nor G.P."]], widths=[5, 6.5, 5.5]); N.shade_header()
N.h1("2. Arithmetic Progression (A.P.)")
N.box("def", "Arithmetic Progression", ["A sequence in which the <b>difference between any term and the preceding term is constant</b>: tₙ₊₁ − tₙ = d. This constant is the <b>common difference d</b> (may be positive, negative or zero).", "With first term a and common difference d the A.P. is  <b>a, a + d, a + 2d, a + 3d, …</b>"])
N.bullets(["d > 0: terms increase (−7, −4, −1, 2, …, d = 3);  d < 0: terms decrease (100, 70, 40, 10, …, d = −30);  d = 0: all terms equal (4, 4, 4, …).",
           "<b>Finite A.P.</b> has a last term (savings of ₹100 a month for 12 months: 100, 200, …, 1200; loan balance 10 000, 9000, …, 0). <b>Infinite A.P.</b> never ends (the table of 5: 5, 10, 15, …).",
           "To test an A.P. find t₂ − t₁, t₃ − t₂, t₄ − t₃, …; if <b>all are equal</b> it is an A.P."])
N.example("Which are A.P.? Find the next two terms: (i) 5, 12, 19, 26 (ii) 2, −2, −6, −10 (iii) 1, 1, 2, 2, 3, 3 (iv) 3/2, 1/2, −1/2, −3/2", ["(i) differences 7, 7, 7 → A.P., d = 7; next 33, 40.", "(ii) differences −4, −4, −4 → A.P.; next −14, −18.", "(iii) differences 0, 1, 0 → not constant → <b>not</b> an A.P.", "(iv) differences −1, −1, −1 → A.P.; next −5/2, −7/2."], "(i), (ii), (iv) are A.P.")
N.example("Write the first four terms of the A.P.: (i) a = −3, d = 4  (ii) a = 200, d = 7  (iii) a = −1, d = −1/2  (iv) a = 8, d = −5", ["(i) −3, 1, 5, 9.", "(ii) 200, 207, 214, 221.", "(iii) −1, −3/2, −2, −5/2.", "(iv) 8, 3, −2, −7."], "see each part")
N.h2("Practice Set 3.1 – answers")
N.table([["Q", "Answer"], ["1", "(1) A.P., d = 2;  (2) 2, 5/2, 3, 7/2 → A.P., d = 1/2;  (3) A.P., d = 4;  (4) 0.3, 0.33, 0.333 → differences 0.03, 0.003 → <b>not</b> A.P.;  (5) A.P., d = −4;  (6) A.P., d = 0;  (7) A.P., d = √2;  (8) A.P., d = 5"],
         ["2", "(1) 10, 15, 20, 25, …;  (2) −3, −3, −3, …;  (3) −7, −6.5, −6, −5.5, …;  (4) −1.25, 1.75, 4.75, 7.75, …;  (5) 6, 3, 0, −3, …;  (6) −19, −23, −27, −31, …"],
         ["3", "(1) a = 5, d = −4;  (2) a = 0.6, d = 0.3;  (3) a = 127, d = 8;  (4) a = 1/4, d = 1/2"]], widths=[1.8, 15.2]); N.shade_header()
N.h1("3. The nth Term of an A.P.")
N.derivation("Formula for tₙ", ["t₁ = a", "t₂ = t₁ + d = a + d = a + (2 − 1)d", "t₃ = t₂ + d = a + 2d = a + (3 − 1)d", "t₄ = t₃ + d = a + 3d = a + (4 − 1)d", "Continuing, each term is a plus (position − 1) times d:", ("eq", r"$t_n = a + (n-1)\,d$")])
N.bullets(["tₙ is also called the <b>general term</b>; n is always a <b>natural number</b> (1, 2, 3, …).", "To test whether a number k is a term: put tₙ = k and solve for n; if n is a natural number, k is in the A.P., otherwise not.",
           "Same difference between terms n places apart: <b>t_m − tₙ = (m − n)d</b>."])
N.example("5, 8, 11, 14, … : find t₁₀₀; is 61 a term? is 92 a term?", ["a = 5, d = 3. t₁₀₀ = 5 + 99 × 3 = 302.", "61 = 5 + (n − 1)3 → 3n = 59 → n = 59/3 not natural → 61 is <b>not</b> a term.", "92 = 5 + 3n − 3 → 3n = 90 → n = 30 → 92 is the 30th term."], "t₁₀₀ = 302; 61 no; 92 = t₃₀")
N.example("Kabir's heights 70, 80, 90 cm at ages 1, 2, 3 (A.P.): height at 15", ["a = 70, d = 10: t₁₅ = 70 + 14 × 10 = 210 cm (an absurd value – real growth is not an A.P.; the model is only valid for a few years)."], "210 cm (model breaks down)")
N.example("A.P. 3, 8, 13, 18, …: find tₙ and t₃₀", ["a = 3, d = 5: tₙ = 3 + (n − 1)5 = 5n − 2.", "t₃₀ = 150 − 2 = 148."], "tₙ = 5n − 2; t₃₀ = 148")
N.example("Which term of 2, 11, 20, 29, … is 560?", ["a = 2, d = 9: 560 = 2 + (n − 1)9 → 9n = 567 → n = 63."], "63rd term")
N.example("Is 301 a term of 5, 11, 17, 23, …?", ["a = 5, d = 6: 301 = 5 + 6n − 6 → 6n = 302 → n = 151/3 not an integer."], "No")
N.example("How many two-digit numbers are divisible by 4?", ["12, 16, 20, …, 96: a = 12, d = 4, tₙ = 96. 96 = 12 + (n − 1)4 → 4n = 88 → n = 22."], "22 numbers")
N.example("t₁₀ = 25 and t₁₈ = 41: find t₃₈ and the n for which tₙ = 99", ["a + 9d = 25 … (I); a + 17d = 41 … (II). Subtract: 8d = 16 → d = 2; a = 25 − 18 = 7.", "t₃₈ = 7 + 37 × 2 = 81.  99 = 7 + (n − 1)2 → 2n = 94 → n = 47."], "t₃₈ = 81; 99 is the 47th term")
N.h2("Practice Set 3.2 – answers")
N.table([["Q", "Answer"], ["1", "(i) a = 1, t₁ = 1, t₂ = 8, t₃ = 15, d = 7;  (ii) t₁ = 3, t₂ = 6, t₃ = 9, t₄ = 12, d = 3;  (iii) t₁ = −3, t₂ = −8, t₃ = −13, t₄ = −18, a = −3, d = −5;  (iv) a = 70, t₂ = 60, t₃ = 50, d = −10"],
         ["2", "−12, −5, 2, 9, … differences 7 → A.P.;  t₂₀ = −12 + 19 × 7 = 121"], ["3", "t₂₄ = 12 + 23 × 4 = 104"], ["4", "t₁₉ = 7 + 18 × 6 = 115"], ["5", "t₂₇ = 9 + 26 × (−5) = −121"],
         ["6", "100, 105, …, 995: 995 = 100 + (n − 1)5 → n = 180"], ["7", "t₁₁ = 16, t₂₁ = 29 → 10d = 13, d = 1.3, a = 3; t₄₁ = 3 + 40 × 1.3 = 55"], ["8", "−151 = 11 + (n − 1)(−3) → n = 55 → 55th term"],
         ["9", "12, 16, …, 248: 248 = 12 + (n − 1)4 → n = 60"], ["10", "t₁₇ − t₁₀ = 7d = 7 → d = 1"]], widths=[1.8, 15.2]); N.shade_header()
N.h1("4. Arithmetic and Geometric Progressions – The Wise Teacher")
N.para("Tara asked salary 100, 200, 300, … gold coins (an A.P., d = 100); Meera asked 10, 20, 40, 80, … (each month <b>double</b> the previous). Meera's list is not an A.P. (differences 10, 20, 40) but the <b>ratio tₙ₊₁/tₙ = 2 is constant</b> – a <b>geometric progression</b>. Early on Tara earns more, but by the 8th–9th month Meera's pay (1280, 2560) far exceeds Tara's (800, 900). A G.P. with ratio > 1 grows faster than any A.P. (This year only A.P. is studied.)")
N.figure(fig["growth"], 12.5, "Arithmetic (linear) growth versus geometric (doubling) growth.")
N.table([["Month", "1", "2", "3", "4", "5", "6", "7", "8", "9"], ["Tara", "100", "200", "300", "400", "500", "600", "700", "800", "900"], ["Meera", "10", "20", "40", "80", "160", "320", "640", "1280", "2560"]], widths=[2.2] + [1.6] * 9); N.shade_header()
N.h1("5. Sum of the First n Terms of an A.P.")
N.para("Gauss, as a schoolboy, added 1 + 2 + … + 100 by writing the numbers forwards and backwards: each pair adds to 101, there are 100 pairs, so twice the sum is 100 × 101 = 10100 and the sum is <b>5050</b>.")
N.figure(fig["gauss"], 15.5, "Gauss's pairing method.")
N.derivation("Formula for Sₙ", ["Sₙ = a + (a + d) + … + [a + (n − 2)d] + [a + (n − 1)d]", "Writing in reverse: Sₙ = [a + (n − 1)d] + [a + (n − 2)d] + … + (a + d) + a", "Adding term by term: 2Sₙ = [2a + (n − 1)d] + [2a + (n − 1)d] + … (n times) = n[2a + (n − 1)d]",
              ("eq", r"$S_n=\dfrac{n}{2}\,[\,2a+(n-1)d\,]=na+\dfrac{n(n-1)}{2}\,d$"), "Since the last term is tₙ = a + (n − 1)d:  Sₙ = n/2 (a + tₙ) = n/2 (first term + last term)."])
N.box("remember", "Which form to use", ["Know a, d, n → Sₙ = n/2 [2a + (n − 1)d].   Know first and last term and n → Sₙ = n/2 (t₁ + tₙ).   If n is not given, first find n from tₙ = a + (n − 1)d."])
N.example("Sum of the first 100 terms of 14, 16, 18, …", ["a = 14, d = 2, n = 100: S₁₀₀ = 50[28 + 198] = 50 × 226 = 11 300."], "11 300")
N.example("Sum of the first n natural numbers", ["a = 1, d = 1, tₙ = n: Sₙ = n/2 (1 + n)."], "n(n + 1)/2")
N.example("Sum of the first n even natural numbers 2, 4, …, 2n", ["Method I: n/2 (2 + 2n) = n(n + 1).  Method II: 2(1 + 2 + … + n) = 2 × n(n + 1)/2.  Method III: n/2 [4 + (n − 1)2] = n(n + 1)."], "n(n + 1)")
N.example("Sum of the first n odd natural numbers 1, 3, 5, …, (2n − 1)", ["n/2 [1 + (2n − 1)] = n/2 × 2n = n².  (Also (1 + 2 + … + 2n) − (2 + 4 + … + 2n) = n(2n + 1) − n(n + 1) = n².)"], "n²")
N.box("key", "Standard sums to remember", ["1 + 2 + … + n = n(n + 1)/2;     2 + 4 + … + 2n = n(n + 1);     1 + 3 + … + (2n − 1) = n²."])
N.example("Sum of all odd numbers from 1 to 150", ["Odd numbers 1, 3, …, 149: 149 = 1 + (n − 1)2 → n = 75.", "S₇₅ = 75/2 [2 + 74 × 2] = 75/2 × 150 = 5625  (or 75/2 (1 + 149) = 5625; also 75² = 5625)."], "5625")
N.h2("Practice Set 3.3 – answers")
N.table([["Q", "Answer"], ["1", "S₂₇ = 27/2 [12 + 26 × 3] = 27 × 45 = 1215"], ["2", "2 + 4 + … (123 terms) = 123 × 124 = 15 252"], ["3", "Even numbers between 1 and 350: 2, …, 348 (174 terms): 174 × 175 = 30 450"],
         ["4", "t₁₉ = 52, t₃₈ = 128 → 19d = 76, d = 4, a = −20; S₅₆ = 28[−40 + 220] = 5040"], ["5", "4, 8, …, 136: n = 34, S₃₄ = 17(4 + 136) = 2380"],
         ["6", "S₅₅ = 55/2 (2a + 54d) = 55(a + 27d) = 55 t₂₈ = 3300 → t₂₈ = 60"], ["7", "Terms a − d, a, a + d: 3a = 27, a = 9; (9 − d)(9)(9 + d) = 504 → 81 − d² = 56 → d = ±5: terms 4, 9, 14 (or 14, 9, 4)"],
         ["8", "a − d, a, a + d, a + 2d: 4a + 2d = 12 and 2a + 3d = 14 → a = 1, d = 4: −3, 1, 5, 9"], ["9", "t₉ = 0 → a = −8d. t₂₉ = a + 28d = 20d; t₁₉ = a + 18d = 10d. So t₂₉ = 2 t₁₉  ∎"]], widths=[1.8, 15.2]); N.shade_header()
N.h1("6. Applications of A.P.")
N.box("deriv", "Recognising an A.P. problem", ["The same amount is <b>added (or subtracted) every period</b> – production growing by a fixed number, instalments reducing by a fixed sum, savings rising by a fixed sum. Identify a, d, n; use tₙ for one particular term and Sₙ for totals."])
N.example("Mixers: 600 made in the 3rd year, 700 in the 7th year (same yearly growth). Find (i) 1st-year production (ii) 10th year (iii) total of first 7 years", ["a + 2d = 600, a + 6d = 700 → 4d = 100, d = 25, a = 550.", "(ii) t₁₀ = 550 + 9 × 25 = 775.", "(iii) S₇ = 7/2 [1100 + 150] = 4375."], "550; 775; 4375 mixers")
N.example("Ajay repays ₹3,25,000: ₹30 500 first month, then each month ₹1500 less. How many months?", ["a = 30 500, d = −1500, Sₙ = 3 25 000: n/2 [61 000 − 1500(n − 1)] = 3 25 000 → 3n² − 125n + 1300 = 0.", "(n − 20)(3n − 65) = 0 → n = 20 or 65/3 (not a natural number)."], "20 months")
N.example("Anvar saves ₹200, 250, 300, … In which month will he save ₹1000? What is the total till then?", ["a = 200, d = 50: 1000 = 200 + (n − 1)50 → n = 17.", "S₁₇ = 17/2 [400 + 800] = 10 200."], "17th month; total ₹10 200")
N.example("Spiral of 13 semicircles with radii 0.5, 1, 1.5, … cm (π = 22/7)", ["Lengths πr = π/2, π, 3π/2, …: A.P. with a = π/2, d = π/2.", "S₁₃ = 13/2 [π + 12 × π/2] = 13/2 × 7π = 13/2 × 7 × 22/7 = 143 cm."], "143 cm")
N.figure(fig["spiral"], 8.5, "The spiral of semicircles (centres A and B alternately).")
N.example("Literate persons: 4000 in 2010, increasing by 400 every year. How many in 2020?", ["a = 4000, d = 400, 2020 is the 11th year: t₁₁ = 4000 + 10 × 400 = 8000."], "8000")
N.example("Salary ₹1,80,000 in 2015 with yearly increment ₹10 000. When will it be ₹2,50,000?", ["2 50 000 = 1 80 000 + (n − 1) 10 000 → n − 1 = 7 → n = 8."], "in the 8th year (2022)")
N.h2("Practice Set 3.4 – answers")
N.table([["Q", "Working", "Answer"], ["1", "10, 11, 12, … for 366 days (2016 is a leap year): S = 183 [20 + 365]", "₹70 455"], ["2", "Total repaid 8000 + 1360 = 9360 over 12 instalments, d = −40: 6(2a − 440) = 9360 → a = 1000; last = 1000 − 11 × 40", "first ₹1000, last ₹560"],
         ["3", "5000, 7000, 9000, …: S₁₂ = 6[10 000 + 22 000]", "₹1,92,000"], ["4", "a = 20, d = 2: t₁₅ = 48; S₂₇ = 27/2 [40 + 52]", "48 seats; 1242 seats"],
         ["5", "Mon − Tue = 5 so d = −5; Wed = −30", "−20°, −25°, −30°, −35°, −40°, −45° C"], ["6", "1 + 2 + … + 25 = 25 × 26/2", "325 trees"]], widths=[1.3, 11, 4.7]); N.shade_header()
N.h1("Problem Set 3 – Answers")
N.table([["Q", "Answer"],
         ["1", "(1) B;  (2) C;  (3) B;  (4) D;  (5) B;  (6) C;  (7) C;  (8) A;  (9) A;  (10) B   (book answer key)"],
         ["2", "40"], ["3", "1, 6, 11, 16, … (a = 1, d = 5)"], ["4", "−195"],
         ["5", "9 − 2(n − 1) = 24 − 3(n − 1) → n − 1 = 15, n = 16; t₁₆ = −21"], ["6", "2a + 9d = 7, 2a + 19d = −3 → d = −1, a = 8; t₁₀ = −1"], ["7", "n/2 (−5 + 45) = 120 → n = 6; −5 + 5d = 45 → d = 10"],
         ["8", "n(n + 1)/2 = 36 → n = 8"], ["9", "Parts a − d, a, a + d: 3a = 207 → a = 69; (69 − d) × 69 = 4623 → 69 − d = 67 → d = 2: 67, 69, 71"],
         ["10", "Middle terms t₁₈, t₁₉, t₂₀: 3(a + 18d) = 225; last three: 3(a + 35d) = 429 → 17d = 68, d = 4, a = 3: 3, 7, 11, …, 147"],
         ["11", "d = b − a, n = (c − a)/d + 1 = (b + c − 2a)/(b − a); S = n(a + c)/2 = (a + c)(b + c − 2a)/2(b − a)  ∎"],
         ["12", "Sp = Sq → p/2 [2a + (p − 1)d] = q/2 [2a + (q − 1)d] → 2a(p − q) + d(p² − q² − p + q) = 0 → 2a + d(p + q − 1) = 0 (p ≠ q). Then S(p+q) = (p + q)/2 [2a + (p + q − 1)d] = 0  ∎"],
         ["13", "m·tm = n·tn → m(a + (m − 1)d) = n(a + (n − 1)d) → a(m − n) + d(m² − n² − m + n) = 0 → a + (m + n − 1)d = 0 → t(m+n) = 0  ∎"],
         ["14", "Interest 100, 200, 300, … is an A.P. (a = 100, d = 100); after 20 years t₂₀ = 100 + 19 × 100 = ₹2000"]], widths=[1.8, 15.2]); N.shade_header()
N.h1("Quick Revision")
N.table([["Item", "Formula"], ["Common difference", "d = tₙ₊₁ − tₙ"], ["nth term", "tₙ = a + (n − 1)d"], ["Sum of n terms", "Sₙ = n/2 [2a + (n − 1)d] = n/2 (a + l)"], ["Number of terms", "n = (l − a)/d + 1"], ["Natural / even / odd sums", "n(n + 1)/2;  n(n + 1);  n²"], ["Three terms in A.P.", "a − d, a, a + d  (sum 3a)"], ["Four terms", "a − 3d, a − d, a + d, a + 3d (or a − d, a, a + d, a + 2d)"], ["Link", "Sₙ − Sₙ₋₁ = tₙ"]], widths=[5, 12]); N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("The common difference of 7, 4, 1, −2, … is", ["3", "−3", "−4", "4"], "b"), ("10th term of 2, 5, 8, …", ["29", "32", "27", "30"], "a"), ("Sum of first 20 natural numbers", ["200", "210", "420", "190"], "b"), ("If a = 5, d = 3 then S₁₀ =", ["185", "95", "140", "230"], "a"),
        ("Which term of 3, 8, 13, … is 78?", ["15th", "16th", "17th", "14th"], "b"), ("Sum of the first 10 odd natural numbers", ["100", "110", "55", "90"], "a"), ("Which is NOT an A.P.?", ["2, 4, 6", "5, 5, 5", "1, 2, 4, 8", "9, 7, 5"], "c"), ("Number of terms in 4, 7, 10, …, 100", ["32", "33", "34", "31"], "c"),
        ("If tₙ = 3n − 2 then d =", ["3", "−2", "1", "5"], "a"), ("Sₙ − Sₙ₋₁ =", ["tₙ", "tₙ₊₁", "a", "d"], "a")])
N.answer_key()
N.coverage(["Practice Set 3.1", "Practice Set 3.2", "Practice Set 3.3", "Practice Set 3.4", "Problem Set 3", "common difference", "geometric progression", "Gauss", "5050", "tₙ = a + (n − 1)d", "mixers", "spiral", "Wise Teacher", "n/2 [2a + (n − 1)d]"])
out = os.path.join(ROOT, "NOTES", "A3_Ch03_Arithmetic_Progression", "A3_Ch03_Arithmetic_Progression_Notes.docx")
print(N.save(out, "Arithmetic Progression – Notes"))
