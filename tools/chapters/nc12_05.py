"""Gurukul NOTES – Chemistry XII, Ch 5 Electrochemistry."""
import os, sys, tempfile
from math import log10
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nc12_05_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
Fd = 96500
close = lambda x, y, tol: abs(x - y) <= tol
assert close(1000 * 2.428e-3 / 121.4, 0.02, 1e-6)                                               # try this AgNO3
assert close(223 * 0.05 / 1000, 0.01115, 1e-6)                                                  # 5.1
assert close(126.9 + 133.4 - 121.5, 138.8, 1e-9)                                                # 5.2
assert close(104 + 2 * 76.4, 256.8, 1e-9) and close(2 * 50.1 + 159.6, 259.8, 1e-9)               # 5.3
a = 16.5 / 390.7; assert close(a, 0.0422, 0.0001) and close(a * a * 0.01 / (1 - a), 1.85e-5, 0.02e-5)   # 5.4
cc = 0.00141 * 604; assert close(cc, 0.852, 0.001) and close(1000 * cc / 6530 / 0.001, 130, 0.6)  # 5.5
assert close(5 * 6000 / Fd * 0.5 * 63.5, 9.87, 0.01)                                            # 5.6
assert close(2.415 * Fd / (3 * 107.9), 720, 0.5)                                                # 5.7
assert 3 * 2 == 6                                                                               # 5.8
assert close(4.36 / 65.4 * 2 / 3 * 27, 1.2, 0.005)                                              # 5.9
assert close(0.936 - 0.0592 / 2 * log10(0.02 / 0.01 ** 2), 0.8679, 0.0005)                      # 5.10
assert close(-0.76 + 0.0592 / 2 * log10(0.02), -0.81, 0.005)                                    # 5.11
assert close(-2 * Fd * 0.267 / 1000, -51.53, 0.005) and close(10 ** (0.267 * 2 / 0.0592), 1.05e9, 0.01e9)   # 5.12
# exercises
assert close(0.216 / 0.4, 0.54, 1e-9)                                                           # 1 i
assert close(-2 * Fd * 0.57 / 1000, -110, 0.05)                                                 # 1 vii
assert close(0.0592 / 2 * log10(10), 0.0296, 1e-9)                                              # 1 v
assert close(0.8 * 3600 / Fd, 0.0298, 0.0002)                                                   # 3 iv
assert close(1.82 + 1.18, 3.00, 1e-9) and close(-0.25 + 1.66, 1.41, 1e-9) and close(1.50 + 2.37, 3.87, 1e-9)
assert close(1 / 1.602e-19, 6.24e18, 0.01e18)                                                   # 2 ix
assert close(2.4 / 63.5 * 2 * Fd / 3600, 2.03, 0.005)                                           # 4 iii
assert close(0.0592 * log10(1.2e6), 0.36, 0.001)                                                # 4 iv
assert close(0.76 - 0.0296 * log10(0.2 * 1.8 / 1.6 ** 2), 0.785, 0.001)                         # 4 v
assert close(0.02 - 0.0592 / 6 * log10(0.08 ** 3 / 0.1 ** 2), 0.0327, 0.0001)                   # 4 vi
assert -0.403 + 2.866 > 0 and -0.136 - 1.08 < 0 and -0.257 - 0.799 < 0                          # 4 xiv

N = Notes("CHEMISTRY", "Ch5", class_label="12")
N.title("Chapter 5 : Electrochemistry", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Electrolytic conduction; conductance, conductivity κ, molar conductivity Λ, Kohlrausch's law, degree of dissociation from Λ",
      "Electrolytic cells and Faraday's quantitative treatment; galvanic cells, salt bridge, cell notation, electrode potential, SHE, Nernst equation, ΔG° = −nFE° and K",
      "Commercial cells: dry cell, lead accumulator, NICAD, mercury cell, H₂–O₂ fuel cell; electrochemical series"])
N.h1("1. Electric Conduction")
N.para("<b>Electrochemistry</b> deals with the interconversion of chemical and electrical energy: in a dry cell chemical energy becomes electrical energy; in electrolysis (and electroplating, electro-refining, manufacture of NaOH, Cl₂, F₂) electrical energy drives a chemical change. It also deals with the conductance of electrolyte solutions, which gives information on the extent of ionisation (Chapter 3).")
N.table([["", "Metallic (electronic) conduction", "Electrolytic (ionic) conduction"], ["Carriers", "free electrons in the conduction band", "ions of molten electrolytes or aqueous solutions"], ["Matter transfer", "none", "matter is transferred; accompanied by chemical change"], ["Examples", "metals, graphite", "NaCl(l), aqueous KCl, acetic acid, NaOH, HCl"]], widths=[3, 7, 7]); N.shade_header()
N.para("<b>Conductivity tests:</b> sucrose and urea solutions conduct about as poorly as water – <b>non-electrolytes</b>; KCl, CH₃COOH, NaOH, HCl solutions conduct better than water – <b>electrolytes</b>. Strong electrolytes (ionic salts, strong acids/bases) are almost completely dissociated and give high conductivity; weak electrolytes (weak acids/bases) give low conductivity.")
N.h1("2. Conductance of Electrolytic Solutions")
N.bullets(["<b>Ohm's law:</b> R = V/I (unit Ω = V A⁻¹). <b>Conductance</b> G = 1/R, unit siemens S = Ω⁻¹.", "R = ρ(l/a), where ρ is the <b>resistivity</b> (resistance of unit length and unit cross-section). Hence G = κ(a/l), κ = G(l/a) = (1/R)(l/a) and κ = 1/ρ.",
           "<b>Conductivity (κ):</b> conductance of a unit cube (1 cm³ or 1 m³) of the solution; units S m⁻¹ or Ω⁻¹ cm⁻¹.", "<b>Molar conductivity (Λ)</b> (Kohlrausch, 1880): Λ = κ/c, i.e. the conductance of all the ions produced from one mole of electrolyte placed between two parallel electrodes 1 cm apart. SI unit S m² mol⁻¹; common unit Ω⁻¹ cm² mol⁻¹. 1 S m² mol⁻¹ = 10⁴ Ω⁻¹ cm² mol⁻¹."])
N.derivation("Relation between κ and Λ", ["Let V cm³ of solution contain 1 mol of electrolyte. Each cm³ has conductance κ, so the whole V cm³ has conductance κV = Λ.", "c mol L⁻¹ = c/1000 mol cm⁻³, hence V = 1000/c cm³ mol⁻¹.", ('eq', "$\\Lambda = \\kappa V = \\dfrac{1000\\,\\kappa}{c}$")])
N.example("Problem 5.1 – 0.05 M BaCl₂, Λ = 223 Ω⁻¹ cm² mol⁻¹", ["κ = Λc/1000 = 223 × 0.05/1000"], "κ = 0.01115 Ω⁻¹ cm⁻¹")
N.para("<i>Try this:</i> AgNO₃ with Λ = 121.4 and κ = 2.428 × 10⁻³: c = 1000κ/Λ = 0.020 M.")
N.h2("2.1 Variation with concentration")
N.bullets(["<b>Conductivity κ decreases on dilution:</b> although the degree of dissociation (total ions) increases, the number of ions per cm³ falls (e.g. 8 × 10¹⁸ ions cm⁻³ → 6.4 × 10¹⁸ when diluted tenfold – the book writes 6.8 × 10¹⁸ for 64 × 10²⁰/1000).",
           "<b>Molar conductivity Λ increases on dilution</b> because more ions arise from the one mole (greater dissociation, and weaker interionic attraction). <b>Strong electrolytes</b>: Λ rises slowly and linearly with √c: <b>Λ = Λ° − A√c</b>; Λ° (limiting molar conductivity, at zero concentration) is found by extrapolation. <b>Weak electrolytes</b>: Λ rises steeply on dilution and the curve is not linear, so Λ° cannot be extrapolated – use Kohlrausch's law."])
N.figure(fig["lambdac"], 15, "Variation of Λ with concentration; conductance relations (textbook fig. 5.1).")
N.h2("2.2 Kohlrausch's law of independent migration of ions")
N.box("def", "Kohlrausch's law", ["At infinite dilution each ion migrates independently of its co-ion and contributes a definite amount to the molar conductivity of the electrolyte, whatever the other ion is.   Λ° = ν₊λ°₊ + ν₋λ°₋  (ν = number of moles of each ion in the formula)."])
N.para("<b>Uses:</b> (i) Λ° of any electrolyte from the ionic conductivities: Λ°(KCl) = λ°(K⁺) + λ°(Cl⁻); Λ°[Ba(OH)₂] = λ°(Ba²⁺) + 2λ°(OH⁻). (ii) Λ° of a weak electrolyte from strong ones, e.g. acetic acid: <b>Λ°(CH₃COOH) = Λ°(HCl) + Λ°(CH₃COONa) − Λ°(NaCl)</b>. (iii) the degree of dissociation of a weak electrolyte: <b>α = Λ<sub>c</sub>/Λ°</b>, and K<sub>a</sub> = α²c/(1 − α) = cΛ<sub>c</sub>²/[Λ°(Λ° − Λ<sub>c</sub>)] (Ostwald's law).")
N.example("Problem 5.2 – Λ° of AgI from NaI 126.9, AgNO₃ 133.4, NaNO₃ 121.5", ["Λ°(AgI) = Λ°(NaI) + Λ°(AgNO₃) − Λ°(NaNO₃) = 126.9 + 133.4 − 121.5"], "Λ°(AgI) = 138.8 Ω⁻¹ cm² mol⁻¹")
N.example("Problem 5.3 – Λ° of CaCl₂ and Na₂SO₄ (λ°: Ca²⁺ 104, Cl⁻ 76.4, Na⁺ 50.1, SO₄²⁻ 159.6)", ["Λ°(CaCl₂) = 104 + 2 × 76.4;   Λ°(Na₂SO₄) = 2 × 50.1 + 159.6"], "256.8 and 259.8 Ω⁻¹ cm² mol⁻¹")
N.example("Problem 5.4 – 0.01 M acetic acid, Λ = 16.5, Λ° = 390.7", ["α = Λ/Λ° = 16.5/390.7 = 0.0422 (the book prints 16.6 in the working)", "K<sub>a</sub> = α²c/(1 − α) = (0.0422)² × 0.01/(1 − 0.0422)"], "α = 0.0422;  K<sub>a</sub> = 1.85 × 10⁻⁵")
N.para("<i>Try this:</i> Λ°(CH₂ClCOOH) = Λ°(HCl) + Λ°(CH₂ClCOOK) − Λ°(KCl) = 4.261 + 1.132 − 1.499 = 3.894 (same units).")
N.h2("2.3 Measurement of conductivity")
N.para("A <b>conductivity cell</b> has two platinum plates coated with platinum black (by electrolysis of chloroplatinic acid) dipped in the solution. A Wheatstone bridge with AC supply (AC prevents electrolysis and polarisation) is balanced at a null point C on the slide wire AB: R<sub>solution</sub>/l(AC) = R<sub>x</sub>/l(BC). The <b>cell constant</b> = l/a (distance between electrodes ÷ electrode area), unit cm⁻¹, and κ = cell constant/R.")
N.numbered(["<b>Cell constant:</b> measure R of a standard KCl solution (1, 0.1 or 0.01 M) of known κ; cell constant = κ(KCl) × R.", "<b>κ of the sample:</b> replace KCl by the given solution, measure R; κ = cell constant/R.", "<b>Λ</b> = 1000κ/c."])
N.example("Problem 5.5 – cell with 0.01 M KCl (κ = 0.00141 Ω⁻¹ cm⁻¹) R = 604 Ω; 0.001 M AgNO₃ R = 6530 Ω", ["Cell constant = 0.00141 × 604 = 0.852 cm⁻¹", "κ = 0.852/6530 = 1.3 × 10⁻⁴ Ω⁻¹ cm⁻¹;  Λ = 1000 × 1.3 × 10⁻⁴/0.001"], "Λ(AgNO₃) = 130 Ω⁻¹ cm² mol⁻¹")
N.h1("3. Electrochemical Cells and Electrolysis")
N.para("An electrochemical reaction is a redox reaction split into an oxidation half-reaction (at the <b>anode</b>, electrons lost) and a reduction half-reaction (at the <b>cathode</b>, electrons gained). Electrodes may be active or inert (Pt, graphite).")
N.table([["", "Electrolytic cell", "Galvanic (voltaic) cell"], ["Reaction", "non-spontaneous (electrolysis), forced by external DC", "spontaneous"], ["Energy", "electrical → chemical", "chemical → electrical"], ["Anode", "positive (+)", "negative (−)"], ["Cathode", "negative (−)", "positive (+)"]], widths=[3, 7, 7]); N.shade_header()
N.para("In both cells, oxidation occurs at the anode and reduction at the cathode; electrons flow in the external circuit from anode to cathode.")
N.h2("3.1 Electrolysis of molten NaCl")
N.para("Two graphite electrodes in fused NaCl are connected to a DC source (the battery is an ‘electron pump’). Na⁺ migrates to the cathode, Cl⁻ to the anode:")
N.eqn("$\\text{Anode: } 2\\mathrm{Cl^{-}} \\to \\mathrm{Cl_2} + 2e^{-} \\qquad \\text{Cathode: } 2\\mathrm{Na^{+}} + 2e^{-} \\to 2\\mathrm{Na} \\qquad \\text{Net: } 2\\mathrm{Na^{+}} + 2\\mathrm{Cl^{-}} \\to 2\\mathrm{Na} + \\mathrm{Cl_2}$", 10.5)
N.para("Pale green Cl₂ is evolved at the anode and silvery molten Na forms at the cathode; the decomposition is non-spontaneous. (Molten ionic compound: metal at the negative electrode, non-metal at the positive electrode.)")
N.h2("3.2 Electrolysis of aqueous NaCl")
N.para("<b>Cathode</b> – competition between Na⁺ + e⁻ → Na (E° = −2.71 V) and 2H₂O + 2e⁻ → H₂ + 2OH⁻ (E° = −0.83 V); water, with the higher E°, is reduced. <b>Anode</b> – competition between 2Cl⁻ → Cl₂ + 2e⁻ and 2H₂O → O₂ + 4H⁺ + 4e⁻; the book quotes oxidation potentials −1.36 V and −0.4 V and expects water to be oxidised, but Cl₂ is what is actually obtained because of <b>overvoltage</b> (overpotential – the extra voltage actually required over that calculated from E°). (For the acid-medium half-reaction the oxidation potential of water is −1.23 V; the conclusion is the same.)")
N.eqn("$2\\mathrm{Cl^{-}} + 2\\mathrm{H_2O} \\to \\mathrm{Cl_2} + \\mathrm{H_2} + 2\\mathrm{OH^{-}}$", 12)
N.para("H₂ at the cathode, Cl₂ at the anode; Na⁺ remains and OH⁻ accumulates, so the solution becomes NaOH (the chlor-alkali process).")
N.figure(fig["electrolytic"], 15.5, "Electrolysis of fused and aqueous NaCl (textbook fig. 5.4).")
N.h2("3.3 Quantitative aspects – Faraday's law in modern form")
N.derivation("Mass of product in electrolysis", ["Charge Q = I × t (coulomb = ampere × second).  Charge on one mole of electrons = 1 faraday = 96500 C mol⁻¹, so moles of electrons = Q/96500.", "From the half-reaction (e.g. Cu²⁺ + 2e⁻ → Cu) the <b>mole ratio</b> = moles of product / moles of electrons (here ½).",
             ('eq', "$W = \\dfrac{I\\,t}{96500}\\times(\\text{mole ratio})\\times M$"),
             "Cells in series carry the same charge, so  W₁/[(mole ratio)₁M₁] = W₂/[(mole ratio)₂M₂]."])
N.example("Problem 5.6 – Cu deposited by 5 A in 100 min (M = 63.5)", ["Q = 5 × 6000 = 30000 C;  W = (30000/96500) × ½ × 63.5"], "W = 9.87 g")
N.example("Problem 5.7 – time to deposit 2.415 g Ag at 3 A (M = 107.9)", ["2.415 = (3 × t/96500) × 1 × 107.9"], "t = 720 s = 12 min")
N.example("Problem 5.8 – moles of electrons to reduce 3 mol Zn²⁺", ["Zn²⁺ + 2e⁻ → Zn: 2 mol e⁻ per mole, so 3 × 2 = 6 mol e⁻ = 6 F"], "6 mol e⁻ = 6 faradays")
N.example("Problem 5.9 – Zn (4.36 g) and Al in series cells", ["4.36/(½ × 65.4) = W₂/(⅓ × 27)  ⇒  W₂ = 4.36 × 2 × 27/(65.4 × 3)"], "W(Al) = 1.2 g")
N.h1("4. Galvanic (Voltaic) Cell")
N.para("A galvanic cell has two half-cells, each a metal strip in a solution of its own ions, joined by an external wire (through a voltmeter) and by a <b>salt bridge</b>.")
N.figure(fig["galvanic"], 14, "Zn–Cu galvanic cell with salt bridge.")
N.h2("4.1 Salt bridge")
N.para("A U-tube filled with a hot saturated solution of an inert electrolyte (KCl, NH₄NO₃, KNO₃ – ions that do not react with the electrode solutions and have similar mobilities) set in 5 % agar gel, kept in distilled water when not used. <b>Functions:</b> (i) completes the electrical circuit by providing contact between the two solutions; (ii) prevents mixing of the solutions; (iii) maintains electrical neutrality in both compartments by migration of ions. (A laminated filter-paper strip soaked in saturated KCl also works.)")
N.h2("4.2 Cell notation (IUPAC conventions)")
N.numbered(["Anode (−) is written on the extreme left, cathode (+) on the extreme right.", "A single vertical line | separates phases (electrode | solution); a double line || represents the salt bridge.", "Gases or insoluble species are placed next to the electrode; concentrations/pressures may be given.", "Example: Mg(s) | Mg²⁺(1 M) || Ag⁺(1 M) | Ag(s). Daniel cell: Zn(s) | Zn²⁺(aq) || Cu²⁺(aq) | Cu(s)."])
N.h2("4.3 Writing the cell reaction")
N.para("Oxidation at the left electrode, reduction at the right; multiply the half-reactions so that electrons cancel (none in the overall equation). Example Al(s) | Al³⁺(1 M) || Ni²⁺(1 M) | Ni(s): 2Al → 2Al³⁺ + 6e⁻ and 3Ni²⁺ + 6e⁻ → 3Ni give 2Al + 3Ni²⁺ → 2Al³⁺ + 3Ni. Daniel cell: Zn → Zn²⁺ + 2e⁻ (anode) and Cu²⁺ + 2e⁻ → Cu (cathode).")
N.h1("5. Electrode Potential and Cell Potential")
N.para("At the surface where solid metal meets its ion solution a potential difference arises: the <b>electrode potential</b>. The <b>cell potential</b> (emf) is the algebraic sum: E<sub>cell</sub> = E<sub>oxi</sub>(anode) + E<sub>red</sub>(cathode). Under <b>standard conditions</b> (1 M solutions, gases at 1 atm, pure solids/liquids, 25 °C) it is E°<sub>cell</sub>. By IUPAC convention the standard potential of an electrode is its <b>standard reduction potential</b>; the oxidation potential is the same number with the sign reversed (Zn: −0.76 V reduction, +0.76 V oxidation).")
N.eqn("$E^\\circ_{cell} = E^\\circ(\\mathrm{cathode}) - E^\\circ(\\mathrm{anode})$", 12)
N.para("The electrode with the <b>higher</b> E° is the cathode (+), the one with the lower E° is the anode (−).")
N.h2("5.1 Reference electrodes and the SHE")
N.para("Single-electrode potentials cannot be measured; an arbitrary reference is chosen. The <b>standard hydrogen electrode (SHE)</b>: platinised Pt plate in 1 M H⁺ with pure H₂ at 1 atm bubbled over it, H⁺(1 M) | H₂(g, 1 atm) | Pt, reaction 2H⁺ + 2e⁻ → H₂, E° = 0.000 V (Pt is inert, black Pt adsorbs H₂). Combining Zn|Zn²⁺(1 M) with SHE gives a cell emf of 0.76 V, so E°(Zn²⁺/Zn) = −0.76 V.")
N.figure(fig["she"], 15, "Standard hydrogen electrode and measurement of a standard potential (textbook fig. 5.6, 5.7).")
N.para("<b>Difficulties with SHE:</b> pure, dry H₂ is hard to get; pressure cannot be held exactly at 1 atm; [H⁺] changes by evaporation during bubbling. <b>Secondary reference electrodes:</b> calomel, silver–silver chloride and glass electrodes (their potentials are determined against the SHE). For a general hydrogen electrode: E(H₂) = −(0.0592/2) log(P(H₂)/[H⁺]²).")
N.h2("5.2 Nernst equation")
N.para("For aA + bB → cC + dD:")
N.eqn("$E_{cell} = E^\\circ_{cell} - \\dfrac{RT}{nF}\\ln\\dfrac{[C]^{c}[D]^{d}}{[A]^{a}[B]^{b}} = E^\\circ_{cell} - \\dfrac{0.0592}{n}\\log_{10}\\dfrac{[C]^{c}[D]^{d}}{[A]^{a}[B]^{b}}\\ \\ (25^\\circ\\mathrm{C})$", 11)
N.para("Here n = moles of electrons transferred, F = 96500 C mol⁻¹, 2.303RT/F = 0.0592 V at 25 °C; pure solids/liquids have unit activity; for gases use partial pressure. When all concentrations are 1 M, E = E°. For a half-cell Mⁿ⁺ + ne⁻ → M: E = E° + (0.0592/n) log[Mⁿ⁺].")
N.example("Problem 5.10 – Sn | Sn²⁺(0.02 M) || Ag⁺(0.01 M) | Ag  (E°Sn = −0.136, E°Ag = 0.800 V)", ["Sn + 2Ag⁺ → Sn²⁺ + 2Ag, n = 2;  E° = 0.800 + 0.136 = 0.936 V", "E = 0.936 − (0.0592/2) log[0.02/(0.01)²] = 0.936 − 0.0296 × 2.301"], "E<sub>cell</sub> = 0.8679 V")
N.example("Problem 5.11 – Zn²⁺(0.02 M) | Zn, E° = −0.76 V", ["E = −0.76 + (0.0592/2) log 0.02 = −0.76 + 0.0296 × (−1.699)"], "E = −0.81 V")
N.h2("5.3 Cell potential, Gibbs energy and equilibrium constant")
N.derivation("ΔG° = −nFE°  and  E° = (0.0592/n) log K", ["Electrical work = charge × potential = nF E<sub>cell</sub>; Gibbs (1878): electrical work = decrease in Gibbs energy, so", ('eq', "$\\Delta G = -nFE_{cell}\\qquad \\Delta G^\\circ = -nFE^\\circ_{cell}$"),
             "Combine with ΔG° = −RT ln K:  −nFE° = −RT ln K, hence", ('eq', "$E^\\circ_{cell} = \\dfrac{RT}{nF}\\ln K = \\dfrac{0.0592}{n}\\log_{10}K\\ \\ (25^\\circ\\mathrm{C})$"),
             "A spontaneous cell reaction has ΔG < 0, i.e. E<sub>cell</sub> > 0. E° is an <b>intensive</b> property: if the equation is multiplied by 2, ΔG° and n both double, so E° = −ΔG°/nF is unchanged (ΔG° is extensive)."])
N.example("Problem 5.12 – Cd + Sn²⁺ → Cd²⁺ + Sn (E°Cd = −0.403, E°Sn = −0.136 V)", ["Cell: Cd(s) | Cd²⁺(aq) || Sn²⁺(aq) | Sn(s);  E° = −0.136 + 0.403 = 0.267 V", "ΔG° = −2 × 96500 × 0.267 = −51531 J;  log K = 0.267 × 2/0.0592 = 9.0203"], "ΔG° = −51.53 kJ;  K = 1.05 × 10⁹")
N.h1("6. Commercial Cells")
N.para("<b>Primary cells</b> cannot be recharged (chemicals are used up); <b>secondary cells</b> can be recharged – galvanic on discharge, electrolytic on charging.")
N.h2("6.1 Dry (Leclanché) cell – primary")
N.para("Zn container = anode (−); graphite rod surrounded by MnO₂ + carbon = cathode (+); electrolyte moist paste of NH₄Cl + ZnCl₂ with starch; sealed at the top. Anode: Zn → Zn²⁺ + 2e⁻. Cathode: 2NH₄⁺ + 2e⁻ → 2NH₃ + H₂, and the H₂ is oxidised by MnO₂ (H₂ + 2MnO₂ → Mn₂O₃ + H₂O) so it does not collect on the electrode. Net: <b>Zn + 2NH₄⁺ + 2MnO₂ → Zn²⁺ + Mn₂O₃ + 2NH₃ + H₂O</b>; NH₃ binds Zn²⁺ as [Zn(NH₃)₄]²⁺. Emf ≈ 1.5 V. The acidic NH₄⁺ slowly corrodes Zn; the <b>alkaline dry cell</b> (NaOH/KOH electrolyte) corrodes more slowly and lasts longer. Uses: torches, radios, clocks.")
N.h2("6.2 Lead storage battery (lead accumulator) – secondary")
N.para("Anode (−): spongy lead; cathode (+): PbO₂ on lead grids; electrolyte 38 % H₂SO₄ (density 1.2 g mL⁻¹). Cell: Pb(s) | PbSO₄(s) | 38 % H₂SO₄ | PbSO₄(s) | PbO₂(s) | Pb(s). <b>Discharge:</b> anode Pb + SO₄²⁻ → PbSO₄ + 2e⁻; cathode PbO₂ + 4H⁺ + SO₄²⁻ + 2e⁻ → PbSO₄ + 2H₂O; net <b>Pb + PbO₂ + 2H₂SO₄ → 2PbSO₄ + 2H₂O</b>. H₂SO₄ is consumed, so its density and the cell potential (≈ 2 V) fall; recharge when it drops to about 1.8 V. <b>Recharge:</b> an external potential slightly above 2 V reverses the reaction: PbO₂ electrode becomes anode (+) and Pb the cathode (−): 2PbSO₄ + 2H₂O → Pb + PbO₂ + 2H₂SO₄, regenerating H₂SO₄ and raising the potential. A 12 V battery = six 2 V cells in series (automobiles, inverters).")
N.h2("6.3 NICAD and mercury cells")
N.table([["Cell", "Anode (oxidation)", "Cathode (reduction)", "Net / notes"], ["NICAD (≈ 1.4 V, rechargeable)", "Cd + 2OH⁻ → Cd(OH)₂ + 2e⁻", "NiO₂ + 2H₂O + 2e⁻ → Ni(OH)₂ + 2OH⁻", "Cd + NiO₂ + 2H₂O → Cd(OH)₂ + Ni(OH)₂; solid products stay on electrodes; watches, calculators"], ["Mercury cell (1.35 V)", "Zn(Hg) + 2OH⁻ → ZnO + H₂O + 2e⁻", "HgO + H₂O + 2e⁻ → Hg + 2OH⁻", "Zn(Hg) + HgO → ZnO + Hg; electrolyte composition unchanged so constant voltage; hearing aids, watches, pacemakers"]], widths=[3.2, 4.5, 4.8, 4.5]); N.shade_header()
N.para("(The book calls the mercury cell secondary; in practice it is a primary cell – treat the book's statement as the exam answer.)")
N.h2("6.4 Fuel cells")
N.para("Reactants (fuel and oxidant) are supplied continuously to porous carbon electrodes containing finely divided Pt catalyst. In the <b>H₂–O₂ fuel cell</b> the electrolyte is hot aqueous KOH: anode (−) 2H₂ + 4OH⁻ → 4H₂O + 4e⁻; cathode (+) O₂ + 2H₂O + 4e⁻ → 4OH⁻; net 2H₂ + O₂ → 2H₂O. E° = E°(cathode) − E°(anode) = 0.40 − (−0.83) = <b>1.23 V</b>. Advantages: continuous supply, no pollution (only water), efficiency ≈ 70 % (thermal power plants ≈ 40 %). Drawbacks: H₂ is hazardous and costly to make. Uses: space programme (the water formed is drunk by astronauts), experimental vehicles (PEM cells), direct methanol fuel cells for phones and laptops.")
N.figure(fig["cells"], 15.5, "H₂–O₂ fuel cell (textbook fig. 5.10) and the lead accumulator.")
N.h1("7. Electrochemical Series")
N.para("Half-reactions written as reductions are arranged in decreasing order of standard potential (Table 5.1). Selected values (V): F₂/F⁻ +2.870; Au⁺/Au +1.680; Ce⁴⁺/Ce³⁺ +1.610; Au³⁺/Au +1.500; Cl₂/Cl⁻ +1.360; Br₂/Br⁻ +1.080; Ag⁺/Ag +0.799; Fe³⁺/Fe²⁺ +0.771; I₂/I⁻ +0.535; Cu²⁺/Cu +0.337; H⁺/H₂ 0.000; Pb²⁺/Pb −0.126; Sn²⁺/Sn −0.136; Ni²⁺/Ni −0.257; Cd²⁺/Cd −0.403; Fe²⁺/Fe −0.440; Zn²⁺/Zn −0.763; Al³⁺/Al −1.66; Mg²⁺/Mg −2.37; Na⁺/Na −2.714; Ca²⁺/Ca −2.866; K⁺/K −2.925; Li⁺/Li −3.045.")
N.figure(fig["series"], 14.5, "Electrochemical series – selected standard reduction potentials (Table 5.1).")
N.bullets(["Species on the <b>left</b> (oxidants) – the larger (more positive) E°, the stronger the oxidising agent (top of the table: F₂ strongest oxidant). Species on the <b>right</b> (reductants) – the lower (more negative) E°, the stronger the reducing agent (Li strongest reductant; Li⁺ weakest oxidant).",
           "<b>Spontaneity:</b> a redox reaction is spontaneous when E°<sub>cell</sub> > 0, i.e. the species with higher E° is reduced and the one with lower E° oxidised. An oxidising agent oxidises any reducing agent lying <i>below</i> it, and a reducing agent reduces any oxidising agent <i>above</i> it. Example: Mg(s) + 2Ag⁺ → Mg²⁺ + 2Ag, E° = 0.80 − (−2.37) = 3.17 V > 0, so Ag⁺ oxidises Mg metal (the book's wording ‘Ag⁺ ions oxidise to metallic Mg’ is a slip).",
           "E° values refer to the reduction as written; they are intensive and are not multiplied when the half-reaction is multiplied. <i>Try this:</i> Sn can reduce I₂ (0.535 > −0.136) and Ni²⁺? Sn (−0.136) is above Ni (−0.257), so Sn cannot reduce Ni²⁺ (E° = −0.257 − (−0.136) < 0)."])

N.h1("Exercise – Answers")
N.table([["Q", "Answer"], ["1", "i-a (Λ ratio = 0.216/0.4 = 0.54);  ii-c (Λ rises, κ falls);  iii-b (1 S m² mol⁻¹ = 10⁴ Ω⁻¹ cm² mol⁻¹);  iv-b (0.34 V);  v-d (the Pb²⁺ concentration in the anode compartment ×10 lowers E by (0.0592/2) = 0.0296 V);  vi-b (Ag⁺ strongest oxidant, Fe strongest reductant);  vii-b (ΔG° = −2 × 96500 × 0.57 = −110 kJ);  viii-d (E° is not multiplied);  ix-c;  x-b (2λ°(Al³⁺) + 3λ°(SO₄²⁻))"],
         ["2 i–ii", "cell constant = l/a (cm⁻¹); Λ = 1000κ/c, unit Ω⁻¹ cm² mol⁻¹ (S m² mol⁻¹)"], ["2 iii", "molten KCl: anode 2Cl⁻ → Cl₂ + 2e⁻; cathode K⁺ + e⁻ → K"], ["2 v", "E°cell = E°(Ni) − E°(Al) = −0.25 − (−1.66) = 1.41 V"], ["2 vi–vii", "Nernst equation as in section 5.2 (the second term is the correction for non-standard conditions); E° applies at 1 M, 1 atm, 25 °C"],
         ["2 viii", "Mg(s) | Mg²⁺(aq) || Au³⁺(aq) | Au(s);  E° = 1.50 + 2.37 = 3.87 V"], ["2 ix", "1 electron has 1.602 × 10⁻¹⁹ C, so 1 C = 6.24 × 10¹⁸ electrons"], ["2 x", "| phase boundary (direct contact); || salt bridge joining the two half-cells"],
         ["3 i–iii", "dilution lowers κ and raises Λ (section 2.1); salt bridge in 4.1; aqueous NaCl electrolysis in 3.2"], ["3 iv", "Q = 0.8 × 3600 = 2880 C = 0.0298 mol of electrons"], ["3 v", "Mn(s) | Mn²⁺(aq) || Co³⁺(aq) | Co(s) with the printed values: E° = 1.82 − (−1.18) = 3.00 V"],
         ["3 vi, viii", "ΔG° = −nFE° is proportional to the amount (extensive) and n is also proportional to the amount, so E° = −ΔG°/nF is independent of amount (intensive); derivation in 5.3"], ["3 ix", "a single electrode potential cannot be measured because oxidation always accompanies reduction; only the difference of two electrodes is measurable – hence a reference (SHE)"],
         ["3 x–xi", "lead accumulator potential falls as H₂SO₄ is consumed; recharging regenerates H₂SO₄ and restores about 2 V; NICAD reactions in 6.3"], ["4 iii", "Cu deposited: 2.4/63.5 = 0.0378 mol ⇒ 0.0756 mol e⁻ = 7295 C ⇒ I = 7295/3600 = 2.03 A"], ["4 iv", "2Cu⁺ → Cu²⁺ + Cu, n = 1: E° = 0.0592 log(1.2 × 10⁶) = 0.36 V"],
         ["4 v", "Zn + 2H⁺ → Zn²⁺ + H₂, E° = 0.76 V; Q = 0.2 × 1.8/(1.6)² = 0.1406; E = 0.76 − 0.0296 log 0.1406 = 0.785 V"], ["4 vi", "3Zn + 2Cr³⁺ → 3Zn²⁺ + 2Cr, n = 6, E° = 0.02 V; Q = (0.08)³/(0.1)² = 0.0512; E = 0.02 − (0.0592/6) log 0.0512 = 0.0327 V"],
         ["4 xii", "oxidising agents (oxidised forms): Al³⁺ (−1.66) < Cd²⁺ (−0.40) < I₂ (0.54) < Br₂ (1.09, if the listed ‘Br⁻’ is meant as Br₂) < Cl₂ (1.36); Al, Fe and Br⁻ are reducing agents"], ["4 xiii", "reducing agents (increasing strength): Ce³⁺ < Ni < Mg < K (Ce³⁺ 1.61 V, Ni −0.23, Mg −2.36, K −2.93); oxidising agents: Ti²⁺ < Ag⁺ < Br₂"],
         ["4 xiv", "(a) Ca + Cd²⁺: E° = −0.403 + 2.866 = +2.46 V – spontaneous; (b) 2Br⁻ + Sn²⁺ → Br₂ + Sn: E° = −0.136 − 1.08 < 0 – not spontaneous (the book misprints Br⁻ as ‘Br(s)’); (c) 2Ag + Ni²⁺ → 2Ag⁺ + Ni: E° = −0.257 − 0.799 < 0 – not spontaneous"]], widths=[2.4, 14.6])
N.shade_header()
N.h1("Quick Revision")
N.table([["Item", "Relation"], ["Conductivity", "G = 1/R;  κ = (l/a)/R = cell constant/R;  Λ = 1000κ/c"], ["Kohlrausch", "Λ = Λ° − A√c;  Λ° = ν₊λ°₊ + ν₋λ°₋;  α = Λ<sub>c</sub>/Λ°"], ["Electrolysis", "moles = (It/96500) × mole ratio;  W = (It/96500)(ratio)M"], ["Cell potential", "E°cell = E°(cathode) − E°(anode)"], ["Nernst (25 °C)", "E = E° − (0.0592/n) log Q"], ["Thermodynamics", "ΔG° = −nFE° = −RT ln K;  E° = (0.0592/n) log K"]], widths=[4, 13]); N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Molar conductivity of a strong electrolyte on dilution", ["decreases", "increases slowly", "remains constant", "becomes zero"], "b"), ("Unit of cell constant", ["cm", "cm⁻¹", "cm²", "Ω cm"], "b"), ("Charge of 1 mol of electrons", ["9650 C", "96500 C", "1.6 × 10⁻¹⁹ C", "6.02 × 10²³ C"], "b"), ("At the anode of an electrolytic cell", ["reduction", "oxidation", "no reaction", "both"], "b"),
        ("Λ°(CH₃COOH) =", ["Λ°(HCl) + Λ°(CH₃COONa) − Λ°(NaCl)", "Λ°(HCl) − Λ°(NaCl)", "Λ°(NaCl) + Λ°(HCl)", "Λ°(CH₃COONa)"], "a"), ("A spontaneous cell reaction has", ["E > 0, ΔG > 0", "E > 0, ΔG < 0", "E < 0, ΔG < 0", "E = 0"], "b"), ("Which is the strongest reducing agent?", ["Li", "Ag", "Cu", "Au"], "a"),
        ("In the lead accumulator on discharge", ["H₂SO₄ is regenerated", "H₂SO₄ is used up", "PbSO₄ dissolves", "Pb is deposited"], "b"), ("E° of the SHE is", ["1 V", "−1 V", "0", "0.34 V"], "c"), ("The efficiency of a fuel cell is about", ["20 %", "40 %", "70 %", "100 %"], "c")])
N.answer_key()
N.coverage(["Ohm's law", "Conductivity", "Molar conductivity", "Kohlrausch", "cell constant", "Wheatstone", "Electrolytic cell", "Galvanic", "salt bridge", "Standard hydrogen electrode", "Nernst", "Faraday", "overvoltage", "Leclanch", "Lead storage", "NICAD", "Mercury", "Fuel cell", "Electrochemical series",
            "Problem 5.1", "Problem 5.2", "Problem 5.3", "Problem 5.4", "Problem 5.5", "Problem 5.6", "Problem 5.7", "Problem 5.8", "Problem 5.9", "Problem 5.10", "Problem 5.11", "Problem 5.12"])
out = os.path.join(ROOT, "NOTES", "C12_Ch05_Electrochemistry", "C12_Ch05_Electrochemistry_Notes.docx")
print(N.save(out, "Electrochemistry – Notes"))
