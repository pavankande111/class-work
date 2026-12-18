"""Gurukul NOTES – Std 10 Mathematics Part 1 (Algebra), Ch 6 Statistics."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from notes import Notes
from qbank import ROOT
import na06_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

def cls(*e): return [(e[i], e[i + 1]) for i in range(len(e) - 1)]
def cm(c): return [Fr(str(a)) + (Fr(str(b)) - Fr(str(a))) / 2 for a, b in c]
def mean(c, f): return sum(x * y for x, y in zip(cm(c), f)) / sum(f)
def med(c, f):
    N = Fr(sum(f), 2); cf = 0
    for (a, b), fi in zip(c, f):
        if cf + fi >= N: return Fr(str(a)) + (N - cf) / fi * (Fr(str(b)) - Fr(str(a)))
        cf += fi
def mode(c, f):
    i = max(range(len(f)), key=lambda k: f[k]); f0 = f[i - 1] if i else 0; f2 = f[i + 1] if i < len(f) - 1 else 0; a, b = c[i]
    return Fr(str(a)) + Fr(f[i] - f0, 2 * f[i] - f0 - f2) * (Fr(str(b)) - Fr(str(a)))
def ok(v, x, e=0.006): return abs(float(v) - x) < e

# ---------------- verification ----------------
assert sum(x * f for x, f in zip([17, 22, 27, 32, 37], [10, 15, 12, 8, 5])) == 1265 and [x * f for x, f in zip([17, 22, 27, 32, 37], [10, 15, 12, 8, 5])] == [170, 330, 324, 256, 185]
assert Fr(1265, 50) == Fr(253, 10)
assert ok(mean(cls(0, 20, 40, 60, 80, 100), [3, 7, 15, 20, 5]), 56.8) and ok(mean(cls(24, 28, 32, 36, 40, 44), [4, 5, 7, 8, 6]), 34.9333)
assert mean(cls(1000, 1500, 2000, 2500, 3000), [15, 20, 35, 30]) == 2150 and ok(mean(cls(200, 240, 280, 320, 360, 400), [5, 10, 15, 12, 8]), 306.4)
assert mean(cls(800, 1200, 1600, 2000, 2400, 2800, 3200), [3, 15, 20, 25, 30, 7]) == 2140 and mean(cls(0, 1000, 1500, 2000, 3000), [6, 24, 18, 2]) == 1390
assert Fr(40 + 42 + 43 + 45 + 47 + 48, 6) == Fr(265, 6) and 40 + Fr(25, 6) == Fr(265, 6) and 43 + Fr(7, 6) == Fr(265, 6)
# practice 6.1
assert ok(mean(cls(0, 2, 4, 6, 8, 10), [7, 18, 12, 10, 3]), 4.36) and ok(mean(cls(300, 400, 500, 600, 700, 800), [80, 110, 120, 70, 40]), 521.43)
assert ok(mean(cls(1, 2, 3, 4, 5, 6), [17, 13, 10, 7, 3]), 2.82) and mean(cls(25, 30, 35, 40, 45, 50), [20, 25, 15, 10, 10]) == Fr(565, 16) and ok(Fr(565, 16) * 1000, 35312.5)
assert mean(cls(0, 500, 1000, 1500, 2000, 2500), [35, 28, 32, 15, 10]) == Fr(987.5) and ok(mean(cls(1000, 2000, 3000, 4000, 5000), [25, 45, 50, 30]), 3066.67)
# step deviation check for Q5: A = 1250, g = 500
f5 = [35, 28, 32, 15, 10]; u5 = [-2, -1, 0, 1, 2]; assert sum(a * b for a, b in zip(f5, u5)) == -63
assert 1250 + Fr(sum(a * b for a, b in zip(f5, u5)), 120) * 500 == Fr(987.5)
# medians
assert ok(med([(199.5, 209.5), (209.5, 219.5), (219.5, 229.5), (229.5, 239.5), (239.5, 249.5)], [4, 14, 26, 10, 6]), 224.1154) and Fr(30 - 18, 26) * 10 + Fr(439, 2) == med([(199.5, 209.5), (209.5, 219.5), (219.5, 229.5), (229.5, 239.5), (239.5, 249.5)], [4, 14, 26, 10, 6])
assert med(cls(0, 20, 40, 60, 80, 100), [4, 20, 30, 40, 6]) == Fr(172, 3) and 40 + Fr(26, 30) * 20 == Fr(172, 3)
assert med(cls(0, 10, 20, 30, 40, 50, 60), [3, 7, 12, 18, 14, 17]) == Fr(75, 2) and [10 - 3, 22 - 10, 40 - 22, 54 - 40, 71 - 54] == [7, 12, 18, 14, 17]
assert Fr(32 + 33 + 38 + 40 + 43 + 48 + 50, 7) != 40 and (66 + 68) / 2 == 67 and Fr(1130, 10) == 113
# practice 6.2
assert ok(med(cls(8, 10, 12, 14, 16), [150, 500, 300, 50]), 11.4) and ok(med(cls(50, 100, 150, 200, 250, 300), [33, 30, 90, 80, 17]), 184.444)
assert ok(med([(59.5, 64.5), (64.5, 69.5), (69.5, 74.5), (74.5, 79.5), (79.5, 84.5), (84.5, 89.5)], [10, 34, 55, 85, 10, 6]), 74.5588)
assert med(cls(30, 40, 50, 60, 70, 80, 90, 100), [12, 35, 20, 15, 8, 7, 8]) == Fr(211, 4) and Fr(211, 4) * 1000 == 52750
# modes
assert mode(cls(6, 8, 10, 12, 14, 16), [43, 58, 70, 42, 27]) == Fr(53, 5) and ok(mode([(0.5, 3.5), (3.5, 6.5), (6.5, 9.5), (9.5, 12.5), (12.5, 15.5)], [33, 40, 27, 18, 12]), 4.55) and 3.5 + 7 / 20 * 3 == 4.55
assert ok(mode(cls(2, 3, 4, 5, 6, 7), [30, 70, 80, 60, 20]), 4.3333) and mode(cls(0, 20, 40, 60, 80, 100, 120), [13, 50, 70, 100, 80, 17]) == 72
assert ok(mode(cls(1, 3, 5, 7, 9, 11, 13), [7, 5, 15, 20, 35, 18]), 9.9375) and ok(mode([(-0.5, 4.5), (4.5, 9.5), (9.5, 14.5), (14.5, 19.5), (19.5, 24.5), (24.5, 29.5)], [38, 32, 50, 36, 24, 20]), 12.3125)
# graphs
assert (7.5 + 9.5) / 2 == 8.5 and [(a + 1) for a in (7.5, 9.5, 11.5, 13.5, 15.5)] == [8.5, 10.5, 12.5, 14.5, 16.5]
c5 = cls(20, 30, 40, 50, 60, 70); assert (30 + 40) / 2 == 35
for v, tot in [([24, 14, 7, 5, 6, 4], 60), ([10, 9, 6, 7, 4], 36), ([80, 60, 35, 25], 200), ([50, 70, 80, 90, 60, 50], 400), ([40, 50, 75, 50, 70, 75], 360), ([30, 15, 25, 20, 10], 100), ([20, 28, 24, 22, 26], 120), ([10, 50, 9, 20, 11], 100), ([50, 10, 25, 95], 180)]:
    assert sum(v) == tot, (v, tot)
ang = lambda v: [Fr(360 * x, sum(v)) for x in v]
assert ang([24, 14, 7, 5, 6, 4]) == [144, 84, 42, 30, 36, 24] and ang([10, 9, 6, 7, 4]) == [100, 90, 60, 70, 40]
assert ang([80, 60, 35, 25]) == [144, 108, 63, 45] and ang([50, 70, 80, 90, 60, 50]) == [45, 63, 72, 81, 54, 45]
assert ang([40, 50, 75, 50, 70, 75]) == [40, 50, 75, 50, 70, 75] and ang([30, 15, 25, 20, 10]) == [108, 54, 90, 72, 36]
assert ang([10, 50, 9, 20, 11]) == [36, 180, Fr(162, 5), 72, Fr(198, 5)] and ang([20, 28, 24, 22, 26]) == [60, 84, 72, 66, 78]
assert ang([50, 10, 25, 95]) == [100, 20, 50, 190] and 180 - 85 == 95 and [40 * 360 // 100] == [144]
assert 4500 * 360 // 90 == 18000 and 72 * 18000 // 360 == 3600 and 24 * 18000 // 360 == 1200 and (90 - 72) * 18000 // 360 == 900
assert 45000 * 360 // 75 == 216000 and 1200 * 360 // 144 == 3000 and 108 + 43 + 29 + 36 + 144 == 360
# miscellaneous problem set
assert ok(mean(cls(20, 30, 40, 50, 60, 70, 80), [10, 11, 15, 16, 18, 14]), 52.5) and ok(mean(cls(40, 50, 60, 70, 80, 90), [13, 20, 24, 36, 7]), 65.4)
assert mean(cls(0, 2000, 4000, 6000, 8000), [15, 35, 50, 20]) == 4250 and ok(mean(cls(50, 60, 70, 80, 90, 100), [7, 13, 20, 6, 4]), 72.4)
assert ok(med(cls(200, 210, 220, 230, 240, 250), [40, 60, 80, 50, 20]), 223.125) and med(cls(0, 20, 40, 60, 80, 100), [140, 100, 80, 60, 20]) == 32
assert ok(mode(cls(0, 250, 500, 750, 1000, 1250), [10, 60, 25, 20, 15]), 397.0588) and 40 * 360 // 100 == 144 and 45000 * 360 // 75 == 216000
assert 11 + 12 == 23 and 11 + 12 + 20 == 43 and 50 // 2 == 25 and (4 + 6) / 2 == 5 and sum([7, 8, 6, 4]) == 25
assert 0.1 * 360 == 36 and 0.5 * 360 == 180

N = Notes("MATHEMATICS – I (ALGEBRA)", "Ch6", class_label="10")
N.title("Chapter 6 : Statistics", "Complete notes for SSC Board  •  mean, median, mode of grouped data; histogram, frequency polygon, pie diagram")
N.box("key", "Chapter at a glance", ["<b>Mean</b> of grouped data: direct, assumed-mean and step-deviation methods", "<b>Median</b> = L + [(N/2 − cf)/f] × h      <b>Mode</b> = L + [(f₁ − f₀)/(2f₁ − f₀ − f₂)] × h", "Graphs: <b>histogram</b>, <b>frequency polygon</b>, <b>pie diagram</b> (central angle = fraction × 360°)"])
N.h1("1. Introduction and Recall")
N.para("Statistics collects, organises and interprets numerical data – in agriculture, economics, medicine, education and administration. <b>Francis Galton</b> (1822–1911) collected data from large numbers of people and showed with statistics that the chance of two people having identical fingerprints is nearly zero – so fingerprints can identify a person. <b>Florence Nightingale</b> (1820–1910) kept records of wounded soldiers in the Crimean war and used graphs and pie charts to show that deaths were due more to disease (typhoid, cholera) from dirt, polluted water and crowded wards than to wounds, so that cleanliness reduced deaths sharply.")
N.para("Scores in a survey tend to cluster around a representative number – the <b>measure of central tendency</b>. For ungrouped data: mean x̄ = Σxᵢ / N, median = middle value of the ordered data, mode = most repeated value. This chapter extends them to <b>grouped frequency tables</b> (we then obtain only approximate values).")
N.h1("2. Mean of Grouped Data")
N.box("def", "Terms", ["<b>Class</b> – a group such as 20–40; <b>frequency fᵢ</b> – number of scores in a class; <b>class mark xᵢ</b> = (lower limit + upper limit)/2 – the representative value of the class; N = Σfᵢ."])
N.h2("(a) Direct method")
N.eqn("$\\bar{X}=\\dfrac{\\sum f_i x_i}{\\sum f_i}=\\dfrac{\\sum f_i x_i}{N}$", 13)
N.example("Time (hours) taken by 50 workers: 15–19 (10), 20–24 (15), 25–29 (12), 30–34 (8), 35–39 (5). Find the mean time.", ["Class marks 17, 22, 27, 32, 37; fᵢxᵢ = 170, 330, 324, 256, 185; Σfᵢxᵢ = 1265, Σfᵢ = 50.", "Mean = 1265/50 = 25.3 hours."], "25.3 hours (approx.)")
N.example("Percentage of marks of 50 students: 0–20 (3), 20–40 (7), 40–60 (15), 60–80 (20), 80–100 (5).", ["Class marks 10, 30, 50, 70, 90; fx = 30, 210, 750, 1400, 450; Σfx = 2840.", "Mean = 2840/50 = 56.8."], "56.8 %")
N.example("Maximum temperatures of 30 towns: 24–28 (4), 28–32 (5), 32–36 (7), 36–40 (8), 40–44 (6).", ["xᵢ = 26, 30, 34, 38, 42; fx = 104, 150, 238, 304, 252; Σfx = 1048; mean = 1048/30 = 34.93."], "≈ 34.9 °C")
N.h2("(b) Assumed mean method")
N.para("When xᵢfᵢ is large, take a convenient assumed mean A (usually the class mark of the class with the <b>maximum frequency</b>) and use the <b>deviations dᵢ = xᵢ − A</b>:")
N.eqn("$\\bar{X}=A+\\bar{d},\\qquad \\bar{d}=\\dfrac{\\sum f_i d_i}{\\sum f_i}$", 13)
N.para("<b>Idea (book):</b> scores 40, 42, 43, 45, 47, 48. With A = 40 the deviations are 0, 2, 3, 5, 7, 8 (sum 25, mean 25/6); mean = 40 + 25/6 = 44⅙. With A = 43 the deviations are −3, −1, 0, 2, 4, 5 (sum 7): mean = 43 + 7/6 = 44⅙ – the same. <i>Any A gives the same mean.</i>")
N.example("Daily sale (₹) of 100 vendors: 1000–1500 (15), 1500–2000 (20), 2000–2500 (35), 2500–3000 (30). Assumed mean method.", ["A = 2250 (class mark of the modal class). Class marks 1250, 1750, 2250, 2750 → d = −1000, −500, 0, 500.", "fd = −15 000, −10 000, 0, 15 000; Σfd = −10 000; Σf = 100.  d̄ = −100.", "Mean = 2250 − 100 = ₹2150."], "₹2150")
N.example("Daily wages of 50 workers: 200–240 (5), 240–280 (10), 280–320 (15), 320–360 (12), 360–400 (8).", ["A = 300; xᵢ = 220, 260, 300, 340, 380; d = −80, −40, 0, 40, 80; fd = −400, −400, 0, 480, 640; Σfd = 320.", "d̄ = 320/50 = 6.4; mean = 300 + 6.4 = ₹306.40."], "₹306.40")
N.h2("(c) Step deviation method")
N.para("If all deviations have a common factor g (their G.C.D.), put <b>uᵢ = dᵢ / g</b>:")
N.eqn("$\\bar{X}=A+\\bar{u}\\,g,\\qquad \\bar{u}=\\dfrac{\\sum f_i u_i}{\\sum f_i}$", 13)
N.example("Health-insurance amount of 100 families: 800–1200 (3), 1200–1600 (15), 1600–2000 (20), 2000–2400 (25), 2400–2800 (30), 2800–3200 (7).", ["A = 2200; xᵢ = 1000, 1400, 1800, 2200, 2600, 3000; d = −1200, −800, −400, 0, 400, 800 → g = 400, u = −3, −2, −1, 0, 1, 2.", "fu = −9, −30, −20, 0, 30, 14; Σfu = −15; ū = −0.15.", "Mean = 2200 + (−0.15)(400) = 2200 − 60 = ₹2140."], "₹2140")
N.example("Funds (₹) collected by 50 students: 0–500 (2), 500–1000 (4), 1000–1500 (24), 1500–2000 (18), 2000–2500 (1), 2500–3000 (1). Club the sparse classes.", ["Clubbing the first two and the last two classes: 0–1000 (6), 1000–1500 (24), 1500–2000 (18), 2000–3000 (2).", "Class marks 500, 1250, 1750, 2500; A = 1250, d = −750, 0, 500, 1250, g = 250 → u = −3, 0, 2, 5; fu = −18, 0, 36, 10; Σfu = 28.", "ū = 28/50 = 0.56; mean = 1250 + 0.56 × 250 = 1250 + 140 = ₹1390.  (Unclubbed, the mean works out to ₹1400 – clubbing changes the answer slightly because we only approximate within a class.)"], "₹1390")
N.box("remember", "Which method?", ["Small numbers → direct. Large xᵢfᵢ → assumed mean. Class marks equally spaced with common factor g → step deviation (least calculation). All three give the same mean for the same table."])
N.h2("Practice Set 6.1 – answers")
N.table([["Q", "Working (class marks → Σfx or Σfd)", "Mean"], ["1", "xᵢ = 1, 3, 5, 7, 9; f = 7, 18, 12, 10, 3 (N = 50); Σfx = 7 + 54 + 60 + 70 + 27 = 218", "218/50 = <b>4.36 hrs</b>"],
         ["2", "xᵢ = 350, 450, 550, 650, 750; f = 80, 110, 120, 70, 40 (N = 420); A = 550; d = −200, −100, 0, 100, 200; Σfd = −16 000 − 11 000 + 7000 + 8000 = −12 000", "550 − 12 000/420 = <b>₹521.43</b>"],
         ["3", "xᵢ = 1.5, 2.5, 3.5, 4.5, 5.5; f = 17, 13, 10, 7, 3; Σfx = 25.5 + 32.5 + 35 + 31.5 + 16.5 = 141", "141/50 = <b>2.82 litre</b>"],
         ["4", "xᵢ = 27.5, 32.5, 37.5, 42.5, 47.5; f = 20, 25, 15, 10, 10 (N = 80); A = 32.5; d = −5, 0, 5, 10, 15; Σfd = −100 + 75 + 100 + 150 = 225", "32.5 + 225/80 = 35.3125 thousand ≈ <b>₹35 310</b>"],
         ["5", "xᵢ = 250, 750, 1250, 1750, 2250; f = 35, 28, 32, 15, 10 (N = 120); A = 1250, g = 500; u = −2, −1, 0, 1, 2; Σfu = −70 − 28 + 15 + 20 = −63", "1250 − (63/120)(500) = <b>₹987.50</b> (the book also prints 985 for a rounded method)"],
         ["6", "xᵢ = 1500, 2500, 3500, 4500; f = 25, 45, 50, 30 (N = 150); A = 3500, g = 1000; u = −2, −1, 0, 1; Σfu = −50 − 45 + 30 = −65", "3500 − (65/150)(1000) = <b>₹3066.67</b> (book: 3070 rounded)"]], widths=[1.1, 11.2, 4.7]); N.shade_header()
N.h1("3. Median of Grouped Data")
N.para("<b>Recall:</b> arrange the scores in ascending order k₁ ≤ k₂ ≤ … ≤ kₙ. If n is odd the median is the ((n + 1)/2)th score; if n is even it is the mean of the (n/2)th and (n/2 + 1)th scores. Median divides the data into two equal halves. It is preferred to the mean when an extreme value distorts the average – e.g. meal rates ₹40, 45, 60, 65, 70, 80, 90, 100, 500 … (mean ₹113 is useless because of ₹500; the students chose a hotel at the median-like rate ₹70/80). Example: 32, 33, 38, 40, 43, 48, 50 → median 40; 61, 62, 65, 66, 68, 70, 74, 75 → (66 + 68)/2 = 67.")
N.h2("Continuous classes")
N.para("Classes must be <b>continuous</b> (no gaps). For classes like 6–10, 11–15, subtract 0.5 from every lower limit and add 0.5 to every upper limit (5.5–10.5, 10.5–15.5 …); the class marks do not change.")
N.box("key", "Median formula", ["<b>Median = L + [ (N/2 − cf) / f ] × h</b>", "L = lower limit of the <b>median class</b> (the class containing the (N/2)th score), f = its frequency, h = its class width, cf = <b>less-than cumulative frequency of the class just before</b> it, N = Σf."])
N.para("<b>Why it works:</b> N/2 − cf scores of the median class (out of f, spread over width h) lie below the median, so the median is L plus that fraction of h.")
N.example("Marks of 100 students: 0–20 (4), 20–40 (20), 40–60 (30), 60–80 (40), 80–100 (6).", ["Cumulative (less than) frequencies: 4, 24, 54, 94, 100. N/2 = 50 lies in 40–60 → median class.", "L = 40, cf = 24, f = 30, h = 20.  Median = 40 + (50 − 24)/30 × 20 = 40 + 52/3 = 57⅓."], "57⅓ marks")
N.example("Distances of 60 buses: 200–209 (4), 210–219 (14), 220–229 (26), 230–239 (10), 240–249 (6).", ["Gaps of 1 between classes → subtract / add 0.5: 199.5–209.5, … Cumulative: 4, 18, 44, 54, 60.", "N/2 = 30 → class 219.5–229.5; L = 219.5, cf = 18, f = 26, h = 10.", "Median = 219.5 + (30 − 18)/26 × 10 = 219.5 + 4.62 = 224.12 km."], "224.12 km")
N.example("Ages of museum visitors – less-than table: &lt;10: 3, &lt;20: 10, &lt;30: 22, &lt;40: 40, &lt;50: 54, &lt;60: 71.".replace("&lt;", "<"), ["The ‘less than’ cumulative frequency belongs to the upper limits, so classes are 0–10, 10–20, …, 50–60; frequencies = differences: 3, 7, 12, 18, 14, 17.", "N = 71, N/2 = 35.5 → class 30–40 (cf = 22, f = 18, h = 10).", "Median = 30 + (35.5 − 22)/18 × 10 = 30 + 7.5 = 37.5 years."], "37.5 years")
N.h2("Practice Set 6.2 – answers")
N.table([["Q", "Working", "Median"], ["1", "N = 1000, N/2 = 500; cf: 150, 650 → class 10–12 (cf = 150, f = 500, h = 2): 10 + (350/500) × 2", "<b>11.4 hours</b>"], ["2", "N = 250, N/2 = 125; cf: 33, 63, 153 → class 150–200 (cf = 63, f = 90, h = 50): 150 + (62/90) × 50", "<b>184.4</b> (≈ 184 mangoes)"],
         ["3", "Make classes continuous (59.5–64.5, 64.5–69.5, 69.5–74.5, 74.5–79.5, 79.5–84.5, 84.5–89.5); N = 200, N/2 = 100; cf: 10, 44, 99, 184 → class 74.5–79.5 (cf = 99, f = 85, h = 5): 74.5 + (1/85) × 5", "<b>74.56 ≈ 75 km/hr</b>"],
         ["4", "N = 105, N/2 = 52.5; cf: 12, 47, 67 → class 50–60 (cf = 47, f = 20, h = 10): 50 + (5.5/20) × 10 = 52.75 thousand", "<b>52 750 bulbs</b>"]], widths=[1.1, 11.6, 4.3]); N.shade_header()
N.h1("4. Mode of Grouped Data")
N.para("The mode is the most repeated score – e.g. the colour of chalk or the shirt size in greatest demand. For grouped data the class with the <b>maximum frequency</b> is the <b>modal class</b>:")
N.box("key", "Mode formula", ["<b>Mode = L + [ (f₁ − f₀) / (2f₁ − f₀ − f₂) ] × h</b>", "L = lower limit of the modal class; f₁ = its frequency; f₀ = frequency of the class before it; f₂ = frequency of the class after it; h = class width (use continuous classes)."])
N.figure(fig["modal"], 12.5, "Graphical meaning of the mode formula: the two dashed lines meet exactly above the mode.")
N.example("Ages of children playing: 6–8 (43), 8–10 (58), 10–12 (70), 12–14 (42), 14–16 (27).", ["Modal class 10–12: L = 10, f₁ = 70, f₀ = 58, f₂ = 42, h = 2.", "Mode = 10 + (70 − 58)/(140 − 58 − 42) × 2 = 10 + 12/40 × 2 = 10 + 0.6 = 10.6 years."], "10.6 years")
N.example("Petrol filled (litres): 1–3 (33), 4–6 (40), 7–9 (27), 10–12 (18), 13–15 (12).", ["Classes have gaps → continuous: 0.5–3.5, 3.5–6.5, 6.5–9.5, … Modal class 3.5–6.5: L = 3.5, f₁ = 40, f₀ = 33, f₂ = 27, h = 3.", "Mode = 3.5 + (40 − 33)/(80 − 33 − 27) × 3 = 3.5 + 7/20 × 3 = 3.5 + 1.05 = 4.55 litres."], "4.55 litres")
N.h2("Practice Set 6.3 – answers")
N.table([["Q", "Modal class and working", "Mode"], ["1", "Modal class 4–5 (frequency 80): L = 4, f₁ = 80, f₀ = 70, f₂ = 60, h = 1: 4 + 10/30", "<b>4.33 litre</b>"], ["2", "60–80 (100): L = 60, f₁ = 100, f₀ = 70, f₂ = 80, h = 20: 60 + (30/50) × 20", "<b>72 units</b>"],
         ["3", "9–11 (35): L = 9, f₁ = 35, f₀ = 20, f₂ = 18, h = 2: 9 + (15/32) × 2", "<b>9.94 litre</b>"], ["4", "‘Less than 5’ is 0–4; make continuous: −0.5–4.5, 4.5–9.5, 9.5–14.5 (50, max), …: L = 9.5, f₁ = 50, f₀ = 32, f₂ = 36, h = 5: 9.5 + (18/32) × 5", "<b>12.31 years</b>"]], widths=[1.1, 11.6, 4.3]); N.shade_header()
N.box("remember", "Choosing the right measure (book)", ["<b>Mean</b> – to judge overall performance of several groups (e.g. five divisions’ average marks).", "<b>Median</b> – to split a group into two halves by marks; when extreme values exist.", "<b>Mode</b> – to know the most demanded item (e.g. chalk colour)."])
N.h1("5. Graphical Representation of Data")
N.para("Data presentation: tabulation (ungrouped / grouped) • pictorial (bar diagram – simple, joint, divided; pie diagram) • graphical (line graph, <b>histogram</b>, <b>frequency polygon</b>).")
N.h2("Histogram")
N.bullets(["Make the classes <b>continuous</b> (extended class intervals) if there are gaps, e.g. 8–9, 10–11 → 7.5–9.5, 9.5–11.5 …", "Class limits on the X-axis with a suitable scale; frequencies on the Y-axis.", "Draw a rectangle on each class as base, with height proportional to the frequency; rectangles touch each other.", "A <b>kink (break) mark</b> between the origin and the first class shows there are no observations up to the first class."])
N.h2("Frequency polygon")
N.bullets(["<b>From a histogram:</b> mark the mid-point of the upper side of each rectangle; imagine one empty class of zero height before the first and after the last and mark their mid-points; join all the points in order with line segments.", "<b>Without a histogram:</b> plot the points (class mark, frequency) with an extra class on each side of frequency 0 (and join in order)."])
N.para("<b>Book example (NAV of mutual funds, class width 2):</b> 8–9 (20), 10–11 (40), 12–13 (30), 14–15 (25), 16–17 (15) → continuous classes 7.5–9.5 … 15.5–17.5; polygon points (6.5, 0), (8.5, 20), (10.5, 40), (12.5, 30), (14.5, 25), (16.5, 15), (18.5, 0).")
N.figure(fig["histpoly"], 12.5, "A histogram with its frequency polygon.")
N.h2("Reading a polygon (solved example)")
N.para("A polygon has class marks on the X-axis: the point (55, 10) means class 50–60 has frequency 10; the point (25, 14) means class 20–30 has frequency 14; the highest point (35, 20) shows class 30–40 has the maximum frequency; the end points at frequency 0 belong to classes 0–10 and 60–70.")
N.example("Weights of children: 18–19 (4), 19–20 (13), 20–21 (15), 21–22 (19), 22–23 (17), 23–24 (6). Frequency polygon.", ["Class marks 18.5, 19.5, 20.5, 21.5, 22.5, 23.5 → points (18.5, 4), (19.5, 13), (20.5, 15), (21.5, 19), (22.5, 17), (23.5, 6); add (17.5, 0) and (24.5, 0) and join."], "points as listed")
N.h2("Practice Set 6.4 and Practice Set 6.5 – what to plot")
N.table([["Question", "Data for the graph"], ["6.4 Q1 histogram", "135–140 (4), 140–145 (12), 145–150 (16), 150–155 (8) – classes already continuous"],
         ["6.4 Q2 histogram", "Gaps → continuous classes 1.5–3.5 (30), 3.5–5.5 (50), 5.5–7.5 (55), 7.5–9.5 (40), 9.5–11.5 (20)"], ["6.4 Q3 histogram", "10–15 (30), 15–20 (50), 20–25 (60), 25–30 (55), 30–35 (15)"], ["6.4 Q4 histogram", "60–80 (14), 80–100 (20), 100–120 (24), 120–140 (22), 140–160 (16)"],
         ["6.5 Q1 (read the polygon)", "(1) 60–70 has the maximum students (60); (2) 20–30 and 90–100 have zero frequency; (3) class mark 55 has frequency 50; (4) class mark 85 → class 80–90; (5) 15 students in 80–90"],
         ["6.5 Q2 polygon", "Class marks 100, 300, 500, 700, 900 with frequencies 240, 300, 450, 350, 160; end points (−100, 0) and (1100, 0)"], ["6.5 Q3 polygon", "Class marks 35, 45, 55, 65, 75, 85, 95 with frequencies 7, 33, 45, 65, 47, 18, 5; end points (25, 0), (105, 0)"]], widths=[4.2, 12.8]); N.shade_header()
N.h2("Pie diagram")
N.para("A <b>pie diagram</b> shows data in a circle divided into <b>sectors</b>, each proportional to its component (central angle of the sector ∠AOB at the centre O).")
N.box("key", "Central angle", ["<b>θ = (number of scores in the component / total number of scores) × 360°</b>", "Percentage form: θ = (percentage / 100) × 360°.  The angles of all sectors add up to 360°."])
N.example("Bicycles purchased: White 10, Black 9, Blue 6, Grey 7, Red 4 (total 36).", ["Angles: 10/36 × 360 = 100°, 9/36 × 360 = 90°, 6/36 × 360 = 60°, 7/36 × 360 = 70°, 4/36 × 360 = 40°; total 360°."], "100°, 90°, 60°, 70°, 40°")
N.example("Daily electricity supply (thousand units): Factories 24, Houses 14, Roads 7, Shops 5, Offices 6, Others 4 (total 60).", ["Angles: 24/60 × 360 = 144°, 14/60 × 360 = 84°, 7/60 × 360 = 42°, 5/60 × 360 = 30°, 6/60 × 360 = 36°, 4/60 × 360 = 24°.", "Draw a circle and a radius; mark the sectors one by one clockwise and label them."], "144°, 84°, 42°, 30°, 36°, 24°")
N.figure(fig["pie"], 9.5, "Pie diagram of the electricity supply.")
N.example("Reading: skilled workers; production = 4500 workers is shown by a 90° sector.", ["Total workers x: 90 = 4500/x × 360 → x = 18 000.", "Construction (72°): 72/360 × 18 000 = 3600.  Agriculture (24°): 24/360 × 18 000 = 1200.", "Difference production − construction: angle difference 18° → 18/360 × 18 000 = 900."], "18 000; 3600; 1200; 900")
N.para("Activity (monthly expenditure %): Food 40 % → 144°, Clothing 20 % → 72°, House rent 15 % → 54°, Education 20 % → 72°, Other 5 % → 18°; total 360°.")
N.h2("Practice Set 6.6 – angles and answers")
N.table([["Q", "Data", "Central angles / answers"], ["1", "Age groups 20–25: 80, 25–30: 60, 30–35: 35, 35–40: 25 (N = 200)", "144°, 108°, 63°, 45°"], ["2", "English 50, Marathi 70, Science 80, Maths 90, Social science 60, Hindi 50 (total 400)", "45°, 63°, 72°, 81°, 54°, 45°"],
         ["3", "Std 5: 40, 6: 50, 7: 75, 8: 50, 9: 70, 10: 75 (total 360)", "40°, 50°, 75°, 50°, 70°, 75° (1 tree = 1°)"], ["4", "Mango 30 %, sweet lime 15 %, apple 25 %, cheeku 20 %, orange 10 %", "108°, 54°, 90°, 72°, 36°"],
         ["5", "Pie of 10 000 workers (from the figure)", "(1) 2000 construction workers; (2) 1000 in administration; (3) production = 25 %"], ["6", "Family investments (from the figure)", "(1) total ₹12 000 (if shares are ₹2000); (2) ₹3000 in bank; (3) ₹2000 more in immovable property than in mutual funds; (4) ₹1000 in post"]], widths=[1.1, 8.7, 7.2]); N.shade_header()
N.h1("Quick Revision")
N.table([["Concept", "Formula / rule"], ["Class mark", "(lower limit + upper limit)/2"], ["Mean – direct", "X̄ = Σfx / Σf"], ["Mean – assumed", "X̄ = A + Σfd / Σf,  d = x − A"], ["Mean – step deviation", "X̄ = A + (Σfu / Σf) × g,  u = d/g"],
         ["Median", "L + [(N/2 − cf)/f] × h  (needs continuous classes, less-than cf)"], ["Mode", "L + [(f₁ − f₀)/(2f₁ − f₀ − f₂)] × h"], ["Histogram", "rectangles on continuous classes, height ∝ frequency"], ["Frequency polygon", "join mid-points of tops (class mark, f) with zero-frequency ends"], ["Pie diagram", "θ = (value / total) × 360°"]], widths=[4.2, 12.8]); N.shade_header()
N.h1("Miscellaneous Problem Set 6 – answers")
N.table([["Q", "Working", "Answer"], ["1", "(1) 40 % of 360 = 144°;  (2) 45 000 for 75° → total = 45 000 × 360/75;  (3) median uses cumulative frequency;  (4) u = (x − A)/g;  (5) N = 50, N/2 = 25: cf 11, 23, 43 → class 16–18;  (6) class mark of 4–6 is 5, frequency 8 → (5, 8)", "D, A, B, C, C, C  (in (2) the total is ₹2,16,000)"],
         ["2", "xᵢ = 25, 35, 45, 55, 65, 75; f = 10, 11, 15, 16, 18, 14 (N = 84); Σfx = 250 + 385 + 675 + 880 + 1170 + 1050 = 4410", "<b>₹52 500</b> (4410/84 thousand)"], ["3", "xᵢ = 45, 55, 65, 75, 85; f = 13, 20, 24, 36, 7 (N = 100); Σfx = 585 + 1100 + 1560 + 2700 + 595 = 6540", "<b>₹65 400</b>"],
         ["4", "xᵢ = 1000, 3000, 5000, 7000; f = 15, 35, 50, 20 (N = 120); Σfx = 15 000 + 105 000 + 250 000 + 140 000 = 510 000", "<b>₹4250</b>"], ["5", "xᵢ = 55, 65, 75, 85, 95; f = 7, 13, 20, 6, 4 (N = 50); Σfx = 385 + 845 + 1500 + 510 + 380 = 3620", "<b>₹72 400</b> (72.4 thousand)"],
         ["6", "N = 250, N/2 = 125; cf: 40, 100, 180 → class 220–230 (cf = 100, f = 80, h = 10): 220 + 25/80 × 10", "<b>223.13 km</b>"], ["7", "‘20 less than’ means class 0–20; N = 400, N/2 = 200; cf: 140, 240 → class 20–40 (cf = 140, f = 100, h = 20): 20 + 60/100 × 20", "<b>₹32</b>"],
         ["8", "Modal class 250–500 (60): L = 250, f₁ = 60, f₀ = 10, f₂ = 25, h = 250: 250 + 50/85 × 250", "<b>397.06 gm</b>"], ["9", "Histogram of electricity use (classes already continuous): 50–70 (150), 70–90 (400), 90–110 (460), 110–130 (540), 130–150 (600), 150–170 (350)", "draw"],
         ["10", "Polygon: class marks 9, 11, 13, 15, 17, 19 with frequencies 5, 16, 30, 40, 35, 14; ends (7, 0) and (21, 0)", "draw"], ["11", "Histogram on 20–22 (8), 22–24 (16), 24–26 (22), 26–28 (18), 28–30 (14), 30–32 (12); polygon marks 21, 23, …, 31, ends (19, 0), (33, 0)", "draw"],
         ["12", "Gaps → continuous 19.5–24.5, …; class marks 22, 27, 32, 37, 42, 47 with f = 38, 46, 35, 24, 15, 12; ends (17, 0), (52, 0)", "draw"], ["13", "Class marks 10, 30, 50, 70, 90 with f = 14, 12, 36, 48, 40; ends (−10, 0), (110, 0)", "draw"],
         ["14", "(1) Cars 108°, Tempos 43°, Buses 29°, Auto-rickshaws 36°, Two-wheelers 144° (sum 360°).  (2) 144° ↔ 1200 → total = 1200 × 360/144", "(2) 3000 vehicles"], ["15", "Noise pollution: construction 10 % → 36°, traffic 50 % → 180°, aircraft 9 % → 32.4°, industry 20 % → 72°, trains 11 % → 39.6°", "draw (sum 360°)"],
         ["16", "From the pie diagram (1000 students)", "cricket 225, football 175, other games 200"], ["17", "Total 180; haemoglobin deficiency 50, cataract 10, respiratory 25, healthy 180 − 85 = 95", "100°, 20°, 50°, 190°"],
         ["18", "120 trees: Karanj 20, Behada 28, Arjun 24, Bakul 22, Kadunimb 26", "60°, 84°, 72°, 66°, 78°"]], widths=[1.1, 11.8, 4.1]); N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Class mark of the class 20–30", ["20", "25", "30", "10"], "b"), ("In X̄ = A + d̄, d̄ stands for", ["Σf/Σd", "Σfd/Σf", "Σd/Σf", "Σfx/Σf"], "b"), ("The median class is the class containing the", ["(N/2)th score", "N th score", "first score", "highest frequency"], "a"),
        ("In the mode formula f₁ is the", ["frequency before modal class", "frequency of modal class", "frequency after modal class", "class width"], "b"), ("A pie diagram sector for 25 % has central angle", ["25°", "45°", "90°", "180°"], "c"),
        ("Classes 1–5, 6–10 are made continuous by", ["adding 0.5 to lower limits", "subtracting 0.5 from lower and adding 0.5 to upper limits", "subtracting 1 from upper limits", "no change"], "b"), ("For 10–20 (4), 20–30 (6), 30–40 (10): modal class", ["10–20", "20–30", "30–40", "none"], "c"),
        ("The mean of grouped data is approximate because", ["classes are represented by class marks", "frequency is large", "N is odd", "classes are equal"], "a"), ("Number of sectors in a pie diagram equals", ["number of components", "N", "360", "class width"], "a"), ("The points of a frequency polygon are", ["(lower limit, f)", "(class mark, f)", "(upper limit, f)", "(class width, f)"], "b")])
N.answer_key()
N.coverage(["Practice Set 6.1", "Practice Set 6.2", "Practice Set 6.3", "Practice Set 6.4", "Practice Set 6.5", "Practice Set 6.6", "Francis Galton", "Florence Nightingale", "class mark", "assumed mean", "step deviation", "median class", "modal class", "histogram", "frequency polygon", "pie diagram", "central angle", "kink"])
out = os.path.join(ROOT, "NOTES", "A6_Ch06_Statistics", "A6_Ch06_Statistics_Notes.docx")
print(N.save(out, "Statistics – Notes"))
