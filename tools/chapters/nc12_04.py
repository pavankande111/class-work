"""Gurukul NOTES – Chemistry XII, Ch 4 Chemical Thermodynamics."""
import os, sys, tempfile
from math import log, log10
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nc12_04_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
R = 8.314
close = lambda x, y, tol: abs(x - y) <= tol
assert close(-1.2 * 5 * 100, -600, 1e-9)                                                        # 4.1
assert close(4862.4 / 100 / 12, 4.052, 0.001)                                                   # 4.2
assert close(-1 * (0.15 - 0.3) * 100, 15.0, 1e-9)                                               # 4.3
assert close(-2.303 * 2 * R * 300 * log10(1.5), -2023, 1)                                       # 4.4
assert close(100 / 10 ** (-1200 / (2.303 * 0.5 * R * 298)), 263.4, 0.2)                          # 4.5
assert close(-0.3 * 2.3 * 100, -69, 1e-9) and close(-2.303 * 0.3 * R * 300 * log10(16 / 13.7), -116.1, 0.2)   # 4.6
assert close(-84.4 + 2 * R * 298 / 1000, -79.44, 0.01)                                          # 4.7
assert close(2 * R * 298, 4955, 1)                                                              # 4.9
assert close(4 * -393.5 + 6 * -285.8 + 2 * 84.9, -3119, 0.5)                                    # 4.10
assert close(-393.5 + 2 * -285.8 + 74.8, -890.3, 0.05)                                          # 4.11
assert 159 + 435 - 2 * 389 == -184 and 414 + 243 - 431 + 104 == 330                              # 4.12, 4.13
assert close(847.6 - 1670, -822.4, 1e-9) and close(-221 - 65.3 + 911, 624.7, 1e-9)               # 4.14, 4.15 (book rounds to 624)
assert close(-110 - 400 * 0.04, -126, 1e-9) and close(50 + 250 * 0.130, 82.5, 1e-9)              # 4.16
assert close(-224 / -0.153, 1464, 0.5)                                                          # 4.17
assert close(-2.303 * R * 298 * log10(3.356e17) / 1000, -100.0, 0.05)                           # 4.18
assert close(238.6e3 / 298 + 36.7, 837.4, 0.1)                                                  # 4.19
Q = 2 / (4 * 4); assert close(-24.8 + 2.303 * R * 298 / 1000 * log10(Q), -29.95, 0.01)          # 4.20
assert close(572e3 / 298, 1919, 1) and close(-327 + 1919.5, 1592.5, 0.1)                        # text example
assert close(5.89 / (6.24 / 46), 43.4, 0.05)                                                    # Ex 1 vi
assert close(238.9e3 / 298, 801.7, 0.05) and close(40630 / 108.8, 373.4, 0.05)                  # 1 vii, ix
assert close((434 + 242) / 2 - 431, -93, 1e-9)                                                  # 1 x
assert close(-2.5 * 2 * 100, -500, 1e-9)                                                        # 1 ii
assert close(-824 * -1 + 3 * -393 - 3 * -110 + 0, -25 * -1 * -1, 30) and close(3 * -393 - (-824 + 3 * -110), -25, 1e-9)   # 3 ix
assert close(12 / 28 / 4 * 1200, 128.6, 0.05)                                                   # 3 ix (q)
assert close(-(24 / 32) * R * 298 * 2.303 * log10(1.6), -873.4, 0.3)                            # 4 vii
assert close(36.0 / 1.2e5 * 1e6, 300, 0.01)                                                     # 4 vi (cm3 compressed) -> 500-300=200
assert close(-3 * 2 * R * 373 / 1000, -18.6, 0.01) and close(-3 * 1.65 * R * 373 / 1000, -15.35, 0.01)   # 4 viii/xx
assert close(-72.3 + R * 298 / 1000, -69.8, 0.05) and close(R * 298 / 1000, 2.48, 0.01)         # 4 xii
assert close(-43 * (4 - 8) * 100 / 1000, 17.2, 1e-9)                                            # 4 xiii
assert close(R * 473 / 4, 983, 1)                                                               # 4 xiv a (J, book prints kJ)
assert close(38.55 / (6 / 32), 205.6, 0.05)                                                     # 4 xv
assert close(-393 + 2 * -286 + 726, -239, 1e-9)                                                 # 4 xvi
assert close(17.3 - 2 * 14.4 - 4 * 0.02, -11.58, 1e-9)                                          # 4 xvii
assert close(10 * 6.01 + 180 * 4.18 * 100 / 1000 + 10 * 40.7, 542.3, 0.1)                       # 4 xviii
assert close(-620 + 10.0, -610, 1e-9)                                                           # 4 xix (1 bar; book 1 atm -> 10.13)
assert close(196 - 298 * -0.126, 233.5, 0.05) and 219 - 298 * -0.021 > 0                         # 4 x, xi

N = Notes("CHEMISTRY", "Ch4", class_label="12")
N.title("Chapter 4 : Chemical Thermodynamics", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["System, surroundings, state/path functions, types of process; PV work, reversible (maximum) work",
      "First law: ΔU = Q + W; enthalpy H = U + PV; ΔH = ΔU + Δn<sub>g</sub>RT; enthalpies of phase changes, formation, combustion, bond enthalpy; Hess's law",
      "Entropy and the second law; Gibbs energy ΔG = ΔH − TΔS; spontaneity; ΔG° = −RT ln K"])
N.h1("1. Basic Terms of Thermodynamics")
N.para("Thermodynamics deals with energy changes in physical and chemical transformations. It tells <b>whether</b> a change can occur, but nothing about its <b>rate</b> or mechanism.")
N.h2("1.1 System and surroundings")
N.para("The part of the universe under investigation is the <b>system</b>; everything else (cylinder, room …) is the <b>surroundings</b>. Universe = system + surroundings.")
N.table([["Type", "Energy exchange", "Matter exchange", "Example"], ["Open", "yes", "yes", "hot coffee in an open cup"], ["Closed", "yes", "no", "coffee covered with a saucer"], ["Isolated", "no", "no", "covered coffee in an insulated flask"]], widths=[3, 4, 4, 6]); N.shade_header()
N.para("An <b>open system</b> (cup of hot coffee) exchanges both energy and matter – it cools and its vapour escapes. A <b>closed system</b> (covered cup) exchanges energy only. An <b>isolated system</b> (insulated, covered cup) exchanges neither.")
N.figure(fig["systems"], 14, "Open, closed and isolated systems (textbook fig. 4.2).")
N.h2("1.2 Properties and functions")
N.bullets(["<b>Extensive</b> property – depends on the amount of matter: mass, volume, internal energy, heat capacity, number of moles. <b>Intensive</b> property – independent of amount: pressure, temperature, density, surface tension, viscosity, melting/boiling point, specific heat. (Density = mass/volume is a ratio of two extensive quantities, so the amount cancels.)",
           "<b>State functions</b> (P, V, T, U, H, S, G) define the state and depend only on initial and final states, not on the path; ΔX = X<sub>final</sub> − X<sub>initial</sub>. <b>Path functions</b> – work (W) and heat (Q) – depend on the path.",
           "A system is in <b>thermodynamic equilibrium</b> when its state functions do not change with time; only equilibrium states are considered. A <b>process</b> is a transition from one equilibrium state to another."])
N.h2("1.3 Types of process")
N.table([["Process", "Condition", "Consequence"], ["Isothermal", "T constant", "ΔT = 0; for an ideal gas ΔU = 0"], ["Isobaric", "P constant (open lab vessels)", "ΔP = 0; Q<sub>p</sub> = ΔH"], ["Isochoric", "V constant (closed container)", "ΔV = 0; Q<sub>v</sub> = ΔU"], ["Adiabatic", "no heat exchange", "Q = 0"], ["Reversible", "P<sub>ext</sub> differs from P by an infinitesimal amount", "infinitely slow; infinite steps; reversed by an infinitesimal change; mechanical equilibrium at every step"]], widths=[3, 6, 8]); N.shade_header()
N.h1("2. Heat, Work and Sign Convention")
N.para("<b>Heat (Q)</b> is energy exchanged because of a temperature difference; <b>work (W)</b> in thermodynamics is mainly pressure–volume work. Energy entering the system is <b>positive</b>, energy leaving is <b>negative</b>: +Q heat absorbed, −Q heat released; +W work done <b>on</b> the system (compression), −W work done <b>by</b> the system (expansion).")
N.derivation("Expression for PV work", ["A gas at pressure P is enclosed in a cylinder with a frictionless piston of area A; the opposing external pressure is P<sub>ext</sub>. Force on the piston f = −P<sub>ext</sub> × A.",
             "If the piston moves a distance d, W = f × d = −P<sub>ext</sub> × A × d, and A × d = ΔV, so", ('eq', "$W = -P_{ext}\\,\\Delta V = -P_{ext}(V_2 - V_1)$"),
             "Expansion: V₂ > V₁, W < 0 (work done by the system). Compression: W > 0. Free expansion into vacuum: P<sub>ext</sub> = 0 so W = 0.  Units: 1 dm³ bar = 100 J (1 bar = 10⁵ Pa)."])
N.figure(fig["pvwork"], 15.5, "Work in a single-step and in a reversible isothermal expansion.")
N.example("Problem 4.1 – 3 mol ideal gas expands 15 → 20 dm³ against 1.2 bar", ["W = −1.2 bar × 5 dm³ = −6 dm³ bar × 100 J"], "W = −600 J")
N.example("Problem 4.2 – constant P<sub>ext</sub> to compress 25 → 13 dm³ if W = 4862.4 J", ["W = 48.62 dm³ bar = −P<sub>ext</sub>(13 − 25)", "P<sub>ext</sub> = 48.62/12"], "P<sub>ext</sub> = 4.052 bar")
N.example("Problem 4.3 – 200 mL C₂H₄ + 150 mL HCl → C₂H₅Cl at 1 bar", ["The gases react 1 : 1, so 150 mL of C₂H₄ reacts with 150 mL of HCl to give 150 mL of C₂H₅Cl (the 50 mL of C₂H₄ left over takes no part)", "V₁ = 150 + 150 = 300 mL = 0.30 dm³ (reacting gases), V₂ = 0.15 dm³", "W = −1 bar × (0.15 − 0.30) dm³ = +0.15 dm³ bar"], "W = +15.0 J (work done on the system)")
N.h2("2.1 Maximum work – reversible isothermal expansion")
N.para("The work is maximum when the opposing pressure is only infinitesimally smaller than the gas pressure (P<sub>ext</sub> = P − dP): the process is then reversible. Reversible work is the <b>maximum work obtainable</b> from an expansion.")
N.derivation("Wmax for n mol of an ideal gas, isothermal and reversible", ["For each step dW = −P<sub>ext</sub>dV = −(P − dP)dV = −P dV (the product dP dV is negligible).", ('eq', "$W_{max} = -\\int_{V_1}^{V_2} P\\,dV$"),
             "Substitute P = nRT/V and take T constant:", ('eq', "$W_{max} = -nRT\\int_{V_1}^{V_2}\\dfrac{dV}{V} = -nRT\\ln\\dfrac{V_2}{V_1} = -2.303\\,nRT\\log_{10}\\dfrac{V_2}{V_1}$"),
             "At constant T, P₁V₁ = P₂V₂ ⇒ V₂/V₁ = P₁/P₂, hence", ('eq', "$W_{max} = -2.303\\,nRT\\log_{10}\\dfrac{P_1}{P_2}$")])
N.example("Problem 4.4 – 2 mol expand 20 → 30 L at 300 K, reversibly", ["W = −2.303 × 2 × 8.314 × 300 × log 1.5 = −2.303 × 2 × 8.314 × 300 × 0.1761"], "W = −2023 J")
N.example("Problem 4.5 – 22 g CO₂, 298 K, P₁ = 100 kPa, W = 1.2 kJ (compression)", ["n = 0.5 mol: log(P₁/P₂) = −1200/(2.303 × 0.5 × 8.314 × 298) = −0.4206", "P₁/P₂ = 0.3797"], "P₂ = 263.4 kPa")
N.example("Problem 4.6 – 0.3 mol at 300 K, V = 13.7 dm³ expands by 2.3 dm³", ["(a) against 0.3 bar: W = −0.3 × 2.3 = −0.69 dm³ bar = −69 J", "(b) reversible: W = −2.303 × 0.3 × 8.314 × 300 × log(16/13.7) = −116.1 J", "(c) into vacuum: W = 0"], "(a) −69 J, (b) −116.1 J, (c) 0  – reversible work is the largest")
N.h1("3. Internal Energy and the First Law")
N.para("<b>Internal energy U</b> is the energy stored in a substance (kinetic + potential energy of its particles); it is a <b>state function</b> and an <b>extensive</b> property. Heat added to the system or work done on it <i>increases</i> U; heat released or work done by the system <i>decreases</i> it.")
N.box("def", "First law of thermodynamics", ["The energy of the universe is constant; the total internal energy of an isolated system is constant; energy can be converted from one form to another but is neither created nor destroyed.   <b>ΔU = Q + W</b>   (dU = dQ + dW)."])
N.table([["Process", "Result of ΔU = Q + W"], ["Isothermal (ideal gas)", "ΔU = 0 ⇒ Q = −W (heat absorbed does work on surroundings)"], ["Adiabatic", "Q = 0 ⇒ ΔU = W"], ["Isochoric", "ΔV = 0 ⇒ W = 0 ⇒ ΔU = Q<sub>v</sub>"], ["Isobaric", "Q<sub>p</sub> = ΔU + P<sub>ext</sub>ΔV"]], widths=[5, 12]); N.shade_header()
N.para("<i>Try this:</i> 25 kJ of work done on a system which releases 10 kJ of heat → ΔU = +25 − 10 = +15 kJ. A system that releases 10 kJ of heat and does 15 kJ of work has ΔU = −25 kJ.")
N.h1("4. Enthalpy")
N.box("def", "Enthalpy", ["H = U + PV. It is a state function and extensive. At constant pressure the heat exchanged equals the enthalpy change: <b>ΔH = Q<sub>p</sub></b>.  Derivation: ΔH = ΔU + Δ(PV) = ΔU + PΔV, and Q<sub>p</sub> = ΔU + P<sub>ext</sub>ΔV with P = P<sub>ext</sub>."])
N.derivation("Relation between ΔH and ΔU for reactions", ["ΔH = ΔU + PΔV = ΔU + P(V₂ − V₁). For solids and liquids ΔV is very small, so ΔH ≈ ΔU.",
             "For ideal gases PV₁ = n₁RT and PV₂ = n₂RT (n₁, n₂ = moles of gaseous reactants and products):", ('eq', "$\\Delta H = \\Delta U + \\Delta n_g\\,RT,\\qquad \\Delta n_g = n_2 - n_1$"),
             "Work in a chemical reaction at constant T and P: W = −Δn<sub>g</sub>RT. If Δn<sub>g</sub> > 0, W < 0 (work done by the system); Δn<sub>g</sub> < 0, W > 0 (on the system); Δn<sub>g</sub> = 0 ⇒ ΔH = ΔU, no PV work."])
N.example("Problem 4.7 – 2C(s) + 3H₂(g) → C₂H₆(g), ΔH = −84.4 kJ at 25 °C", ["Δn<sub>g</sub> = 1 − 3 = −2;  ΔU = ΔH − Δn<sub>g</sub>RT = −84.4 + 8.314 × 10⁻³ × 298 × 2"], "ΔU = −79.44 kJ")
N.example("Problem 4.8 – system releases 2 kJ heat, 6 kJ work done on it", ["ΔU = Q + W = −2 + 6 = +4 kJ;  Q<sub>p</sub> = ΔH = −2 kJ"], "ΔU = +4 kJ, ΔH = −2 kJ")
N.example("Problem 4.9 – work in oxidation of 4 mol SO₂ at 25 °C: 4SO₂ + 2O₂ → 4SO₃", ["Δn<sub>g</sub> = 4 − 6 = −2;  W = −Δn<sub>g</sub>RT = 2 × 8.314 × 298"], "W = +4955 J = 4.955 kJ done on the system (the book prints ‘4.955 J’ – a unit misprint)")
N.h2("4.1 Enthalpies of physical change")
N.table([["Name", "Definition", "Example"], ["Fusion Δ<sub>fus</sub>H", "1 mol solid → liquid at constant T, P", "H₂O(s) → H₂O(l), +6.01 kJ mol⁻¹ at 0 °C"], ["Vaporisation Δ<sub>vap</sub>H", "1 mol liquid → vapour", "+40.7 kJ mol⁻¹ at 100 °C (+44 at 25 °C)"], ["Sublimation Δ<sub>sub</sub>H", "1 mol solid → vapour directly", "+51.08 kJ mol⁻¹ at 0 °C"],
         ["Ionisation Δ<sub>ion</sub>H", "removal of an electron from 1 mol gaseous atoms", "Na(g) → Na⁺(g) + e⁻, 494 kJ mol⁻¹"], ["Electron gain Δ<sub>eg</sub>H", "1 mol gaseous atoms accept an electron", "Cl(g) + e⁻ → Cl⁻(g), −349 kJ mol⁻¹"], ["Atomisation Δ<sub>atom</sub>H", "1 mol gaseous substance → gaseous atoms", "Cl₂ → 2Cl, 242 kJ; CH₄ → C + 4H, 1660 kJ"],
         ["Solution Δ<sub>soln</sub>H", "1 mol dissolved in a specified amount of solvent", "NaCl(s) + aq → NaCl(aq), +4 kJ mol⁻¹"]], widths=[3.8, 6.5, 6.7]); N.shade_header()
N.figure(fig["enthalpy"], 15.5, "Exothermic and endothermic reactions; ΔsubH = ΔfusH + ΔvapH for water (textbook fig. 4.9).")
N.para("Because H is a state function, Δ<sub>sub</sub>H = Δ<sub>fus</sub>H + Δ<sub>vap</sub>H (6.01 + 45.07 = 51.08 kJ mol⁻¹ at 0 °C). <b>Enthalpy of solution</b> of an ionic solid = lattice enthalpy (always positive) + hydration enthalpy (always negative): Δ<sub>soln</sub>H = Δ<sub>L</sub>H + Δ<sub>hyd</sub>H; for NaCl +790 − 786 = +4 kJ mol⁻¹ (for KCl 699 − 681.8 = +17.2 kJ mol⁻¹).")
N.h1("5. Thermochemistry")
N.para("<b>Enthalpy of reaction</b> Δ<sub>r</sub>H = ΣH(products) − ΣH(reactants). Σ H<sub>products</sub> > ΣH<sub>reactants</sub> ⇒ Δ<sub>r</sub>H > 0, <b>endothermic</b> (N₂ + 2O₂ → 2NO₂, +66.4 kJ); otherwise <b>exothermic</b> (2KClO₃ → 2KCl + 3O₂, −78 kJ).")
N.box("def", "Standard state", ["The standard state of a substance is its most stable form at 1 bar pressure and 298 K (solutions: 1 M). Examples: H₂(g), Hg(l), Na(s), C(graphite), C₂H₅OH(l), CaCO₃(s), CO₂(g). Δ<sub>r</sub>H° is the enthalpy change when reactants and products are in their standard states."])
N.h2("5.1 Thermochemical equation – guidelines")
N.numbered(["Write the balanced equation; give Δ<sub>r</sub>H° on the right with sign.", "Specify physical states: s, l, g, aq – the value refers to the states shown.", "For the reverse reaction Δ<sub>r</sub>H° has the same magnitude and opposite sign.", "If all coefficients are multiplied or divided by a factor, Δ<sub>r</sub>H° is multiplied or divided by the same factor."])
N.para("Example: CH₄(g) + 2O₂(g) → CO₂(g) + 2H₂O(l), Δ<sub>r</sub>H° = −890 kJ. <i>Try this:</i> for C₂H₂ + 5/2 O₂ → 2CO₂ + H₂O(l), −1300 kJ: doubling coefficients gives 2C₂H₂ + 5O₂ → 4CO₂ + 2H₂O, −2600 kJ; reversing gives 2CO₂ + H₂O → C₂H₂ + 5/2 O₂, +1300 kJ.")
N.h2("5.2 Enthalpy of formation and of combustion")
N.box("def", "Standard enthalpy of formation, ΔfH°", ["The enthalpy change when one mole of a pure compound in its standard state is formed from its elements in their standard states. Δ<sub>f</sub>H° of an element in its standard state is <b>zero</b>. Example: C(graphite) + 2H₂(g) → CH₄(g), Δ<sub>f</sub>H° = −74.8 kJ mol⁻¹ (a hypothetical reaction; the value is obtained indirectly)."])
N.eqn("$\\Delta_r H^\\circ = \\sum \\Delta_f H^\\circ(\\mathrm{products}) - \\sum \\Delta_f H^\\circ(\\mathrm{reactants})$", 12)
N.box("def", "Standard enthalpy of combustion, ΔcH°", ["The enthalpy change when one mole of a substance in its standard state is completely oxidised, e.g. C₂H₂ + 5/2 O₂ → 2CO₂ + H₂O(l), −1300 kJ. The reaction H₂(g) + ½O₂(g) → H₂O(l), −286 kJ is both the enthalpy of formation of water and the enthalpy of combustion of hydrogen."])
N.example("Problem 4.10 – 2C₂H₆ + 7O₂ → 4CO₂ + 6H₂O(l)", ["Δ<sub>f</sub>H°: CO₂ −393.5, H₂O(l) −285.8, C₂H₆ −84.9 kJ mol⁻¹", "Δ<sub>r</sub>H° = [4(−393.5) + 6(−285.8)] − [2(−84.9) + 0] = −1574 − 1714.8 + 169.8"], "Δ<sub>r</sub>H° = −3119 kJ")
N.example("Problem 4.11 – Δ<sub>c</sub>H° of CH₄", ["CH₄ + 2O₂ → CO₂ + 2H₂O(l):  [−393.5 + 2(−285.8)] − [−74.8 + 0]"], "Δ<sub>c</sub>H°(CH₄) = −890.3 kJ mol⁻¹")
N.h2("5.3 Bond enthalpy")
N.para("<b>Bond enthalpy</b> is the enthalpy change needed to break a particular covalent bond in one mole of gaseous molecules, giving gaseous atoms/radicals. For a diatomic molecule it equals the enthalpy of atomisation (H₂ 436.4; HCl 431.9; Cl₂ 242.7 kJ mol⁻¹). In a polyatomic molecule successive bonds differ, so the <b>average bond enthalpy</b> is used: H₂O → OH + H (499) and OH → O + H (428) total 927 kJ, so ΔH(O–H) = 927/2 = 463.5 kJ mol⁻¹. For CH₄ the four steps (427, 439, 452, 347 kJ) total 1665 kJ, so ΔH(C–H) = 416 kJ mol⁻¹.")
N.figure(fig["bondenth"], 15, "Stepwise bond breaking in water and the bond-enthalpy relation for ΔrH°.")
N.eqn("$\\Delta_r H^\\circ = \\sum \\Delta H^\\circ(\\mathrm{bonds\\ broken}) - \\sum \\Delta H^\\circ(\\mathrm{bonds\\ formed})$", 12)
N.para("This is exact for diatomic species and only approximate (average values) for polyatomic molecules.")
N.example("Example 4.12 – N₂H₄ + H₂ → 2NH₃ (N–H 389, H–H 435, N–N 159 kJ mol⁻¹)", ["Bonds broken: 4(N–H) + N–N + H–H; formed: 6(N–H)", "ΔH° = 159 + 435 − 2 × 389"], "Δ<sub>r</sub>H° = −184 kJ")
N.example("Example 4.13 – CH₄ + Cl₂ → CH₃Cl + HCl, ΔH = −104 kJ", ["C–H 414, Cl–Cl 243, H–Cl 431:  −104 = (414 + 243) − [ΔH(C–Cl) + 431] ⇒ ΔH(C–Cl) = 226 + 104"], "ΔH°(C–Cl) = 330 kJ mol⁻¹")
N.h2("5.4 Hess's law of constant heat summation")
N.box("def", "Hess's law", ["The overall enthalpy change for a reaction is the sum of the enthalpy changes of the individual steps; it is independent of the path (a direct consequence of H being a state function). Equations are added, subtracted or multiplied like algebraic quantities, with ΔH treated the same way."])
N.para("Illustration: (i) N₂ + 2H₂ → N₂H₄, +95.4 kJ and (ii) N₂H₄ + H₂ → 2NH₃, −187.6 kJ add to N₂ + 3H₂ → 2NH₃, −92.2 kJ. <b>Applications:</b> find enthalpies that cannot be measured directly (formation of CH₄, CO from C), lattice enthalpies and combustion data.")
N.example("Example 4.14 – 2Fe + 3/2 O₂ → Fe₂O₃", ["(i) 2Al + Fe₂O₃ → 2Fe + Al₂O₃, −847.6;  (ii) 2Al + 3/2 O₂ → Al₂O₃, −1670", "Reverse (i) (+847.6) and add (ii):  847.6 − 1670"], "Δ<sub>r</sub>H° = −822.4 kJ")
N.example("Example 4.15 – SiO₂ + 3C → SiC + 2CO", ["Reverse Si + O₂ → SiO₂ (−911 → +911); add 2C + O₂ → 2CO (−221) and Si + C → SiC (−65.3)", "911 − 221 − 65.3 = 624.7 (the book rounds this to +624 kJ)"], "Δ<sub>r</sub>H° ≈ +625 kJ (endothermic)")
N.h1("6. Spontaneity, Entropy and the Second Law")
N.para("A <b>spontaneous process</b> occurs on its own without external help, proceeds in one direction, may be fast or slow (spontaneity says nothing about rate) and continues until equilibrium. Examples: NaOH + HCl → NaCl + H₂O (ΔH = −57 kJ), water flowing downhill, ice melting above 0 °C, hot coffee cooling.")
N.para("Energy lowering (exothermicity) is <b>not</b> enough: ice melting and NaCl dissolving (ΔH = +3.9 kJ mol⁻¹) are endothermic but spontaneous. A second factor – <b>disorder (entropy)</b> – is needed.")
N.box("def", "Entropy", ["Entropy S is a measure of molecular disorder or randomness (greater disorder → greater S). ΔS = Q<sub>rev</sub>/T, unit J K⁻¹; it is a state function. A given amount of heat produces more disorder at low T than at high T, so ΔS is inversely proportional to T."])
N.bullets(["Entropy increases: solid → liquid → gas; dissolution of I₂ in water; H₂ → 2H; CaCO₃ → CaO + CO₂; 2H₂O₂ → 2H₂O + O₂ (ΔS = +126 J K⁻¹).", "Entropy decreases: gas → liquid/solid, 2H(g) → H₂(g), crystallisation, 2H₂ + O₂ → 2H₂O(l) (ΔS = −327 J K⁻¹)."])
N.box("def", "Second law of thermodynamics", ["In a spontaneous process the total entropy of the system and its surroundings increases:  ΔS<sub>total</sub> = ΔS<sub>sys</sub> + ΔS<sub>surr</sub> > 0.  ΔS<sub>total</sub> < 0: non-spontaneous; ΔS<sub>total</sub> = 0: equilibrium (maximum entropy)."])
N.para("<b>Illustration:</b> 2H₂ + O₂ → 2H₂O(l) has ΔS<sub>sys</sub> = −327 J K⁻¹ but ΔH = −572 kJ. The surroundings receive this heat at 298 K: ΔS<sub>surr</sub> = 572 × 10³/298 = +1919 J K⁻¹, so ΔS<sub>total</sub> = −327 + 1919 = +1592 J K⁻¹ > 0 – spontaneous. (The book's text says ‘527 kJ’ once; it is 572 kJ.)")
N.h2("6.1 Gibbs energy")
N.para("To avoid computing ΔS<sub>surr</sub> J. W. Gibbs defined a property of the system alone: <b>G = H − TS</b> (state function). At constant T and P:")
N.derivation("ΔG and ΔStotal", ["ΔS<sub>total</sub> = ΔS<sub>sys</sub> + ΔS<sub>surr</sub>.  The surroundings gain the heat −ΔH at constant P, so ΔS<sub>surr</sub> = −ΔH/T.", ('eq', "$\\Delta S_{total} = \\Delta S - \\dfrac{\\Delta H}{T}\\;\\Rightarrow\\; T\\Delta S_{total} = T\\Delta S - \\Delta H$"),
             "Since ΔG = ΔH − TΔS (from G = H − TS at constant T):", ('eq', "$\\Delta G = \\Delta H - T\\Delta S = -T\\,\\Delta S_{total}$"),
             "ΔS<sub>total</sub> > 0 ⇔ ΔG < 0 (spontaneous); ΔG > 0 non-spontaneous; ΔG = 0 equilibrium. At constant T and P the Gibbs energy of the system decreases in a spontaneous process."])
N.table([["ΔH", "ΔS", "ΔG = ΔH − TΔS", "Spontaneity"], ["−", "+", "always negative", "spontaneous at all temperatures"], ["+", "−", "always positive", "non-spontaneous at all temperatures (no cross-over)"], ["−", "−", "negative only if |ΔH| > |TΔS|", "spontaneous at low T"], ["+", "+", "negative only if TΔS > ΔH", "spontaneous at high T"]], widths=[1.8, 1.8, 6, 7.4]); N.shade_header()
N.figure(fig["gibbs"], 15, "ΔG versus T for the four sign combinations, and the entropy relations.")
N.para("<b>Temperature of equilibrium (cross-over):</b> at ΔG = 0, T = ΔH/ΔS (ΔH, ΔS assumed independent of T).")
N.derivation("Gibbs energy and the equilibrium constant", ["For aA + bB ⇌ cC + dD: ΔG = ΔG° + RT ln Q, where Q is the reaction quotient (Q<sub>c</sub> from concentrations or Q<sub>p</sub> from partial pressures).",
             "At equilibrium ΔG = 0 and Q = K:  0 = ΔG° + RT ln K, hence", ('eq', "$\\Delta G^\\circ = -RT\\ln K = -2.303\\,RT\\log_{10}K$"), "Large K (K > 1) ⇒ ΔG° negative – products favoured; K < 1 ⇒ ΔG° positive."])
N.example("Problem 4.16 – spontaneous? exo/endo?", ["(a) ΔH = −110 kJ, ΔS = +40 J K⁻¹, 400 K: ΔG = −110 − 400 × 0.040 = −126 kJ (spontaneous, exothermic)", "(b) ΔH = +50 kJ, ΔS = −130 J K⁻¹, 250 K: ΔG = 50 + 250 × 0.130 = +82.5 kJ (non-spontaneous, endothermic)"], "(a) spontaneous, exothermic;  (b) non-spontaneous, endothermic")
N.example("Problem 4.17 – ΔH° = −224 kJ, ΔS° = −153 J K⁻¹", ["T = ΔH°/ΔS° = −224/−0.153"], "T = 1464 K; spontaneous below 1464 K (both negative)")
N.example("Problem 4.18 – CH₄ + H₂ → C₂H₆ as printed (K<sub>p</sub> = 3.356 × 10¹⁷ at 25 °C)", ["ΔG° = −2.303 × 8.314 × 298 × log(3.356 × 10¹⁷) = −2.303 × 8.314 × 298 × 17.526"], "ΔG° = −1.0 × 10⁵ J = −100 kJ mol⁻¹")
N.example("Problem 4.19 – HgS + O₂ → Hg(l) + SO₂, ΔH° = −238.6 kJ, ΔS° = +36.7 J K⁻¹", ["ΔS<sub>surr</sub> = 238.6 × 10³/298 = +800.7 J K⁻¹;  ΔS<sub>total</sub> = 36.7 + 800.7"], "ΔS<sub>total</sub> = +837.4 J K⁻¹ > 0, spontaneous")
N.example("Problem 4.20 – CO + 2H₂ → CH₃OH, ΔG° = −24.8 kJ; P(CO) = 4, P(H₂) = 2, P(CH₃OH) = 2 bar", ["Q<sub>p</sub> = 2/(4 × 2²) = 0.125", "ΔG = ΔG° + 2.303RT log Q = −24.8 + 5.706 × (−0.903) = −24.8 − 5.153"], "ΔG = −29.95 kJ mol⁻¹")

N.h1("Exercise – Answers")
N.table([["Q", "Answer"], ["1", "i-a (ΔH < 0, ΔS > 0);  ii-a (adiabatic: ΔU = W = −2.5 bar × 2 L = −5 bar L = −500 J);  iii-a (liquid → solid);  iv-b (zero);  v-c (2Cl → Cl₂, bond formation);  vi-a (6.24 g = 0.1357 mol; 5.89/0.1357 = 43.4 kJ mol⁻¹);  vii-b (ΔS<sub>surr</sub> = 238.9 × 10³/298 = +801.7 J K⁻¹);  viii-b (Q and W are path functions);  ix-c (T = 40630/108.8 = 373.4 K);  x-b (½(434) + ½(242) − 431 = −93 kJ mol⁻¹)"],
         ["2 i", "in vacuum P<sub>ext</sub> = 0, so W = −P<sub>ext</sub>ΔV = 0 (free expansion)"], ["2 ii–iv", "first law: ΔU = Q + W; Δ<sub>fus</sub>H = heat to melt 1 mol solid at constant T, P; standard state = most stable form at 1 bar and 298 K"], ["2 v", "ΔS negative – two moles of atoms combine into one mole of molecules, so disorder decreases"],
         ["2 vi–viii", "ΔS<sub>total</sub> > 0 for spontaneous change; ΔS<sub>surr</sub> = −ΔH/T; ΔH > 0 and ΔS < 0 ⇒ ΔG always positive, non-spontaneous at every temperature"], ["3 ix", "12 g CO = 0.4286 mol; heat = 0.4286/4 × 1200 = 128.6 kJ (4 mol CO releases 1200 kJ)"],
         ["3 ix (calc.)", "Fe₂O₃ + 3CO → 2Fe + 3CO₂:  3(−393) − [−824 + 3(−110)] = −1179 + 1154 = −25 kJ"], ["4 iv", "ΔS<sub>total</sub> = −327 + 1919 = +1592 J K⁻¹ > 0 (surroundings gain 572 kJ)"], ["4 vi", "W = +36.0 J = 0.36 dm³ bar = −1.2 × ΔV ⇒ ΔV = −0.3 dm³; final volume = 500 − 300 = 200 cm³"],
         ["4 vii", "24 g O₂ = 0.75 mol: W<sub>max</sub> = −2.303 × 0.75 × 8.314 × 298 × log(1.6/1) = −873 J (book −873.4 J)"], ["4 viii", "NH₄NO₃ → N₂O + 2H₂O(g): Δn<sub>g</sub> = +3 per mole; the printed answer −18.6 kJ is for 2 mol (160 g); 132 g (1.65 mol) would give −15.35 kJ. Work is done by the system"],
         ["4 x", "ΔG = 219 + 298 × 0.021 = +225 kJ > 0 – non-spontaneous"], ["4 xi", "ΔG = 196 + 298 × 0.126 = +233.5 kJ > 0, non-spontaneous; ΔH > 0 and ΔS < 0 so there is no cross-over temperature"], ["4 xii", "Δn<sub>g</sub> = −1: ΔU = −72.3 + 2.48 = −69.8 kJ; W = +2.48 kJ (on the system)"],
         ["4 xiii", "W = −43 × (4 − 8) = +172 dm³ bar = +17.2 kJ; energy flows into the system"], ["4 xiv", "(a) 4HCl + O₂ → 2Cl₂ + 2H₂O: Δn<sub>g</sub> = −1 per 4 mol HCl; W = +RT/4 per mole HCl = +983 J (the book prints kJ – misprint); (b) 2NO → N₂ + O₂: Δn<sub>g</sub> = 0, W = 0"],
         ["4 xv", "6.0 g O₂ = 0.1875 mol ⇒ Δ<sub>r</sub>H° = 38.55/0.1875 = +205.6 kJ"], ["4 xvi", "target C + 2H₂ + ½O₂ → CH₃OH: −393 + 2(−286) − (−726) = −239 kJ mol⁻¹"], ["4 xvii", "H₂B₄O₇ + H₂O → 4HBO₂: 17.3 (iii; the book misprints B₂O₃ as P₂O₃) + 2 × (−14.4) + 4 × (−0.02) = −11.58 kJ"],
         ["4 xviii", "180 g = 10 mol: melt 60.1 kJ + heat 180 × 4.18 × 100 = 75.2 kJ + vaporise 407 kJ = 542.3 kJ"], ["4 xix", "W = −1 bar × (−0.1 dm³) = +0.10 dm³ bar = +10 J (the printed 10.13 J uses 1 atm); ΔU = −620 + 10 ≈ −610 J"], ["4 xx", "2 mol NH₄NO₃: W = −3 × 2 × 8.314 × 373 = −18.6 kJ (by the system)"]], widths=[2.4, 14.6])
N.shade_header()
N.h1("Quick Revision")
N.table([["Item", "Relation"], ["PV work", "W = −P<sub>ext</sub>ΔV;  W<sub>max</sub> = −2.303 nRT log(V₂/V₁) = −2.303 nRT log(P₁/P₂)"], ["First law", "ΔU = Q + W"], ["Enthalpy", "H = U + PV;  ΔH = Q<sub>p</sub>;  ΔH = ΔU + Δn<sub>g</sub>RT"], ["Reaction enthalpy", "Δ<sub>r</sub>H° = ΣΔ<sub>f</sub>H°(prod) − ΣΔ<sub>f</sub>H°(react) = Σ(bonds broken) − Σ(bonds formed)"],
         ["Entropy", "ΔS = Q<sub>rev</sub>/T;  ΔS<sub>surr</sub> = −ΔH/T"], ["Gibbs", "ΔG = ΔH − TΔS = −TΔS<sub>total</sub>;  T<sub>eq</sub> = ΔH/ΔS"], ["ΔG and K", "ΔG° = −2.303 RT log K;  ΔG = ΔG° + RT ln Q"]], widths=[4, 13]); N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Which is an intensive property?", ["mass", "volume", "density", "internal energy"], "c"), ("In an adiabatic process", ["ΔT = 0", "Q = 0", "W = 0", "ΔP = 0"], "b"), ("For a reaction with Δn<sub>g</sub> = 0", ["ΔH = ΔU", "ΔH = 0", "W = RT", "ΔU = 0"], "a"), ("Work done in free expansion", ["maximum", "zero", "positive", "negative"], "b"),
        ("Standard enthalpy of formation of O₂(g) is", ["+1", "−1", "0", "indefinite"], "c"), ("ΔG = 0 indicates", ["spontaneous process", "non-spontaneous process", "equilibrium", "exothermic reaction"], "c"), ("Reaction with ΔH > 0 and ΔS > 0 is spontaneous", ["at low T", "at high T", "never", "always"], "b"), ("ΔG° = −RT ln K; if K > 1", ["ΔG° > 0", "ΔG° < 0", "ΔG° = 0", "ΔG° = 1"], "b"),
        ("Hess's law is a consequence of", ["H being a state function", "Q being a path function", "second law", "ideal gas law"], "a"), ("Which has the highest entropy at 298 K?", ["H₂O(s)", "H₂O(l)", "H₂O(g)", "all equal"], "c")])
N.answer_key()
N.coverage(["Open system", "Closed system", "Isolated system", "Extensive", "Intensive", "State functions", "Path functions", "Isothermal", "Isobaric", "Isochoric", "Adiabatic", "Reversible", "Free expansion", "Internal energy", "First law", "Enthalpy", "Hess's law", "bond enthalpy", "Entropy", "Second law", "Gibbs",
            "Problem 4.1", "Problem 4.2", "Problem 4.3", "Problem 4.4", "Problem 4.5", "Problem 4.6", "Problem 4.7", "Problem 4.8", "Problem 4.9", "Problem 4.10", "Problem 4.11", "Example 4.12", "Example 4.13", "Example 4.14", "Example 4.15", "Problem 4.16", "Problem 4.17", "Problem 4.18", "Problem 4.19", "Problem 4.20"])
out = os.path.join(ROOT, "NOTES", "C12_Ch04_Chemical_Thermodynamics", "C12_Ch04_Chemical_Thermodynamics_Notes.docx")
print(N.save(out, "Chemical Thermodynamics – Notes"))
