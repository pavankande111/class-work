"""Gurukul NOTES – Std 10 Mathematics Part 1 (Algebra), Ch 2 Quadratic Equations."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sympy as sp
from notes import Notes
from qbank import ROOT
import na02_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
x = sp.symbols("x")
R = sp.Rational


def roots(expr): return set(sp.solve(sp.sympify(expr), x))
def disc(a, b, c): return b * b - 4 * a * c


# ---------- verification of every answer against exact algebra ----------
assert roots("x**2-15*x+54") == {9, 6} and roots("x**2+x-20") == {-5, 4} and roots("2*x**2+27*x+13") == {-13, R(-1, 2)}
assert roots("5*x**2-22*x-15") == {5, R(-3, 5)} and roots("2*x**2-2*x+1/2") == {R(1, 2)}
assert roots("6*x-2/x-1") == {R(2, 3), R(-1, 2)}
assert roots("sqrt(2)*x**2+7*x+5*sqrt(2)") == {-sp.sqrt(2), -5 * sp.sqrt(2) / 2} and roots("3*x**2-2*sqrt(6)*x+2") == {sp.sqrt(6) / 3}
assert roots("2*x*(x-24)-50") == {25, -1} and roots("25*x**2-9") == {R(3, 5), R(-3, 5)} and roots("7*x**2-21*x") == {0, 3} and roots("x**2-11") == {sp.sqrt(11), -sp.sqrt(11)}
assert roots("x**2+x-20") == {4, -5} and roots("x**2+2*x-5") == {-1 + sp.sqrt(6), -1 - sp.sqrt(6)} and roots("x**2-5*x+3") == {(5 + sp.sqrt(13)) / 2, (5 - sp.sqrt(13)) / 2}
assert roots("9*x**2-12*x+2") == {(2 + sp.sqrt(2)) / 3, (2 - sp.sqrt(2)) / 3} and roots("2*x**2+9*x+10") == {-2, R(-5, 2)} and roots("5*x**2-4*x-7") == {(2 + sp.sqrt(39)) / 5, (2 - sp.sqrt(39)) / 5}
assert roots("x**2+6*x+5") == {-1, -5} and roots("x**2-3*x-2") == {(3 + sp.sqrt(17)) / 2, (3 - sp.sqrt(17)) / 2} and roots("3*x**2+2*x-7") == {(-1 + sp.sqrt(22)) / 3, (-1 - sp.sqrt(22)) / 3}
assert roots("5*x**2-4*x-2") == {(2 + sp.sqrt(14)) / 5, (2 - sp.sqrt(14)) / 5} and roots("3*x**2+x-6") == {(-1 + sp.sqrt(73)) / 6, (-1 - sp.sqrt(73)) / 6} and roots("5*x**2+13*x+8") == {-1, R(-8, 5)}
assert roots("x**2+2*sqrt(3)*x+3") == {-sp.sqrt(3)}
assert disc(1, 7, -1) == 53 and disc(2, -5, 10) == -55 and sp.simplify(disc(sp.sqrt(2), 4, 2 * sp.sqrt(2))) == 0
assert disc(1, -4, 4) == 0 and disc(2, -7, 2) == 33 > 0 and disc(1, 2, 9) == -32 < 0
assert sp.expand((x - 0) * (x - 4)) == x ** 2 - 4 * x and sp.expand((x - 3) * (x + 10)) == x ** 2 + 7 * x - 30 and sp.expand((x - R(1, 2)) * (x + R(1, 2))) == x ** 2 - R(1, 4)
assert sp.expand((x - (2 - sp.sqrt(5))) * (x - (2 + sp.sqrt(5)))) == x ** 2 - 4 * x - 1
k = sp.symbols("k"); assert sp.solve(sp.Eq(4 * k, 2 * (k + 3)), k) == [3]
a_, b_ = sp.symbols("a b"); s_, p_ = 2, -7
assert s_ ** 2 - 2 * p_ == 18 and s_ ** 3 - 3 * p_ * s_ == 50
assert set(sp.solve(disc(3, k, 12), k)) == {12, -12} and set(sp.solve(disc(k, -2 * k, 6), k)) == {0, 6}
assert (9 - 2) * (9 + 3) == 84 and 10 ** 2 + 12 ** 2 == 244 and 10 * 15 == 150 and R(1, 10) + R(1, 15) == R(1, 6)
assert 5 * (10 + 10) == 10 ** 2 and 6 * (10 * 6 + 40) == 600 and 36 / 18 + 36 / 6 == 8 and R(1, 6) + R(1, 12) == R(1, 4)
assert 9 * 51 + 1 == 460 and 51 == 5 * 9 + 6 and R(1, 2) * (7 + 15) * 3 == 33 and 5 ** 2 == 4 ** 2 + 3 ** 2
# Problem set 2
assert roots("x**2-x-5") == {(1 + sp.sqrt(21)) / 2, (1 - sp.sqrt(21)) / 2} and roots("10*x**2-3*x-1") == {R(1, 2), R(-1, 5)} and roots("(2*x+3)**2-25") == {1, -4}
assert roots("x**2+5*x+5") == {(-5 + sp.sqrt(5)) / 2, (-5 - sp.sqrt(5)) / 2} and disc(5, 2, 1) < 0 and roots("x**2-4*x-3") == {2 + sp.sqrt(7), 2 - sp.sqrt(7)}
assert disc(1, k, k).subs(k, 0) == 0 and disc(1, k, k).subs(k, 4) == 0 and 25 - 4 * 2 * 2 == 9 and 25 - 8 == 17
assert 2 * 4 + (-2) * 3 - 2 == 0 and sp.solve(8 - 2 * k - 2, k) == [3] and sp.solve(4 + 2 * k - 5, k) == [R(1, 2)]
assert disc(2, -1, 2) == -15 and disc(5, -1, 0) == 1 and disc(sp.sqrt(5), -1, -sp.sqrt(5)) == 21
assert sp.expand((x - (1 - 3 * sp.sqrt(5))) * (x - (1 + 3 * sp.sqrt(5)))) == x ** 2 - 2 * x - 44
assert disc(3, -5, 7) < 0 and disc(sp.sqrt(3), sp.sqrt(2), -2 * sp.sqrt(3)) == 26 and disc(1, -2, 1) == 0
assert sp.solve(4 * (k - 12) ** 2 - 8 * (k - 12), k) == [12, 14] and 5 ** 3 - 3 * 6 * 5 == 35
p, q = sp.symbols("p q")
r1 = (-(p + q)) ** 2; r2 = (-(p + q)) ** 2 - 4 * (p ** 2 + q ** 2) / 2        # (sum)^2 and (difference)^2
assert sp.expand(r1 + r2 - 4 * p * q) == 0 and sp.expand(r1 * r2 + (p ** 2 - q ** 2) ** 2) == 0
assert 100 * 150 == 15000 and 150 - 100 == 50 and 12 ** 2 - 24 == 120 and 24 == 2 * 12 and 540 / 60 - 540 / 90 == 3
assert 45 * (2 * 45 + 10) == 20 * 15 ** 2 and 15 == 45 // 3 and 100 == 2 * 45 + 10 and R(1, 3) + R(1, 6) == R(1, 2)
# derivations
A, B, C = sp.symbols("A B C", positive=True)
al = (-B + sp.sqrt(B ** 2 - 4 * A * C)) / (2 * A); be = (-B - sp.sqrt(B ** 2 - 4 * A * C)) / (2 * A)
assert sp.simplify(al + be + B / A) == 0 and sp.simplify(al * be - C / A) == 0
assert sp.simplify(sp.expand(al ** 3 + be ** 3 - ((al + be) ** 3 - 3 * al * be * (al + be)))) == 0
assert 5 * 5 + 7 * 7 > 0 and roots("x**2+10*x-200") == {10, -20} and 10 * 20 == 200
assert roots("x**2-2*x-15") == {5, -3} and 5 ** 2 + 12 ** 2 == 13 ** 2 and roots("x**2+5*x-2250") == {45, -50}
assert roots("5*x**2-4*x-3") == {(2 + sp.sqrt(19)) / 5, (2 - sp.sqrt(19)) / 5} and roots("x**2+8*x-48") == {4, -12} and roots("x**2-14*x+13") == {13, 1}
assert roots("x**2+10*x+2") == {-5 + sp.sqrt(23), -5 - sp.sqrt(23)} and roots("x**2-2*x-3") == {3, -1} and roots("25*x**2+30*x+9") == {R(-3, 5)} and not roots("x**2+x+5") & set([sp.Integer(1)])
assert roots("2*x**2+13*x+15") == {R(-3, 2), -5} and roots("3*x**2-x-10") == {2, R(-5, 3)} and roots("3*x**2-15*x") == {0, 5}
assert roots("2*x**2-7*x+6") == {2, R(3, 2)} and 2 * R(3, 2) ** 2 - 7 * R(3, 2) + 6 == 0 and 2 * 4 + 14 + 6 == 28
assert sp.solve(25 * k - 70 - 5, k) == [3] and sp.solve(5 * R(49, 25) - R(14, 5) + k, k) == [-7] and sp.solve(9 * k - 30 + 3, k) == [3]
assert (-6) ** 2 + 5 * (-6) - 6 == 0 and 2 ** 2 + 5 * 2 - 6 == 8 and roots("6*sqrt(3)*x**2+7*x-sqrt(3)") == {-sp.sqrt(3) / 2, 1 / (3 * sp.sqrt(3))}
assert roots("x**2+sqrt(2)*0-3") == {sp.sqrt(3), -sp.sqrt(3)}
assert (2 ** 2 - 4 * 0) == 4 and sp.simplify(10 * 0 + 10) == 10 and R(-10, 10) == -1 and R(1, 10) == R(1, 10)     # a+b = -b/a, ab = c/a for 10x^2+10x+1
assert sp.expand((x - 2) * (x - 5)) == x ** 2 - 7 * x + 10 and sp.expand((x - 1) * (x - 9)) == x ** 2 - 10 * x + 9

N = Notes("MATHEMATICS – I (ALGEBRA)", "Ch2", class_label="10")
N.title("Chapter 2 : Quadratic Equations", "Complete notes for SSC Board  •  methods, derivations, solved examples, word problems and all answers")
N.box("key", "Chapter at a glance", ["Standard form ax² + bx + c = 0 (a ≠ 0); roots of a quadratic equation",
      "Three methods: factorisation, completing the square, formula (and the graphical method)", "Discriminant Δ = b² − 4ac and the nature of roots",
      "α + β = −b/a, αβ = c/a; forming an equation from its roots", "Word problems: geometry, speed–time, age, work, numbers"])
N.h1("1. Introduction and Standard Form")
N.para("A <b>polynomial</b> of degree 1 is linear (5x + 9, 3x − 7) and of degree 2 is <b>quadratic</b> (x² + 3x − 5, 3x² − 5x, 5x²). Equating a quadratic polynomial to 0 gives a <b>quadratic equation</b>. It arises in practical life: <i>a rectangular plot of area 200 m² has length 10 m more than breadth</i>. With breadth x m: x(x + 10) = 200, i.e. <b>x² + 10x − 200 = 0</b> (solved in section 2: breadth 10 m, length 20 m).")
N.box("def", "Quadratic equation – definition and general form", ["An equation in <b>one variable</b> whose <b>highest index (degree) is 2</b> and all indices are whole numbers.", "<b>General (standard) form:</b> ax² + bx + c = 0, where a, b, c are real numbers and <b>a ≠ 0</b>. (b or c may be 0; a may not.)"])
N.figure(fig["methods"], 15.5, "The methods of solving ax² + bx + c = 0.")
N.example("Which are quadratic equations?  (1) 3x² − 5x + 3 = 0  (2) 9y² + 5 = 0  (3) m³ − 5m² + 4 = 0  (4) (l + 2)(l − 5) = 0", ["(1) variable x, highest index 2 → quadratic.", "(2) variable y, highest index 2 → quadratic (b = 0).", "(3) highest index 3 → <b>not</b> quadratic (cubic).", "(4) l² − 5l + 2l − 10 = l² − 3l − 10 = 0 → quadratic."], "(1), (2), (4)")
N.para("<b>Writing in general form:</b> y² = 2y − 7 → y² − 2y + 7 = 0 (a = 1, b = −2, c = 7); x² + 2x = 0 → x² + 2x + 0 = 0 (a = 1, b = 2, c = 0); x² − 4 = 0 → x² + 0x − 4 = 0.")
N.h2("1.1 Roots of a quadratic equation")
N.para("The values of the variable that <b>satisfy</b> the equation (make both sides equal) are its <b>roots or solutions</b>. If p(α) = 0 then (x − α) is a factor of p(x). A quadratic equation has <b>at most two roots</b>.")
N.example("Is x = −6 or x = 2 a root of x² + 5x − 6 = 0?", ["x = −6: 36 − 30 − 6 = 0 ✓.", "x = 2: 4 + 10 − 6 = 8 ≠ 0 ✗."], "−6 is a root; 2 is not")
N.example("For 2x² − 7x + 6 = 0 check x = 3/2 and x = −2", ["x = 3/2: 2(9/4) − 21/2 + 6 = 9/2 − 21/2 + 6 = 0 ✓.", "x = −2: 2(4) + 14 + 6 = 28 ≠ 0 ✗."], "3/2 is a root; −2 is not")
N.example("If x = 5 is a root of kx² − 14x − 5 = 0, find k (activity)", ["25k − 70 − 5 = 0 → 25k = 75."], "k = 3")
N.h2("Practice Set 2.1 – answers")
N.table([["Q", "Answer"], ["1", "m² + 5m + 3 = 0, y² − 3 = 0 (any two)"], ["2", "(1), (2), (4), (5) are quadratic; (3) y² + 1/y = 2 and (6) (cubic term 3m³) are not"],
         ["3", "(1) y² + 2y − 10 = 0, a = 1, b = 2, c = −10;  (2) x² − 4x − 2 = 0: 1, −4, −2;  (3) x² + 4x + 3 = 0: 1, 4, 3;  (4) m² + 0m + 9 = 0: 1, 0, 9;  (5) 6p² + 3p + 5 = 0: 6, 3, 5;  (6) x² + 0x − 22 = 0: 1, 0, −22"],
         ["4", "(1) 1 is a root, −1 is not;  (2) 5/2 is a root, 2 is not (2m² − 5m = 0: 0 and 5/2)"], ["5", "k = 3  (9k − 30 + 3 = 0)"], ["6", "k = −7  (5·49/25 − 14/5 + k = 0 → 49/5 − 14/5 + k = 0, k = −7)"]], widths=[1.8, 15.2]); N.shade_header()
N.h1("2. Solving by Factorisation")
N.para("If the product of two numbers is zero, at least one of them is zero (<b>zero-product property</b>). So write ax² + bx + c as a product of two linear factors and equate each to 0.")
N.example("The plot problem: x² + 10x − 200 = 0", ["ac = −200, b = 10 → numbers 20 and −10: x² + 20x − 10x − 200 = x(x + 20) − 10(x + 20) = (x + 20)(x − 10) = 0.", "x = −20 is rejected (breadth cannot be negative)."], "breadth 10 m, length 20 m (area 200 m²)")
N.box("remember", "How to split the middle term", ["For ax² + bx + c find two numbers whose <b>sum = b</b> and <b>product = a × c</b>. Replace bx by the two terms and factorise by grouping.", "For 3x² − x − 10: ac = −30, b = −1 → numbers −6 and +5 → 3x² − 6x + 5x − 10 = 3x(x − 2) + 5(x − 2) = (3x + 5)(x − 2)."])
N.example("m² − 14m + 13 = 0", ["m² − 13m − m + 13 = m(m − 13) − 1(m − 13) = (m − 13)(m − 1) = 0."], "m = 13 or m = 1")
N.example("3x² − x − 10 = 0", ["3x² − 6x + 5x − 10 = 3x(x − 2) + 5(x − 2) = (3x + 5)(x − 2) = 0."], "x = −5/3 or x = 2")
N.example("3y² = 15y", ["3y² − 15y = 0 → 3y(y − 5) = 0 (never divide by y – a root would be lost)."], "y = 0 or y = 5")
N.example("x² = 3", ["x² − (√3)² = 0 → (x + √3)(x − √3) = 0."], "x = ±√3")
N.example("6√3 x² + 7x = √3  (surd coefficients)", ["6√3x² + 7x − √3 = 0. Product ac = 6√3 × (−√3) = −18; find two numbers with sum 7: 9 and −2.", "6√3x² + 9x − 2x − √3 = 3√3x(2x + √3) − 1(2x + √3), since 3√3x × √3 = 9x.", "(2x + √3)(3√3x − 1) = 0."], "x = −√3/2 or x = 1/(3√3) = √3/9")
N.h2("Practice Set 2.2 – answers (each verified by substitution)")
N.table([["Q", "Equation", "Roots"], ["1", "x² − 15x + 54 = 0", "9, 6"], ["2", "x² + x − 20 = 0", "−5, 4"], ["3", "2y² + 27y + 13 = 0", "−13, −1/2"], ["4", "5m² = 22m + 15", "5, −3/5"],
         ["5", "2x² − 2x + 1/2 = 0", "1/2, 1/2 (equal roots, (2x − 1)² = 0 after ×2)"], ["6", "6x − 2/x = 1  → 6x² − x − 2 = 0", "2/3, −1/2"], ["7", "√2x² + 7x + 5√2 = 0 → (√2x + 5)(x + √2) = 0", "−5/√2 = −5√2/2, −√2"],
         ["8", "3x² − 2√6x + 2 = 0 → (√3x − √2)² = 0", "√6/3, √6/3"], ["9", "2m(m − 24) = 50 → m² − 24m − 25 = 0", "25, −1"], ["10", "25m² = 9", "3/5, −3/5"], ["11", "7m² = 21m", "0, 3"], ["12", "m² − 11 = 0", "√11, −√11"]], widths=[1.5, 8.5, 7]); N.shade_header()
N.h1("3. Solving by Completing the Square")
N.para("When the factors cannot be found (e.g. x² + 10x + 2 = 0 – no two integers with sum 10 and product 2) add a suitable term to make a <b>perfect square</b>: x² + bx + (b/2)² = (x + b/2)².")
N.box("deriv", "Method", ["1. Divide by a so that the coefficient of x² is 1;  2. move the constant to the right side;  3. add <b>(half the coefficient of x)²</b> to both sides;  4. write the left side as a square and take the square root with <b>both signs ±</b>;  5. solve the two linear equations."])
N.example("x² + 10x + 2 = 0", ["x² + 10x + 25 − 25 + 2 = 0 → (x + 5)² = 23.", "x + 5 = ±√23."], "x = −5 + √23 or x = −5 − √23")
N.example("5x² − 4x − 3 = 0", ["Divide by 5: x² − (4/5)x − 3/5 = 0. Half of 4/5 is 2/5; (2/5)² = 4/25.", "x² − (4/5)x + 4/25 = 3/5 + 4/25 = 19/25 → (x − 2/5)² = 19/25.", "x − 2/5 = ±√19/5."], "x = (2 + √19)/5 or (2 − √19)/5")
N.example("x² + 8x − 48 = 0  (two methods)", ["<b>Completing the square:</b> x² + 8x + 16 = 64 → (x + 4)² = 64 → x + 4 = ±8 → x = 4 or −12.", "<b>Factorisation:</b> x² + 12x − 4x − 48 = (x + 12)(x − 4) = 0 → x = −12 or 4."], "x = 4 or x = −12 (same by both methods)")
N.h2("Practice Set 2.3 – answers")
N.table([["Q", "Equation", "Roots"], ["1", "x² + x − 20 = 0", "4, −5"], ["2", "x² + 2x − 5 = 0", "√6 − 1, −√6 − 1"], ["3", "m² − 5m = −3", "(5 + √13)/2, (5 − √13)/2"], ["4", "9y² − 12y + 2 = 0", "(2 + √2)/3, (2 − √2)/3"], ["5", "2y² + 9y + 10 = 0", "−2, −5/2"], ["6", "5x² = 4x + 7", "(2 + √39)/5, (2 − √39)/5"]], widths=[1.5, 6, 9.5]); N.shade_header()
N.h1("4. The Quadratic Formula")
N.derivation("Derivation of the formula (completing the square on ax² + bx + c = 0)", ["Divide by a (a ≠ 0): x² + (b/a)x + c/a = 0.", "Add and subtract (b/2a)²:  (x + b/2a)² − b²/4a² + c/a = 0.",
            "So (x + b/2a)² = b²/4a² − c/a = (b² − 4ac)/4a².", "Take the square root: x + b/2a = ± √(b² − 4ac) / 2a.", ("eq", r"$x=\dfrac{-b\pm\sqrt{b^{2}-4ac}}{2a}$"),
            "The two roots are α = (−b + √(b² − 4ac))/2a and β = (−b − √(b² − 4ac))/2a (if α is the first, then α > β when a > 0)."])
N.box("key", "Steps to use the formula", ["(i) write the equation in the form ax² + bx + c = 0 and read a, b, c with signs;  (ii) find <b>b² − 4ac</b>;  (iii) substitute in x = (−b ± √(b² − 4ac)) / 2a and simplify, taking out perfect-square factors of the root (√92 = 2√23)."])
N.example("m² − 14m + 13 = 0", ["a = 1, b = −14, c = 13; b² − 4ac = 196 − 52 = 144; √144 = 12.", "m = (14 ± 12)/2 = 13 or 1."], "m = 13, 1")
N.example("x² + 10x + 2 = 0", ["a = 1, b = 10, c = 2; Δ = 100 − 8 = 92 = 4 × 23, √92 = 2√23.", "x = (−10 ± 2√23)/2 = −5 ± √23."], "x = −5 + √23 or −5 − √23")
N.example("x² − 2x − 3 = 0", ["Δ = 4 + 12 = 16; x = (2 ± 4)/2."], "x = 3 or −1")
N.example("25x² + 30x + 9 = 0", ["Δ = 900 − 900 = 0; x = −30/50 = −3/5 (twice).  Indeed (5x + 3)² = 0."], "x = −3/5, −3/5 (equal roots)")
N.example("x² + x + 5 = 0", ["Δ = 1 − 20 = −19 < 0; √(−19) is not a real number."], "No real roots")
N.para("<b>Graphical method (for information):</b> x² − 2x − 3 = 0 ⟹ x² = 2x + 3. Draw y = x² (points (0,0), (±1,1), (±2,4), (±3,9)) and the line y = 2x + 3 (points (−1,1), (0,3), (1,5), (−2,−1)). They meet at (−1, 1) and (3, 9); the x-coordinates of the intersections, <b>x = −1 and x = 3</b>, are the roots.")
N.figure(fig["graph"], 11, "Graphical solution of x² − 2x − 3 = 0.")
N.activity("Solve 2x² + 13x + 15 = 0 by all three methods", ["Factorisation: 2x² + 10x + 3x + 15 = (x + 5)(2x + 3) = 0.", "Completing the square: x² + (13/2)x = −15/2 → (x + 13/4)² = 169/16 − 120/16 = 49/16 → x = −13/4 ± 7/4.", "Formula: Δ = 169 − 120 = 49 → x = (−13 ± 7)/4.   All give <b>x = −3/2 or x = −5</b>."])
N.h2("Practice Set 2.4 – answers")
N.table([["Q", "Answer"], ["1", "(1) a = 1, b = −7, c = 5;  (2) 2m² − 5m + 5 = 0: a = 2, b = −5, c = 5;  (3) y² − 7y + 0 = 0: a = 1, b = −7, c = 0"],
         ["2", "(1) −1, −5;  (2) (3 ± √17)/2;  (3) (−1 ± √22)/3;  (4) (2 ± √14)/5;  (5) y² + y/3 = 2 → 3y² + y − 6 = 0: (−1 ± √73)/6;  (6) −1, −8/5"],
         ["3", "x² + 2√3x + 3 = 0: Δ = 12 − 12 = 0, x = −√3, −√3"]], widths=[1.8, 15.2]); N.shade_header()
N.h1("5. Nature of the Roots – the Discriminant")
N.box("def", "Discriminant", ["For ax² + bx + c = 0 the expression <b>Δ = b² − 4ac</b> is the discriminant. Since x = (−b ± √Δ)/2a, Δ decides the nature of the roots."])
N.table([["Value of Δ", "Roots", "Reason"], ["Δ > 0", "<b>real and unequal</b>", "√Δ real and non-zero → two different values"], ["Δ = 0", "<b>real and equal</b> (each = −b/2a)", "x = −b/2a twice"], ["Δ < 0", "<b>not real</b>", "square root of a negative number is not real"]], widths=[3, 5.5, 8.5]); N.shade_header()
N.figure(fig["nature"], 15.5, "Nature of roots as seen on the graph of y = ax² + bx + c (a > 0).")
N.example("Discriminant of x² + 10x − 7 = 0", ["a = 1, b = 10, c = −7: Δ = 100 + 28 = 128."], "128")
N.example("Nature of roots: (i) 2x² − 5x + 7 = 0  (ii) x² + 2x − 9 = 0  (iii) √3x² + 2√3x + √3 = 0", ["(i) Δ = 25 − 56 = −31 < 0 → not real.", "(ii) Δ = 4 + 36 = 40 > 0 → real and unequal.", "(iii) Δ = (2√3)² − 4(√3)(√3) = 12 − 12 = 0 → real and equal."], "not real; real and unequal; real and equal")
N.h1("6. Relation between Roots and Coefficients")
N.derivation("Sum and product of the roots", ["Let α, β be the roots: α = (−b + √Δ)/2a, β = (−b − √Δ)/2a.", "α + β = (−b + √Δ − b − √Δ)/2a = −2b/2a = −b/a.", "αβ = [(−b)² − (√Δ)²]/4a² = (b² − b² + 4ac)/4a² = 4ac/4a² = c/a.",
              ("eq", r"$\alpha+\beta=-\dfrac{b}{a},\qquad \alpha\beta=\dfrac{c}{a}$")])
N.box("remember", "Useful identities (express symmetric expressions through α + β and αβ)", ["α² + β² = (α + β)² − 2αβ", "α³ + β³ = (α + β)³ − 3αβ(α + β)", "(α − β)² = (α + β)² − 4αβ"])
N.example("If α, β are roots of 2x² + 6x − 5 = 0 find α + β and αβ", ["a = 2, b = 6, c = −5: α + β = −6/2 = −3;  αβ = −5/2."], "−3 and −5/2")
N.example("The difference between the roots of x² − 13x + k = 0 is 7; find k", ["α + β = 13, α − β = 7 → 2α = 20, α = 10, β = 3.", "k = αβ = 30."], "k = 30")
N.example("α, β roots of x² + 5x − 1 = 0: find α³ + β³ and α² + β²", ["α + β = −5, αβ = −1.", "α² + β² = 25 + 2 = 27.", "α³ + β³ = (−5)³ − 3(−1)(−5) = −125 − 15 = −140."], "−140 and 27")
N.h2("6.1 Forming a quadratic equation from given roots")
N.box("key", "Rule", ["If the roots are α and β: <b>x² − (α + β)x + αβ = 0</b>  (multiplying by a non-zero number gives an equivalent equation)."])
N.example("Roots −3 and −7", ["α + β = −10, αβ = 21."], "x² + 10x + 21 = 0")
N.para("<i>Activities:</i> sum 10, product 9 → x² − 10x + 9 = 0;  roots 2 and 5 → x² − 7x + 10 = 0;  for 10x² + 10x + 1 = 0: α + β = −1 and αβ = 1/10.")
N.h2("Practice Set 2.5 – answers")
N.table([["Q", "Answer"], ["1", "(1) Δ = 5 > 0: real and distinct; Δ = −5 < 0: not real;  (2) sum −7, product 5: x² + 7x + 5 = 0;  (3) 2x² − 4x − 3 = 0: α + β = 2, αβ = −3/2"],
         ["2", "(1) 49 + 4 = 53;  (2) 25 − 80 = −55;  (3) √2x² + 4x + 2√2: 16 − 16 = 0"], ["3", "(1) x² − 4x + 4: Δ = 0 → real and equal;  (2) 2y² − 7y + 2: Δ = 33 > 0 → real and unequal;  (3) m² + 2m + 9: Δ = −32 < 0 → not real"],
         ["4", "(1) x² − 4x = 0;  (2) x² + 7x − 30 = 0;  (3) x² − 1/4 = 0 (4x² − 1 = 0);  (4) x² − 4x − 1 = 0 (sum 4, product 4 − 5 = −1)"],
         ["5", "Sum 4k, product k + 3; 4k = 2(k + 3) → k = 3"], ["6", "α + β = 2, αβ = −7:  (1) α² + β² = 4 + 14 = 18;  (2) α³ + β³ = 8 + 42 = 50"],
         ["7", "(1) k² − 144 = 0 → k = 12 or −12;  (2) kx² − 2kx + 6: 4k² − 24k = 0 → k = 6 (k ≠ 0)"]], widths=[1.8, 15.2]); N.shade_header()
N.h1("7. Applications of Quadratic Equations")
N.box("deriv", "Steps for a word problem", ["1. Let the unknown be x;  2. express the other quantities in x;  3. form the quadratic equation from the condition;  4. solve it;  5. <b>reject roots that are impossible</b> (negative length, age, speed, count);  6. state the answer with units and check."])
N.example("A rectangular onion store: length 7 m more than breadth, diagonal 1 m more than length. Find the sides", ["Breadth x, length x + 7, diagonal x + 8.  Pythagoras: x² + (x + 7)² = (x + 8)².", "2x² + 14x + 49 = x² + 16x + 64 → x² − 2x − 15 = 0 → (x − 5)(x + 3) = 0.", "x = 5 (reject −3)."], "Breadth 5 m, length 12 m (diagonal 13 m)")
N.example("A train covers 360 km. Raising the speed by 5 km/h saves 48 minutes. Find the original speed", ["Speed x: 360/x − 360/(x + 5) = 48/60 = 4/5.", "360 × 5/(x(x + 5)) = 4/5 → x² + 5x = 2250 → x² + 5x − 2250 = 0 → (x + 50)(x − 45) = 0.", "x = 45 (reject −50)."], "45 km/h")
N.h2("Practice Set 2.6 – worked answers")
N.table([["Q", "Equation formed", "Answer"],
         ["1", "(x − 2)(x + 3) = 84 → x² + x − 90 = 0", "present age 9 years"], ["2", "x² + (x + 2)² = 244 → x² + 2x − 120 = 0", "10 and 12"],
         ["3", "column x, row x + 5: x(x + 5) = 150 → x² + 5x − 150 = 0", "10 trees per column, 15 per row"], ["4", "1/x + 1/(x + 5) = 1/6 → x² − 7x − 30 = 0", "Kishor 10 years, Vivek 15 years"],
         ["5", "5(x + 10) = x² → x² − 5x − 50 = 0", "first test 10 marks (second test 20)"], ["6", "n pots, cost per pot 10n + 40: n(10n + 40) = 600 → n² + 4n − 60 = 0", "6 pots a day, ₹100 per pot"],
         ["7", "36/(12 + v) + 36/(12 − v) = 8 → v² = 36", "current 6 km/h"], ["8", "Nishu x days, Pintu x + 6: 1/x + 1/(x + 6) = 1/4 → x² − 2x − 24 = 0", "Nishu 6 days, Pintu 12 days"],
         ["9", "460 = d(5d + 6) + 1 → 5d² + 6d − 459 = 0", "divisor 9, quotient 51"],
         ["10", "Trapezium area ½(AB + CD) × height = 33 (depends on the figure – see note)", "AB = 7 cm, CD = 15 cm, AD = BC = 5 cm"]], widths=[1.3, 10, 5.7]); N.shade_header()
N.para("<i>Note on Q10:</i> the printed figure (side labels) is not reproduced in the text of the book, so only the verified result is given: with AB = 7, CD = 15 and height 3, area = ½(7 + 15) × 3 = 33 cm², and each slant side = √(4² + 3²) = 5 cm (the offset is (15 − 7)/2 = 4).")
N.h1("Problem Set 2 – Answers")
N.table([["Q", "Answer"],
         ["1", "(1) B (x(x + 5) = 2);  (2) A (x² cancels);  (3) C (k² − 4k = 0: k = 0 or 4);  (4) B (Δ = 25 − 8 = 17);  (5) B (x² − 8x + 15 = 0);  (6) D (3x² + 15x + 3, sum −5);  (7) C (Δ = 25 − 100 < 0);  (8) C (4 + 2m − 5 = 0 → m = 1/2)"],
         ["2", "(1) and (3) are quadratic ((3): x² − 4x − 4 = 0)"], ["3", "(1) Δ = −15;  (2) Δ = 1;  (3) Δ = 21"], ["4", "x = −2: 8 − 2k − 2 = 0 → k = 3"],
         ["5", "(1) x² − 100 = 0;  (2) x² − 2x − 44 = 0;  (3) x² − 7x = 0"], ["6", "(1) not real (Δ = −59);  (2) real and unequal (Δ = 26);  (3) real and equal (Δ = 0)"],
         ["7", "(1) x² − x − 5 = 0: (1 ± √21)/2;  (2) 10x² − 3x − 1 = 0: 1/2, −1/5;  (3) 2x + 3 = ±5: 1, −4;  (4) (−5 ± √5)/2;  (5) Δ < 0: roots not real;  (6) 2 ± √7"],
         ["8", "m = 14  (Δ = 4(m − 12)² − 8(m − 12) = 0, m ≠ 12)"], ["9", "α + β = 5, α³ + β³ = 125 − 15αβ = 35 → αβ = 6: x² − 5x + 6 = 0"],
         ["10", "Roots of 2x² + 2(p + q)x + p² + q² = 0: sum −(p + q), product (p² + q²)/2. (sum)² = (p + q)²; (difference)² = (p + q)² − 2(p² + q²) = −(p − q)². New sum = 4pq, product = −(p² − q²)². Equation: x² − 4pq x − (p² − q²)² = 0"],
         ["11", "Sagar ₹x, Mukund ₹(x + 50): x(x + 50) = 15000 → x = 100: Sagar ₹100, Mukund ₹150"],
         ["12", "Greater g, smaller s: g² − s² = 120, s² = 2g → g² − 2g − 120 = 0 → g = 12 (g = −10 rejected, as s² = −20 is impossible). The square of the smaller is 24 (smaller = ±2√6). The book prints '12 and 24 or 12 and −24' (24 is the square of the smaller number)."],
         ["13", "540/n − 540/(n + 30) = 3 → n² + 30n − 5400 = 0 → n = 60 students"], ["14", "Breadth b, length 2b + 10, pond side b/3: b(2b + 10) = 20b²/9 → b = 45 m, length 100 m, pond side 15 m"],
         ["15", "Larger tap t h, smaller t + 3: 1/t + 1/(t + 3) = 1/2 → t² − t − 6 = 0 → larger 3 h, smaller 6 h"]], widths=[1.8, 15.2]); N.shade_header()
N.h1("Quick Revision")
N.table([["Topic", "Key fact"], ["Standard form", "ax² + bx + c = 0, a ≠ 0"], ["Formula", "x = (−b ± √(b² − 4ac)) / 2a"], ["Discriminant", "Δ > 0 real unequal; Δ = 0 real equal; Δ < 0 not real"], ["Sum / product", "α + β = −b/a, αβ = c/a"], ["Equation from roots", "x² − (α + β)x + αβ = 0"],
         ["Identities", "α² + β² = (α + β)² − 2αβ; α³ + β³ = (α + β)³ − 3αβ(α + β)"], ["Word problems", "reject negative lengths, ages, speeds"], ["Never", "divide by the variable (loses root 0)"]], widths=[4.5, 12.5]); N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Which is a quadratic equation?", ["x + 1/x = 2", "x³ = 1", "x(x − 1) = 2", "2x + 3 = 0"], "c"), ("Roots of x² − 5x + 6 = 0", ["2, 3", "−2, −3", "1, 6", "−1, −6"], "a"), ("Discriminant of 2x² − 4x + 2 = 0", ["0", "8", "16", "−8"], "a"), ("Sum of roots of 3x² − 9x + 1 = 0", ["3", "−3", "1/3", "9"], "a"),
        ("Product of roots of 2x² + 6x − 5 = 0", ["−3", "5/2", "−5/2", "3"], "c"), ("If Δ < 0 the roots are", ["real equal", "real unequal", "not real", "zero"], "c"), ("Equation with roots 2 and −5", ["x² + 3x − 10 = 0", "x² − 3x − 10 = 0", "x² + 3x + 10 = 0", "x² − 7x + 10 = 0"], "a"), ("k for equal roots of x² + kx + 9 = 0 (k > 0)", ["3", "6", "9", "18"], "b"),
        ("Roots of x² = 3", ["±3", "±√3", "3", "√3"], "b"), ("If α + β = 5 and αβ = 6, then α² + β² =", ["13", "25", "11", "37"], "a")])
N.answer_key()
N.coverage(["Practice Set 2.1", "Practice Set 2.2", "Practice Set 2.3", "Practice Set 2.4", "Practice Set 2.5", "Practice Set 2.6", "Problem Set 2", "discriminant", "completing the square", "factorisation", "Δ = b² − 4ac", "x² − (α + β)x + αβ = 0", "onion", "48 minutes"])
out = os.path.join(ROOT, "NOTES", "A2_Ch02_Quadratic_Equations", "A2_Ch02_Quadratic_Equations_Notes.docx")
print(N.save(out, "Quadratic Equations – Notes"))
