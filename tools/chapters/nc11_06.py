"""Gurukul NOTES – Chemistry XI, Ch 6 Redox Reactions."""
import os, sys, tempfile
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
from nf import eq
import nc11_06_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
# oxidation number checks: x from sum rule
on = lambda charge, known: Fr(charge - known)
assert on(0, 2 * -2) == 4 and on(-2, 4 * -2) == 6                       # SO2, SO4 2-
assert on(0, 1 + 4 * -2) == 7 and on(0, 2 + 7 * -2) / 2 == 6 and on(0, 6 - 16) / 2 == 5   # KMnO4, K2Cr2O7, Ca3(PO4)2
assert on(-2, -6) == 4 and on(-1, -6) == 5 and on(-1, -8) == 7 and on(1, 4) == -3 and on(-1, -6) == 5 and on(-1, -4) == 3 and on(0, -6) == 6 and on(0, -10) / 2 == 5
assert on(0, -4) / 3 == Fr(4, 3) and on(0, -16) / 3 == Fr(16, 3) and on(0, 2 - 12) / 4 == Fr(5, 2) and on(0, 18) / 8 == Fr(-9, 4)
assert (5 + 5 + 0 + 0) / 4 == 2.5
assert on(0, 2 - 8) == 6 and on(0, 1 - 6) == 5 and on(0, 3 - 6) == 3 and on(0, 2 - 8) / 2 == 3 and on(-2, -12) / 4 == 2.5 and on(-2, -14) / 2 == 6 and on(0, 1 + 2 - 8) == 5
assert on(-1, 4 - 8) == 3 and on(0, 2 - 6) / 2 == 2 and on(0, 3 - 6) == 3 and on(-4, -14) / 2 == 5 and on(-2, -6) == 4
assert on(0, -6) / 2 == 3                                       # Cr in Cr2O3
assert on(0, 6 + 2 * (5 - 8)) == 0                                     # A3(BC4)2 neutral
# E cell checks
assert round(0.77 - 0.54, 2) == 0.23 and round(0.80 - 0.34, 2) == 0.46

E = dict(
    c=eq(["C", "O2"], ["CO2"]), mg=eq(["2Mg", "O2"], ["2MgO"]), fe2o3=eq(["2Fe2O3", "3C"], ["4Fe", "3CO2"]), h2s=eq(["2H2S", "O2"], ["2S", "2H2O"]),
    mgf=eq(["Mg", "F2"], ["MgF2"]), mgs=eq(["Mg", "S"], ["MgS"]), hg2=eq(["Hg2Cl2"], ["HgCl2", "Hg"]), hgo=eq(["2HgO"], ["2Hg", "O2"]),
    fecl=eq(["2FeCl3", "H2"], ["2FeCl2", "2HCl"]), eth=eq(["C2H4", "H2"], ["C2H6"]), sn=eq(["2HgCl2", "SnCl2"], ["Hg2Cl2", "SnCl4"]),
    feox=eq(["Fe"], ["Fe^2+", "2e^-"]), cured=eq(["Cu^2+", "2e^-"], ["Cu"]), fecu=eq(["Fe", "Cu^2+"], ["Fe^2+", "Cu"]),
    h2o=eq(["2H2", "O2"], ["2H2O"]), hcl=eq(["H2", "Cl2"], ["2HCl"]),
    zncu=eq(["Zn", "Cu^2+"], ["Zn^2+", "Cu"]), cuag=eq(["Cu", "2Ag^+"], ["Cu^2+", "2Ag"]), coni=eq(["Co", "Ni^2+"], ["Co^2+", "Ni"]),
    asbr=eq(["3H3AsO3", "BrO3^-"], ["Br^-", "3H3AsO4"]),
    p65a=eq(["MnO4^-", "5Fe^2+"], ["Mn^2+", "5Fe^3+"]) if False else "",
    p65=eq(["MnO4^-", "5Fe^2+", "8H^+"], ["Mn^2+", "5Fe^3+", "4H2O"]),
    p66=eq(["3CuO", "2NH3"], ["3Cu", "N2", "3H2O"]),
    p67o=eq(["Mn^2+", "2H2O"], ["MnO2", "4H^+", "2e^-"]), p67r=eq(["ClO3^-", "2H^+", "e^-"], ["ClO2", "H2O"]),
    p67=eq(["Mn^2+", "2ClO3^-"], ["MnO2", "2ClO2"]),
    p68o=eq(["H2O2"], ["O2", "2H^+", "2e^-"]), p68r=eq(["ClO4^-", "4H^+", "4e^-"], ["ClO2^-", "2H2O"]),
    p68=eq(["2H2O2", "ClO4^-"], ["2O2", "ClO2^-", "2H2O"]),
    zn=eq(["Zn"], ["Zn^2+", "2e^-"]), fei=eq(["2Fe^3+", "2I^-"], ["2Fe^2+", "I2"]), agcu=eq(["2Ag^+", "Cu"], ["2Ag", "Cu^2+"]),
    mno4r=eq(["MnO4^-", "8H^+", "5e^-"], ["Mn^2+", "4H2O"]), cr2r=eq(["Cr2O7^2-", "14H^+", "6e^-"], ["2Cr^3+", "7H2O"]),
    # exercise answers
    a4a=eq(["Cr2O7^2-", "3SO3^2-", "8H^+"], ["2Cr^3+", "3SO4^2-", "4H2O"]),
    a4b=eq(["2MnO4^-", "Br^-", "H2O"], ["2MnO2", "BrO3^-", "2OH^-"]),
    a4c=eq(["2H2SO4", "C"], ["CO2", "2SO2", "2H2O"]),
    a4d=eq(["2Bi(OH)3", "3Sn(OH)3^-", "3OH^-"], ["2Bi", "3Sn(OH)6^2-"]),
    b4a=eq(["5H2C2O4", "2MnO4^-", "6H^+"], ["10CO2", "2Mn^2+", "8H2O"]),
    b4b=eq(["2Bi(OH)3", "3SnO2^2-"], ["2Bi", "3SnO3^2-", "3H2O"]),
    ch4=eq(["CH4", "2O2"], ["CO2", "2H2O"]), nh3=eq(["NH3", "2O2"], ["HNO3", "H2O"]),
    cu2s=eq(["2Cu2O", "Cu2S"], ["6Cu", "SO2"]), s2o3=eq(["I2", "2S2O3^2-"], ["S4O6^2-", "2I^-"]), nas=eq(["2Na", "S"], ["Na2S"]),
    acid=eq(["Cr2O7^2-", "6Fe^2+", "14H^+"], ["2Cr^3+", "6Fe^3+", "7H2O"]),
)

N = Notes("CHEMISTRY", "Ch6", class_label="11")
N.title("Chapter 6 : Redox Reactions", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Classical idea of oxidation and reduction (oxygen, hydrogen, electronegative / electropositive element)",
      "Electronic concept – loss and gain of electrons, half reactions, oxidant and reductant, displacement reactions",
      "Oxidation number – definition, 8 rules, fractional O.N., Stock notation, redox in terms of O.N.",
      "Balancing redox equations – oxidation number method and ion-electron (half-reaction) method, acidic and basic medium",
      "Redox reactions and electrode potential – Daniell cell, standard electrode potential E°, electrochemical series"])
N.para("<b>Redox</b> is short for <b>red</b>uction–<b>ox</b>idation. Many everyday phenomena are redox reactions: a cut apple turning brown (oxidation of its phenolic compounds by air), rusting of an iron bumper, combustion of fuel, respiration in our cells, and the discharge of batteries (the chemicals inside slowly react and the cell becomes useless).", after=2)
N.figure(fig["concepts"], 15.5, "Three ways of looking at oxidation and reduction")

N.h1("1. Classical Ideas of Oxidation and Reduction")
N.para("Originally <b>oxidation</b> meant combination of a substance with <b>oxygen</b>:", after=1)
N.numbered([E["c"] + "   (6.1)", E["mg"] + "   (6.2)  – carbon and magnesium are oxidised"])
N.para("Removal of oxygen is <b>reduction</b>: " + E["fe2o3"] + "  (6.3) – Fe₂O₃ is reduced. Removal of <b>hydrogen</b> is also oxidation: " + E["h2s"] + "  (6.4) – S in H₂S loses H (oxidised) while oxygen gains H (reduced).", after=2)
N.h2("Wider classical definition")
N.para("Reactions with other electronegative elements resemble reactions with oxygen: " + E["mgf"] + " (6.5), " + E["mgs"] + " (6.6). So combination with any <b>electronegative element</b> is oxidation. Removal of an <b>electropositive element</b> is also oxidation: " + E["hg2"] + " (6.7) – Hg₂Cl₂ loses Hg.", after=2)
N.para("Examples of reduction:", after=1)
N.bullets(["<b>Removal of oxygen:</b> " + E["hgo"] + "  (6.8)", "<b>Removal of electronegative element:</b> " + E["fecl"] + "  (6.9)",
           "<b>Addition of hydrogen:</b> " + E["eth"] + "  (CH₂=CH₂ → CH₃–CH₃)  (6.10)", "<b>Addition of electropositive element:</b> " + E["sn"] + "  (6.11)"])
N.para("In (6.11) HgCl₂ is reduced to Hg₂Cl₂ while SnCl₂ is oxidised to SnCl₄ <b>at the same time</b>. Oxidation and reduction always go together, hence the name <b>redox reaction</b>.", after=2)
N.table([["Oxidation", "Reduction"], ["addition of oxygen", "removal of oxygen"], ["addition of electronegative element", "removal of electronegative element"],
         ["removal of hydrogen", "addition of hydrogen"], ["removal of electropositive element", "addition of electropositive element"], ["loss of electrons", "gain of electrons"]], widths=[8.5, 8.5])
N.shade_header()
N.box("def", "Oxidant and reductant", ["<b>Oxidant (oxidising agent):</b> a substance which itself undergoes <b>reduction</b> and causes oxidation of another species. It is an <b>electron acceptor</b>.",
      "<b>Reductant (reducing agent):</b> a substance which itself undergoes <b>oxidation</b> and brings about reduction of another species. It is an <b>electron donor</b>.",
      "In (6.11): oxidant = HgCl₂, reductant = SnCl₂."])

N.h1("2. Redox Reactions in Terms of Electron Transfer")
N.para("When Mg burns in oxygen or fluorine, the products MgO and MgF₂ are ionic. Mg atom <b>loses two electrons</b> and becomes Mg²⁺; each oxygen atom (or two F atoms) <b>gains</b> them, forming O²⁻ (or 2F⁻).", after=2)
N.figure(fig["etransfer"], 14, "Electron transfer in formation of MgO")
N.para("Each step is a <b>half reaction</b>. The sum of the oxidation half and the reduction half is the overall redox reaction:", after=1)
N.bullets([E["feox"] + "   (6.14)  oxidation half – <b>loss of electrons</b>", E["cured"] + "   (6.15)  reduction half – <b>gain of electrons</b>",
           E["fecu"] + "   (6.16)  redox (overall). Fe is the reductant; Cu²⁺ is the oxidant."])
N.box("remember", "Memory aid – OIL RIG", ["<b>O</b>xidation <b>I</b>s <b>L</b>oss, <b>R</b>eduction <b>I</b>s <b>G</b>ain (of electrons).",
      "The reductant is oxidised; the oxidant is reduced. Number of electrons lost = number of electrons gained."])
N.h2("Displacement reactions are redox reactions")
N.para("In X + YZ → XZ + Y, an atom/ion of one element replaces that of another. The more reactive metal gives electrons to the ion of the less reactive metal (activity series):", after=1)
N.table([["Reaction (Try this)", "Reductant (oxidised)", "Oxidant (reduced)"], [E["zncu"], "Zn", "Cu²⁺"], [E["cuag"], "Cu", "Ag⁺"], [E["coni"], "Co", "Ni²⁺"]], widths=[9, 4, 4])
N.shade_header()

N.h1("3. Oxidation Number")
N.para("The electron-transfer picture fits ionic reactions. But many reactions forming <b>covalent</b> molecules are also oxidations, e.g. " + E["h2o"] + " (6.17) and " + E["hcl"] + " (6.18). In polar covalent H₂O and HCl there is only an <b>electron shift</b>, not complete transfer. To handle all reactions alike we use <b>oxidation numbers</b>: the shared electron pair is assumed to belong completely to the <b>more electronegative</b> atom.", after=2)
N.box("def", "Oxidation number", ["Oxidation number of an element in a compound is the <b>number of electrical charges it carries</b>, assuming complete electron transfer in a covalent bond (the bonding pair goes to the more electronegative atom).",
      "It can be <b>positive, negative, zero, whole number or fraction</b>."])
N.h2("Rules for assigning oxidation numbers")
N.numbered(["Every atom of an element in the <b>free state</b> has O.N. <b>0</b>: H₂, Cl₂, O₃, S₈, P₄, O₂, Ca …",
            "For a <b>monoatomic ion</b>, O.N. = charge on the ion. Alkali metals are <b>+1</b> (NaCl, KCl), alkaline earth metals <b>+2</b> (CaCO₃, MgCl₂), Al is <b>+3</b> in all compounds.",
            "Oxygen is usually <b>−2</b>; in peroxides (H₂O₂, O₂²⁻) it is <b>−1</b>; in superoxides (KO₂) it is <b>−½</b>; in OF₂ it is <b>+2</b> (F is more electronegative).",
            "Hydrogen is <b>+1</b> when bonded to non-metals (H₂O, OH⁻) and <b>−1</b> when bonded to metals (metal hydrides LiH, CaH₂).",
            "Fluorine is <b>−1</b> in all compounds. Cl, Br, I are usually −1 in halides, but when bonded to oxygen they are positive (e.g. Cl is +1 in Cl₂O and HOCl).",
            "Sum of O.N. of all atoms in a <b>neutral molecule = 0</b>.", "Sum of O.N. of all atoms in a <b>polyatomic ion = charge</b> on the ion.",
            "When two or more atoms of the same element are present, the O.N. obtained is the <b>average</b> O.N. of those atoms."])
N.table([["Species", "O.N. shown", "Species", "O.N. shown"], ["CaO", "Ca +2, O −2", "H₂O₂", "H +1, O −1"], ["O₂²⁻ (peroxide)", "O −1", "KO₂", "K +1, O −½"],
         ["OH⁻", "O −2, H +1", "LiH / CaH₂", "H −1"], ["HF, KBr", "F −1, Br −1", "Cl₂O, HOCl", "Cl +1, O −2"]], widths=[3.6, 4.9, 3.6, 4.9])
N.shade_header()
N.example("Problem 6.1 – O.N. of S in SO₂ and SO₄²⁻", ["SO₂ is neutral: x + 2(−2) = 0", "x = +4", "SO₄²⁻: x + 4(−2) = −2", "x = −2 + 8 = +6"], "S is +4 in SO₂ and +6 in SO₄²⁻")
N.example("Problem 6.2 – KMnO₄, K₂Cr₂O₇, Ca₃(PO₄)₂", ["KMnO₄: (+1) + x + 4(−2) = 0 → x = +7", "K₂Cr₂O₇: 2(+1) + 2x + 7(−2) = 0 → 2x = 12 → x = +6",
          "Ca₃(PO₄)₂: 3(+2) + 2x + 8(−2) = 0 → 2x = 10 → x = +5"], "Mn +7, Cr +6, P +5")
N.para("<b>Problem 6.3:</b> S in SO₃²⁻ = +4; Br in BrO₃⁻ = +5; Cl in ClO₄⁻ = +7; N in NH₄⁺ = −3; N in NO₃⁻ = +5; N in NO₂⁻ = +3; S in SO₃ = +6; N in N₂O₅ = +5.", after=2)
N.box("exam", "Fractional oxidation numbers (Do you know?)", ["C₃O₂: C = 4/3;  Br₃O₈: Br = 16/3;  Na₂S₄O₆: S = 2.5;  C₈H₁₈: C = −9/4.",
      "These are <b>averages</b>. In tetrathionate ion ⁻O₃S–S–S–SO₃⁻ the two terminal S atoms are <b>+5</b> and the two central S atoms are <b>0</b>: average = (5 + 5 + 0 + 0)/4 = 2.5.",
      "Note: in C₈H₁₈ the book prints 9/4; the correct sign is −9/4 (8x + 18 = 0)."])
N.figure(fig["onscale"], 15, "Oxidation states of nitrogen – moving right is oxidation, moving left is reduction")
N.h2("Stock notation")
N.para("The O.N. of a metal is written as a <b>Roman numeral in brackets</b> after its symbol – <b>Stock notation</b> (after German scientist <b>Alfred Stock</b>). Examples: AuCl → Au(I)Cl; AuCl₃ → Au(III)Cl₃; SnCl₂ → Sn(II)Cl₂; SnCl₄ → Sn(IV)Cl₄; MnO₂ → Mn(IV)O₂. It is useful for metals showing variable valency.", after=2)
N.h2("Redox in terms of oxidation number")
N.table([["Term", "In terms of oxidation number"], ["Oxidation", "<b>increase</b> in O.N. of an element"], ["Reduction", "<b>decrease</b> in O.N. of an element"],
         ["Oxidising agent", "increases O.N. of another element; its own element’s O.N. <b>decreases</b>"], ["Reducing agent", "lowers O.N. of another element; its own element’s O.N. <b>increases</b>"]], widths=[4, 13])
N.shade_header()
N.example("Problem 6.4 – Is it redox?  3H₃AsO₃ + BrO₃⁻ → Br⁻ + 3H₃AsO₄", ["As: +3 (H₃AsO₃) → +5 (H₃AsO₄): increase, loss of 2e⁻ each – oxidised",
          "Br: +5 (BrO₃⁻) → −1 (Br⁻): decrease, gain of 6e⁻ – reduced", "Check: 3 × 2e⁻ = 6e⁻ lost = 6e⁻ gained;  " + E["asbr"]],
          "Redox. Oxidant = BrO₃⁻, reductant = H₃AsO₃")
N.box("exam", "Spot a non-redox reaction quickly", ["If no element changes its O.N., the reaction is <b>not</b> redox: e.g. BaCl₂ + H₂SO₄ → BaSO₄ + 2HCl (double decomposition), HF + OH⁻ → H₂O + F⁻ (neutralisation)."])

N.h1("4. Balancing Redox Equations")
N.para("Two methods are used: (i) the <b>oxidation number method</b> and (ii) the <b>half-reaction (ion-electron) method</b>. Both rest on one principle: <b>total increase in O.N. = total decrease in O.N.</b> (electrons lost = electrons gained).", after=2)
N.h2("4.1 Oxidation number method – steps")
N.numbered(["Write the skeletal equation; balance all atoms <b>except H and O</b>. Find atoms whose O.N. changes and by how much; connect them by brackets.",
            "Find the increase per atom and the total increase; similarly the decrease. Multiply by factors so that <b>total increase = total decrease</b>; insert coefficients.",
            "Balance <b>O</b> by adding H₂O to the side with fewer O atoms (one H₂O per O). Balance <b>H</b> by adding H⁺ to the side with fewer H.",
            "For <b>basic medium</b>, add as many OH⁻ to <b>both</b> sides as H⁺ added; combine H⁺ + OH⁻ → H₂O and cancel water. (Omit for acidic medium.)",
            "Check atoms and charges."])
N.example("Problem 6.5 – KMnO₄ with FeSO₄ (acidic): MnO₄⁻ + Fe²⁺ → Mn²⁺ + Fe³⁺", ["Mn: +7 → +2, decrease 5;  Fe: +2 → +3, increase 1",
          "Take 5 Fe²⁺: MnO₄⁻ + 5Fe²⁺ → Mn²⁺ + 5Fe³⁺", "4 O on left → add 4H₂O on right", "Add 8H⁺ on left to balance H and charge (+17 = +17)"], E["p65"])
N.example("Problem 6.6 – CuO + NH₃ → Cu + N₂ + H₂O", ["Balance N: CuO + 2NH₃ → Cu + N₂ + H₂O", "N: −3 → 0, increase 3 per atom × 2 = 6;  Cu: +2 → 0, decrease 2 per atom",
          "Take 3 CuO: 3CuO + 2NH₃ → 3Cu + N₂ + H₂O", "Balance O with 3H₂O; H is then 6 = 6"], E["p66"])
N.h2("4.2 Ion-electron (half-reaction) method – steps")
N.numbered(["Write the unbalanced ionic equation; assign O.N.; split into an <b>oxidation half</b> and a <b>reduction half</b>.",
            "In each half balance atoms other than O and H; balance O by adding H₂O.", "Balance H by adding H⁺.",
            "Balance charge by adding electrons – to the <b>right</b> of the oxidation half and to the <b>left</b> of the reduction half.",
            "Multiply the halves so the electrons are equal; add and cancel electrons (and common H⁺, H₂O).",
            "For <b>basic medium</b> add OH⁻ equal to H⁺ on both sides and convert H⁺ + OH⁻ to H₂O.", "Check atoms and charges."])
N.example("Problem 6.7 – Mn²⁺ + ClO₃⁻ → MnO₂ + ClO₂ (acidic)", ["Oxidation (Mn +2 → +4): " + E["p67o"], "Reduction (Cl +5 → +4): " + E["p67r"],
          "Multiply reduction by 2 and add; 4H⁺, 2H₂O and 2e⁻ cancel"], E["p67"])
N.example("Problem 6.8 – H₂O₂ + ClO₄⁻ → ClO₂⁻ + O₂ (acidic)", ["Oxidation (O −1 → 0): " + E["p68o"], "Reduction (Cl +7 → +3): " + E["p68r"],
          "Multiply oxidation by 2 → 4e⁻; add; cancel 4H⁺ and 4e⁻"], E["p68"])
N.example("Basic medium (Ex. 4A b) – MnO₄⁻ + Br⁻ → MnO₂ + BrO₃⁻", ["Mn +7 → +4 (gain 3e⁻); Br −1 → +5 (loss 6e⁻) → take 2MnO₄⁻ : 1Br⁻",
          "Acidic form: 2MnO₄⁻ + Br⁻ + 2H⁺ → 2MnO₂ + BrO₃⁻ + H₂O", "Add 2OH⁻ to both sides: 2H⁺ + 2OH⁻ = 2H₂O; cancel one H₂O"], E["a4b"])
N.box("remember", "Half reactions – classify (Try this)", ["Cl⁻ → Cl₂ : oxidation (−1 → 0)", "OCl⁻ → Cl⁻ : reduction (+1 → −1)",
      "Fe(OH)₂ → Fe(OH)₃ : oxidation (+2 → +3)", "VO²⁺ → V³⁺ : reduction (+4 → +3)"])

N.h1("5. Redox Reactions and Electrode Potential")
N.para("Dip a zinc rod in copper sulphate solution: the blue colour fades and reddish copper deposits on the zinc. " + E["zncu"] + ". Here electrons pass <b>directly</b> from Zn atoms to Cu²⁺ ions, and the energy is lost as heat.", after=2)
N.para("If the two half reactions are carried out in <b>separate containers</b> connected by a wire and a salt bridge, the electrons flow through the wire – we get electricity. This set-up is the <b>Daniell cell</b> (textbook fig. 6.1).", after=2)
N.figure(fig["daniell"], 14, "Daniell cell (textbook fig. 6.1)")
N.bullets(["<b>Zinc electrode – anode (negative):</b> " + E["zn"] + " (oxidation).", "<b>Copper electrode – cathode (positive):</b> " + E["cured"] + " (reduction); Cu deposits on the plate.",
           "<b>External circuit:</b> electrons flow through the wire from <b>anode to cathode</b>; conventional current flows from cathode to anode. The voltmeter deflects.",
           "<b>Salt bridge:</b> a U-tube with a gel of KCl or NH₄NO₃ in agar-agar. It completes the circuit by <b>movement of ions</b> and keeps the solutions electrically neutral.",
           "The two species linked by electron transfer (Zn²⁺/Zn, Cu²⁺/Cu) form a <b>redox couple</b>; the reaction at each electrode is an <b>electrode reaction</b>.",
           "The potential set up at an electrode is the <b>electrode potential</b>. It depends on the nature of metal and ions, concentration of ions and temperature."])
N.box("def", "Standard electrode potential (E°)", ["Electrode potential measured when the <b>concentration of each species is unity</b> and temperature is <b>298 K</b>.",
      "By convention E° of the <b>standard hydrogen electrode (SHE)</b> = <b>0.00 V</b>; it is the reference electrode.",
      "E° values are written for the <b>reduction</b> reaction: oxidised form + ne⁻ → reduced form."])
N.figure(fig["eseries"], 14.5, "Standard reduction potentials of some redox couples (textbook Table 6.1)")
N.table([["Oxidised form + ne⁻ → reduced form", "E°/V", "Oxidised form + ne⁻ → reduced form", "E°/V"],
         ["F₂ + 2e⁻ → 2F⁻", "+2.87", "I₂ + 2e⁻ → 2I⁻", "+0.54"], ["H₂O₂ + 2H⁺ + 2e⁻ → 2H₂O", "+1.78", "2H⁺ + 2e⁻ → H₂", "0.00"],
         [E["mno4r"], "+1.51", "Zn²⁺ + 2e⁻ → Zn", "−0.76"], ["Cl₂ + 2e⁻ → 2Cl⁻", "+1.36", "Al³⁺ + 3e⁻ → Al", "−1.66"],
         [E["cr2r"], "+1.33", "Mg²⁺ + 2e⁻ → Mg", "−2.36"], ["O₂ + 4H⁺ + 4e⁻ → 2H₂O", "+1.23", "Na⁺ + e⁻ → Na", "−2.71"],
         ["Br₂ + 2e⁻ → 2Br⁻", "+1.09", "Ca²⁺ + 2e⁻ → Ca", "−2.87"], ["2Hg²⁺ + 2e⁻ → Hg₂²⁺", "+0.92", "K⁺ + e⁻ → K", "−2.93"],
         ["Fe³⁺ + e⁻ → Fe²⁺", "+0.77", "Li⁺ + e⁻ → Li", "−3.05"]], widths=[5.6, 1.6, 5.6, 1.6])
N.shade_header()
N.box("key", "Significance of E°", ["<b>More positive E°</b> → greater tendency to be reduced → <b>stronger oxidising agent</b> (F₂ is the strongest, +2.87 V).",
      "<b>More negative E°</b> → greater tendency to lose electrons → <b>stronger reducing agent</b> (Li, −3.05 V; alkali metals in general).",
      "A negative E° means the couple is a stronger reducing agent than H⁺/H₂.",
      "<b>Spontaneity test:</b> write reduction for one species, oxidation for the other (change sign of its E°), add. A <b>positive sum</b> means the reaction is spontaneous."])
N.example("Problem 6.9 – Are these spontaneous?", ["(a) Reduction 2Fe³⁺ + 2e⁻ → 2Fe²⁺, E° = +0.77 V; oxidation 2I⁻ → I₂ + 2e⁻, −0.54 V",
          "Sum = +0.23 V > 0: " + E["fei"] + " is spontaneous", "(b) 2Ag⁺ + 2e⁻ → 2Ag, +0.80 V; Cu → Cu²⁺ + 2e⁻, −0.34 V", "Sum = +0.46 V > 0: " + E["agcu"] + " is spontaneous"],
          "Both reactions are spontaneous")
N.box("remember", "Note", ["Multiplying a half equation by 2 does <b>not</b> change E° (E° is an intensive property).",
      "Electrode potentials and cells are studied in detail in Std XII (Electrochemistry)."])

N.h1("Exercise – Short Answers")
N.para("<b>Q1:</b> A–b (Cl bonded to Ca −1, Cl bonded to O +1; CaOCl₂ = Ca(OCl)Cl)  B–d  C–b (3(+2) + 2(+5 − 8) = 0)  D–c (" + E["acid"] + ")  E–a  F–d  G–d  I–c (−½)  J–a (F)  K–a (S +4 → +1, reduction).", after=2)
N.para("<b>Q2:</b> HgCl₂;  Tl₂SO₄;  SnO₂;  Cr₂O₃.", after=2)
N.table([["Q", "Answer"], ["3A", "Combustion of methane: " + E["ch4"] + "  (C −4 → +4)"], ["3B", E["nh3"] + "  (N −3 → +5)"],
         ["3C", "a. S +6  b. N +5  c. P +3  d. C +3  e. S +2.5 (average)  f. Cr +6  g. P +5"],
         ["3D a", E["cu2s"] + ": Cu +1 → 0 reduced (Cu₂O, Cu₂S oxidants); S −2 → +4 oxidised (Cu₂S reductant)"],
         ["3D b", "HF + OH⁻ → H₂O + F⁻: no O.N. changes – an acid–base (neutralisation) reaction, <b>not</b> redox"],
         ["3D c", E["s2o3"] + ": I 0 → −1, I₂ oxidant; S +2 → +2.5, S₂O₃²⁻ reductant"],
         ["3E", "Oxidation = loss of e⁻ / increase in O.N. Oxidised states: Mg²⁺, Cu²⁺, O₂, Cl₂"],
         ["3F", E["nas"] + ": Na 0 → +1 (oxidised, reducing agent); S 0 → −2 (reduced, oxidising agent)"],
         ["3G", "HAu(III)Cl₄, Tl(I)₂O, Fe(II)O, Fe(III)₂O₃, Mn(II)O, Cu(II)O"],
         ["3H", "a. Cr(OH)₄⁻: Cr +3, O −2, H +1  b. Na₂S₂O₃: Na +1, S +2, O −2  c. H₃BO₃: H +1, B +3, O −2"],
         ["3I", "a. Cl₂ (1.36 V)  b. MnO₄⁻ (1.51 V)"], ["3J", "a. Li (−3.05 V)  b. Zn (−0.76 V)"],
         ["4A a", E["a4a"]], ["4A b", E["a4b"]], ["4A c", E["a4c"]], ["4A d", E["a4d"]], ["4B a", E["b4a"]], ["4B b", E["b4b"]],
         ["5", "AuCl₃: Au +3, Au(III)Cl₃;  SnCl₂: Sn +2, Sn(II)Cl₂;  V₂O₇⁴⁻: V +5, V(V);  PtCl₆²⁻: Pt +4, Pt(IV);  H₃AsO₃: As +3, As(III)"]], widths=[1.8, 15.2])
N.shade_header()

N.h1("Quick Revision")
N.table([["Item", "Key fact"], ["Oxidation", "loss of e⁻ / increase in O.N."], ["Reduction", "gain of e⁻ / decrease in O.N."], ["Oxidant", "electron acceptor, itself reduced"],
         ["Reductant", "electron donor, itself oxidised"], ["O in H₂O₂ / KO₂ / OF₂", "−1 / −½ / +2"], ["H in metal hydrides", "−1"], ["F", "always −1"],
         ["Stock notation", "Alfred Stock, Roman numerals"], ["S in S₄O₆²⁻", "+2.5 average (+5, 0, 0, +5)"], ["SHE", "E° = 0.00 V"],
         ["Strongest oxidant / reductant", "F₂ (+2.87 V) / Li (−3.05 V)"], ["Daniell cell", "Zn anode (−), Cu cathode (+), salt bridge"]], widths=[6, 11])
N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("O.N. of Cr in K₂Cr₂O₇", ["+3", "+6", "+7", "+12"], "b"), ("O.N. of O in KO₂", ["−2", "−1", "−½", "+½"], "c"), ("In Zn + Cu²⁺ → Zn²⁺ + Cu, the oxidant is", ["Zn", "Cu²⁺", "Zn²⁺", "Cu"], "b"),
        ("Not a redox reaction", ["2H₂ + O₂ → 2H₂O", "Zn + 2HCl → ZnCl₂ + H₂", "NaOH + HCl → NaCl + H₂O", "2Na + Cl₂ → 2NaCl"], "c"),
        ("Electrons needed to reduce one MnO₄⁻ to Mn²⁺", ["1", "3", "5", "7"], "c"), ("Average O.N. of S in Na₂S₄O₆", ["+2", "+2.5", "+3", "+6"], "b"),
        ("Strongest reducing agent", ["Li", "Na", "Mg", "Zn"], "a"), ("Anode of Daniell cell", ["Cu, positive", "Zn, negative", "Cu, negative", "Zn, positive"], "b"),
        ("O.N. of H in CaH₂", ["+1", "−1", "0", "+2"], "b"), ("Stock name of SnCl₄", ["Sn(II)Cl₄", "Sn(IV)Cl₄", "Sn(I)Cl₄", "Sn(III)Cl₄"], "b"),
        ("In basic medium we add", ["only H⁺", "OH⁻ equal to H⁺ on both sides", "only e⁻", "O₂"], "b"), ("E° of SHE is", ["1.00 V", "0.76 V", "0.00 V", "−0.76 V"], "c")])
N.answer_key()
N.coverage(["Redox", "Oxidant", "Reductant", "electronegative element", "electropositive element", "half reaction", "OIL RIG", "Displacement", "Oxidation number", "free state",
    "peroxide", "superoxide", "OF₂", "metal hydrides", "average", "Problem 6.1", "Problem 6.4", "tetrathionate", "Stock notation", "Alfred Stock", "oxidation number method",
    "ion-electron", "basic medium", "Problem 6.5", "Problem 6.6", "Problem 6.7", "Problem 6.8", "Daniell cell", "salt bridge", "anode", "cathode", "redox couple",
    "electrode potential", "Standard electrode potential", "298 K", "standard hydrogen electrode", "0.00 V", "Problem 6.9", "spontaneous", "strongest", "2.87", "−3.05"])
out = os.path.join(ROOT, "NOTES", "C11_Ch06_Redox_Reactions", "C11_Ch06_Redox_Reactions_Notes.docx")
print(N.save(out, "Redox Reactions – Notes"))
