from c12 import *
f, ax = plt.subplots(figsize=(3.9, 2.9), dpi=200)
xb = np.linspace(0, 1, 50); PA, PB = 80, 40
ax.plot(xb, (1 - xb) * PA, color="#1F4E79", lw=2); ax.plot(xb, xb * PB, color="#548235", lw=2); ax.plot(xb, (1 - xb) * PA + xb * PB, color="#C00000", lw=2)
ax.text(0.08, 62, "P", color="#1F4E79", fontsize=13, fontweight="bold"); ax.text(0.85, 28, "Q", color="#548235", fontsize=13, fontweight="bold"); ax.text(0.45, 70, "R", color="#C00000", fontsize=13, fontweight="bold")
ax.set_xlabel("Mole fraction of B (x$_B$)", fontsize=9); ax.set_ylabel("Vapour pressure", fontsize=9); ax.set_xticks([0, 1]); ax.set_xticklabels(["0", "1"]); ax.set_yticks([40, 80]); ax.set_yticklabels(["P°$_B$", "P°$_A$"]); clean(ax)
f1 = save(f, "raoult")

P = new("Solutions")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The molality of a solution is defined as the number of moles of solute per ______.", ["litre of solution", "kilogram of solvent", "kilogram of solution", "100 g of solution"])
P.Q("Raoult’s law states that the relative lowering of vapour pressure is equal to ______.", ["molality of solute", "mole fraction of solute", "mole fraction of solvent", "molarity of the solution"])
P.Q("Which of the following colligative properties is used for the determination of the molar mass of polymers?", ["Boiling point elevation", "Freezing point depression", "Osmotic pressure", "Lowering of vapour pressure"])
P.Q("The van’t Hoff factor (i) for a 0.1 m aqueous solution of NaCl (complete dissociation) is ______.", ["1", "2", "3", "0.5"])
P.Q("A solution that shows a positive deviation from Raoult’s law ______.", ["has ΔH<sub>mix</sub> < 0", "has ΔH<sub>mix</sub> > 0", "has ΔV<sub>mix</sub> = 0", "forms a maximum boiling azeotrope"])
P.Q("Henry’s law is applicable to the solubility of ______ in a liquid.", ["a solid", "a liquid", "a gas", "an ionic compound"])
P.Q("The unit of the molal elevation constant K<sub>b</sub> is ______.", ["K kg mol<sup>–1</sup>", "K mol kg<sup>–1</sup>", "mol kg<sup>–1</sup>", "K mol<sup>–1</sup>"])
P.Q("The osmotic pressure of a solution is given by ______.", ["π = CRT", "π = C/RT", "π = RT/C", "π = C + RT"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The mass of the solute in grams per 100 g of the solution is called the ______ percentage.")
P.Q("Solutions having the same osmotic pressure at a given temperature are called ______ solutions.")
P.Q("A mixture of liquids that boils at a constant temperature without change in composition is called ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Molarity of a solution does not change with temperature.")
P.Q("The freezing point of a solution is lower than that of the pure solvent.")
P.Q("The van’t Hoff factor for a non-electrolyte like glucose is 1.")
P.sub("Match the pairs:")
P.Q("Match the colligative-property expressions in Column A with the properties in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. ΔT<sub>b</sub> = K<sub>b</sub> m", "a. Osmotic pressure"), ("2. ΔT<sub>f</sub> = K<sub>f</sub> m", "b. Elevation of boiling point"), ("3. π = CRT", "c. Depression of freezing point"), ("4. (P° – P)/P° = x<sub>2</sub>", "d. Relative lowering of vapour pressure")])
P.sub("Name the following:")
P.Q("The process of flow of solvent molecules through a semipermeable membrane from a dilute to a concentrated solution.")
P.Q("The process used to desalinate sea water by applying a pressure greater than the osmotic pressure.")
P.sub("Observe the figure and answer:")
P.Q("The graph shows the variation of vapour pressure with the mole fraction of B for an ideal solution of two volatile liquids A and B at constant temperature. P and Q are the partial pressures of A and B, and R is the total pressure.", keep=True); P.picture(f1, 7.0)
P.parts(["(a) Which line represents the partial pressure of A?", "(b) Which law is obeyed by the lines P and Q?", "(c) What is the total vapour pressure when x<sub>B</sub> = 1?"])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["State Raoult’s law for a solution containing a non-volatile solute.",
          "State Henry’s law. Give two applications of it.",
          "What are colligative properties? Name any two.",
          "Distinguish between ideal and non-ideal solutions (any two points).",
          "Define molarity and molality. Which of them depends on temperature?",
          "What is the van’t Hoff factor? How is it related to the degree of dissociation?",
          "Calculate the molality of a solution containing 18 g of glucose (molar mass 180 g mol<sup>–1</sup>) in 500 g of water.",
          "Define: (a) isotonic solution  (b) azeotrope.",
          "Calculate the mole fraction of ethanol in a solution containing 46 g ethanol and 54 g water. (C = 12, H = 1, O = 16)"]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Derive the expression for the elevation of the boiling point of a solution in terms of its molality.",
          "Explain positive and negative deviations from Raoult’s law with one example each.",
          "Calculate the osmotic pressure of a 0.1 M glucose solution at 300 K. (R = 0.0821 L atm K<sup>–1</sup> mol<sup>–1</sup>)",
          "18 g of glucose is dissolved in 1 kg of water. Calculate the boiling point of the solution. (K<sub>b</sub> of water = 0.52 K kg mol<sup>–1</sup>; boiling point of water = 373.15 K)",
          "Explain the reverse osmosis and write its uses.",
          "Explain the abnormal molar masses of solutes that associate or dissociate in solution.",
          "A 0.01 m aqueous solution of KCl freezes at –0.0367 °C. Calculate the van’t Hoff factor. (K<sub>f</sub> of water = 1.86 K kg mol<sup>–1</sup>)"]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Explain the depression of the freezing point and derive the relation ΔT<sub>f</sub> = K<sub>f</sub> m.",
          "Explain the determination of the molar mass of a solute using the osmotic pressure measurement.",
          "The vapour pressure of pure water at 298 K is 23.8 mm Hg. Calculate the vapour pressure of a solution containing 1 mole of a non-volatile solute in 9 moles of water.",
          "Explain the different ways of expressing the concentration of a solution: mass percentage, mole fraction, molarity, molality and ppm."]: P.Q(q)
done(P, "C12_Ch02_Solutions", "Solutions")
