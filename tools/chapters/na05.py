"""Gurukul NOTES – Std 10 Mathematics Part 1 (Algebra), Ch 5 Probability."""
import os, sys, tempfile, itertools
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from notes import Notes
from qbank import ROOT
import na05_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
P = lambda ev, S: Fr(len(ev), len(S))
fl = lambda s: ", ".join(s)

# ---------------- verification by enumeration ----------------
two = list(itertools.product("HT", repeat=2)); three = list(itertools.product("HT", repeat=3)); dice2 = list(itertools.product(range(1, 7), repeat=2))
assert len(two) == 4 and len(three) == 8 and len(dice2) == 36 and 12 == 2 * 6
A = [s for s in two if "T" in s]; assert len(A) == 3                         # at least one tail
assert len([n for n in range(1, 51) if n % 6 == 0]) == 8 and len([n for n in range(1, 51) if int(n ** .5) ** 2 == n]) == 7
cm = ["B1", "B2", "B3", "G1", "G2"]; com = list(itertools.combinations(cm, 2))
assert len(com) == 10 and sum(any(x[0] == "G" for x in c) for c in com) == 7 and sum(c[0][0] != c[1][0] for c in com) == 6 and sum(all(x[0] == "B" for x in c) for c in com) == 3 and sum(sum(x[0] == "G" for x in c) <= 1 for c in com) == 9
pr = {2, 3, 5, 7, 11}
assert sum(a + b in pr for a, b in dice2) == 15 and sum((a + b) % 5 == 0 for a, b in dice2) == 7 and sum(a + b == 25 for a, b in dice2) == 0 and sum(a < b for a, b in dice2) == 15
# practice 5.2
assert len(list(itertools.product(range(1, 7), "HT"))) == 12 and len(list(itertools.permutations("235", 2))) == 6
assert [d for d in range(1, 32) if d % 5 == 0] == [5, 10, 15, 20, 25, 30]
b = list(itertools.combinations(["B1", "B2", "G1", "G2"], 2)); assert len(b) == 6
# practice 5.3
assert (sum(a + b in (6, 12) for a, b in dice2), sum(a + b >= 10 for a, b in dice2), sum(a == b for a, b in dice2)) == (6, 6, 6)
assert (sum(s.count("H") >= 2 for s in three), sum(s == ("T",) * 3 for s in three), sum(s[1] == "H" for s in three)) == (4, 1, 4)
nums = [10 * a + b for a in range(1, 6) for b in range(6) if a != b]
assert len(nums) == 25 and sum(n % 2 == 0 for n in nums) == 13 and sum(n % 3 == 0 for n in nums) == 9 and sum(n > 50 for n in nums) == 4
men = ["M1", "M2", "M3", "F1", "F2"]; c5 = list(itertools.combinations(men, 2))
assert (len(c5), sum(any(x[0] == "F" for x in c) for c in c5), sum(c[0][0] != c[1][0] for c in c5), sum(all(x[0] == "M" for x in c) for c in c5)) == (10, 7, 6, 3)
cd = list(itertools.product("HT", range(1, 7))); assert (sum(s[0] == "H" and s[1] % 2 == 1 for s in cd), sum(s[1] % 2 == 0 for s in cd), sum(s[0] == "T" and s[1] > 7 for s in cd)) == (3, 6, 0)
# practice 5.4
assert (P([s for s in two if "H" in s], two), P([s for s in two if "H" not in s], two)) == (Fr(3, 4), Fr(1, 4))
assert (Fr(sum(a + b >= 10 for a, b in dice2), 36), Fr(sum(a + b == 33 for a, b in dice2), 36), Fr(sum(a > b for a, b in dice2), 36)) == (Fr(1, 6), 0, Fr(5, 12))
assert (Fr(7, 15), Fr(3, 15)) == (Fr(len([n for n in range(1, 16) if n % 2 == 0]), 15), Fr(len([n for n in range(1, 16) if n % 5 == 0]), 15)) == (Fr(7, 15), Fr(1, 5))
n4 = [10 * a + b for a, b in itertools.permutations([2, 3, 5, 7, 9], 2)]; assert len(n4) == 20 and Fr(sum(n % 2 for n in n4), 20) == Fr(4, 5) and Fr(sum(n % 5 == 0 for n in n4), 20) == Fr(1, 5)
assert (Fr(4, 52), Fr(13, 52)) == (Fr(1, 13), Fr(1, 4))
# problem set 5
assert Fr(2, 6) == Fr(1, 3) and sum(all(p % d for d in range(2, p)) for p in range(2, 101)) == 25 and Fr(25, 100) == Fr(1, 4)
assert len([n for n in range(1, 41) if n % 5 == 0]) == 8 and Fr(8, 40) == Fr(1, 5) and 2 * 5 == 10
assert max(Fr(4, 5), Fr(83, 100), Fr(58, 100)) == Fr(83, 100) and Fr(1, 11) + Fr(6, 11) == Fr(7, 11) and Fr(5, 26) == Fr(len("aeiou"), 26)
assert (Fr(2, 9), Fr(3, 9), Fr(4, 9)) == (Fr(2, 9), Fr(1, 3), Fr(4, 9)) and Fr(8, 16) == Fr(1, 2) and (Fr(2, 6), Fr(1, 6)) == (Fr(1, 3), Fr(1, 6))
assert (Fr(15, 30), Fr(len([1, 4, 9, 16, 25]), 30)) == (Fr(1, 2), Fr(1, 6)) and 77 * 50 == 3850 and Fr(22, 7) * 49 == 154 and Fr(154, 3850) == Fr(1, 25)
assert (Fr(1, 8), Fr(4, 8), Fr(6, 8), Fr(8, 8)) == (Fr(1, 8), Fr(1, 2), Fr(3, 4), 1)
assert (Fr(5, 6), Fr(1, 6), Fr(6, 6), Fr(0, 6)) == (Fr(5, 6), Fr(1, 6), 1, 0)
assert (Fr(3, 9), Fr(6, 9), Fr(6, 9)) == (Fr(1, 3), Fr(2, 3), Fr(2, 3)) and "mathematics".count("m") == 2 and len("mathematics") == 11 and Fr(200 - 135, 200) == Fr(13, 40)
n15 = [10 * a + b for a in range(1, 5) for b in range(5)]
assert len(n15) == 20 and sum(all(n % d for d in range(2, n)) for n in n15) == 6 and sum(n % 4 == 0 for n in n15) == 6 and sum(n % 11 == 0 for n in n15) == 4
assert Fr(sum(a * b == 0 for a, b in itertools.product(range(6), repeat=2)), 36) == Fr(11, 36)
assert Fr(40 * 0 + 1, 40) == Fr(1, 40)

N = Notes("MATHEMATICS – I (ALGEBRA)", "Ch5", class_label="10")
N.title("Chapter 5 : Probability", "Complete notes for SSC Board  •  random experiment, sample space, events, probability of an event and all answers")
N.box("key", "Chapter at a glance", ["Random experiment → outcomes → sample space S, n(S)", "Event A = subset of S (favourable outcomes), n(A)", "<b>P(A) = n(A) / n(S)</b>,  0 ≤ P(A) ≤ 1;  P(not A) = 1 − P(A)"])
N.h1("1. Introduction – Measuring Possibility")
N.para("We often talk about possibility: ‘it will probably rain’, ‘it is impossible to defeat the team’, ‘50 – 50’, ‘I will surely get first class’. <b>Probability</b> turns such words into a number. In the opening discussion every student picks one chit from a box of 40 chits (40 plant names, one is ‘basil’). The first student and the last student have <b>the same chance</b>: 1/40. Picking early or late makes no difference.")
N.figure(fig["scale"], 15.5, "The probability scale.")
N.para("<b>Activities in the book.</b> Toss a coin once – possibilities H, T. Toss it twice – HH, HT, TH, TT. Throw a die once – the six faces 1 to 6. Each such list is a collection of all possible results of an experiment.")
N.h1("2. Random Experiment, Outcome, Equally Likely Outcomes")
N.box("def", "Random experiment", ["An experiment whose <b>all possible results are known in advance</b>, none of which can be predicted with certainty, and in which every result is equally likely. Examples: tossing a coin, throwing a die, picking a card from cards numbered 1 to 50, drawing a card from a shuffled pack."])
N.bullets(["<b>Outcome</b> – a result of the experiment. Coin: 2 outcomes (H, T); die: 6 outcomes; card from 1–50: 50 outcomes; pack of cards: 52 outcomes.", "<b>Equally likely outcomes</b> – none occurs in preference to another (a <b>fair / unbiased</b> coin or die is assumed; a die loaded to show one face more often is <b>biased</b>)."])
N.h2("The pack of 52 playing cards")
N.figure(fig["cards"], 15.5, "Composition of a pack of cards.")
N.bullets(["4 suits × 13 cards: A, 2 … 10, Jack, Queen, King. <b>Face cards</b> = King, Queen, Jack = 12 cards. 4 aces, 4 kings, 4 queens, 4 jacks. 26 red (hearts, diamonds) and 26 black (clubs, spades)."])
N.h2("Practice Set 5.1 – answers")
N.table([["Q", "Situation", "Possibilities"], ["1(1)", "8 places to visit (Ajanta, Mahabaleshwar, Lonar, Tadoba, Amboli, Raigad, Matheran, Anandwan)", "8"], ["(2)", "any day of a week", "7"], ["(3)", "a card from the pack", "52"], ["(4)", "a number from 10 to 20 (10, 11, …, 20)", "11"]], widths=[1.4, 12.6, 3]); N.shade_header()
N.para("<b>Let’s think:</b> which has the larger chance – getting 1 on a die (1/6) or a head on a coin (1/2)? The head.")
N.h1("3. Sample Space")
N.box("def", "Sample space", ["The <b>set of all possible outcomes</b> of a random experiment is the sample space, denoted by <b>S</b> or <b>Ω</b>. Each element is a <b>sample point</b>; the number of elements is <b>n(S)</b> (finite sample space)."])
N.table([["Experiment", "Sample space S", "n(S)"], ["One coin", "{H, T}", "2"], ["Two coins", "{HH, HT, TH, TT}", "4"], ["Three coins", "{HHH, HHT, HTH, THH, HTT, THT, TTH, TTT}", "8"], ["One die", "{1, 2, 3, 4, 5, 6}", "6"],
         ["Two dice", "{(1,1), (1,2), … (1,6), (2,1), … (6,6)} – ordered pairs", "36"], ["Card from 1 to 25", "{1, 2, 3, …, 25}", "25"], ["Pack of cards", "13 cards in each of 4 suits", "52"]], widths=[3.8, 10.8, 2.4]); N.shade_header()
N.box("remember", "Counting rule (pattern)", ["n coins tossed → 2ⁿ outcomes (1 coin 2, 2 coins 4, 3 coins 8).  Two dice → 6 × 6 = 36.  Coin and die → 2 × 6 = 12.", "A coin tossed twice has the same sample space as two coins tossed together; a die rolled twice, as two dice rolled together."])
N.h2("Practice Set 5.2 – answers")
N.table([["Q", "Answer"], ["1(1)", "S = {1H, 1T, 2H, 2T, 3H, 3T, 4H, 4T, 5H, 5T, 6H, 6T}, n(S) = 12"], ["1(2)", "Digits 2, 3, 5, no repetition: S = {23, 25, 32, 35, 52, 53}, n(S) = 6"], ["2", "Arrow on the disc: S = {Red, Purple, Orange, Yellow, Blue, Green}, n(S) = 6"],
         ["3", "Dates 5, 10, 15, 20, 25, 30 of March 2019 fell on Tuesday (5), Sunday (10), Friday (15), Wednesday (20), Monday (25), Saturday (30) → S = {Tuesday, Sunday, Friday, Wednesday, Monday, Saturday}, n(S) = 6"],
         ["4", "(a) 2 boys: B1B2  (b) 2 girls: G1G2  (c) one boy one girl: B1G1, B1G2, B2G1, B2G2.  S = {B1B2, B1G1, B1G2, B2G1, B2G2, G1G2}, n(S) = 6 (= 4C2)"]], widths=[1.6, 15.4]); N.shade_header()
N.h1("4. Event")
N.box("def", "Event", ["Outcomes that satisfy a given condition are <b>favourable outcomes</b>; the set of favourable outcomes is an <b>event</b> – a <b>subset of S</b>. Events are written A, B, C, … and n(A) is the number of favourable outcomes."])
N.para("Example: two coins tossed, A = at least one tail → A = {HT, TH, TT}, n(A) = 3.")
N.h2("Types of events (book: ‘for more information’)")
N.table([["Type", "Meaning", "Example (one die)"], ["Certain (sure) event", "A = S; always happens; P = 1", "number ≤ 6"], ["Impossible event", "A = ∅ (empty set); P = 0", "number 7, or sum 25 with two dice"], ["Simple (elementary) event", "one sample point", "getting 4"],
         ["Complement of A", "all outcomes of S not in A, A′ (or ‘not A’)", "A = even; A′ = odd"], ["Mutually exclusive events", "cannot occur together (A ∩ B = ∅)", "even and odd"], ["Exhaustive events", "together they make up S", "even, odd"]], widths=[4.2, 7.6, 5.2]); N.shade_header()
N.example("Two coins tossed. Events: A at least one tail (note: the book’s solution lists ‘at least one head’), B only one head, C at most one tail, D no head.", ["S = {HH, HT, TH, TT}, n(S) = 4.", "A (at least one tail) = {HT, TH, TT}, n = 3.  (The book prints A = {HH, HT, TH}, which is ‘at least one head’ – the same count, 3.)", "B (only one head) = {HT, TH}, n = 2.  C (at most one tail) = {HH, HT, TH}, n = 3.  D (no head) = {TT}, n = 1."], "n(A) = 3, n(B) = 2, n(C) = 3, n(D) = 1")
N.example("A card is drawn from 50 cards numbered 1 to 50. A: number divisible by 6; B: a perfect square.", ["S = {1, 2, …, 50}, n(S) = 50.", "A = {6, 12, 18, 24, 30, 36, 42, 48}, n(A) = 8.  B = {1, 4, 9, 16, 25, 36, 49}, n(B) = 7."], "n(A) = 8, n(B) = 7")
N.example("A committee of 2 is formed from 3 boys B1, B2, B3 and 2 girls G1, G2.", ["S = {B1B2, B1B3, B2B3, B1G1, B1G2, B2G1, B2G2, B3G1, B3G2, G1G2}, n(S) = 10.", "A (at least one girl) = 7 points – all except the 3 all-boy pairs.  B (one boy, one girl) = {B1G1, B1G2, B2G1, B2G2, B3G1, B3G2}, n = 6.", "C (boys only) = {B1B2, B1B3, B2B3}, n = 3.  D (at most one girl) = all except G1G2, n = 9."], "n(A) = 7, n(B) = 6, n(C) = 3, n(D) = 9")
N.example("Two dice are rolled. E: sum is prime; F: sum is a multiple of 5; G: sum is 25; H: first die less than second.", ["n(S) = 36.", "E: sums 2, 3, 5, 7, 11 → (1,1); (1,2), (2,1); (1,4), (2,3), (3,2), (4,1); (1,6), (2,5), (3,4), (4,3), (5,2), (6,1); (5,6), (6,5) → n(E) = 15.", "F: sums 5 and 10 → (1,4), (2,3), (3,2), (4,1), (4,6), (5,5), (6,4), n(F) = 7.", "G: maximum sum is 12, so G = ∅, n(G) = 0.  H: (1,2) … (5,6) – 5 + 4 + 3 + 2 + 1 = 15."], "n(E) = 15, n(F) = 7, n(G) = 0, n(H) = 15")
N.figure(fig["dice"], 9.5, "Two dice: the 15 points of the event ‘sum is prime’ are shaded.")
N.h2("Practice Set 5.3 – answers")
N.table([["Q", "Sample space, events"],
         ["1", "S = {1, …, 6}, n(S) = 6;  A (even) = {2, 4, 6}; B (odd) = {1, 3, 5}; C (prime) = {2, 3, 5} → each n = 3"],
         ["2", "n(S) = 36;  A (sum multiple of 6: 6 or 12) = {(1,5), (2,4), (3,3), (4,2), (5,1), (6,6)}, n = 6;  B (sum ≥ 10) = {(4,6), (5,5), (5,6), (6,4), (6,5), (6,6)}, n = 6;  C (same digit) = {(1,1), (2,2), (3,3), (4,4), (5,5), (6,6)}, n = 6"],
         ["3", "S = {HHH, HHT, HTH, THH, HTT, THT, TTH, TTT}, n = 8;  A (at least two heads) = {HHH, HHT, HTH, THH}, n = 4;  B (no head) = {TTT}, n = 1;  C (head on 2nd coin) = {HHH, HHT, THH, THT}, n = 4"],
         ["4", "Two-digit numbers from 0–5 without repetition (first digit ≠ 0): 5 × 5 = 25, S = {10, 12, 13, 14, 15, 20, 21, 23, 24, 25, 30, 31, 32, 34, 35, 40, 41, 42, 43, 45, 50, 51, 52, 53, 54};  A (even) = {10, 12, 14, 20, 24, 30, 32, 34, 40, 42, 50, 52, 54}, n = 13;  B (divisible by 3) = {12, 15, 21, 24, 30, 42, 45, 51, 54}, n = 9;  C (> 50) = {51, 52, 53, 54}, n = 4"],
         ["5", "3 men M1–M3, 2 women F1, F2: S = {M1M2, M1M3, M1F1, M1F2, M2M3, M2F1, M2F2, M3F1, M3F2, F1F2}, n = 10;  A (at least one woman) n = 7;  B (one man, one woman) n = 6;  C (no woman) = {M1M2, M1M3, M2M3}, n = 3"],
         ["6", "S = {H1, …, H6, T1, …, T6}, n = 12;  A (head and odd) = {H1, H3, H5}, n = 3;  B (head or tail, and even) = {H2, H4, H6, T2, T4, T6}, n = 6;  C (number > 7 and tail) = ∅, n = 0"]], widths=[1.2, 15.8]); N.shade_header()
N.h1("5. Probability of an Event")
N.box("key", "Classical definition", ["For a random experiment with equally likely outcomes, sample space S and event A:", "<b>P(A) = n(A) / n(S)</b>  =  (number of favourable outcomes) / (total number of outcomes)"])
N.bullets(["Expressed as a fraction, decimal or percentage (1/4 = 0.25 = 25 %).", "<b>0 ≤ P(A) ≤ 1</b>; P = 0 for an impossible event, P = 1 for a sure event. A value such as 1.5 or −0.2 can never be a probability.", "<b>Complement:</b> P(A′) = 1 − P(A), since A and A′ together make S.  (e.g. P(not red) = 1 − P(red).)", "In an experiment with n equally likely outcomes, each has probability 1/n."])
N.para("Bag with 3 white and 1 black ball: n(S) = 4, P(white) = 3/4, P(black) = 1/4 – and 3/4 + 1/4 = 1.")
N.example("One coin tossed: P(head), P(tail).", ["S = {H, T}, n(S) = 2; n(head) = 1; P = 1/2 for each."], "1/2, 1/2")
N.example("One die: P(prime), P(even).", ["S = {1, …, 6}; primes {2, 3, 5}: 3/6 = 1/2;  even {2, 4, 6}: 3/6 = 1/2."], "1/2, 1/2")
N.example("One card from a pack of 52: P(red), P(face card).", ["Red cards = 13 + 13 = 26 → 26/52 = 1/2.  Face cards = 12 → 12/52 = 3/13."], "1/2, 3/13")
N.example("Box: 5 strawberry, 6 coffee, 2 peppermint chocolates. P(coffee), P(peppermint).", ["n(S) = 5 + 6 + 2 = 13.  P(coffee) = 6/13; P(peppermint) = 2/13."], "6/13, 2/13")
N.h2("Practice Set 5.4 – answers")
N.table([["Q", "Working", "Answer"], ["1", "S = {HH, HT, TH, TT}: (1) at least one head 3; (2) no head = {TT} 1", "3/4; 1/4"], ["2", "(1) sum ≥ 10: 6 points; (2) sum 33 impossible; (3) first > second: 15 points; n(S) = 36", "1/6; 0; 5/12"],
         ["3", "(1) even numbers 2, 4, …, 14: 7; (2) multiples of 5: 5, 10, 15: 3; n(S) = 15", "7/15; 1/5"], ["4", "5 × 4 = 20 numbers; (1) odd: units digit 3, 5, 7 or 9 → 4 × 4 = 16; (2) multiple of 5: units digit 5 → 4", "4/5; 1/5"], ["5", "(1) 4 aces; (2) 13 spades; n(S) = 52", "1/13; 1/4"]], widths=[1.1, 11.4, 4.5]); N.shade_header()
N.h1("Problem Set 5 – answers")
N.table([["Q", "Working", "Answer"], ["1", "(1) 1.5 > 1 (2) {1, 2}: 2/6 (3) 25 primes up to 100: 25/100 (4) 8 multiples of 5 in 1–40: 8/40 (5) n(A) = 2, P = 1/5 → n(S) = 10", "B, B, C, A, A"],
         ["2", "4/5 = 0.80; 0.83; 58 % = 0.58", "Vasim (0.83)"], ["3", "11 players: goalkeeper 1; defenders 6", "(1) 1/11; (2) 6/11"], ["4", "vowels a, e, i, o, u out of 26", "5/26"], ["5", "9 balloons: red 2, blue 3, green 4", "2/9; 1/3; 4/9"],
         ["6", "5 + 8 + 3 = 16; blue 8", "1/2"], ["7", "Faces A, B, C, D, E, A: A on 2 faces, D on 1", "(1) 1/3; (2) 1/6"], ["8", "(1) 15 odd numbers; (2) squares 1, 4, 9, 16, 25", "1/2; 1/6"],
         ["9", "Garden 77 × 50 = 3850 m²; lake π × 7² = (22/7) × 49 = 154 m²; P = 154/3850", "1/25"], ["10", "8 equally likely numbers: (1) 8 → 1; (2) odd: 4; (3) > 2: 6; (4) < 9: all 8", "1/8; 1/2; 3/4; 1"],
         ["11", "Cards 0–5: (1) natural 1–5: 5; (2) < 1: only 0; (3) all are whole numbers; (4) > 5: none", "5/6; 1/6; 1; 0"], ["12", "3 + 3 + 3 = 9 balls: (1) red 3; (2) not red 6; (3) red or white 6", "1/3; 2/3; 2/3"],
         ["13", "‘mathematics’ has 11 letters, m occurs twice", "2/11"], ["14", "200 − 135 = 65 do not like kabaddi", "13/40"],
         ["15", "Tens digit 1–4, units digit 0–4 (repetition allowed): n(S) = 20. (1) primes 11, 13, 23, 31, 41, 43 → 6; (2) multiples of 4: 12, 20, 24, 32, 40, 44 → 6; (3) multiples of 11: 11, 22, 33, 44 → 4", "3/10; 3/10; 1/5"],
         ["16", "Die with 0–5 rolled twice, n(S) = 36; product zero if at least one digit is 0: 36 − 25 = 11", "11/36"], ["17", "Activities: fill in your own class data, e.g. P(wearing spectacles) = n(A)/n(S) and P(not wearing) = 1 − P(A)", "activity"]], widths=[1.1, 11.4, 4.5]); N.shade_header()
N.h1("Quick Revision")
N.table([["Item", "Fact"], ["Sample space", "set of all outcomes; coin 2, two coins 4, three coins 8, die 6, two dice 36, coin + die 12, cards 52"], ["Event", "subset of S satisfying a condition"], ["Probability", "P(A) = n(A)/n(S)"], ["Range", "0 ≤ P(A) ≤ 1; sure event 1; impossible event 0"], ["Complement", "P(not A) = 1 − P(A)"],
         ["Cards", "52 = 26 red + 26 black; 4 suits of 13; 12 face cards; 4 aces"], ["Two-dice favourites", "sum 7 has 6 points (most likely), sums 2 and 12 have 1 point each"], ["Equally likely", "assume a fair coin, an unbiased die, a well-shuffled pack"]], widths=[3.6, 13.4]); N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Number of outcomes when 3 coins are tossed", ["6", "8", "9", "3"], "b"), ("P(even number) when a die is rolled", ["1/6", "1/3", "1/2", "2/3"], "c"), ("Which can be a probability?", ["−0.3", "1.2", "7/5", "0.9"], "d"),
        ("P(king) from a pack of 52 cards", ["1/4", "1/13", "1/52", "4/13"], "b"), ("Two dice are rolled: n(sum is 7)", ["5", "6", "7", "8"], "b"), ("If P(E) = 0.35 then P(not E)", ["0.65", "0.35", "1.35", "0.55"], "a"),
        ("Probability of a sure event", ["0", "1/2", "1", "100"], "c"), ("Card drawn from 1 to 20: P(prime)", ["2/5", "1/2", "3/10", "7/20"], "a"), ("A bag has 3 red and 2 blue balls: P(blue)", ["3/5", "2/5", "1/2", "2/3"], "b"),
        ("n(S) for a coin and a die thrown together", ["8", "12", "36", "18"], "b")])
N.answer_key()
N.coverage(["Practice Set 5.1", "Practice Set 5.2", "Practice Set 5.3", "Practice Set 5.4", "Problem Set 5", "random experiment", "sample space", "sample point", "equally likely", "face cards", "favourable", "biased", "Omega" if False else "Ω", "complement", "mutually exclusive", "exhaustive"])
out = os.path.join(ROOT, "NOTES", "A5_Ch05_Probability", "A5_Ch05_Probability_Notes.docx")
print(N.save(out, "Probability – Notes"))
