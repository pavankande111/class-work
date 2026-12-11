from c11 import *
# F1: calibration graph, absorbance vs concentration
f, ax = plt.subplots(figsize=(4.0, 2.8), dpi=200)
cs = [0, 2, 4, 6, 8]; ab = [0, 0.2, 0.4, 0.6, 0.8]
ax.plot(cs, ab, "o-", color="#1F4E79", lw=1.8); ax.set_xlabel("Concentration (ppm)", fontsize=9); ax.set_ylabel("Absorbance", fontsize=9)
ax.set_xticks(cs); ax.set_yticks([0, 0.2, 0.4, 0.6, 0.8]); ax.tick_params(labelsize=8); ax.grid(True, color="#DDD", lw=0.6)
for s in ("top", "right"): ax.spines[s].set_visible(False)
f1 = save(f, "calib")

P = new("Introduction to Analytical Chemistry")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The number of significant figures in 0.00250 is ______.", ["2", "3", "5", "6"])
P.Q("Qualitative analysis deals with the ______ of a sample.", ["amount of components", "identification of components", "mass", "density"])
P.Q("The closeness of a measured value to the true value is called ______.", ["precision", "accuracy", "error", "deviation"])
P.Q("Molality is the number of moles of solute per ______.", ["litre of solution", "kg of solvent", "kg of solution", "litre of solvent"])
P.Q("The sum of mole fractions of all components in a solution is ______.", ["0", "1", "100", "depends on the solution"])
P.Q("Parts per million (ppm) is ______.", ["mass of solute / mass of solution × 10<sup>6</sup>", "moles of solute / litre", "mass of solute / volume × 100", "moles of solute × 10<sup>6</sup>"])
P.Q("A solution is diluted. The product M<sub>1</sub>V<sub>1</sub> = ______.", ["M<sub>2</sub>V<sub>2</sub>", "M<sub>2</sub> + V<sub>2</sub>", "M<sub>2</sub>/V<sub>2</sub>", "V<sub>2</sub>/M<sub>2</sub>"])
P.Q("The reading 25.0 mL has ______ significant figures.", ["1", "2", "3", "4"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The branch of chemistry that deals with the identification and the amount of the components of a sample is called ______ chemistry.")
P.Q("The difference between the measured value and the true value is called the ______.")
P.Q("The number of significant figures in 2500.0 is ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Precision and accuracy mean the same thing.")
P.Q("The molarity of a solution changes with temperature.")
P.Q("Zeros between two non-zero digits are significant.")
P.sub("Match the pairs:")
P.Q("Match the terms in Column A with their definitions in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Molarity", "a. moles of solute per kg of solvent"), ("2. Molality", "b. moles of solute per litre of solution"), ("3. Mole fraction", "c. moles of a component / total moles"), ("4. ppm", "d. mass of solute per 10<sup>6</sup> parts of solution")], widths=[4.5, 12.5])
P.sub("Name the following:")
P.Q("The error that arises due to a faulty instrument and remains the same in every measurement.")
P.Q("The reagent used to carry out a quantitative reaction in a titration from the burette.")
P.sub("Observe the figure and answer:")
P.Q("The graph shows the calibration of an instrument: absorbance against concentration of a standard solution.", keep=True); P.picture(f1, 7.0)
P.parts(["(a) Is the relation between absorbance and concentration linear?", "(b) An unknown sample shows an absorbance of 0.5. Find its concentration from the graph."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Distinguish between accuracy and precision.",
          "What is the difference between qualitative and quantitative analysis?",
          "Round off 5.3647 to three significant figures and 0.002845 to two significant figures.",
          "Define: (a) molality  (b) mole fraction.",
          "36 g of water and 46 g of ethanol are mixed. Find the mole fraction of each. (H = 1, O = 16, C = 12)",
          "Calculate the molality of a solution of 4 g of NaOH in 100 g of water. (Na = 23, O = 16, H = 1)",
          "How much volume of 5 M HCl is needed to prepare 100 mL of 0.5 M HCl?",
          "Four students measured the mass of an object as 10.2 g, 10.3 g, 10.1 g and 10.2 g. Find the mean mass.",
          "The true value of a quantity is 20.0 g and the measured value is 19.6 g. Find the absolute error and the percentage error."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Explain the types of errors (systematic and random) with examples.",
          "State the rules for determining significant figures with one example for each rule.",
          "A compound has an empirical formula CH<sub>2</sub>O and a molar mass of 180 g/mol. Find its molecular formula. (C = 12, H = 1, O = 16)",
          "Calculate the mass of CO<sub>2</sub> obtained from the complete combustion of 44 g of propane: C<sub>3</sub>H<sub>8</sub> + 5O<sub>2</sub> → 3CO<sub>2</sub> + 4H<sub>2</sub>O.",
          "The density of a 3 M solution of NaCl is 1.25 g/mL. Calculate the molality of the solution. (Na = 23, Cl = 35.5)",
          "Explain the use of a graph in analysis. How is a calibration curve used to find the concentration of an unknown solution?",
          "Calculate the molarity of a solution prepared by dissolving 5.3 g of Na<sub>2</sub>CO<sub>3</sub> in water to make 250 mL of the solution. (Na = 23, C = 12, O = 16)"]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Explain the stoichiometric calculations using the mole method. Illustrate with the reaction 2H<sub>2</sub> + O<sub>2</sub> → 2H<sub>2</sub>O for 10 g of hydrogen.",
          "Define molarity, molality, mole fraction and ppm. Write the formula for each.",
          "A solution contains 20 g of glucose in 180 g of water. Calculate (i) the mole fraction of glucose and water and (ii) the molality. (C<sub>6</sub>H<sub>12</sub>O<sub>6</sub> = 180)",
          "Write a note on the mathematical operations (addition, subtraction, multiplication and division) with significant figures. Solve: 12.11 + 18.0 + 1.012."]: P.Q(q)
done(P, "C11_Ch02_Introduction_to_Analytical_Chemistry", "Introduction to Analytical Chemistry")
