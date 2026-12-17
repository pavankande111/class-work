"""Gurukul NOTES – Chemistry XI, Ch 12 Chemical Equilibrium."""
import os, sys, tempfile, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
from nf import eq
import nc11_12_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
# Problem 12.5: [HI] = 0.85, Kc = 54 -> [H2] = [I2]
h2 = 0.85 / math.sqrt(54); assert abs(h2 - 0.1157) < 1e-3 and round(h2, 2) == 0.12 and abs(0.85**2 / 0.12**2 - 54) < 5
# Ester example: x^2/(2-x)^2 = 4 -> x = 4/3
x = 4 / 3; assert abs(x**2 / (2 - x) ** 2 - 4) < 1e-9 and round(x, 2) == 1.33 and round(2 - x, 2) == 0.67
# Problem 12.6: kf = Kc*kr
assert abs(54.0 * 1.16e-3 - 62.64e-3) < 1e-9
assert abs(1 / 2.4e47 - 4.1e-48) < 0.1e-48
# Delta n
assert 2 - (1 + 3) == -2 and 2 + 1 - 2 == 1 and 2 - 1 - 1 == 0
# Kp = Kc (RT)^dn with R in L bar: e.g. N2O4 <-> 2NO2 at 298K, Kc = 4.6e-3 -> Kp = Kc RT
Kp = 4.6e-3 * 0.08314 * 298 * 1; assert abs(Kp - 0.114) < 1e-3
e = eq
E = dict(haber=e(["N2", "3H2"], ["2NH3"]), hi=e(["H2", "I2"], ["2HI"]), n2o4=e(["N2O4"], ["2NO2"]), caco3=e(["CaCO3"], ["CaO", "CO2"], "Δ"),
         kclo3=e(["2KClO3"], ["2KCl", "3O2"], "Δ"), co=e(["CO", "2H2"], ["CH3OH"]), pcl5=e(["PCl5"], ["PCl3", "Cl2"]), ester=e(["CH3COOH", "C2H5OH"], ["CH3COOC2H5", "H2O"]),
         so2=e(["2SO2", "O2"], ["2SO3"]), baso4=e(["BaSO4"], ["Ba^2+", "SO4^2-"]), agcl=e(["AgCl"], ["Ag^+", "Cl^-"]), nahco3=e(["2NaHCO3"], ["Na2CO3", "CO2", "H2O"]), gas=e(["C", "H2O"], ["CO", "H2"]),
         h2o=e(["H2O"], ["H^+", "OH^-"]), nocl=e(["Cl2", "2NO"], ["2NOCl"]))

N = Notes("CHEMISTRY", "Ch12", class_label="11")
N.title("Chapter 12 : Chemical Equilibrium", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Reversible vs irreversible reactions; closed, open and isolated systems", "Equilibrium in physical processes (liquid–vapour, solid–liquid, solid–vapour, solute–solution) and chemical processes",
      "Law of mass action, K<sub>c</sub>, K<sub>p</sub>, K<sub>p</sub> = K<sub>c</sub>(RT)<sup>Δn</sup>, heterogeneous equilibria, units of K", "Reaction quotient Q<sub>c</sub>; applications of K; link with kinetics (K = k<sub>f</sub>/k<sub>r</sub>)",
      "Le Chatelier’s principle – effect of concentration, pressure, temperature, catalyst; Haber process"])

N.h1("1. Reversible and Irreversible Reactions")
N.para("Pink [Co(H₂O)₆]²⁺ turns blue [CoCl₄]²⁻ on heating with HCl and returns to pink on cooling – the reaction reverses its direction when the temperature changes. This is a <b>reversible reaction</b>.")
N.bullets(["<b>Irreversible reaction</b> – proceeds in one direction only until a reactant is exhausted; shown by a single arrow (→): C + O₂ → CO₂; " + E["kclo3"],
           "<b>Reversible reaction</b> – proceeds in both directions; shown by double arrows (⇌): " + E["hi"] + ";  CH₃COOH + H₂O ⇌ CH₃COO⁻ + H₃O⁺. The left-to-right reaction is the <b>forward</b> reaction and the right-to-left the <b>reverse/backward</b> reaction."])
N.table([["System", "Matter exchange", "Energy (heat) exchange"], ["Open", "yes", "yes"], ["Closed", "no", "yes"], ["Isolated", "no", "no"]], widths=[4, 5, 6])
N.shade_header()
N.para("<b>Example – CaCO₃:</b> in an <i>open</i> vessel " + E["caco3"] + " is irreversible, because CO₂ escapes. In a <i>closed</i> vessel at high temperature CO₂ cannot escape, CaO and CO₂ recombine, and after some time the amounts of CaCO₃, CaO and CO₂ remain constant – the reaction is reversible and has reached equilibrium. (CaO = quicklime; heated strongly it glows white – the origin of the phrase ‘in the limelight’.)")

N.h1("2. Equilibrium in Physical Processes")
N.table([["Type", "Equilibrium", "What is constant at a given T"], ["Liquid ⇌ vapour (closed vessel)", "H₂O(l) ⇌ H₂O(g); rate of evaporation = rate of condensation", "equilibrium (saturated) vapour pressure; 1.013 bar (1 atm) at 100 °C"],
         ["Solid ⇌ liquid", "ice ⇌ water in an insulated flask at 273 K (isolated system)", "temperature (melting point), amounts of ice and water"], ["Solid ⇌ vapour", "I₂(s) ⇌ I₂(g) (sublimation/condensation); camphor, NH₄Cl", "intensity of violet colour (vapour pressure) in a closed vessel"],
         ["Solute ⇌ solution", "sugar(s) ⇌ sugar(aq) in a saturated solution; rate of dissolution = rate of crystallisation", "concentration of the saturated solution (depends on T)"]], widths=[3.8, 6.8, 6.4])
N.shade_header()
N.para("The <b>normal boiling point</b> of a pure liquid is the temperature at which its saturated vapour pressure equals 1 atm pressure: water 100 °C, ethanol 78 °C. A <b>saturated solution</b> cannot dissolve more solute at that temperature.")

N.h1("3. Equilibrium in Chemical Processes")
N.para("In a closed system most reactions do not go to 100% completion; the concentrations eventually stop changing. <b>Chemical equilibrium</b> is the state of a reversible reaction in a closed system at which the <b>rates of forward and reverse reactions are equal</b>, so that the concentrations (or pressure, density, colour) of all species remain constant.")
N.bullets(["It is <b>dynamic</b> – both reactions continue at equal rates; there is no net change.", "It can be approached from <b>either side</b>: starting with N₂O₄ (colourless) or NO₂ (brown) gives the same mixture; starting with HI or with H₂ + I₂ gives the same equilibrium mixture of HI, H₂ and I₂.",
           "Examples: " + E["n2o4"] + " (colourless → brown); 2HI ⇌ H₂ + I₂ (violet colour intensity rises then becomes steady)."])
N.figure(fig["approach"], 16, "Concentrations and rates approaching equilibrium (textbook figs. 12.3–12.4).")
N.box("remember", "Rates before equilibrium", ["In the beginning the forward rate is high and the reverse rate is almost zero; as products accumulate the forward rate falls and the reverse rate rises until the two rates become equal."])

N.h1("4. Law of Mass Action and Equilibrium Constant")
N.h2("4.1 Rate of reaction and rate equation")
N.para("Rate = −d[Reactant]/dt = +d[Product]/dt. The <b>law of mass action</b>: <b>the rate of a chemical reaction at each instant is proportional to the product of the concentrations of the reactants, each raised to a power equal to the number of molecules of it in the balanced equation.</b> For A + B → C: Rate ∝ [A][B], <b>Rate = k[A][B]</b> (rate equation; k = rate constant).")
N.example("Problem 12.1 – Rate equations", ["C + O₂ → CO₂: reactants C and O₂ ⇒ Rate = k[C][O₂]", "2KClO₃ → 2KCl + 3O₂: two molecules of KClO₃ ⇒ Rate = k[KClO₃]²"], "Rate = k[C][O₂];  Rate = k[KClO₃]²")
N.h2("4.2 Equilibrium constant K<sub>c</sub>")
N.derivation("Derivation of K<sub>c</sub> for aA + bB ⇌ cC + dD", ["For the simple reaction A + B ⇌ C + D:", ('eq', r"$\mathrm{Rate_{forward}} = k_f[A][B]\qquad \mathrm{Rate_{reverse}} = k_r[C][D]$"),
             "At equilibrium the two rates are equal, k<sub>f</sub>[A][B] = k<sub>r</sub>[C][D], so", ('eq', r"$K_c = \dfrac{k_f}{k_r} = \dfrac{[C][D]}{[A][B]}$"), "For the general reaction aA + bB ⇌ cC + dD:", ('eq', r"$K_c = \dfrac{[C]^c\,[D]^d}{[A]^a\,[B]^b}$")])
N.bullets(["Concentrations are <b>equilibrium</b> concentrations in mol dm⁻³. K<sub>c</sub> changes only with temperature.", "If the equation is <b>reversed</b>, K′<sub>c</sub> = 1/K<sub>c</sub>; if the equation is <b>multiplied by n</b>, K becomes K<sup>n</sup>.",
           "Haber: " + E["haber"] + ":  K<sub>c</sub> = [NH₃]²/([N₂][H₂]³); written as 2NH₃ ⇌ N₂ + 3H₂ the constant is K′<sub>c</sub> = [N₂][H₂]³/[NH₃]² = 1/K<sub>c</sub>."])
N.h2("4.3 K<sub>p</sub> – equilibrium constant in partial pressures")
N.para("For gaseous equilibria aA(g) + bB(g) ⇌ cC(g) + dD(g): <b>K<sub>p</sub> = (p<sub>C</sub>)<sup>c</sup>(p<sub>D</sub>)<sup>d</sup> / (p<sub>A</sub>)<sup>a</sup>(p<sub>B</sub>)<sup>b</sup></b>. Pressures are taken in <b>bar</b> (standard pressure 1 bar = 10⁵ Pa).")
N.derivation("Relation between K<sub>p</sub> and K<sub>c</sub>", ["For an ideal gas P·V = nRT, so p<sub>A</sub> = (n<sub>A</sub>/V)RT = [A]RT. Substituting p = [ ]RT for every gas:", ('eq', r"$K_p = \dfrac{[C]^c (RT)^c\,[D]^d (RT)^d}{[A]^a (RT)^a\,[B]^b (RT)^b} = \dfrac{[C]^c[D]^d}{[A]^a[B]^b}\,(RT)^{(c+d)-(a+b)}$"),
             "Since K<sub>c</sub> = [C]<sup>c</sup>[D]<sup>d</sup>/[A]<sup>a</sup>[B]<sup>b</sup>:", ('eq', r"$K_p = K_c\,(RT)^{\Delta n}$"), "where Δn = (moles of gaseous products) − (moles of gaseous reactants) in the balanced equation."])
N.example("Problem 12.2 – N₂ + 3H₂ ⇌ 2NH₃", ["Δn = 2 − (1 + 3) = −2", "K<sub>p</sub> = K<sub>c</sub>(RT)⁻²"], "K<sub>p</sub> = K<sub>c</sub> (RT)<sup>−2</sup>")
N.example("Problem 12.3 – H₂ + I₂ ⇌ 2HI", ["Δn = 2 − (1 + 1) = 0 ⇒ (RT)⁰ = 1"], "K<sub>p</sub> = K<sub>c</sub>")

N.h1("5. Homogeneous and Heterogeneous Equilibria")
N.bullets(["<b>Homogeneous</b> – all species in the same phase: 2HI(g) ⇌ H₂(g) + I₂(g); " + E["ester"] + " (all in solution).",
           "<b>Heterogeneous</b> – species in more than one phase, e.g. NH₃(g) + HCl(g) ⇌ NH₄Cl(s); C₂H₅OH(l) ⇌ C₂H₅OH(g)."])
N.box("key", "Rule for heterogeneous equilibria", ["The concentration of a <b>pure solid or pure liquid is constant</b> (fixed density) and is not written in the K expression – only gases (g) and dissolved species (aq) appear.",
      "Evaporation of ethanol: K′<sub>c</sub> = [C₂H₅OH(g)];  sublimation of iodine I₂(s) ⇌ I₂(g): K′<sub>c</sub> = [I₂(g)]."])
N.example("Problem 12.4 – Decomposition of baking soda", [E["nahco3"], "Solids are omitted: K<sub>c</sub> = [CO₂(g)][H₂O(g)]", "Unit = (mol dm⁻³)² = mol² dm⁻⁶"], "K<sub>c</sub> = [CO₂][H₂O]; unit mol² dm⁻⁶")
N.h2("Units of K<sub>c</sub>")
N.para("Unit of K<sub>c</sub> = (mol dm⁻³)<sup>Δn</sup>, where Δn = (number of moles in numerator) − (number in denominator) of the K<sub>c</sub> expression. H₂ + I₂ ⇌ 2HI: Δn = 0, K<sub>c</sub> has <b>no unit</b>. N₂ + 3H₂ ⇌ 2NH₃: Δn = −2, unit (mol dm⁻³)⁻² = <b>mol⁻² dm⁶</b>.")

N.h1("6. Characteristics of the Equilibrium Constant")
N.numbered(["Independent of the initial concentrations of reactants or products.", "Depends on <b>temperature</b> – K<sub>c</sub> and K<sub>p</sub> change when T changes.", "Has a characteristic value for a particular balanced equation at a given T.", "Large K ⇒ more product at equilibrium (equilibrium lies to the right); small K ⇒ more reactant."])

N.h1("7. Applications of the Equilibrium Constant")
N.h2("7.1 Predicting the direction – reaction quotient Q<sub>c</sub>")
N.para("Q<sub>c</sub> has the same form as K<sub>c</sub> but uses the concentrations present <i>at any moment</i>: Q<sub>c</sub> = [C]<sup>c</sup>[D]<sup>d</sup>/[A]<sup>a</sup>[B]<sup>b</sup>.")
N.figure(fig["qk"], 12, "Comparing Qc with Kc gives the direction of net reaction (textbook fig. 12.4).")
N.para("Q<sub>c</sub> &lt; K<sub>c</sub> → forward; Q<sub>c</sub> = K<sub>c</sub> → at equilibrium; Q<sub>c</sub> &gt; K<sub>c</sub> → reverse. (This says nothing about the <i>time</i> needed to reach equilibrium.)".replace("&lt;", "<").replace("&gt;", ">"))
N.h2("7.2 Extent of the reaction")
N.figure(fig["extent"], 12, "Kc and the extent of reaction (textbook fig. 12.5).")
N.bullets(["K<sub>c</sub> > 10³ – reaction goes almost to completion: 2H₂ + O₂ ⇌ 2H₂O, K<sub>c</sub> = 2.4 × 10⁴⁷ at 500 K.", "K<sub>c</sub> < 10⁻³ – reaction hardly proceeds: for the reverse 2H₂O ⇌ 2H₂ + O₂, K′<sub>c</sub> = 1/(2.4×10⁴⁷) = 4.1 × 10⁻⁴⁸.",
           "Between 10⁻³ and 10³ – appreciable amounts of both. Example: H₂ + I₂ ⇌ 2HI, K<sub>c</sub> = 20 at 550 K (moderately forward); H₂ + Cl₂ ⇌ 2HCl, K<sub>c</sub> = 10¹⁸ (practically complete); H₂ ⇌ 2H, K<sub>c</sub> = 1.2 × 10⁻⁴² at 500 K, so the mixture is almost entirely H₂ molecules."])
N.h2("7.3 Calculating equilibrium concentrations")
N.example("Esterification: 2.0 mol CH₃COOH + 2.0 mol C₂H₅OH in V litre, K<sub>c</sub> = 4.0", [E["ester"], "Let x mol of ester form: K<sub>c</sub> = x²/(2.0 − x)² = 4.0 (V cancels)", "Take the square root: x/(2.0 − x) = 2 ⇒ x = 4/3 = 1.33"], "ester = water = 1.33 mol; acid = alcohol = 0.67 mol")
N.example("Problem 12.5 – H₂ + I₂ ⇌ 2HI, K<sub>c</sub> = 54 at 700 K, [HI] = 0.85 mol dm⁻³", ["Initially equal [H₂] = [I₂], so K<sub>c</sub> = [HI]²/[H₂]²", "54 = (0.85)²/[H₂]² ⇒ [H₂] = 0.85/√54"], "[H₂] = [I₂] = 0.12 mol dm⁻³")
N.h2("7.4 Link with kinetics")
N.para("<b>K<sub>c</sub> = k<sub>f</sub>/k<sub>r</sub></b>. A large K<sub>c</sub> means k<sub>f</sub> ≫ k<sub>r</sub> (reaction goes nearly to completion); K<sub>c</sub> ≈ 1 means k<sub>f</sub> ≈ k<sub>r</sub> (comparable amounts of reactants and products).")
N.example("Problem 12.6 – H₂ + I₂ ⇌ 2HI, K<sub>c</sub> = 54.0 at 700 K", ["(a) K<sub>c</sub> = k<sub>f</sub>/k<sub>r</sub> = 54 ⇒ k<sub>f</sub> is 54 times larger than k<sub>r</sub>", "(b) k<sub>r</sub> = 1.16 × 10⁻³ ⇒ k<sub>f</sub> = K<sub>c</sub> × k<sub>r</sub> = 54.0 × 1.16 × 10⁻³"], "k<sub>f</sub> = 62.64 × 10⁻³ = 6.264 × 10⁻²")

N.h1("8. Le Chatelier’s Principle")
N.box("def", "Le Chatelier’s principle", ["When a system at equilibrium is subjected to a change in any of the factors determining the equilibrium (concentration, pressure, volume, temperature), the system responds in a way that <b>minimises the effect of the change</b>."])
N.para("The goal of industrial synthesis is maximum conversion with minimum expenditure of energy, so reaction conditions are chosen using this principle.")
N.h2("8.1 Change of concentration")
N.para("For N₂ + 3H₂ ⇌ 2NH₃ + heat, adding H₂ (or N₂) makes Q<sub>c</sub> < K<sub>c</sub>; the added reactant is consumed, the forward reaction is favoured and the yield of NH₃ increases until a new equilibrium is established. Adding more product, or removing a reactant, shifts the equilibrium to the left. <b>K<sub>c</sub> remains unchanged.</b> Removing a product continuously (e.g. liquefying NH₃) keeps pulling the reaction forward.")
N.h2("8.2 Change of pressure (or volume)")
N.bullets(["Pressure matters only for gaseous equilibria with <b>Δn ≠ 0</b>. Increasing pressure favours the side with <b>fewer moles of gas</b>; decreasing pressure favours the side with more moles.",
           "N₂O₄ (colourless) ⇌ 2NO₂ (brown): <b>increase</b> in pressure → colour <b>lightens</b> (shift left, fewer molecules); <b>decrease</b> in pressure → colour <b>deepens</b> (shift right) (Table 12.1).",
           "H₂ + I₂ ⇌ 2HI: Δn = 0, so pressure has no effect on the equilibrium. In <b>all</b> cases K<sub>c</sub> is unchanged by pressure."])
N.h2("8.3 Change of temperature")
N.para("An increase in temperature favours the <b>endothermic</b> direction (which absorbs heat); a decrease favours the exothermic direction. Unlike concentration and pressure, temperature <b>changes the value of K</b>. PCl₅ ⇌ PCl₃ + Cl₂ + 92.5 kJ is written in the book with the heat on the product side (forward exothermic), so by the book’s logic heating shifts it to the left. (In reality the dissociation of PCl₅ is endothermic, so heating actually favours PCl₃ + Cl₂ – use the sign of ΔH given in a question.) For CO + 2H₂ ⇌ CH₃OH, ΔH = −90 kJ mol⁻¹: K<sub>c</sub> falls from 1.7 × 10¹⁷ (298 K) to 1.1 × 10¹¹ (500 K) and 2.1 × 10⁶ (1000 K) as T rises. The reverse reaction has an energy change equal and opposite to the forward reaction.")
N.h2("8.4 Effect of a catalyst")
N.para("A catalyst lowers the activation energy of the forward and reverse reactions by <b>exactly the same amount</b>. It speeds up attainment of equilibrium (esterification: days → hours with H⁺) but does <b>not</b> change the position of equilibrium, the composition or K<sub>c</sub>, and does not appear in the K expression.")
N.figure(fig["energy"], 8, "A catalyst lowers the barrier in both directions (schematic).")
N.figure(fig["lechat"], 15, "Adding H₂ shifts N₂ + 3H₂ ⇌ 2NH₃ to the right; yield vs P and T (schematic).")
N.table([["Factor", "Position of equilibrium", "Value of K<sub>c</sub>"], ["Concentration", "changes", "no change"], ["Pressure", "changes (if Δn ≠ 0)", "no change"], ["Temperature", "changes", "changes"], ["Catalyst", "no change", "no change"]], widths=[4.5, 6.5, 5])
N.shade_header()

N.h1("9. Industrial Application – Haber Process")
N.para(E["haber"] + " + heat. Δn = −2 and the forward reaction is <b>exothermic</b>; catalyst: finely divided <b>iron</b> (with a little molybdenum; Al₂O₃/K₂O promoters).")
N.table([["Factor", "Theory", "Optimum used"], ["Temperature", "low T favours NH₃ (exothermic) but the rate is then too slow; high T gives fast rate but NH₃ decomposes", "≈ 773 K (about 450–500 °C)"],
         ["Pressure", "high P favours NH₃ (Δn = −2); but at very high pressure the catalyst becomes inefficient and the plant is expensive", "≈ 250 atm (200 atm in the flow chart)"],
         ["Concentration", "N₂ : H₂ = 1 : 3 by volume; NH₃ is liquefied and removed so the equilibrium keeps shifting right; unreacted gases are recycled", "—"], ["Catalyst", "Fe (+Mo) speeds up the rate; does not change the yield", "—"]], widths=[3, 9.5, 4.5])
N.shade_header()
N.figure(fig["haber"], 15, "Flow of the Haber process (textbook fig. 12.6).")
N.box("exam", "If NH₃ is added to the equilibrium system", ["The system opposes the increase of NH₃: the <b>reverse</b> reaction occurs to a greater extent and the yield of NH₃ falls."])

N.h1("Exercise – Short Answers")
N.table([["Q", "Answer"], ["1A", "H₂O ⇌ H⁺ + OH⁻ is a dynamic equilibrium (a)"], ["1B", "A ⇌ 2B + heat: raising T shifts left, so A increases (b)"], ["1C", "Cl₂ + 2NO ⇌ 2NOCl: adding Cl₂ increases NOCl (a)"],
         ["1D", "A + B ⇌ 2C + D: Δn = 3 − 2 = +1, so K<sub>p</sub> = K<sub>c</sub>(RT) (the printed options are garbled in the book)"], ["1E", "C + H₂O ⇌ CO + H₂: increasing volume shifts to the side with more moles – left to right (a)"],
         ["2A–E", "Law of mass action (4.1); K<sub>c</sub> expression (4.2); K<sub>p</sub> derivation (4.3); 2D: (i) K<sub>c</sub> = [SO₃]²/([SO₂]²[O₂]), (ii) K<sub>c</sub> = [NO₂]²/[N₂O₄]; applications (section 7)"],
         ["2F", "Pressure does not change K<sub>c</sub> (only temperature does)"], ["2M", "BaSO₄(s) ⇌ Ba²⁺ + SO₄²⁻: (a) adding Ba²⁺ shifts left (more BaSO₄ precipitates); (b) removing SO₄²⁻ shifts right (more dissolves); (c) adding solid BaSO₄ has no effect"],
         ["3E", "AgCl(s) ⇌ Ag⁺ + Cl⁻: adding chloride shifts the equilibrium left – AgCl precipitates (common-ion effect)"], ["2J, 2K, 2L, 3A–D", "Sections 1, 3, 8 and 9 above"]], widths=[2.6, 14.4])
N.shade_header()
N.h1("Quick Revision")
N.table([["Item", "Key fact"], ["K<sub>c</sub> (aA + bB ⇌ cC + dD)", "[C]<sup>c</sup>[D]<sup>d</sup>/[A]<sup>a</sup>[B]<sup>b</sup>"], ["K<sub>p</sub> and K<sub>c</sub>", "K<sub>p</sub> = K<sub>c</sub>(RT)<sup>Δn</sup>"], ["Reverse reaction", "K′ = 1/K"], ["Q<sub>c</sub> < K<sub>c</sub>", "forward reaction"],
         ["Q<sub>c</sub> > K<sub>c</sub>", "reverse reaction"], ["K and rate constants", "K<sub>c</sub> = k<sub>f</sub>/k<sub>r</sub>"], ["Only T changes K", "catalyst, P, concentration do not"], ["Haber", "Fe, ≈773 K, ≈250 atm, N₂:H₂ = 1:3"], ["Unit of K<sub>c</sub>", "(mol dm⁻³)<sup>Δn</sup>"]], widths=[6, 11])
N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("At equilibrium the rates of forward and reverse reactions are", ["zero", "equal", "forward larger", "reverse larger"], "b"), ("For N₂ + 3H₂ ⇌ 2NH₃, K<sub>p</sub> =", ["K<sub>c</sub>(RT)²", "K<sub>c</sub>(RT)⁻²", "K<sub>c</sub>", "K<sub>c</sub>/RT"], "b"),
        ("Equilibrium constant is changed by", ["catalyst", "pressure", "temperature", "concentration"], "c"), ("H₂ + I₂ ⇌ 2HI – increasing pressure shifts the equilibrium", ["right", "left", "no shift", "cannot say"], "c"),
        ("Unit of K<sub>c</sub> for N₂ + 3H₂ ⇌ 2NH₃", ["mol dm⁻³", "mol⁻² dm⁶", "mol² dm⁻⁶", "no unit"], "b"), ("If Q<sub>c</sub> > K<sub>c</sub> the reaction proceeds", ["forward", "reverse", "not at all", "to completion"], "b"),
        ("K<sub>c</sub> for A ⇌ B is 10⁻⁵ – mixture contains mainly", ["B", "A", "equal", "cannot say"], "b"), ("For CaCO₃(s) ⇌ CaO(s) + CO₂(g), K<sub>c</sub> =", ["[CaO][CO₂]/[CaCO₃]", "[CO₂]", "[CaCO₃]/[CO₂]", "1/[CO₂]"], "b"),
        ("Catalyst in Haber process", ["Ni", "Pt", "Fe", "V₂O₅"], "c"), ("High pressure favours", ["N₂ + O₂ ⇌ 2NO", "H₂ + I₂ ⇌ 2HI", "N₂ + 3H₂ ⇌ 2NH₃", "2HI ⇌ H₂ + I₂"], "c")])
N.answer_key()
N.coverage(["reversible", "irreversible", "closed system", "isolated", "Problem 12.1", "Problem 12.2", "Problem 12.3", "Problem 12.4", "Problem 12.5", "Problem 12.6", "law of mass action", "rate constant",
            "partial pressure", "Homogeneous", "Heterogeneous", "reaction quotient", "saturated", "normal boiling point", "dynamic", "Le Chatelier", "optimum", "773 K", "250 atm", "catalyst", "mol⁻² dm⁶", "Link with kinetics"])
out = os.path.join(ROOT, "NOTES", "C11_Ch12_Chemical_Equilibrium", "C11_Ch12_Chemical_Equilibrium_Notes.docx")
print(N.save(out, "Chemical Equilibrium – Notes"))
