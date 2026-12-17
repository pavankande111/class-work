"""Gurukul NOTES – Chemistry XII, Ch 2 Solutions."""
import os, sys, tempfile, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nc12_02_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
R = 0.08206
close = lambda x, y, tol: abs(x - y) <= tol
# worked problems
assert close(6.85e-4 * 0.75, 5.138e-4, 1e-6)                                                    # 2.1
assert close(0.159 * (130 / 760 * 1.013), 0.0275, 0.0003)                                       # 2.2
x2 = (600 - 450) / (700 - 450); assert close(x2, 0.6, 1e-9) and close(450 * (1 - x2) / 600, 0.3, 1e-9)   # 2.3
assert close(((31.8 - 30.74) / 31.8), 0.0333, 0.0002) and close(394 * 18 / (622 * ((31.8 - 30.74) / 31.8)), 342, 3)  # 2.4
M2 = 2.315 * 78 * 640 / (40 * 49); assert close(M2, 58.96, 0.05)                                  # 2.5
assert close(1000 * 2.77 * 50 / (7.21 * 150), 128, 0.5)                                         # 2.6
M = 1000 * 2.42 * 3.795 / (0.36 * 100); assert close(M, 255.1, 0.2) and round(M / 32) == 8        # 2.7
K = 60 * 0.211 * 98.5 / 1.02; assert close(K, 1222.6, 0.2); assert close(K * 1.609 / (0.34 * 86), 67.3, 0.1)   # 2.8
assert close(0.822 * 0.08205 * 298 / ((149 / 760) * 0.3), 342, 2)                               # 2.9
i = 0.680 / (1.86 * 0.2); assert close(i, 1.83, 0.01); assert close(i * 0.2 * R * 273, 8.2, 0.05)   # 2.10 (book 4.48 atm x 1.83)
assert close(0.2 * R * 273, 4.48, 0.01)
i = 0.021 / (1.86 * 0.01); assert close(i, 1.13, 0.005)                                         # 2.11 -> alpha 13 %
assert close(2.47 * 3.4 * R * 300 / (111 * 2.5), 0.745, 0.003)                                  # 2.12
assert close(2.95 / (2 * 1.86), 0.793, 0.001)                                                   # 2.14
assert close(3 * 2.32, 6.96, 1e-9)                                                              # expected dTf of CaCl2
# exercises
assert 24 * 0.5 == 12                                                                           # 1 i
p_cell = 0.3 * R * 310; p_kcl = 2 * 0.1 * R * 310; assert close(p_cell - p_kcl, 2.54, 0.02)       # 1 vii
assert close(7.65 / (R * 310) * 180 / 10, 5.41, 0.05)                                           # 1 viii : % w/v
assert close(0.159 * 0.164, 0.026, 0.0005)                                                      # 1 xi
assert close(0.605 / 0.245, 2.47, 0.01)                                                         # 3 iv
assert close(3.8e-3 / 32 / 2.2e-3, 0.054, 0.0005)                                               # 8
xu = (2.8 / 60) / (2.8 / 60 + 50 / 18); assert close(17 * (1 - xu), 16.72, 0.01)                  # 9  (book prints 16.17)
m_s = (5 / 342) / 0.095; m_g = (5 / 180) / 0.095; dTs = 273.15 - 271; assert close(273.15 - dTs * m_g / m_s, 269.06, 0.05)   # 10
assert close(1.76 / 3.07, 0.573, 0.001)                                                         # 11
C = 12.16 / (R * 298); m = 1.03 / 1.86; Mm = (1063 - 1000 * C / m) / C; assert close(Mm, 334, 3)  # 12
xt = (30 / 92) / (30 / 92 + 70 / 78); Pb = 118.2 * (1 - xt); Pt = 36.7 * xt; assert close(Pb, 86.7, 0.1) and close(Pb + Pt, 96.5, 0.1)  # 13
i = 1.0135; assert close(1.86 * 0.1 * i, 0.189, 0.0005) and close(i * 0.1 * R * 298, 2.48, 0.01)  # 14
i = 0.510 / (1.86 * 0.15); assert close(i, 1.83, 0.01) and close(i * 0.15 * R * 273, 6.15, 0.03)   # 15

N = Notes("CHEMISTRY", "Ch2", class_label="12")
N.title("Chapter 2 : Solutions", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Types of solutions, saturated/supersaturated, solubility and the factors affecting it; Henry's law",
      "Raoult's law, ideal and non-ideal solutions (positive and negative deviations)", "Colligative properties: lowering of vapour pressure, elevation of boiling point, depression of freezing point, osmotic pressure; molar-mass determination",
      "Electrolytes: van't Hoff factor i, degree of dissociation, modified colligative equations"])
N.h1("1. Introduction and Types of Solutions")
N.para("A <b>solution</b> is a homogeneous mixture of two or more pure substances; a true solution has a <b>solvent</b> and one or more <b>solutes</b>. (Homogeneous mixtures are true solutions or colloids, classified by particle size.) Here we study <b>binary</b> true solutions. Solute and solvent may each be solid, liquid or gas, giving nine types:")
N.table([["Solute", "Solvent", "Examples"], ["Solid", "Liquid", "sea water, benzoic acid in benzene, sugar in water"], ["Solid", "Solid", "alloys – brass, bronze"], ["Solid", "Gas", "iodine in air"], ["Liquid", "Liquid", "gasoline, ethanol in water"], ["Liquid", "Solid", "amalgams – mercury in silver"], ["Liquid", "Gas", "chloroform in nitrogen"],
         ["Gas", "Liquid", "carbonated water (CO₂ in water), O₂ in water"], ["Gas", "Solid", "H₂ in palladium"], ["Gas", "Gas", "air"]], widths=[3, 3, 11])
N.shade_header()
N.h1("2. Solubility")
N.para("On adding solute to solvent dissolution is fast at first and then slows; a <b>dynamic equilibrium</b> is reached when the rate of dissolution equals the rate of crystallisation: solute + solvent ⇌ solution. A <b>saturated solution</b> holds the maximum solute at a given temperature; a <b>supersaturated solution</b> holds more than the equilibrium amount – it is unstable and a tiny crystal of solute precipitates the excess. <b>Solubility</b> is the amount of solute per unit volume of saturated solution at a given temperature (maximum concentration, mol L⁻¹).")
N.h2("2.1 Factors affecting solubility")
N.numbered(["<b>Nature of solute and solvent – ‘like dissolves like’:</b> polar solutes dissolve in polar solvents because solute–solute, solvent–solvent and solute–solvent interactions are of similar magnitude. NaCl dissolves in water (strong ion–dipole attraction compensates the ion–ion and H-bond energies); non-polar cholesterol and naphthalene dissolve in non-polar benzene but not in water; sugar dissolves in water through hydrogen bonds.",
            "<b>Temperature:</b> depends on the enthalpy of solution (Le Chatelier). If dissolution is endothermic (KCl, KNO₃, NH₄NO₃) solubility increases with T; if exothermic (CaCl₂, Li₂SO₄·H₂O) solubility should decrease with T. But there is no direct correlation (CaCl₂ is exothermic yet its solubility rises with T). Anhydrous Na₂SO₄ dissolves exothermically and its solubility decreases with temperature. NaBr, NaCl, KCl change slightly; KNO₃, NaNO₃, KBr rise appreciably; Na₂SO₄ falls (Fig. 2.1).",
            "<b>Pressure:</b> no effect on solids and liquids (incompressible); the solubility of <b>gases in liquids increases with pressure</b> – Henry's law. <b>Gases in water:</b> solubility usually decreases with rise of temperature because dissolution is condensation (exothermic) – hot cooling-water from industry lowers dissolved O₂, harming fish."])
N.figure(fig["solubility"], 15, "Solubility of solids vs temperature, and of a gas vs pressure.")
N.h2("2.2 Henry's law")
N.box("def", "Henry's law", ["The solubility of a gas in a liquid is directly proportional to the pressure of the gas over the solution:  <b>S = K<sub>H</sub> P</b>.  S in mol L⁻¹, P in bar; K<sub>H</sub> (Henry's law constant) has unit mol L⁻¹ bar⁻¹ and equals the solubility when P = 1 bar."])
N.bullets(["<b>Soft drinks:</b> the bottle is sealed under high CO₂ partial pressure, so more CO₂ dissolves; on opening, the excess escapes with effervescence.", "<b>Exceptions:</b> NH₃ and CO₂ react with water (NH₃ + H₂O ⇌ NH₄⁺ + OH⁻; CO₂ + H₂O ⇌ H₂CO₃) and so are more soluble than Henry's law predicts.",
           "O₂ has low solubility in water, but is highly soluble in blood because it binds to haemoglobin: Hb + 4O₂ → Hb(O₂)₄."])
N.example("Problem 2.1 – N₂ in water", ["K<sub>H</sub> = S/P = 6.85 × 10⁻⁴ mol L⁻¹ / 1 bar = 6.85 × 10⁻⁴ mol L⁻¹ bar⁻¹", "At 0.75 bar: S = 6.85 × 10⁻⁴ × 0.75"], "K<sub>H</sub> = 6.85 × 10⁻⁴ mol L⁻¹ bar⁻¹;  S = 5.14 × 10⁻⁴ M")
N.example("Problem 2.2 – CH₃Br, K<sub>H</sub> = 0.159 mol L⁻¹ bar⁻¹, P = 130 mm Hg", ["P = 130/760 atm × 1.013 = 0.173 bar", "S = 0.159 × 0.173"], "S = 0.0275 M")
N.h1("3. Vapour Pressure of Solutions of Liquids in Liquids – Raoult's Law")
N.para("In a binary solution of volatile liquids A₁ and A₂ both appear in the vapour; partial pressures depend on mole fractions.")
N.box("def", "Raoult's law", ["The partial vapour pressure of any volatile component of a solution equals the vapour pressure of the pure component multiplied by its mole fraction in the solution:  <b>P₁ = x₁P₁°,  P₂ = x₂P₂°</b>."])
N.para("By Dalton's law the total pressure is P = P₁ + P₂ = x₁P₁° + x₂P₂°. With x₁ = 1 − x₂:")
N.eqn("$P = P_1^0 + (P_2^0 - P_1^0)\\,x_2$", 12)
N.para("P versus x₂ is a straight line from P₁° (x₂ = 0) to P₂° (x₂ = 1); P₁ vs x₁ and P₂ vs x₂ are straight lines through the origin. <b>Composition of vapour:</b> if y₁, y₂ are mole fractions in the vapour, P₁ = y₁P and P₂ = y₂P.")
N.example("Problem 2.3 – P₁° = 450, P₂° = 700 mm Hg, total P = 600 mm Hg", ["600 = (700 − 450)x₂ + 450 ⇒ x₂ = 150/250 = 0.6, x₁ = 0.4", "y₁ = P₁°x₁/P = 450 × 0.4/600 = 0.3;  y₂ = 0.7"], "liquid x₁ = 0.4, x₂ = 0.6; vapour y₁ = 0.3, y₂ = 0.7")
N.h2("3.1 Ideal and non-ideal solutions")
N.table([["Ideal solution", "Non-ideal solution"], ["obeys Raoult's law over the whole concentration range", "does not obey Raoult's law"], ["ΔmixH = 0 (no heat change) and ΔmixV = 0 (volumes additive)", "ΔmixH and ΔmixV ≠ 0"], ["A–A, B–B and A–B interactions are comparable", "A–B interactions differ from A–A and B–B"], ["vapour pressure lies between those of the pure components; e.g. benzene + toluene (nearly ideal)", "vapour pressure higher or lower than those of both pure components"]], widths=[8.5, 8.5])
N.shade_header()
N.figure(fig["raoult"], 16, "Ideal solution, positive and negative deviations from Raoult's law (textbook figs. 2.2–2.4).")
N.bullets(["<b>Positive deviation:</b> solute–solvent attraction <b>weaker</b> than solute–solute and solvent–solvent; vapour pressure higher than the Raoult value. Ethanol + acetone; carbon disulphide + acetone.", "<b>Negative deviation:</b> solute–solvent attraction <b>stronger</b>; vapour pressure lower than expected. Phenol + aniline; chloroform + acetone."])
N.h1("4. Colligative Properties")
N.para("<b>Colligative properties</b> depend on the <b>number of solute particles</b>, not on their nature: (1) lowering of vapour pressure, (2) elevation of boiling point, (3) depression of freezing point, (4) osmotic pressure. The treatment applies to dilute solutions (≈ 0.2 M or less) of non-volatile non-electrolytes.")
N.h2("4.1 Lowering of vapour pressure")
N.para("A non-volatile solute lowers the vapour pressure of the solvent: some surface positions are occupied by solute molecules that do not vapourise, so fewer solvent molecules escape per unit area. With P₁ = P₁°x₁ and x₁ = 1 − x₂:")
N.derivation("Relative lowering of vapour pressure", ["P₁ = P₁°(1 − x₂) = P₁° − P₁°x₂", "P₁° − P₁ = P₁°x₂, so ΔP = P₁°x₂", ('eq', "$\\dfrac{P_1^0 - P_1}{P_1^0} = x_2 = \\dfrac{n_2}{n_1 + n_2}$"),
        "For dilute solutions n₁ ≫ n₂ so x₂ ≈ n₂/n₁ = (W₂/M₂)/(W₁/M₁):", ('eq', "$\\dfrac{P_1^0 - P_1}{P_1^0} = \\dfrac{W_2 M_1}{M_2 W_1}$")])
N.para("The <b>relative lowering of vapour pressure equals the mole fraction of the solute</b> – a colligative property that gives M₂.")
N.example("Problem 2.4 – 394 g non-volatile solute in 622 g water; P = 30.74 mm Hg (P° = 31.8)", ["(31.8 − 30.74)/31.8 = 0.0333 = (394 × 18)/(M₂ × 622)", "M₂ = 11.4/0.0333"], "M₂ = 342 g mol⁻¹")
N.example("Problem 2.5 – benzene P° = 640, solution 600 mm Hg; 2.315 g solute in 49 g benzene (M₁ = 78)", ["(640 − 600)/640 = (2.315 × 78)/(M₂ × 49)", "M₂ = 2.315 × 78 × 640/(40 × 49)"], "M₂ = 58.96 g mol⁻¹")
N.h2("4.2 Elevation of boiling point")
N.para("A liquid boils when its vapour pressure equals the external pressure. The vapour-pressure curve of the solution lies below that of the pure solvent, so it must be heated to a higher temperature to reach 760 mm Hg: T<sub>b</sub> > T<sub>b</sub>°.")
N.figure(fig["vptemp"], 15, "Boiling point elevation and freezing point depression from vapour-pressure curves (textbook figs. 2.6, 2.7).")
N.eqn("$\\Delta T_b = T_b - T_b^0 = K_b\\, m$", 12)
N.para("<b>K<sub>b</sub></b> (ebullioscopic or molal elevation constant) is the elevation for a 1 molal solution; unit K kg mol⁻¹ (same value in °C kg mol⁻¹ since only a difference is involved). Concentration is expressed as <b>molality</b> because the temperature changes and molality is independent of temperature (molarity is not).")
N.derivation("Molar mass from boiling-point elevation", ["Molality m = (W₂/M₂)/(W₁/1000) = 1000W₂/(M₂W₁)", "ΔT<sub>b</sub> = K<sub>b</sub> × 1000W₂/(M₂W₁)", ('eq', "$M_2 = \\dfrac{1000\\,K_b\\,W_2}{\\Delta T_b\\,W_1}$")])
N.example("Problem 2.6 – ethyl acetate, 50 g solute in 150 g, boils at 84.27 °C (normal b.p. 77.06 °C), K<sub>b</sub> = 2.77", ["ΔT<sub>b</sub> = 7.21 K;  M₂ = 1000 × 2.77 × 50/(7.21 × 150)"], "M₂ = 128 g mol⁻¹")
N.example("Problem 2.7 – 3.795 g sulphur in 100 g CS₂ boils at 319.81 K (CS₂ 319.45 K), K<sub>b</sub> = 2.42", ["ΔT<sub>b</sub> = 0.36 K; M₂ = 1000 × 2.42 × 3.795/(0.36 × 100) = 255.1", "255.1/32 = 7.97 ≈ 8"], "molecular formula S₈")
N.h2("4.3 Depression of freezing point")
N.para("At the freezing point solid and liquid have the same vapour pressure. The solute does not dissolve in the solid solvent. Because the vapour-pressure curve of the solution lies below the liquid solvent's, it meets the solid-solvent curve at a lower temperature: T<sub>f</sub> < T<sub>f</sub>°. In the solution the solvent molecules are separated by solute molecules, attractions are weakened, and a lower temperature is needed for the phase change.")
N.eqn("$\\Delta T_f = T_f^0 - T_f = K_f\\, m \\qquad M_2 = \\dfrac{1000\\,K_f\\,W_2}{\\Delta T_f\\,W_1}$", 12)
N.para("<b>K<sub>f</sub></b> – cryoscopic (freezing-point depression) constant; unit K kg mol⁻¹; for water 1.86.")
N.example("Problem 2.8 – urea (60 g mol⁻¹) 1.02 g in 98.5 g solvent lowers f.p. by 0.211 K; unknown 1.609 g in 86 g lowers it by 0.34 K", ["1000K<sub>f</sub> = M₂ΔT<sub>f</sub>W₁/W₂ = 60 × 0.211 × 98.5/1.02 = 1222.6 g K mol⁻¹ (the book prints 1247 – an arithmetic slip)", "M₂′ = 1222.6 × 1.609/(0.34 × 86)"], "M₂′ = 67.3 g mol⁻¹")
N.h2("4.4 Osmosis and osmotic pressure")
N.bullets(["A <b>semipermeable membrane</b> (e.g. cellophane) has pores that let solvent molecules pass but not larger solute molecules or ions.", "<b>Osmosis:</b> net spontaneous flow of solvent through a semipermeable membrane into the solution, or from a dilute to a more concentrated solution – solvent passes both ways but faster toward the solution because its vapour pressure is higher.",
           "<b>Osmotic pressure (π):</b> the hydrostatic pressure that stops osmosis. In the thistle-tube experiment the liquid rises until the column's hydrostatic pressure (hρg) forces solvent back at the same rate; π = hρg. It exists only when solution and solvent are separated by a semipermeable membrane; it is not a pressure produced by the solution itself."])
N.figure(fig["osmosis"], 15.5, "Osmosis, osmotic pressure and reverse osmosis (textbook figs. 2.8–2.10).")
N.bullets(["<b>Isotonic</b> solutions have the same osmotic pressure (0.1 M urea and 0.1 M sucrose) – no net flow across a membrane. The more concentrated one with higher π is <b>hypertonic</b>; the more dilute one with lower π is <b>hypotonic</b>."])
N.derivation("Van't Hoff equation for osmotic pressure", ["For dilute solutions π = n₂RT/V = MRT, where M is molarity, R = 0.08206 dm³ atm K⁻¹ mol⁻¹ (π in atm).", "Molarity is used (not molality) because π is measured at one constant temperature.", ('eq', "$\\pi = \\dfrac{W_2 R T}{M_2 V} \\;\\Rightarrow\\; M_2 = \\dfrac{W_2 R T}{\\pi V}$")])
N.para("Osmotic pressure is large and easily measured, so it is the best method for <b>expensive or small-quantity substances</b> and for polymers and proteins.")
N.para("<b>Reverse osmosis:</b> applying a pressure greater than π to the solution side reverses the flow – pure solvent passes from the solution to the pure solvent; used to desalinate sea water.")
N.example("Problem 2.9 – 0.822 g in 300 mL has π = 149 mm Hg at 298 K", ["π = 149/760 = 0.196 atm;  M₂ = 0.822 × 0.08205 × 298/(0.196 × 0.3)"], "M₂ = 342 g mol⁻¹")
N.h1("5. Colligative Properties of Electrolytes")
N.para("Electrolytes dissociate, so the number of particles is larger and the colligative effects are greater than for a non-electrolyte of the same concentration; the molar masses calculated from them are lower than the formula masses. <b>Example:</b> if 1.25 m sucrose has ΔT<sub>f</sub> = 2.32 °C, 1.25 m CaCl₂ (3 ions) is expected to give 3 × 2.32 = 6.96 °C.")
N.box("def", "van't Hoff factor (i)", ["<b>i = (colligative property observed for the electrolyte) / (property for a non-electrolyte of the same concentration) = moles of particles after dissociation / moles of formula units dissolved = formula (theoretical) mass / observed molar mass.</b>  i = 1 for non-electrolytes; 2 for KNO₃, NaCl; 3 for Na₂SO₄, CaCl₂."])
N.bullets(["i is less than the ideal value in concentrated solutions because of <b>ion-pair</b> formation by electrostatic attraction (fewer particles); the ideal values hold only at infinite dilution.", "<b>Modified equations:</b>  ΔP = i P₁°x₂;  ΔT<sub>b</sub> = iK<sub>b</sub>m;  ΔT<sub>f</sub> = iK<sub>f</sub>m;  π = iMRT = iW₂RT/(M₂V)."])
N.derivation("van't Hoff factor and degree of dissociation (α)", ["AₓB<sub>y</sub> ⇌ xA<sup>y+</sup> + yB<sup>x−</sup>.  Start: 1 mol, 0, 0.  Equilibrium: (1 − α), xα, yα.", "Total moles = (1 − α) + xα + yα = 1 + α(x + y − 1) = 1 + α(n − 1), where n = x + y ions per formula unit.", ('eq', "$i = 1 + \\alpha\\,(n-1) \\;\\Rightarrow\\; \\alpha = \\dfrac{i-1}{n-1}$")])
N.example("Problem 2.10 – 0.2 m KCl freezes at −0.680 °C (K<sub>f</sub> = 1.86)", ["i = 0.680/(1.86 × 0.2) = 1.83", "π<sub>0</sub> = MRT = 0.2 × 0.08205 × 273 = 4.48 atm; π = 1.83 × 4.48"], "i = 1.83;  π = 8.2 atm")
N.example("Problem 2.11 – 0.01 m formic acid freezes at −0.021 °C", ["i = 0.021/(1.86 × 0.01) = 1.13;  α = (i − 1)/(n − 1) = 0.13 (n = 2)"], "α = 13 %")
N.example("Problem 2.12 – 3.4 g CaCl₂ in 2.5 L at 300 K, i = 2.47", ["π = iW₂RT/(M₂V) = 2.47 × 3.4 × 0.08206 × 300/(111 × 2.5)"], "π = 0.745 atm")
N.example("Problem 2.13 – maximum ΔT<sub>b</sub> and minimum ΔT<sub>f</sub> (complete dissociation)", ["(a) 0.1 m KCl → 0.2 mol particles; (b) 0.05 m NaCl → 0.1; (c) 1 m AlPO₄ → 2.0; (d) 0.1 m MgSO₄ → 0.2"], "maximum ΔT<sub>b</sub> – AlPO₄ (c); minimum ΔT<sub>f</sub> depression – NaCl (b)")
N.example("Problem 2.14 – KBr solution freezes at −2.95 °C", ["i = 2;  m = ΔT<sub>f</sub>/(iK<sub>f</sub>) = 2.95/(2 × 1.86)"], "m = 0.793 mol kg⁻¹")
N.para("<b>Ordering osmotic pressure (assume complete ionisation):</b> particles per formula – Li₂SO₄ 3, KCl 2, Al₂(SO₄)₃ 5, BaCl₂ 3: effective concentrations 1.5, 1.0, 2.5 and 0.3 m, so π: 0.1 m BaCl₂ < 0.5 m KCl < 0.5 m Li₂SO₄ < 0.5 m Al₂(SO₄)₃.")

N.h1("Exercise – Short Answers and Numericals")
N.table([["Q", "Answer"], ["1", "i-d (12 mm Hg: x₁ = 0.5);  ii-all four are colligative in principle (vapour pressure, b.p., f.p. and osmotic pressure; the property itself – ‘lowering’/‘elevation’ – is colligative);  iii-a (molarity);  iv-a (1 m);  v-a (nature of solvent);  vi-b;  vii-b (7.63 − 5.09 = 2.54 atm);  viii-a (5.41 %);  ix-d;  x-a;  xi-c (0.026 M);  xii-c is NOT correct (0.1 M urea ≠ 0.05 M sucrose)"],
         ["2 iv", "ΔT<sub>f</sub> = iK<sub>f</sub>m; with the printed value (−4.3 °C) i would be 23, impossible; the intended value is −0.43 °C, giving i = 0.43/0.186 = 2.3 (≈ 3 for full dissociation of K₂SO₄)"], ["2 vii", "0.05 m Al₂(SO₄)₃ gives 5 × 0.05 = 0.25 mol particles/kg versus 0.2 for 0.1 m NaCl, so it has the higher depression"],
         ["2 ix", "methyl alcohol is volatile, so b.p. of water is lowered (the solution does not satisfy the non-volatile solute condition)"], ["2 x", "osmotic pressure – large, easily measured at room temperature, works for biomolecules"], ["3 iv", "i = 0.605/0.245 = 2.47"],
         ["8", "3.8 mg L⁻¹ O₂ = 1.19 × 10⁻⁴ mol L⁻¹; K<sub>H</sub> = 2.2 × 10⁻³ mol L⁻¹ atm⁻¹ ⇒ P = 0.054 atm"], ["9", "x(urea) = 0.0165; P = 17(1 − 0.0165) = 16.72 mm Hg (the book prints 16.17 – transposed digits)"], ["10", "5 % cane sugar: m = 0.154; 5 % glucose: m = 0.292; ΔT<sub>f</sub> (sugar) = 273.15 − 271 = 2.15 K ⇒ glucose ΔT<sub>f</sub> = 2.15 × 0.292/0.154 = 4.08 K ⇒ 269.06 K"],
         ["11", "m = ΔT<sub>b</sub>/K<sub>b</sub> = 1.76/3.07 = 0.573 mol kg⁻¹"], ["12", "C = π/RT = 0.497 M; m = 1.03/1.86 = 0.554; in 1 L (1063 g) solvent = 1063 − 0.497M₂ ⇒ M₂ ≈ 334 g mol⁻¹"], ["13", "x(toluene) = 0.267; P(benzene) = 86.7, P(toluene) = 9.8, total P = 96.5 mm Hg"],
         ["14", "i = 1.0135; ΔT<sub>f</sub> = 0.189 K ⇒ f.p. −0.189 °C; π = 1.0135 × 0.1 × 0.08206 × 298 = 2.48 atm"], ["15", "i = 0.510/(1.86 × 0.15) = 1.83; π = 1.83 × 0.15 × 0.08206 × 273 = 6.15 atm"]], widths=[2, 15])
N.shade_header()
N.h1("Quick Revision")
N.table([["Law / property", "Formula"], ["Henry", "S = K<sub>H</sub>P"], ["Raoult (non-volatile solute)", "(P° − P)/P° = x₂ = W₂M₁/(M₂W₁)"], ["Boiling point elevation", "ΔT<sub>b</sub> = K<sub>b</sub>m;  M₂ = 1000K<sub>b</sub>W₂/(ΔT<sub>b</sub>W₁)"], ["Freezing point depression", "ΔT<sub>f</sub> = K<sub>f</sub>m;  M₂ = 1000K<sub>f</sub>W₂/(ΔT<sub>f</sub>W₁)"], ["Osmotic pressure", "π = MRT;  M₂ = W₂RT/(πV)"], ["van't Hoff", "i = 1 + α(n − 1);  multiply colligative effects by i"]], widths=[6, 11])
N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Raoult's law for a non-volatile solute gives relative lowering equal to", ["mole fraction of solvent", "mole fraction of solute", "molality", "molarity"], "b"), ("Solubility of a gas in a liquid", ["increases with pressure", "is independent of pressure", "decreases with pressure", "is inversely proportional to T only"], "a"),
        ("Positive deviation from Raoult's law shows", ["stronger A–B attraction", "weaker A–B attraction", "ΔmixH < 0", "ΔmixV < 0"], "b"), ("Which has the highest boiling point elevation (equal molality)?", ["glucose", "NaCl", "CaCl₂", "urea"], "c"), ("K<sub>f</sub> depends on", ["solute", "solvent", "both", "temperature of solute"], "b"),
        ("Solutions with the same osmotic pressure are", ["hypertonic", "hypotonic", "isotonic", "ideal"], "c"), ("van't Hoff factor of a non-electrolyte", ["0", "1", "2", "depends on solvent"], "b"), ("Reverse osmosis requires a pressure", ["equal to π", "less than π", "greater than π", "zero"], "c"),
        ("i for 100 % dissociated K₂SO₄", ["1", "2", "3", "4"], "c"), ("Best colligative property for polymers", ["Δp", "ΔT<sub>b</sub>", "ΔT<sub>f</sub>", "osmotic pressure"], "d")])
N.answer_key()
N.coverage(["Saturated", "Supersaturated", "Solubility", "like dissolves like", "Henry", "Raoult", "Dalton", "Ideal solution", "Positive deviation", "Negative deviation", "Colligative", "Relative lowering", "Problem 2.1", "Problem 2.2", "Problem 2.3", "Problem 2.4", "Problem 2.5", "Problem 2.6", "Problem 2.7", "Problem 2.8", "Problem 2.9",
            "Problem 2.10", "Problem 2.11", "Problem 2.12", "Problem 2.13", "Problem 2.14", "ebullioscopic", "cryoscopic", "semipermeable", "Isotonic", "hypertonic", "hypotonic", "Reverse osmosis", "van't Hoff factor", "degree of dissociation"])
out = os.path.join(ROOT, "NOTES", "C12_Ch02_Solutions", "C12_Ch02_Solutions_Notes.docx")
print(N.save(out, "Solutions – Notes"))
