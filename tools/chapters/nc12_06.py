"""Gurukul NOTES – Chemistry XII, Ch 6 Chemical Kinetics."""
import os, sys, tempfile
from math import log10, log, exp
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nc12_06_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
close = lambda x, y, tol: abs(x - y) <= tol
R = 8.314
assert close(0.02 / 2, 0.01, 1e-9) and close(0.01 * 4, 0.04, 1e-9)                       # 6.1
assert close(6.5e-6 / (2e-3) ** 2, 1.625, 1e-9)                                           # 6.3
assert close(3.6e-2 / (0.2 * 0.1 ** 2), 18, 1e-9)                                         # 6.5
assert close(0.693 / 990, 7e-4, 0.01e-4) and close(0.08 / 10 ** (7e-4 * 2100 / 2.303), 0.0184, 0.0002)   # 6.8
k9 = 2.303 / 45 * log10(100 / 40); assert close(k9, 0.0204, 0.0001) and close(0.693 / k9, 34, 0.1)        # 6.9
assert close(2.303 / 100 * log10(0.5 / 0.4), 2.23e-3, 0.02e-3)                            # 6.10
Ea12 = 2.303 * R * log10(0.6 / 0.045) * 293 * 313 / 20 / 1000; assert close(Ea12, 98.8, 0.05)   # 6.12
assert close(log10(1.6e13) - 240000 / (2.303 * R * 600), -7.687, 0.01) and close(1.6e13 * exp(-240000 / (R * 600)), 2.06e-8, 0.05e-8)   # 6.13
ratio = 10 ** (250000 / (2.303 * R) * 100 / (820 * 720)); assert close(ratio, 162.7, 0.5) and close(900 * ratio, 1.464e5, 0.01e5)   # 6.14
assert close(exp(-75000 / (R * 298)), 7e-14, 0.4e-14)                                      # f
kt = 0.693 / 0.5; assert close(kt, 1.386, 0.001) and close(2.303 / kt * log10(5), 1.16, 0.01) # try this
assert close(100 * (1 - exp(-kt * 55 / 60)), 72, 0.6)
# exercises
assert close(log(20 / 8) / 38 * 0 + 0.693 / (2.303 / 38 * log10(20 / 8)), 28.7, 0.05)    # 4 i
assert close(2.303 * 1.7 * 60 / 0.693 * log10(1 / 0.8), 32.9, 0.1)                       # 4 ii
assert close(3.7e-5 * 10 ** (104000 / (2.303 * R) * 5 / (298 * 303)), 7.4e-5, 0.05e-5)  # 4 iii
assert close(2.303 * R * log10(2) * 303 * 313 / 10 / 1000, 54.66, 0.02)                  # 4 iv
assert close(1.6e3 / exp(-56000 / (R * 773)), 9.72e6, 0.05e6)                             # 4 v
assert close(log10(1000) / log10(10), 3, 1e-9)                                            # 4 vi
assert close(0.693 / (2.303 / 40 * log10(1 / 0.7)), 77.7, 0.1)                           # 4 vii
assert close(1.25e4 * 2.303 * R / 1000, 239.3, 0.1)                                       # 4 viii
assert close(exp(-50000 / (R * 300)), 2e-9, 0.05e-9)                                      # 4 ix
assert close(0.15 / (0.3 * 0.05), 10, 1e-9) and close(1.20 / 0.30, 4, 1e-9)               # 4 xvii

N = Notes("CHEMISTRY", "Ch6", class_label="12")
N.title("Chapter 6 : Chemical Kinetics", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Rate of reaction (average, instantaneous), rate law, order and molecularity, rate-determining step",
      "Integrated rate laws and half lives for zero- and first-order reactions; pseudo-first-order reactions",
      "Collision theory, activation energy, Arrhenius equation, effect of temperature and of a catalyst"])
N.para("<b>Chemical kinetics</b> studies how fast reactions go and the factors that control the speed. Thermodynamics (Ch. 4) tells whether a reaction can occur; kinetics tells how quickly it will. Some reactions are instantaneous (precipitation of AgCl, acid–base neutralisation), some moderate (ester hydrolysis, inversion of cane sugar) and some very slow (rusting). Industrial chemists use kinetics to choose conditions of temperature, pressure and catalyst for the best yield in the least time.")

N.h1("1. Rate of a Chemical Reaction")
N.para("For A → B the concentration of the reactant falls and that of the product rises with time. <b>Average rate</b> = change of concentration per unit time = −Δ[A]/Δt = +Δ[B]/Δt over a chosen interval. The rate is always positive, so a minus sign is used when a reactant is followed. When the interval becomes infinitesimally small, the <b>instantaneous rate</b> is obtained: rate = −d[A]/dt = +d[B]/dt, the slope of the tangent drawn to the concentration–time curve at that instant. Unit: mol dm⁻³ s⁻¹ (or mol L⁻¹ min⁻¹ for slow reactions).")
N.figure(fig["rates"], 15.5, "Instantaneous rate from the tangent; rate expressions for a general reaction.")
N.box("key", "Rate of a general reaction", ["For aA + bB → cC + dD:   rate = −(1/a) d[A]/dt = −(1/b) d[B]/dt = +(1/c) d[C]/dt = +(1/d) d[D]/dt.",
      "Dividing by the stoichiometric coefficient makes the rate the same whichever species is followed. For N₂ + 3H₂ → 2NH₃: rate = −d[N₂]/dt = −(1/3)d[H₂]/dt = +(1/2)d[NH₃]/dt."])
N.example("Problem 6.1 – 2N₂O₅ → 4NO₂ + O₂ when −d[N₂O₅]/dt = 0.02 mol dm⁻³ s⁻¹", ["rate = −(1/2) d[N₂O₅]/dt = 0.02/2 = 0.01 mol dm⁻³ s⁻¹", "d[NO₂]/dt = 4 × 0.01 = 0.04;   d[O₂]/dt = 1 × 0.01 = 0.01"], "rate = 0.01, rate of formation of NO₂ = 0.04, of O₂ = 0.01 mol dm⁻³ s⁻¹")
N.para("<b>Factors affecting rate:</b> concentration of reactants (or pressure for gases), temperature, catalyst, surface area of a solid reactant, nature of reactants and radiation (photochemical reactions).")

N.h1("2. Rate Law and Order of Reaction")
N.para("The <b>rate law</b> expresses the rate as a function of reactant concentrations; it is found <b>only by experiment</b> and cannot in general be deduced from the balanced equation. For aA + bB → products:")
N.eqn("$\\mathrm{rate} = k\\,[A]^{x}\\,[B]^{y}$", 13)
N.bullets(["<b>k</b> = rate constant (specific rate): the rate when every concentration is unity; it depends on temperature (and catalyst) but not on concentration.",
           "x and y are the <b>orders</b> with respect to A and B; the <b>overall order</b> is x + y. They need not equal the stoichiometric coefficients (they do only when the reaction is a single elementary step).",
           "The order may be an integer, zero or a fraction, e.g. the pyrolysis CH₃CHO → CH₄ + CO has rate = k[CH₃CHO]<sup>3/2</sup>.",
           "<b>Units of k</b> for order n: (mol dm⁻³)<sup>1−n</sup> time⁻¹.  Zero order: mol dm⁻³ s⁻¹;  first order: s⁻¹;  second order: mol⁻¹ dm³ s⁻¹;  third order: mol⁻² dm⁶ s⁻¹."])
N.box("key", "Key points about order", ["Order is an experimental quantity; it can be 0, a whole number or a fraction.", "Zero order: rate independent of the concentration. First order: doubling [A] doubles the rate. Second order: doubling [A] quadruples it.",
      "2H₂O₂ → 2H₂O + O₂ has rate = k[H₂O₂] – first order although the equation shows 2 molecules."])
N.example("Problem 6.2 and 6.6 – finding exponents from data", ["Problem 6.2 (rate = k[A]ˣ[B]ʸ): the experimental data fix x and y, e.g. the book obtains rate = k[A][B]² for the reaction studied.", "Problem 6.6: A + B → P. When [A] is tripled and [B] doubled the rate rises 6-fold: 6 = 3ˣ·2ʸ. Doubling [A] alone doubles the rate, so x = 1; then 6 = 3 × 2ʸ, 2 = 2ʸ and y = 1."], "rate = k[A][B]: first order in each, second order overall")
N.example("Problem 6.3 – 2NOBr → 2NO + Br₂, rate = k[NOBr]²; rate = 6.5 × 10⁻⁶ at [NOBr] = 2 × 10⁻³ M", ["k = rate/[NOBr]² = 6.5 × 10⁻⁶ / (2 × 10⁻³)²"], "k = 1.625 mol⁻¹ L s⁻¹")
N.example("Problem 6.4 – 2NO + 2H₂ → N₂ + 2H₂O, rate = k[NO]²[H₂]", ["Order in NO = 2, in H₂ = 1; overall order = 3 (third order). Unit of k: mol⁻² dm⁶ s⁻¹."], "third order overall")
N.example("Problem 6.5 – A + B → P, rate = 3.6 × 10⁻² at [A] = 0.2, [B] = 0.1; first order in A, second in B", ["rate = k[A][B]², so k = 3.6 × 10⁻² / (0.2 × 0.1²) = 3.6 × 10⁻² / 2 × 10⁻³"], "k = 18 mol⁻² dm⁶ s⁻¹")
N.para("<i>Try this:</i> rate = k[A]²[B] with k = 6.25 mol⁻² dm⁶ s⁻¹, [A] = 1, [B] = 0.2 gives rate = 6.25 × 1 × 0.2 = 1.25 mol dm⁻³ s⁻¹.")

N.h1("3. Molecularity and Reaction Mechanism")
N.para("Most reactions occur in a sequence of simple steps called <b>elementary reactions</b>; the sequence is the <b>mechanism</b>. The <b>molecularity</b> of an elementary step is the number of reactant molecules (atoms or ions) that collide simultaneously to bring about that step: unimolecular (1), bimolecular (2), termolecular (3; rare because three-body collisions are improbable).")
N.table([["Order", "Molecularity"], ["Experimental; for the overall reaction", "Theoretical; for each elementary step"], ["May be 0, fractional or integer", "Always a whole number, 1, 2 or 3 (never 0 or fractional)"], ["Can be found only by experiment", "Found from the mechanism (number of species colliding)"], ["For a complex reaction may differ from stoichiometry", "Has no meaning for an overall complex reaction"], ["For an elementary reaction order = molecularity", "—"]], widths=[8.5, 8.5]); N.shade_header()
N.bullets(["<b>Rate-determining step (RDS):</b> the slowest elementary step; the overall rate cannot exceed its rate, so the rate law of the overall reaction is the rate law of the RDS.",
           "<b>Intermediate:</b> a species formed in one step and consumed in a later step; it does not appear in the overall equation.",
           "Example: 2NO₂Cl → 2NO₂ + Cl₂.  Step 1 (slow): NO₂Cl → NO₂ + Cl;  step 2 (fast): NO₂Cl + Cl → NO₂ + Cl₂.  Cl is the intermediate; rate = k[NO₂Cl] – first order although two molecules appear in the equation."])
N.example("Problem 6.7 – NO₂ + F₂ → NO₂F + F (slow); F + NO₂ → NO₂F (fast)", ["Overall: 2NO₂ + F₂ → 2NO₂F.  The RDS is bimolecular: rate = k[NO₂][F₂].  The intermediate is the fluorine atom F."], "rate = k[NO₂][F₂]; intermediate = F")

N.h1("4. Integrated Rate Laws")
N.h2("4.1 First-order reactions")
N.derivation("Integrated rate law for a first-order reaction A → products", ["rate = −d[A]/dt = k[A];  rearranging, d[A]/[A] = −k dt.", "Integrate between t = 0 ([A] = [A]₀) and time t ([A] = [A]ₜ):", ('eq', "$\\int_{[A]_0}^{[A]_t}\\dfrac{d[A]}{[A]} = -k\\int_0^t dt\\;\\Rightarrow\\;\\ln\\dfrac{[A]_t}{[A]_0} = -kt$"), "Hence in common logarithms:", ('eq', "$k = \\dfrac{2.303}{t}\\log_{10}\\dfrac{[A]_0}{[A]_t}\\qquad [A]_t = [A]_0\\,e^{-kt}$"), "If a is the initial concentration and x has reacted in time t:  k = (2.303/t) log₁₀ a/(a − x).  Unit of k: time⁻¹."])
N.derivation("Half life of a first-order reaction", ["Half life t½ is the time for the concentration to fall to half its initial value: [A]ₜ = [A]₀/2 at t = t½.", ('eq', "$t_{1/2} = \\dfrac{2.303}{k}\\log_{10}2 = \\dfrac{0.693}{k}$"), "t½ is independent of the initial concentration: the time to go from 100 % to 50 % equals that from 50 % to 25 %, etc. (see figure below). After n half lives the fraction left = (1/2)<sup>n</sup>."])
N.figure(fig["orders"], 16, "Concentration–time, rate–concentration and logarithmic plots for zero- and first-order reactions.")
N.bullets(["<b>Graphs of first order:</b> rate vs [A] is a straight line through the origin (slope k); log₁₀[A]ₜ vs t is a straight line with slope −k/2.303 and intercept log[A]₀; log([A]₀/[A]ₜ) vs t is a line through the origin with slope k/2.303. (A plot of ln[A]ₜ vs t has slope −k.)"])
N.derivation("First-order reaction in terms of pressure: A(g) → B(g) + C(g)", ["Let the initial pressure be Pᵢ (only A) and the total pressure at time t be P; let A have decreased by p.", "pA = Pᵢ − p,  pB = pC = p, so P = Pᵢ − p + 2p = Pᵢ + p, giving p = P − Pᵢ and pA = 2Pᵢ − P.", "Pressure is proportional to concentration, therefore:", ('eq', "$k = \\dfrac{2.303}{t}\\log_{10}\\dfrac{P_i}{2P_i - P}$")])
N.example("Problem 6.8 – t½ = 990 s, [A]₀ = 0.08 mol dm⁻³; find [A] after 35 min", ["k = 0.693/990 = 7 × 10⁻⁴ s⁻¹;  t = 35 × 60 = 2100 s", "log([A]₀/[A]ₜ) = kt/2.303 = 7 × 10⁻⁴ × 2100/2.303 = 0.6383 ⇒ [A]₀/[A]ₜ = 4.35", "[A]ₜ = 0.08/4.35"], "[A]ₜ = 0.0184 mol dm⁻³")
N.example("Problem 6.9 – 60 % decomposes in 45 min; find t½", ["k = (2.303/45) log(100/40) = 0.0204 min⁻¹", "t½ = 0.693/k = 0.693/0.0204"], "t½ ≈ 34 min")
N.example("Problem 6.10 – SO₂Cl₂(g) → SO₂ + Cl₂: Pᵢ = 0.5 bar, P = 0.6 bar at t = 100 s", ["k = (2.303/t) log[Pᵢ/(2Pᵢ − P)] = (2.303/100) log(0.5/0.4)", "(The book prints log 0.4/0.5 inverted; the working must be log 0.5/0.4 = 0.0969.)"], "k = 2.23 × 10⁻³ s⁻¹")
N.para("<i>Try this:</i> for t½ = 0.5 min, k = 0.693/0.5 = 1.386 min⁻¹; time for 80 % completion (20 % left) = (2.303/1.386) log 5 = 1.16 min ≈ 70 s; fraction decomposed in 55 s = 1 − e<sup>−1.386×55/60</sup> ≈ 72 %.")
N.h2("4.2 Zero-order reactions")
N.derivation("Integrated rate law for a zero-order reaction", ["rate = −d[A]/dt = k[A]⁰ = k; hence d[A] = −k dt.", "Integrating: [A]ₜ − [A]₀ = −kt, i.e.", ('eq', "$[A]_t = -kt + [A]_0$"), "At t = t½, [A] = [A]₀/2 so t½ = [A]₀/2k: the half life is directly proportional to the initial concentration (unlike first order). Unit of k: mol dm⁻³ time⁻¹."])
N.para("The plot of [A]ₜ against t is a straight line with slope −k and intercept [A]₀, and rate vs [A] is a horizontal line. Examples (heterogeneous reactions on a catalyst surface that is saturated): decomposition of NH₃ on hot platinum, N₂O on hot platinum, PH₃ on hot tungsten.")
N.table([["Property", "Zero order", "First order"], ["Rate law", "rate = k", "rate = k[A]"], ["Integrated law", "[A]ₜ = [A]₀ − kt", "ln[A]ₜ = ln[A]₀ − kt"], ["Half life", "[A]₀/2k", "0.693/k"], ["Unit of k", "mol dm⁻³ s⁻¹", "s⁻¹"], ["Linear plot", "[A] vs t", "log[A] vs t"]], widths=[4, 6.5, 6.5]); N.shade_header()
N.h2("4.3 Pseudo-first-order reactions")
N.para("A reaction that is really of higher order but behaves as first order because all reactants except one are in large excess (their concentrations stay practically constant) is <b>pseudo-first order</b>. <b>Hydrolysis of ethyl acetate:</b> CH₃COOC₂H₅ + H₂O → CH₃COOH + C₂H₅OH. The true rate = k′[ester][H₂O], but water is present in large excess so [H₂O] is constant: rate = k[ester] with k = k′[H₂O]. <b>Inversion of cane sugar</b> (sucrose + H₂O → glucose + fructose, acid catalysed) is also pseudo-first order.")

N.h1("5. Temperature and Rate: Collision Theory")
N.para("Reaction rate roughly doubles for a 10 K rise near room temperature. Collision theory (Arrhenius, Eyring, Polanyi) explains this: for molecules to react they must (i) <b>collide</b>, (ii) with a <b>sufficient energy</b> – at least the threshold or activation energy – and (iii) with the proper <b>orientation</b>. Only a very small fraction of collisions is effective, so not every collision leads to reaction.")
N.bullets(["<b>Activation energy (Ea):</b> the minimum extra energy that the reactant molecules must acquire (above their average energy) to form the activated complex and so be converted to products.",
           "<b>Activated complex (transition state):</b> an unstable, high-energy arrangement lying at the top of the potential-energy barrier, in which old bonds are partly broken and new ones partly formed; it decomposes to products or falls back to reactants.",
           "Fraction of molecules with energy ≥ Ea is f = e<sup>−Ea/RT</sup>; for Ea = 75 kJ mol⁻¹ at 298 K f ≈ 7 × 10⁻¹⁴.",
           "Maxwell–Boltzmann distribution: raising T shifts the peak to higher energy, flattens the curve and greatly increases the area beyond Ea, so many more molecules can react (rate rises)."])
N.figure(fig["profile"], 16, "Potential-energy barrier with and without a catalyst; distribution of kinetic energies at T₁ and T₂.")
N.h2("5.1 Arrhenius equation")
N.eqn("$k = A\\,e^{-E_a/RT}$", 13)
N.para("A is the <b>frequency (pre-exponential) factor</b> – the collision frequency with the proper-orientation requirement, having the same unit as k; Ea is the activation energy; R = 8.314 J K⁻¹ mol⁻¹; T is the absolute temperature. Taking logarithms: <b>log₁₀k = log₁₀A − Ea/(2.303RT)</b>, so a plot of log k against 1/T is a straight line with slope −Ea/2.303R and intercept log A. A high Ea means a small k and a strong dependence of k on T.")
N.derivation("Two-temperature form of the Arrhenius equation", ["At T₁:  log k₁ = log A − Ea/(2.303RT₁);   at T₂:  log k₂ = log A − Ea/(2.303RT₂).", "Subtracting:", ('eq', "$\\log_{10}\\dfrac{k_2}{k_1} = \\dfrac{E_a}{2.303R}\\left(\\dfrac{T_2 - T_1}{T_1 T_2}\\right)$")])
N.figure(fig["arrhenius"], 15.5, "Arrhenius plot and the temperature relations.")
N.example("Problem 6.12 – k = 0.045 s⁻¹ at 293 K and 0.6 s⁻¹ at 313 K; find Ea", ["log(0.6/0.045) = 1.125 = Ea × 20/(2.303 × 8.314 × 293 × 313)", "Ea = 1.125 × 2.303 × 8.314 × 293 × 313/20 = 98.8 × 10³ J"], "Ea = 98.8 kJ mol⁻¹")
N.example("Problem 6.13 – Ea = 240 kJ mol⁻¹, A = 1.6 × 10¹³ s⁻¹; k at 600 K", ["log k = log A − Ea/(2.303RT) = 13.204 − 240000/(2.303 × 8.314 × 600) = 13.204 − 20.89 = −7.686", "k = antilog(−7.686)"], "k ≈ 2.06 × 10⁻⁸ s⁻¹")
N.example("Problem 6.14 – t½ = 900 min at 820 K; Ea = 250 kJ mol⁻¹; find t½ at 720 K", ["k ∝ 1/t½ so t½(720)/t½(820) = k(820)/k(720); log ratio = (250000/2.303 × 8.314)(100/(820 × 720)) = 2.211", "ratio = 162.7"], "t½ = 900 × 162.7 = 1.464 × 10⁵ min")

N.h1("6. Effect of a Catalyst")
N.para("A <b>catalyst</b> speeds up a reaction without being consumed. It provides an alternative path with a lower activation energy (Fig. 6.10), so a larger fraction of molecules has the needed energy. It lowers Ea of the forward and the reverse reactions equally, so it changes neither ΔH nor the equilibrium position – it only reaches equilibrium sooner. Example: for 2H₂O₂ → 2H₂O + O₂ Ea falls from 76 kJ mol⁻¹ (uncatalysed) to 57 kJ mol⁻¹ with I⁻ ions (and to about 8 kJ mol⁻¹ with the enzyme catalase).")
N.box("exam", "Board focus", ["Derive first-order integrated law, t½ = 0.693/k, pressure form, zero-order law; difference between order and molecularity; Arrhenius equation with graphs; effect of a catalyst with energy diagram; numericals on k, t½ and Ea."])

N.h1("Exercise – Answers")
N.table([["Q", "Answer"], ["1", "i-b (rate = k[A][B]: doubling [A] alone doubles it);  ii-c (unit mol dm⁻³ s⁻¹ ⇒ zero order);  iii-b (k in s⁻¹ ⇒ first order);  iv-d (t₉₉.₉ = 3 t₉₀);  v-a (slope of ln[A]ₜ vs t = −k);  vi-d (0.8 → 0.2 is two half lives, so t½ = 6 h);  vii-b (ClO₂ is the intermediate);  viii-c (bimolecular, second order);  ix-a (k depends on temperature only);  x-c (endothermic: Ef > Er)"],
         ["2 i", "−d[N₂]/dt = −(1/3)d[H₂]/dt = +(1/2)d[NH₃]/dt"], ["2 ii", "(a) rate falls to 1/5; (b) rate becomes 2 × 2 = 4 times"], ["2 iii", "No fixed relation: exponents come from experiment; they equal the coefficients only for an elementary one-step reaction"], ["2 iv–v", "Only collisions with energy ≥ Ea and proper orientation are effective; Ea is the minimum energy above the average that reactants need (section 5)"],
         ["2 vi", "Zero order: mol dm⁻³ s⁻¹; second order: mol⁻¹ dm³ s⁻¹; k of first order in s⁻¹"], ["2 vii–x", "Arrhenius equation k = Ae<sup>−Ea/RT</sup> with terms explained in 5.1; the RDS is the slowest step; first order k = 0.693/t½, zero order k = [A]₀/2t½; t½ of first order is independent of [A]₀, of zero order proportional to [A]₀"],
         ["3", "i: slope of tangent to the c–t curve; ii: table in section 3; iii: overall Cl₂ + 2NO → 2NOCl; intermediate NOCl₂; both steps bimolecular; iv: section 4.1; v: [A] vs t line of slope −k; vi: section 4.3; vii: collision, energy ≥ Ea, orientation; viii: section 6; ix: section 5.1 (higher T or lower Ea gives larger k); x–xvi: derivations and graphs in sections 4–6"],
         ["3 xvii", "Doubling [A] doubles the rate (first order in A); ×4 [B] gives ×4 rate (first order in B): rate = k[A][B], k = 0.15/(0.3 × 0.05) = 10 M⁻¹ s⁻¹"],
         ["4 i", "k = (2.303/38) log(20/8) = 0.0241 min⁻¹; t½ = 28.7 min"], ["4 ii", "k = 0.693/(1.7 × 60) = 6.79 × 10⁻³ min⁻¹; t = (2.303/k) log(100/80) = 32.9 min"], ["4 iii", "log(k₂/k₁) = (104000/2.303 × 8.314)(5/298 × 303) = 0.2999 ⇒ k₂ = 7.4 × 10⁻⁵ s⁻¹"], ["4 iv", "log 2 = (Ea/2.303 × 8.314)(10/303 × 313) ⇒ Ea = 54.66 kJ mol⁻¹"],
         ["4 v", "A = k/e<sup>−Ea/RT</sup> at 773 K = 1.6 × 10³/(1.64 × 10⁻⁴) ≈ 9.7 × 10⁶ M⁻¹ s⁻¹"], ["4 vi", "t = (2.303/k) log(100/0.1) = 3 × 2.303/k for 99.9 %, and 2.303/k × 1 for 90 % ⇒ ratio 3"], ["4 vii", "k = (2.303/40) log(100/70) = 8.92 × 10⁻³ min⁻¹; t½ = 77.7 min"],
         ["4 viii", "slope = −Ea/2.303R = −1.25 × 10⁴ K (the book's ‘1.25 × 10⁴ T’ is a misprint for 1.25 × 10⁴/T); Ea = 1.25 × 10⁴ × 2.303 × 8.314 = 239.3 kJ mol⁻¹"], ["4 ix", "fraction = e<sup>−Ea/RT</sup> = e<sup>−50000/(8.314 × 300)</sup> = 2 × 10⁻⁹"],
         ["Act. 1–2", "Measure [A] (or pressure) at intervals; plot [A] vs t (straight ⇒ zero) or log[A] vs t (straight ⇒ first). For the second: the reaction with the larger Ea shows the larger ratio k(T₂)/k(T₁), because log(k₂/k₁) is proportional to Ea"]], widths=[2.4, 14.6])
N.shade_header()
N.h1("Quick Revision")
N.table([["Item", "Relation"], ["Rate", "−(1/a)d[A]/dt = (1/c)d[C]/dt;  rate = k[A]ˣ[B]ʸ"], ["First order", "k = (2.303/t) log[A]₀/[A]ₜ;  t½ = 0.693/k;  gas: k = (2.303/t) log Pᵢ/(2Pᵢ − P)"], ["Zero order", "[A]ₜ = [A]₀ − kt;  t½ = [A]₀/2k"], ["Arrhenius", "k = Ae<sup>−Ea/RT</sup>;  log(k₂/k₁) = (Ea/2.303R)(T₂ − T₁)/(T₁T₂)"], ["Catalyst", "lowers Ea only; ΔH and K unchanged"]], widths=[4, 13]); N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Unit of k for a first-order reaction", ["mol dm⁻³ s⁻¹", "s⁻¹", "mol⁻¹ dm³ s⁻¹", "mol² dm⁻⁶ s⁻¹"], "b"), ("Half life of a first-order reaction", ["depends on [A]₀", "is 0.693/k", "is [A]₀/2k", "doubles each time"], "b"), ("Molecularity cannot be", ["1", "2", "3", "0"], "d"), ("A plot of log[A] vs t for first order has slope", ["−k", "k/2.303", "−k/2.303", "k"], "c"),
        ("A catalyst increases rate by", ["raising T", "lowering Ea", "raising ΔH", "shifting equilibrium"], "b"), ("Rate = k[A]²[B]: doubling both [A] and [B] raises the rate by", ["4", "6", "8", "2"], "c"), ("Ea = 0 would mean k equals", ["0", "A", "∞", "1"], "b"), ("Slope of log k vs 1/T is", ["−Ea/R", "−Ea/2.303R", "Ea/2.303R", "−A"], "b"),
        ("Half life of a zero-order reaction is", ["0.693/k", "[A]₀/2k", "independent of [A]₀", "2k/[A]₀"], "b"), ("Hydrolysis of ethyl acetate with excess water is", ["zero order", "pseudo-first order", "third order", "second order"], "b")])
N.answer_key()
N.coverage(["Rate law", "Molecularity", "Integrated rate law", "half life", "Arrhenius", "Activation energy", "Pseudo", "catalyst", "Rate-determining step", "Activated complex", "Zero-order",
            "Problem 6.1", "Problem 6.2", "Problem 6.3", "Problem 6.4", "Problem 6.5", "Problem 6.6", "Problem 6.7", "Problem 6.8", "Problem 6.9", "Problem 6.10", "Problem 6.12", "Problem 6.13", "Problem 6.14"])
out = os.path.join(ROOT, "NOTES", "C12_Ch06_Chemical_Kinetics", "C12_Ch06_Chemical_Kinetics_Notes.docx")
print(N.save(out, "Chemical Kinetics – Notes"))
