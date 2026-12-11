from l import *
def sw(ax, x, y, name, w=0.9, closed=False):
    ax.plot([x, x + 0.15], [y, y], color=INK, lw=1.6)
    ax.plot([x + w - 0.15, x + w], [y, y], color=INK, lw=1.6)
    ax.plot(x + 0.15, y, "o", color=INK, ms=3); ax.plot(x + w - 0.15, y, "o", color=INK, ms=3)
    ax.plot([x + 0.15, x + w - 0.15 - 0.1], [y, y + 0.35], color=INK, lw=1.6)
    ax.text(x + w / 2, y - 0.3, name, fontsize=11, ha="center", va="center", fontweight="bold")
def wire(ax, pts): ax.plot([p[0] for p in pts], [p[1] for p in pts], color=INK, lw=1.6)
def frame(ax, x0, x1, ytop, ybot, bx, lx):
    # battery on left, lamp on right, return wire at ybot
    wire(ax, [(x0, 0), (bx, 0)]); wire(ax, [(bx + 0.25, 0), (x0 + 0.7, 0)])
    ax.plot([bx, bx], [-0.35, 0.35], color=INK, lw=3); ax.plot([bx + 0.25, bx + 0.25], [-0.2, 0.2], color=INK, lw=1.6)
f, axs = plt.subplots(1, 2, figsize=(7.4, 2.6), dpi=200)
for a in axs: a.set_aspect("equal"); a.axis("off")
# Circuit A: (p AND q) OR r  -- p,q in series on the upper branch, r on the lower branch
a = axs[0]
wire(a, [(0, 0), (0.5, 0)]); wire(a, [(0.5, 0.8), (0.5, -0.8)])
wire(a, [(0.5, 0.8), (0.7, 0.8)]); sw(a, 0.7, 0.8, "p"); wire(a, [(1.6, 0.8), (1.9, 0.8)]); sw(a, 1.9, 0.8, "q"); wire(a, [(2.8, 0.8), (3.2, 0.8)])
wire(a, [(0.5, -0.8), (1.5, -0.8)]); sw(a, 1.5, -0.8, "r"); wire(a, [(2.4, -0.8), (3.2, -0.8)])
wire(a, [(3.2, 0.8), (3.2, -0.8)]); wire(a, [(3.2, 0), (3.8, 0)])
a.add_patch(Circle((4.1, 0), 0.3, fc="#FFF2CC", ec=INK, lw=1.4)); a.plot([3.9, 4.3], [-0.2, 0.2], color=INK, lw=1); a.plot([3.9, 4.3], [0.2, -0.2], color=INK, lw=1)
wire(a, [(4.4, 0), (4.8, 0), (4.8, -1.7), (-0.4, -1.7), (-0.4, 0), (-0.2, 0)])
a.plot([-0.2, -0.2], [-0.35, 0.35], color=INK, lw=3); a.plot([0, 0], [-0.2, 0.2], color=INK, lw=1.6)
a.text(2.2, -2.15, "Circuit A", fontsize=11, fontweight="bold", color="#C00000", ha="center"); a.set_xlim(-0.8, 5.2); a.set_ylim(-2.4, 1.5)
# Circuit B: p AND (q OR p')
a = axs[1]
wire(a, [(0, 0), (0.3, 0)]); sw(a, 0.3, 0, "p"); wire(a, [(1.2, 0), (1.5, 0)])
wire(a, [(1.5, 0.8), (1.5, -0.8)]); wire(a, [(1.5, 0.8), (1.8, 0.8)]); sw(a, 1.8, 0.8, "q"); wire(a, [(2.7, 0.8), (3.0, 0.8)])
wire(a, [(1.5, -0.8), (1.8, -0.8)]); sw(a, 1.8, -0.8, "p′"); wire(a, [(2.7, -0.8), (3.0, -0.8)])
wire(a, [(3.0, 0.8), (3.0, -0.8)]); wire(a, [(3.0, 0), (3.6, 0)])
a.add_patch(Circle((3.9, 0), 0.3, fc="#FFF2CC", ec=INK, lw=1.4)); a.plot([3.7, 4.1], [-0.2, 0.2], color=INK, lw=1); a.plot([3.7, 4.1], [0.2, -0.2], color=INK, lw=1)
wire(a, [(4.2, 0), (4.6, 0), (4.6, -1.7), (-0.6, -1.7), (-0.6, 0), (-0.2, 0)]); wire(a, [(-0.2, 0), (0, 0)])
a.plot([-0.2, -0.2], [-0.35, 0.35], color=INK, lw=3); a.plot([-0.05, -0.05], [-0.2, 0.2], color=INK, lw=1.6)
a.text(2.0, -2.15, "Circuit B", fontsize=11, fontweight="bold", color="#C00000", ha="center"); a.set_xlim(-1.0, 5.0); a.set_ylim(-2.4, 1.5)
f.tight_layout(); f1 = save(f, "circ")

P = new1("Mathematical Logic")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("Which of the following is a statement?", ["Open the door.", "x + 3 = 5", "The Sun rises in the east.", "Is 5 a prime number?"])
P.Q("The negation of p ∨ q is ______.", ["~p ∨ ~q", "~p ∧ ~q", "p ∧ q", "~p ∨ q"])
P.Q("The statement p → q is false only when ______.", ["p is true and q is false", "p is false and q is true", "both p and q are false", "both p and q are true"])
P.Q("The statement pattern p ∧ ~p is a ______.", ["tautology", "contradiction", "contingency", "none of these"])
P.Q("The converse of the statement p → q is ______.", ["q → p", "~p → ~q", "~q → ~p", "p → ~q"])
P.Q("The negation of the statement “All students are intelligent” is ______.", ["No student is intelligent", "Some students are not intelligent", "All students are not intelligent", "Some students are intelligent"])
P.Q("The dual of the statement p ∨ (q ∧ t) is ______.", ["p ∧ (q ∨ c)", "p ∨ (q ∧ c)", "~p ∧ (~q ∨ c)", "p ∧ (q ∨ t)"])
P.Q("Which of the following is a tautology?", ["p ∧ q", "p ∨ ~p", "p → ~p", "p ↔ ~p"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The symbol ‘∀’ is called the ______ quantifier.")
P.Q("The negation of the statement ∃ x ∈ A, p(x) is ______.")
P.Q("The inverse of the statement p → q is ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The statement “2 + 3 = 7” is a statement with truth value T.")
P.Q("The statements p → q and ~q → ~p are logically equivalent.")
P.Q("The negation of p ↔ q is (p ∧ ~q) ∨ (q ∧ ~p).")
P.sub("Match the pairs:")
P.Q("Match the statements in Column A with their symbolic forms in Column B. (p: It rains, q: It is cold)", keep=True)
P.table([("Column A", "Column B"), ("1. It rains and it is cold.", "a. p ∧ q"), ("2. It rains or it is cold.", "b. p ∨ q"), ("3. If it rains then it is cold.", "c. p → q"), ("4. It does not rain.", "d. ~p")])
P.sub("Name the following:")
P.Q("A statement pattern that is always true, whatever the truth values of its components.")
P.Q("The statement pattern in which the final column of the truth table has both T and F.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows two switching circuits A and B. The switch p′ is open when p is closed and closed when p is open.", keep=True); P.picture(f1, 13.5)
P.parts(["(a) Write the symbolic form of the logical statement for circuit A.", "(b) Write the symbolic form for circuit B and simplify it using the laws of logic.", "(c) In circuit A, the switches p and q are open and r is closed. Will the lamp glow?"])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Write the truth values of: (a) 5 is a prime number and 8 is an even number.  (b) 2 + 3 = 6 or 7 is an odd number.",
          "Write the negation of: “It is raining and the sun is shining.”",
          "Construct the truth table for ~p ∨ q.",
          "Write the converse, inverse and contrapositive of: “If a number is divisible by 4, then it is divisible by 2.”",
          "Using the truth table, show that p → q ≡ ~p ∨ q.",
          "Write the negation of the quantified statement: “∀ x ∈ N, x + 3 > 5.”",
          "Write the dual of: (p ∧ q) ∨ t.",
          "State whether p ∨ ~p is a tautology or a contradiction. Justify.",
          "Express the statement “If the triangle is equilateral, then it is isosceles” in symbolic form using suitable letters."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Construct the truth table of (p → q) ∧ (q → p) and identify the statement pattern.",
          "Using the truth table, prove that ~(p ∧ q) ≡ ~p ∨ ~q (De Morgan’s law).",
          "Show that the statement pattern (p ∧ q) → p is a tautology.",
          "Examine whether the statement pattern (p → q) ↔ (~q → ~p) is a tautology, contradiction or contingency.",
          "Using the laws of logic, simplify (p ∨ q) ∧ (~p ∨ q) and write the result.",
          "Write the negation of (a) ∃ x ∈ R, x² < 0  (b) ∀ x ∈ N, x + 1 > 1.",
          "Draw the switching circuit for the statement pattern (p ∧ q) ∨ (~p ∧ ~q)."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Construct the truth table for the statement pattern (p ∧ ~q) ↔ (p → q). Is it a contradiction?",
          "Using the laws of logic, show that p ∧ (q ∨ ~p) ≡ p ∧ q and draw the switching circuits for both sides.",
          "Using the truth table, prove the distributive law p ∧ (q ∨ r) ≡ (p ∧ q) ∨ (p ∧ r).",
          "Write the negation of the statement “If it rains, then the match is cancelled” and write its contrapositive. Show that the contrapositive is equivalent to the original statement."]: P.Q(q)
done(P, "L1_Ch01_Mathematical_Logic", "Mathematical Logic")
