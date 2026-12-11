from l import *
from math import comb
n, p = 5, 0.3; q = 1 - p
pm = [comb(n, k) * p**k * q**(n - k) for k in range(n + 1)]
assert abs(sum(pm) - 1) < 1e-12 and abs(sum(k * pm[k] for k in range(n + 1)) - n * p) < 1e-12
assert abs(sum(k * k * pm[k] for k in range(n + 1)) - (n * p) ** 2 - n * p * q) < 1e-12
assert abs(pm[2] - 0.3087) < 1e-9 and abs(1 - q**n - 0.83193) < 1e-9 and abs(sum(pm[:2]) - 0.52822) < 1e-9
assert comb(6, 3) / 64 == 5 / 16 and abs(1 - 0.5**4 - 15 / 16) < 1e-12
f, ax = plt.subplots(figsize=(4.4, 2.8), dpi=200)
bars = ax.bar(range(n + 1), pm, width=0.55, color="#9DC3E6", ec="#1F4E79")
for k, v in enumerate(pm): ax.text(k, v + 0.01, f"{v:.4f}", ha="center", fontsize=7)
ax.set_xticks(range(n + 1)); ax.set_xlabel("r (number of successes)", fontsize=9); ax.set_ylabel("P(X = r)", fontsize=9); ax.set_ylim(0, 0.43); ax.tick_params(labelsize=8)
for s_ in ("top", "right"): ax.spines[s_].set_visible(False)
f1 = save(f, "binom")
P = new2("Binomial Distribution")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The probability of exactly r successes in n Bernoulli trials with the success probability p is ______.", ["<sup>n</sup>C<sub>r</sub> p<sup>r</sup> q<sup>n–r</sup>", "<sup>n</sup>C<sub>r</sub> p<sup>n–r</sup> q<sup>r</sup>", "p<sup>r</sup> q<sup>n–r</sup>", "<sup>n</sup>P<sub>r</sub> p<sup>r</sup> q<sup>n–r</sup>"])
P.Q("The mean of the binomial distribution B(n, p) is ______.", ["np", "npq", "n/p", "pq"])
P.Q("The variance of the binomial distribution B(n, p) is ______.", ["npq", "np", "n²pq", "√(npq)"])
P.Q("A coin is tossed 6 times. The probability of getting exactly 3 heads is ______.", ["5/16", "1/2", "3/8", "1/8"])
P.Q("In a Bernoulli trial, the number of possible outcomes is ______.", ["2", "3", "n", "infinite"])
P.Q("If X ~ B(4, 1/2), then P(X ≥ 1) = ______.", ["15/16", "1/16", "1/2", "7/8"])
P.Q("If X ~ B(n, p) with mean 4 and variance 3, then p = ______.", ["1/4", "3/4", "1/2", "1/3"])
P.Q("For X ~ B(n, p), the sum Σ P(X = r) over r = 0, 1, …, n equals ______.", ["1", "n", "np", "0"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("A trial with only two possible outcomes, called success and failure, is called a ______ trial.")
P.Q("In the binomial distribution B(n, p), q = ______.")
P.Q("The binomial probability P(X = r) is the (r + 1)<sup>th</sup> term of the expansion of ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("In a binomial distribution the trials are independent.")
P.Q("For the binomial distribution, the variance is always greater than the mean.")
P.Q("For X ~ B(5, 0.3), the mean is 1.5.")
P.sub("Match the pairs:")
P.Q("Match the quantities for X ~ B(5, 0.3) in Column A with their values in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. n", "a. 5"), ("2. Mean np", "b. 1.5"), ("3. Variance npq", "c. 1.05"), ("4. q", "d. 0.7")])
P.sub("Name the following:")
P.Q("The distribution that gives the number of successes in n independent Bernoulli trials.")
P.Q("The parameters of a binomial distribution.")
P.sub("Observe the figure and answer:")
P.Q("The bar chart shows the probability distribution of X ~ B(5, 0.3).", keep=True); P.picture(f1, 8.5)
P.parts(["(a) Write the values of n and p.", "(b) Which value of r has the highest probability?", "(c) Find P(X ≥ 1) from the chart (use 1 – P(X = 0))."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Define a Bernoulli trial with two examples.",
          "Write the probability mass function of the binomial distribution.",
          "A coin is tossed 6 times. Find the probability of exactly 3 heads.",
          "Find the mean and the variance of B(5, 0.3).",
          "If X ~ B(4, 1/2), find P(X ≥ 1).",
          "If the mean and the variance of a binomial distribution are 4 and 3, find n and p.",
          "Find the probability of getting at least one six in 4 throws of a die.",
          "A die is thrown 3 times. Find the probability of getting exactly two sixes.",
          "Write the conditions required for a binomial experiment."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Find the probability of getting exactly 2 successes in 5 trials with p = 0.3.",
          "Find the probability that in 5 trials with p = 0.3 there is at least one success.",
          "The probability that a bulb is defective is 0.1. Find the probability that among 5 bulbs at most 1 is defective.",
          "Derive the mean np of the binomial distribution B(n, p).",
          "A fair coin is tossed 5 times. Find the probability of getting at least 4 heads.",
          "If X ~ B(6, 1/3), find P(X = 2) and E(X).",
          "In a multiple-choice test of 5 questions each with 4 options, a student guesses all the answers. Find the probability that exactly 2 answers are correct."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Derive the variance npq of the binomial distribution.",
          "A die is thrown 4 times. Find the probability distribution of the number of sixes and its mean.",
          "In an examination, 20% of the students fail. Find the probability that out of 6 randomly selected students exactly 2 fail, and at most 1 fails.",
          "The mean and the variance of a binomial distribution are 6 and 4 respectively. Find n and p, and write the expression for P(X = 0)."]: P.Q(q)
done(P, "L2_Ch08_Binomial_Distribution", "Binomial Distribution")
