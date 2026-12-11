from c11 import *
figs.flow(f"{T}/solvay.png", ["NaCl brine\n+ NH₃ + CO₂", "(A) ______", "Heating", "(B) ______"], ["", "", ""], w=8.4, fs=9, bw=2.1, gap=1.9)

P = new("Elements of Group 1 and 2")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The isotope of hydrogen that is radioactive is ______.", ["protium", "deuterium", "tritium", "none of these"])
P.Q("Heavy water is ______.", ["H<sub>2</sub>O", "D<sub>2</sub>O", "H<sub>2</sub>O<sub>2</sub>", "T<sub>2</sub>O only"])
P.Q("Washing soda is ______.", ["Na<sub>2</sub>CO<sub>3</sub>·10H<sub>2</sub>O", "NaHCO<sub>3</sub>", "NaOH", "Na<sub>2</sub>CO<sub>3</sub>"])
P.Q("The alkali metal having the lowest ionisation enthalpy is ______.", ["Li", "Na", "K", "Cs"])
P.Q("Sodium hydroxide is manufactured by ______.", ["Solvay process", "Castner–Kellner process", "Haber process", "contact process"])
P.Q("The flame colour of sodium is ______.", ["crimson red", "golden yellow", "apple green", "brick red"])
P.Q("Which of the following is an ionic hydride?", ["CH<sub>4</sub>", "NaH", "H<sub>2</sub>O", "NH<sub>3</sub>"])
P.Q("The volume strength of a 3% (w/v) H<sub>2</sub>O<sub>2</sub> solution is about ______.", ["10 volume", "20 volume", "3 volume", "100 volume"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The general outer electronic configuration of alkali metals is ______.")
P.Q("Quick lime is chemically ______.")
P.Q("The reagent used in the Solvay process to recover ammonia is ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Alkali metals are stored under kerosene oil.")
P.Q("Beryllium compounds are mainly ionic.")
P.Q("Lithium shows a diagonal relationship with magnesium.")
P.sub("Match the pairs:")
P.Q("Match the compounds in Column A with their common names in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. CaO", "a. Slaked lime"), ("2. Ca(OH)<sub>2</sub>", "b. Quicklime"), ("3. NaOH", "c. Caustic soda"), ("4. Na<sub>2</sub>CO<sub>3</sub>·10H<sub>2</sub>O", "d. Washing soda")])
P.sub("Name the following:")
P.Q("The three isotopes of hydrogen.")
P.Q("The chemical name of the compound LiAlH<sub>4</sub>.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows the steps of the Solvay process for the manufacture of sodium carbonate.", keep=True); P.picture(f"{T}/solvay.png", 14.0)
P.parts(["(a) Name the compounds A (precipitate) and B.", "(b) Write the reaction that occurs on heating."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Write the three isotopes of hydrogen with their mass numbers.",
          "Why are alkali metals strong reducing agents?",
          "Write the uses of washing soda (any two).",
          "Explain the diagonal relationship between Li and Mg (any two points).",
          "Give two reasons why beryllium differs from the other elements of group 2.",
          "How is hydrogen prepared in the laboratory? Write the reaction.",
          "What are the types of hydrides? Give one example of each.",
          "What is meant by ‘10 volume H<sub>2</sub>O<sub>2</sub>’?",
          "Write the reactions of sodium with water and with oxygen."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Describe the manufacture of sodium carbonate by the Solvay process with the reactions.",
          "Describe the manufacture of sodium hydroxide by the Castner–Kellner process.",
          "Explain the trends in the atomic and physical properties of group 1 elements.",
          "Explain the trends in the ionisation enthalpy and the hydration enthalpy of group 2 elements.",
          "Write the preparation, two properties and two uses of calcium carbonate.",
          "Write the structure and the uses of hydrogen peroxide. How is it prepared from barium peroxide?",
          "Write the industrial preparation of dihydrogen by the water gas shift reaction."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Explain the position of hydrogen in the periodic table with respect to alkali metals and halogens.",
          "Compare the properties of alkali metals and alkaline earth metals (atomic size, ionisation enthalpy, flame colour, reactivity with water).",
          "Explain the properties and uses of lithium aluminium hydride (LiAlH<sub>4</sub>).",
          "Write a note on the biological importance of sodium, potassium, magnesium and calcium."]: P.Q(q)
done(P, "C11_Ch08_Elements_of_Group_1_and_2", "Elements of Group 1 and 2")
