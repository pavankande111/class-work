from c12 import *
f, ax = plt.subplots(figsize=(3.9, 2.8), dpi=200); ax.axis("off"); ax.set_xlim(0, 5); ax.set_ylim(0, 4)
ax.plot([0.5, 0.5], [0.2, 3.8], "k-", lw=1.4); ax.annotate("", xy=(0.5, 3.95), xytext=(0.5, 3.5), arrowprops=dict(arrowstyle="-|>", color="k"))
ax.text(0.2, 2.0, "Enthalpy (H)", rotation=90, va="center", ha="center", fontsize=10)
ax.plot([1.0, 2.0], [3.0, 3.0], "k-", lw=2.4); ax.plot([3.4, 4.4], [1.1, 1.1], "k-", lw=2.4)
ax.plot([2.0, 3.4], [3.0, 1.1], color="#999", lw=1, ls=":")
ax.text(1.5, 3.25, "A", fontsize=13, fontweight="bold", color="#C00000", ha="center"); ax.text(3.9, 1.35, "B", fontsize=13, fontweight="bold", color="#C00000", ha="center")
ax.annotate("", xy=(2.7, 1.1), xytext=(2.7, 3.0), arrowprops=dict(arrowstyle="-|>", color="#1F4E79", lw=1.6)); ax.text(2.95, 2.05, "ΔH", fontsize=12, color="#1F4E79", va="center")
f1 = save(f, "enth")

P = new("Chemical Thermodynamics")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The SI unit of enthalpy is ______.", ["joule", "kelvin", "pascal", "watt"])
P.Q("For an isolated system, ______.", ["ΔU = 0", "ΔH = 0", "ΔS = 0", "ΔG = 0"])
P.Q("The relation between ΔH and ΔU for a reaction involving gases is ______.", ["ΔH = ΔU + Δn<sub>g</sub>RT", "ΔH = ΔU – Δn<sub>g</sub>RT", "ΔH = ΔU × Δn<sub>g</sub>RT", "ΔH = ΔU"])
P.Q("The standard enthalpy of formation of an element in its standard state is ______.", ["positive", "negative", "zero", "unity"])
P.Q("A reaction is spontaneous at all temperatures if ______.", ["ΔH > 0 and ΔS < 0", "ΔH < 0 and ΔS > 0", "ΔH > 0 and ΔS > 0", "ΔH < 0 and ΔS < 0"])
P.Q("Which of the following is a state function?", ["Heat", "Work", "Enthalpy", "None of these"])
P.Q("The work done by a gas in a free expansion into vacuum is ______.", ["positive", "negative", "zero", "infinite"])
P.Q("According to the third law of thermodynamics, the entropy of a perfect crystal at 0 K is ______.", ["maximum", "zero", "unity", "infinite"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("A system that can exchange neither energy nor matter with its surroundings is called an ______ system.")
P.Q("The heat absorbed at constant pressure is equal to the change in ______.")
P.Q("Gibbs energy change at equilibrium is ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Internal energy is an extensive property.")
P.Q("Heat and work are state functions.")
P.Q("The entropy of a system increases when a solid melts.")
P.sub("Match the pairs:")
P.Q("Match the processes in Column A with their conditions in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Isothermal process", "a. q = 0"), ("2. Adiabatic process", "b. ΔT = 0"), ("3. Isochoric process", "c. ΔV = 0"), ("4. Isobaric process", "d. ΔP = 0")])
P.sub("Name the following:")
P.Q("The law stating that the enthalpy change of a reaction is the same whether it takes place in one step or in several steps.")
P.Q("The thermodynamic quantity that is a measure of the randomness of a system.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows the enthalpy change in a chemical reaction in which A is the reactant and B is the product.", keep=True); P.picture(f1, 6.5)
P.parts(["(a) Is the reaction exothermic or endothermic?", "(b) What is the sign of ΔH?"])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["State the first law of thermodynamics and write its mathematical form.",
          "Distinguish between intensive and extensive properties with two examples each.",
          "Define: (a) standard enthalpy of combustion  (b) standard enthalpy of formation.",
          "State Hess’s law of constant heat summation.",
          "Define entropy. Predict the sign of ΔS for the reaction N<sub>2</sub>O<sub>4</sub>(g) → 2NO<sub>2</sub>(g).",
          "Calculate ΔU for a reaction at 298 K in which ΔH = –92 kJ and Δn<sub>g</sub> = –2. (R = 8.314 J K<sup>–1</sup> mol<sup>–1</sup>)",
          "Write the Gibbs–Helmholtz equation. State the condition for spontaneity.",
          "What is a spontaneous process? Give two examples.",
          "Calculate the work done when 2 mol of an ideal gas expands isothermally against a constant external pressure of 1 atm from 10 L to 20 L. (1 L atm = 101.3 J)"]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Explain the types of thermodynamic systems with examples.",
          "Derive the relation ΔH = ΔU + Δn<sub>g</sub>RT.",
          "Calculate ΔG° for a reaction at 298 K if ΔH° = –92.2 kJ and ΔS° = –198.3 J K<sup>–1</sup>. Is the reaction spontaneous?",
          "Using Hess’s law, calculate ΔH for C(s) + ½O<sub>2</sub>(g) → CO(g), given: C(s) + O<sub>2</sub>(g) → CO<sub>2</sub>(g), ΔH = –393.5 kJ and CO(g) + ½O<sub>2</sub>(g) → CO<sub>2</sub>(g), ΔH = –283.0 kJ.",
          "Explain the second law of thermodynamics in terms of the entropy change of the universe.",
          "Explain the Born–Haber cycle for the lattice enthalpy of NaCl.",
          "Explain the effect of temperature on the spontaneity of a reaction with the help of the signs of ΔH and ΔS."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Explain the calculation of the work done in the reversible and irreversible isothermal expansion of an ideal gas.",
          "A 50 g piece of metal at 100 °C is dropped into 100 g of water at 25 °C. The final temperature is 30 °C. Calculate the specific heat of the metal. (specific heat of water = 4.18 J g<sup>–1</sup> K<sup>–1</sup>)",
          "Explain the standard enthalpies of formation, combustion, atomisation and solution with one example each.",
          "Explain the relation between ΔG° and the equilibrium constant K."]: P.Q(q)
done(P, "C12_Ch04_Chemical_Thermodynamics", "Chemical Thermodynamics")
