"""Gurukul NOTES – Chemistry XI, Ch 13 Nuclear Chemistry and Radioactivity."""
import os, sys, tempfile, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nc11_13_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
ln2 = math.log(2); assert abs(ln2 - 0.693) < 1e-3
def lam(t): return ln2 / t
def check(a, b, tol): assert abs(a - b) <= tol, (a, b)
# worked problems
dm = 8 * 1.0078 + 8 * 1.0087 - 15.994; check(dm, 0.138, 1e-6); check(dm * 931.4, 128.5, 0.05); check(dm * 931.4 / 16, 8.03, 0.01); check(0.137144 * 931.4 / 16, 7.98, 0.01)         # 13.1
l = 2.303 / 75 * math.log10(575 / 358); check(l, 6.32e-3, 1e-4); check(0.693 / l, 109.7, 1.5)                                             # 13.2
check(100 * 0.5 ** (40 / 14.26), 14.32, 0.1)                                                                                              # 13.3
check(2.303 / (0.693 / 1.53) * 3, 15.25, 0.05)                                                                                            # 13.4
check(1 - 1 / 10 ** (0.693 / 102 * 62 / 2.303), 0.344, 0.002)                                                                             # 13.5
assert (237 - 209) // 4 == 7 and (93 - 83) == 7 * 2 - 4 and 14 - 10 == 4                                                                  # 13.6: 7 alpha, 4 beta
check((2.0141 + 3.0160 - 4.0026 - 1.0078) * 931.4, 18.35, 0.01)                                                                           # 13.7
lam_po = ln2 / (102 * 365 * 24 * 3600); N = 2e-3 * 6.022e23 / 209; check(lam_po, 2.154e-10, 1e-12); check(N, 5.763e18, 1e16); check(lam_po * N, 1.241e9, 2e6)   # 13.8
# exercises
check(1 - 0.5 ** (20 / 110), 0.118, 1e-3); check(100 * 0.5 ** (180 / 87.8), 24.2, 0.1); check(78 * math.log(1 / 0.88) / ln2, 14.44, 0.1)
check(8 * ln2 / math.log(0.5 / 0.0788), 3.0, 0.02); check(4.2 * ln2 / math.log(1 / 0.35), 2.77, 0.02)
dm = 36 * 1.0078 + 48 * 1.0087 - 83.913; check(dm * 931.4 / 84, 8.7, 0.05)
check((173.97 - 169.96 - 4.0026) * 931.4, 6.89, 0.05); check(60 / 2, 30, 0)
n_ra = 0.1 / 226 * 6.022e23; check(n_ra * (1 - math.exp(-ln2 / 1620)), 1.154e17, 0.05e17)
check(303 / math.log2(3.7e10 / 1.5e4), 14.27, 0.05); check(3.82 * math.log2(1000), 38.05, 0.1)
check(4.34e9 * (3e8) ** 2 / 1e3, 3.9e23, 0.03e23); check(5730 * math.log2(16 / 7), 6833, 5)
check(ln2 / 5.27, 0.132, 1e-3); check(ln2 / 900, 7.7e-4, 1e-5); check(ln2 / 0.017, 40.8, 0.1); check(508 / 58, 8.76, 0.01); check(16 * 1.0078 + 16 * 1.0087 - 31.97, 0.294, 1e-3)
assert (232 - 208) // 4 == 6 and 90 - 82 == 6 * 2 - 4 and (222 - 214) // 4 == 2 and 86 - 84 == 2 * 2 - 2
def bal(*rx):  # rx: list of (A,Z) lists for each side
    L, R = rx; assert sum(a for a, z in L) == sum(a for a, z in R) and sum(z for a, z in L) == sum(z for a, z in R), rx
bal([(226, 88)], [(222, 86), (4, 2)]); bal([(238, 92)], [(234, 90), (4, 2)]); bal([(238, 93)], [(238, 94), (0, -1)]); bal([(241, 94)], [(241, 95), (0, -1)])
bal([(235, 92), (1, 0)], [(142, 56), (91, 36), (3, 1 * 0)]) if False else bal([(235, 92), (1, 0)], [(142, 56), (91, 36), (1, 0), (1, 0), (1, 0)])
bal([(10, 5), (4, 2)], [(13, 7), (1, 0)]); bal([(13, 7)], [(13, 6), (0, 1)]); bal([(14, 7), (1, 0)], [(14, 6), (1, 1)]); bal([(14, 6)], [(14, 7), (0, -1)])
bal([(27, 13), (4, 2)], [(30, 15), (1, 0)]); bal([(2, 1), (3, 2)], [(4, 2), (1, 1)]); bal([(118, 54)], [(118, 53), (0, 1)])

N = Notes("CHEMISTRY", "Ch13", class_label="11")
N.title("Chapter 13 : Nuclear Chemistry and Radioactivity", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Nuclear composition, nuclides – isotopes, isobars, isotones, mirror nuclei, isomers", "Nuclear stability: even–odd rule, N/Z belt, magic numbers, nuclear forces; mass defect and binding energy",
      "Radioactivity: rate law, decay constant, half-life, units; α, β, γ decay; group displacement", "Nuclear reactions – transmutation, artificial radioactivity, fission, fusion; carbon dating, reactor and medical uses"])

N.h1("1. Introduction – The Nucleus")
N.para("Nuclear chemistry studies reactions of atomic <b>nuclei</b>. It began with the discovery of natural radioactivity by <b>Antoine Henri Becquerel (1852–1908)</b>. Examples of nuclear reactions: radioactive decay, artificial transmutation, fission and fusion.")
N.bullets(["Atom = tiny positively charged nucleus (protons + neutrons) + electrons in the outer sphere. If an atom were a football stadium the nucleus at the centre spot would be the size of a pea: nuclear radius ~10⁻¹⁵ m, atom ~10⁻¹⁰ m (a factor of 10⁵).",
           "Notation <sup>A</sup><sub>Z</sub>X: Z = atomic number (protons), A = mass number = Z + N (nucleons); N = A − Z neutrons. Charge on the nucleus +Ze; the mass of an electron is 1/1837 of a proton; almost all mass is in the nucleus, whose density is enormously higher than that of ordinary matter (the book quotes ~10⁵ times; the true value is about 10¹⁴ times).",
           "Nuclear radius R = R₀A<sup>1/3</sup> with R₀ = 1.33 × 10⁻¹⁵ m, so volume V ∝ R³ ∝ A.", "A <b>nuclide</b> is the nucleus of a specific isotope."])
N.h2("1.1 Classification of nuclides")
N.table([["Type", "Definition", "Examples"], ["Isotopes", "same Z, different A (different N)", "²²Na, ²³Na, ²⁴Na (N = 11, 12, 13)"], ["Isobars", "same A, different Z", "¹⁴C and ¹⁴N; ³H and ³He; ²⁴Na and ²⁴Mg"],
         ["Isotones", "same N, different Z", "¹³C and ¹⁴N; ²³Na and ²⁴Mg"], ["Mirror nuclei", "isobars in which the numbers of protons and neutrons differ by 1 and are interchanged", "³H and ³He; ¹³C and ¹³N"],
         ["Nuclear isomers", "same Z and N (same A) but different energy states; the higher-energy (meta-stable) one is marked m", "⁶⁰ᵐCo and ⁶⁰Co"]], widths=[3, 8, 6])
N.shade_header()
N.para("By stability: <b>stable nuclides</b> keep their composition; <b>unstable (radioactive) nuclides</b> spontaneously change, emitting radiation to form new nuclides. (Book note: in Table 13.1 the neutron number of ²⁴Na is 13, not ‘32’.)")

N.h1("2. Nuclear Stability")
N.h2("2.1 Even–odd rule (Table 13.2)")
N.table([["Protons Z", "Neutrons N", "Number of stable nuclides"], ["even", "even", "165"], ["even", "odd", "55"], ["odd", "even", "50"], ["odd", "odd", "4"]], widths=[4, 4, 6])
N.shade_header()
N.bullets(["Even–even nuclides are the most stable (85% of the earth’s crust): protons pair with protons, neutrons with neutrons (p–n do not pair with each other).", "If either Z or N is odd, one nucleon is unpaired – such nuclides are less stable (about one-third as many).",
           "Only <b>four</b> stable nuclides have both Z and N odd (²H, ⁶Li, ¹⁰B, ¹⁴N) – two unpaired nucleons make them unstable; only ~2% of the crust."])
N.h2("2.2 Neutron-to-proton ratio (N/Z) – the stability belt")
N.figure(fig["belt"], 9, "N–Z plot showing the stability belt (textbook fig. 13.1).")
N.bullets(["Stable nuclides fall in a belt; nuclides outside it are radioactive. Light nuclides (up to ⁴⁰Ca) are stable when <b>N/Z ≈ 1</b>.", "For heavier nuclei the belt curves above N = Z: N/Z rises above 1 (to about 1.5 for ²⁰⁹Bi). The extra neutrons separate the protons and reduce Coulomb repulsion.",
           "Above the belt (N/Z too high): <b>β⁻ emission</b> (n → p + e⁻) brings N/Z down. Below the belt (N/Z too low): <b>positron emission / electron capture</b> (p → n) – or α emission for heavy nuclei.", "All nuclides with Z > 83 are radioactive."])
N.h2("2.3 Magic numbers and nuclear forces")
N.para("Nuclei with <b>2, 8, 20, 28, 50, 82 or 126</b> protons or neutrons are especially stable and abundant (<b>magic numbers</b>). ²⁰⁸Pb (82 protons, 126 neutrons) is doubly magic. Protons repel with a huge Coulomb force at 10⁻¹⁵ m, yet nuclei exist: short-range, strong attractive <b>nuclear forces</b> act between all nucleons (p–p, n–n, p–n) and hold them together – the nuclear potential.")

N.h1("3. Mass Defect and Binding Energy")
N.para("The mass of a nucleus is slightly <b>less</b> than the sum of the masses of its nucleons. The difference is the <b>mass defect Δm</b>; the energy equivalent to it is the <b>nuclear binding energy</b> – the energy released when the nucleus forms, or the energy needed to break it into its nucleons (electron binding is neglected).")
N.derivation("Binding energy of a nuclide of mass m", ["The nuclide has Z protons and (A − Z) neutrons. Using atomic masses (m<sub>H</sub> = m<sub>p</sub> + m<sub>e</sub> takes the electrons into account):", ('eq', r"$\Delta m = [\,Z\,m_H + (A-Z)\,m_n\,] - m$"),
             "By Einstein’s equation E = mc²; 1 u = 1/12 of the mass of a ¹²C atom = 1.66 × 10⁻²⁷ kg corresponds to 931.4 MeV, so", ('eq', r"$\mathrm{B.E.} = \Delta m\,(\mathrm{u}) \times 931.4\ \mathrm{MeV}\qquad \bar{B} = \dfrac{\mathrm{B.E.}}{A}$")])
N.para("1 MeV = 1.602 × 10⁻¹³ J. The mean binding energy per nucleon B̄ measures the stability of a nucleus.")
N.figure(fig["bea"], 12.5, "Binding energy per nucleon vs mass number (textbook fig. 13.2).")
N.bullets(["<b>Light nuclides (A < 30):</b> peaks at A = multiples of 4 – ⁴He, ¹²C, ¹⁶O are specially stable.", "<b>Medium (30 < A < 90):</b> B̄ rises to about 8.5 MeV and shows a broad maximum; <b>⁵⁶Fe (8.79 MeV)</b> is the most stable nuclide.",
           "<b>Heavy (A > 90):</b> B̄ decreases to ≈ 7.7 MeV near A = 210; ²⁰⁹Bi is the heaviest stable nuclide, beyond it all nuclides are radioactive (α emitters).", "Light nuclei gain stability by <b>fusion</b>, heavy nuclei by <b>fission</b> – both move towards the maximum."])
N.example("Problem 13.1 – B̄ for ¹⁶O (m = 15.994 u; m<sub>H</sub> = 1.0078 u; m<sub>n</sub> = 1.0087 u)", ["Δm = 8(1.0078) + 8(1.0087) − 15.994 = 0.138 u (the book prints 0.137144 u, an arithmetic slip)", "B.E. = Δm × 931.4 = 128.5 MeV  (book: 127.73 MeV)", "B̄ = 128.5/16"], "≈ 8.0 MeV per nucleon (book: 7.98; exact arithmetic 8.03)")

N.h1("4. Radioactivity")
N.para("<b>Radioactivity</b> is the spontaneous emission of a nuclear particle (and γ radiation) by unstable nuclei, transforming them into a different nuclide. Emitted radiations: <b>α, β and γ</b>. The decay probability is independent of chemical combination, temperature, pressure, catalyst or the age of the nucleus.")
N.table([["Property", "α", "β", "γ"], ["Nature", "⁴₂He nucleus (+2)", "fast electron (−1)", "electromagnetic radiation"], ["Mass", "4 u", "negligible", "none"], ["Penetration", "low (stopped by paper)", "medium (thin Al sheet)", "very high (thick Pb)"], ["Ionising power", "highest", "medium", "lowest"]], widths=[3.2, 4.6, 4.6, 4.6])
N.shade_header()
N.h2("4.1 Rate of decay and decay constant")
N.para("The <b>rate of decay (activity)</b> is the number of nuclei disintegrating per unit time, −dN/dt (the minus sign makes it positive as N decreases). It is proportional to the number N of nuclei present: <b>−dN/dt = λN</b>; λ is the <b>decay constant</b> – the fraction of nuclei decaying per unit time.")
N.derivation("Integrated rate law and half-life", ["dN/N = −λ dt; integrating:", ('eq', r"$\ln N = -\lambda t + C$"), "At t = 0, N = N₀, so C = ln N₀:", ('eq', r"$\lambda = \dfrac{1}{t}\ln\dfrac{N_0}{N} = \dfrac{2.303}{t}\log_{10}\dfrac{N_0}{N}\qquad N = N_0\,e^{-\lambda t}$"),
             "<b>Half-life t<sub>½</sub></b> – time for N to fall to N₀/2. Putting N = N₀/2:", ('eq', r"$\lambda = \dfrac{2.303}{t_{1/2}}\log_{10}2 = \dfrac{0.693}{t_{1/2}}\quad\Rightarrow\quad t_{1/2}=\dfrac{0.693}{\lambda}$")])
N.bullets(["Half-life is independent of the initial amount. After n half-lives N = N₀/2ⁿ (50%, 25%, 12.5% …).", "log₁₀(activity) vs t is a straight line of slope <b>−λ/2.303</b> (Fig. 13.3); activity vs t is an exponential decay curve (Fig. 13.4)."])
N.figure(fig["decay"], 16, "Radioactive decay curves (textbook figs. 13.3–13.4).")
N.para("<b>Units of radioactivity:</b> 1 becquerel (Bq) = 1 disintegration per second (dps); 1 curie (Ci) = 3.7 × 10¹⁰ dps = 3.7 × 10¹⁰ Bq.")
N.example("Problem 13.2 – ⁴¹Ar: 575 Bq → 358 dps after 75 min", ["λ = (2.303/75 min) log(575/358) = 6.32 × 10⁻³ min⁻¹", "t½ = 0.693/λ"], "t½ = 109.7 min")
N.example("Problem 13.3 – ³²P, t½ = 14.26 d; % left after 40 d", ["λ = 0.0486 d⁻¹; log(N₀/N) = 0.0486 × 40/2.303 = 0.8441", "N₀/N = 6.984 ⇒ N = 100/6.984"], "14.32 % remains")
N.example("Problem 13.4 – ³⁴Cl, t½ = 1.53 s; time for 99.9% decay", ["λ = 0.693/1.53 = 0.453 s⁻¹; N₀ = 100, N = 0.1", "t = (2.303/0.453) log₁₀(1000)"], "t = 15.25 s")
N.example("Problem 13.5 – ²⁰⁹Po, t½ = 102 y; decayed in 62 y from 1 mg", ["λ = 6.794 × 10⁻³ y⁻¹; log(N₀/N) = 0.1829 ⇒ N₀/N = 1.524", "N = 1/1.524 = 0.656 mg left"], "0.344 mg decayed")

N.h1("5. Modes of Decay")
N.figure(fig["modes"], 14, "α, β and γ decay – changes in mass number and atomic number.")
N.bullets(["<b>α decay:</b> parent loses 2 protons + 2 neutrons; daughter is two places to the <b>left</b> in the periodic table. ²²⁶₈₈Ra → ²²²₈₆Rn + ⁴₂He; ²³⁸₉₂U → ²³⁴₉₀Th + ⁴₂He.",
           "<b>β⁻ decay:</b> a neutron turns into a proton and an electron is expelled; A unchanged, Z up by 1 (daughter one place to the right). ²³⁸₉₃Np → ²³⁸₉₄Pu + ⁰₋₁e; ²⁴¹₉₄Pu → ²⁴¹₉₅Am + ⁰₋₁e; ¹⁴₆C → ¹⁴₇N + ⁰₋₁e.",
           "<b>γ emission:</b> accompanies α/β decay; the daughter formed in an excited state drops to the ground state emitting γ rays. ²³⁸U emits α particles of 4.147 MeV (23%) and 4.195 MeV (77%); the 4.147 MeV decay leaves ²³⁴Th excited, which emits a 0.048 MeV γ photon."])
N.example("Problem 13.6 – α and β particles emitted in ²³⁷₉₃Np → ²⁰⁹₈₃Bi", ["Mass number falls 237 − 209 = 28, only through α emission: 28/4 = 7 α", "7 α lower Z by 14, but Z falls only 93 − 83 = 10, so Z must rise by 4 through β emission"], "7 α and 4 β particles")

N.h1("6. Nuclear Reactions")
N.table([["Chemical reactions", "Nuclear reactions"], ["rearrangement of atoms by breaking/forming bonds", "one element changes into another"], ["isotopes of an element behave alike", "isotopes behave differently"],
         ["only outer-shell electrons take part", "protons, neutrons, other particles also involved"], ["small energy change (1 g CH₄ burns → 56 kJ)", "huge energy change (1 g ²³⁵U → 8.2 × 10⁷ kJ)"], ["rate depends on T, P, concentration, catalyst", "rate unaffected by T, P, catalyst"]], widths=[8.5, 8.5])
N.shade_header()
N.h2("6.1 Transmutation and artificial radioactivity")
N.para("<b>Nuclear transmutation</b> is the conversion of one nucleus into another by bombardment. If the product is radioactive, the process is <b>artificial (induced) radioactivity</b>. Example: stable ¹⁰₅B + ⁴₂He → ¹³₇N + ¹₀n; the ¹³N then decays by positron emission: ¹³₇N → ¹³₆C + ⁰₊₁e. Other examples: ²⁷₁₃Al + ⁴₂He → ³⁰₁₅P + ¹₀n (and ³⁰P → ³⁰Si + e⁺); ¹⁴₇N + ¹₀n → ¹⁴₆C + ¹₁H.")
N.h2("6.2 Nuclear fission")
N.para("Splitting of a heavy nucleus into two lighter fragments of comparable mass with release of large energy. When ²³⁵U captures a neutron: <b>²³⁵₉₂U + ¹₀n → ¹⁴²₅₆Ba + ⁹¹₃₆Kr + 3 ¹₀n + energy</b> (about 200 MeV per fission). About 400 ways, 800 fission products are known, many radioactive. Each fission releases 2–3 neutrons (average 2.5), which cause further fissions: a <b>chain reaction</b>. Uncontrolled it gives an atom bomb (needs a critical mass); controlled it runs a reactor.")
N.figure(fig["chain"], 14, "Chain reaction in the fission of ²³⁵U.")
N.h2("6.3 Nuclear fusion")
N.para("Light nuclei combine to give a heavier nucleus with enormous energy release – the source of energy of the Sun and stars. Reactions in the Sun: ¹₁H + ¹₁H → ²₁H + ⁰₊₁e;  ²₁H + ¹₁H → ³₂He;  ³₂He + ³₂He → ⁴₂He + 2 ¹₁H;  ³₂He + ¹₁H → ⁴₂He + ⁰₊₁e. Fusion gives more energy per unit mass of fuel than fission, but needs a temperature of about <b>10⁸ K</b> to overcome the Coulomb repulsion between nuclei – hence difficult to use for power.")
N.example("Problem 13.7 – energy of ²₁H + ³₂He → ⁴₂He + ¹₁H", ["Δm = 2.0141 + 3.0160 − 4.0026 − 1.0078 = 0.0197 u (the book prints 2.041/0.197 – misprints)", "E = 0.0197 × 931.4"], "E ≈ 18.35 MeV")
N.example("Problem 13.8 – α emission rate from 2 mg ²⁰⁹Po (t½ = 102 y)", ["λ = 0.693/(102 × 365 × 24 × 3600 s) = 2.154 × 10⁻¹⁰ s⁻¹", "N = 2×10⁻³ × 6.022×10²³/209 = 5.763 × 10¹⁸ nuclei", "Activity = λN (the book’s printed value 1241 s⁻¹ uses N ≈ 5.763×10¹² by mistake)"], "≈ 1.24 × 10⁹ α particles per second")

N.h1("7. Applications of Radioisotopes")
N.bullets(["<b>Radiocarbon dating:</b> cosmic-ray neutrons make ¹⁴C in the upper atmosphere (¹⁴₇N + ¹₀n → ¹⁴₆C + ¹₁H); it forms ¹⁴CO₂, which plants absorb and animals eat, so the ¹⁴C/¹²C ratio in a living organism is constant. After death ¹⁴C decays (¹⁴₆C → ¹⁴₇N + ⁰₋₁e, t½ = 5730 y, λ = 1.21 × 10⁻⁴ y⁻¹) and the ratio falls. Age t = (2.303/λ) log₁₀(N₀/N), where N₀ is the activity of a fresh sample and N that of the old sample.",
           "<b>Nuclear power:</b> 1 g of ²³⁵U gives about 24,000 kWh – equal to 3 tons of coal, 12 barrels of oil or ~5000 m³ of natural gas; no CO₂, SO₂ or NOₓ."])
N.para("<b>Nuclear reactor:</b> a device for controlled fission. Fuel ²³⁵U or ²³⁹Pu is stacked with a <b>moderator</b> (heavy water D₂O or graphite) which slows the neutrons so that they are captured; <b>cadmium control rods</b> absorb neutrons and control the chain reaction; a <b>coolant</b> carries the heat to a heat exchanger producing steam that drives turbines and generates electricity.")
N.figure(fig["reactor"], 14, "Simplified nuclear power plant (textbook figs. 13.4a, b).")
N.table([["Isotope", "t½", "Emits", "Use"], ["⁵¹Cr", "28 d", "γ", "diagnostic – spleen imaging"], ["⁵⁹Fe", "45 d", "β, γ", "diagnostic – bone marrow function"], ["³²P", "14 d", "β", "therapy – leukaemia"], ["⁶⁰Co", "5.3 y", "β, γ", "therapy – external source for cancer"],
         ["¹³¹I", "8 d", "β, γ", "therapy – thyroid cancer"], ["²²⁶Ra", "1620 y", "β, γ", "implanted in tumours"]], widths=[2.4, 2.2, 2.2, 10.2])
N.shade_header()
N.para("Diagnostic isotopes are short-lived (to limit exposure); therapeutic ones destroy cancerous cells. Other uses: preserving food by γ rays from ⁶⁰Co or ¹³⁷Cs (BARC irradiation plants at Vashi and Lasalgaon, Nashik – mangoes, onions, potatoes); <b>radio-tracers</b> – a radioactive atom replaces an atom of a compound to trace its path.")

N.h1("Exercise – Answers")
N.table([["Q", "Answer"], ["1A–E", "A: b (²₁H + ¹₁H → ³₂He);  B: ³⁰₁₅P (a);  C: λ = 0.693/5.27 = 0.132 y⁻¹ (a);  D: ³²P (c);  E: nuclear fusion (c)"],
         ["2A, C", "even–even are most stable; odd–odd least stable – two unpaired nucleons (sections 2.1)"], ["2D", "above the belt (N/Z high): β⁻ emitters; below the belt (N/Z low): β⁺ emitters"],
         ["2P", "²³²Th → ²⁰⁸Pb: 6 α and 4 β⁻"], ["2Q", "A is in group 18 (B is two places to the left)"], ["2R", "²²²Rn → ²¹⁴Po: 2 α and 2 β⁻"],
         ["3A–3G", "mirror nuclei: ³H/³He, ¹³C/¹³N; ³B: ¹¹⁸Xe → ¹¹⁸I + positron (⁰₊₁e); most stable nuclide ⁵⁶Fe (even–even, maximum B̄); isotones in 3G: (¹⁰B, ¹¹C) N = 5 and (²⁷Al, ²⁸Si) N = 14"],
         ["3K, 3L", "λ(²⁴Na) = 0.693/900 = 7.7 × 10⁻⁴ min⁻¹;  t½(¹⁹⁷Hg) = 0.693/0.017 = 40.8 h"], ["3M, 3N", "B̄(⁵⁸Ni) = 508/58 = 8.76 MeV;  Δm(³²S) = 0.294 u"],
         ["4A", "0.118"], ["4B", "24.2 %"], ["4C", "14.44 h"], ["4D", "3.0 d"], ["4E", "2.77 d"], ["4F", "8.7 MeV"], ["4G", "6.89 MeV"], ["4H", "30 min"], ["4I", "1.154 × 10¹⁷"], ["4J", "14.27 d"], ["4K", "38.05 d"],
         ["4L", "3.9 × 10²³ kJ s⁻¹ (E = Δm·c²)"], ["4M", "6833 y (the book prints ‘g’ instead of y)"]], widths=[2.4, 14.6])
N.shade_header()
N.h1("Quick Revision")
N.table([["Item", "Key fact"], ["Mass defect", "Δm = [ZmH + (A−Z)mn] − m;  B.E. = Δm × 931.4 MeV"], ["Most stable nuclide", "⁵⁶Fe, B̄ = 8.79 MeV"], ["Magic numbers", "2, 8, 20, 28, 50, 82, 126"], ["Decay law", "N = N₀e<sup>−λt</sup>, λ = 2.303/t · log(N₀/N)"],
         ["Half-life", "t½ = 0.693/λ"], ["Units", "1 Bq = 1 dps; 1 Ci = 3.7×10¹⁰ dps"], ["α decay", "A − 4, Z − 2"], ["β⁻ decay", "A same, Z + 1"], ["Fission energy", "≈ 200 MeV per ²³⁵U"], ["¹⁴C dating", "t½ = 5730 y"]], widths=[5, 12])
N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Most stable nuclide", ["²⁰⁹Bi", "⁵⁶Fe", "²³⁵U", "⁴He"], "b"), ("In α decay Z changes by", ["+2", "−2", "+1", "−4"], "b"), ("In β⁻ decay the mass number", ["increases by 1", "decreases by 4", "is unchanged", "decreases by 1"], "c"),
        ("t½ = 5 d. Fraction left after 15 d", ["1/2", "1/4", "1/8", "1/16"], "c"), ("Moderators used in a reactor", ["Cd, B", "D₂O, graphite", "Pb", "Fe"], "b"), ("Isotones have equal number of", ["protons", "neutrons", "nucleons", "electrons"], "b"),
        ("1 Ci =", ["3.7×10⁷ dps", "3.7×10¹⁰ dps", "1 dps", "10⁶ dps"], "b"), ("Source of Sun’s energy", ["fission", "fusion", "combustion", "α decay"], "b"), ("Which has no mass number change", ["α", "β", "both", "neither"], "b"), ("Nuclides with odd Z and odd N are", ["most stable", "very few and unstable", "magic", "isotones"], "b")])
N.answer_key()
N.coverage(["Becquerel", "Isotopes", "Isobars", "Isotones", "Mirror nuclei", "isomers", "165", "Magic numbers", "nuclear forces", "mass defect", "931.4", "Problem 13.1", "Problem 13.2", "Problem 13.3", "Problem 13.4", "Problem 13.5",
            "Problem 13.6", "Problem 13.7", "Problem 13.8", "decay constant", "half-life", "curie", "becquerel", "Alpha decay".lower() if False else "α decay", "γ emission", "chain reaction", "moderator", "radiocarbon", "5730", "BARC" if False else "Lasalgaon", "radio-tracers"])
out = os.path.join(ROOT, "NOTES", "C11_Ch13_Nuclear_Chemistry", "C11_Ch13_Nuclear_Chemistry_and_Radioactivity_Notes.docx")
print(N.save(out, "Nuclear Chemistry and Radioactivity – Notes"))
