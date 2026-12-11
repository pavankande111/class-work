from c11 import *
f, ax = plt.subplots(figsize=(5.4, 2.6), dpi=200); ax.axis("off"); ax.set_aspect("equal")
ax.set_xlim(-0.2, 7.4); ax.set_ylim(-1.2, 2.0)
ax.add_patch(plt.Circle((0.6, 1.2), 0.17, fc="#C00000", ec="k")); ax.plot([0.77, 2.3], [1.2, 1.2], "k-", lw=2.4)
ax.text(1.4, 1.45, "P", fontsize=12, fontweight="bold"); ax.text(0.2, 0.7, "Q", fontsize=12, fontweight="bold")
ax.add_patch(plt.Circle((5.2, 0.4), 1.2, fc="none", ec="#999", ls="--", lw=1))
for a in np.deg2rad(np.arange(0, 360, 30)):
    x1, y1 = 5.2 + 1.2 * np.cos(a), 0.4 + 1.2 * np.sin(a); x2, y2 = 5.2 + 0.35 * np.cos(a), 0.4 + 0.35 * np.sin(a)
    ax.plot([x1, x2], [y1, y2], "k-", lw=1.6); ax.add_patch(plt.Circle((x1, y1), 0.1, fc="#C00000", ec="k"))
ax.text(5.2, -1.15, "R", ha="center", fontsize=12, fontweight="bold")
ax.text(3.0, 0.5, "in water", fontsize=9, ha="center"); ax.annotate("", xy=(3.7, 0.4), xytext=(2.6, 0.4), arrowprops=dict(arrowstyle="-|>", lw=1.4))
f1 = save(f, "micelle")

P = new("Chemistry in Everyday Life")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("Aspirin is used as ______.", ["an antibiotic", "an analgesic and antipyretic", "an antacid", "a tranquilliser"])
P.Q("Penicillin is a(n) ______.", ["antibiotic", "antacid", "antiseptic", "analgesic"])
P.Q("The substance used to reduce the acidity of the stomach is ______.", ["an antacid", "an antipyretic", "a disinfectant", "an antihistamine"])
P.Q("Soaps are sodium or potassium salts of ______.", ["mineral acids", "fatty acids", "amino acids", "dicarboxylic acids"])
P.Q("Which of the following is an artificial sweetener?", ["Sucrose", "Glucose", "Saccharin", "Fructose"])
P.Q("Chloramphenicol is a ______ antibiotic.", ["narrow-spectrum", "broad-spectrum", "bactericidal only", "antiviral"])
P.Q("A substance that kills or prevents the growth of microorganisms on living tissue is a(n) ______.", ["antiseptic", "disinfectant", "antacid", "analgesic"])
P.Q("Detergents are ______ in hard water.", ["ineffective", "effective", "precipitated", "inactive"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("Drugs that relieve pain without causing unconsciousness are called ______.")
P.Q("The process of making soap by the alkaline hydrolysis of fats and oils is called ______.")
P.Q("The preservative commonly used in pickles is ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Antibiotics are effective against viral infections.")
P.Q("Soaps work well in hard water.")
P.Q("Tranquillisers are used to treat mental diseases.")
P.sub("Match the pairs:")
P.Q("Match the substances in Column A with their use in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Paracetamol", "a. Antipyretic"), ("2. Ranitidine", "b. Antacid"), ("3. Dettol", "c. Antiseptic"), ("4. Saccharin", "d. Artificial sweetener")])
P.sub("Name the following:")
P.Q("The medicine that reduces fever.")
P.Q("The substances added to food to prevent spoilage by microorganisms.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows a soap molecule and its arrangement in water.", keep=True); P.picture(f1, 9.0)
P.parts(["(a) Identify the parts P and Q of the soap molecule.", "(b) Name the structure R formed in water.", "(c) Which part of the molecule is directed towards the centre in R?"])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Define: (a) drug  (b) chemotherapy.",
          "What are antibiotics? Give two examples.",
          "Distinguish between antiseptics and disinfectants.",
          "What are analgesics? Give one narcotic and one non-narcotic example.",
          "What are antacids? Give two examples.",
          "Write any two limitations of artificial sweeteners.",
          "Distinguish between soaps and detergents (any two points).",
          "What are food preservatives? Give two examples.",
          "Why are biodegradable detergents preferred over non-biodegradable ones?"]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Classify drugs on the basis of their pharmacological effect with one example of each.",
          "Explain the preparation of soap by saponification with the reaction.",
          "Explain the cleansing action of soap with the help of micelle formation.",
          "Write a note on antihistamines and their mode of action.",
          "Write a note on the types of detergents: anionic, cationic and non-ionic, with one example each.",
          "Explain the terms: (a) narrow-spectrum antibiotic  (b) broad-spectrum antibiotic  (c) bactericidal and bacteriostatic.",
          "Write a note on the artificial sweeteners aspartame, saccharin and sucralose."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Explain the classification of drugs on the basis of the drug action and the molecular targets.",
          "Explain the chemicals in food: preservatives, antioxidants, flavouring agents and colours, with examples.",
          "What are the disadvantages of soaps? How are synthetic detergents better?",
          "Write an essay on the role of chemistry in everyday life with at least four examples."]: P.Q(q)
done(P, "C11_Ch16_Chemistry_in_Everyday_Life", "Chemistry in Everyday Life")
