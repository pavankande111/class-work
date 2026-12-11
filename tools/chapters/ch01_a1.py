from a1 import *

# F1: graphs of x + y = 5 and x - y = 1 meeting at (3, 2)
f, ax = canvas(3.8, 3.2)
grid(ax, (0, 6), (-1, 6))
ax.plot([0, 6], [5, -1], color="#1F4E79", lw=2); ax.plot([0, 6], [-1, 5], color="#C55A11", lw=2)
ax.text(0.3, 5.3, "x + y = 5", color="#1F4E79", fontsize=9, fontweight="bold"); ax.text(3.6, 4.3, "x – y = 1", color="#C55A11", fontsize=9, fontweight="bold")
dot(ax, (3, 2), "P", (0.3, 0.3))
f1 = save(f, "graph")

# F2: rectangle with perimeter 28 (l = w + 4)
f, ax = canvas(3.6, 2.0)
ax.add_patch(plt.Rectangle((0, 0), 4.5, 2.5, fc="#FFF2CC", ec=INK, lw=1.6))
txt(ax, (2.25, -0.35), "length = x"); txt(ax, (-0.85, 1.25), "width = y"); txt(ax, (2.25, 1.25), "Perimeter = 28 cm\nx – y = 4", fs=9)
f2 = save(f, "rect")

P = new("Linear Equations in Two Variables")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The value of the determinant | 2  3 ; 4  5 | is ______.", ["–2", "2", "22", "–22"])
P.Q("For the equations a<sub>1</sub>x + b<sub>1</sub>y = c<sub>1</sub> and a<sub>2</sub>x + b<sub>2</sub>y = c<sub>2</sub>, D = ______.", ["a<sub>1</sub>b<sub>2</sub> – a<sub>2</sub>b<sub>1</sub>", "a<sub>1</sub>a<sub>2</sub> – b<sub>1</sub>b<sub>2</sub>", "c<sub>1</sub>b<sub>2</sub> – c<sub>2</sub>b<sub>1</sub>", "a<sub>1</sub>b<sub>1</sub> – a<sub>2</sub>b<sub>2</sub>"])
P.Q("In Cramer’s method, x = ______.", ["D<sub>x</sub> / D", "D<sub>y</sub> / D", "D / D<sub>x</sub>", "D<sub>x</sub> × D"])
P.Q("If D = 0 for a pair of linear equations, then the equations ______.", ["have a unique solution", "have no unique solution", "have two solutions", "are always equal"])
P.Q("The graphs of two linear equations having a unique solution ______.", ["are parallel", "coincide", "intersect at one point", "never meet"])
P.Q("The point of intersection of the graphs of x + y = 5 and x – y = 1 is ______.", ["(2, 3)", "(3, 2)", "(1, 4)", "(4, 1)"])
P.Q("The graph of the equation x = 3 is a line ______.", ["parallel to the X-axis", "parallel to the Y-axis", "passing through the origin", "inclined at 45°"])
P.Q("To solve 1/x + 1/y = 5 and 1/x – 1/y = 1 by linear equations, we substitute ______.", ["a = x, b = y", "a = 1/x, b = 1/y", "a = x<sup>2</sup>, b = y<sup>2</sup>", "a = √x, b = √y"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The solution of the equations x + y = 7 and x – y = 1 is (x, y) = ______.")
P.Q("If D<sub>x</sub> = 6, D<sub>y</sub> = 9 and D = 3, then x = ______ and y = ______.")
P.Q("The equation of the X-axis is ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("A linear equation in two variables has a unique solution.")
P.Q("The graph of the equation 2x + 3y = 6 is a straight line.")
P.Q("If D ≠ 0, the pair of equations has a unique solution.")
P.sub("Match the pairs:")
P.Q("Match the terms in Column A with their expressions in Column B for the equations 3x + 2y = 8 and x – y = 1.", keep=True)
P.table([("Column A", "Column B"), ("1. D", "a. | 8  2 ; 1  –1 | = –10"), ("2. D<sub>x</sub>", "b. | 3  2 ; 1  –1 | = –5"), ("3. D<sub>y</sub>", "c. | 3  8 ; 1  1 | = –5")], widths=[4.0, 13.0])
P.sub("Observe the figure and answer:")
P.Q("The figure shows the graphs of two linear equations.", keep=True); P.picture(f1, 6.0)
P.parts(["(a) Write the co-ordinates of the point P.", "(b) Write the solution of the pair of equations x + y = 5 and x – y = 1."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Find the value of the determinant | 5  –3 ; 2  4 |.",
          "Solve using Cramer’s method: x + y = 4 and 2x – y = 2.",
          "Solve using Cramer’s method: 3x + 2y = 8 and x – y = 1.",
          "Solve the equations by the elimination method: 2x + y = 4 and x + 2y = 5.",
          "Solve the equations 5x + 3y = 21 and 3x – y = 7 by the substitution method.",
          "Draw the graph of the equation 2x + y = 4 by finding any two points on it.",
          "Find the values of a and b if x = 2, y = 1 is the solution of ax + by = 8 and ax – by = 4.",
          "Using the substitution a = 1/x and b = 1/y, convert 1/x + 1/y = 5/6 and 1/x – 1/y = 1/6 to linear equations in a and b.",
          "Find the value of k for which the equations 3x + ky = 6 and 6x + 4y = 12 do not have a unique solution."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Solve by Cramer’s method: 2x + 3y = 3 and x – y = 4.",
          "Solve by Cramer’s method: 3x + 2y = 18 and 5x – 2y = 14.",
          "Solve graphically: x + y = 5 and x – y = 1.",
          "Solve: 1/x + 1/y = 5/6 and 1/x – 1/y = 1/6.",
          "The sum of two numbers is 25 and their difference is 7. Find the numbers.",
          "The perimeter of a rectangle is 28 cm and its length exceeds its breadth by 4 cm. Find the length and the breadth (see figure).",
          "A father is three times as old as his son. After 10 years, he will be twice as old as his son. Find their present ages."]: P.Q(q)
P.picture(f2, 5.0)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["A boat goes 30 km upstream and 44 km downstream in 10 hours. In 13 hours it can go 40 km upstream and 55 km downstream. Find the speed of the stream and the speed of the boat in still water.",
          "Solve by Cramer’s method: 4x + 3y = 17 and 3x – 5y = –9, and verify the solution by substitution.",
          "Solve graphically: 2x + y = 6 and x – y = 0, and write the co-ordinates of the points where the lines meet the axes.",
          "The sum of the digits of a two-digit number is 9. The number obtained by reversing the digits is 27 less than the original number. Find the number."]: P.Q(q)
done(P, "A1_Ch01_Linear_Equations_in_Two_Variables", "Linear Equations in Two Variables")
