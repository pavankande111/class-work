"""Gurukul NOTES – Chemistry XI, Ch 10 States of Matter: Gaseous and Liquid States."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nc11_10_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
# ---- numeric checks
assert abs(0.082057 * 273.15 - 22.414) < 0.01 and abs(0.083145 * 273.15 - 22.71) < 0.01
assert abs(0.082057 * 101.325 - 8.314) < 0.001 and abs(8.314 / 4.184 - 1.987) < 0.001
assert 1 * 101325 == 101325 and abs(273.15 + 26.48 - 299.63) < 1e-6
n = {"N2": 28 / 28, "He": 8 / 4, "Ne": 40 / 20}; nt = sum(n.values())          # Problem 10.5
p = {k: v / nt * 20 for k, v in n.items()}
assert nt == 5 and p == {"N2": 4.0, "He": 8.0, "Ne": 8.0} and sum(p.values()) == 20
assert abs(1 * 22.4 * 105 / 210 - 11.2) < 1e-9                                  # Ex 1E
assert 4 * 9 == 36 and abs(0.1 * 10 - 1) < 1e-9
assert abs(1 / 273.15 - 0.003661) < 1e-5                                        # Charles' coefficient
assert abs(0.0821 * 300 / 1 - 24.63) < 0.01                                      # V of 1 mol at 300 K, 1 atm

N = Notes("CHEMISTRY", "Ch10", class_label="11")
N.title("Chapter 10 : States of Matter – Gaseous and Liquid States", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Three states of matter – the tug-of-war between <b>thermal energy</b> and <b>intermolecular forces</b>",
      "Intermolecular forces: dipole–dipole, ion–dipole, dipole–induced dipole, London dispersion, hydrogen bond",
      "Gas laws – Boyle, Charles, Gay-Lussac, Avogadro → ideal gas equation PV = nRT, Dalton’s law",
      "Kinetic molecular theory, real gases, compressibility factor Z, critical constants, liquefaction",
      "Liquid state – vapour pressure, boiling point, surface tension, viscosity"])

N.h1("1. Three States of Matter")
N.para("Matter exists as solid, liquid or gas. Which state a substance takes depends on the balance of two opposing factors: <b>intermolecular forces</b> pull the particles together, while <b>thermal energy</b> (kinetic energy ∝ T) makes them move apart. Strong forces + low T → solid; weak forces + high T → gas.")
N.figure(fig["states"], 14, "Arrangement of particles in the three states (textbook Table 10.1).")
N.table([["Property", "Solid", "Liquid", "Gas"], ["Shape / volume", "definite shape, definite volume", "no shape (takes the container), definite volume", "no shape, no fixed volume – fills the container"],
         ["Particle arrangement", "fixed, regular, close-packed", "close but random; can slide", "far apart, completely random"], ["Intermolecular space", "very small", "small", "very large"],
         ["Compressibility", "almost incompressible", "slightly compressible", "highly compressible"], ["Density", "high", "high", "very low"],
         ["Motion", "only vibrations about fixed positions", "vibration + short-range translation", "rapid random translation in all directions"], ["Diffusion", "extremely slow", "slow", "very fast"]], widths=[3.4, 4.5, 4.8, 4.3])
N.shade_header()

N.h1("2. Intermolecular Forces")
N.para("Intermolecular forces are the attractions <i>between</i> molecules (weak – a few kJ/mol) as against covalent or ionic bonds <i>within</i> them (hundreds of kJ/mol). They are electrostatic and decide m.p., b.p., enthalpy of vaporisation, solubility and viscosity.")
N.h2("2.1 Dipole–dipole forces")
N.para("Act between <b>polar molecules</b> having a permanent dipole. The positive end of one molecule attracts the negative end of its neighbour. Energy ≈ <b>3–4 kJ/mol</b>. For molecules of similar mass, b.p. rises with dipole moment:")
N.table([["Compound (Table 10.2)", "Dipole moment / D", "b.p. / K"], ["Propane", "0.1", "231"], ["Dimethyl ether", "1.3", "248"], ["Methyl chloride", "1.9", "249"], ["Acetonitrile", "3.9", "355"]], widths=[6, 5, 4])
N.shade_header()
N.h2("2.2 Ion–dipole forces")
N.para("Act between an ion and a polar molecule, e.g. Na⁺ and H₂O in aqueous NaCl; the ion is surrounded by oriented water molecules (<b>hydration</b>). Energy ≈ 10–50 kJ/mol – stronger than dipole–dipole. The force increases with ionic charge and with decreasing ion size, so hydration order: <b>Na⁺ < Mg²⁺ < Al³⁺</b>.")
N.h2("2.3 Dipole–induced dipole forces")
N.para("A polar molecule distorts the electron cloud of a neighbouring <b>non-polar</b> molecule and <i>induces</i> a temporary dipole in it, e.g. HCl with Ar, or the dissolving of O₂ and CO₂ in water. The attraction grows with the dipole moment of the polar molecule and the <b>polarizability</b> of the non-polar one.")
N.h2("2.4 London dispersion forces")
N.para("Present between <b>all</b> molecules and the <i>only</i> force between non-polar molecules and noble gases. Even in a non-polar atom the electrons move, so at any instant the cloud is lopsided and a <b>temporary (instantaneous) dipole</b> arises; it induces a dipole in the neighbour and a weak attraction follows. Proposed by <b>Fritz London (1930)</b>.")
N.bullets(["Strength increases with the <b>number of electrons / molar mass</b> and with <b>polarizability</b> (ease of distorting the electron cloud) – this is why b.p. of halogens and noble gases rises down the group (F₂ and Cl₂ gases, Br₂ liquid, I₂ solid).",
           "Strength depends on <b>shape</b>: elongated molecules touch over a larger area. n-Pentane (b.p. 309.4 K) boils higher than its compact isomer neo-pentane (282.7 K)."])
N.figure(fig["forces"], 14, "Dipole–dipole, ion–dipole and London forces (textbook figs. 10.1–10.4).")
N.h2("2.5 Hydrogen bonding")
N.para("A special, strong dipole–dipole attraction between a hydrogen atom bonded to a small, highly electronegative atom (<b>F, O, N</b>) and a lone pair on F, O or N of another molecule: <b>X–H···Y</b>. Energy up to <b>≈ 40 kJ/mol</b> (much weaker than a covalent bond, much stronger than other intermolecular forces). Small size and high electronegativity make the H almost a bare proton, giving a very strong δ+.")
N.bullets(["<b>Intermolecular H-bond</b> – between different molecules: H₂O, HF, NH₃, alcohols, carboxylic acids (dimers).",
           "<b>Intramolecular H-bond</b> – within the same molecule, e.g. o-nitrophenol; it lowers b.p. and increases volatility compared with the para isomer (which is associated by intermolecular H-bonds).",
           "Consequences: abnormally high b.p. of H₂O, HF, NH₃; ice floats on water (open hexagonal cage structure, lower density); high solubility of alcohols in water."])
N.figure(fig["hbond"], 12.5, "Hydrogen bonding in water and hydrogen fluoride (textbook fig. 10.5).")
N.figure(fig["bp"], 11, "Boiling points of hydrides of groups 14–17 – the anomaly of H₂O, HF and NH₃ (textbook fig. 10.6).")
N.box("exam", "Why is water liquid but H₂S a gas?", ["Both are V-shaped and polar, but O is far more electronegative and smaller than S, so only H₂O forms strong H-bonds.",
      "In the series H₂O – H₂S – H₂Se, b.p. first falls (no H-bond beyond H₂O) then rises with London forces as molar mass increases."])
N.table([["Force", "Between", "Approx. energy", "Example"], ["Ion–dipole", "ion and polar molecule", "10–50 kJ/mol", "Na⁺ in water"], ["Hydrogen bond", "H(F/O/N) and lone pair of F/O/N", "up to 40 kJ/mol", "H₂O, HF"],
         ["Dipole–dipole", "polar molecules", "3–4 kJ/mol", "HCl, CH₃Cl"], ["Dipole–induced dipole", "polar and non-polar", "weaker", "HCl and Ar"], ["London dispersion", "all molecules (only force for non-polar)", "weakest, ∝ size", "He, Cl₂, CH₄"]], widths=[3.6, 5.2, 3.4, 4.8])
N.shade_header()

N.h1("3. The Gaseous State – Measurable Properties")
N.bullets(["<b>Volume (V)</b> – gas fills its container; units m³, dm³ (=L), cm³ (=mL). 1 m³ = 10³ dm³ = 10⁶ cm³.",
           "<b>Pressure (P)</b> – force per unit area; SI unit pascal (Pa) = N m⁻². <b>1 atm = 101325 Pa = 760 mm Hg (torr)</b>; <b>1 bar = 10⁵ Pa</b>.",
           "<b>Temperature (T)</b> – always in kelvin: T(K) = t(°C) + 273.15.",
           "<b>Amount (n)</b> – moles = mass/molar mass.",
           "<b>Vapour density</b> = (molar mass of gas)/(molar mass of H₂) = M/2."])
N.box("remember", "Standard conditions", ["Old STP: 273.15 K and 1 atm → molar volume <b>22.414 L</b>.", "IUPAC STP: 273.15 K and 1 bar → molar volume <b>22.71 L</b>."])

N.h1("4. Gas Laws")
N.h2("4.1 Boyle’s law (constant T, n)")
N.para("<b>At constant temperature the volume of a fixed mass of gas is inversely proportional to its pressure.</b> V ∝ 1/P, i.e. <b>PV = constant</b> or P₁V₁ = P₂V₂. Plots: P–V is a rectangular hyperbola (isotherm); PV vs P is a horizontal line; P vs 1/V is a straight line through the origin. Higher T → isotherm lies farther from the axes. Since density d = m/V, <b>d ∝ P</b> – a gas becomes denser when compressed.")
N.example("Problem 10.1 (type)", ["Apply P₁V₁ = P₂V₂ at constant T; convert V and P into consistent units first", "Book result: the new volume is <b>20 mL</b> (second problem 1.5×10⁻⁴ dm³)"], "V₂ = P₁V₁/P₂")
N.h2("4.2 Charles’ law (constant P, n)")
N.para("<b>At constant pressure the volume of a fixed mass of gas is directly proportional to its absolute temperature</b>: V ∝ T, V₁/T₁ = V₂/T₂. Experimentally, V<sub>t</sub> = V₀(1 + t/273.15): the volume changes by 1/273.15 of its 0 °C volume per °C. Extrapolating the V–t line to V = 0 gives t = <b>−273.15 °C = 0 K, absolute zero</b>, the lowest possible temperature (never reached; real gases liquefy first). Lines of V vs t at different pressures are <b>isobars</b>.")
N.h2("4.3 Gay-Lussac’s law (constant V, n)")
N.para("<b>At constant volume the pressure of a fixed mass of gas is directly proportional to its absolute temperature</b>: P ∝ T, P₁/T₁ = P₂/T₂. P–T lines are <b>isochores</b>. This is why a sealed aerosol can explodes on heating and why tyre pressure rises on a hot day.")
N.h2("4.4 Avogadro’s law (constant T, P)")
N.para("<b>Equal volumes of all gases at the same T and P contain the same number of molecules</b>: V ∝ n. At 273.15 K and 1 atm 1 mol (6.022×10²³ molecules) occupies 22.414 L. Hence M = dRT/P and the density of a gas is proportional to its molar mass.")
N.figure(fig["gaslaws"], 16, "Boyle isotherms, PV–P line, P–1/V line and Charles isobars meeting at −273.15 °C (textbook figs. 10.7–10.10).")

N.h1("5. Ideal Gas Equation")
N.derivation("Derivation of PV = nRT", ["Boyle: V ∝ 1/P (T, n constant)", "Charles: V ∝ T (P, n constant)", "Avogadro: V ∝ n (P, T constant)",
             "Combining the three variations:", ('eq', r"$V = \mathrm{constant}\times\dfrac{nT}{P}$"), "or, introducing the constant R:", ('eq', r"$V = R\,\dfrac{nT}{P}$"), "where R is the proportionality constant – the <b>universal gas constant</b>:", ('eq', r"$PV = nRT$")])
N.para("An <b>ideal gas</b> is one that obeys PV = nRT exactly at all T and P.")
N.table([["Value of R", "Units"], ["8.314", "J K⁻¹ mol⁻¹ (= Pa m³ K⁻¹ mol⁻¹)"], ["0.08206", "L atm K⁻¹ mol⁻¹"], ["0.08314", "L bar K⁻¹ mol⁻¹"], ["1.987 ≈ 2", "cal K⁻¹ mol⁻¹"]], widths=[5, 9])
N.shade_header()
N.bullets(["<b>Combined gas law:</b> P₁V₁/T₁ = P₂V₂/T₂ (fixed n).",
           "<b>Molar mass:</b> since n = m/M, PV = (m/M)RT ⇒ <b>M = mRT/PV</b>.", "<b>Density:</b> d = m/V ⇒ <b>d = PM/RT</b>, or d/M = P/RT; at fixed T and P, denser gas ⇒ larger M."])
N.example("Problem 10.3 / 10.4 (type)", ["Use P₁V₁/T₁ = P₂V₂/T₂ with T in kelvin", "Book answers: P₂ = <b>9 atm</b> (10.3); final temperature 299.63 K = <b>26.48 °C</b> (10.4)"], "always convert °C → K")
N.example("Molar volume at room conditions", ["V = nRT/P = (1 mol)(0.0821 L atm K⁻¹ mol⁻¹)(300 K)/(1 atm)"], "V ≈ 24.6 L")

N.h2("5.1 Dalton’s law of partial pressures")
N.para("<b>The total pressure of a mixture of non-reacting gases is the sum of the partial pressures of the individual gases</b>: P<sub>total</sub> = p₁ + p₂ + p₃ + … Each gas behaves as if alone in the container: p<sub>i</sub> = n<sub>i</sub>RT/V. Dividing, <b>p<sub>i</sub> = x<sub>i</sub> P<sub>total</sub></b> where x<sub>i</sub> = n<sub>i</sub>/n<sub>total</sub> is the mole fraction.")
N.example("Problem 10.5 – 28 g N₂, 8 g He and 40 g Ne at 20 bar", ["n(N₂) = 28/28 = 1; n(He) = 8/4 = 2; n(Ne) = 40/20 = 2; total = 5 mol (book wrongly uses 28 for Ne; molar mass of Ne is 20)", "p = x × 20 bar: N₂ 1/5 → 4; He 2/5 → 8; Ne 2/5 → 8"], "p(N₂) = 4 bar, p(He) = 8 bar, p(Ne) = 8 bar  (sum 20)")
N.h2("5.2 Gas collected over water – aqueous tension")
N.para("A gas collected over water is saturated with water vapour. The vapour pressure of water at that temperature is called <b>aqueous tension</b> (Table 10.5 lists values at different T). <b>P<sub>dry gas</sub> = P<sub>total</sub> − P<sub>aq</sub></b>. Use this corrected pressure in the gas laws.")

N.h1("6. Kinetic Molecular Theory of Gases")
N.numbered(["A gas consists of a large number of extremely small, <b>identical</b> particles (atoms/molecules) in constant random motion.", "The volume of the particles is <b>negligible</b> compared with the volume of the container (large empty space).",
            "There is <b>no attraction or repulsion</b> between gas particles.", "Collisions with each other and the walls are <b>perfectly elastic</b> – no net loss of kinetic energy.",
            "Particles move in straight lines and change direction only on collision. Their pressure on the walls is due to these collisions.", "Different particles have different speeds, hence different kinetic energies; the <b>average kinetic energy is proportional to the absolute temperature</b>.",
            "At any instant the speeds are distributed; the average KE of different gases at the same T is the same."])
N.box("remember", "Explaining the laws", ["Boyle: smaller V → more frequent wall collisions → higher P.", "Charles: higher T → faster molecules → V must increase to keep P constant.", "Gay-Lussac: higher T → harder, more frequent collisions at constant V → P rises.", "Avogadro: more molecules at the same T, P need a larger V."])

N.h1("7. Deviation from Ideal Behaviour – Real Gases")
N.para("Real gases obey PV = nRT only at <b>low pressure and high temperature</b>. Two postulates of the kinetic theory fail: the molecular volume is not negligible at high P, and attractions exist at low T/high P.")
N.table([["Ideal gas", "Real gas"], ["obeys PV = nRT at all T, P", "obeys it only at low P and high T"], ["no intermolecular forces", "forces present, especially at low T"], ["molecular volume zero", "molecular volume finite (matters at high P)"], ["cannot be liquefied", "can be liquefied on cooling and compression"]], widths=[8, 8])
N.shade_header()
N.h2("7.1 Compressibility factor Z")
N.para("<b>Z = PV/nRT</b> (dimensionless). Ideal gas: Z = 1 at all P. Real gases: (i) <b>Z < 1</b> (attraction dominates; gas is more compressible) at moderate pressure, e.g. CO₂, CH₄; (ii) <b>Z > 1</b> at high pressure when repulsion/molecular size dominates; for H₂ and He, which have very weak attractions, Z > 1 at all pressures at ordinary temperature. As P → 0 all gases have Z → 1.")
N.figure(fig["realgas"], 15, "Compressibility factor and P–V curve of a real vs ideal gas (textbook figs. 10.14–10.15).")
N.h2("7.2 Liquefaction and critical constants")
N.para("A gas can be liquefied by <b>cooling and compressing</b>. Thomas Andrews studied CO₂ isotherms: below a certain temperature compression causes a sudden change to liquid (flat portion – liquid and vapour coexist). Above that temperature no pressure can liquefy the gas.")
N.bullets(["<b>Critical temperature T<sub>c</sub></b> – the highest temperature at which a gas can be liquefied by pressure alone.", "<b>Critical pressure P<sub>c</sub></b> – the minimum pressure needed to liquefy the gas at T<sub>c</sub>.", "<b>Critical volume V<sub>c</sub></b> – volume of 1 mole of the gas at T<sub>c</sub> and P<sub>c</sub>.", "A gas below T<sub>c</sub> is called a <b>vapour</b>."])
N.figure(fig["isotherm"], 10, "Isotherms of CO₂ showing the critical point (textbook fig. 10.16).")
N.table([["Gas (Table 10.7)", "T<sub>c</sub> / K (approx.)", "P<sub>c</sub> / atm (approx.)"], ["H₂", "33", "13"], ["He", "5.2", "2.3"], ["N₂", "126", "34"], ["O₂", "155", "50"], ["CO₂", "304", "73"], ["NH₃", "406", "111"], ["H₂O", "647", "218"]], widths=[5, 5, 5])
N.shade_header()
N.para("Gases with strong intermolecular forces (NH₃, H₂O, CO₂) have high T<sub>c</sub> and liquefy easily; weak-force gases (He, H₂) have very low T<sub>c</sub> and are liquefied only by deep cooling.")
N.box("board", "Problems 10.5–10.7 (concept)", ["10.6 – CO₂: below 304 K a compressed sample can become liquid; above 304 K only gas, however high the pressure.", "10.7 – Boiling point = temperature at which vapour pressure = external pressure: <b>normal b.p.</b> of water 100 °C (1 atm), <b>standard b.p.</b> 99.6 °C (1 bar); in a pressure cooker the b.p. is higher; in an evacuated vessel water boils at a much lower temperature."])

N.h1("8. The Liquid State")
N.h2("8.1 Vapour pressure")
N.para("Molecules with enough kinetic energy escape from the liquid surface (<b>evaporation</b>). In a closed vessel the vapour molecules return to the liquid; at <b>equilibrium</b> the rates are equal and the vapour exerts a constant pressure – the <b>vapour pressure</b>, which depends on the nature of the liquid and rises sharply with temperature (Fig. 10.17). Weaker intermolecular forces ⇒ higher vapour pressure (diethyl ether > ethanol > water). The liquid <b>boils</b> when its vapour pressure equals the external pressure.")
N.h2("8.2 Surface tension")
N.para("A molecule in the bulk is attracted equally in all directions; a surface molecule feels a <b>net inward pull</b>, so the surface contracts to the minimum area. <b>Surface tension (γ)</b> is the force acting per unit length perpendicular to a line on the surface (equivalently, energy per unit area). SI unit <b>N m⁻¹</b>. It decreases as temperature rises.")
N.bullets(["Drops and bubbles are spherical (sphere has minimum area for a given volume).", "Rise of liquid in capillary tubes; ink in a pen; absorption by blotting paper.", "A needle or insect floats on water; detergents lower surface tension and help wash oily dirt."])
N.h2("8.3 Viscosity")
N.para("Viscosity is the <b>resistance to flow</b> – the internal friction between adjacent layers moving with different velocities in <b>laminar flow</b>. The force needed to maintain a velocity gradient du/dz over area A is F = ηA(du/dz), where <b>η</b> is the coefficient of viscosity. SI unit <b>N s m⁻² (Pa s)</b>; CGS unit <b>poise</b>, 1 poise = 10⁻¹ kg m⁻¹ s⁻¹. Strong intermolecular forces (glycerol, honey) give high viscosity; viscosity <b>falls</b> as temperature increases. Glass is a <b>supercooled liquid</b> of extremely high viscosity, which is why it does not flow visibly.")
N.figure(fig["surface"], 15, "Surface tension (left) and laminar flow / viscosity (right) (textbook figs. 10.18–10.19).")

N.h1("Exercise – Short Answers")
N.table([["Q", "Answer"], ["1A", "viscosity unit – poise (d)"], ["1B", "2 mol of gas: PV = 2RT (c)"], ["1E", "22.4 dm³ at 105 kPa → at 210 kPa V = 22.4 × 105/210 = 11.2 dm³ (b)"],
         ["5A", "7.567 L"], ["5B", "2.9 cm³"], ["5C", "2.07 dm³ and 1.93 dm³"], ["5D", "2657 m³"], ["5E", "31.7 °C (304.9 K)"], ["5F", "4443 bar"], ["5G", "0.436 mol"], ["5H", "676.6 mm Hg"],
         ["5I", "p(O₂) = 5.25 bar; p(Ne) = 19.75 bar"], ["5J", "12.02 atm"], ["5K", "24.055 dm³"], ["5L", "2.4×10²⁵ molecules"]], widths=[1.8, 15.2])
N.shade_header()
N.h1("Quick Revision")
N.table([["Item", "Key fact"], ["Boyle", "PV = constant (T, n)"], ["Charles", "V/T = constant; absolute zero −273.15 °C"], ["Gay-Lussac", "P/T = constant (V, n)"], ["Avogadro", "V ∝ n; 22.414 L (1 atm) / 22.71 L (1 bar)"],
         ["Ideal gas", "PV = nRT; R = 8.314 J K⁻¹ mol⁻¹ = 0.0821 L atm"], ["Dalton", "P = Σp; p<sub>i</sub> = x<sub>i</sub>P"], ["Z", "PV/nRT; =1 ideal"], ["Critical T", "highest T at which gas can be liquefied"],
         ["H-bond strength", "≈ 40 kJ/mol"], ["Viscosity unit", "poise; N s m⁻²"], ["Surface tension unit", "N m⁻¹"]], widths=[5, 12])
N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Force only among noble-gas atoms", ["ion–dipole", "dipole–dipole", "London dispersion", "hydrogen bond"], "c"), ("Highest b.p. among hydrides of group 16", ["H₂S", "H₂Se", "H₂Te", "H₂O"], "d"),
        ("Value of absolute zero", ["−273.15 °C", "−100 °C", "0 °C", "−373 °C"], "a"), ("Unit of viscosity (CGS)", ["pascal", "poise", "newton", "bar"], "b"),
        ("Compressibility factor of an ideal gas", ["0", "<1", "1", ">1"], "c"), ("1 atm equals", ["10⁵ Pa", "101325 Pa", "76 Pa", "1000 Pa"], "b"),
        ("Gas that can be liquefied by pressure alone only below", ["T<sub>b</sub>", "T<sub>c</sub>", "STP", "0 °C"], "b"), ("Dalton’s law: p(He) in 5 mol mixture with 2 mol He at 20 bar", ["4 bar", "8 bar", "10 bar", "2 bar"], "b"),
        ("Surface tension SI unit", ["N", "N m", "N m⁻¹", "N m⁻²"], "c"), ("Real gases behave ideally at", ["low T, high P", "high T, low P", "high T, high P", "low T, low P"], "b")])
N.answer_key()
N.coverage(["Fritz London", "309.4", "282.7", "Na⁺", "polarizability", "40 kJ/mol", "101325", "22.414", "22.71", "PV = nRT", "8.314", "0.08206", "Dalton", "Problem 10.5", "aqueous tension",
            "elastic", "Compressibility", "critical temperature".capitalize() if False else "Critical temperature", "Critical pressure", "vapour pressure", "Surface tension", "poise", "laminar", "supercooled", "absolute zero", "Avogadro", "Gay-Lussac", "Boyle", "Charles"])
out = os.path.join(ROOT, "NOTES", "C11_Ch10_States_of_Matter", "C11_Ch10_States_of_Matter_Notes.docx")
print(N.save(out, "States of Matter: Gaseous and Liquid States – Notes"))
