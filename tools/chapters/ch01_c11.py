from c11 import *
figs.hub(f"{T}/matter.png", "Matter", ["Pure substances", "____", "Elements", "____", "Homogeneous\nmixtures", "____"], w=7.4, h=3.4, fs=9)

P = new("Some Basic Concepts of Chemistry")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The number of particles in one mole of a substance is ______.", ["6.022 × 10<sup>22</sup>", "6.022 × 10<sup>23</sup>", "6.022 × 10<sup>24</sup>", "3.011 × 10<sup>23</sup>"])
P.Q("The molar mass of water (H = 1, O = 16) is ______.", ["16 g/mol", "17 g/mol", "18 g/mol", "20 g/mol"])
P.Q("The volume occupied by one mole of any gas at STP is ______.", ["11.2 L", "22.4 L", "44.8 L", "1 L"])
P.Q("The law of definite proportions was given by ______.", ["Dalton", "Proust", "Gay-Lussac", "Avogadro"])
P.Q("Which of the following is a heterogeneous mixture?", ["Air", "Sugar solution", "Sand and water", "Brass"])
P.Q("The empirical formula of glucose (C<sub>6</sub>H<sub>12</sub>O<sub>6</sub>) is ______.", ["CH<sub>2</sub>O", "C<sub>2</sub>H<sub>4</sub>O<sub>2</sub>", "CHO", "C<sub>3</sub>H<sub>6</sub>O<sub>3</sub>"])
P.Q("The number of moles in 49 g of H<sub>2</sub>SO<sub>4</sub> (molar mass 98 g/mol) is ______.", ["0.25", "0.5", "1", "2"])
P.Q("The law of multiple proportions is illustrated by ______.", ["H<sub>2</sub>O and D<sub>2</sub>O", "CO and CO<sub>2</sub>", "NaCl and KCl", "O<sub>2</sub> and O<sub>3</sub>"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The SI unit of the amount of a substance is ______.")
P.Q("The mass of one mole of atoms of an element is called its ______ mass.")
P.Q("The limiting reagent decides the amount of ______ formed in a reaction.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Mass is neither created nor destroyed in a chemical reaction.")
P.Q("Equal volumes of all gases under the same conditions contain an equal number of molecules.")
P.Q("The molecular mass of a compound is always equal to its empirical formula mass.")
P.sub("Match the pairs:")
P.Q("Match the laws in Column A with their statements in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Law of conservation of mass", "a. Volumes of gases react in simple whole-number ratios"), ("2. Law of definite proportions", "b. Total mass of reactants equals total mass of products"), ("3. Gay-Lussac’s law of gaseous volumes", "c. A compound always has the same elements in a fixed mass ratio"), ("4. Avogadro’s law", "d. Equal volumes of gases contain equal numbers of molecules")], widths=[6.0, 11.0])
P.sub("Name the following:")
P.Q("The reagent that is completely consumed in a reaction.")
P.Q("The scientist who proposed that equal volumes of gases contain equal numbers of molecules.")
P.sub("Observe the figure and answer:")
P.Q("Complete the classification of matter shown in the figure.", keep=True); P.picture(f"{T}/matter.png", 11.0)
P.parts(["(a) Name the three blank boxes.", "(b) Give one example of a substance from each blank box."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["State the law of conservation of mass with an example.",
          "State the law of multiple proportions. Illustrate it with the oxides of carbon (CO and CO<sub>2</sub>).",
          "Define: (a) mole  (b) molar mass.",
          "Distinguish between empirical formula and molecular formula.",
          "Calculate the number of molecules in 0.5 mol of CO<sub>2</sub>. (N<sub>A</sub> = 6.022 × 10<sup>23</sup> mol<sup>–1</sup>)",
          "Calculate the number of moles in 11 g of CO<sub>2</sub>. (C = 12, O = 16)",
          "What is the mass of 3.011 × 10<sup>22</sup> atoms of carbon? (C = 12)",
          "Find the mass percentage of hydrogen and oxygen in water. (H = 1, O = 16)",
          "What volume will 0.25 mol of nitrogen gas occupy at STP? (Molar volume = 22.4 L)"]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["A compound contains 40% carbon, 6.67% hydrogen and 53.33% oxygen. Find its empirical formula. (C = 12, H = 1, O = 16)",
          "Calculate the mass of ammonia obtained when 28 g of nitrogen reacts with 6 g of hydrogen: N<sub>2</sub> + 3H<sub>2</sub> → 2NH<sub>3</sub>. (N = 14, H = 1)",
          "Calculate the number of atoms in 9 g of water. (H = 1, O = 16, N<sub>A</sub> = 6.022 × 10<sup>23</sup>)",
          "State and explain Gay-Lussac’s law of combining volumes with the reaction of hydrogen and chlorine.",
          "Explain Dalton’s atomic theory. Mention any two of its limitations.",
          "Calculate the molarity of a solution containing 4 g of NaOH in 500 mL of the solution. (Na = 23, O = 16, H = 1)",
          "Define the limiting reagent. In the reaction 2H<sub>2</sub> + O<sub>2</sub> → 2H<sub>2</sub>O, which reagent is limiting when 4 g of H<sub>2</sub> reacts with 16 g of O<sub>2</sub>? (H = 1, O = 16)"]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Explain the classification of matter into elements, compounds and mixtures with examples.",
          "A compound has the empirical formula CH<sub>2</sub>O and a molar mass of 180 g/mol. Find its molecular formula. Also calculate the number of moles in 90 g of the compound.",
          "Calculate (i) the mass of CO<sub>2</sub> produced and (ii) the volume of CO<sub>2</sub> at STP produced by the complete combustion of 44 g of propane: C<sub>3</sub>H<sub>8</sub> + 5O<sub>2</sub> → 3CO<sub>2</sub> + 4H<sub>2</sub>O. (C = 12, H = 1, O = 16)",
          "Explain the concept of the mole and Avogadro’s number. How are the mass, the number of particles and the volume of a gas at STP related to the number of moles?"]: P.Q(q)
done(P, "C11_Ch01_Some_Basic_Concepts_of_Chemistry", "Some Basic Concepts of Chemistry")
