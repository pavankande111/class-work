from l import *
A = np.array([[2, -1, 3], [0, 4, 5], [1, -2, 6]]); assert A[1, 2] == 5 and A[2, 0] == 1 and np.trace(A) == 12 and round(np.linalg.det(A)) == 51
S = np.array([[1, 1, 1], [2, -1, 1], [1, 2, -1]]); b = np.array([6, 3, 2]); sol = np.linalg.solve(S, b); assert np.allclose(sol, [1, 2, 3]) and abs(np.linalg.det(S)) > 1e-9
M = np.array([[2, 1], [5, 3]]); assert np.allclose(np.linalg.inv(M), [[3, -1], [-5, 2]]) and round(np.linalg.det(M)) == 1
f, ax = plt.subplots(figsize=(3.6, 2.2), dpi=200); ax.axis("off"); ax.set_xlim(-1.2, 7.5); ax.set_ylim(-0.6, 4.6)
ax.text(0.2, 2.0, "A =", fontsize=14, ha="center", va="center")
ax.plot([1.1, 0.8, 0.8, 1.1], [3.8, 3.8, 0.2, 0.2], "k-", lw=1.6); ax.plot([5.3, 5.6, 5.6, 5.3], [3.8, 3.8, 0.2, 0.2], "k-", lw=1.6)
xs = [1.6, 3.2, 4.8]; ys = [3.2, 2.0, 0.8]
for i in range(3):
    for j in range(3): ax.text(xs[j], ys[i], str(A[i, j]), fontsize=13, ha="center", va="center")
ax.add_patch(Rectangle((4.3, 1.5), 1.0, 1.0, fc="none", ec="#C00000", lw=1.6)); ax.text(5.8, 2.0, "P", color="#C00000", fontsize=13, fontweight="bold", va="center")
ax.add_patch(Rectangle((1.1, 0.3), 1.0, 1.0, fc="none", ec="#1F4E79", lw=1.6)); ax.text(0.5, 0.8, "Q", color="#1F4E79", fontsize=13, fontweight="bold", va="center")
f1 = save(f, "mat")
P = new1("Matrices")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("If A is a matrix of order 3 × 2 and B is of order 2 × 4, the order of AB is ______.", ["3 × 4", "4 × 3", "3 × 2", "2 × 2"])
P.Q("If A = [[1, 2], [3, 4]], then |A| = ______.", ["–2", "2", "10", "–10"])
P.Q("A square matrix A is invertible if and only if ______.", ["|A| = 0", "|A| ≠ 0", "A is symmetric", "A is a zero matrix"])
P.Q("For a non-singular matrix A, A·adj(A) = ______.", ["|A| I", "A<sup>–1</sup>", "I", "|A|"])
P.Q("If A is a square matrix of order 3 and |A| = 4, then |adj A| = ______.", ["4", "16", "64", "12"])
P.Q("The inverse of the matrix [[2, 1], [5, 3]] is ______.", ["[[3, –1], [–5, 2]]", "[[3, 1], [5, 2]]", "[[2, –1], [–5, 3]]", "[[–3, 1], [5, –2]]"])
P.Q("Which of the following is an elementary row transformation?", ["R<sub>1</sub> ↔ R<sub>2</sub>", "C<sub>1</sub> → 2C<sub>1</sub> and R<sub>1</sub> → 3R<sub>1</sub> together", "A → A<sup>T</sup>", "A → A<sup>2</sup>"])
P.Q("The system of equations x + y = 2 and 2x + 2y = 4 has ______.", ["a unique solution", "no solution", "infinitely many solutions", "exactly two solutions"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("A square matrix whose determinant is zero is called a ______ matrix.")
P.Q("The trace of a square matrix is the sum of its ______ elements.")
P.Q("(AB)<sup>–1</sup> = ______ for two invertible matrices A and B.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Matrix multiplication is always commutative.")
P.Q("The inverse of an orthogonal matrix is its transpose.")
P.Q("The adjoint of a matrix is the transpose of its cofactor matrix.")
P.sub("Match the pairs:")
P.Q("Match the matrices in Column A with their types in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. [[1, 0], [0, 1]]", "a. Identity matrix"), ("2. [[2, 0], [0, 3]]", "b. Diagonal matrix"), ("3. [[0, 0], [0, 0]]", "c. Null (zero) matrix"), ("4. [[1, 2], [2, 5]]", "d. Symmetric matrix")])
P.sub("Name the following:")
P.Q("The matrix obtained by interchanging the rows and the columns of a given matrix.")
P.Q("The method of solving a system of equations using A<sup>–1</sup>.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows a matrix A. The elements in the boxes P and Q are marked.", keep=True); P.picture(f1, 6.5)
P.parts(["(a) Write the order of the matrix A.", "(b) Write the element in the box P (a<sub>ij</sub> with its position) and the element in box Q.", "(c) Find the trace of A."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["If A = [[1, 2], [3, 4]] and B = [[0, 1], [1, 0]], find AB and BA.",
          "Find the inverse of [[2, 1], [5, 3]] by the adjoint method.",
          "Find the adjoint of the matrix [[1, 2], [3, 4]].",
          "Apply the elementary transformation R<sub>1</sub> ↔ R<sub>2</sub> and then R<sub>2</sub> → R<sub>2</sub> – 3R<sub>1</sub> to [[1, 2], [3, 4]].",
          "If A = [[1, 2], [3, 4]], verify that A·adj A = |A| I.",
          "If A is a 3 × 3 matrix with |A| = 5, find |adj A| and |2A|.",
          "Find x if the matrix [[x, 2], [3, 6]] is singular.",
          "Write the system 2x + y = 5, 5x + 3y = 13 in the matrix form AX = B.",
          "Define symmetric and skew-symmetric matrices with one example of each."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Find the inverse of [[2, 1], [5, 3]] by the elementary row transformation method.",
          "Solve by the method of inversion: 2x + y = 5, 5x + 3y = 13.",
          "Find the adjoint of A = [[2, –1, 3], [0, 4, 5], [1, –2, 6]] and verify that A·adj A = |A| I. (|A| = 51)",
          "If A = [[1, 2], [3, 4]], show that A² – 5A – 2I = O.",
          "Show that the system x + y + z = 6, 2x – y + z = 3 and x + 2y – z = 2 has a unique solution. Find the determinant of the coefficient matrix.",
          "Find the value of k for which the system x + 2y = 3, 2x + ky = 6 has infinitely many solutions.",
          "If A and B are invertible matrices of the same order, prove that (AB)<sup>–1</sup> = B<sup>–1</sup>A<sup>–1</sup>."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Solve the system x + y + z = 6, 2x – y + z = 3, x + 2y – z = 2 by the method of reduction (row transformations).",
          "Solve the system x + y + z = 6, 2x – y + z = 3, x + 2y – z = 2 by the method of inversion.",
          "A shopkeeper sells pens and notebooks. On day 1, 2 pens and 1 notebook cost ₹ 5; on day 2, 5 pens and 3 notebooks cost ₹ 13. Using matrices, find the price of a pen and of a notebook.",
          "Find the inverse of the matrix A = [[1, 2, 3], [0, 1, 4], [5, 6, 0]] by the adjoint method. (|A| = 1)"]: P.Q(q)
done(P, "L1_Ch02_Matrices", "Matrices")
