"""Gurukul NOTES – Chemistry XII, Ch 3 Ionic Equilibria."""
import os, sys, tempfile
from math import sqrt, log10
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nc12_03_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
close = lambda x, y, tol: abs(x - y) <= tol
# worked problems
assert close(0.0005 ** 2 * 0.02, 5e-9, 1e-12)                                                   # 3.1
assert close(sqrt(1.8e-5 / 0.01), 0.0424, 0.0001)                                               # 3.2
a2 = sqrt(0.12 ** 2 * 0.05 / 0.15); assert close(a2 * 100, 6.93, 0.01)                         # 3.3
a = sqrt(1.8e-5 / 0.1); assert close(a * 0.1, 1.34e-3, 0.01e-3)                                 # 3.4
assert close(-log10(0.01), 2, 1e-9)                                                             # 3.5
assert close(10 ** -3.12, 7.586e-4, 0.002e-4)                                                   # 3.6
assert close(-log10(4e-4 * 0.025), 5, 1e-9)                                                     # 3.7
al = 10 ** (-(14 - 11.2)) / 0.02; assert close(al * 100, 7.925, 0.01)                           # 3.8
assert close(-log10(7.2e-4) + log10(0.05 / 0.015), 3.665, 0.002)                                # 3.9
pKb = -log10(1.8e-5); assert close(pKb + log10(0.2 / 0.1), 5.0457, 0.0005) and close(14 - pKb - log10(2), 8.9543, 0.0005)  # 3.10
assert 0.05 * 0.15 > 8.56e-5                                                                    # 3.11
S = sqrt(5.2e-13); assert close(S, 7.2e-7, 0.02e-7) and close(S * 187.8, 1.35e-4, 0.01e-4)       # 3.12
assert close(0.025 * 0.01 ** 2, 2.5e-6, 1e-12) and 2.5e-6 > 1.7e-6                              # 3.13
# exercises
x = (1e-8 + sqrt(1e-16 + 4e-14)) / 2; assert 6.9 < -log10(x) < 7                                 # 1 i
assert close((75 * 0.2 - 25 * 0.2) / 100, 0.1, 1e-9)                                            # 1 ii d
assert close(sqrt(1.8e-5 / 0.01) * 100, 4.24, 0.01)                                             # 2 iv
assert close(10 ** -6.06, 8.71e-7, 0.01e-7)                                                     # 2 vi
assert close(-log10(0.02), 1.70, 0.005)                                                         # 2 vii
assert close(0.05 ** 2 * 0.1 / 0.95, 2.63e-4, 0.01e-4)                                          # 3 vi
h = 10 ** -3.2; assert close(h * h / (0.02 - h), 2.06e-5, 0.02e-5) and close(h * h / 0.02, 1.99e-5, 0.02e-5)   # 3 ix
assert close(14 + log10(2.87e-4), 10.46, 0.005)                                                 # 3 x
assert close(10 ** -5.1, 7.94e-6, 0.01e-6)                                                      # 4 ix

N = Notes("CHEMISTRY", "Ch3", class_label="12")
N.title("Chapter 3 : Ionic Equilibria", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Strong and weak electrolytes, degree of dissociation α; acid–base theories (Arrhenius, Brønsted–Lowry, Lewis)",
      "K<sub>a</sub>, K<sub>b</sub>, Ostwald's dilution law; K<sub>w</sub>, pH and pOH", "Salt hydrolysis (four salt types), buffer solutions and the Henderson–Hasselbalch equation",
      "Solubility product K<sub>sp</sub>, condition of precipitation, common-ion effect"])
N.h1("1. Ionic Equilibrium and Electrolytes")
N.para("The equilibrium between ions and un-ionised molecules in solution is called <b>ionic equilibrium</b>; the ideas of chemical equilibrium (Std XI) apply to it. Substances that give ions in water are <b>electrolytes</b>; those that exist as molecules are non-electrolytes.")
N.bullets(["<b>Strong electrolytes</b> ionise completely (or almost completely) in dilute aqueous solution: strong acids, strong bases and salts. Strong acids: HCl, HNO₃, H₂SO₄, HBr, HI; strong bases: NaOH, KOH.",
           "<b>Weak electrolytes</b> ionise only partly, so un-ionised molecules and ions co-exist (⇌): weak acids (CH₃COOH, HCOOH, HF, H₂S) and weak bases (NH₄OH, Fe(OH)₃, Cu(OH)₂)."])
N.box("def", "Degree of dissociation (α)", ["α = (moles dissociated)/(total moles) ;  percent dissociation = α × 100.  If the concentration is c, the equilibrium concentration of each ion is α·c mol dm⁻³."])
N.box("remember", "Use your brain power", ["Strong electrolytes in the list HF, AgCl, CuSO₄, CH₃COONH₄, H₃PO₄: CuSO₄ and CH₃COONH₄ (salts). HF and H₃PO₄ are weak acids; AgCl is a salt but so sparingly soluble that very little dissolves – what does dissolve is fully ionised."])
N.h1("2. Theories of Acids and Bases")
N.table([["Theory", "Acid", "Base", "Limitation"],
         ["<b>Arrhenius</b>", "contains hydrogen and gives H⁺ in water (H⁺ really exists as H₃O⁺)", "contains OH and gives OH⁻ in water", "only aqueous solutions; cannot explain basicity of NH₃ or Na₂CO₃ (no OH group)"],
         ["<b>Brønsted–Lowry</b> (1923)", "proton (H⁺) donor", "proton acceptor", "needs a proton transfer; excludes BF₃, AlCl₃"],
         ["<b>Lewis</b> (1923)", "accepts a share in an electron pair", "donates a share in an electron pair", "most general; H⁺, BF₃, AlCl₃, all cations are Lewis acids"]], widths=[3.2, 5, 4.2, 5])
N.shade_header()
N.h2("2.1 Conjugate acid–base pairs")
N.para("In the Brønsted–Lowry view every acid–base reaction is a proton transfer between <b>two conjugate pairs</b>. The base formed when an acid loses H⁺ is its <b>conjugate base</b>; the acid formed when a base gains H⁺ is its <b>conjugate acid</b>. A pair differing by one proton is a <b>conjugate acid–base pair</b>.")
N.eqn("$\\mathrm{HCl} + \\mathrm{H_2O} \\rightleftharpoons \\mathrm{H_3O^{+}} + \\mathrm{Cl^{-}}$", 12)
N.para("Acid₁ = HCl, Base₂ = H₂O, Acid₂ = H₃O⁺, Base₁ = Cl⁻.  Likewise HCl + NH₃ ⇌ NH₄⁺ + Cl⁻ (acid₁ HCl, base₂ NH₃, acid₂ NH₄⁺, base₁ Cl⁻). <b>A strong acid has a very weak conjugate base and vice versa.</b>")
N.h2("2.2 Amphoteric nature of water")
N.para("Water can both accept and donate a proton: with NH₃ it is an acid (H₂O + NH₃ ⇌ OH⁻ + NH₄⁺); with HCl it is a base (H₂O + HCl → H₃O⁺ + Cl⁻). Such behaviour is <b>amphoteric</b>.")
N.h2("2.3 Lewis acids and bases")
N.para("H⁺ (with NH₃) and BF₃ (with NH₃) are Lewis acids: NH₃ donates its lone pair (H₃N → H⁺ gives NH₄⁺; F₃B ← NH₃ gives F₃B–NH₃). <b>All Brønsted bases are Lewis bases</b> (they must have a lone pair to bind H⁺) but <b>not all Brønsted acids are Lewis acids</b> – an acid like HCl is a proton donor, whereas a Lewis acid is an electron-pair acceptor (H⁺ itself, not HCl). Cations are Lewis acids because they are electron-deficient and can accept a pair; AlCl₃ (incomplete octet) is a Lewis acid and NH₃ a Lewis base.")
N.h1("3. Dissociation Constants and Ostwald's Dilution Law")
N.para("For a weak acid HA ⇌ H⁺ + A⁻ and a weak base BOH ⇌ B⁺ + OH⁻ the equilibrium constants are")
N.eqn("$K_a = \\dfrac{[\\mathrm{H^{+}}][\\mathrm{A^{-}}]}{[\\mathrm{HA}]} \\qquad K_b = \\dfrac{[\\mathrm{B^{+}}][\\mathrm{OH^{-}}]}{[\\mathrm{BOH}]}$", 12)
N.derivation("Ostwald's dilution law (weak acid; the base is identical with Kb)", ["Take 1 mol of HA in V dm³ (so c = 1/V mol dm⁻³); α is the degree of dissociation.",
             "At equilibrium: [HA] = (1 − α)/V,  [H⁺] = [A⁻] = α/V.",
             ('eq', "$K_a = \\dfrac{(\\alpha/V)(\\alpha/V)}{(1-\\alpha)/V} = \\dfrac{\\alpha^{2}}{(1-\\alpha)V} = \\dfrac{\\alpha^{2}c}{1-\\alpha}$"),
             "For a weak acid α is very small, 1 − α ≈ 1, so K<sub>a</sub> = α²c = α²/V.",
             ('eq', "$\\alpha = \\sqrt{\\dfrac{K_a}{c}} = \\sqrt{K_a V}$"),
             "Hence α is inversely proportional to √c (directly proportional to √V): dilution increases α, while K<sub>a</sub> (a constant at fixed T) does not change. The same result holds for a weak base: α = √(K<sub>b</sub>/c), [OH⁻] = αc."])
N.figure(fig["ostwald"], 15, "Degree of dissociation rises on dilution; the derivation in short.")
N.box("exam", "Exam hint", ["For two concentrations of the same weak acid: α₁²c₁ = α₂²c₂ (K<sub>a</sub> is the same).  [H⁺] = αc = √(K<sub>a</sub> c); the acid with larger K<sub>a</sub> gives larger α at equal concentration."])
N.example("Problem 3.1 – 0.05 % dissociated in 0.02 M", ["α = 0.05/100 = 5 × 10⁻⁴;  K<sub>a</sub> = α²c = (5 × 10⁻⁴)² × 2 × 10⁻²"], "K<sub>a</sub> = 5 × 10⁻⁹")
N.example("Problem 3.2 – NH₄OH, Kb = 1.8 × 10⁻⁵, 0.01 M", ["α = √(K<sub>b</sub>/c) = √(1.8 × 10⁻⁵/10⁻²) = √(1.8 × 10⁻³)"], "α = 0.0424 (4.24 %)")
N.example("Problem 3.3 – 12 % dissociated at 0.05 M; find % at 0.15 M", ["α₁²c₁ = α₂²c₂:  (0.12)² × 0.05 = α₂² × 0.15 ⇒ α₂² = 0.0048"], "α<sub>2</sub> = 0.0693, i.e. 6.93 % dissociation")
N.example("Problem 3.4 – [H₃O⁺] in 0.1 M CH₃COOH (Ka = 1.8 × 10⁻⁵)", ["α = √(1.8 × 10⁻⁵/0.1) = 1.34 × 10⁻²;  [H₃O⁺] = αc = 1.34 × 10⁻² × 0.1"], "[H₃O⁺] = 1.34 × 10⁻³ mol L⁻¹")
N.h1("4. Ionic Product of Water and the pH Scale")
N.para("Pure water ionises very slightly: H₂O + H₂O ⇌ H₃O⁺ + OH⁻. K = [H₃O⁺][OH⁻]/[H₂O]²; since almost all water is un-ionised, [H₂O] is constant, giving the <b>ionic product of water</b>")
N.eqn("$K_w = [\\mathrm{H_3O^{+}}][\\mathrm{OH^{-}}] = 1.0\\times10^{-14}\\ (298\\ \\mathrm{K})$", 12)
N.para("In pure water [H₃O⁺] = [OH⁻] = 1.0 × 10⁻⁷ mol L⁻¹ at 298 K. K<sub>w</sub> rises with temperature (ionisation is endothermic), so the pH of pure water falls below 7 on heating yet it stays neutral because [H⁺] = [OH⁻].")
N.h2("4.1 pH and pOH")
N.para("Sørensen (1909): <b>pH = −log₁₀[H⁺]</b> and <b>pOH = −log₁₀[OH⁻]</b>.")
N.derivation("pH + pOH = 14", ["K<sub>w</sub> = [H₃O⁺][OH⁻] = 1 × 10⁻¹⁴ at 298 K; take log₁₀ of both sides:", ('eq', "$\\log[\\mathrm{H_3O^{+}}] + \\log[\\mathrm{OH^{-}}] = -14$"), "Multiply by −1:  −log[H₃O⁺] + (−log[OH⁻]) = 14", ('eq', "$\\mathrm{pH} + \\mathrm{pOH} = 14$")])
N.table([["Solution", "Condition at 298 K", "pH"], ["Neutral", "[H₃O⁺] = [OH⁻] = 10⁻⁷ M", "= 7"], ["Acidic", "[H₃O⁺] > [OH⁻];  [H₃O⁺] > 10⁻⁷", "< 7"], ["Basic", "[H₃O⁺] < [OH⁻];  [H₃O⁺] < 10⁻⁷", "> 7"]], widths=[4, 9, 3]); N.shade_header()
N.figure(fig["phscale"], 15, "pH scale (textbook fig. 3.1).")
N.box("remember", "Do you know?", ["pH of gastric juice ≈ 2; blood is held at 7.36–7.42 (a change of 0.2 unit can be fatal); enzymes work only in a narrow pH range (trypsin acts best in alkaline medium); a strong acid of concentration below 10⁻⁷ M (e.g. 10⁻⁸ M HCl) still gives pH slightly less than 7 (6.98) because water supplies [H⁺]. A monobasic and a dibasic acid of the same pH do not have the same molarity."])
N.example("Problem 3.5 – 0.01 M HCl", ["[H₃O⁺] = 0.01 M ⇒ pH = 2;  pOH = 14 − 2 = 12"], "pH = 2, pOH = 12")
N.example("Problem 3.6 – pH = 3.12", ["log[H₃O⁺] = −3.12 = 4̄.88 ⇒ [H₃O⁺] = antilog 4̄.88"], "[H₃O⁺] = 7.586 × 10⁻⁴ M")
N.example("Problem 3.7 – 0.04 % dissociated in 0.025 M", ["α = 4 × 10⁻⁴;  [H₃O⁺] = αc = 4 × 10⁻⁴ × 0.025 = 10⁻⁵"], "pH = 5")
N.example("Problem 3.8 – weak monoacidic base, pH 11.2, 0.02 M", ["pOH = 14 − 11.2 = 2.8 ⇒ [OH⁻] = 10⁻²·⁸ = 1.585 × 10⁻³;  α = [OH⁻]/c = 1.585 × 10⁻³/0.02 = 0.07925"], "percent dissociation = 7.925 %")
N.h1("5. Hydrolysis of Salts")
N.para("A salt dissociates completely in water. If an ion reacts with water so that [H₃O⁺] ≠ [OH⁻], the solution is no longer neutral. <b>Hydrolysis of a salt</b> is the reaction in which cations or anions or both ions of a salt react with water to produce acidity or alkalinity (or sometimes neutrality). Salts are of four types:")
N.table([["Type", "Parent acid + base", "Examples", "Solution"], ["I", "strong acid + strong base", "NaCl, Na₂SO₄, NaNO₃, KCl, KNO₃", "neutral"], ["II", "strong acid + weak base", "NH₄Cl, CuSO₄, NH₄NO₃, CuCl₂", "acidic"], ["III", "weak acid + strong base", "CH₃COONa, KCN, Na₂CO₃", "basic"], ["IV", "weak acid + weak base", "CH₃COONH₄, NH₄CN, NH₄F", "depends on K<sub>a</sub> and K<sub>b</sub>"]], widths=[1.5, 5.5, 6.5, 3.5]); N.shade_header()
N.figure(fig["hydrolysis"], 15.5, "Salt hydrolysis – the four types at a glance.")
N.h2("5.1 Strong acid + strong base (NaCl)")
N.para("Na⁺ and Cl⁻ cannot react with water because the possible products NaOH and HCl are strong electrolytes that would ionise completely again – reactants and products are identical. [H₃O⁺] = [OH⁻] is undisturbed: <b>no hydrolysis, solution neutral</b> (pH = 7). That is why KCl solution is neutral to litmus.")
N.h2("5.2 Strong acid + weak base (CuSO₄, NH₄Cl)")
N.para("SO₄²⁻ does not react (H₂SO₄ is a strong electrolyte) but Cu²⁺ combines with OH⁻ of water to give feebly ionised Cu(OH)₂, leaving excess H₃O⁺:")
N.eqn("$\\mathrm{Cu^{2+}} + 4\\,\\mathrm{H_2O} \\rightleftharpoons \\mathrm{Cu(OH)_2} + 2\\,\\mathrm{H_3O^{+}}$", 12)
N.para("The solution is <b>acidic</b> and turns blue litmus red; the sparingly soluble Cu(OH)₂ makes it turbid. Adding a little H₂SO₄ (extra H₃O⁺) pushes the equilibrium left and the turbidity dissolves – so <b>H₂SO₄ is added while preparing a CuSO₄ solution</b> to keep it clear. Similarly NH₄⁺ + H₂O ⇌ NH₃/NH₄OH + H₃O⁺ makes NH₄Cl solution acidic.")
N.h2("5.3 Weak acid + strong base (CH₃COONa)")
N.para("Na⁺ does not react (NaOH is strong) but CH₃COO⁻ accepts a proton from water to give un-ionised acetic acid, leaving excess OH⁻:")
N.eqn("$\\mathrm{CH_3COO^{-}} + \\mathrm{H_2O} \\rightleftharpoons \\mathrm{CH_3COOH} + \\mathrm{OH^{-}}$", 12)
N.para("The solution is <b>basic</b> and turns red litmus blue; likewise Na₂CO₃ (CO₃²⁻ + H₂O ⇌ HCO₃⁻ + OH⁻) and HCOOK are basic.")
N.box("remember", "Rule of thumb", ["Strong acid + strong base → neutral;  strong acid + weak base → acidic;  weak acid + strong base → basic. ‘The stronger parent decides’."])
N.h2("5.4 Weak acid + weak base")
N.para("Both ions hydrolyse (B⁺ + A⁻ + H₂O ⇌ BOH + HA) and the result depends on relative strengths:")
N.table([["Case", "Example", "Hydrolysis", "Solution"], ["K<sub>a</sub> > K<sub>b</sub>", "NH₄F (K<sub>a</sub> HF = 7.2 × 10⁻⁴, K<sub>b</sub> NH₄OH = 1.8 × 10⁻⁵)", "NH₄⁺ hydrolyses slightly more than F⁻ → more H₃O⁺", "slightly acidic (blue litmus → red)"],
         ["K<sub>a</sub> < K<sub>b</sub>", "NH₄CN (K<sub>a</sub> HCN = 4.0 × 10⁻¹⁰)", "CN⁻ hydrolyses more than NH₄⁺ → more OH⁻", "basic (red litmus → blue)"], ["K<sub>a</sub> = K<sub>b</sub>", "CH₃COONH₄ (both 1.8 × 10⁻⁵)", "H₃O⁺ and OH⁻ formed equally", "neutral"]], widths=[2.4, 5.5, 5.5, 3.6]); N.shade_header()
N.box("exam", "Why is CH₃COONH₄ neutral?", ["CH₃COO⁻ + H₂O ⇌ CH₃COOH + OH⁻ and NH₄⁺ + H₂O ⇌ NH₃/NH₄OH + H₃O⁺ go to the same extent because K<sub>a</sub> (CH₃COOH) = K<sub>b</sub> (NH₄OH) = 1.8 × 10⁻⁵, so H₃O⁺ produced = OH⁻ produced although the salt is hydrolysed."])
N.h1("6. Buffer Solutions")
N.para("A <b>buffer solution</b> resists drastic changes in pH when small amounts of strong acid, strong base or water are added.")
N.h2("6.1 Types")
N.table([["Type", "Composition", "Example", "pH"], ["Acidic buffer", "weak acid + its salt with a strong base", "CH₃COOH + CH₃COONa; benzoic acid + sodium benzoate", "< 7"], ["Basic buffer", "weak base + its salt with a strong acid", "NH₄OH + NH₄Cl", "> 7"]], widths=[3, 5.5, 6, 2]); N.shade_header()
N.h2("6.2 Buffer action (CH₃COOH / CH₃COONa)")
N.para("CH₃COONa ionises completely → a large reserve of CH₃COO⁻ (conjugate base); CH₃COOH, being weak, stays largely un-ionised → a large reserve of acid. Added H⁺ is consumed by CH₃COO⁻ (→ CH₃COOH); added OH⁻ is neutralised by CH₃COOH (→ CH₃COO⁻ + H₂O). The ratio [salt]/[acid] hardly changes, so pH is almost constant. Dilution leaves the ratio unchanged, so pH does not change on dilution.")
N.figure(fig["buffer"], 15.5, "Buffer action and the Henderson–Hasselbalch relation.")
N.derivation("Henderson–Hasselbalch equation", ["For HA ⇌ H⁺ + A⁻:  K<sub>a</sub> = [H⁺][A⁻]/[HA] ⇒ [H⁺] = K<sub>a</sub> [HA]/[A⁻]. In a buffer [A⁻] comes almost entirely from the salt and [HA] is the acid.",
             "Take −log of both sides:", ('eq', "$\\mathrm{pH} = \\mathrm{p}K_a + \\log_{10}\\dfrac{[\\mathrm{salt}]}{[\\mathrm{acid}]}$"),
             "For a basic buffer, in the same way:", ('eq', "$\\mathrm{pOH} = \\mathrm{p}K_b + \\log_{10}\\dfrac{[\\mathrm{salt}]}{[\\mathrm{base}]}$"), "where pK = −log K.  Effective range: pH = pK<sub>a</sub> ± 1; at [salt] = [acid], pH = pK<sub>a</sub>."])
N.para("<b>Properties:</b> pH is not changed appreciably by (i) a small amount of strong acid or base, (ii) dilution, (iii) keeping for long. A few mL is enough to fix the pH of a larger solution.")
N.h2("6.3 Applications")
N.bullets(["<b>Biochemistry:</b> blood pH 7.36–7.42 is held by the HCO₃⁻/H₂CO₃ buffer; a shift of 0.2 unit can cause death; intravenous saline contains a buffer.",
           "<b>Agriculture:</b> soils are buffered by carbonates, bicarbonates, phosphates and organic acids; the choice of fertiliser depends on soil pH.",
           "<b>Industry:</b> paper, dye, ink, paint and drugs. <b>Medicine:</b> penicillin is stabilised with sodium citrate; citric acid added to milk of magnesia gives a magnesium citrate buffer.",
           "<b>Analytical chemistry:</b> precipitation of group IIIA cations needs pH 8–10, kept by NH₄OH + NH₄Cl. Sodium benzoate in commercial jams works as a preservative through the benzoic acid/benzoate buffer (its undissociated acid is the antimicrobial agent)."])
N.example("Problem 3.9 – 0.05 mol NaF + 0.015 mol HF per litre (Ka = 7.2 × 10⁻⁴)", ["pK<sub>a</sub> = −log(7.2 × 10⁻⁴) = 3.1427", "pH = 3.1427 + log(0.05/0.015) = 3.1427 + log 3.33 = 3.1427 + 0.5229"], "pH = 3.67  (book: 3.6651 ≈ 3.67)")
N.example("Problem 3.10 – 0.1 M BOH + 0.2 M BA (Kb = 1.8 × 10⁻⁵)", ["pK<sub>b</sub> = 4.7447;  pOH = 4.7447 + log(0.2/0.1) = 4.7447 + 0.3010 = 5.0457 (the book writes [salt] as 0.02 in one line but the result uses the correct ratio 2)", "pH = 14 − 5.0457"], "pH = 8.9543")
N.h1("7. Solubility Equilibria and Solubility Product")
N.para("Dissolution of sparingly soluble ionic compounds and their precipitation matter in everyday life: <b>kidney stones</b> form by precipitation of insoluble calcium oxalate, CaC₂O₄; <b>tooth decay</b> occurs when acid dissolves the enamel, hydroxyapatite Ca₅(PO₄)₃OH.")
N.para("A little powdered AgCl in water gives a saturated solution with solid AgCl in contact with it; the dissolved part is fully ionised, so a <b>dynamic equilibrium</b> exists: AgCl(s) ⇌ Ag⁺(aq) + Cl⁻(aq). K = [Ag⁺][Cl⁻]/[AgCl]; [AgCl] of the solid is constant, so K × K′ = K<sub>sp</sub> = [Ag⁺][Cl⁻].")
N.box("def", "Solubility product", ["For B<sub>x</sub>A<sub>y</sub>(s) ⇌ xB<sup>y+</sup>(aq) + yA<sup>x−</sup>(aq):  K<sub>sp</sub> = [B<sup>y+</sup>]<sup>x</sup>[A<sup>x−</sup>]<sup>y</sup>.  In a saturated solution of a sparingly soluble salt, the product of equilibrium ion concentrations, each raised to the power of its coefficient, at a given temperature is K<sub>sp</sub>."])
N.table([["Salt", "Equilibrium", "K<sub>sp</sub> expression"], ["BaSO₄", "BaSO₄ ⇌ Ba²⁺ + SO₄²⁻", "[Ba²⁺][SO₄²⁻]"], ["CaF₂", "CaF₂ ⇌ Ca²⁺ + 2F⁻", "[Ca²⁺][F⁻]²"], ["Bi₂S₃", "Bi₂S₃ ⇌ 2Bi³⁺ + 3S²⁻", "[Bi³⁺]²[S²⁻]³"], ["Ca₃(PO₄)₂", "Ca₃(PO₄)₂ ⇌ 3Ca²⁺ + 2PO₄³⁻", "[Ca²⁺]³[PO₄³⁻]²"]], widths=[3, 7, 6]); N.shade_header()
N.h2("7.1 Relation between solubility and Ksp")
N.para("<b>Solubility</b> = amount (g) dissolving per unit volume of saturated solution; <b>molar solubility</b> S = (solubility in g L⁻¹)/(molar mass) in mol L⁻¹. For B<sub>x</sub>A<sub>y</sub>: [B<sup>y+</sup>] = xS, [A<sup>x−</sup>] = yS, so")
N.eqn("$K_{sp} = (xS)^{x}(yS)^{y} = x^{x}y^{y}\\,S^{\\,x+y}$", 12)
N.table([["Salt type", "x, y", "K<sub>sp</sub>", "S"], ["AgBr, AgCl, BaSO₄ (AB)", "1, 1", "S²", "√K<sub>sp</sub>"], ["PbI₂, CaF₂ (AB₂)", "1, 2", "4S³", "(K<sub>sp</sub>/4)<sup>1/3</sup>"], ["Al(OH)₃, Cr(OH)₃ (AB₃)", "1, 3", "27S⁴", "(K<sub>sp</sub>/27)<sup>1/4</sup>"],
         ["Ag₂CrO₄ (A₂B)", "2, 1", "4S³", "(K<sub>sp</sub>/4)<sup>1/3</sup>"], ["Ca₃(PO₄)₂ (A₃B₂)", "3, 2", "108S⁵", "(K<sub>sp</sub>/108)<sup>1/5</sup>"]], widths=[5.5, 2, 3.5, 5]); N.shade_header()
N.h2("7.2 Condition of precipitation")
N.para("The <b>ionic product</b> (IP) has the same form as K<sub>sp</sub> but uses concentrations under any condition.")
N.bullets(["IP = K<sub>sp</sub>: saturated, equilibrium exists.", "IP > K<sub>sp</sub>: supersaturated – <b>precipitation occurs</b>.", "IP < K<sub>sp</sub>: unsaturated – no precipitation."])
N.figure(fig["ksp"], 15.5, "Solubility equilibrium, precipitation criterion and the common-ion effect.")
N.example("Problem 3.11 – equal volumes of 0.1 M MgCl₂ and 0.3 M Na₂C₂O₄ (Ksp MgC₂O₄ = 8.56 × 10⁻⁵)", ["On mixing the volume doubles: [Mg²⁺] = 0.05 M, [C₂O₄²⁻] = 0.15 M", "IP = 0.05 × 0.15 = 7.5 × 10⁻³ > K<sub>sp</sub> (8.56 × 10⁻⁵)"], "IP > K<sub>sp</sub>, MgC₂O₄ precipitates")
N.example("Problem 3.12 – Ksp(AgBr) = 5.2 × 10⁻¹³", ["S = √K<sub>sp</sub> = √(5.2 × 10⁻¹³) = 7.2 × 10⁻⁷ mol dm⁻³", "in g dm⁻³: 7.2 × 10⁻⁷ × 187.8"], "S = 7.2 × 10⁻⁷ mol dm⁻³ = 1.35 × 10⁻⁴ g dm⁻³")
N.example("Problem 3.13 – 20 cm³ of 0.050 M Ba(NO₃)₂ + 20 cm³ of 0.020 M NaF (Ksp BaF₂ = 1.7 × 10⁻⁶)", ["Volume 40 cm³: [Ba²⁺] = 0.025 M; [F⁻] = 0.010 M", "IP = [Ba²⁺][F⁻]² = 0.025 × (0.01)² = 2.5 × 10⁻⁶ > 1.7 × 10⁻⁶"], "IP > K<sub>sp</sub>, BaF₂ precipitates")
N.h1("8. Common-Ion Effect")
N.box("def", "Common-ion effect", ["The ionisation of a weak electrolyte is suppressed in the presence of a strong electrolyte that contains an ion common to it. It is a special case of Le Chatelier's principle."])
N.bullets(["<b>Weak acid:</b> CH₃COOH ⇌ CH₃COO⁻ + H⁺ with added CH₃COONa (full ionisation, large [CH₃COO⁻]) shifts the equilibrium left; dissociation of CH₃COOH is suppressed. (Same for H₂S suppressed by HCl, HCN by HCl, and NH₄OH by NH₄Cl.)",
           "<b>Solubility:</b> in a saturated AgCl solution adding AgNO₃ raises [Ag⁺]; the equilibrium AgCl(s) ⇌ Ag⁺ + Cl⁻ shifts left and AgCl precipitates until equilibrium is re-established. K<sub>sp</sub> is unchanged (an equilibrium constant) but the <b>solubility decreases</b>: S = K<sub>sp</sub>/[common ion].",
           "<b>Qualitative analysis:</b> sulfides of group II cations (low K<sub>sp</sub>) are precipitated in H₂S + HCl (the H⁺ keeps [S²⁻] low so only the least soluble sulfides reach IP > K<sub>sp</sub>); group IIIB sulfides (higher K<sub>sp</sub>) need ammoniacal H₂S where OH⁻ removes H⁺ and [S²⁻] rises.",
           "<b>Removal of hardness:</b> lime Ca(OH)₂ adds Ca²⁺ and OH⁻; OH⁻ + HCO₃⁻ → CO₃²⁻ + H₂O, giving IP >> K<sub>sp</sub> of CaCO₃ (4.5 × 10⁻⁹) so CaCO₃ precipitates and hardness is removed."])
N.box("exam", "Activity (zinc + acid)", ["Zn with 1 M HCl: vigorous evolution of H₂ (burns with a pop); with 1 M CH₃COOH: slow effervescence. The rate shows HCl is a strong acid (high [H⁺]) and acetic acid a weak one."])

N.h1("Exercise – Answers")
N.table([["Q", "Answer"], ["1", "i-c (< 7: 10⁻⁸ M acid still gives pH ≈ 6.98);  ii-d (75 mL 0.2 M HCl + 25 mL 0.2 M NaOH leaves 10 mmol H⁺ in 100 mL = 0.1 M, pH 1);  iii-c;  iv-a (7.2 × 10⁻⁷);  v-a (7.4);  vi-c [Zn(H₂O)₃OH]⁺;  vii-b (< 10⁻⁷ M)"],
         ["2 i", "cations are electron-deficient so they accept electron pairs"], ["2 ii", "KCl is a salt of strong acid HCl and strong base KOH – no hydrolysis"], ["2 iii", "mix a weak base with its salt with a strong acid, e.g. NH₄OH + NH₄Cl"], ["2 iv", "α = √(1.8 × 10⁻⁵/0.01) = 0.0424, 4.24 %"], ["2 v", "pH is almost unchanged on adding small amounts of acid or base (or on dilution)"],
         ["2 vi", "[H⁺] = 10⁻⁶·⁰⁶ = 8.71 × 10⁻⁷ M"], ["2 vii", "[H⁺] = 2 × 0.01 = 0.02 M ⇒ pH = 1.70 (taking both protons of H₂SO₄ as fully ionised)"], ["2 viii", "common-ion effect"], ["2 ix", "H₂SO₄ suppresses hydrolysis of Cu²⁺ (Cu(OH)₂ turbidity), keeping the solution clear"],
         ["2 x", "a acidic buffer; b basic buffer; c acidic buffer; d basic buffer (weak base Cu(OH)₂ with its salt)"], ["3 i-ii", "Arrhenius acid gives H⁺ and base gives OH⁻ in water; conjugate pair – acid and base differing by one proton"],
         ["3 iii", "a: HCl/Cl⁻ and H₃O⁺/H₂O; b: HCO₃⁻/CO₃²⁻ (acid/base) and H₂O/OH⁻"], ["3 iv", "H₂O + HCl → H₃O⁺ + Cl⁻ (water accepts H⁺, acts as a base)"], ["3 v", "NH₃ has a lone pair to donate (Lewis base); AlCl₃ has an incomplete octet and accepts a pair (Lewis acid)"],
         ["3 vi", "α = 0.05, c = 0.1 M: K<sub>a</sub> = α²c/(1 − α) = 2.63 × 10⁻⁴ (book answer 2.63 × 10⁻⁴; α²c alone gives 2.5 × 10⁻⁴)"], ["3 vii-viii", "derivation in section 4.1; Na₂CO₃ is a weak-acid/strong-base salt (basic), NH₄Cl a strong-acid/weak-base salt (acidic)"],
         ["3 ix", "[H⁺] = 10⁻³·² = 6.31 × 10⁻⁴; K<sub>a</sub> = (6.31 × 10⁻⁴)²/(0.02 − 6.31 × 10⁻⁴) ≈ 2.06 × 10⁻⁵ (2.0 × 10⁻⁵ if α is neglected)"], ["3 x", "pOH = −log(2.87 × 10⁻⁴) = 3.54; pH = 10.46"],
         ["4 i-iii, vi-viii, x", "derivations and explanations as in sections 3, 4, 5, 7, 8; CH₃COONH₄ is neutral because K<sub>a</sub> = K<sub>b</sub>"], ["4 iv", "HCl supplies H⁺ (common ion); HCN ⇌ H⁺ + CN⁻ shifts left"],
         ["4 ix", "[H⁺] of rain water = 10⁻⁵·¹ = 7.94 × 10⁻⁶ M; the book does not give the acid concentration, so percent dissociation cannot be found without it"]], widths=[2.4, 14.6])
N.shade_header()
N.h1("Quick Revision")
N.table([["Item", "Formula"], ["Degree of dissociation", "α = dissociated/total;  K<sub>a</sub> = α²c/(1 − α) ≈ α²c;  α = √(K/c)"], ["Water", "K<sub>w</sub> = [H⁺][OH⁻] = 10⁻¹⁴ (298 K); pH + pOH = 14"], ["Acidic buffer", "pH = pK<sub>a</sub> + log[salt]/[acid]"], ["Basic buffer", "pOH = pK<sub>b</sub> + log[salt]/[base]"],
         ["K<sub>sp</sub> and S", "K<sub>sp</sub> = x<sup>x</sup>y<sup>y</sup>S<sup>x+y</sup>"], ["Precipitation", "IP > K<sub>sp</sub>"]], widths=[5, 12]); N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("The conjugate base of H₂O is", ["H₃O⁺", "OH⁻", "O²⁻", "H₂"], "b"), ("pH of 0.001 M HCl is", ["1", "2", "3", "11"], "c"), ("Salt whose solution is basic", ["NH₄Cl", "NaCl", "CH₃COONa", "CuSO₄"], "c"), ("In a buffer with [salt] = [acid], pH equals", ["7", "pK<sub>a</sub>", "pK<sub>w</sub>", "2 pK<sub>a</sub>"], "b"),
        ("K<sub>sp</sub> of Ca₃(PO₄)₂ in terms of S", ["27S⁴", "4S³", "108S⁵", "S⁵"], "c"), ("Dilution of a weak acid solution", ["lowers α", "raises α", "changes K<sub>a</sub>", "no effect"], "b"), ("Precipitation occurs when", ["IP < K<sub>sp</sub>", "IP = K<sub>sp</sub>", "IP > K<sub>sp</sub>", "K<sub>sp</sub> = 1"], "c"),
        ("The solubility of AgCl decreases in", ["water", "AgNO₃ solution", "dilute HNO₃", "ethanol-free water"], "b"), ("Which is a Lewis acid?", ["NH₃", "BF₃", "OH⁻", "H₂O"], "b"), ("A salt of weak acid and weak base with K<sub>a</sub> = K<sub>b</sub> is", ["acidic", "basic", "neutral", "amphoteric"], "c")])
N.answer_key()
N.coverage(["Strong electrolyte", "Weak electrolyte", "Arrhenius", "Lewis", "conjugate acid–base pair", "amphoteric", "Ostwald's dilution law", "ionic product of water", "Hydrolysis of a salt", "Henderson–Hasselbalch", "buffer solution", "Acidic buffer", "Basic buffer", "Solubility product", "molar solubility", "Common-ion effect", "kidney stones",
            "Problem 3.1", "Problem 3.2", "Problem 3.3", "Problem 3.4", "Problem 3.5", "Problem 3.6", "Problem 3.7", "Problem 3.8", "Problem 3.9", "Problem 3.10", "Problem 3.11", "Problem 3.12", "Problem 3.13", "pH + pOH = 14"])
out = os.path.join(ROOT, "NOTES", "C12_Ch03_Ionic_Equilibria", "C12_Ch03_Ionic_Equilibria_Notes.docx")
print(N.save(out, "Ionic Equilibria – Notes"))
