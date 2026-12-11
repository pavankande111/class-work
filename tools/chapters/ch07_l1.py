from l import *
import itertools
def lp_vertices(cons, obj, sense):
    """cons: list of (a, b, c, '<=' or '>=') with x,y>=0; brute-force corner-point evaluation."""
    lines = [(a, b, c) for a, b, c, _ in cons] + [(1, 0, 0), (0, 1, 0)]
    pts = []
    for (a1, b1, c1), (a2, b2, c2) in itertools.combinations(lines, 2):
        d = a1 * b2 - a2 * b1
        if abs(d) < 1e-12: continue
        x = (c1 * b2 - c2 * b1) / d; y = (a1 * c2 - a2 * c1) / d
        if x < -1e-9 or y < -1e-9: continue
        if all((a * x + b * y <= c + 1e-9) if s == "<=" else (a * x + b * y >= c - 1e-9) for a, b, c, s in cons): pts.append((round(x, 9), round(y, 9)))
    pts = sorted(set(pts)); vals = {p: obj[0] * p[0] + obj[1] * p[1] for p in pts}
    best = (max if sense == "max" else min)(vals.values()); return pts, vals, best
pts, vals, best = lp_vertices([(1, 1, 5, "<="), (1, 2, 8, "<=")], (3, 4), "max")
assert set(pts) == {(0, 0), (5, 0), (2, 3), (0, 4)} and best == 18 and vals[(2, 3)] == 18
pts2, vals2, best2 = lp_vertices([(1, 1, 4, ">="), (1, 3, 6, ">=")], (2, 3), "min"); assert best2 == 9 and vals2[(3, 1)] == 9
pts3, vals3, best3 = lp_vertices([(2, 1, 10, "<="), (1, 1, 7, "<=")], (30, 20), "max"); assert best3 == 170 and vals3[(3, 4)] == 170
f, ax = canvas(4.2, 3.6)
axes(ax, (0, 9), (0, 6), grid=True)
ax.add_patch(Polygon([(0, 0), (5, 0), (2, 3), (0, 4)], fc="#9DC3E6", ec="none", alpha=0.6, zorder=1))
ax.plot([0, 5.6], [5.6, -0.6], color="#C00000", lw=1.8); ax.plot([0, 8.4], [4.2, -0.2], color="#1F4E79", lw=1.8)
txt(ax, (5.7, 0.6), "L₁", fs=12, color="#C00000", fontweight="bold"); txt(ax, (8.0, 0.55), "L₂", fs=12, color="#1F4E79", fontweight="bold")
for p, n, off in [((0, 0), "O", (-0.4, -0.35)), ((5, 0), "P", (0.0, -0.45)), ((2, 3), "Q", (0.4, 0.35)), ((0, 4), "R", (-0.4, 0.1))]: dot(ax, p, n, off=off, c="#222")
for x in range(1, 9): ax.text(x, -0.4, str(x), ha="center", va="center", fontsize=7)
for y in range(1, 6): ax.text(-0.35, y, str(y), ha="center", va="center", fontsize=7)
ax.set_xlim(-1.0, 9.9); ax.set_ylim(-1.0, 6.9)
f1 = save(f, "lpp")
P = new1("Linear Programming")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The feasible region of an LPP is ______.", ["the set of points satisfying all the constraints", "the set of points satisfying the objective function", "always bounded", "always empty"])
P.Q("The optimal value of the objective function of an LPP occurs at ______ of the feasible region.", ["a corner point (vertex)", "the centre", "the origin only", "any interior point"])
P.Q("The constraints x ≥ 0 and y ≥ 0 are called ______ constraints.", ["non-negativity", "structural", "objective", "feasibility"])
P.Q("The region represented by the inequation x + y ≤ 5 lies ______.", ["on the side of the line containing the origin", "on the side not containing the origin", "above the X-axis", "only on the line"])
P.Q("The point of intersection of the lines x + y = 5 and x + 2y = 8 is ______.", ["(2, 3)", "(3, 2)", "(5, 0)", "(0, 4)"])
P.Q("A feasible region which can be enclosed within a circle is called ______.", ["bounded", "unbounded", "convex only", "infeasible"])
P.Q("An LPP with the objective function Z = ax + by is solved by the ______ method graphically.", ["corner point", "elimination", "substitution", "matrix inversion"])
P.Q("If the feasible region is empty, the LPP has ______.", ["no feasible solution", "a unique solution", "infinitely many solutions", "a maximum only"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The function to be maximised or minimised in an LPP is called the ______ function.")
P.Q("A set in which the line segment joining any two points of the set lies entirely in the set is called a ______ set.")
P.Q("The solution of an LPP that optimises the objective function is called the ______ solution.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The feasible region of an LPP is always a convex set.")
P.Q("The region x + y ≥ 4 contains the origin.")
P.Q("The maximum of the objective function over a bounded feasible region occurs at an interior point.")
P.sub("Match the pairs:")
P.Q("Match the terms in Column A with their meanings in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Objective function", "a. The function to be optimised"), ("2. Constraints", "b. The inequations restricting the variables"), ("3. Feasible solution", "c. A point satisfying all the constraints"), ("4. Optimal solution", "d. A feasible point giving the best value of Z")])
P.sub("Name the following:")
P.Q("The region common to the graphs of all the constraints of an LPP.")
P.Q("The constraints x ≥ 0, y ≥ 0 in an LPP.")
P.sub("Observe the figure and answer:")
P.Q("The shaded region OPQR is the feasible region of an LPP with the constraints x + y ≤ 5, x + 2y ≤ 8, x ≥ 0, y ≥ 0. The lines L₁ and L₂ are the boundary lines.", keep=True); P.picture(f1, 7.0)
P.parts(["(a) Write the coordinates of the vertices O, P, Q and R.", "(b) Which of the lines L₁ and L₂ passes through P(5, 0)?", "(c) Find the maximum value of Z = 3x + 4y over the region and the point where it occurs."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Draw the graph of the inequation 2x + 3y ≤ 6.",
          "Draw the graph of the inequations x + y ≥ 4, x ≥ 0 and y ≥ 0 and shade the region.",
          "Define: (a) feasible region  (b) objective function.",
          "Find the corner points of the region defined by x + y ≤ 5, x + 2y ≤ 8, x ≥ 0, y ≥ 0.",
          "Find the value of Z = 3x + 4y at the points (0, 0), (5, 0), (2, 3) and (0, 4).",
          "State the fundamental theorem of linear programming in brief.",
          "Write the constraints for: a factory makes x tables and y chairs; each table needs 2 hours and each chair needs 1 hour of carpentry, and 10 hours are available.",
          "What is the meaning of a bounded and an unbounded feasible region? Give one example of each.",
          "Why is the origin a corner point of the feasible region of x + y ≤ 5, x ≥ 0, y ≥ 0?"]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Maximise Z = 3x + 4y subject to x + y ≤ 5, x + 2y ≤ 8, x ≥ 0, y ≥ 0.",
          "Minimise Z = 2x + 3y subject to x + y ≥ 4, x + 3y ≥ 6, x ≥ 0, y ≥ 0.",
          "A carpenter makes tables and chairs. A table gives a profit of ₹ 30 and a chair ₹ 20. A table needs 2 hours and a chair needs 1 hour of work; at most 10 hours are available and at most 7 items can be made. Formulate the LPP.",
          "Find the maximum value of Z = 5x + 3y subject to x + y ≤ 4, x ≤ 3, x ≥ 0, y ≥ 0.",
          "Solve graphically: maximise Z = x + y subject to x + 2y ≤ 8, x ≤ 4, y ≤ 3, x ≥ 0, y ≥ 0.",
          "Show that the feasible region defined by x + y ≤ 5, x + 2y ≤ 8, x, y ≥ 0 is a convex set.",
          "Explain the steps of solving an LPP graphically."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Solve the carpenter’s problem graphically: maximise Z = 30x + 20y subject to 2x + y ≤ 10, x + y ≤ 7, x ≥ 0, y ≥ 0.",
          "A diet requires at least 8 units of vitamin A and 10 units of vitamin B. Food I costs ₹ 4 per unit and contains 2 units of A and 1 unit of B; food II costs ₹ 3 per unit and contains 1 unit of A and 2 units of B. Formulate the LPP to minimise the cost.",
          "A company makes two types of toys, A and B. A needs 5 minutes for cutting and 10 minutes for assembling; B needs 8 minutes for cutting and 8 minutes for assembling. There are 3 hours for cutting and 4 hours for assembling per day. The profits are ₹ 50 on A and ₹ 60 on B. Formulate the LPP to maximise the profit.",
          "Minimise Z = 2x + 3y subject to x + y ≥ 4, x + 3y ≥ 6, x ≥ 0, y ≥ 0, and show that the feasible region is unbounded."]: P.Q(q)
done(P, "L1_Ch07_Linear_Programming", "Linear Programming")
