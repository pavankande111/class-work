from l import *
from fractions import Fraction as Fr
import sympy as sp
# X = number of heads in 3 tosses of a fair coin
pm = {0: Fr(1, 8), 1: Fr(3, 8), 2: Fr(3, 8), 3: Fr(1, 8)}; assert sum(pm.values()) == 1
EX = sum(k * p for k, p in pm.items()); VarX = sum(k * k * p for k, p in pm.items()) - EX**2; assert EX == Fr(3, 2) and VarX == Fr(3, 4)
cdf = np.cumsum([float(p) for p in pm.values()]); assert abs(cdf[-1] - 1) < 1e-12 and abs(cdf[1] - 0.5) < 1e-12
# table used in the questions
tb = {1: Fr(1, 10), 2: Fr(3, 10), 3: Fr(4, 10), 4: Fr(2, 10)}; assert sum(tb.values()) == 1
m = sum(k * p for k, p in tb.items()); v = sum(k * k * p for k, p in tb.items()) - m**2; assert m == Fr(27, 10) and v == Fr(81, 100)
x = sp.symbols("x"); k = sp.symbols("k")
assert sp.solve(sp.integrate(k * x, (x, 0, 1)) - 1, k) == [2]
assert sp.integrate(2 * x * x, (x, 0, 1)) == sp.Rational(2, 3) and sp.integrate(2 * x * x**2, (x, 0, 1)) - sp.Rational(4, 9) == sp.Rational(1, 18) and sp.integrate(2 * x, (x, 0, sp.Rational(1, 2))) == sp.Rational(1, 4)
f, axs = plt.subplots(1, 2, figsize=(6.6, 2.7), dpi=200)
ks = list(pm); axs[0].bar(ks, [float(p) for p in pm.values()], width=0.5, color="#9DC3E6", ec="#1F4E79")
axs[0].set_xticks(ks); axs[0].set_yticks([0, 1 / 8, 2 / 8, 3 / 8]); axs[0].set_yticklabels(["0", "1/8", "2/8", "3/8"]); axs[0].set_xlabel("x", fontsize=9); axs[0].set_ylabel("P(X = x)", fontsize=9); axs[0].set_title("Graph A", fontsize=10, fontweight="bold")
for i, c in enumerate(cdf):
    axs[1].plot([i, i + 1] if i < 3 else [i, i + 0.9], [c, c], color="#C00000", lw=2); axs[1].plot(i, c, "o", color="#C00000", ms=4)
    if i: axs[1].plot(i, cdf[i - 1], "o", mfc="white", mec="#C00000", ms=4)
axs[1].set_xlim(-0.6, 4.2); axs[1].set_xticks(range(4)); axs[1].set_yticks([0, 0.5, 1]); axs[1].set_xlabel("x", fontsize=9); axs[1].set_ylabel("F(x) = P(X ≤ x)", fontsize=9); axs[1].set_title("Graph B", fontsize=10, fontweight="bold")
for a in axs:
    for s_ in ("top", "right"): a.spines[s_].set_visible(False)
    a.tick_params(labelsize=8)
f.tight_layout(); f1 = save(f, "pmf")
P = new2("Probability Distributions")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("For a probability mass function, the sum of all the probabilities P(X = x<sub>i</sub>) is ______.", ["1", "0", "0.5", "n"])
P.Q("The expected value of a discrete random variable X is E(X) = ______.", ["Σ x<sub>i</sub> p<sub>i</sub>", "Σ p<sub>i</sub>", "Σ x<sub>i</sub>²", "Σ x<sub>i</sub>/p<sub>i</sub>"])
P.Q("The variance of X is Var(X) = ______.", ["E(X²) – [E(X)]²", "E(X) – E(X²)", "[E(X)]²", "E(X²) + [E(X)]²"])
P.Q("If X is the number of heads in 3 tosses of a fair coin, then P(X = 0) = ______.", ["1/8", "1/2", "3/8", "1/4"])
P.Q("The value of k if P(X = x) = kx for x = 1, 2, 3, 4 is ______.", ["1/10", "1/4", "1/6", "1/5"])
P.Q("For a continuous random variable with p.d.f. f(x), ∫<sub>–∞</sub><sup>∞</sup> f(x) dx = ______.", ["1", "0", "∞", "E(X)"])
P.Q("The cumulative distribution function F(x) of a discrete random variable is ______.", ["non-decreasing", "non-increasing", "always constant", "always zero"])
P.Q("If E(X) = 3 and Var(X) = 2, then E(X²) = ______.", ["11", "9", "7", "5"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("A variable whose value is determined by the outcome of a random experiment is called a ______ variable.")
P.Q("The standard deviation of X is the ______ of its variance.")
P.Q("F(x) = P(X ≤ x) is called the ______ function of X.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("For any probability distribution, P(X = x<sub>i</sub>) ≥ 0 for all i.")
P.Q("The variance of a random variable can be negative.")
P.Q("For the p.d.f. f(x) = 2x on [0, 1], P(X < 1/2) = 1/4.")
P.sub("Match the pairs:")
P.Q("Match the quantities in Column A with their formulas in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Mean E(X)", "a. Σ x<sub>i</sub> p<sub>i</sub>"), ("2. Variance", "b. E(X²) – [E(X)]²"), ("3. C.D.F. F(x)", "c. P(X ≤ x)"), ("4. Sum of probabilities", "d. 1")])
P.sub("Name the following:")
P.Q("The function giving the probability for each value of a discrete random variable.")
P.Q("The type of random variable that takes any value in an interval.")
P.sub("Observe the figure and answer:")
P.Q("Graph A shows the probability distribution and Graph B shows the cumulative distribution of the random variable X = number of heads in three tosses of a fair coin.", keep=True); P.picture(f1, 12.5)
P.parts(["(a) Write P(X = 1) and P(X = 3) from Graph A.", "(b) Find F(1) and F(2) from Graph B.", "(c) Find E(X) and Var(X)."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["A random variable X has the distribution: x = 1, 2, 3, 4 with P(X = x) = 0.1, 0.3, k, 0.2. Find k.",
          "Find E(X) for X taking the values 1, 2, 3, 4 with probabilities 0.1, 0.3, 0.4, 0.2.",
          "Find the variance of the distribution in the previous question.",
          "A fair die is thrown once. Write the probability distribution of the number on the upper face and find E(X).",
          "Two coins are tossed. If X is the number of heads, write the probability distribution of X.",
          "Define the probability mass function of a discrete random variable with its two properties.",
          "If the p.d.f. of X is f(x) = kx for 0 ≤ x ≤ 1, find k.",
          "For f(x) = 2x, 0 ≤ x ≤ 1, find P(X < 1/2).",
          "Define the cumulative distribution function of a discrete random variable and write its two properties."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Three coins are tossed. If X is the number of heads, find the probability distribution, E(X) and Var(X).",
          "For the p.d.f. f(x) = 2x, 0 ≤ x ≤ 1, find the mean and the variance of X.",
          "A random variable X has the distribution: x = 0, 1, 2 with P(X = x) = 1/4, 1/2, 1/4. Find its c.d.f. F(x).",
          "Two dice are thrown. Find the probability distribution of the sum X of the numbers and P(X ≥ 10).",
          "Prove that Var(aX + b) = a² Var(X).",
          "A random variable X has the p.d.f. f(x) = 3x² for 0 ≤ x ≤ 1. Verify that it is a p.d.f. and find P(X > 1/2).",
          "Show that for the distribution x = 1, 2, 3, 4 with probabilities 0.1, 0.3, 0.4, 0.2 we have E(X²) = 8.1."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["A box contains 3 red and 2 black balls. Two balls are drawn without replacement. If X is the number of red balls, find the distribution of X, E(X) and Var(X).",
          "The p.d.f. of X is f(x) = kx(1 – x) for 0 ≤ x ≤ 1. Find k, E(X) and P(X ≤ 1/2).",
          "A random variable X has the c.d.f. F(0) = 1/8, F(1) = 4/8, F(2) = 7/8, F(3) = 1. Find the distribution of X and E(X).",
          "Derive the formula Var(X) = E(X²) – [E(X)]² and use it to find the variance of the number on a fair die."]: P.Q(q)
done(P, "L2_Ch07_Probability_Distributions", "Probability Distributions")
