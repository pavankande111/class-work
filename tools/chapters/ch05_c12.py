from c12 import *
f, ax = plt.subplots(figsize=(5.4, 3.4), dpi=200); ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(-0.2, 8.2); ax.set_ylim(-0.3, 5.2)
for x0, col in [(0.4, "#EAF2F8"), (4.6, "#E8F6F3")]:
    ax.add_patch(Rectangle((x0, 0.2), 3.0, 2.2, fc=col, ec=INK, lw=1.5))
ax.add_patch(Rectangle((0.9, 0.3), 0.3, 3.1, fc="#9AA5B1", ec=INK)); ax.add_patch(Rectangle((6.8, 0.3), 0.3, 3.1, fc="#C97B4A", ec=INK))
ax.text(1.55, 1.3, "Zn", fontsize=10, ha="left", va="center", fontweight="bold"); ax.text(6.5, 1.3, "Cu", fontsize=10, ha="right", va="center", fontweight="bold")
ax.text(1.9, 0.5, "ZnSO₄(aq)", fontsize=9, ha="center"); ax.text(6.0, 0.5, "CuSO₄(aq)", fontsize=9, ha="center")
ax.plot([1.05, 1.05, 3.5], [3.4, 4.3, 4.3], "k-", lw=1.5); ax.plot([4.5, 6.95, 6.95], [4.3, 4.3, 3.4], "k-", lw=1.5)
ax.add_patch(Circle((4.0, 4.3), 0.5, fc="white", ec=INK, lw=1.5)); ax.text(4.0, 4.3, "V", fontsize=13, ha="center", va="center", fontweight="bold")
ax.annotate("", xy=(2.9, 4.3), xytext=(1.9, 4.3), arrowprops=dict(arrowstyle="-|>", color="#C00000", lw=1.8)); ax.text(2.4, 4.62, "e⁻", fontsize=11, color="#C00000", ha="center")
ax.plot([2.6, 2.6, 5.4, 5.4], [1.2, 3.0, 3.0, 1.2], color=INK, lw=9, solid_capstyle="butt", solid_joinstyle="miter")
ax.plot([2.6, 2.6, 5.4, 5.4], [1.2, 3.0, 3.0, 1.2], color="#FFF2CC", lw=6.5, solid_capstyle="butt", solid_joinstyle="miter")
ax.text(4.0, 3.3, "KNO₃ (aq)", fontsize=8, ha="center", va="center")
ax.text(0.5, 3.9, "P", fontsize=13, fontweight="bold", color="#C00000", ha="center"); ax.text(7.5, 3.9, "Q", fontsize=13, fontweight="bold", color="#C00000", ha="center")
ax.text(4.0, 2.35, "R", fontsize=13, fontweight="bold", color="#C00000", ha="center")
f1 = save(f, "cell")
f, ax = plt.subplots(figsize=(3.7, 2.8), dpi=200); ax.axis("off")
ax.text(0.5, 0.5, "x", alpha=0); plt.close(f)

P = new("Electrochemistry")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("In a galvanic cell, the electrode at which oxidation takes place is called the ______.", ["cathode", "anode", "salt bridge", "electrolyte"])
P.Q("The standard electrode potential of the standard hydrogen electrode (SHE) is ______.", ["+1.00 V", "–1.00 V", "0.00 V", "+0.76 V"])
P.Q("The SI unit of molar conductivity is ______.", ["S m<sup>–1</sup>", "S m<sup>2</sup> mol<sup>–1</sup>", "S m mol<sup>–1</sup>", "ohm m"])
P.Q("The charge carried by one mole of electrons is ______.", ["96500 C", "9650 C", "1.6 × 10<sup>–19</sup> C", "6.022 × 10<sup>23</sup> C"])
P.Q("The Nernst equation for a cell at 298 K is E = E° – (0.0592/n) log Q. For the cell reaction at equilibrium, E = ______.", ["E°", "1", "0", "∞"])
P.Q("During the electrolysis of molten NaCl, the product obtained at the cathode is ______.", ["Cl<sub>2</sub>", "Na", "H<sub>2</sub>", "O<sub>2</sub>"])
P.Q("The molar conductivity of a weak electrolyte ______ on dilution.", ["decreases", "increases", "remains constant", "becomes zero"])
P.Q("In a lead–acid storage battery, the anode is ______.", ["Pb", "PbO<sub>2</sub>", "Pt", "Cu"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The reciprocal of resistivity is called ______.")
P.Q("According to Kohlrausch’s law, Λ°<sub>m</sub> of an electrolyte is the sum of the limiting molar conductivities of its ______ and ______.")
P.Q("The cell used in space vehicles that converts the chemical energy of H<sub>2</sub> and O<sub>2</sub> directly to electricity is the ______ cell.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("A galvanic cell converts electrical energy into chemical energy.")
P.Q("The conductivity of an electrolytic solution decreases on dilution.")
P.Q("Rusting of iron is an electrochemical process.")
P.sub("Match the pairs:")
P.Q("Match the batteries in Column A with their anodes / electrolytes in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Dry cell (Leclanché cell)", "a. Zinc container as anode"), ("2. Lead–acid battery", "b. Lead anode in H<sub>2</sub>SO<sub>4</sub>"), ("3. Mercury cell", "c. Zn–Hg amalgam anode, KOH electrolyte"), ("4. Ni–Cd cell", "d. Cadmium anode")])
P.sub("Name the following:")
P.Q("The device that connects the two half cells and maintains electrical neutrality.")
P.Q("The law stating that the mass of a substance deposited during electrolysis is proportional to the quantity of charge passed.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows a Zn–Cu galvanic cell. P and Q are the electrodes and R is a connecting device.", keep=True); P.picture(f1, 9.0)
P.parts(["(a) Name the parts R and V.", "(b) Which electrode, P or Q, is the anode? Write its half-reaction.", "(c) In which direction do the electrons flow in the external wire?"])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Distinguish between galvanic and electrolytic cells (any two points).",
          "State Faraday’s first and second laws of electrolysis.",
          "Define: (a) conductivity  (b) molar conductivity.",
          "Write the cell reaction and the cell notation for the Daniell cell.",
          "Calculate the standard EMF of the cell Zn | Zn<sup>2+</sup> || Cu<sup>2+</sup> | Cu. (E°<sub>Zn<sup>2+</sup>/Zn</sub> = –0.76 V, E°<sub>Cu<sup>2+</sup>/Cu</sub> = +0.34 V)",
          "State Kohlrausch’s law of independent migration of ions.",
          "What is a fuel cell? Write the reactions at its electrodes.",
          "What is corrosion? Write any two methods of preventing it.",
          "Calculate the charge required to deposit 1 mol of Al from molten Al<sub>2</sub>O<sub>3</sub>. (F = 96500 C mol<sup>–1</sup>)"]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Write the Nernst equation and explain the terms. Write it for the Daniell cell.",
          "Calculate the mass of copper deposited when a current of 2 A is passed through CuSO<sub>4</sub> solution for 965 seconds. (Cu = 63.5; F = 96500 C mol<sup>–1</sup>)",
          "Explain the variation of the conductivity and the molar conductivity of an electrolyte with dilution.",
          "Explain the construction and working of a lead storage battery with the cell reactions.",
          "Explain the electrolysis of aqueous sodium chloride with the reactions at the electrodes.",
          "Explain the relation between the standard EMF of a cell and the Gibbs energy change.",
          "The resistance of a conductivity cell filled with 0.1 M KCl is 100 Ω and the cell constant is 1.29 cm<sup>–1</sup>. Calculate the conductivity of the solution."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Describe the standard hydrogen electrode and explain how it is used to determine the standard electrode potential of a metal.",
          "Explain the electrochemical theory of rusting of iron with the reactions.",
          "Calculate the EMF of the cell Zn | Zn<sup>2+</sup>(0.1 M) || Cu<sup>2+</sup>(0.01 M) | Cu at 298 K. (E° of the cell = 1.10 V)",
          "Explain the electrolytic refining of copper with the electrode reactions."]: P.Q(q)
done(P, "C12_Ch05_Electrochemistry", "Electrochemistry")
