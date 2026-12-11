from a1 import *

# F1: matchstick triangles pattern
f, ax = canvas(5.4, 1.5)
def tri_row(x0, n):
    for i in range(n):
        xb = x0 + i * 1.0
        pts_ = [(xb, 0), (xb + 1.0, 0), (xb + 0.5, 0.87)] if i % 2 == 0 else None
    # draw a strip of n triangles: bottom line + zigzag
    for k in range(n + 1): pass
def strip(x0, n):
    # n triangles of side 1 sharing sides: zigzag between y=0 and y=0.87
    xs = [x0 + 0.5 * k for k in range(n + 2)]; ys = [0 if k % 2 == 0 else 0.87 for k in range(n + 2)]
    ax.plot(xs, ys, color="#1F4E79", lw=2.4)
    for k in range(0, n + 1):
        pass
    # horizontal sticks
    for k in range(n):
        if k % 2 == 0: ax.plot([x0 + 0.5 * k, x0 + 0.5 * k + 1], [0, 0], color="#1F4E79", lw=2.4)
        else: ax.plot([x0 + 0.5 * k, x0 + 0.5 * k + 1], [0.87, 0.87], color="#1F4E79", lw=2.4)
strip(0, 1); strip(2.0, 2); strip(4.2, 3)
txt(ax, (0.5, -0.5), "1 triangle: 3 sticks", fs=8); txt(ax, (2.75, -0.5), "2 triangles: 5 sticks", fs=8); txt(ax, (5.2, -0.5), "3 triangles: 7 sticks", fs=8)
ax.set_xlim(-0.3, 7.3); ax.set_ylim(-0.9, 1.2)
f1 = save(f, "sticks")

# F2: stack of bricks, 6 rows (6,5,4,3,2,1)
f, ax = canvas(3.2, 2.6)
for r in range(6):
    n = 6 - r
    for c in range(n):
        ax.add_patch(plt.Rectangle((c * 1.0 + r * 0.0, r * 0.6), 1.0, 0.6, fc="#F8CBAD", ec=INK, lw=1.2))
txt(ax, (3.0, -0.4), "Bottom row: 6 bricks", fs=9); ax.set_xlim(-0.2, 6.2)
f2 = save(f, "bricks")

P = new("Arithmetic Progression")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The common difference of the A.P. 7, 4, 1, –2, … is ______.", ["3", "–3", "4", "–4"])
P.Q("The n<sup>th</sup> term of an A.P. with first term a and common difference d is ______.", ["a + nd", "a + (n – 1)d", "a – (n – 1)d", "nd – a"])
P.Q("The sum of the first n terms of an A.P. is S<sub>n</sub> = ______.", ["n/2 [2a + (n – 1)d]", "n [a + nd]", "n/2 [a + d]", "n (a – d)"])
P.Q("The 10<sup>th</sup> term of the A.P. 2, 5, 8, … is ______.", ["29", "30", "32", "27"])
P.Q("Which of the following is NOT an A.P.?", ["2, 4, 6, 8, …", "1, 1, 1, 1, …", "1, 2, 4, 8, …", "10, 7, 4, 1, …"])
P.Q("The sum of the first 10 natural numbers is ______.", ["45", "50", "55", "100"])
P.Q("If t<sub>n</sub> = 3n + 2, the first term of the sequence is ______.", ["2", "3", "5", "8"])
P.Q("In an A.P., if a = 3 and d = 0, then the 25<sup>th</sup> term is ______.", ["3", "25", "75", "28"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("In the A.P. 5, 9, 13, …, the first term is ______ and the common difference is ______.")
P.Q("The common difference of an A.P. is d = t<sub>n+1</sub> – ______.")
P.Q("The sum of the first n natural numbers is ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The sequence 1, 4, 9, 16, … is an arithmetic progression.")
P.Q("In an A.P., the difference between any two consecutive terms is constant.")
P.Q("If d < 0, the terms of the A.P. keep decreasing.")
P.sub("Match the pairs:")
P.Q("Match the A.P. in Column A with its common difference in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. 2, 5, 8, 11, …", "a. –3"), ("2. 10, 7, 4, 1, …", "b. 0"), ("3. 6, 6, 6, 6, …", "c. 3"), ("4. 1, 1.5, 2, 2.5, …", "d. 0.5")])
P.sub("Observe the figure and answer:")
P.Q("Triangles are formed with matchsticks as shown in the figure.", keep=True); P.picture(f1, 10.0)
P.parts(["(a) Write the number of sticks needed for 1, 2 and 3 triangles as a sequence.", "(b) Is the sequence an A.P.? If yes, write a and d."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Write the first four terms of the sequence defined by t<sub>n</sub> = 2n + 3. Is it an A.P.?",
          "Find the 20<sup>th</sup> term of the A.P. 5, 9, 13, …",
          "Which term of the A.P. 3, 8, 13, … is 78?",
          "Find the sum of the first 25 natural numbers.",
          "Find the common difference and the next two terms of the A.P. 11, 8, 5, …",
          "In an A.P., a = 7 and d = 3. Find t<sub>10</sub>.",
          "The first term of an A.P. is 6 and the common difference is 5. Find the sum of its first 10 terms.",
          "Find the 15<sup>th</sup> term of the A.P. 2, 7, 12, …",
          "Is 301 a term of the A.P. 5, 11, 17, …? Justify."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Derive the formula for the n<sup>th</sup> term of an A.P.",
          "Find the sum of the first 20 terms of the A.P. 5, 9, 13, …",
          "In an A.P., t<sub>3</sub> = 16 and t<sub>7</sub> = 28. Find the first term, the common difference and t<sub>10</sub>.",
          "Find the sum of all multiples of 4 between 1 and 100.",
          "A man saves ₹ 500 in the first month and increases his saving by ₹ 100 every month. How much does he save in 12 months?",
          "Find the sum of the first 20 odd natural numbers.",
          "Bricks are stacked in rows as shown in the figure, with 6 bricks in the bottom row and one brick less in each row above, up to 1 brick in the top row. Find the total number of bricks."]: P.Q(q)
P.picture(f2, 4.5)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Derive the formula for the sum of the first n terms of an A.P.",
          "The sum of the first n terms of an A.P. is S<sub>n</sub> = 3n<sup>2</sup> + 2n. Find the first term, the common difference and t<sub>10</sub>.",
          "The 4<sup>th</sup> term of an A.P. is 11 and the 8<sup>th</sup> term exceeds twice the 4<sup>th</sup> term by 5. Find the A.P. and the sum of its first 15 terms.",
          "A person repays a loan by paying ₹ 12,000 in the first month and increasing the instalment by ₹ 500 every month. Find the instalment in the 10th month and the total amount repaid in 10 months."]: P.Q(q)
done(P, "A1_Ch03_Arithmetic_Progression", "Arithmetic Progression")
