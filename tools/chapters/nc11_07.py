"""Gurukul NOTES – Chemistry XI, Ch 7 Modern Periodic Table."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
from nf import eq
import nc11_07_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
# period lengths from subshell capacities
assert 2 == 2 and 2 + 6 == 8 and 2 + 10 + 6 == 18 and 2 + 14 + 10 + 6 == 32
assert sum([2, 8, 8, 18, 18, 32, 32]) == 118
assert 224 / 2 == 112 and 198 / 2 == 99 and 154 / 2 == 77
# block/position checks from figure helper
assert F.position(79) == (6, 11, None) and F.position(54) == (5, 18, None) and F.position(16) == (3, 16, None) and F.position(32) == (4, 14, None) and F.position(84) == (6, 16, None)
assert F.block(29) == "d" and F.block(2) == "p" and F.block(63) == "f" and [F.block(z) for z in (3, 12)] == ["s", "s"]
assert F.position(13)[1] == F.position(31)[1] == 13
assert sorted({"Li": 520, "Na": 496, "K": 419, "Rb": 403, "Cs": 374}.values(), reverse=True) == [520, 496, 419, 403, 374]
# electrons
assert 11 - 1 == 12 - 2 == 9 + 1 == 10 and 5 - 3 != 13 - 3 and 15 + 3 != 7 + 3
E = dict(na2o=eq(["Na2O", "2HCl"], ["2NaCl", "H2O"]), al=eq(["Al2O3", "6HCl"], ["2AlCl3", "3H2O"]), alb=eq(["Al2O3", "2NaOH"], ["2NaAlO2", "H2O"]),
         naw=eq(["Na2O", "H2O"], ["2NaOH"]), cl=eq(["Cl2O7", "H2O"], ["2HClO4"]))

N = Notes("CHEMISTRY", "Ch7", class_label="11")
N.title("Chapter 7 : Modern Periodic Table", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["History: Döbereiner’s triads, Newlands’ octaves, Mendeleev’s periodic law (1869), Moseley (1913) and the modern periodic law",
      "Structure of the long form: 7 periods, 18 groups, 118 elements, four blocks s, p, d, f",
      "Electronic configuration in periods, groups and blocks; locating an element from its configuration",
      "Characteristics of s-, p-, d- and f-block elements",
      "Effective nuclear charge and screening; periodic trends in atomic and ionic radius, ionization enthalpy, electron gain enthalpy, electronegativity",
      "Trends in valency, metallic character, reactivity and nature of oxides"])

N.h1("1. Development of the Periodic Table")
N.para("In the early nineteenth century about 30 elements were known; they were classified on physical properties into <b>metals, non-metals and metalloids</b>. Later attempts based on <b>atomic mass</b> were <b>Döbereiner’s triads</b> and <b>Newlands’ octaves</b>.", after=2)
N.h2("Mendeleev’s periodic table (1869)")
N.para("Russian chemist <b>Dmitri Mendeleev</b> arranged the <b>63</b> elements then known in increasing order of atomic mass and folded the list according to recurrence of properties into vertical <b>groups</b> and horizontal <b>series</b> (now periods).", after=1)
N.box("def", "Mendeleev’s periodic law", ["“The physical and chemical properties of elements are a <b>periodic function of their atomic masses</b>.”"])
N.bullets(["Elements of the same group showed similar properties; along a series the properties varied gradually.",
           "He <b>left gaps</b> for undiscovered elements and predicted their properties; newly discovered elements fitted these gaps – so the table was accepted.",
           "The <b>inert gases</b>, discovered later, were accommodated by adding an extra group."])
N.h2("Moseley and the modern periodic law")
N.para("After discovery of atomic structure, <b>Henry Moseley (1913)</b> studied the X-ray spectra of many elements and showed that the <b>frequency of X-rays emitted is related to atomic number Z</b>, not atomic mass. Z (number of protons) is a more fundamental property than atomic mass. Hence:", after=1)
N.box("def", "Modern periodic law", ["“The physical and chemical properties of elements are a <b>periodic function of their atomic numbers</b>.”"])
N.box("remember", "Periodicity", ["A property is <b>periodic</b> when it recurs after regular intervals – like full moon every ~29.5 days or a swinging pendulum. In the periodic table, similar properties recur after intervals of 2, 8, 8, 18, 18, 32 elements because outer electronic configurations recur."])

N.h1("2. Structure of the Modern (Long Form) Periodic Table")
N.bullets(["Horizontal rows = <b>periods</b> (7, numbered 1–7); vertical columns = <b>groups</b> (18, numbered 1–18) – numbering recommended by <b>IUPAC</b>.",
           "Each box holds one element; two series of <b>14 elements</b> each (lanthanoids and actinoids) are placed below the main table.",
           "There are <b>118 boxes</b>, all now filled (including man-made elements); IUPAC has approved names and symbols of all 118.",
           "Four <b>blocks</b>: s-block (2 groups on the left), p-block (6 groups on the right), d-block (10 groups in the centre), f-block (two series at the bottom)."])
N.figure(fig["ptable"], 17, "Modern periodic table showing periods, groups and blocks (textbook figs. 7.1, 7.2)")

N.h1("3. Periodic Table and Electronic Configuration")
N.para("Electrons fill orbitals according to the <b>aufbau principle</b>, <b>Pauli exclusion principle</b> and <b>Hund’s rule</b> (Chapter 4). When elements are arranged by Z, their electronic configurations repeat periodically – and this produces the structure of the table. The position of an element is related to the quantum numbers of its last-filled orbital.", after=2)
N.h2("3.1 Configuration along periods")
N.para("<b>Period number = principal quantum number n of the valence shell.</b> Along a period one electron is added to the same outer shell each step; every period ends with a complete octet (duplet for period 1); the next period starts a new shell.", after=1)
N.table([["Period", "n", "Subshells filled", "No. of elements", "From – to"], ["1", "1", "1s", "2", "H (1s¹) – He (1s²)"], ["2", "2", "2s, 2p", "2 + 6 = 8", "Li (1s²2s¹) – Ne (1s²2s²2p⁶)"],
         ["3", "3", "3s, 3p", "8", "Na – Ar  [Ne]3s¹⁻²3p¹⁻⁶"], ["4", "4", "4s, 3d, 4p", "2 + 10 + 6 = 18", "K [Ar]4s¹ – Kr; Sc [Ar]4s²3d¹ … Zn [Ar]4s²3d¹⁰"],
         ["5", "5", "5s, 4d, 5p", "18", "Rb – Xe"], ["6", "6", "6s, 4f, 5d, 6p", "2 + 14 + 10 + 6 = 32", "Cs – Rn"], ["7", "7", "7s, 5f, 6d, 7p", "32", "Fr – Og"]], widths=[1.6, 1, 3.6, 3.8, 7])
N.shade_header()
N.para("In short, a period begins by putting one electron into the <b>s</b> subshell of a new shell and ends with a complete <b>p</b> subshell (octet). In between, the inner <b>d</b> and <b>f</b> subshells are filled following the aufbau principle.", after=2)
N.example("Problems 7.1 and 7.2 – 6th period", ["The 6th period starts the shell n = 6; the lowest subshell is s → the first element’s last electron enters <b>6s</b>",
          "Order of filling in period 6: 6s < 4f < 5d < 6p; capacities 2, 14, 10, 6"], "Number of elements in 6th period = 2 + 14 + 10 + 6 = 32")
N.h2("3.2 Configuration in groups")
N.para("A new shell is added down a group, so the <b>general outer configuration is the same down a group</b>. This holds for groups 1, 2, 3 and 13–18. In groups 4–12 the d and f subshells are introduced at a later stage (4th period for d, 6th for f), so some variation appears lower down.", after=1)
N.table([["Group", "General outer configuration", "Examples"], ["1", "ns¹", "₃Li 2s¹, ₁₁Na 3s¹"], ["2", "ns²", "₄Be 2s², ₁₂Mg 3s²"], ["3", "ns²(n−1)d¹", "₂₁Sc 4s²3d¹, ₃₉Y 5s²4d¹"],
         ["13", "ns²np¹", "₅B 2s²2p¹, ₁₃Al 3s²3p¹"], ["14", "ns²np²", "₆C 2s²2p², ₁₄Si 3s²3p²"], ["15", "ns²np³", "₇N 2s²2p³, ₁₅P 3s²3p³"], ["16", "ns²np⁴", "₈O 2s²2p⁴, ₁₆S 3s²3p⁴"],
         ["17", "ns²np⁵", "₉F 2s²2p⁵, ₁₇Cl 3s²3p⁵"], ["18", "ns²np⁶", "₁₀Ne 2s²2p⁶, ₁₈Ar 3s²3p⁶"]], widths=[2, 6, 9])
N.shade_header()
N.h2("3.3 Configuration in the four blocks")
N.table([["Block", "Last electron enters", "General outer configuration", "Groups / position"], ["s", "ns", "ns¹⁻²", "1, 2 – extreme left"],
         ["p", "np", "ns²np¹⁻⁶  (He: 1s²)", "13–18 – right"], ["d", "(n−1)d", "(n−1)d¹⁻¹⁰ ns⁰⁻²", "3–12 – centre"], ["f", "(n−2)f", "(n−2)f¹⁻¹⁴ (n−1)d⁰⁻¹ ns²", "lanthanoids, actinoids – bottom"]], widths=[1.6, 3.6, 6.4, 5.4])
N.shade_header()
N.bullets(["<b>Helium</b> (1s²) has no p subshell yet it is placed in <b>group 18 (p-block)</b> because its valence shell is completely filled (duplet), like the octets of other noble gases.",
           "In the d-block the ns orbital has lower energy than (n−1)d [(n + l) rule], so (n−1)d fills only after ns is full.",
           "Exceptions due to the extra stability of <b>half-filled and fully filled</b> subshells: Cr (Z = 24) is 4s¹3d⁵ (not 4s²3d⁴); Cu is 4s¹3d¹⁰; ₆₃Eu is 6s²4f⁷5d⁰ (half-filled 4f)."])
N.box("exam", "How to locate an element from its configuration (Problem 7.3)", ["<b>Period</b> = n of the outermost shell.  <b>Block</b> = subshell receiving the last electron.",
      "<b>Group</b>: s-block → number of valence electrons; d-block → ns + (n−1)d electrons; p-block → 10 + ns + np electrons (or 18 − electrons short of octet).",
      "₂He 1s²: period 1, group 18, p-block (complete duplet).  ₅₄Xe 5s²5p⁶: period 5, group 18, p-block.",
      "₁₆S 3s²3p⁴: period 3; 2 short of octet → group 18 − 2 = 16, p-block.  ₇₉Au 6s¹5d¹⁰: period 6; 1 + 10 = 11 → group 11, d-block."])

N.h1("4. Block-wise Characteristics")
N.h2("4.1 s-Block elements")
N.bullets(["Group 1 (<b>alkali metals</b>) and group 2 (<b>alkaline earth metals</b>). All are reactive metals found only in the <b>combined state</b>.",
           "Their compounds, except those of Li and Be, are predominantly <b>ionic</b>; they lose 1 or 2 valence electrons easily forming M⁺ / M²⁺.",
           "Low ionization enthalpies which <b>decrease down the group</b> → reactivity increases down the group."])
N.h2("4.2 p-Block elements")
N.bullets(["Groups 13–18. s- and p-block elements together are called <b>main group</b> or <b>representative elements</b>.",
           "Group 18 = <b>noble (inert) gases</b>: closed valence shells, very low reactivity.",
           "Group 17 (<b>halogens</b>) and group 16 (<b>chalcogens</b>) are reactive non-metals with highly negative electron gain enthalpies; they form X⁻ or X²⁻.",
           "p-block has all three types: metals on the left, non-metals on the right, <b>metalloids along a zig-zag line</b>. Non-metallic character increases left → right and decreases down a group."])
N.h2("4.3 d-Block elements (transition elements)")
N.bullets(["Groups 3–12; all are metals; called <b>transition metals</b> – they form a bridge between the reactive s-block and the less reactive groups 13 and 14.",
           "Partially filled inner d orbitals give: <b>variable oxidation states, paramagnetism, coloured ions</b> and <b>catalytic activity</b>.",
           "Zn, Cd and Hg [ns²(n−1)d¹⁰, completely filled] do not show typical transition-metal properties."])
N.h2("4.4 f-Block elements (inner-transition elements)")
N.bullets(["All metals, placed in two rows: <b>lanthanoid series (₅₈Ce – ₇₁Lu)</b> and <b>actinoid series (₉₀Th – ₁₀₃Lr)</b>, named after lanthanum (₅₇La) and actinium (₈₉Ac) of group 3.",
           "Last electron enters the <b>(n−2)f</b> subshell, hence <b>inner-transition elements</b>. Lanthanides are also called <b>rare earth elements</b>.",
           "Elements within each series have very similar properties.",
           "Elements beyond ₉₂U are <b>transuranium elements</b> – all man-made and radioactive."])
N.example("Problem 7.4 – Two colourless metal chlorides; one metal reacts vigorously with water, the other slowly", ["Salts of f-block and p-block metals (except AlCl₃) are not common lab chemicals → choice is s- or d-block",
          "Vigorous reaction with water → s-block metal", "Slow reaction → d-block; colourless salt means its inner d subshell is completely filled (like Zn²⁺)"], "Vigorous metal: s-block;  slow metal: d-block (d¹⁰)")

N.h1("5. Effective Nuclear Charge and Screening Effect")
N.para("Periodic trends are explained by two opposite forces: <b>attraction</b> of electrons by the nucleus and <b>repulsion</b> among electrons. The inner (core) electrons repel the outer electrons and partly cancel the nuclear attraction – they <b>shield (screen)</b> the outer electrons.", after=2)
N.box("def", "Effective nuclear charge", ["The net nuclear charge actually experienced by an electron is the <b>effective nuclear charge, Zeff</b>. It is less than the actual nuclear charge Z.",
      "<b>Zeff = Z − σ</b>, where σ (sigma) is the <b>shielding (screening) constant</b>; it depends on the type of orbital occupied.",
      "The effect of inner electrons on outer electrons is the <b>screening (shielding) effect</b>."])
N.bullets(["<b>Across a period:</b> Z increases by +1 each step, the new electron enters the same shell, core electrons remain the same → shielding same → <b>Zeff increases</b>.",
           "<b>Down a group:</b> a new larger shell is added, the core gets an extra shell; increased shielding outweighs the increased Z → <b>Zeff decreases</b>.",
           "Example: in Na (2, 8, 1) the single 3s electron is screened by 10 core electrons, so it feels much less than +11 and is lost easily."])

N.h1("6. Periodic Trends in Physical Properties")
N.h2("a. Atomic radius")
N.para("An atom has no definite boundary (electron cloud), so its size is estimated from internuclear distances. <b>Covalent radius</b> (non-metals) = half the single-bond length between two identical atoms: C–C in diamond 154 pm → r(C) = 77 pm; Cl–Cl 198 pm → r(Cl) = 99 pm. <b>Metallic radius</b> = half the distance between adjacent atoms in the metal: Be 224 pm → 112 pm. In general, atomic radius is one half of the internuclear distance between two adjacent metal atoms or two single-bonded non-metal atoms. (Atomic radius corresponds to the surface enclosing about 95 % of the electron density.)", after=2)
N.figure(fig["radius"], 13.5, "Estimation of metallic and covalent radii (textbook fig. 7.3)")
N.table([["Period / Group", "1", "2", "13", "14", "15", "16", "17"], ["2", "Li 152", "Be 111", "B 88", "C 77", "N 74", "O 66", "F 64"], ["3", "Na 186", "Mg 160", "Al 143", "Si 117", "P 110", "S 104", "Cl 99"],
         ["4", "K 231", "", "", "", "", "", "Br 114"], ["5", "Rb 244", "", "", "", "", "", "I 133"], ["6", "Cs 262", "", "", "", "", "", "At 140"]], widths=[3, 2, 2, 2, 2, 2, 2, 2])
N.shade_header()
N.para("<b>Trend:</b> atomic radius <b>decreases across a period</b> (Zeff increases, valence electrons pulled in) and <b>increases down a group</b> (new shell, Zeff decreases). (Table 7.2, values in pm)", after=2)
N.h2("b. Ionic radius")
N.bullets(["Estimated from distances between neighbouring cations and anions in ionic crystals; follows the same trends as atomic radius.",
           "<b>Cation &lt; parent atom</b>: fewer electrons, same nuclear charge → less shielding, larger Zeff (Na 186 pm, Na⁺ 98 pm; Na⁺ also has one shell less).".replace("&lt;", "<"),
           "<b>Anion > parent atom</b>: extra electrons increase repulsion and decrease Zeff.",
           "<b>Isoelectronic species</b> (same number of electrons): larger nuclear charge → smaller radius. F⁻ (Z = 9) 133 pm > Na⁺ (Z = 11) 98 pm; Na⁺ > Mg²⁺ (Problem 7.5)."])
N.figure(fig["ions"], 14, "Cation smaller than atom; isoelectronic ions shrink as Z increases")
N.h2("c. Ionization enthalpy")
N.box("def", "Ionization enthalpy (ΔᵢH)", ["Energy required to remove an electron from an <b>isolated gaseous atom in its ground state</b>. Unit kJ mol⁻¹. It measures the tendency to lose an electron.",
      "X(g) → X⁺(g) + e⁻ ; ΔᵢH₁        X⁺(g) → X²⁺(g) + e⁻ ; ΔᵢH₂",
      "Always <b>positive</b>; <b>ΔᵢH₂ > ΔᵢH₁</b> because the electron is removed from a positively charged ion."])
N.table([["Group 1", "Li", "Na", "K", "Rb", "Cs"], ["Z", "3", "11", "19", "37", "55"], ["Outer config.", "2s¹", "3s¹", "4s¹", "5s¹", "6s¹"], ["ΔᵢH₁ / kJ mol⁻¹", "520", "496", "419", "403", "374"]], widths=[3.5, 2.5, 2.5, 2.5, 2.5, 2.5])
N.shade_header()
N.bullets(["<b>Down a group ΔᵢH decreases</b>: electron removed from a larger shell, more shielding, smaller Zeff.",
           "<b>Across a period ΔᵢH increases</b> overall: same shielding, Zeff increases. Alkali metal lowest, noble gas highest in each period."])
N.figure(fig["ie_graph"], 13, "First ionization enthalpy across period 2 (textbook Table 7.4)")
N.box("exam", "Irregularities – very important", ["<b>B (801) < Be (899):</b> Be loses a 2s electron; B loses a 2p electron, which penetrates less (is less tightly held) than 2s, so it is removed more easily.",
      "<b>O (1314) < N (1402):</b> N 2p³ has three singly occupied 2p orbitals (stable half-filled, Hund’s rule). O loses an electron from a <b>doubly occupied</b> 2p orbital; electron–electron repulsion makes it easier to remove.",
      "<b>Problem 7.6:</b> Si 780, P 1060, Cl 1255 kJ mol⁻¹. S loses an electron from a doubly occupied 3p orbital, so ΔᵢH(S) < ΔᵢH(P) → close to <b>1000</b>, not 1200 kJ mol⁻¹."])
N.h2("d. Electron gain enthalpy")
N.box("def", "Electron gain enthalpy (ΔegH)", ["Enthalpy change when an electron is added to an <b>isolated gaseous atom in its ground state</b>: X(g) + e⁻ → X⁻(g); ΔegH. Unit kJ mol⁻¹.",
      "It may be negative (exothermic) or positive (endothermic)."])
N.bullets(["<b>Group 17</b>: very high negative values – one electron gives a stable noble gas configuration.",
           "<b>Group 18</b>: high positive values – the added electron must enter a new shell with very low Zeff and high shielding.",
           "Alkali metals have very low negative values. In general the most negative values are at the <b>upper right</b> (excluding group 18).",
           "Trend is less regular than ΔᵢH: <b>more negative across a period</b> (up to group 17) and <b>less negative down a group</b>.",
           "Problem 7.7: Cl more negative than Br (Br adds the electron to a farther shell); F more negative than O (same period, F smaller with higher Zeff).",
           "<b>Exception:</b> F has a less negative ΔegH than Cl – the very small compact 2p shell of F has strong electron–electron repulsion for the incoming electron."])
N.h2("e. Electronegativity (EN)")
N.para("The ability of a <b>covalently bonded atom to attract the shared electron pair</b> towards itself. It is <b>not experimentally measurable</b>; several scales exist, the <b>Pauling scale</b> is most used – <b>Linus Pauling</b> (1922, as printed in the book) assigned 4.0 to fluorine, the most electronegative element.", after=1)
N.table([["Period / Group", "1", "2", "13", "14", "15", "16", "17"], ["1", "H 2.1", "", "", "", "", "", ""], ["2", "Li 1.0", "Be 1.5", "B 2.0", "C 2.5", "N 3.0", "O 3.5", "F 4.0"],
         ["3", "Na 0.9", "Mg 1.2", "Al 1.5", "Si 1.8", "P 2.1", "S 2.5", "Cl 3.0"], ["4", "K 0.8", "", "", "", "", "", "Br 2.8"], ["5", "Rb 0.8", "", "", "", "", "", "I 2.5"], ["6", "Cs 0.7", "", "", "", "", "", "At 2.2"]], widths=[3, 2, 2, 2, 2, 2, 2, 2])
N.shade_header()
N.para("EN depends on the Zeff felt by the bonding electrons: it <b>increases across a period</b> and <b>decreases down a group</b>. EN predicts the nature (polarity) of a bond (Chapter 5).", after=2)
N.box("remember", "Electron gain enthalpy vs electronegativity", ["ΔegH: property of an <b>isolated gaseous atom</b>, an energy, <b>measurable</b> experimentally.",
      "EN: property of a <b>bonded atom</b>, a relative number with no unit, <b>not measurable</b>."])
N.figure(fig["trends"], 15, "Summary of periodic trends")

N.h1("7. Periodic Trends in Chemical Properties")
N.h2("a. Valency")
N.para("The combining power of an element. For main-group elements valency = number of valence electrons, or 8 − number of valence electrons. Valency has no sign; oxidation number has a sign decided by electronegativity. Valency is the same down a group and varies gradually across a period.", after=1)
N.table([["Group", "1", "2", "13", "14", "15", "16", "17", "18"], ["Outer config.", "ns¹", "ns²", "ns²np¹", "ns²np²", "ns²np³", "ns²np⁴", "ns²np⁵", "ns²np⁶"],
         ["Valence electrons", "1", "2", "3", "4", "5", "6", "7", "8"], ["Valency", "1", "2", "3", "4", "3, 5", "2, 6", "1, 7", "0"],
         ["Hydrides", "LiH, NaH, KH", "BeH₂, MgH₂, CaH₂", "B₂H₆, AlH₃, GaH₃", "CH₄, SiH₄, GeH₄", "NH₃, PH₃, AsH₃", "H₂O, H₂S, H₂Se", "HF, HCl, HBr", "–"],
         ["Oxides", "Li₂O, Na₂O, K₂O", "BeO, MgO, CaO", "B₂O₃, Al₂O₃, Ga₂O₃", "CO₂, SiO₂, GeO₂", "N₂O₃, N₂O₅, P₄O₆, P₂O₅, As₂O₃, As₂O₅", "SO₂, SO₃, SeO₂", "OF₂, Cl₂O₇, Br₂O", "–"]], widths=[2.6, 1.7, 1.8, 1.9, 1.8, 2.4, 1.8, 1.8, 1.2])
N.shade_header()
N.para("(Book misprint: Ga oxide printed as Ga₂O₂; correct formula Ga₂O₃.)", after=2)
N.example("Problem 7.8 – Formulae of compounds of Ge (group 14) with S (16) and Br (17)", ["Valencies: Ge 4, S 8 − 6 = 2, Br 8 − 7 = 1",
          "Ge–S: cross-multiply → Ge₂S₄ → empirical formula GeS₂", "Ge–Br: GeBr₄"], "GeS₂ and GeBr₄")
N.h2("b. Metallic and non-metallic character")
N.bullets(["Metals: good electrical conductors, form compounds by <b>losing</b> electrons. Non-metals: poor conductors, form compounds by <b>gaining</b> electrons.",
           "ΔᵢH decreases down a group → metallic character <b>increases down a group</b>; ΔᵢH increases across a period → metallic character <b>decreases across</b>.",
           "ΔegH becomes more negative across a period → non-metallic character increases across and decreases down."])
N.h2("c. Chemical reactivity and nature of oxides")
N.para("Reactivity depends on how easily the nearest inert gas configuration is attained. Elements just before an inert gas react by gaining electrons; those just after react by losing electrons. ΔᵢH is smallest at the extreme left; ΔegH is most negative for the second-last element of a period. So the <b>most reactive elements lie at the extreme left and extreme right</b> (excluding noble gases).", after=1)
N.bullets(["Alkali metals form <b>basic</b> oxides: " + E["naw"] + " (strong base).", "Halogens form <b>acidic</b> oxides: " + E["cl"] + " (strong acid).",
           "Elements in the centre of the main groups give <b>amphoteric</b> (Al₂O₃), <b>neutral</b> (CO, NO) or <b>weakly acidic</b> (CO₂) oxides.",
           "Atomic radii of transition and inner-transition elements change little, so elements of each series have similar chemical properties; their ΔᵢH is intermediate between s- and p-block."])
N.example("Problem 7.9 – Na₂O and Al₂O₃ with HCl and NaOH", [E["na2o"] + ";  Na₂O + NaOH → no reaction → <b>basic oxide</b> (Na at extreme left)",
          E["al"] + ";  " + E["alb"], "Al₂O₃ reacts with both acid and base → <b>amphoteric oxide</b> (Al in the centre of main groups)"], "Na₂O basic, Al₂O₃ amphoteric")

N.h1("Exercise – Short Answers")
N.table([["Q", "Answer"], ["1A", "EN increases across period 2 (Li 1.0 < Be 1.5 < B 2.0 < N 3.0) because Zeff increases and size decreases"],
         ["1B", "Down group 17 a new shell is added and Zeff falls: Cl 99 < Br 114 < I 133 pm"], ["1C", "F⁻ and Na⁺ are isoelectronic (10 e⁻); Na⁺ has larger Z (+11 vs +9) → smaller"],
         ["1D", "Across period 3 ΔᵢH increases and metallic character decreases: Al metal, Si metalloid, P non-metal"],
         ["1E", "Cu²⁺ (3d⁹) has an unpaired d electron → coloured; Zn²⁺ (3d¹⁰) completely filled → colourless"],
         ["2", "A. Ge: [Ar]3d¹⁰4s²4p² (n = 4; 10 + 4 = 14)  B. Po: [Xe]4f¹⁴5d¹⁰6s²6p⁴ (n = 6; group 16)  C. Cu: [Ar]3d¹⁰4s¹ (half/full-filled stability; 1 + 10 = 11)"],
         ["3A", "La to Hg (groups 3–12, period 6): 5d¹⁻¹⁰6s¹⁻² (4f¹⁴ filled for Hf onwards)"], ["3B", "Li (2s¹) large, low Zeff; F small, high Zeff → ΔᵢH 520 vs 1681"],
         ["3C", "Section 5 (Na 3s electron screened by 10 core electrons)"], ["3D", "electron removed from a cation – greater attraction"], ["3E", "same outer configuration"],
         ["3F", "EN – bonded atom, not measurable; ΔegH – isolated atom, measurable"],
         ["4", "A–d  B–c  C–d  D–b  E–a  F–b (3, 12)  G–a  (note: c Al³⁺/B³⁺ and d P³⁻/N³⁻ are also not isoelectronic; only b is)  H–a (13, 31 – group 13)"],
         ["5A", "a. 1s² – He, group 18, period 1  b. 1s²2s²2p⁶ – Ne, group 18, period 2"], ["5B", "a. Fe²⁺  b. Ca²⁺"], ["5C", "a. Li⁺  b. F⁻"],
         ["5D", "a. sulfur (larger)  b. Li 2s¹ loses one electron; Be 2s² loses two"], ["5E–5I", "see definitions and trends above"],
         ["5J", "a. large size, low Zeff  b. stable complete octet/duplet  c. small compact 2p of F – electron repulsion  d. noble gas size is a van der Waals radius (not bonded), which is larger"],
         ["5K", "a. Li₂O most basic  b. CO₂ most acidic  c. Al₂O₃ (amphoteric; B₂O₃ is weakly acidic)"]], widths=[1.8, 15.2])
N.shade_header()

N.h1("Quick Revision")
N.table([["Item", "Key fact"], ["Mendeleev", "1869, 63 elements, atomic mass"], ["Moseley", "1913, X-ray, atomic number"], ["Periods / groups / elements", "7 / 18 / 118"],
         ["Period length", "2, 8, 8, 18, 18, 32, 32"], ["Period number", "n of valence shell"], ["Zeff", "Z − σ; ↑ across, ↓ down"],
         ["Radius", "↓ across, ↑ down; cation < atom < anion"], ["ΔᵢH anomalies", "Be > B, N > O"], ["Most negative ΔegH", "Cl (not F)"], ["Pauling EN of F", "4.0"],
         ["Lanthanoids / actinoids", "Ce–Lu / Th–Lr"], ["Amphoteric oxide", "Al₂O₃"]], widths=[6, 11])
N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Modern periodic law is based on", ["atomic mass", "atomic number", "density", "valency"], "b"), ("Number of elements in period 6", ["8", "18", "32", "14"], "c"),
        ("Element with configuration [Ar]3d¹⁰4s¹ belongs to", ["s-block", "p-block", "d-block", "f-block"], "c"), ("Highest first ionization enthalpy", ["Be", "B", "N", "O"], "c"),
        ("Most negative electron gain enthalpy", ["F", "Cl", "Br", "I"], "b"), ("Largest radius", ["Na⁺", "Mg²⁺", "F⁻", "Al³⁺"], "c"), ("Zeff across a period", ["decreases", "increases", "constant", "zero"], "b"),
        ("Group of element with 3s²3p⁴", ["14", "15", "16", "6"], "c"), ("Transuranium elements are those beyond", ["Pb", "Bi", "U", "Th"], "c"), ("Amphoteric oxide", ["Na₂O", "Al₂O₃", "Cl₂O₇", "CO₂"], "b"),
        ("Most electronegative element", ["O", "Cl", "F", "N"], "c"), ("He is placed in group 18 because", ["it is a gas", "its valence shell is complete", "it has 2p electrons", "it is light"], "b")])
N.answer_key()
N.coverage(["Döbereiner", "Newlands", "Mendeleev", "1869", "63", "Moseley", "1913", "modern periodic law", "IUPAC", "118", "s-block", "p-block", "d-block", "f-block", "Problems 7.1",
    "32", "Helium", "Eu", "Problem 7.3", "alkali metals", "chalcogens", "metalloids", "transition", "Zn, Cd and Hg", "lanthanoid", "actinoid", "rare earth", "transuranium", "Problem 7.4",
    "effective nuclear charge", "Zeff = Z − σ", "screening", "Covalent radius", "Metallic radius", "112 pm", "isoelectronic", "Ionization enthalpy", "B (801)", "O (1314)", "Problem 7.6",
    "Electron gain enthalpy", "Problem 7.7", "Electronegativity", "Pauling", "4.0", "Valency", "Problem 7.8", "amphoteric", "Problem 7.9", "GeS₂"])
out = os.path.join(ROOT, "NOTES", "C11_Ch07_Modern_Periodic_Table", "C11_Ch07_Modern_Periodic_Table_Notes.docx")
print(N.save(out, "Modern Periodic Table – Notes"))
