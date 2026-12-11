from a1 import *

# F1: sample space of two dice -- sums, with sum = 7 highlighted
f, ax = canvas(4.4, 4.0)
ax.set_aspect("equal")
for i in range(7):
    for j in range(7):
        if i == 0 and j == 0: fc = "#D9D9D9"
        elif i == 0 or j == 0: fc = "#DDEBF7"
        elif i + j == 7: fc = "#FFE699"
        else: fc = "white"
        ax.add_patch(plt.Rectangle((j, 6 - i), 1, 1, fc=fc, ec=INK, lw=1.0))
        if i == 0 and j == 0: lab = "+"
        elif i == 0: lab = str(j)
        elif j == 0: lab = str(i)
        else: lab = str(i + j)
        ax.text(j + 0.5, 6 - i + 0.5, lab, ha="center", va="center", fontsize=10, fontweight="bold" if (i == 0 or j == 0) else "normal")
ax.set_xlim(-0.2, 7.2); ax.set_ylim(-0.2, 7.2)
txt(ax, (3.5, 7.6), "Sum of the numbers on two dice", fs=9)
f1 = save(f, "dice")

# F2: spinner with 8 equal sectors numbered 1-8
f, ax = canvas(3.0, 3.0)
for k in range(8):
    th1, th2 = k * 45, (k + 1) * 45
    ax.add_patch(Wedge((0, 0), 1.0, th1, th2, fc=["#FFF2CC", "#DDEBF7"][k % 2], ec=INK, lw=1.3))
    a = math.radians(th1 + 22.5); ax.text(0.68 * math.cos(a), 0.68 * math.sin(a), str(k + 1), ha="center", va="center", fontsize=12, fontweight="bold")
ax.annotate("", xy=(0.0, 0.0), xytext=(0.0, -0.0)); ax.set_xlim(-1.1, 1.1); ax.set_ylim(-1.1, 1.1)
f2 = save(f, "spinner")

P = new("Probability")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The probability of a sure event is ______.", ["0", "1", "1/2", "2"])
P.Q("The probability of an impossible event is ______.", ["0", "1", "1/2", "–1"])
P.Q("When a coin is tossed once, the sample space is ______.", ["{H}", "{T}", "{H, T}", "{HH, TT}"])
P.Q("The number of elements in the sample space when two dice are thrown is ______.", ["12", "18", "36", "6"])
P.Q("The probability of getting an even number when a die is thrown is ______.", ["1/6", "1/3", "1/2", "2/3"])
P.Q("A card is drawn from a pack of 52 cards. The probability that it is a king is ______.", ["1/52", "1/13", "1/4", "4/13"])
P.Q("The probability P(A) of an event A always satisfies ______.", ["P(A) > 1", "0 ≤ P(A) ≤ 1", "P(A) < 0", "P(A) ≥ 1"])
P.Q("If P(A) = 0.35, then P(not A) = ______.", ["0.35", "0.65", "1", "0"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The set of all possible outcomes of a random experiment is called the ______ space.")
P.Q("The sum of the probabilities of an event and its complement is ______.")
P.Q("The number of cards in a pack of playing cards is ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The probability of an event can be greater than 1.")
P.Q("When three coins are tossed, the sample space has 8 outcomes.")
P.Q("The probability of getting a number greater than 6 when a die is thrown is 0.")
P.sub("Match the pairs:")
P.Q("Match the experiments in Column A with the number of outcomes in the sample space in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Tossing one coin", "a. 36"), ("2. Tossing two coins", "b. 2"), ("3. Throwing one die", "c. 4"), ("4. Throwing two dice", "d. 6")])
P.sub("Observe the figure and answer:")
P.Q("The table shows the sum of the numbers on the two dice when they are thrown together.", keep=True); P.picture(f1, 6.0)
P.parts(["(a) How many outcomes are there in the sample space?", "(b) How many outcomes give the sum 7? Find the probability of getting the sum 7."])
P.Q("The spinner shown has 8 equal sectors numbered 1 to 8. It is spun once.", keep=True); P.picture(f2, 3.8)
P.parts(["(a) Write the sample space.", "(b) Find the probability that the spinner stops on a number greater than 5."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Define: (a) random experiment  (b) event.",
          "Write the sample space when two coins are tossed together.",
          "A die is thrown once. Find the probability of getting a prime number.",
          "A card is drawn at random from a pack of 52 cards. Find the probability that it is a face card.",
          "A bag contains 5 red, 3 blue and 2 green balls. One ball is drawn at random. Find the probability that it is blue.",
          "A letter is chosen at random from the word MATHEMATICS. Find the probability that it is a vowel.",
          "A number is selected at random from 1 to 25. Find the probability that it is a prime number.",
          "If P(A) = 3/7, find P(not A).",
          "Two coins are tossed. Find the probability of getting at least one head."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Three coins are tossed simultaneously. Write the sample space and find the probability of getting (i) exactly two heads (ii) at least two heads.",
          "Two dice are thrown together. Find the probability that the sum of the numbers is (i) 7 (ii) 10.",
          "A card is drawn at random from a well-shuffled pack of 52 cards. Find the probability of getting (i) a red card (ii) an ace of spades (iii) a diamond card.",
          "A box contains 4 white, 6 black and 5 yellow balls. A ball is drawn at random. Find the probability that it is (i) white (ii) not black.",
          "Two dice are thrown together. Find the probability that the product of the numbers is 12.",
          "A bag contains 12 cards numbered 1 to 12. A card is drawn. Find the probability that the number on it is (i) a multiple of 3 (ii) greater than 9.",
          "In a lottery, there are 400 tickets and only one first prize. Rahul bought 8 tickets. Find the probability that he wins the first prize."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Two dice are thrown together. Write the sample space and find the probability that (i) the sum of the numbers is 9 (ii) the sum is less than 5 (iii) both numbers are equal.",
          "A card is drawn from a pack of 52 cards. Find the probability of getting (i) a king (ii) a black face card (iii) neither a king nor a queen (iv) a club or a heart.",
          "A bag contains 20 tickets numbered 1 to 20. One ticket is drawn at random. Find the probability that the number is (i) divisible by 5 (ii) a perfect square (iii) a two-digit number.",
          "Four cards marked with A, B, C and D are placed face down. Two cards are drawn one after another without replacement. Write the sample space and find the probability that card A is drawn first."]: P.Q(q)
done(P, "A1_Ch05_Probability", "Probability")
