"""Gurukul NOTES – Std 10 Science & Technology Part 1, Ch 2 Periodic Classification of Elements."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nf
import n02_s1_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- checks ----------------
close = lambda a, b, t=0.06: abs(a - b) <= t
assert close((6.9 + 39.1) / 2, 23.0) and close((40.1 + 137.3) / 2, 88.7) and close((35.5 + 126.9) / 2, 81.2)
mgcasr, sesete, bemgca = (24.3 + 87.6) / 2, (32.1 + 127.6) / 2, (9.0 + 40.1) / 2
assert abs(mgcasr - 40.1) > 10 and abs(sesete - 79.0) < 1 and abs(bemgca - 24.3) < 0.3          # Can-you-tell triads
assert [2 * n * n for n in (1, 2, 3, 4)] == [2, 8, 18, 32] and 7 * 8 == 56
cfg = lambda z: ", ".join(map(str, F.config(z)))
assert cfg(12) == "2, 8, 2" and F.position(12) == (3, 2) and F.position(4) == (2, 2)                    # Ex Q3
assert [z for z in (3, 14, 2, 11, 15) if len(F.config(z)) == 3] == [14, 11, 15]                          # Ex 4a
assert [z for z in (1, 7, 20, 16, 4, 18) if F.config(z)[-1] == 2 and z != 2] == [20, 4]                  # Ex 4b
R = dict(O=66, B=88, C=77, N=74, Be=111, Li=152, K=231, Na=186, Rb=244, Cs=262)
assert sorted("O B C N Be Li".split(), key=R.get, reverse=True) == ["Li", "Be", "B", "C", "N", "O"]
assert sorted("K Na Rb Cs Li".split(), key=R.get) == ["Li", "Na", "K", "Rb", "Cs"]
assert 1e-12 == 10 ** -12

N = Notes("SCIENCE & TECHNOLOGY – I", "Ch2", class_label="10")
N.title("Chapter 2 : Periodic Classification of Elements", "Complete notes for SSC Board  •  with CET / NEET / JEE foundation points")
N.box("key", "Chapter at a glance", ["Why classify elements?  •  Dobereiner’s triads (1817)  •  Newlands’ law of octaves (1866)",
      "Mendeleev’s periodic table (1869–1872): periodic law, merits, demerits, position of hydrogen",
      "Moseley (1913) and the modern periodic law  •  Long form of the periodic table: periods, groups, s-, p-, d-, f-blocks, zig-zag line",
      "Groups and periods vs electronic configuration  •  Shell capacity 2n<sup>2</sup>",
      "Periodic trends: valency, atomic radius, metallic / non-metallic character, electropositivity, electronegativity",
      "Gradation in the halogen family and in group 2 (reaction with water)"])

# ---------------- 1 ----------------
N.h1("1. Classification of Elements – the Need")
N.box("remember", "Can you recall?", ["<b>Types of matter:</b> elements, compounds and mixtures.  <b>Types of elements:</b> metals, non-metals and metalloids.",
      "<b>Smallest particles of matter:</b> atoms and molecules.",
      "<b>Molecule of an element</b> contains atoms of only <b>one</b> kind (O<sub>2</sub>, N<sub>2</sub>); <b>molecule of a compound</b> contains atoms of <b>two or more</b> kinds (H<sub>2</sub>O, CO<sub>2</sub>)."])
N.bullets(["All atoms of an element are of only one type. Around the year <b>1800</b> only about <b>30 elements</b> were known; today <b>118 elements</b> are known.",
           "As more elements were discovered and more information about their properties was collected, it became difficult to study each element separately. So scientists searched for <b>patterns</b> in the properties to group similar elements together – this is <b>classification</b>.",
           "First classification: <b>metals</b> and <b>non-metals</b>. Later a third class, <b>metalloids</b> (properties in between), was noticed.",
           "As knowledge increased, different scientists tried different methods: Dobereiner → Newlands → Mendeleev → Modern periodic table (Moseley)."])
N.table([["Year", "Scientist (country)", "Basis", "Contribution"],
         ["1817", "Dobereiner (German)", "Atomic mass", "Triads"],
         ["1866", "John Newlands (English)", "Atomic mass", "Law of octaves"],
         ["1869–1872", "Dmitri Mendeleev (Russian)", "Atomic mass + properties", "Periodic law, periodic table of 63 elements"],
         ["1913", "Henry Moseley (English)", "Atomic number (X-ray tube)", "Modern periodic law → long form of periodic table"]], widths=[2.4, 4.6, 4.4, 5.6])
N.shade_header()

# ---------------- 2 ----------------
N.h1("2. Dobereiner’s Triads (1817)")
N.bullets(["German scientist <b>Dobereiner</b> suggested that the properties of elements are related to their <b>atomic masses</b>.",
           "He made groups of <b>three elements</b> having <b>similar chemical properties</b> and called them <b>triads</b>.",
           "In each triad the elements are arranged in <b>increasing order of atomic mass</b>; the atomic mass of the <b>middle element is approximately equal to the mean (average)</b> of the atomic masses of the other two."])
N.eqn(r"$\mathrm{Atomic\ mass\ of\ middle\ element} \approx \dfrac{a + c}{2}$")
N.table([["Triad", "Element 1 (a)", "Mean (a + c)/2", "Element 2 (actual)", "Element 3 (c)"],
         ["Li, Na, K", "Lithium 6.9", "(6.9 + 39.1)/2 = <b>23.0</b>", "Sodium 23.0", "Potassium 39.1"],
         ["Ca, Sr, Ba", "Calcium 40.1", "(40.1 + 137.3)/2 = <b>88.7</b>", "Strontium 87.6", "Barium 137.3"],
         ["Cl, Br, I", "Chlorine 35.5", "(35.5 + 126.9)/2 = <b>81.2</b>", "Bromine 79.9", "Iodine 126.9"]], widths=[2.6, 3.1, 4.4, 3.4, 3.5])
N.shade_header()
N.figure(fig["triads"], 13.5, "Dobereiner’s triads – the middle element’s atomic mass is close to the mean of the other two")
N.example("<i>(Can you tell?)</i> Identify Dobereiner’s triads: (1) Mg 24.3, Ca 40.1, Sr 87.6  (2) S 32.1, Se 79.0, Te 127.6  (3) Be 9.0, Mg 24.3, Ca 40.1",
          [f"(1) Mean of Mg and Sr = (24.3 + 87.6)/2 = {mgcasr:.2f}, which is far from 40.1 → <b>not a triad</b>.",
           f"(2) Mean of S and Te = (32.1 + 127.6)/2 = {sesete:.2f} ≈ 79.0 (Se) → <b>triad</b>.",
           f"(3) Mean of Be and Ca = (9.0 + 40.1)/2 = {bemgca:.2f} ≈ 24.3 (Mg) → <b>triad</b>."], "S–Se–Te and Be–Mg–Ca are triads; Mg–Ca–Sr is not.")
N.box("key", "Limitation of Dobereiner’s triads", ["<b>All the known elements could not be classified into triads.</b> Only a few groups of three fitted the rule."])

# ---------------- 3 ----------------
N.h1("3. Newlands’ Law of Octaves (1866)")
N.bullets(["English scientist <b>John Newlands</b> arranged the elements known at that time in <b>increasing order of atomic masses</b>, starting with the lightest element <b>hydrogen</b> and ending with <b>thorium</b>.",
           "He found that <b>every eighth element had properties similar to those of the first</b>. Examples: <b>sodium</b> is the 8th element from <b>lithium</b>; <b>magnesium</b> resembles <b>beryllium</b>; <b>chlorine</b> resembles <b>fluorine</b>.",
           "He compared this with the <b>octaves in music</b> and called it the <b>Law of Octaves</b>."])
N.box("def", "Do you know? – Saptak and octave", ["Indian music has seven main notes <b>Sa, Re, Ga, Ma, Pa, Dha, Ni</b>; their collection is called <b>‘Saptak’</b>. Frequency increases from Sa to Ni; then the ‘Sa’ of the upper Saptak comes at <b>double the frequency</b> – notes repeat.",
      "Western notes: <b>Do, Re, Mi, Fa, So, La, Ti</b>. ‘Do’ of double frequency comes again at the <b>eighth</b> place – this is the <b>octave</b>."])
N.figure(fig["octaves"], 13.5, "Newlands’ octaves (same colour = similar properties; red box = misplaced Co & Ni)")
N.h2("Limitations of Newlands’ octaves")
N.numbered(["The law was applicable <b>only up to calcium</b>.",
            "He fitted all known elements in a table of <b>7 × 8 = 56 boxes</b>, so he had to put <b>two elements in one box</b>, e.g. <b>Co and Ni</b>, <b>Ce and La</b>.",
            "Elements with <b>different properties were placed under the same note</b>: the metals <b>Co and Ni</b> were placed under ‘Do’ with the <b>halogens</b> (F, Cl, Br), while <b>Fe</b>, which resembles Co and Ni, was placed far away under ‘Ti’ with the non-metals <b>O and S</b>.",
            "There was <b>no provision for newly discovered elements</b>; properties of elements discovered later did not fit the law."])

# ---------------- 4 ----------------
N.h1("4. Mendeleev’s Periodic Table (1869–1872)")
N.bullets(["Russian scientist <b>Dmitri Mendeleev</b> took the fundamental property <b>atomic mass</b> as the standard and arranged the <b>63 elements</b> known then in <b>increasing order of atomic mass</b>.",
           "He then shaped this list into a table according to <b>physical and chemical properties</b>: the <b>molecular formulae of hydrides and oxides</b>, <b>melting points, boiling points and densities</b> of the elements and of their hydrides and oxides.",
           "He found that elements with similar properties <b>repeat after a definite interval</b>. This is the most important step in classification of elements."])
N.box("def", "Mendeleev’s periodic law", ["<b>Properties of elements are a periodic function of their atomic masses.</b>",
      "<b>Groups</b> = vertical columns;  <b>Periods</b> = horizontal rows (Mendeleev called them <i>series</i>)."])
N.h2("Mendeleev’s periodic table (Table 2.3 – part)")
N.table([["Series", "Gr. I", "Gr. II", "Gr. III", "Gr. IV", "Gr. V", "Gr. VI", "Gr. VII", "Gr. VIII"],
         ["Hydride", "–", "–", "–", "RH<sub>4</sub>", "RH<sub>3</sub>", "RH<sub>2</sub>", "RH", "–"],
         ["Oxide", "R<sub>2</sub>O", "RO", "R<sub>2</sub>O<sub>3</sub>", "RO<sub>2</sub>", "R<sub>2</sub>O<sub>5</sub>", "RO<sub>3</sub>", "R<sub>2</sub>O<sub>7</sub>", "RO<sub>4</sub>"],
         ["1", "H = 1", "", "", "", "", "", "", ""],
         ["2", "Li = 7", "Be = 9.4", "B = 11", "C = 12", "N = 14", "O = 16", "F = 19", ""],
         ["3", "Na = 23", "Mg = 24", "Al = 27.3", "Si = 28", "P = 31", "S = 32", "Cl = 35.5", ""],
         ["4", "K = 39", "Ca = 40", "<b>– = 44</b>", "Ti = 48", "V = 51", "Cr = 52", "Mn = 55", "Fe 56, Co 59, Ni 59, Cu 63"],
         ["5", "(Cu = 63)", "Zn = 65", "<b>– = 68</b>", "<b>– = 72</b>", "As = 75", "Se = 78", "Br = 80", ""],
         ["6", "Rb = 85", "Sr = 87", "?Yt = 88", "Zr = 90", "Nb = 94", "Mo = 96", "– = 100", "Ru 104, Rh 104, Pd 106, Ag 108"],
         ["7", "(Ag = 108)", "Cd = 112", "In = 113", "Sn = 118", "Sb = 122", "Te = 125", "J = 127", ""]],
        widths=[1.9, 1.7, 1.6, 1.8, 1.6, 1.6, 1.6, 1.7, 3.5])
N.shade_header()
N.bullets(["R stands for any element of that group. Group I oxides R<sub>2</sub>O (Na<sub>2</sub>O), group IV hydrides RH<sub>4</sub> (CH<sub>4</sub>) etc. – formulae change <b>sequentially</b> along a series.",
           "‘J = 127’ is iodine (German <i>Jod</i>). Blanks ‘–’ are <b>vacant places</b> left for undiscovered elements."], sym="▪")
N.box("def", "Introduction to scientist – Dmitri Mendeleev (1834–1907)", ["Professor in the <b>St. Petersburg University</b>. He made a separate <b>card for every known element</b> showing its atomic mass, and arranged the cards according to atomic masses and properties – this led to the periodic table."])
N.box("exam", "Think about it – answers", ["<b>Predicted atomic masses in vacant places:</b> 44 (group III, series 4), 68 (group III, series 5) and 72 (group IV, series 5).",
      "<b>Symbols with a question mark</b> (uncertain names): ?Yt, ?Di, ?Ce, ?Er, ?La."])
N.h2("Merits of Mendeleev’s periodic table")
N.para("Science is progressive – old inferences may be revised using better methods. Mendeleev believed that the information available was not final, so his table shows these merits:", indent=0.5)
N.numbered(["<b>Atomic masses corrected:</b> some atomic masses were revised to give elements their proper place according to properties. E.g. the atomic mass of <b>beryllium 14.09 was corrected to 9.4</b> and Be was placed <b>before boron</b>.",
            "<b>Vacant places and predictions:</b> he left gaps for undiscovered elements and named them <b>eka-boron, eka-aluminium and eka-silicon</b> with atomic masses <b>44, 68 and 72</b>. He even predicted their properties. They were later discovered as <b>scandium (Sc), gallium (Ga) and germanium (Ge)</b>, and their properties matched the predictions. Due to this success the table was accepted immediately.",
            "<b>Noble gases fitted easily:</b> there was no place for noble gases originally. When He, Ne, Ar were discovered at the end of the 19th century, Mendeleev created a <b>‘zero’ group</b> without disturbing the original table."])
N.table([["Property", "eka-aluminium (E) – predicted", "Gallium (Ga) – actual"], ["1. Atomic mass", "68", "69.7"], ["2. Density (g/cm<sup>3</sup>)", "5.9", "5.94"],
         ["3. Melting point (°C)", "Low", "30.2"], ["4. Formula of chloride", "ECl<sub>3</sub>", "GaCl<sub>3</sub>"], ["5. Formula of oxide", "E<sub>2</sub>O<sub>3</sub>", "Ga<sub>2</sub>O<sub>3</sub>"],
         ["6. Nature of oxide", "Amphoteric", "Amphoteric"]], widths=[5.0, 6.0, 6.0])
N.shade_header()
N.h2("Demerits of Mendeleev’s periodic table")
N.numbered(["<b>Cobalt and nickel:</b> their whole-number atomic mass is the same (59), so there was <b>ambiguity about their sequence</b>.",
            "<b>Isotopes:</b> discovered long after Mendeleev. Isotopes have the <b>same chemical properties but different atomic masses</b> – where to place them? (e.g. Cl-35 and Cl-37 would need different places by mass, but they are chemically identical.)",
            "<b>Non-uniform rise in atomic mass:</b> the increase in atomic mass from one element to the next is not uniform, so it was <b>not possible to predict how many elements</b> could be discovered between two heavy elements.",
            "<b>Position of hydrogen:</b> hydrogen resembles both <b>alkali metals</b> (group I) and <b>halogens</b> (group VII); its correct position could not be decided."])
N.table([["H resembles alkali metals", "", "H resembles halogens", "", ""],
         ["Compounds of H", "Compounds of Na", "Element", "With metals", "With non-metals"],
         ["HCl", "NaCl", "H<sub>2</sub>", "NaH", "CH<sub>4</sub>"], ["H<sub>2</sub>O", "Na<sub>2</sub>O", "Cl<sub>2</sub>", "NaCl", "CCl<sub>4</sub>"],
         ["H<sub>2</sub>S", "Na<sub>2</sub>S", "", "", ""]], widths=[3.4, 3.4, 3.4, 3.4, 3.4])
N.shade_header()
N.box("exam", "Use your brain power – answers", [
      "<b>Isotopes Cl-35 and Cl-37:</b> same chemical properties, so they should be in the <b>same place</b> – but Mendeleev’s mass-based table would put them in different places (a demerit).",
      "<b>Oxides (Mendeleev):</b> Na<sub>2</sub>O, SiO<sub>2</sub>, CaO, CO<sub>2</sub>, Rb<sub>2</sub>O, P<sub>2</sub>O<sub>5</sub>, BaO, Cl<sub>2</sub>O<sub>7</sub>, SnO<sub>2</sub>.",
      "<b>Hydrides:</b> CH<sub>4</sub>, H<sub>2</sub>S, HBr, AsH<sub>3</sub>, HF, H<sub>2</sub>O, NH<sub>3</sub>, HCl."])

# ---------------- 5 ----------------
N.h1("5. Modern Periodic Law (Moseley, 1913)")
N.bullets(["When Mendeleev made his table, nothing was known about the <b>interior of the atom</b>; ‘atomic number’ was only a serial number.",
           "After the discovery of the electron, scientists explored the relation between electron number and atomic number.",
           "In <b>1913</b> English scientist <b>Henry Moseley</b>, using experiments with an <b>X-ray tube</b>, showed that the <b>atomic number (Z) = positive charge on the nucleus = number of protons</b>.",
           "So <b>atomic number is a more fundamental property than atomic mass</b>."])
N.box("def", "Modern periodic law", ["<b>Properties of elements are a periodic function of their atomic numbers.</b>"])
N.box("exam", "How the modern table removes Mendeleev’s defects (Use your brain power)", [
      "<b>Co and Ni:</b> Co (Z = 27) comes before Ni (Z = 28) – order fixed by atomic number.",
      "<b>Isotopes <sup>35</sup>Cl and <sup>37</sup>Cl:</b> both have Z = 17, so both occupy the <b>same place</b>.",
      "<b>Element between Cr (Z = 24) and Mn (Z = 25)?</b> No – atomic numbers are whole numbers in sequence, so no element can come between them (even with mass 53 or 54).",
      "<b>Hydrogen:</b> the ambiguity is <b>not removed</b> even in the modern table; it is usually shown at the top of group 1."])

# ---------------- 6 ----------------
N.h1("6. Modern Periodic Table – the Long Form")
N.bullets(["Elements are arranged in <b>increasing order of atomic numbers</b>. Properties can be predicted more accurately; most drawbacks of Mendeleev’s table are removed (except the position of hydrogen).",
           "<b>7 horizontal rows = periods 1 to 7;  18 vertical columns = groups 1 to 18.</b> Each box is a place for one element; the atomic number is written at the top of the box.",
           "Two rows at the bottom: <b>lanthanide series</b> and <b>actinide series</b>. Total <b>118 boxes</b> → 118 places. All 118 elements are now discovered; the table is completely filled."])
N.figure(fig["table"], 16.5, "Modern periodic table (long form) – blocks, metalloids and the zig-zag line")
N.h2("Blocks of the periodic table")
N.table([["Block", "Groups", "Remarks"], ["s-block", "1 and 2", "Alkali metals (1) and alkaline earth metals (2)"],
         ["p-block", "13 to 18", "Contains metals, all metalloids and all non-metals (except H); zig-zag line lies here"],
         ["d-block", "3 to 12", "<b>Transition elements</b>"], ["f-block", "Lanthanide & actinide series (bottom rows)", "Inner transition elements"]], widths=[2.6, 5.6, 8.8])
N.shade_header()
N.h2("Zig-zag line")
N.bullets(["A zig-zag line can be drawn in the <b>p-block</b>. <b>Metalloids</b> (B, Si, Ge, As, Sb, Te, Po) lie <b>along the border</b> of this line.",
           "All <b>metals</b> lie on the <b>left</b> of the line; all <b>non-metals</b> on the <b>right</b>."])
N.box("def", "Do you know?", ["Uranium has atomic number <b>92</b>. All elements beyond uranium (<b>93 to 118</b>) are <b>man-made</b>; they are <b>radioactive, unstable</b> and have a very short life."])
N.box("remember", "In the modern periodic table …", ["1. Elements are arranged in increasing order of atomic numbers.",
      "2. Vertical columns = <b>groups</b> (18). Chemical properties of elements in a group show <b>similarity and gradation</b>.",
      "3. Horizontal rows = <b>periods</b> (7). Properties <b>change slowly</b> from one end to the other in a period; neighbours differ slightly, distant elements differ widely."])

# ---------------- 7 ----------------
N.h1("7. Electronic Configuration, Groups and Periods")
N.para("It is the <b>electronic configuration</b> of an element that decides its group and period. Number of electrons = atomic number.", indent=0.5)
N.h2("Groups and electronic configuration")
N.bullets(["Group 1 (alkali metals): Li 2,1;  Na 2,8,1;  K 2,8,8,1 – all have <b>1 valence electron</b>.",
           "Group 2 (alkaline earth metals) Be, Mg, Ca: <b>2</b> valence electrons.  Group 17 (halogens) F, Cl: <b>7</b> valence electrons.",
           "<b>Elements in a group have the same number of valence electrons</b> – the outermost shell configuration is characteristic of the group.",
           "Going down a group, <b>one shell is added at a time</b> – the number of shells increases."])
N.h2("Periods and electronic configuration")
N.table([["Period 2", "Li", "Be", "B", "C", "N", "O", "F", "Ne"], ["Config.", "2,1", "2,2", "2,3", "2,4", "2,5", "2,6", "2,7", "2,8"],
         ["Period 3", "Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar"], ["Config.", "2,8,1", "2,8,2", "2,8,3", "2,8,4", "2,8,5", "2,8,6", "2,8,7", "2,8,8"]],
        widths=[2.2] + [1.85] * 8)
N.shade_header()
assert [cfg(z).replace(" ", "") for z in range(3, 11)] == ["2,1", "2,2", "2,3", "2,4", "2,5", "2,6", "2,7", "2,8"]
assert [cfg(z).replace(" ", "") for z in range(11, 19)] == ["2,8," + str(i) for i in range(1, 9)]
N.bullets(["In a period the <b>number of shells is the same</b> (period 2: K, L; period 3: K, L, M), but valence electrons <b>increase by one</b> from left to right as Z increases by one.",
           "<b>Elements with the same number of occupied shells belong to the same period.</b> Period number = number of shells.",
           "Electrons fill the same shell along a period; at the start of the next period a <b>new shell</b> begins to fill – <b>new period, new shell</b>."])
N.figure(fig["shells"], 12.0, "New period, new shell – argon (end of period 3) and potassium (start of period 4)")
N.h2("Number of elements in a period – shell capacity")
N.table([["Shell", "n", "2n<sup>2</sup>", "Electron capacity"], ["K", "1", "2 × 1<sup>2</sup>", "2"], ["L", "2", "2 × 2<sup>2</sup>", "8"],
         ["M", "3", "2 × 3<sup>2</sup>", "18"], ["N", "4", "2 × 4<sup>2</sup>", "32"]], widths=[3, 3, 4, 4])
N.shade_header()
N.bullets(["By shell capacity: period 1 has <b>2</b> elements, period 2 has <b>8</b>.",
           "The M shell can hold 18, but period 3 has <b>only 8 elements</b> because of the <b>law of electron octet</b> (the outermost shell cannot hold more than 8 electrons).",
           "Chemical reactivity depends on the <b>number of valence electrons</b> and the <b>shell number of the valence shell</b> – both are known from the position in the periodic table."])
N.example("An element has configuration 2, 8, 2. Find Z, group, period and the element it resembles: N (7), Be (4), Ar (18), Cl (17).",
          ["Z = 2 + 8 + 2 = <b>12</b> (magnesium).", "2 valence electrons → <b>group 2</b>;  3 shells → <b>period 3</b>.",
           "Be (4) = 2, 2 also has 2 valence electrons → same group."], "Z = 12, group 2, period 3, resembles Be.")

# ---------------- 8 ----------------
N.h1("8. Periodic Trends")
N.para("Regular variation of properties along a period or a group is called a <b>periodic trend</b>. We study three: <b>valency, atomic size, metallic–non-metallic character</b>.", indent=0.5)
N.h2("(a) Valency")
N.bullets(["Valency is determined by the number of <b>valence electrons</b>: if valence electrons are 1–4, valency = number of valence electrons; if 5–8, valency = 8 – valence electrons.",
           "Be (4) = 2, 2 → valency <b>2</b>;  O (8) = 2, 6 → valency 8 – 6 = <b>2</b>.",
           "<b>Across a period</b> (period 2 or 3): valency goes 1, 2, 3, 4, 3, 2, 1, 0 – it first <b>increases to 4 then decreases to 0</b>.",
           "<b>Down a group</b>: valency remains the <b>same</b> (group 1 → 1, group 2 → 2, group 18 → 0) because valence electrons are the same."])
rows = [["Element", "Z", "Configuration", "Valency"] * 2]
for z in range(1, 11):
    r = []
    for zz in (z, z + 10): r += [F.SYM[zz - 1], str(zz), cfg(zz), str(F.valency(zz))]
    rows.append(r)
N.table(rows, widths=[2.0, 0.9, 2.9, 1.7] * 2)
N.shade_header()
assert F.valency(2) == 0 and F.valency(14) == 4 and F.valency(15) == 3 and F.valency(19) == 1 and F.valency(20) == 2
N.h2("(b) Atomic size (atomic radius)")
N.bullets(["Size of an atom is indicated by its <b>radius</b>. <b>Atomic radius</b> = distance between the nucleus and the outermost shell.",
           "Unit: <b>picometre (pm)</b>;  1 pm = 10<sup>-12</sup> m (smaller than a nanometre)."])
N.figure(fig["radius"], 15.0, "Atomic radii (pm): period 2 decreases left to right; group 1 increases downward")
N.box("key", "Reasons (most asked!)", [
      "<b>Across a period – radius decreases:</b> atomic number increases by one at a time, so the <b>nuclear charge increases</b>, but the extra electron enters the <b>same outermost shell</b>. The greater nuclear charge pulls the electrons closer → size decreases. (Li 152 > Be 111 > B 88 > C 77 > N 74 > O 66 pm; biggest Li, smallest O.)",
      "<b>Down a group – radius increases:</b> a <b>new shell is added</b>, so the distance between the outermost electrons and the nucleus increases, <b>in spite of the increased nuclear charge</b>. (Li 152 < Na 186 < K 231 < Rb 244 < Cs 262 pm; biggest Cs, smallest Li.)"])
N.h2("(c) Metallic and non-metallic character")
N.bullets(["In period 3, <b>metals</b> (Na, Mg, Al) are on the <b>left</b>, <b>non-metals</b> (P, S, Cl) on the <b>right</b>, and the metalloid <b>Si</b> lies between. Same pattern in other periods.",
           "In ionic compounds the <b>cation comes from a metal</b> and the <b>anion from a non-metal</b>.",
           "<b>Electropositivity</b> = tendency of an atom to <b>lose</b> valence electrons and form a cation = <b>metallic character</b>.",
           "<b>Electronegativity</b> = tendency of an atom to <b>attract / accept</b> electrons and form an anion = <b>non-metallic character</b>.",
           "Ions so formed have the stable <b>noble-gas configuration</b>."])
N.box("def", "Effective nuclear charge", ["Electrons in the <b>inner shells</b> lie between the nucleus and the valence shell and <b>shield</b> the valence electrons. So the attraction actually felt by valence electrons – the <b>effective nuclear charge</b> – is <b>less than the actual nuclear charge</b>.",
      "Metals have <b>few valence electrons (1 to 3)</b> and a <b>small effective nuclear charge</b> → they lose electrons easily → electropositive."])
N.bullets(["<b>Down a group – metallic character increases:</b> a new shell is added → distance of valence electrons from nucleus increases → effective nuclear charge and attraction decrease → electrons are lost more easily. Also, after losing valence electrons the <b>penultimate shell</b> (a complete octet) becomes outermost, giving the cation special stability.",
           "<b>Across a period – metallic character decreases:</b> same outermost shell, nuclear charge increases and radius decreases → effective nuclear charge increases → tendency to lose electrons decreases.",
           "<b>Across a period – electronegativity (non-metallic character) increases</b>: increasing nuclear charge + decreasing radius hold the valence electrons more strongly, so the atom more readily accepts electrons to form an anion."])
N.figure(fig["trends"], 15.5, "Periodic trends in the modern periodic table (Table 2.10)")
N.box("remember", "Always remember", ["1. Down a group: <b>electropositivity increases</b>, electronegativity decreases.",
      "2. Left to right in a period: <b>electronegativity increases</b>, electropositivity decreases.",
      "3. The <b>larger</b> the electropositivity or electronegativity of an element, the <b>higher its reactivity</b>."])
N.box("exam", "Use your brain power – answers", ["Cause of non-metallic character: tendency to accept electrons due to high effective nuclear charge (electronegativity).",
      "Non-metallic character <b>increases</b> from left to right in a period and <b>decreases</b> down a group."])

# ---------------- 9 ----------------
N.h1("9. Gradation in Group 17 and Group 2")
N.h2("Halogen family (group 17)")
N.bullets(["General formula <b>X<sub>2</sub></b>; 7 valence electrons, valency 1.",
           "Physical state changes down the group: <b>fluorine (F<sub>2</sub>) and chlorine (Cl<sub>2</sub>) – gases;  bromine (Br<sub>2</sub>) – liquid;  iodine (I<sub>2</sub>) – solid</b>."])
N.h2("Alkaline earth metals (group 2) with water – Do you know?")
N.eqn(r"$\mathrm{M + 2H_2O \longrightarrow M(OH)_2 + H_2}$")
N.bullets(["Down the group <b>Be → Mg → Ca → Sr → Ba</b>, reactivity increases, so this reaction becomes easier.",
           "<b>Be</b> does not react with water.  <b>Mg</b> reacts with <b>steam</b>.  <b>Ca, Sr, Ba</b> react with water at room temperature with <b>increasing rates</b>.",
           nf.eq(["Ca", "2H2O"], ["Ca(OH)2", "H2"]),
           nf.eq(["Ba", "2H2O"], ["Ba(OH)2", "H2"]),
           nf.eq(["Mg", "H2O"], ["MgO", "H2"], "steam", "Mg with steam gives the oxide")])

# ---------------- exercise ----------------
N.h1("Textbook Exercise – Answer Points")
N.bullets(sym="▪", items=[
    "<b>Q1. Match:</b> (i) Triad – c. average of 1st and 3rd atomic mass – 5. Dobereiner;  (ii) Octave – d. 8th element similar to 1st – 3. Newlands;  (iii) Atomic number – e. positive charge on the nucleus – 6. Moseley;  (iv) Period – f. sequential change in molecular formulae – 1. Mendeleev;  (v) Nucleus – b. concentrated mass and positive charge – 4. Rutherford;  (vi) Electron – a. lightest negatively charged particle – 2. Thomson.",
    "<b>Q2.</b> (a) <b>1</b>  (b) <b>Group 2</b>  (c) <b>Na</b> (XCl, high-melting ionic solid → X is an alkali metal)  (d) <b>p-block</b>.",
    "<b>Q3.</b> (a) 12  (b) group 2  (c) period 3  (d) Be (4) – both have 2 valence electrons.",
    "<b>Q4a.</b> Li 2,1; Si 2,8,4; He 2; Na 2,8,1; P 2,8,5 → period 3: <b>Si, Na, P</b> (three shells).",
    "<b>Q4b.</b> H 1; N 2,5; Ca 2,8,8,2; S 2,8,6; Be 2,2; Ar 2,8,8 → group 2: <b>Ca, Be</b> (2 valence electrons).",
    "<b>Q4c.</b> N, C, O, B, Al → most electronegative <b>O</b> (rightmost in period 2).   <b>Q4d.</b> Be, C, O, B, Al → most electropositive <b>Al</b> (period 3, group 13 – lower and more to the left than B).",
    "<b>Q4e.</b> Na, P, Cl, Si, Mg (all period 3) → largest atom <b>Na</b>.   <b>Q4f.</b> K, Li, Na, Be → smallest atom <b>Be</b> (period 2, right of Li).",
    "<b>Q4g.</b> Al, Si, Na, Mg, S → highest metallic character <b>Na</b>.   <b>Q4h.</b> C, Li, F, N, O → highest non-metallic character <b>F</b>.",
    "<b>Q5.</b> (a) smallest atom – hydrogen (H)  (b) smallest atomic mass – hydrogen (H)  (c) most electronegative – fluorine (F)  (d) noble gas with smallest radius – helium (He)  (e) most reactive non-metal – fluorine (F).",
    "<b>Q6. Short notes:</b> (a) Mendeleev’s periodic law – statement + basis (atomic mass, formulae of oxides/hydrides) + groups/periods + merits.  (b) Structure of modern table – 7 periods, 18 groups, 118 boxes, lanthanides/actinides, s/p/d/f blocks, zig-zag line.  (c) Isotopes – no proper place in Mendeleev’s table (different masses, same properties); in modern table same Z → same place.",
    "<b>Q7. Reasons:</b> (a) and (c) – see ‘Reasons’ box in Section 8(b).  (b) Across a period, effective nuclear charge increases and radius decreases, so the tendency to lose electrons decreases.  (d) Same group → same number of valence electrons → same valency.  (e) Law of electron octet: the outermost shell can hold at most 8 electrons, so period 3 (filling the M shell as outermost) has only 8 elements.",
    "<b>Q8.</b> (a) Period 3  (b) Group 18 (noble gases)  (c) Halogens (group 17)  (d) Alkali metals (group 1)  (e) Alkaline earth metals (group 2)  (f) Boron (B) and silicon (Si)  (g) P, S, Cl, Ar  (h) Carbon (C) and silicon (Si)."])
assert F.valency(6) == 4 and F.valency(14) == 4

# ---------------- revision ----------------
N.h1("Quick Revision")
N.table([["Point", "Mendeleev’s table", "Modern table"], ["Basis", "Atomic mass", "Atomic number"], ["Number of groups", "8 (+ zero group later)", "18"],
         ["Periods", "Series (12 in his table)", "7"], ["Isotopes", "No proper place", "Same place (same Z)"], ["Co / Ni order", "Ambiguous", "Co (27) before Ni (28)"],
         ["Hydrogen", "Uncertain", "Still uncertain"], ["Prediction of new elements", "Yes – eka-B, eka-Al, eka-Si", "All 118 known"]], widths=[4.6, 6.2, 6.2])
N.shade_header()
N.box("board", "Board exam tips", ["Most asked: merits/demerits of Mendeleev’s table, gallium table, reasons for trends, position of isotopes and hydrogen, Q4-type ‘find from configuration’.",
      "For ‘from the given atomic numbers’ questions always first <b>write configurations</b>, then decide period (number of shells) and group (valence electrons).",
      "Draw the trend diagram (Table 2.10) with arrows when asked to explain trends."])
N.box("exam", "CET / NEET / JEE corner", ["Remember: F is the most electronegative element; He is the smallest atom. Periodic table and trends are the base of ionisation enthalpy, electron gain enthalpy and electronegativity (Std 11 Ch 7).",
            "Group number for p-block = 10 + number of valence electrons (e.g. Cl: 10 + 7 = 17)."])
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Dobereiner’s triads were based on", ["atomic number", "atomic mass", "valency", "density"], "b"),
        ("Newlands’ law of octaves was applicable up to", ["calcium", "iron", "zinc", "thorium"], "a"),
        ("Mendeleev arranged how many elements?", ["30", "56", "63", "118"], "c"),
        ("Eka-aluminium was later named", ["scandium", "gallium", "germanium", "aluminium"], "b"),
        ("Modern periodic law is based on", ["atomic mass", "atomic number", "neutron number", "density"], "b"),
        ("The number of groups in the modern periodic table is", ["7", "8", "16", "18"], "d"),
        ("Transition elements belong to the", ["s-block", "p-block", "d-block", "f-block"], "c"),
        ("Which of these has the largest atomic radius?", ["Li", "Na", "K", "Cs"], "d"),
        ("Valency of an element with configuration 2, 8, 6 is", ["6", "2", "8", "4"], "b"),
        ("Bromine at room temperature is a", ["solid", "liquid", "gas", "plasma"], "b"),
        ("Electronegativity across a period from left to right", ["decreases", "increases", "remains same", "first increases then decreases"], "b"),
        ("Which group 2 metal does not react with water?", ["Be", "Mg", "Ca", "Ba"], "a"),
        ("Elements with atomic number 93 to 118 are", ["natural and stable", "man-made and radioactive", "noble gases", "metalloids"], "b")])
N.answer_key()
assert F.valency(16) == 2

N.coverage(["118", "1800", "metalloids", "Dobereiner", "triads", "Newlands", "octaves", "Saptak", "thorium", "56 boxes", "Co and Ni", "Mendeleev",
            "63 elements", "St. Petersburg", "eka-boron", "eka-aluminium", "eka-silicon", "scandium", "gallium", "germanium", "9.4", "zero", "isotopes",
            "hydrogen", "Moseley", "X-ray", "atomic number", "long form", "lanthanide", "actinide", "s-block", "p-block", "d-block", "f-block", "transition",
            "zig-zag", "uranium", "man-made", "new shell", "2n", "octet", "valency", "picometre", "atomic radius", "electropositivity", "electronegativity",
            "effective nuclear charge", "penultimate", "halogen", "liquid", "steam", "(OH)", "Rutherford", "Thomson"])
out = os.path.join(ROOT, "NOTES", "S1_Ch02_Periodic_Classification", "S1_Ch02_Periodic_Classification_Notes.docx")
print(N.save(out, "Periodic Classification of Elements – Notes"))
