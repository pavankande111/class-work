from a1 import *

classes = ["0–10", "10–20", "20–30", "30–40", "40–50"]; freq = [5, 8, 15, 12, 10]
# F1: histogram of marks
f, ax = plt.subplots(figsize=(4.4, 2.8), dpi=200)
ax.bar(range(5), freq, width=1.0, align="edge", fc="#9DC3E6", ec=INK, lw=1.3)
ax.set_xticks(range(6)); ax.set_xticklabels(["0", "10", "20", "30", "40", "50"], fontsize=8); ax.set_yticks(range(0, 17, 2)); ax.tick_params(labelsize=8)
ax.set_xlabel("Marks (class intervals)", fontsize=9); ax.set_ylabel("Number of students", fontsize=9)
for s in ("top", "right"): ax.spines[s].set_visible(False)
f1 = save(f, "hist")

# F2: frequency polygon
f, ax = plt.subplots(figsize=(4.4, 2.8), dpi=200)
xs = [-5] + [5, 15, 25, 35, 45] + [55]; ys = [0] + freq + [0]
ax.plot(xs, ys, "-o", color="#C00000", lw=1.8, ms=4); ax.set_xticks([-5, 5, 15, 25, 35, 45, 55]); ax.set_xticklabels(["–5", "5", "15", "25", "35", "45", "55"], fontsize=8)
ax.set_yticks(range(0, 17, 2)); ax.tick_params(labelsize=8); ax.set_xlabel("Class marks", fontsize=9); ax.set_ylabel("Frequency", fontsize=9)
ax.grid(True, color="#DDD", lw=0.6)
for s in ("top", "right"): ax.spines[s].set_visible(False)
f2 = save(f, "poly")

# F3: pie diagram, monthly expenses; central angles Food 120, Rent 90, Education 60, Savings 45, Other ?
f, ax = plt.subplots(figsize=(3.6, 3.2), dpi=200)
vals = [120, 90, 60, 45, 45]; labs = ["Food 120°", "Rent 90°", "Education 60°", "Savings 45°", "Other ___°"]
ax.pie(vals, labels=labs, startangle=90, counterclock=False, colors=["#FFE699", "#F8CBAD", "#BDD7EE", "#C5E0B4", "#E7E6E6"], wedgeprops=dict(ec=INK, lw=1.2), textprops=dict(fontsize=8))
ax.set_aspect("equal"); f3 = save(f, "pie")

P = new("Statistics")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The class mark of the class 20–30 is ______.", ["20", "25", "30", "50"])
P.Q("The formula for the mean of grouped data (direct method) is ______.", ["Σf<sub>i</sub>x<sub>i</sub> / Σf<sub>i</sub>", "Σx<sub>i</sub> / n", "Σf<sub>i</sub> / Σx<sub>i</sub>", "Σf<sub>i</sub>x<sub>i</sub>"])
P.Q("The class having the maximum frequency is called the ______ class.", ["median", "modal", "mean", "cumulative"])
P.Q("In a histogram, the class intervals are shown on the ______.", ["X-axis", "Y-axis", "both axes", "none of the axes"])
P.Q("The median class is the class in which the ______ lies.", ["N/2 th observation", "maximum frequency", "first observation", "last observation"])
P.Q("The central angle of a sector in a pie diagram is ______.", ["(value / total) × 100°", "(value / total) × 360°", "(value / total) × 180°", "value × 360°"])
P.Q("The total of the central angles of a pie diagram is ______.", ["90°", "180°", "360°", "100°"])
P.Q("The formula for the mode of grouped data is Mode = L + ______ × h.", ["(f<sub>1</sub> – f<sub>0</sub>) / (2f<sub>1</sub> – f<sub>0</sub> – f<sub>2</sub>)", "(f<sub>1</sub> + f<sub>0</sub>) / (f<sub>1</sub> – f<sub>2</sub>)", "(f<sub>0</sub> – f<sub>2</sub>) / f<sub>1</sub>", "f<sub>1</sub> / (f<sub>0</sub> + f<sub>2</sub>)"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The difference between the upper and the lower limit of a class is called the class ______.")
P.Q("A frequency polygon is obtained by joining the ______ of the tops of the rectangles of a histogram.")
P.Q("The relation between mean, median and mode is Mode = 3 Median – ______ Mean.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The class mark of the class 10–20 is 15.")
P.Q("The area of a sector in a pie diagram is proportional to its central angle.")
P.Q("The median is always equal to the mean.")
P.sub("Match the pairs:")
P.Q("Match the terms in Column A with the formulae in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Class mark", "a. (upper limit + lower limit) / 2"), ("2. Class width", "b. upper limit – lower limit"), ("3. Mean", "c. Σf<sub>i</sub>x<sub>i</sub> / Σf<sub>i</sub>")])
P.sub("Observe the figure and answer:")
P.Q("The histogram shows the marks obtained by 50 students.", keep=True); P.picture(f1, 7.0)
P.parts(["(a) Which is the modal class?", "(b) How many students scored less than 20 marks?"])
P.Q("The pie diagram shows the monthly expenditure of a family. The angle for ‘Other’ is not written.", keep=True); P.picture(f3, 6.0)
P.parts(["(a) Find the central angle for ‘Other’.", "(b) What fraction of the income is spent on food?"])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Define the class mark. Find the class mark of the class 30–40.",
          "Write the formula for the median of grouped data and explain each symbol.",
          "Find the mean of the observations 4, 8, 12, 16, 20.",
          "Write the formula for the mode of grouped data.",
          "If mean = 24 and median = 22, find the mode using the relation Mode = 3 Median – 2 Mean.",
          "Draw a histogram for the data: Class 0–10, 10–20, 20–30 with frequencies 4, 7, 5.",
          "Find the central angle of the sector in a pie diagram for an item whose expenditure is ₹ 2,000 out of a total of ₹ 8,000.",
          "The following table gives the class and frequency: 0–10 → 5, 10–20 → 8, 20–30 → 15, 30–40 → 12, 40–50 → 10. Write the cumulative frequencies.",
          "What is a frequency polygon? How is it drawn from a histogram?"]: P.Q(q)
P.Q("The frequency polygon of the data of marks is shown. Read the frequency of the class with class mark 25.", keep=True); P.picture(f2, 7.0)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Find the mean of the following data: Class: 0–10, 10–20, 20–30, 30–40, 40–50; Frequency: 5, 8, 15, 12, 10.",
          "Find the median of the following data: Class: 0–10, 10–20, 20–30, 30–40, 40–50; Frequency: 5, 8, 15, 12, 10.",
          "Find the mode of the following data: Class: 0–10, 10–20, 20–30, 30–40, 40–50; Frequency: 5, 8, 15, 12, 10.",
          "The weekly pocket money (in ₹) of 40 students is: 0–10 → 4, 10–20 → 10, 20–30 → 14, 30–40 → 8, 40–50 → 4. Find the mean pocket money.",
          "Draw a pie diagram for the data: Food ₹ 3,000; Rent ₹ 2,000; Education ₹ 1,000; Other ₹ 2,000. (Total = ₹ 8,000)",
          "Draw a frequency polygon for the data: Class 0–10, 10–20, 20–30, 30–40 with frequencies 3, 8, 6, 2.",
          "The mean of a data is 40 and its mode is 28. Find the median using Mode = 3 Median – 2 Mean."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Find the mean, the median and the mode of the following frequency distribution: Class: 0–20, 20–40, 40–60, 60–80, 80–100; Frequency: 6, 8, 14, 12, 10. (Use N = 50.)",
          "The marks of 40 students are given: 0–10 → 4, 10–20 → 6, 20–30 → 10, 30–40 → 12, 40–50 → 8. Draw a histogram and a frequency polygon on the same graph.",
          "The daily wages (in ₹) of 50 workers are: 100–200 → 8, 200–300 → 12, 300–400 → 15, 400–500 → 10, 500–600 → 5. Find the mean wage by the assumed mean method (assumed mean = 350).",
          "The monthly expenses of a family are: Food 40%, Clothing 15%, Education 20%, Rent 15%, Others 10%. Draw a pie diagram and write the central angle of each sector."]: P.Q(q)
done(P, "A1_Ch06_Statistics", "Statistics")
