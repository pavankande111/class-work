from c11 import *
# F1: Daniell-type cell with labels P, Q, R
f, ax = canvas(5.4, 3.6)
for x0, col in [(0.0, "#E7E6E6"), (4.0, "#BDD7EE")]:
    ax.add_patch(Rectangle((x0, 0), 3.0, 2.6, fc="white", ec=INK, lw=1.8))
    ax.add_patch(Rectangle((x0 + 0.05, 0.05), 2.9, 1.9, fc=col, ec="none"))
ax.add_patch(Rectangle((1.2, 0.3), 0.4, 3.0, fc="#A6A6A6", ec=INK, lw=1.3))   # Zn
ax.add_patch(Rectangle((5.4, 0.3), 0.4, 3.0, fc="#C55A11", ec=INK, lw=1.3))   # Cu
line(ax, (1.4, 3.3), (1.4, 4.2)); line(ax, (5.6, 3.3), (5.6, 4.2)); line(ax, (1.4, 4.2), (2.9, 4.2)); line(ax, (5.6, 4.2), (4.1, 4.2))
ax.add_patch(Circle((3.5, 4.2), 0.6, fc="white", ec=INK, lw=1.6)); txt(ax, (3.5, 4.2), "V", fs=14, fontweight="bold")
# salt bridge (inverted U)
th = np.linspace(0, math.pi, 40); line(ax, (2.3, 1.2), (2.3, 2.2)); line(ax, (4.7, 1.2), (4.7, 2.2))
ax.plot(3.5 + 1.2 * np.cos(th), 2.2 + 0.9 * np.sin(th), color=INK, lw=1.6)
txt(ax, (1.5, 0.85), "ZnSO₄", fs=8); txt(ax, (5.5, 0.85), "CuSO₄", fs=8)
label(ax, (1.4, 3.65), "P", (-0.5, 0.0)); label(ax, (5.6, 3.65), "Q", (0.5, 0.0)); label(ax, (3.5, 3.3), "R", (0.0, 0.0))
ax.set_xlim(-0.6, 7.0); ax.set_ylim(-0.3, 5.1)
f1 = save(f, "cell")

P = new("Redox Reactions")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The oxidation number of Mn in KMnO<sub>4</sub> is ______.", ["+2", "+4", "+6", "+7"])
P.Q("In the reaction Zn + Cu<sup>2+</sup> → Zn<sup>2+</sup> + Cu, the reducing agent is ______.", ["Zn", "Cu<sup>2+</sup>", "Zn<sup>2+</sup>", "Cu"])
P.Q("Oxidation is ______.", ["gain of electrons", "loss of electrons", "decrease in oxidation number", "gain of hydrogen"])
P.Q("The oxidation number of oxygen in H<sub>2</sub>O<sub>2</sub> is ______.", ["–2", "–1", "0", "+1"])
P.Q("The oxidation number of sulphur in H<sub>2</sub>SO<sub>4</sub> is ______.", ["+2", "+4", "+6", "–2"])
P.Q("In a galvanic cell, oxidation takes place at the ______.", ["cathode", "anode", "salt bridge", "voltmeter"])
P.Q("The standard electrode potential of the standard hydrogen electrode (SHE) is ______.", ["1.0 V", "0.0 V", "–1.0 V", "0.34 V"])
P.Q("The function of the salt bridge is to ______.", ["increase the voltage", "complete the circuit and maintain electrical neutrality", "supply electrons", "act as an electrode"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The substance that gets reduced in a redox reaction is called the ______ agent.")
P.Q("The oxidation number of an element in its free state is ______.")
P.Q("The algebraic sum of the oxidation numbers of all atoms in a neutral compound is ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Oxidation and reduction always occur together.")
P.Q("The oxidation number of hydrogen in metal hydrides like NaH is +1.")
P.Q("In a galvanic cell, electrons flow from the anode to the cathode through the external circuit.")
P.sub("Match the pairs:")
P.Q("Match the compounds in Column A with the oxidation number of the element in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Cr in K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub>", "a. –3"), ("2. N in NH<sub>3</sub>", "b. +6"), ("3. Cl in HClO<sub>3</sub>", "c. +5"), ("4. Fe in Fe<sub>2</sub>O<sub>3</sub>", "d. +3")])
P.sub("Name the following:")
P.Q("The reaction in which one element is simultaneously oxidised and reduced.")
P.Q("The electrode at which reduction occurs in an electrochemical cell.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows an electrochemical cell with a zinc rod in ZnSO<sub>4</sub> solution and a copper rod in CuSO<sub>4</sub> solution.", keep=True); P.picture(f1, 9.0)
P.parts(["(a) Name the parts P, Q and R. Which one is the anode?", "(b) Write the cell reaction and calculate the standard cell potential. (E° of Cu<sup>2+</sup>/Cu = +0.34 V, Zn<sup>2+</sup>/Zn = –0.76 V)"])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Define oxidation and reduction in terms of electron transfer.",
          "Find the oxidation number of S in Na<sub>2</sub>S<sub>2</sub>O<sub>3</sub> (average) and of Cr in Cr<sub>2</sub>O<sub>7</sub><sup>2–</sup>.",
          "Identify the oxidising agent and the reducing agent in: 2Mg + O<sub>2</sub> → 2MgO.",
          "State the rules for assigning oxidation numbers (any four).",
          "What is a disproportionation reaction? Give an example.",
          "Write the half-reactions for: Zn + Cu<sup>2+</sup> → Zn<sup>2+</sup> + Cu.",
          "Define the electrode potential and the standard electrode potential.",
          "Why does a cut apple turn brown on standing in air?",
          "Calculate the oxidation number of nitrogen in NH<sub>4</sub><sup>+</sup> and NO<sub>3</sub><sup>–</sup>."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Balance the redox reaction in acidic medium by the ion–electron method: MnO<sub>4</sub><sup>–</sup> + Fe<sup>2+</sup> → Mn<sup>2+</sup> + Fe<sup>3+</sup>.",
          "Balance by the oxidation number method: Cu + HNO<sub>3</sub>(dil) → Cu(NO<sub>3</sub>)<sub>2</sub> + NO + H<sub>2</sub>O.",
          "Explain the construction and working of a Daniell cell. Write the cell notation.",
          "Calculate the standard cell potential for the cell Zn | Zn<sup>2+</sup> || Cu<sup>2+</sup> | Cu. (E° Zn<sup>2+</sup>/Zn = –0.76 V, E° Cu<sup>2+</sup>/Cu = +0.34 V)",
          "What is the electrochemical series? State two applications of it.",
          "Write a short note on the standard hydrogen electrode (SHE).",
          "Explain with an example why oxidation and reduction are complementary processes."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Explain the balancing of redox reactions by the oxidation number method with the example: Fe<sub>2</sub>O<sub>3</sub> + CO → Fe + CO<sub>2</sub>.",
          "Explain the types of redox reactions (combination, decomposition, displacement) with one example each.",
          "Explain the ion–electron method for balancing a redox reaction in basic medium with an example.",
          "Predict whether Zn can displace copper from CuSO<sub>4</sub> solution and whether Cu can displace zinc from ZnSO<sub>4</sub> solution using the standard electrode potentials. Justify."]: P.Q(q)
done(P, "C11_Ch06_Redox_Reactions", "Redox Reactions")
