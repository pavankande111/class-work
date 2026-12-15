"""Gurukul NOTES – Chemistry XI, Ch 2 Introduction to Analytical Chemistry."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nf
import nc11_02_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
close = lambda a, b, r=3e-3: abs(a - b) <= r * abs(b)

# ---------------- numerical checks ----------------
assert close(5.55e4 + 6.95e3, 6.245e4) and close(3.5e-2 - 5.8e-3, 2.92e-2) and close(5.6e5 * 6.9e8, 3.864e14) and close(9.8e-2 * 2.5e-6, 2.45e-7)
assert close(3.8 - 3.92, -0.12) and close(-0.12 / 3.92 * 100, -3.06)
m = (3.87 + 3.95 + 3.89) / 3; dev = [abs(x - 3.90) for x in (3.87, 3.95, 3.89)]; assert close(m, 3.90) and close(sum(dev) / 3, 0.03, 0.02) and close(0.03 / 3.9 * 100, 0.77, 0.01)
h, c, cl = 4.07 / 1.008, 24.27 / 12.01, 71.65 / 35.453; s = min(h, c, cl); assert (round(h / s), round(c / s), round(cl / s)) == (2, 1, 1)
ef = 12.01 + 2 * 1.008 + 35.453; assert close(ef, 49.48) and round(98.96 / ef) == 2
assert close(39.62 / 63, 0.629) and close(20.13 / 32, 0.629) and close(40.25 / 16, 2.516) and 63 + 32 + 64 == 159
assert 5 * 56 / 100 == 2.8 and 24 / 16 * 44 == 66 and 24 / 16 * 36 == 54 and close(112 / 44 * 2.2, 5.6)
assert close(65 / 22.4 * 0.2, 0.58) and close(0.58 / 0.635 * 100, 91.33, 2e-3)
assert close(637.2 / 17.03 / 2, 18.71) and close(1142 / 44.01, 25.95) and close(18.71 * 60.06, 1124) and close(18.71 * 44.01, 823.4) and close(1142 - 823.4, 318.6)
assert 2 / 20 * 100 == 10 and close(4 / 40 / 0.25, 0.4) and close(3 * 58.5, 175.5) and close(3 / ((1250 - 175.5) / 1000), 2.79)
# exercise
assert 25 * 56 / 100 == 14 and 12 / 16 * 36 == 27 and close(27 / 27 * 3 / 4 * 32, 24)
assert round((24.2 / 16) / (75.8 / 75) * 2) == 3                       # A2B3
assert round((20.13 / 1.008) / (79.87 / 12)) == 3                      # CH3
assert close(90 / 249.5 * 100, 36.07)
assert 63.5 + 32 + 64 + 90 == 249.5 and 46 + 12 + 48 + 180 == 286 and 56 + 32 + 64 + 2 * 18 + 32 + 64 + 108 == 392
assert 3 * 207 + 2 * 31 + 8 * 16 == 811 and 2 * 39 + 2 * 52 + 7 * 16 == 294 and 23 + 14 + 5 + 31 + 64 + 72 == 209
g = 56 + 32 + 64 + 126; assert g == 278 and close(4.54 * 56 / g, 0.915, 2e-3) and close(4.54 * 126 / g, 2.058, 2e-3)
assert close(4 * 55.84 / 0.00335, 66674.6, 1e-5)
na, cc, o = 43.4 / 23, 11.3 / 12, 45.3 / 16; assert (round(na / cc), round(o / cc)) == (2, 3)
assert close((30 / 16) / (70 / 56), 1.5)                               # M2O3
fe, su, ox, w = 0.2014 / 56, 0.1153 / 32, 0.2301 / 16, 0.4532 / 18; assert (round(ox / fe), round(w / fe)) == (4, 7)
assert (round((6.7 / 1) / (20 / 12)), round((46.67 / 14) / (20 / 12)), round((26.63 / 16) / (20 / 12))) == (4, 2, 1) and 12 + 4 + 28 + 16 == 60
assert (round((9.09) / (54.55 / 12)), round((36.36 / 16) / (54.55 / 12) * 2)) == (2, 1) and 2 * 44 == 88
assert close(124 / 12, (310 - 124) / 18)                               # CH2O
assert close(19.3 * 56 / 100, 10.8) and close(34 / 342 * 12 * 32 * 24, 916.21)
assert close((38.7798 + 38.7795 + 38.7801) / 3 - 38.0015, 0.7783) and close((0.7783 - 0.7791) / 0.7791 * 100, -0.1027, 3e-3)
assert close(3.26e4 * 1.54e6, 5.02e10) and close(8.94e6 / 4.35e4, 206) and close(3.971e7 + 1.98e4, 3.973e7, 1e-4) and close(1.05e-4 - 9.7e-5, 8e-6)
E1 = nf.eq(["CaCO3"], ["CaO", "CO2"], "heat"); E2 = nf.eq(["CH4", "2O2"], ["CO2", "2H2O"]); E3 = nf.eq(["C3H8", "5O2"], ["3CO2", "4H2O"])
E4 = nf.eq(["Zn", "H2SO4"], ["ZnSO4", "H2"]); E5 = nf.eq(["2NO", "O2"], ["2NO2"]); E6 = nf.eq(["2NH3", "CO2"], ["CO(NH2)2", "H2O"])
E7 = nf.eq(["4Al", "3O2"], ["2Al2O3"]); E8 = nf.eq(["C12H22O11", "12O2"], ["12CO2", "11H2O"])

N = Notes("CHEMISTRY", "Ch2", class_label="11")
N.title("Chapter 2 : Introduction to Analytical Chemistry", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Analytical chemistry – qualitative and quantitative analysis, dry and wet methods",
      "Scientific notation, accuracy, precision, errors and deviations", "Significant figures, calculations and rounding off",
      "Percent composition, empirical and molecular formula", "Stoichiometry (mass–mass, mass–volume, volume–volume), limiting reagent",
      "Concentration of solutions – mass percent, mole fraction, molarity, molality; use of graphs"])
N.box("remember", "Why this chapter matters", ["This chapter is the <b>toolkit</b> of every chemistry numerical: how to write a number, how many digits to keep, how to get a formula from a % analysis and how to express a concentration. Molarity and molality return in Ch10, Ch12 and the whole of XII Solutions."])

N.h1("1. Analytical Chemistry")
N.box("def", "Definition", ["The branch of chemistry which deals with the study of <b>separation, identification, qualitative and quantitative determination</b> of the compositions of different substances is called <b>analytical chemistry</b>."])
N.para("It uses instruments and methods to separate, identify and quantify matter, providing chemical or physical information about a sample. <b>Qualitative analysis</b> detects the presence or absence of elements in compounds and mixtures; <b>quantitative analysis</b> determines their relative proportions.", after=2)
N.h2("Importance of analytical chemistry")
N.bullets(["Monitoring composition of <b>raw materials, intermediates and finished products</b> in industry; composition of air in streets and industrial premises.",
           "<b>Agriculture</b> – composition of soils and fertilizers.  <b>Medicine</b> – composition of medicinal preparations.",
           "Applications in <b>forensic science</b>, engineering and industry; production of new materials depends on it.",
           "It has two arms: <b>classical (wet chemical) methods</b> and <b>modern instrumental methods</b>."])
N.figure(fig["analysis"], 16.0, "Types of chemical analysis")
N.h2("2.2.1 Chemical methods of qualitative analysis")
N.para("Analysis is generally carried out on a small portion of the sample. When the amount is a few grams it is called <b>semi-microanalysis</b>. Classical qualitative methods use separations such as <b>precipitation, extraction and distillation</b>; identification depends on colour, odour, melting point, boiling point and reactivity.", after=2)
N.bullets(["<b>Dry method</b> – sample is <b>not dissolved</b>; used as <b>preliminary tests</b>.", "<b>Wet method</b> – sample is first <b>dissolved</b> and then analysed.",
           "Apparatus: test tubes, beakers, evaporating dish, crucible, spot plate, watch glass, wire gauze, water bath, burner, blow pipe, pair of tongs, centrifuge.",
           "<b>Organic</b> compounds: detect C, H, O, N, S, halogens, P (elementary analysis), then the functional group and m.p./b.p.",
           "<b>Inorganic</b> compounds: detect and confirm <b>cations and anions</b> (basic and acidic radicals)."])
N.h2("2.2.2 Chemical methods of quantitative analysis")
N.bullets(["<b>Organic:</b> (i) percentage of each constituent element, (ii) concentration of a known compound in a sample.",
           "<b>Inorganic:</b> (i) decomposition reaction – <b>gravimetric analysis</b>, (ii) reaction between two solutions till completion – <b>titrimetric (volumetric) analysis</b>.",
           "Quantities measured: <b>mass</b> (weighing machine) and <b>volume</b> (burette)."])

N.h1("2. Scientific Notation")
N.para("Chemists handle huge numbers (602 200 000 000 000 000 000 000 molecules in 2 g H₂) and tiny ones (0.000 000 000 000 000 000 000 001 66 g, mass of an H atom). So every number is written as", after=2)
N.eqn(r"$N\times10^{n}\qquad 1\leq N<10,\ \ n=$ positive or negative integer", fs=14)
N.bullets(["123.546 = 1.23546 × 10² (decimal moved <b>left</b> 2 places → exponent +2).", "0.00015 = 1.5 × 10⁻⁴ (decimal moved <b>right</b> 4 places → exponent −4)."])
N.table([["Operation", "Rule", "Textbook example"],
         ["Addition", "make exponents equal, add coefficients", "5.55 × 10⁴ + 0.695 × 10⁴ = 6.245 × 10⁴"],
         ["Subtraction", "make exponents equal, subtract", "3.5 × 10⁻² − 0.58 × 10⁻² = 2.92 × 10⁻²"],
         ["Multiplication", "multiply N’s, ADD exponents", "(5.6 × 10⁵)(6.9 × 10⁸) = 38.64 × 10¹³ = 3.864 × 10¹⁴"],
         ["Multiplication", "(negative exponents)", "(9.8 × 10⁻²)(2.5 × 10⁻⁶) = 24.50 × 10⁻⁸ = 2.45 × 10⁻⁷"],
         ["Division", "divide N’s, SUBTRACT exponents", "(8.94 × 10⁶)/(4.35 × 10⁴) = 2.06 × 10²"]], widths=[3, 5.5, 8.5])
N.shade_header()

N.h1("3. Precision, Accuracy and Errors")
N.para("The aim of a measurement is the <b>true (accepted) value</b>. <b>Accuracy</b> = nearness of the measured value to the true value (larger accuracy, smaller error). Accuracy depends on the sensitivity or <b>least count</b> – the smallest quantity an instrument can measure.", after=2)
N.figure(fig["burette"], 13.0, "Three possibilities of a burette reading 10.2 mL (textbook fig. 2.1)")
N.para("A burette has least count 0.1 mL, so a reading 10.2 mL means the true value lies between 10.1 and 10.3 mL, written <b>10.2 ± 0.1 mL</b>.", after=2)
N.box("def", "Errors", ["<b>Absolute error</b> = observed value − true value (sign tells whether result is high or low).",
      "<b>Relative error</b> = (absolute error / true value) × 100 % – more useful because it compares the error with the size of the quantity.",
      "Errors arise from the instrument, the method and inefficiency of the person measuring."])
N.para("<b>Precision</b>: when repeated readings of the same quantity agree closely they have <b>high precision</b> (reproducibility). High precision is a prerequisite for high accuracy, but precise readings may still be inaccurate (systematic error). Precision is expressed by <b>deviation</b>.", after=2)
N.figure(fig["target"], 16.0, "Accuracy versus precision – dart-board picture")
N.box("def", "Deviations", ["<b>Absolute deviation</b> = |observed value − arithmetic mean|.", "<b>Mean absolute deviation</b> = mean of all absolute deviations.",
      "<b>Relative deviation</b> = (mean absolute deviation / mean) × 100 %."])
N.example("Problem 2.5 – 10 g KClO₃ gives 3.8 g O₂; true value 3.92 g", ["Absolute error = 3.8 − 3.92 = −0.12 g (result is lower than true value).", "Relative error = −0.12 / 3.92 × 100 = −3.06 %."], "−0.12 g; −3.06 %")
N.example("Problem 2.6 – O₂ found 3.87, 3.95, 3.89 g", ["Mean = 11.71 / 3 = 3.90 g; deviations 0.03, 0.05, 0.01 g.", "Mean absolute deviation = ± 0.03 g; relative deviation = 0.03/3.9 × 100 = 0.8 %."], "± 0.03 g; 0.8 %")

N.h1("4. Significant Figures")
N.box("def", "Significant figures", ["The significant figures in a measurement are <b>all the digits known with certainty plus one uncertain digit</b>. In 10.2 ± 0.1 mL, ‘10’ is certain and ‘2’ is uncertain → 3 significant figures."])
N.figure(fig["sigfig"], 15.5, "Rules for deciding significant figures")
N.bullets(["400 g has 1 s.f.; 4.0 × 10² g has 2; 4.00 × 10² g has 3 – the zeros after the decimal tell that the least count is 1 g, 0.1 g, 0.01 g respectively.",
           "An instrument with a smaller least count gives more significant figures and more accuracy.",
           "Problem 2.7: 4.065 m – 4; 0.32 g – 2; 57.98 cm³ – 4; 0.02 s – 1; 4.0 × 10⁻⁴ km – 2; 604.0820 kg – 7; 307.100 × 10⁻⁵ cm – 6."])
N.h2("Calculations and rounding off")
N.para("<b>Rule:</b> the result cannot be more accurate than the <b>least accurate measurement</b> used. Extra digits in a result are not significant and must be <b>rounded off</b>:", after=2)
N.bullets(["Next digit < 5 → keep last digit unchanged: 46.32 → 46 (2 s.f.).", "Next digit ≥ 5 → increase last digit by one: 52.87 → 52.9 (3 s.f.).",
           "Problem 2.8: 1.223 → 1.2; 12.56 → 12.6; 122.17 → 122.2; 231.5 → 232."])
N.box("exam", "Board / CET tip", ["Addition/subtraction: keep as many <b>decimal places</b> as the number with the fewest decimal places. Multiplication/division: keep as many <b>significant figures</b> as the least precise number. (Standard rule, used in Q3D, Q4P–R.)"])

N.h1("5. Percent Composition, Empirical and Molecular Formula")
N.box("def", "Key terms", ["<b>Percent composition</b>: mass of each element in 100 g of the compound. If the total is less than 100, the difference is taken as <b>oxygen</b>.",
      "<b>Empirical formula</b>: the <b>simplest whole-number ratio</b> of atoms in a molecule.", "<b>Molecular formula</b>: the <b>actual number</b> of atoms of each element in a molecule.",
      "Molecular formula = r × empirical formula, where r = molar mass / empirical formula mass."])
N.eqn(r"$\%\ \mathrm{of\ element} = \dfrac{\mathrm{mass\ of\ element\ in\ 1\ mol}}{\mathrm{molar\ mass}}\times100\qquad r=\dfrac{\mathrm{molar\ mass}}{\mathrm{empirical\ formula\ mass}}$", fs=13)
N.figure(fig["empirical"], 16.0, "Steps from percent composition to molecular formula")
N.table([["Step (Problem 2.9)", "H", "C", "Cl"], ["% = g in 100 g", "4.07", "24.27", "71.65"], ["÷ atomic mass = moles", "4.04", "2.0225", "2.021"],
         ["÷ smallest (2.021)", "2", "1", "1"], ["Empirical formula", "CH₂Cl, mass 49.48", "", ""], ["r = 98.96 / 49.48 = 2", "Molecular formula C₂H₄Cl₂", "", ""]], widths=[5.5, 4, 3.5, 4])
N.shade_header()
N.example("Problem 2.10 – Cu 39.62 %, S 20.13 %, M = 159", ["O = 100 − 59.75 = 40.25 %.", "Moles: Cu 39.62/63 = 0.629; S 20.13/32 = 0.629; O 40.25/16 = 2.516 → 1 : 1 : 4.",
          "Empirical formula CuSO₄, mass 63 + 32 + 64 = 159 = molar mass, so r = 1."], "CuSO₄")
N.box("remember", "If the ratio is not whole", ["Ratios like 1 : 1.5 → multiply by 2 (2 : 3); 1 : 1.33 → ×3; 1 : 1.25 → ×4. Never round 1.5 to 2!"])

N.h1("6. Stoichiometry and Stoichiometric Calculations")
N.box("def", "Stoichiometry", ["Calculations based on a <b>balanced chemical equation</b> are called <b>stoichiometric calculations</b>. A balanced equation tells (i) the <b>moles</b> of reactants and products, (ii) their <b>relative masses</b>, (iii) the relation between <b>volumes of gases</b> at STP."])
N.para("Types: <b>mass–mass</b>, <b>mass–volume</b>, <b>volume–volume</b>. Steps: (1) write the balanced equation, (2) write moles and relative masses/volumes (22.4 L per mol gas at STP) under the formulae, (3) apply the unitary method.", after=2)
N.example("Problem 2.11 – CO₂ and H₂O from 24 g CH₄", [E2, "16 g CH₄ → 44 g CO₂ + 36 g H₂O.", "24 g → 24/16 × 44 = 66 g CO₂;  24/16 × 36 = 54 g H₂O."], "66 g CO₂, 54 g H₂O")
N.example("Problem 2.12 – CaO from 5 g CaCO₃ (mass–mass)", [E1, "100 g CaCO₃ → 56 g CaO, so 5 g → 56/100 × 5 = 2.8 g CaO."], "2.8 g CaO")
N.example("Problem 2.13 – O₂ at STP to burn 2.2 g propane (mass–volume)", [E3, "44 g propane needs 5 × 22.4 = 112 L O₂; 2.2 g needs 112/44 × 2.2 = 5.6 L."], "5.6 L O₂")
N.example("Problem 2.14 – purity of 0.635 g Zn giving 200 cm³ H₂", [E4, "22.4 L H₂ ≡ 65 g Zn, so 0.200 L ≡ 65/22.4 × 0.200 = 0.58 g pure Zn.", "Purity = 0.58/0.635 × 100 = 91.33 %."], "91.33 %")

N.h1("7. Limiting Reagent")
N.box("def", "Limiting reagent", ["Reactants are rarely taken in exact stoichiometric amounts; usually a cheaper reactant is in excess so that the expensive one is fully converted. The reactant that is <b>completely consumed first</b> stops the reaction and <b>limits the amount of product</b> – it is the <b>limiting reagent</b>. The other is the <b>excess reagent</b>."])
N.figure(fig["limiting"], 15.0, "8 mol NO + 7 mol O₂ – NO is the limiting reagent")
N.para("Method: calculate the product obtainable from <b>each</b> reactant separately; the reactant giving the <b>smaller</b> amount of product is limiting. For " + E5 + ": 8 mol NO → 8 mol NO₂, 7 mol O₂ → 14 mol NO₂, so NO is limiting.", after=2)
N.example("Problem 2.15 – urea from 637.2 g NH₃ and 1142 g CO₂", [E6, "From NH₃: 637.2/17.03 × ½ = 18.71 mol urea.  From CO₂: 1142/44.01 = 25.95 mol urea → <b>NH₃ is limiting</b>.",
          "Urea = 18.71 × 60.06 = 1124 g.  CO₂ used = 18.71 × 44.01 = 823.4 g; excess left = 1142 − 823.4 = 318.6 ≈ 319 g."], "NH₃ limiting; 1124 g urea; 319 g CO₂ left")

N.h1("8. Concentration of Solutions")
N.figure(fig["conc"], 16.0, "Four ways of expressing concentration")
N.derivation("Formulae", [("eq", r"$\mathrm{Mass\ \%}=\dfrac{\mathrm{mass\ of\ solute}}{\mathrm{mass\ of\ solution}}\times100 \qquad x_A=\dfrac{n_A}{n_A+n_B},\ \ x_A+x_B=1$"),
     ("eq", r"$M=\dfrac{\mathrm{moles\ of\ solute}}{\mathrm{volume\ of\ solution\ (L)}}\qquad m=\dfrac{\mathrm{moles\ of\ solute}}{\mathrm{mass\ of\ solvent\ (kg)}}$")])
N.bullets(["<b>Molarity depends on temperature</b> because the volume of a solution expands/contracts with temperature. <b>Molality does not</b>, because mass does not change with temperature.",
           "A <b>stock solution</b> (higher concentration) is diluted to get the desired concentration: M₁V₁ = M₂V₂."])
N.example("Problem 2.16 – 2 g A in 18 g water", ["Mass % = 2 / (2 + 18) × 100 = 10 %."], "10 %")
N.example("Problem 2.17 – 4 g NaOH in 250 mL solution", ["n = 4/40 = 0.1 mol; M = 0.1 / 0.250 = 0.4 mol L⁻¹."], "0.4 M")
N.example("Problem 2.18 – molality of 3 M NaCl, density 1.25 g mL⁻¹", ["1 L solution = 1250 g; NaCl = 3 × 58.5 = 175.5 g; water = 1074.5 g.", "m = 3 / 1.0745 = 2.79 mol kg⁻¹."], "2.79 m")

N.h1("9. Use of Graphs in Analysis")
N.para("To find a relation between two properties (e.g. volume and temperature of a fixed mass of gas), experimental points are plotted. Joining them directly gives a <b>zig-zag</b> (because of experimental errors) from which nothing can be deduced. Instead a smooth <b>average curve</b> is drawn so that the points are <b>evenly distributed</b> about it: the sum of perpendicular deviations above (positive) ≈ sum below (negative). Here the best line is straight, so <b>V ∝ T</b>.", after=2)
N.figure(fig["graph"], 16.0, "Drawing an average curve through the points (textbook fig. 2.2)")

N.box("exam", "CET / NEET / JEE corner", ["Moles of limiting reagent ÷ its coefficient is smallest → limiting.", "Mole fraction has no unit; Σx = 1.",
      "% yield = actual / theoretical × 100.", "Molarity from % and density: M = (10 × d × %w/w) / molar mass."])

N.h1("Exercise – Short Answers")
N.para("<b>Q1 MCQ:</b> A–d  B–c (colour)  C–a (kg)  D–b (3)  E–b (4)  F–c (14.0 g)  G–b (27 g)  H–d (A₂B₃: 1.01 : 1.51 = 2 : 3)  I–c (CH₃: 6.66 : 20.1 = 1 : 3)  J–c (24 g, " + E7 + ")  K–b (90/249.5 = 36 %)  L–b (graph).", after=2)
N.para("<b>Q2:</b> answered in the sections above – least count (Sec 3), significant figures and rules (Sec 4), accuracy vs precision (Sec 3), percent composition/empirical/molecular formula (Sec 5), limiting reagent (Sec 7), SI unit of mass = kilogram, mole fraction/molarity/molality (Sec 8), stoichiometry (Sec 6), rounding off – extra digits are not significant (Sec 4), molarity depends on T (Sec 8), analytical chemistry (Sec 1).", after=2)
N.table([["Q", "Answers"],
         ["3A s.f.", "4, 3, 2, 5, 3, 2, 3, 4"], ["3B (2 s.f.)", "26 mL, 0.0025 m, 1.5 × 10⁵ mg, 2.0 × 10² g"],
         ["3C (3 s.f.)", "1.43 cm³; 4.58 × 10⁴ cm; 643 cm²; 0.0390 m; 6.40 × 10⁻³ km; 0.0179 g; 7.90 × 10⁴ m; 4.22 × 10⁴; 650; 2.36 × 10⁷ mm; 0.00420 kg"],
         ["3D", "a. 9.25 × 10⁵ mL;  b. evaluate term by term, keep 1 decimal place (least precise 319.5)"],
         ["3D mol. mass", "CuSO₄·5H₂O 249.5; Na₂CO₃·10H₂O 286; Mohr’s salt 392 g mol⁻¹"],
         ["3E", "Pb₃(PO₄)₂ (811): Pb 76.57, P 7.64, O 15.78 %.  K₂Cr₂O₇ (294): K 26.53, Cr 35.37, O 38.10 %.  NaNH₄HPO₄·4H₂O (209): Na 11.00, N 6.70, H 6.22, P 14.83, O 61.24 %"],
         ["3F", "FeSO₄·7H₂O (278): Fe 20.14, S 11.51, O 63.31, H 5.04 %; in 4.54 kg: Fe 0.915 kg, water 2.058 kg"],
         ["3G", "M = 4 × 55.84 / 0.00335 = 66 674.6 g mol⁻¹"], ["3H", "Na : C : O = 1.89 : 0.94 : 2.83 = 2 : 1 : 3 → Na₂CO₃"],
         ["3I", "M : O = 1.25 : 1.875 = 2 : 3 → M₂O₃"], ["3J", "Fe : S : O : H₂O = 1 : 1 : 4 : 7 → FeSO₄ (·7H₂O)"],
         ["3K", "C : H : N : O = 1 : 4 : 2 : 1 → CH₄N₂O (= 60, r = 1, urea)"], ["3L", "C : H : O = 2 : 4 : 1 → C₂H₄O (44); r = 2 → C₄H₈O₂"],
         ["3M", "C 124 g = 10.33 mol; H₂O 186 g = 10.33 mol → C(H₂O) = CH₂O"],
         ["4A/N/O", "move decimal; e.g. 0.0003498 = 3.498 × 10⁻⁴, 3,672,199 = 3.672199 × 10⁶, 3.49 × 10⁻¹¹ = 0.0000000000349"],
         ["4B", "4, 4, 3, 3"], ["4Q", "a. 5.02 × 10¹⁰ b. 3.80 × 10¹⁷ c. 206 d. 6.03 × 10⁶"], ["4R", "a. 3.973 × 10⁷ b. 8 × 10⁻⁶ c. 4.92 × 10⁻³ d. 1.77 × 10⁶"],
         ["4S", "mean 0.7783 g – precise (readings agree within ±0.0003 g); error −0.0008 g = −0.103 % (book: 0.1027 %)"],
         ["4T", "12.6 cm accepted (metre stick reads to 0.1 cm = 1 mm); 12.65, 12.655, 126.55 mm claim more precision than possible, 12 cm too little"],
         ["4U", E1 + ": 19.3 × 56/100 = 10.8 g CaO"], ["4V", E8 + ": 34 g × 12 × 32/342 per hour × 24 = 916.21 g O₂"]], widths=[2.6, 14.4])
N.shade_header()

N.h1("Quick Revision")
N.table([["Item", "Key fact"], ["Scientific notation", "N × 10ⁿ, 1 ≤ N < 10"], ["Absolute error", "observed − true"], ["Relative error", "abs. error / true × 100 %"],
         ["Relative deviation", "mean abs. deviation / mean × 100 %"], ["Leading zeros", "not significant"], ["Empirical formula", "simplest ratio"], ["r", "molar mass / EF mass"],
         ["Limiting reagent", "consumed first, gives least product"], ["Molarity", "mol L⁻¹ – T dependent"], ["Molality", "mol kg⁻¹ – T independent"], ["Mole fraction", "no unit, Σx = 1"]], widths=[6, 11])
N.shade_header()

N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Significant figures in 0.00250 are", ["2", "3", "5", "6"], "b"), ("Closeness of repeated readings to each other is", ["accuracy", "precision", "error", "least count"], "b"),
        ("Least count of a burette is", ["1 mL", "0.1 mL", "0.01 mL", "10 mL"], "b"), ("2.35 rounded to two significant figures", ["2.3", "2.4", "2.0", "2.5"], "b"),
        ("Which is temperature dependent?", ["molality", "mole fraction", "molarity", "mass %"], "c"), ("Empirical formula of glucose C₆H₁₂O₆", ["CHO", "CH₂O", "C₂H₄O₂", "C₆H₁₂O₆"], "b"),
        ("Moles of NaOH in 500 mL of 0.2 M solution", ["0.1", "0.2", "1.0", "0.4"], "a"), ("In 2H₂ + O₂ → 2H₂O with 2 mol H₂ and 2 mol O₂, limiting reagent is", ["H₂", "O₂", "both", "H₂O"], "a"),
        ("Sum of mole fractions in a solution equals", ["0", "1", "100", "depends"], "b"), ("(2 × 10³)(3 × 10⁴) =", ["6 × 10⁷", "6 × 10¹²", "5 × 10⁷", "6 × 10¹"], "a"),
        ("Unit of molality", ["mol L⁻¹", "mol kg⁻¹", "g L⁻¹", "none"], "b"), ("Analysis using decomposition and weighing is", ["volumetric", "gravimetric", "qualitative", "dry test"], "b")])
N.answer_key()
N.coverage(["analytical chemistry", "Qualitative analysis", "quantitative analysis", "forensic", "semi-microanalysis", "Dry method", "Wet method", "precipitation", "extraction", "distillation",
    "spot plate", "centrifuge", "cations and anions", "gravimetric", "titrimetric", "Scientific notation", "true", "Accuracy", "least count", "Absolute error", "Relative error", "Precision",
    "Absolute deviation", "Mean absolute deviation", "Relative deviation", "significant figures", "rounded off", "Percent composition", "Empirical formula", "Molecular formula",
    "stoichiometric calculations", "mass–mass", "mass–volume", "volume–volume", "limiting reagent", "excess reagent", "Mass percent", "Mole fraction", "Molarity", "Molality",
    "stock solution", "zig-zag", "average curve", "V ∝ T"])
out = os.path.join(ROOT, "NOTES", "C11_Ch02_Analytical_Chemistry", "C11_Ch02_Introduction_to_Analytical_Chemistry_Notes.docx")
print(N.save(out, "Introduction to Analytical Chemistry – Notes"))
