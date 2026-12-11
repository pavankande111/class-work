from p1 import *
figs.hub(f"{T}/types.png", "Types of chemical\nreactions", ["Combination\nreaction", "____", "Displacement\nreaction", "____"], w=7.0, h=3.0, fs=10)
figs.flow(f"{T}/redox.png", ["Reactants", "Reaction\n(heat / light /\nelectricity)", "____"], ["", "(A) ______"], w=7.0, fs=9.5, bw=2.2, gap=1.3)

P = new("Chemical Reactions and Equations")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The reaction CaO + H<sub>2</sub>O → Ca(OH)<sub>2</sub> is a ______ reaction.", ["decomposition", "combination", "displacement", "double displacement"])
P.Q("The reaction in which heat is given out is called a(n) ______ reaction.", ["endothermic", "exothermic", "reversible", "decomposition"])
P.Q("When a zinc rod is placed in copper sulphate solution, the blue colour of the solution fades because ______.", ["zinc displaces copper", "copper displaces zinc", "zinc sulphate is blue", "no reaction occurs"])
P.Q("The white precipitate formed on mixing Na<sub>2</sub>SO<sub>4</sub> and BaCl<sub>2</sub> solutions is ______.", ["NaCl", "BaSO<sub>4</sub>", "BaCl<sub>2</sub>", "Na<sub>2</sub>SO<sub>4</sub>"])
P.Q("In the reaction 2Mg + O<sub>2</sub> → 2MgO, magnesium is ______.", ["reduced", "oxidised", "neither oxidised nor reduced", "a catalyst"])
P.Q("Rusting of iron is an example of ______.", ["corrosion", "rancidity", "decomposition by heat", "neutralisation"])
P.Q("The rate of a chemical reaction increases when ______.", ["the temperature is lowered", "the concentration of reactants is increased", "the catalyst is removed", "the surface area of the solid is reduced"])
P.Q("The gas evolved when calcium carbonate is heated strongly is ______.", ["oxygen", "hydrogen", "carbon dioxide", "carbon monoxide"])

P.section("SECTION B: THEORY (1 MARK)")
P.sub("Find the odd man out:")
P.Q("Rusting of iron, Burning of wood, Melting of ice, Souring of milk")
P.Q("CaCO<sub>3</sub> → CaO + CO<sub>2</sub>, 2H<sub>2</sub>O → 2H<sub>2</sub> + O<sub>2</sub>, 2Mg + O<sub>2</sub> → 2MgO, 2KClO<sub>3</sub> → 2KCl + 3O<sub>2</sub>")
P.sub("Complete the analogy:")
P.Q("Reactants : Left side of an equation :: Products : ______")
P.Q("Fe + CuSO<sub>4</sub> → FeSO<sub>4</sub> + Cu : Displacement reaction :: AgNO<sub>3</sub> + NaCl → AgCl + NaNO<sub>3</sub> : ______")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("A balanced chemical equation has the same number of atoms of each element on both sides.")
P.Q("Respiration is an endothermic reaction.")
P.Q("Oxidation is the gain of oxygen or loss of electrons.")
P.sub("Match the pairs:")
P.Q("Match the reactions in Column A with their types in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. 2H<sub>2</sub> + O<sub>2</sub> → 2H<sub>2</sub>O", "a. Decomposition"), ("2. 2H<sub>2</sub>O → 2H<sub>2</sub> + O<sub>2</sub>", "b. Double displacement"), ("3. Zn + H<sub>2</sub>SO<sub>4</sub> → ZnSO<sub>4</sub> + H<sub>2</sub>", "c. Combination"), ("4. NaCl + AgNO<sub>3</sub> → AgCl + NaNO<sub>3</sub>", "d. Displacement")])
P.sub("Name the following:")
P.Q("The insoluble solid substance formed during a reaction in solution.")
P.Q("The process of spoiling of fats and oils, which gives them a bad smell and taste.")
P.Q("The substance that changes the rate of a reaction without itself undergoing any permanent change.")
P.sub("Observe the figure and answer:")
P.Q("Complete the concept map of the types of chemical reactions.", keep=True); P.picture(f"{T}/types.png", 9.0)
P.parts(["(a) Write the names of the two blank boxes.", "(b) Give one example of the reaction in the second blank box."])

P.section("SECTION C: THEORY & NUMERICALS (2 MARKS)")
for q in ["Balance the following equation: Fe + H<sub>2</sub>O → Fe<sub>3</sub>O<sub>4</sub> + H<sub>2</sub>",
          "Balance the following equation: Al + O<sub>2</sub> → Al<sub>2</sub>O<sub>3</sub>",
          "Write the balanced equation for the reaction of zinc with copper sulphate solution. Name the type of reaction.",
          "Distinguish between exothermic and endothermic reactions with one example of each.",
          "Distinguish between oxidation and reduction.",
          "What is a balanced chemical equation? Why should a chemical equation be balanced?",
          "What is rancidity? State any two methods of preventing it.",
          "What is corrosion? Name the chemical formed when iron rusts.",
          "Give scientific reasons: Quicklime is added slowly to water while preparing slaked lime.",
          "Give scientific reasons: Reactions in which a precipitate is formed are called double displacement reactions.",
          "State any two factors that affect the rate of a chemical reaction. Give one example of each."]: P.Q(q)
P.Q("Identify the type of each reaction in the table by completing the last column.", keep=True)
P.table([("Reaction", "Type"), ("CaCO<sub>3</sub> → CaO + CO<sub>2</sub>", "______"), ("Mg + 2HCl → MgCl<sub>2</sub> + H<sub>2</sub>", "______"), ("N<sub>2</sub> + 3H<sub>2</sub> → 2NH<sub>3</sub>", "______"), ("BaCl<sub>2</sub> + Na<sub>2</sub>SO<sub>4</sub> → BaSO<sub>4</sub> + 2NaCl", "______")], widths=[10, 6])

P.section("SECTION D: THEORY & NUMERICALS (3 MARKS)")
for q in ["Explain the four rules to be followed while writing a chemical equation, with a suitable example.",
          "Describe an activity to show that a chemical change takes place when lead nitrate solution is mixed with potassium iodide solution. Write the balanced equation.",
          "Explain combination reaction and decomposition reaction with one balanced equation for each.",
          "Explain displacement and double displacement reactions with one balanced equation for each.",
          "In the reaction CuO + H<sub>2</sub> → Cu + H<sub>2</sub>O, identify the substance oxidised, the substance reduced, the oxidising agent and the reducing agent.",
          "Explain the effect of (i) concentration, (ii) temperature and (iii) catalyst on the rate of a chemical reaction."]: P.Q(q)

P.section("SECTION E: LONG ANSWER (4 MARKS)")
for q in ["What is meant by an exothermic reaction and an endothermic reaction? Give two examples of each from daily life.",
          "Explain with examples the types of chemical reactions on the basis of the way in which the reactants combine and the products form.",
          "Explain the importance of the rate of a chemical reaction from the environmental point of view with any two examples (such as ozone layer depletion and acid rain)."]: P.Q(q)
done(P, "P1_Ch03_Chemical_Reactions_and_Equations", "Chemical Reactions and Equations")
