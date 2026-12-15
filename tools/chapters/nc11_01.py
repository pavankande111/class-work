"""Gurukul NOTES – Chemistry XI, Ch 1 Some Basic Concepts of Chemistry."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nf
import nc11_01_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
NA, AMU = 6.022e23, 1.66056e-24
close = lambda a, b, r=2e-3: abs(a - b) <= r * abs(b)

# ---------------- numerical checks ----------------
assert close(1.992648e-23 / 12, AMU, 1e-4)                         # 1 u
assert close(12 / 1.992648e-23, 6.0221367e23, 1e-5)                # Avogadro number from C-12
assert close(26.56896e-24 / AMU, 16.0)                             # Problem 1.1
assert close((12 * 98.892 + 13.00335 * 1.108) / 100, 12.011, 1e-4)
assert close((19.9924 * 90.92 + 20.9940 * 0.26 + 21.9914 * 8.82) / 100, 20.17, 1e-4)
assert 2 * 14 + 4 + 12 + 16 == 60 and close(72 + 5 + 35.5, 112.5) and close(63.5 + 2 * 62, 187.5) and close(40.1 + 32.1 + 64, 136.2)
assert close(32 * AMU, 53.1379e-24, 1e-4) and close(5.6 / 60, 0.0933, 3e-3) and close(0.09333 * NA, 5.62e22, 3e-3)
assert close(52 * NA, 313.144e23, 1e-4) and 52 / 4 == 13 and close(13 * NA, 78.286e23, 1e-4)
assert close(67.2 / 22.4, 3) and close(3 * NA, 18.066e23, 1e-4) and close(60 / 30 * 22.4, 44.8)
assert close(-40 * 9 / 5 + 32, -40) and close(40 * 9 / 5 + 32, 104) and close(30 * 9 / 5 + 32, 86)
assert close(100 * 16 / 18, 88.9, 1e-3)
mol = {"7 g N2": 7 / 28, "2 g H2": 2 / 2, "8 g O2": 8 / 32, "20 g NO2": 20 / 46}; assert max(mol, key=mol.get) == "2 g H2"
atoms = {"Au": 1 / 197, "Na": 1 / 23, "Li": 1 / 7, "Cl2": 2 / 71}; assert max(atoms, key=atoms.get) == "Li"
assert close(0.448 / 22.4, 0.02) and close(18 * 1.008, 18.144) and close(254 / 127 * NA, 1.2044e24, 1e-4)
assert close(5e-3 / 12, 4.16e-4, 3e-3) and close(12e-3 / 12 * NA, 6.022e20) and close(40 / (250 / 180), 28.8)
assert close(0.196 * 10.013 + 0.804 * 11.009, 10.81, 1e-3)                # book prints 10.13 – typo for 10.013
assert close(22 / 60, 0.3666, 1e-3) and close(22 / 60 * NA, 2.2076e23, 1e-3) and close(88 - 24, 64)
assert close(0.4 * NA, 2.4088e23, 1e-4) and close(1.6 / 32 * NA, 3.011e22, 1e-4)
assert close(2.0 / 1.2, 1.42 / 0.85, 3e-3)                                 # law of definite proportions
assert (2 * 2, 2 * 4, 2 * 1) == (4, 8, 2) and close(2 * NA, 12.044e23, 1e-4) and 80 / 40 == 2 and 10 / 40 == 0.25
assert close(5 * 22.4, 112) and close(0.5 * 22.4, 11.2) and close(6.72 / 22.4 * 2 / 3 * 122.5, 24.5)
assert close(5.6 / 60 * 4 * NA, 2.24e23, 5e-3) and close(5.6 / 60 * 2 * NA, 1.124e23, 5e-3) and close(5.6 / 60 * NA, 0.562e23, 5e-3) and close(16 / 32 * 64, 32)
assert 14 + 3 == 17 and 24 + 4 + 32 == 60 and 24 + 6 + 16 == 46
E1 = nf.eq(["2H2", "O2"], ["2H2O"]); E2 = nf.eq(["N2", "3H2"], ["2NH3"]); E3 = nf.eq(["2KClO3"], ["2KCl", "3O2"], "heat")
E4 = nf.eq(["S", "O2"], ["SO2"]); E5 = nf.eq(["C", "O2"], ["CO2"]); E6 = nf.eq(["2Mg", "O2"], ["2MgO"]); E7 = nf.eq(["C3H8", "5O2"], ["3CO2", "4H2O"])

N = Notes("CHEMISTRY", "Ch1", class_label="11")
N.title("Chapter 1 : Some Basic Concepts of Chemistry", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Nature of chemistry and classification of matter", "Properties of matter, SI units, measurement of mass, length, volume, density and temperature",
      "Five laws of chemical combination, Avogadro’s law and Dalton’s atomic theory", "Atomic mass, average atomic mass, molecular and formula mass", "Mole concept, molar mass, molar volume of gases – the language of all chemical calculations"])
N.box("remember", "Why this chapter matters", ["Every numerical in XI–XII chemistry (stoichiometry, solutions, equilibrium, electrochemistry, kinetics) is built on the <b>mole concept</b>. Master the four conversions mass ⇄ moles ⇄ particles ⇄ gas volume and half of physical chemistry becomes easy."])

N.h1("1. Chemistry and its Branches")
N.para("<b>Chemistry</b> is the study of matter, its physical and chemical properties and the physical and chemical changes it undergoes under different conditions. It is called a <b>central science</b> because physics, biology, earth and space sciences, medicine, dentistry, engineering and agriculture all need it – the air we breathe, food, fluids, clothing, transport and fuels all involve chemistry.", after=2)
N.table([["Branch", "Studies", "Example topic"], ["Organic", "compounds of carbon", "hydrocarbons, polymers, drugs"], ["Inorganic", "all substances that are not organic", "metals, minerals, salts"],
         ["Physical", "principles underlying chemistry – atoms, molecules, electrons, energies and dynamics; framework for all branches", "thermodynamics, equilibrium, kinetics"],
         ["Biochemistry", "chemistry of living systems", "enzymes, DNA"], ["Analytical", "what substances are present and how much", "titration, chromatography"]], widths=[3.0, 8.5, 5.5])
N.shade_header()

N.h1("2. Classification of Matter")
N.para("<b>Matter</b> is anything that occupies space and has mass. On the basis of <b>chemical composition</b> it is classified as follows:", after=2)
N.figure(fig["matter"], 16.0, "Classification of matter")
N.table([["Pure substance", "Mixture"], ["Definite chemical composition", "No definite composition – components in any ratio"], ["Same properties whatever the source (distilled water from any city)", "Properties vary with composition"],
         ["Components cannot be separated by physical methods", "Separated by physical methods (filtration, distillation, chromatography)"], ["Ex. pure metal, distilled water, diamond", "Ex. paint (oil + pigment + additive), concrete (sand + cement + water)"]], widths=[8.5, 8.5])
N.shade_header()
N.bullets(["<b>Elements</b> cannot be broken into simpler substances by ordinary chemical changes. <b>Compounds</b> can, and in a compound the elements are combined in a <b>fixed proportion</b>.",
           "<b>Metals:</b> lustrous, conduct heat & electricity, ductile, malleable (Au, Ag, Cu, Fe; Hg is a liquid metal). <b>Non-metals:</b> no lustre (exceptions diamond, iodine), poor conductors (exception graphite), brittle (I₂, N₂, C). <b>Metalloids</b> (semi-metals): intermediate – As, Si, Ge.",
           "<b>Homogeneous mixture</b> (solution): molecules of solute and solvent uniformly mixed throughout. <b>Heterogeneous</b>: not uniform, e.g. suspension of an insoluble solid in a liquid.",
           "<b>States of matter:</b> solids – particles tightly held in perfect order, definite shape and volume; liquids – particles close but mobile, definite volume only; gases – particles far apart, neither shape nor volume fixed. States interconvert by changing temperature and pressure."])
N.box("ex", "Can you tell? – answers", ["<b>Mixtures:</b> sea water, gasoline, skin, rusty nail, page of a textbook. <b>Pure substance:</b> diamond (pure carbon).",
      "<b>Elements:</b> helium, iodine, mercury, oxygen, nitrogen. <b>Compounds:</b> mercuric oxide, water, table salt."])

N.h1("3. Properties of Matter and their Measurement")
N.bullets(["<b>Physical properties</b> are measured or observed <b>without changing chemical composition</b> – colour, odour, melting point, boiling point, density.",
           "<b>Chemical properties</b> appear only when the substance undergoes a <b>chemical change</b> – coal burns to CO₂; magnesium burns in air to MgO: " + E6 + "."])
N.box("def", "Unit", ["When we measure, we compare with a reproducible, unchanging standard. ‘<b>The arbitrarily decided and universally accepted standards are called units.</b>’ A measurement = number × unit (10 m: 10 is the number, m the unit).",
      "Older systems: CGS (cm, g, s), FPS (foot, pound, second), MKS (m, kg, s). The metric system began in France (late 18th century); in <b>1960</b> the General Conference of Weights and Measures adopted the <b>International System of Units (SI)</b>."])
N.table([["Base physical quantity", "Symbol", "SI unit", "Unit symbol"], ["Length", "l", "metre", "m"], ["Mass", "m", "kilogram", "kg"], ["Time", "t", "second", "s"], ["Electric current", "I", "ampere", "A"],
         ["Thermodynamic temperature", "T", "kelvin", "K"], ["Amount of substance", "n", "mole", "mol"], ["Luminous intensity", "Iᵥ", "candela", "cd"]], widths=[6.0, 2.5, 4.5, 4.0])
N.shade_header()
N.para("All other units (speed, volume, density, force…) are <b>derived</b> from these seven base units.", after=2)
N.h2("Physical quantities used in chemistry")
N.bullets(["<b>Mass vs weight:</b> mass = quantity of matter, does <b>not</b> change with position; weight = mass × gravitational pull, <b>varies</b> with distance from the earth’s centre. Hence mass is the more fundamental property. 1 kg = 1000 g = 10³ g.",
           "<b>Length:</b> atomic radii, bond lengths and wavelengths are tiny, so we use 1 nm = 10⁻⁹ m and 1 pm = 10⁻¹² m.",
           "<b>Volume:</b> space occupied by a 3-D object (independent of shape). SI unit m³; common unit litre (not SI): 1 L = 1 dm³ = 1000 mL = 1000 cm³."])
N.figure(fig["litre"], 12.0, "Litre and the SI unit of volume")
N.para("Volume of liquids is measured with a <b>graduated cylinder, burette, pipette</b>; a <b>volumetric flask</b> prepares a solution of known volume.", after=2)
N.figure(fig["glassware"], 13.5, "Volumetric glass apparatus")
N.bullets(["<b>Density</b> = mass / volume – a characteristic property of a substance. SI unit kg m⁻³; CGS g mL⁻¹ = g cm⁻³.",
           "<b>Temperature</b> – measure of hotness or coldness. Scales: °C, °F and K (SI unit is <b>kelvin</b>). Water freezes at 0 °C = 32 °F = 273.15 K and boils at 100 °C = 212 °F = 373.15 K."])
N.eqn(r"$^{\circ}F = \dfrac{9}{5}(^{\circ}C) + 32\qquad\qquad K = {^{\circ}C} + 273.15$", fs=14)
N.figure(fig["thermo"], 12.5, "Thermometers on Kelvin, Celsius and Fahrenheit scales")
N.box("remember", "Exam trick", ["°C and °F show the <b>same reading at −40</b> (put °F = °C = x: x = 9x/5 + 32 → x = −40).", "Kelvin has <b>no degree sign and no negative values</b>; 0 K = −273.15 °C is absolute zero.",
      "A <b>change</b> of 1 °C equals a change of 1 K, but equals 1.8 °F."])

N.h1("4. Laws of Chemical Combination")
N.para("Elements combine to form compounds according to five basic laws discovered <b>before</b> molecular formulae were known.", after=2)
N.h2("4.1 Law of conservation of mass – Antoine Lavoisier (1743–1794)")
N.para("Lavoisier, the <b>father of modern chemistry</b>, burnt phosphorus and mercury in air: their weight increased, and the gain was exactly equal to the weight lost by the air.", after=1)
N.box("def", "Statement", ["<b>Mass can neither be created nor destroyed</b> in a chemical reaction: total mass of reactants = total mass of products.",
      "Ex. " + E1 + ": 4 g H₂ + 32 g O₂ → 36 g water. Similarly 24 g C + 64 g O₂ → 88 g CO₂ (" + E5 + ")."])
N.h2("4.2 Law of definite proportions – Joseph Proust")
N.para("Proust analysed natural and synthetic <b>cupric carbonate</b>: both contained Cu 51.35 %, O 38.91 %, C 9.74 %.", after=1)
N.box("def", "Statement", ["‘<b>A given compound always contains exactly the same proportion of elements by weight</b>’, irrespective of its source or method of preparation. Also called the <b>law of definite composition</b>.",
      "Ex. pure water from any source contains 88.9 % oxygen and 11.1 % hydrogen by mass (16/18 = 0.889)."])
N.h2("4.3 Law of multiple proportions – John Dalton (1803)")
N.box("def", "Statement", ["When two elements A and B form more than one compound, the masses of B that combine with a <b>fixed mass of A</b> are in a <b>ratio of small whole numbers</b>."])
N.table([["Pair", "Fixed mass", "Masses of second element", "Ratio"], ["H₂O, H₂O₂", "H = 2 g", "O = 16 g, 32 g", "1 : 2"], ["NO, NO₂", "N = 14 g", "O = 16 g, 32 g", "1 : 2"],
         ["CO, CO₂", "C = 12 g", "O = 16 g, 32 g", "1 : 2"], ["SO₂, SO₃", "S = 32 g", "O = 32 g, 48 g", "2 : 3"]], widths=[3.5, 3.5, 6.0, 4.0])
N.shade_header()
N.para("<i>Note:</i> Na₂S and NaF cannot show this law – the second element differs (S, F); the law needs the <b>same two elements</b> forming different compounds.", after=2)
N.h2("4.4 Gay-Lussac’s law of gaseous volumes (1808)")
N.box("def", "Statement", ["When gases combine or are produced in a chemical reaction, they do so in a <b>simple ratio by volume</b>, provided all gases are at the <b>same temperature and pressure</b>.",
      "Ex. 100 mL H₂ + 50 mL O₂ → 100 mL water vapour (2 : 1 : 2).  1 L N₂ + 3 L H₂ → 2 L NH₃ (1 : 3 : 2) – " + E2 + ".",
      "This is really the <b>law of definite proportions by gaseous volumes</b>."])
N.figure(fig["gaylussac"], 15.0, "Gay-Lussac’s law explained with Avogadro’s law")
N.h2("4.5 Avogadro’s law (1811)")
N.box("def", "Statement", ["<b>Equal volumes of all gases at the same temperature and pressure contain equal numbers of molecules.</b>"])
N.para("If 1 volume contains n molecules, 2 vol H₂ (2n molecules) + 1 vol O₂ (n molecules) → 2 vol water (2n molecules). So 2 molecules of hydrogen + 1 molecule of oxygen give 2 molecules of water. This works only if hydrogen and oxygen are <b>diatomic</b> (each O₂ molecule splits so that one O goes into each H₂O). Avogadro thus made the important distinction between <b>atoms and molecules</b>.", after=2)
N.box("ex", "Can you tell? – 10 vol H₂ + 5 vol O₂ → ?", ["Ratio 2 : 1 : 2, so <b>10 volumes of water vapour</b> are formed, no gas left over."])

N.h1("5. Dalton’s Atomic Theory (1808)")
N.para("Published in ‘<b>A New System of Chemical Philosophy</b>’:", after=1)
N.numbered(["Matter consists of tiny, <b>indivisible</b> particles called atoms.", "All atoms of a given element have identical properties including mass; atoms of different elements differ in mass.",
            "Compounds are formed when atoms of different elements combine in a <b>fixed ratio</b>.", "Chemical reactions involve only <b>reorganisation of atoms</b>; atoms are neither created nor destroyed."])
N.table([["Postulate", "Explains which law"], ["Atoms neither created nor destroyed (4)", "Conservation of mass"], ["Fixed ratio of atoms in a compound (3)", "Definite proportions"],
         ["Atoms combine in whole numbers (3)", "Multiple proportions"]], widths=[9, 8])
N.shade_header()
N.box("exam", "Limitations (beyond the book – asked in CET/NEET)", ["Atoms are divisible (electrons, protons, neutrons). Isotopes of an element have different masses (¹²C, ¹⁴C). Isobars of different elements have the same mass (⁴⁰Ar, ⁴⁰Ca).",
      "It could not explain Gay-Lussac’s law, because it did not distinguish atoms from molecules – Avogadro removed this difficulty."])

N.h1("6. Atomic, Molecular and Formula Mass")
N.h2("6.1 Atomic mass and the unified mass unit")
N.para("An atom is very light – one H atom is 1.6736 × 10⁻²⁴ g. So masses are expressed <b>relative to carbon-12</b> (agreed by IUPAC in <b>1961</b>): a ¹²C atom is assigned exactly <b>12 u</b>.", after=1)
N.eqn(r"$1\ u = \dfrac{1}{12}\times \mathrm{mass\ of\ one\ ^{12}C\ atom} = \dfrac{1.992648\times10^{-23}\ g}{12} = 1.66056\times10^{-24}\ g$", fs=13)
N.para("The older symbol <b>amu</b> has been replaced by the <b>unified mass unit, u</b> (also called <b>dalton, Da</b>).", after=1)
N.example("Mass of an oxygen atom is 26.56896 × 10⁻²⁴ g. Atomic mass in u?", ["26.56896 × 10⁻²⁴ g ÷ 1.66056 × 10⁻²⁴ g u⁻¹ = 16.0 u (similarly H = 1.0080 u)."], "16.0 u")
N.h2("6.2 Average atomic mass")
N.para("Most elements are mixtures of <b>isotopes</b>. The atomic mass printed in the periodic table is the <b>weighted average</b> of the isotopic masses using their natural abundances:", after=1)
N.eqn(r"$\mathrm{Average\ atomic\ mass} = \dfrac{\sum (\mathrm{isotopic\ mass} \times \%\ \mathrm{abundance})}{100}$", fs=13)
N.para("Carbon: ¹²C 12.00000 u (98.892 %), ¹³C 13.00335 u (1.108 %), ¹⁴C (2 × 10⁻¹⁰ %) → 12 × 0.98892 + 13.00335 × 0.01108 = <b>12.011 u</b>. That is why the periodic table shows 12.011, not 12.", after=2)
N.figure(fig["isotopes"], 11.5, "Isotopes of neon and average atomic mass (Problem 1.2)")
N.table([["Element", "Isotopes", "Average atomic mass", "Rounded"], ["Carbon", "¹²C, ¹³C, ¹⁴C", "12.011 u", "12.0 u"], ["Nitrogen", "¹⁴N, ¹⁵N", "14.007 u", "14.0 u"],
         ["Oxygen", "¹⁶O, ¹⁷O, ¹⁸O", "15.999 u", "16.0 u"], ["Chlorine", "³⁵Cl, ³⁷Cl", "35.453 u", "35.5 u"], ["Bromine", "⁷⁹Br, ⁸¹Br", "79.904 u", "79.9 u"]], widths=[3.5, 4.5, 5.0, 4.0])
N.shade_header()
N.box("remember", "Why chlorine is 35.5", ["About 75 % ³⁵Cl and 25 % ³⁷Cl: 35 × 0.75 + 37 × 0.25 = 35.5. The average lies closer to the more abundant isotope. No single Cl atom actually has mass 35.5 u."])
N.h2("6.3 Molecular mass and formula mass")
N.bullets(["<b>Molecular mass</b> = sum of average atomic masses of all atoms in a molecule (relative to ¹²C). CO₂ = 12 + 2 × 16 = 44 u; H₂O = 18 u; C₆H₅Cl = 72 + 5 + 35.5 = 112.5 u; H₂SO₄ = 2 + 32 + 64 = 98 u.",
           "Mass of one O₂ molecule = 32 u = 32 × 1.66056 × 10⁻²⁴ g = 5.31 × 10⁻²³ g.",
           "<b>Formula mass:</b> ionic solids like NaCl have no discrete molecules – each Na⁺ is surrounded by six Cl⁻ ions and vice versa in a 3-D lattice. NaCl is only the simplest ratio (formula unit), so we use formula mass: NaCl = 23 + 35.5 = 58.5 u; Cu(NO₃)₂ = 63.5 + 2(14 + 48) = 187.5 u; CaSO₄ = 40.1 + 32.1 + 64 = 136.2 u."])

N.h1("7. Mole Concept and Molar Mass")
N.para("Just as a dozen means 12 and a gross means 144, chemists count huge numbers of atoms, ions and molecules in a unit called the <b>mole</b>.", after=1)
N.box("def", "Mole", ["<b>One mole is the amount of a substance that contains as many entities (atoms, molecules, ions, electrons) as there are atoms in exactly 12 g (0.012 kg) of carbon-12.</b>",
      "Unit name <b>mole</b>, symbol <b>mol</b> – the <b>seventh SI base quantity</b> (amount of substance)."])
N.derivation("Finding Avogadro’s number", ["Mass of one ¹²C atom (mass spectrometer) = 1.992648 × 10⁻²³ g; mass of 1 mol carbon atoms = 12 g.",
     ("eq", r"$N_A = \dfrac{12\ g\ mol^{-1}}{1.992648\times10^{-23}\ g\ atom^{-1}} = 6.0221367\times10^{23}\ mol^{-1}$"), "This number is called <b>Avogadro’s constant, Nₐ</b>, in honour of Amedeo Avogadro."])
N.bullets(["1 mol O atoms = 6.022 × 10²³ O atoms; 1 mol H₂O = 6.022 × 10²³ molecules; 1 mol NaCl = 6.022 × 10²³ formula units.",
           "<b>Molar mass</b> = mass of one mole in grams; numerically equal to atomic/molecular/formula mass in u. H 1.0 g mol⁻¹, C 12.0, O 16.0, O₂ 32.0, H₂O 18.0, NaCl 58.5 g mol⁻¹.",
           "Why equal? Molar mass of O = 6.022 × 10²³ atoms × 16 u × 1.66056 × 10⁻²⁴ g u⁻¹ = 16.0 g mol⁻¹ (Nₐ × 1 u = 1 g exactly)."])
N.box("remember", "12 g vs 12 u of carbon (Exercise 2B)", ["<b>12 u</b> = mass of <b>one</b> carbon-12 atom (1.99 × 10⁻²³ g).  <b>12 g</b> = mass of <b>one mole</b> = 6.022 × 10²³ carbon atoms."])
N.h2("Moles and gases")
N.box("def", "Molar volume", ["From Avogadro’s law: <b>one mole of any gas occupies 22.4 dm³ at STP</b> (0 °C, 1 atm). This is the <b>molar volume</b> of a gas.",
      "Note: IUPAC now uses standard pressure 1 bar; then molar volume = 22.71 L mol⁻¹. Use 22.4 dm³ unless told otherwise."])
N.figure(fig["molemap"], 15.5, "The mole map – the four conversions")
N.eqn(r"$n = \dfrac{m}{M} = \dfrac{N}{N_A} = \dfrac{V_{STP}}{22.4\ dm^3\ mol^{-1}}$", fs=15)
N.h2("Solved problems (textbook)")
N.example("Moles and molecules in 5.6 g urea, NH₂CONH₂", ["M = 2(14) + 4(1) + 12 + 16 = 60 g mol⁻¹; n = 5.6 / 60 = 0.0933 mol.", "Molecules = 0.0933 × 6.022 × 10²³ = 5.62 × 10²² molecules."], "0.0933 mol; 5.62 × 10²² molecules")
N.example("Atoms in (i) 52 mol Ar (ii) 52 u He (iii) 52 g He", ["(i) 52 × 6.022 × 10²³ = 3.13 × 10²⁵ atoms.", "(ii) one He atom = 4 u → 52 u / 4 u = 13 atoms (u is the mass of individual atoms!).",
          "(iii) 52 g / 4 g mol⁻¹ = 13 mol → 13 × 6.022 × 10²³ = 7.83 × 10²⁴ atoms."])
N.example("Moles and molecules in 67.2 dm³ NH₃ at STP", ["n = 67.2 / 22.4 = 3.0 mol; molecules = 3 × 6.022 × 10²³ = 1.81 × 10²⁴."], "3 mol; 1.81 × 10²⁴ molecules")
N.example("Try this – volume of 60.0 g ethane (C₂H₆) at STP", ["M = 30 g mol⁻¹; n = 2 mol; V = 2 × 22.4 = 44.8 dm³."], "44.8 dm³")
N.h2("Stoichiometry – using moles with equations")
N.para("A balanced equation gives the <b>mole ratio</b>. Steps: (1) balance the equation, (2) write moles/masses/volumes under the formulae, (3) use the unitary method. Ex. propane: " + E7 + " – 1 mol (44 g) propane needs 5 mol (112 L at STP) of oxygen.", after=2)
N.box("exam", "CET / NEET / JEE corner", ["<b>Limiting reagent</b>: the reactant that is used up first decides the amount of product.", "<b>Significant figures</b> and <b>precision vs accuracy</b>: precision = closeness of repeated readings; accuracy = closeness to the true value.",
      "Number of atoms = moles × Nₐ × atomicity (1 mol O₃ has 3Nₐ atoms).", "Mass of one molecule = M / Nₐ (H₂O: 18 / 6.022 × 10²³ = 2.99 × 10⁻²³ g)."])

N.h1("Exercise – Short Answers")
N.para("<b>Q1 MCQ:</b> A–a (88.9 %)  B–d (Na₂S, NaF)  C–a (−40°)  D–b (ampere)  E–d (gaseous volumes)  F–b (2 g H₂ = 1 mol)  G–a (4.5 g)  H–a (22.4 cm³ = 10⁻³ mol → 6.022 × 10²⁰)  I–c (1 g Li = 0.143 mol atoms).", after=2)
N.para("<b>Q2:</b> A, H, I – see laws above. B – 12 u vs 12 g, see box. C – 1.008 u × 1.66056 × 10⁻²⁴ = 1.674 × 10⁻²⁴ g. D – NH₃ 17 u, CH₃COOH 60 u, C₂H₅OH 46 u. E – 6.022 × 10²³. F – mole (mol). G – 22.4 dm³ mol⁻¹ at STP.", after=2)
N.para("<b>Q3:</b> homogeneous – salt solution / air; heterogeneous – sand in water; element – copper; compound – water.", after=2)
N.table([["Q4", "Key step", "Answer"], ["A", "1 mol of anything = Nₐ particles", "1 : 1"], ["B", "0.448 / 22.4", "0.02 mol"], ["C", "18 × 1.008 u", "18.144 u"], ["D", "254 u ÷ 127 u; 254 g ÷ 127 g mol⁻¹ = 2 mol", "2 atoms; 1.2044 × 10²⁴ atoms"],
         ["E", "5 mg ÷ 12; 12 mg = 10⁻³ mol", "4.16 × 10⁻⁴ mol; 6.022 × 10²⁰ atoms"], ["F", "250/180 = 1.389 mol for ₹40", "₹28.8 per mol"], ["G", "0.196 × 10.013 + 0.804 × 11.009 (book prints 10.13 – misprint for 10.013)", "10.81 u"],
         ["H", "°F = 9/5 °C + 32", "104 °F; 86 °F"], ["I", "M = 60; 22/60", "0.3666 mol; 2.2076 × 10²³"], ["J", "conservation of mass: 88 − 24", "64 g O₂"],
         ["K", "0.4 × Nₐ; 1.6/32 × Nₐ", "2.4088 × 10²³; 3.011 × 10²² atoms"], ["L", "metal : O = 2.0 : 1.2 = 1.67 and 1.42 : 0.85 = 1.67", "law of definite proportions"],
         ["M", "CH₃CHO has 2 C, 4 H, 1 O", "4 mol C, 8 mol H, 2 mol O, 1.2044 × 10²⁴ molecules"], ["N", "M(MgO) = 40", "2 mol; 0.25 mol"], ["O", "n × 22.4", "112 dm³; 11.2 dm³"],
         ["P", "2KClO₃ → 2KCl + 3O₂: 0.3 mol O₂ needs 0.2 mol KClO₃", "24.5 g"], ["Q", "0.0933 mol urea × (4 H, 2 N, 1 C, 1 O) × Nₐ", "H 2.24 × 10²³; N 1.124 × 10²³; C, O 0.562 × 10²³"],
         ["R", "S + O₂ → SO₂: 0.5 mol S → 0.5 mol SO₂", "32 g"]], widths=[1.2, 9.5, 6.3])
N.shade_header()
N.para("<b>Q5:</b> explanations are given in Sections 2, 6 and 7 (average atomic mass, molar mass, mole concept, formula mass, molar volume, types of matter). Equations used: " + E3 + "; " + E4 + ".", after=2)

N.h1("Quick Revision")
N.table([["Item", "Key fact"], ["1 u", "1/12 mass of ¹²C = 1.66056 × 10⁻²⁴ g"], ["Nₐ", "6.022 × 10²³ mol⁻¹"], ["Molar volume", "22.4 dm³ mol⁻¹ (STP); 22.71 L mol⁻¹ (1 bar)"], ["Conservation of mass", "Lavoisier"],
         ["Definite proportions", "Proust (cupric carbonate)"], ["Multiple proportions", "Dalton, 1803"], ["Gaseous volumes", "Gay-Lussac, 1808"], ["Avogadro’s law", "1811"], ["Atomic theory", "Dalton, 1808"],
         ["SI adopted", "1960"], ["¹²C standard", "IUPAC 1961"], ["°F", "9/5 °C + 32"], ["K", "°C + 273.15"]], widths=[6, 11])
N.shade_header()

N.h1("Practice MCQs")
N.n = 0
N.mcqs([("SI unit of amount of substance is", ["gram", "mole", "kilogram", "litre"], "b"), ("1 u equals", ["1.66 × 10⁻²⁴ g", "1.66 × 10⁻²⁷ g", "6.022 × 10²³ g", "1 g"], "a"),
        ("Which temperature reads the same on °C and °F?", ["0", "−40", "40", "−273"], "b"), ("Law of multiple proportions was given by", ["Proust", "Lavoisier", "Dalton", "Gay-Lussac"], "c"),
        ("Equal volumes of gases at same T, P contain equal number of molecules – this is", ["Boyle’s law", "Avogadro’s law", "Charles’ law", "Dalton’s law"], "b"),
        ("Number of molecules in 4.4 g CO₂ is", ["6.022 × 10²³", "6.022 × 10²²", "3.011 × 10²³", "1.2 × 10²³"], "b"), ("Volume of 0.5 mol O₂ at STP is", ["22.4 dm³", "11.2 dm³", "5.6 dm³", "44.8 dm³"], "b"),
        ("Formula mass of NaCl is", ["58.5 u", "23 u", "35.5 u", "74.5 u"], "a"), ("Average atomic mass of chlorine is 35.5 because", ["Cl atoms weigh 35.5 u", "of isotopes ³⁵Cl and ³⁷Cl", "of experimental error", "Cl is diatomic"], "b"),
        ("Which pair cannot illustrate multiple proportions?", ["CO, CO₂", "SO₂, SO₃", "H₂O, H₂O₂", "NaCl, KCl"], "d"), ("1 L equals", ["100 cm³", "1 dm³", "1 m³", "10 mL"], "b"),
        ("Mass of 1 mol of water molecules is", ["18 u", "18 g", "1 g", "6.022 × 10²³ g"], "b"), ("Number of atoms in 1 mol O₃ is", ["Nₐ", "2Nₐ", "3Nₐ", "Nₐ/3"], "c"),
        ("Father of modern chemistry", ["Dalton", "Lavoisier", "Avogadro", "Proust"], "b")])
N.answer_key()
N.coverage(["central science", "Organic", "Inorganic", "Physical", "Analytical", "Matter", "Pure substance", "mixtures", "Elements", "Compounds", "Metals", "Non-metals", "Metalloids", "Homogeneous",
    "Heterogeneous", "Physical properties", "Chemical properties", "SI", "1960", "kilogram", "kelvin", "candela", "ampere", "mole", "Mass vs weight", "nm", "pm", "litre", "Density", "Temperature",
    "graduated cylinder", "burette", "pipette", "volumetric flask", "Lavoisier", "conservation of mass", "Proust", "definite proportions", "cupric carbonate", "multiple proportions", "Dalton",
    "1803", "Gay-Lussac", "1808", "Avogadro", "1811", "Dalton’s Atomic Theory", "A New System of Chemical Philosophy", "1961", "unified mass unit", "dalton", "Average atomic mass", "isotopes",
    "Molecular mass", "Formula mass", "Molar mass", "6.022", "Molar volume", "22.4", "22.71", "STP", "Stoichiometry"])
out = os.path.join(ROOT, "NOTES", "C11_Ch01_Some_Basic_Concepts", "C11_Ch01_Some_Basic_Concepts_of_Chemistry_Notes.docx")
print(N.save(out, "Some Basic Concepts of Chemistry – Notes"))
