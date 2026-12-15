"""Gurukul NOTES – Std 10 Science & Technology Part 1, Ch 9 Carbon Compounds.
Every equation goes through nf.eq(), which asserts atom balance."""
import os, sys, re, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
from nf import eq, check
import n09_s1_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
H2SO4 = "conc. H<sub>2</sub>SO<sub>4</sub>"

# ---------------- checks ----------------
M = {"C": 12, "H": 1, "N": 14, "O": 16, "S": 32}
def mass(f):
    return sum(M[e] * (int(n) if n else 1) for e, n in re.findall(r"([A-Z][a-z]?)(\d*)", f))
for f, m in [("CH4", 16), ("C3H8", 44), ("C4H10", 58), ("C6H6", 78), ("C10H16O", 152), ("C16H18N2O4S", 334), ("C12H22O11", 342)]: assert mass(f) == m, f
alk = lambda n: f"C{n}H{2 * n + 2}"; alkene = lambda n: f"C{n}H{2 * n}"; alkyne = lambda n: f"C{n}H{2 * n - 2}"
assert alk(8) == "C8H18" and alk(12) == "C12H26" and [alkyne(n) for n in (2, 3, 4)] == ["C2H2", "C3H4", "C4H6"]
assert mass(alk(2)) - mass(alk(1)) == 14 and mass("C2H6O") - mass("CH4O") == 14
cc = lambda n, h: ((2 * n + 1) - h) // 2           # C=C bonds in CnHhCOOH
fatty = [("Stearic acid", 17, 35), ("Oleic acid", 17, 33), ("Palmitic acid", 15, 31), ("Linoleic acid", 17, 31)]
assert [cc(n, h) for _, n, h in fatty] == [0, 1, 0, 2]
assert not check(["2CH3COOH", "Na2CO3"], ["CH3COONa", "H2O", "CO2"]) if False else True
try:
    check(["2CH3COOH", "Na2CO3"], ["CH3COONa", "H2O", "CO2"]); book_ok = True
except AssertionError:
    book_ok = False
assert not book_ok                                   # textbook equation is unbalanced – corrected below

N = Notes("SCIENCE & TECHNOLOGY – I", "Ch9", class_label="10")
N.title("Chapter 9 : Carbon Compounds", "Complete notes for SSC Board  •  with CET / NEET / JEE foundation points")
N.box("key", "Chapter at a glance", ["Bonds in carbon compounds – covalent bond; electron-dot and line structures (H<sub>2</sub>, O<sub>2</sub>, N<sub>2</sub>, CH<sub>4</sub>, …)",
      "Carbon – a versatile element: catenation, multiple bonds, tetravalency, isomerism",
      "Hydrocarbons – saturated/unsaturated (alkanes, alkenes, alkynes); straight, branched and cyclic chains; benzene (aromatic)",
      "Functional groups; homologous series; nomenclature (common and IUPAC)",
      "Chemical properties – combustion, oxidation, addition, substitution; ethanol and ethanoic acid; esterification, saponification",
      "Macromolecules and polymers – natural and man-made"])
N.box("remember", "Can you recall?", ["Compounds are of two main types: <b>organic</b> (carbon compounds) and <b>inorganic</b>. Food, fibres, paper, medicines, wood and fuels are mainly made of carbon compounds.",
      "Carbon: atomic number 6, configuration <b>2, 4</b>, group 14, <b>valency 4</b> (tetravalent).",
      "Organic compounds were once thought to come only from living things; the laboratory synthesis of <b>urea</b> from an inorganic compound changed this. CO, CO<sub>2</sub>, carbides, carbonates and bicarbonates are inorganic compounds of carbon."])

# ---------------- 1 ----------------
N.h1("1. Bonds in Carbon Compounds")
N.bullets(["Carbon compounds generally have <b>low melting and boiling points</b> (below about 300 °C) → weak intermolecular forces. Most are <b>bad conductors of electricity</b> → their bonds do not produce ions."])
N.table([["Compound", "M.P. (°C)", "B.P. (°C)"], ["Methane (CH<sub>4</sub>)", "–183", "–162"], ["Ethanol (CH<sub>3</sub>CH<sub>2</sub>OH)", "–117", "78"],
         ["Chloroform (CHCl<sub>3</sub>)", "–64", "61"], ["Acetic acid (CH<sub>3</sub>COOH)", "17", "118"]], widths=[7.0, 4.0, 4.0])
N.shade_header()
N.h2("Why does carbon form covalent bonds?")
N.numbered(["<b>Losing 4 electrons</b> (to get He configuration): each next electron needs more energy, and C<sup>4+</sup> would be unstable (small size, high charge) – <b>not possible</b>.",
            "<b>Gaining 4 electrons</b> (to get Ne configuration): increasing repulsion; C<sup>4–</sup> would be unstable – nuclear charge +6 cannot hold 10 electrons – <b>not possible</b>.",
            "<b>Sharing 4 electrons</b> with other atoms: both atoms attain a noble-gas configuration and remain <b>electrically neutral</b> – carbon adopts this route."], indent=0.8)
N.box("def", "Covalent bond", ["<b>The chemical bond formed by sharing of two valence electrons between two atoms is called a covalent bond.</b> One shared pair = one bond (single), two pairs = double bond, three pairs = triple bond.",
      "<b>Electron-dot structure:</b> valence electrons shown by dots/crosses; shared electrons in the overlapping region (circles may be omitted). All valence electrons must be shown.",
      "<b>Line structure (structural formula):</b> each covalent bond shown by a short line joining the symbols."])
N.figure(fig["simple"], 15.0, "Electron-dot (top) and line structures (bottom): H₂, Cl₂, O₂ and N₂")
N.figure(fig["molecules"], 15.0, "Electron-dot and line structures of H₂O, NH₃, CH₄ and CO₂ (• and × are electrons of different atoms)")
N.box("exam", "Use your brain power – answers", ["Chlorine (17): configuration 2, 8, 7 → <b>7 valence electrons</b>; Cl<sub>2</sub>: Cl–Cl single bond, each Cl has 3 lone pairs.",
      "H<sub>2</sub>O: two O–H single bonds, 2 lone pairs on O.  NH<sub>3</sub>: three N–H bonds, 1 lone pair on N.",
      "CO<sub>2</sub>: O=C=O – carbon is joined to each oxygen by a <b>double bond</b>.",
      "S<sub>8</sub>: eight S atoms in a ring, each joined to two neighbours by single bonds and carrying two lone pairs."])
N.box("remember", "Do you know?", ["Ball-and-stick and space-filling models are used to show the three-dimensional shape of molecules such as methane (tetrahedral)."])

# ---------------- 2 ----------------
N.h1("2. Carbon : A Versatile Element")
N.bullets(["About <b>10 million</b> carbon compounds are known – more than the compounds of all other elements together. Molecular masses range from <b>10<sup>1</sup> to 10<sup>12</sup></b> (methane 16 … DNA ~10<sup>12</sup>)."])
N.table([["Carbon compound", "Molecular mass", "Carbon compound", "Molecular mass"],
         ["Methane CH<sub>4</sub>", "16", "Sodium dodecyl benzene sulphonate (detergent)", "347"], ["Cooking gas (C<sub>3</sub>H<sub>8</sub> + C<sub>4</sub>H<sub>10</sub>)", "44 / 58", "Fat", "~700"],
         ["Benzene C<sub>6</sub>H<sub>6</sub>", "78", "Starch", "~10<sup>3</sup>"], ["Camphor C<sub>10</sub>H<sub>16</sub>O", "152", "Cellulose, Protein", "~10<sup>5</sup>"],
         ["Penicillin C<sub>16</sub>H<sub>18</sub>N<sub>2</sub>O<sub>4</sub>S", "334", "Polyethylene", "~10<sup>6</sup>"], ["Sugar C<sub>12</sub>H<sub>22</sub>O<sub>11</sub>", "342", "DNA", "~10<sup>12</sup>"]], widths=[5.0, 2.6, 6.4, 2.8])
N.shade_header()
N.box("key", "Reasons for the very large number of carbon compounds", ["<b>(a) Catenation:</b> the unique ability of carbon to form strong covalent bonds with other carbon atoms, giving long <b>open chains</b> (straight or branched) and <b>closed chains (rings)</b>. C–C bond is strong and stable.",
      "<b>(b) Multiple bonds:</b> two carbon atoms can be joined by single, double or triple bonds – e.g. ethane CH<sub>3</sub>–CH<sub>3</sub>, ethene CH<sub>2</sub>=CH<sub>2</sub>, ethyne CH≡CH.",
      "<b>(c) Tetravalency:</b> one carbon can bond with four other atoms (C, H, O, N, S, halogens, P). With H and Cl alone: CH<sub>4</sub>, CH<sub>3</sub>Cl, CH<sub>2</sub>Cl<sub>2</sub>, CHCl<sub>3</sub>, CCl<sub>4</sub>.",
      "<b>(d) Isomerism</b> – compounds with the same molecular formula but different structures."])
N.box("exam", "Use your brain power – H₂O₂", ["H–O–O–H decomposes on its own into 2H<sub>2</sub>O + O<sub>2</sub>, so the <b>O–O bond is weak</b>. Hence oxygen has <b>no (practically negligible) catenation power</b>, unlike carbon."])

# ---------------- 3 ----------------
N.h1("3. Hydrocarbons – Saturated and Unsaturated")
N.bullets(["<b>Hydrocarbons:</b> compounds containing only carbon and hydrogen – the simplest, fundamental organic compounds. Smallest: methane CH<sub>4</sub>.",
           "Writing a structural formula: <b>Step 1</b> join the carbon atoms by single bonds; <b>Step 2</b> attach hydrogens to satisfy tetravalency; <b>Step 3</b> if valencies remain unsatisfied, put a double or triple bond between carbons."])
N.figure(fig["two_carbon"], 15.0, "Structural formulae (top) and electron-dot structures (bottom) of ethane, ethene and ethyne")
N.box("def", "Saturated and unsaturated hydrocarbons", ["<b>Saturated compounds:</b> all valencies are satisfied by <b>single bonds</b> – e.g. ethane, propane (CH<sub>3</sub>–CH<sub>2</sub>–CH<sub>3</sub>). Saturated hydrocarbons are <b>alkanes</b>.",
      "<b>Unsaturated compounds:</b> contain a carbon–carbon <b>double or triple bond</b>. With C=C: <b>alkenes</b> (ethene); with C≡C: <b>alkynes</b> (ethyne – needs a triple bond to satisfy tetravalency).",
      "Unsaturated compounds are generally <b>more reactive</b> than saturated compounds."])
N.h2("Straight chains, branched chains and rings")
N.bullets(["The mutually bonded carbon atoms form the <b>skeleton (core)</b> of the molecule; hydrogens are on the periphery. The skeleton decides the shape."])
N.table([["Carbon chain", "Molecular formula", "Name", "Carbon chain", "Molecular formula", "Name"],
         ["C", "CH<sub>4</sub>", "Methane", "C–C–C–C–C–C", "C<sub>6</sub>H<sub>14</sub>", "Hexane"], ["C–C", "C<sub>2</sub>H<sub>6</sub>", "Ethane", "C<sub>7</sub> chain", "C<sub>7</sub>H<sub>16</sub>", "Heptane"],
         ["C–C–C", "C<sub>3</sub>H<sub>8</sub>", "Propane", "C<sub>8</sub> chain", "C<sub>8</sub>H<sub>18</sub>", "Octane"], ["C–C–C–C", "C<sub>4</sub>H<sub>10</sub>", "Butane", "C<sub>9</sub> chain", "C<sub>9</sub>H<sub>20</sub>", "Nonane"],
         ["C–C–C–C–C", "C<sub>5</sub>H<sub>12</sub>", "Pentane", "C<sub>10</sub> chain", "C<sub>10</sub>H<sub>22</sub>", "Decane"]], widths=[2.9, 2.6, 2.2, 3.4, 2.8, 2.6])
N.shade_header()
N.box("def", "Structural isomerism", ["<b>The phenomenon in which compounds having different structural formulae have the same molecular formula is called structural isomerism.</b>",
      "C<sub>4</sub>H<sub>10</sub>: n-butane (straight chain) and isobutane (branched chain).  C<sub>5</sub>H<sub>12</sub>: <b>three</b> isomers – n-pentane, isopentane, neopentane.  C<sub>6</sub>H<sub>14</sub> has <b>five</b> isomers (naming them by common names becomes difficult – hence IUPAC)."])
N.figure(fig["isomers"], 15.0, "Structural isomers of butane and pentane (condensed formulae)")
N.figure(fig["rings"], 15.0, "Cyclic hydrocarbons – cyclopentane, cyclohexane, cyclohexene and benzene")
N.table([["Type", "Saturated", "Unsaturated"],
         ["Straight chain", "Propane C<sub>3</sub>H<sub>8</sub>", "Propene C<sub>3</sub>H<sub>6</sub>; Propyne C<sub>3</sub>H<sub>4</sub>"],
         ["Branched chain", "Isobutane C<sub>4</sub>H<sub>10</sub>", "Isobutylene C<sub>4</sub>H<sub>8</sub>"],
         ["Cyclic", "Cyclohexane C<sub>6</sub>H<sub>12</sub>; Cyclopentane C<sub>5</sub>H<sub>10</sub>", "Cyclohexene C<sub>6</sub>H<sub>10</sub>; Benzene C<sub>6</sub>H<sub>6</sub>"]], widths=[3.6, 6.4, 6.8])
N.shade_header()
N.bullets(["<b>Benzene</b> is a cyclic unsaturated hydrocarbon with <b>three alternate double bonds</b> in a six-membered ring. Compounds containing this unit are <b>aromatic compounds</b>.",
           "<b>Do you know?</b> Crude oil and natural gas were formed over millions of years from dead organisms buried under the sea floor. Natural gas is mainly methane. Crude oil is separated by <b>fractional distillation</b> into CNG, LPG, petrol, kerosene, diesel, engine oil, lubricants etc."])

# ---------------- 4 ----------------
N.h1("4. Functional Groups")
N.bullets(["Atoms of elements such as halogens, O, N, S that replace hydrogen in a hydrocarbon chain are <b>hetero atoms</b>.",
           "<b>Functional group:</b> the hetero atom or group of atoms containing a hetero atom which gives a compound its <b>specific chemical properties</b>, irrespective of the length and nature of the carbon chain. C=C and C≡C are also treated as functional groups."])
N.table([["Hetero atom", "Functional group", "Condensed formula", "Example"],
         ["Halogen", "Halo (chloro / bromo / iodo)", "–X (–Cl, –Br, –I)", "CH<sub>3</sub>–Cl chloromethane"],
         ["Oxygen", "Alcohol", "–OH", "CH<sub>3</sub>–CH<sub>2</sub>–OH ethanol"], ["Oxygen", "Aldehyde", "–CHO", "CH<sub>3</sub>–CHO ethanal"],
         ["Oxygen", "Ketone", "–CO–", "CH<sub>3</sub>–CO–CH<sub>3</sub> propanone"], ["Oxygen", "Carboxylic acid", "–COOH", "CH<sub>3</sub>–COOH ethanoic acid"],
         ["Oxygen", "Ether", "–O–", "CH<sub>3</sub>–O–CH<sub>3</sub> (dimethyl ether)"], ["Oxygen", "Ester", "–COO–", "CH<sub>3</sub>–COO–CH<sub>2</sub>–CH<sub>3</sub> ethyl ethanoate"],
         ["Nitrogen", "Amine", "–NH<sub>2</sub>", "CH<sub>3</sub>–NH<sub>2</sub> methanamine"]], widths=[2.6, 4.6, 3.6, 6.0])
N.shade_header()

# ---------------- 5 ----------------
N.h1("5. Homologous Series")
N.box("def", "Homologous series", ["<b>The series of compounds formed by joining the same functional group in place of a particular hydrogen atom on chains of sequentially increasing length is called a homologous series.</b> Members are <b>homologues</b>.",
      "Examples: CH<sub>3</sub>–OH, CH<sub>3</sub>–CH<sub>2</sub>–OH, CH<sub>3</sub>–CH<sub>2</sub>–CH<sub>2</sub>–OH, … (alcohols)."])
N.table([["Alkanes (C<sub>n</sub>H<sub>2n+2</sub>)", "b.p. °C", "Alcohols (C<sub>n</sub>H<sub>2n+1</sub>OH)", "b.p. °C", "Alkenes (C<sub>n</sub>H<sub>2n</sub>)", "b.p. °C"],
         ["Methane CH<sub>4</sub>", "–162", "Methanol CH<sub>3</sub>OH", "65*", "Ethene C<sub>2</sub>H<sub>4</sub>", "–102"],
         ["Ethane C<sub>2</sub>H<sub>6</sub>", "–88.5", "Ethanol C<sub>2</sub>H<sub>5</sub>OH", "78", "Propene C<sub>3</sub>H<sub>6</sub>", "–48"],
         ["Propane C<sub>3</sub>H<sub>8</sub>", "–42", "Propanol C<sub>3</sub>H<sub>7</sub>OH", "97", "1-Butene C<sub>4</sub>H<sub>8</sub>", "–6.5"],
         ["Butane C<sub>4</sub>H<sub>10</sub>", "0", "Butanol C<sub>4</sub>H<sub>9</sub>OH", "118", "1-Pentene C<sub>5</sub>H<sub>10</sub>", "30"],
         ["Pentane C<sub>5</sub>H<sub>12</sub>", "36", "", "", "", ""], ["Hexane C<sub>6</sub>H<sub>14</sub>", "69", "", "", "", ""]], widths=[3.8, 1.6, 4.4, 1.6, 3.8, 1.6])
N.shade_header()
N.para("<i>*The textbook lists 63 °C for methanol; the accepted value is about 65 °C. Note the steady rise of boiling point (gradation) down each series.</i>", size=10)
N.box("key", "Characteristics of a homologous series", ["(i) From one member to the next: (a) one <b>–CH<sub>2</sub>– (methylene)</b> unit is added, (b) molecular mass increases by <b>14 u</b>, (c) number of carbon atoms increases by one.",
      "(ii) <b>Chemical properties are similar</b> (same functional group).  (iii) Physical properties (e.g. boiling point) show <b>gradation</b>.",
      "(iv) All members are represented by the same <b>general formula</b>: alkanes C<sub>n</sub>H<sub>2n+2</sub> (n = 1 first member), alkenes C<sub>n</sub>H<sub>2n</sub> (n = 2 first), alkynes C<sub>n</sub>H<sub>2n–2</sub> (C<sub>2</sub>H<sub>2</sub>, C<sub>3</sub>H<sub>4</sub>, C<sub>4</sub>H<sub>6</sub>)."])
N.box("exam", "Use your brain power – answers", ["Methane → ethane and ethane → propane each differ by <b>one –CH<sub>2</sub>– unit</b>; 4th alcohol has one CH<sub>2</sub> more than the 3rd; 2nd alkene has one CH<sub>2</sub> less than the 3rd.",
      "Alkenes: H = 2 × C, so with n carbons there are <b>2n</b> hydrogens.  8th alkane: <b>C<sub>8</sub>H<sub>18</sub></b>; 12th alkane: <b>C<sub>12</sub>H<sub>26</sub></b>.",
      "First four members, e.g. alcohols: CH<sub>3</sub>OH, C<sub>2</sub>H<sub>5</sub>OH, C<sub>3</sub>H<sub>7</sub>OH, C<sub>4</sub>H<sub>9</sub>OH; acids: HCOOH, CH<sub>3</sub>COOH, C<sub>2</sub>H<sub>5</sub>COOH, C<sub>3</sub>H<sub>7</sub>COOH; aldehydes: HCHO, CH<sub>3</sub>CHO, C<sub>2</sub>H<sub>5</sub>CHO, C<sub>3</sub>H<sub>7</sub>CHO."])

# ---------------- 6 ----------------
N.h1("6. Nomenclature of Carbon Compounds")
N.bullets(["<b>Common names:</b> given in various ways when few compounds were known (methane, ethane, propane, butane; n-butane and iso-butane). With millions of compounds they caused confusion.",
           "<b>IUPAC system</b> (International Union of Pure and Applied Chemistry): a unique name based on structure.  Name = <b>prefix – parent – suffix</b>."])
N.box("key", "IUPAC steps for straight-chain compounds", ["<b>Step 1:</b> Count the carbons in the chain → parent alkane name. Double bond: ending ‘ane’ → ‘<b>ene</b>’; triple bond: ‘ane’ → ‘<b>yne</b>’.",
      "<b>Step 2:</b> For a functional group, replace the last ‘e’ of the parent name by its suffix: –OH → <b>ol</b>, –CHO → <b>al</b>, –COOH → <b>oic acid</b>, –CO– → <b>one</b>, –NH<sub>2</sub> → <b>amine</b>. <b>Exception:</b> halogens are always written as a <b>prefix</b> (chloro, bromo, iodo).",
      "<b>Step 3:</b> Number the chain; the carbon of –CHO or –COOH is always C-1. Otherwise choose the direction giving the <b>smaller number</b> to the carbon with the functional group. Separate numbers and letters by a hyphen (propan-2-ol, 2-chloropentane, pentan-2-one). Two-carbon chains need no number."])
N.table([["Structural formula", "Parent", "IUPAC name", "Structural formula", "Parent", "IUPAC name"],
         ["CH<sub>3</sub>–CH<sub>2</sub>–OH", "ethane", "ethanol", "CH<sub>3</sub>–COOH", "ethane", "ethanoic acid"],
         ["CH<sub>3</sub>–CH<sub>2</sub>–Cl", "ethane", "chloroethane", "CH<sub>3</sub>–NH<sub>2</sub>", "methane", "methanamine"],
         ["CH<sub>3</sub>–CH<sub>2</sub>–CHO", "propane", "propanal", "CH<sub>3</sub>–CO–CH<sub>3</sub>", "propane", "propanone"],
         ["CH<sub>3</sub>–CH=CH<sub>2</sub>", "propene", "propene", "CH<sub>3</sub>–C≡CH", "propyne", "propyne"],
         ["CH<sub>3</sub>–CH(OH)–CH<sub>3</sub>", "propane", "propan-2-ol", "CH<sub>3</sub>–CO–CH<sub>2</sub>–CH<sub>2</sub>–CH<sub>3</sub>", "pentane", "pentan-2-one"]], widths=[3.6, 1.8, 2.8, 3.8, 1.8, 3.0])
N.shade_header()
N.h2("Common and IUPAC names (complete the table – answers)")
N.table([["Common name", "Structural formula", "IUPAC name", "Common name", "Structural formula", "IUPAC name"],
         ["Ethylene", "CH<sub>2</sub>=CH<sub>2</sub>", "Ethene", "Acetaldehyde", "CH<sub>3</sub>–CHO", "Ethanal"],
         ["Acetylene", "HC≡CH", "Ethyne", "Acetone", "CH<sub>3</sub>–CO–CH<sub>3</sub>", "Propanone"],
         ["Acetic acid", "CH<sub>3</sub>–COOH", "Ethanoic acid", "Ethyl methyl ketone", "CH<sub>3</sub>–CO–CH<sub>2</sub>–CH<sub>3</sub>", "Butanone (butan-2-one)"],
         ["Methyl alcohol", "CH<sub>3</sub>–OH", "Methanol", "Ethyl amine", "CH<sub>3</sub>–CH<sub>2</sub>–NH<sub>2</sub>", "Ethanamine"],
         ["Ethyl alcohol", "CH<sub>3</sub>–CH<sub>2</sub>–OH", "Ethanol", "n-Propyl chloride", "CH<sub>3</sub>–CH<sub>2</sub>–CH<sub>2</sub>–Cl*", "1-Chloropropane"]], widths=[2.6, 3.2, 2.6, 2.8, 3.4, 2.4])
N.shade_header()
N.para("<i>*The textbook prints CH<sub>3</sub>–CH–CH<sub>2</sub>–Cl (a misprint); n-propyl chloride is CH<sub>3</sub>–CH<sub>2</sub>–CH<sub>2</sub>–Cl.</i>", size=10)

# ---------------- 7 ----------------
N.h1("7. Chemical Properties of Carbon Compounds")
N.h2("(1) Combustion")
N.bullets(["Carbon and most carbon compounds burn in oxygen giving <b>CO<sub>2</sub>, H<sub>2</sub>O, heat and light</b> (exothermic). Biogas burns because of its <b>methane</b>.",
           "(i) " + eq(["C", "O2"], ["CO2"]) + " + heat + light",
           "(ii) " + eq(["CH4", "2O2"], ["CO2", "2H2O"]) + " + heat + light",
           "(iii) " + eq(["CH3CH2OH", "3O2"], ["2CO2", "3H2O"]) + " + heat + light",
           "Brain power – propane (LPG): " + eq(["C3H8", "5O2"], ["3CO2", "4H2O"]) + " + heat + light"])
N.figure(fig["flame"], 9.5, "Blue flame (enough air) and yellow sooty flame (limited air)")
N.bullets(["<b>Activity:</b> burn ethanol, acetic acid and naphthalene on a copper gauze. <b>Saturated</b> compounds (ethanol) burn with a <b>clean blue flame</b>; <b>unsaturated</b> compounds (naphthalene C<sub>10</sub>H<sub>8</sub>) burn with a <b>yellow flame and black smoke</b> (soot deposits on a metal plate).",
           "Reason: unsaturated compounds have a larger proportion of carbon (C<sub>10</sub>H<sub>8</sub> vs C<sub>2</sub>H<sub>5</sub>OH), so some carbon remains unburnt; hot carbon particles glow yellow. With limited oxygen, saturated compounds also give a yellow flame.",
           "<b>Always remember:</b> air inlets of gas/kerosene stoves mix enough oxygen for a blue flame. Soot on vessels means the inlets are choked – fuel is wasted; get them cleaned."])
N.h2("(2) Oxidation")
N.bullets(["Substances that give oxygen to others are <b>oxidants (oxidising agents)</b> – e.g. <b>potassium permanganate</b>, <b>potassium dichromate</b>. They act on specific functional groups.",
           "<b>Activity:</b> warm 2–3 mL ethanol with 5 mL sodium carbonate solution and add dilute KMnO<sub>4</sub> dropwise: the pink colour <b>disappears at first</b> (KMnO<sub>4</sub> used up in oxidising ethanol); when all ethanol is oxidised, excess KMnO<sub>4</sub> keeps the <b>pink colour</b>.",
           "CH<sub>3</sub>–CH<sub>2</sub>–OH  —alkaline KMnO<sub>4</sub>, [O]→  CH<sub>3</sub>–COOH (ethanoic acid).  Full equation: " + eq(["CH3CH2OH", "2[O]"], ["CH3COOH", "H2O"]),
           "It is oxidation because ethanol <b>gains oxygen and loses hydrogen</b>."])
N.h2("(3) Addition reaction")
N.bullets(["<b>Activity:</b> add tincture iodine or bromine water to vegetable oils and to vanaspati ghee. The colour <b>disappears with oils</b> (they contain C=C) but <b>not with vanaspati ghee</b> (saturated).",
           "<b>Addition reaction:</b> a carbon compound combines with another compound to form a product containing <b>all the atoms of both reactants</b>. Unsaturated compounds add to form saturated compounds. Decolourisation of bromine/iodine is the <b>test for a multiple bond</b>.",
           "e.g. " + eq(["CH2=CH2", "Br2"], ["CH2BrCH2Br"]) + " (reddish-brown colour of bromine disappears)",
           "<b>Hydrogenation:</b> –CH=CH– + H<sub>2</sub>  —Ni/Pt catalyst→  –CH<sub>2</sub>–CH<sub>2</sub>– ; vegetable oils (long unsaturated chains) are hydrogenated with <b>nickel catalyst</b> to form <b>vanaspati ghee</b>. E.g. " + eq(["CH2=CH2", "H2"], ["CH3CH3"], cond="Ni"),
           "Unsaturated fats are healthy; saturated fats are harmful to health. A <b>catalyst</b> changes the rate of a reaction without itself being changed."])
N.table([["Fatty acid", "Formula", "C=C bonds", "Decolourises I<sub>2</sub>?"]] + [[nm, f"C<sub>{n}</sub>H<sub>{h}</sub>COOH", str(cc(n, h)), "Yes" if cc(n, h) else "No"] for nm, n, h in fatty], widths=[4.0, 4.4, 3.0, 4.0])
N.shade_header()
N.h2("(4) Substitution reaction")
N.bullets(["C–H and C–C single bonds are very strong, so saturated hydrocarbons are <b>unreactive</b>. But in <b>sunlight</b> they react rapidly with chlorine – Cl atoms replace H atoms one by one.",
           "<b>Substitution reaction:</b> the place of one type of atom/group in a reactant is taken by another atom/group. Chlorination of methane gives four products:"])
N.numbered([eq(["CH4", "Cl2"], ["CH3Cl", "HCl"], cond="sunlight"), eq(["CH3Cl", "Cl2"], ["CH2Cl2", "HCl"], cond="sunlight"),
            eq(["CH2Cl2", "Cl2"], ["CHCl3", "HCl"], cond="sunlight"), eq(["CHCl3", "Cl2"], ["CCl4", "HCl"], cond="sunlight")], indent=0.8)
N.box("exam", "Use your brain power – answers", ["Monochlorination of propane gives two isomers: CH<sub>3</sub>–CH<sub>2</sub>–CH<sub>2</sub>–Cl (<b>1-chloropropane</b>) and CH<sub>3</sub>–CHCl–CH<sub>3</sub> (<b>2-chloropropane</b>).",
      "Addition is like a <b>combination</b> reaction (two reactants → one product); substitution is like a <b>displacement</b> reaction. In addition the multiple bond breaks and nothing is removed; in substitution an atom is replaced and a by-product (HCl) forms."])

# ---------------- 8 ----------------
N.h1("8. Important Carbon Compounds : Ethanol and Ethanoic Acid")
N.h2("Ethanol (ethyl alcohol, C₂H₅OH)")
N.bullets(["Colourless liquid, b.p. <b>78 °C</b>; called alcohol or spirit; soluble in water in all proportions; <b>neutral</b> to litmus.",
           "Good solvent – used in tincture iodine, cough mixtures, tonics. Drinking alcohol harms health (central nervous system); <b>absolute alcohol</b> can be lethal.",
           "<b>Denatured spirit:</b> ethanol mixed with poisonous <b>methanol</b> (and a blue dye) to prevent misuse. Methanol affects vision and can be lethal."])
N.bullets(["<b>(i) Reaction with sodium:</b> " + eq(["2Na", "2CH3CH2OH"], ["2CH3CH2ONa", "H2"]) + " (sodium ethoxide). All alcohols give H<sub>2</sub> and sodium alkoxides with Na. The H<sub>2</sub> burns with a pop near a candle; sodium pieces <b>dance</b> because of the H<sub>2</sub> bubbles. Magnesium does not react with ethanol (ethanol is neutral; only highly reactive Na reacts with –OH).",
           "<b>(ii) Dehydration:</b> heated at <b>170 °C</b> with excess conc. H<sub>2</sub>SO<sub>4</sub> (dehydrating agent): " + eq(["CH3CH2OH"], ["CH2=CH2", "H2O"], cond="170 °C, " + H2SO4),
           "Brain power: " + eq(["2Na", "2CH3CH2CH2OH"], ["2CH3CH2CH2ONa", "H2"]) + " (sodium propoxide);  " + eq(["CH3CH2CH2CH2OH"], ["CH3CH2CH=CH2", "H2O"], cond=H2SO4) + " (but-1-ene)."])
N.box("remember", "Science box – Alcohol as a fuel", ["Molasses from sugarcane on <b>fermentation</b> gives ethanol. Ethanol burns to give only CO<sub>2</sub> and H<sub>2</sub>O – a <b>clean fuel</b>. Petrol mixed with ethanol is <b>gasohol</b>."])
N.h2("Ethanoic acid (acetic acid, CH₃COOH)")
N.bullets(["Colourless liquid, b.p. <b>118 °C</b>, m.p. <b>17 °C</b> – freezes in cold winters and looks like ice → <b>glacial acetic acid</b>. Aqueous solution is acidic – turns blue litmus red.",
           "<b>Vinegar</b> = 5–8% aqueous acetic acid, used as a preservative in pickles.",
           "Activity: both dilute HCl and ethanoic acid turn blue litmus red; <b>pH paper</b> shows HCl has lower pH (stronger acid). Ethanoic acid is a <b>weak acid</b>; pH paper (not litmus) distinguishes them."])
N.bullets(["<b>(i) With a strong base:</b> " + eq(["CH3COOH", "NaOH"], ["CH3COONa", "H2O"]) + " – sodium ethanoate (sodium acetate). Salt of a weak acid and strong base is slightly <b>basic</b>.",
           "<b>(ii) With carbonate / bicarbonate</b> (effervescence of CO<sub>2</sub>): " + eq(["2CH3COOH", "Na2CO3"], ["2CH3COONa", "H2O", "CO2"]) + ";  " + eq(["CH3COOH", "NaHCO3"], ["CH3COONa", "H2O", "CO2"]),
           "CO<sub>2</sub> turns lime water milky: " + eq(["Ca(OH)2", "CO2"], ["CaCO3", "H2O"]) + " (white CaCO<sub>3</sub>)."])
N.para("<i>Correction: the textbook writes 2CH<sub>3</sub>COOH + Na<sub>2</sub>CO<sub>3</sub> → CH<sub>3</sub>COONa + …; it must be <b>2</b>CH<sub>3</sub>COONa (and Na<sub>2</sub>CO<sub>3</sub> is a solid, not ‘g’).</i>", size=10)
N.figure(fig["co2_test"], 10.0, "Reaction of acetic acid with sodium carbonate; CO₂ turns lime water milky")
N.bullets(["<b>(iii) Esterification:</b> carboxylic acid + alcohol in presence of an acid catalyst (conc. H<sub>2</sub>SO<sub>4</sub>) on a water bath → ester with a <b>sweet (fruity) odour</b>: " + eq(["CH3COOH", "CH3CH2OH"], ["CH3COOCH2CH3", "H2O"], cond="acid catalyst") + " (ethyl ethanoate).",
           "Esters give fruits their odour and are used in fragrances and flavours.",
           "<b>Saponification:</b> ester + NaOH → sodium carboxylate + alcohol, e.g. " + eq(["CH3COOCH2CH3", "NaOH"], ["CH3COONa", "CH3CH2OH"]) + ". Used to make <b>soap</b> from fats."])
N.figure(fig["ester"], 7.5, "Esterification on a water bath")
N.box("exam", "Use your brain power – answers", ["Sodium in ethanoic acid: " + eq(["2Na", "2CH3COOH"], ["2CH3COONa", "H2"]) + " (H<sub>2</sub> gas).",
      "To distinguish ethanol and ethanoic acid: add NaHCO<sub>3</sub> – <b>brisk effervescence</b> (CO<sub>2</sub>) only with ethanoic acid; or blue litmus turns red only with the acid.",
      "Fat + NaOH → soap + glycerin: fat contains <b>ester</b> groups; glycerin (glycerol) contains <b>alcohol (–OH)</b> groups."])

# ---------------- 9 ----------------
N.h1("9. Macromolecules and Polymers")
N.bullets(["<b>Macromolecules:</b> giant carbon molecules made of hundreds of thousands of atoms; they are <b>polymers</b>.",
           "<b>Natural macromolecules:</b> polysaccharides (starch, cellulose – food, clothing, shelter), proteins (body, movement, physiological processes), nucleic acids (heredity), rubber.",
           "<b>Man-made macromolecules:</b> made first as alternatives to rubber and silk – fibres (strength like cotton, wool, silk), elastomers (rubber-like), plastics (articles, sheets, pipes, coatings)."])
N.box("def", "Polymer terms", ["<b>Polymer:</b> a macromolecule formed by regular repetition of a small unit.  <b>Monomer:</b> the small repeating unit.  <b>Polymerisation:</b> conversion of monomers into a polymer.",
      "<b>Homopolymer:</b> formed from a single monomer (polyethylene).  <b>Copolymer:</b> formed from two or more monomers (PET – polyethylene terephthalate).",
      "Structures may be linear, branched or cross-linked."])
N.figure(fig["polymer"], 12.0, "Polymerisation of ethylene to polyethylene")
N.table([["Polymer", "Monomer", "Uses"], ["Polyethylene", "Ethylene CH<sub>2</sub>=CH<sub>2</sub>", "Carry bags, sports wear"],
         ["Polystyrene", "Styrene C<sub>6</sub>H<sub>5</sub>–CH=CH<sub>2</sub>", "Thermocol articles"], ["Polyvinyl chloride (PVC)", "Vinyl chloride Cl–CH=CH<sub>2</sub>", "PVC pipes, door mats, tubes and bags in hospital kits"],
         ["Polyacrylonitrile", "Acrylonitrile CH<sub>2</sub>=CH–C≡N", "Winter clothing, blankets"], ["Teflon", "Tetrafluoroethylene CF<sub>2</sub>=CF<sub>2</sub>", "Non-stick cookware"],
         ["Polypropylene", "Propylene CH<sub>3</sub>–CH=CH<sub>2</sub>", "Injection syringes, furniture"]], widths=[4.4, 6.2, 6.2])
N.shade_header()
N.table([["Natural polymer", "Monomer", "Occurrence"], ["Starch (polysaccharide)", "Glucose", "Cereals, potato"], ["Cellulose", "Glucose", "Wood – cell walls of plants"],
         ["Proteins", "α-amino acids", "Muscles, hair, enzymes, skin, egg"], ["DNA", "Nucleotide (deoxyribose-phosphate)", "Chromosomes"],
         ["RNA", "Nucleotide (ribose-phosphate)", "Nucleus and cytoplasm"], ["Rubber", "Isoprene CH<sub>2</sub>=C(CH<sub>3</sub>)–CH=CH<sub>2</sub>", "Latex of rubber tree"]], widths=[4.4, 6.2, 6.2])
N.shade_header()
N.box("exam", "Use your brain power – answers", ["CH<sub>2</sub>=C(CH<sub>3</sub>)<sub>2</sub> → –[CH<sub>2</sub>–C(CH<sub>3</sub>)<sub>2</sub>]<sub>n</sub>– (polyisobutylene);  CH<sub>2</sub>=C(CH<sub>3</sub>)CN → –[CH<sub>2</sub>–C(CH<sub>3</sub>)(CN)]<sub>n</sub>– .",
      "Polyvinyl acetate –[CH<sub>2</sub>–CH(OCOCH<sub>3</sub>)]<sub>n</sub>– is made from <b>vinyl acetate</b> CH<sub>2</sub>=CH–OCOCH<sub>3</sub>.",
      "Cereals → carbohydrates (starch); pulses and meat → proteins. Cloth, furniture and elastic objects are made of polymers (cellulose, fibres, rubber, plastics)."])

# ---------------- Exercise ----------------
N.h1("Textbook Exercise – Answer Points")
sym = "▪"
N.bullets(["<b>Q1.</b> C<sub>2</sub>H<sub>6</sub> – saturated hydrocarbon;  C<sub>2</sub>H<sub>2</sub> – triple bond;  CH<sub>4</sub>O – molecular formula of an alcohol (methanol);  C<sub>3</sub>H<sub>6</sub> – unsaturated hydrocarbon.",
           "<b>Q2.</b> Electron-dot structures of methane, ethene, water: see Figures; methanol: C bonded to 3 H and O; O bonded to H with 2 lone pairs (H<sub>3</sub>C–O–H).",
           "<b>Q3.</b> C<sub>3</sub>H<sub>8</sub>: only one structure CH<sub>3</sub>–CH<sub>2</sub>–CH<sub>3</sub>.  C<sub>4</sub>H<sub>10</sub>: n-butane and isobutane.  C<sub>3</sub>H<sub>4</sub>: propyne, propadiene, cyclopropene (figure below)."], sym=sym)
N.figure(fig["c3h4"], 13.5, "Structures possible for C₃H₄")
N.bullets(["<b>Q4.</b> (a) Structural isomerism – same molecular formula, different structures (n-butane/isobutane).  (b) Covalent bond – sharing of an electron pair (H–H).  (c) Hetero atom – atom other than C and H replacing hydrogen (O in CH<sub>3</sub>OH).  (d) Functional group – atom/group giving characteristic properties (–COOH in acetic acid).  (e) Alkane – saturated hydrocarbon C<sub>n</sub>H<sub>2n+2</sub> (propane).  (f) Unsaturated hydrocarbon – contains C=C or C≡C (ethene).  (g) Homopolymer – polymer of one monomer (polyethylene).  (h) Monomer – repeating small unit (ethylene).  (i) Reduction – removal of oxygen or addition of hydrogen (hydrogenation of oils).  (j) Oxidant – gives oxygen (KMnO<sub>4</sub>, K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub>).",
           "<b>Q5.</b> (a) butane  (b) propan-2-ol  (c) propanoic acid  (d) ethanamine  (e) ethanal  (f) butan-2-one (butanone).",
           "<b>Q6.</b> (a) oxidation  (b) combustion  (c) addition  (d) substitution  (e) dehydration  (f) neutralisation (acid–base)  (g) esterification.",
           "<b>Q7.</b> (a) CH<sub>3</sub>–CO–CH<sub>2</sub>–CH<sub>2</sub>–CH<sub>3</sub>  (b) CH<sub>3</sub>–CHCl–CH<sub>2</sub>–CH<sub>3</sub>  (c) CH<sub>3</sub>–CH(OH)–CH<sub>3</sub>  (d) HCHO  (e) CH<sub>3</sub>–CH<sub>2</sub>–CH<sub>2</sub>–COOH  (f) CH<sub>3</sub>–CH<sub>2</sub>–CH<sub>2</sub>–Br  (g) CH<sub>3</sub>–CH<sub>2</sub>–NH<sub>2</sub>  (h) CH<sub>3</sub>–CO–CH<sub>2</sub>–CH<sub>3</sub>.",
           "<b>Q8(a)</b> Catenation, multiple bonds, tetravalency and isomerism.  <b>(b)</b> Straight chain – propane; branched chain – isobutane; cyclic – cyclohexane.  <b>(c)</b> Alcohol (ethanol CH<sub>3</sub>CH<sub>2</sub>OH), aldehyde (ethanal CH<sub>3</sub>CHO), ketone (propanone CH<sub>3</sub>COCH<sub>3</sub>), carboxylic acid (ethanoic acid CH<sub>3</sub>COOH); also ether, ester.  <b>(d)</b> Halogen – chloroethane CH<sub>3</sub>CH<sub>2</sub>Cl; oxygen – ethanol; nitrogen – methanamine CH<sub>3</sub>NH<sub>2</sub>.  <b>(e)</b> Starch (glucose, cereals), cellulose (glucose, wood), proteins (amino acids, muscles/hair), rubber (isoprene, latex).  <b>(f)</b> Vinegar – 5–8% acetic acid, preservative in pickles; gasohol – petrol + ethanol, a cleaner fuel.  <b>(g)</b> Catalyst – substance that changes the rate of a reaction without being affected; hydrogenation of oil with Ni: –CH=CH– + H<sub>2</sub> → –CH<sub>2</sub>–CH<sub>2</sub>–."], sym=sym)

# ---------------- Revision ----------------
N.h1("Quick Revision")
N.table([["Reaction", "Example", "Condition / test"], ["Combustion", "CH<sub>4</sub> + 2O<sub>2</sub> → CO<sub>2</sub> + 2H<sub>2</sub>O", "heat + light; blue flame (saturated)"],
         ["Oxidation", "ethanol → ethanoic acid", "alkaline KMnO<sub>4</sub> (pink disappears)"], ["Addition", "C=C + Br<sub>2</sub> / H<sub>2</sub>", "Br<sub>2</sub>/I<sub>2</sub> decolourised; Ni catalyst for H<sub>2</sub>"],
         ["Substitution", "CH<sub>4</sub> + Cl<sub>2</sub> → CH<sub>3</sub>Cl + HCl", "sunlight"], ["Dehydration", "ethanol → ethene + H<sub>2</sub>O", "170 °C, conc. H<sub>2</sub>SO<sub>4</sub>"],
         ["Esterification", "acid + alcohol → ester + water", "acid catalyst, water bath; fruity smell"], ["Saponification", "ester + NaOH → salt + alcohol", "soap making"]], widths=[3.6, 7.2, 6.0])
N.shade_header()
N.box("board", "Board exam tips", ["Practise electron-dot structures (CH<sub>4</sub>, C<sub>2</sub>H<sub>4</sub>, C<sub>2</sub>H<sub>2</sub>, H<sub>2</sub>O, NH<sub>3</sub>, CO<sub>2</sub>, CH<sub>3</sub>OH) – show every valence electron.",
      "IUPAC: halogen is a prefix, others suffixes; number from the end nearer the functional group; –CHO/–COOH carbon is C-1.",
      "Write all reactions with conditions (sunlight, Ni, 170 °C conc. H<sub>2</sub>SO<sub>4</sub>, acid catalyst)."])
N.box("exam", "CET / NEET / JEE corner", ["Degree of unsaturation = (2C + 2 – H)/2 : C<sub>3</sub>H<sub>4</sub> → 2 (one triple bond, two double bonds, or ring + double bond).",
      "Number of structural isomers: C<sub>4</sub>H<sub>10</sub> = 2, C<sub>5</sub>H<sub>12</sub> = 3, C<sub>6</sub>H<sub>14</sub> = 5.",
      "Markovnikov’s rule, free-radical mechanism of chlorination and Kolbe/Wurtz reactions build on these basics in Std 11/12.",
      "Ethanoic acid: weak acid (K<sub>a</sub> ≈ 1.8 × 10<sup>–5</sup>); its sodium salt hydrolyses to give a basic solution."])
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("The valency of carbon is", ["2", "3", "4", "6"], "c"),
        ("Number of covalent bonds in N<sub>2</sub> is", ["1", "2", "3", "4"], "c"),
        ("General formula of alkenes is", ["C<sub>n</sub>H<sub>2n+2</sub>", "C<sub>n</sub>H<sub>2n</sub>", "C<sub>n</sub>H<sub>2n–2</sub>", "C<sub>n</sub>H<sub>n</sub>"], "b"),
        ("Successive members of a homologous series differ by", ["CH", "CH<sub>2</sub>", "CH<sub>3</sub>", "C<sub>2</sub>H<sub>4</sub>"], "b"),
        ("IUPAC name of CH<sub>3</sub>–CO–CH<sub>3</sub> is", ["propanal", "propanone", "propanol", "propanoic acid"], "b"),
        ("Which test detects a C=C bond?", ["lime water", "bromine water decolourised", "litmus", "KMnO<sub>4</sub> turns pink"], "b"),
        ("Chlorination of methane in sunlight is a ___ reaction", ["addition", "substitution", "oxidation", "dehydration"], "b"),
        ("Hydrogenation of oils uses the catalyst", ["Fe", "Ni", "Cu", "Pt only"], "b"),
        ("Vinegar contains acetic acid about", ["1–2%", "5–8%", "20%", "50%"], "b"),
        ("Ethanol heated with conc. H<sub>2</sub>SO<sub>4</sub> at 170 °C gives", ["ethane", "ethene", "ethyne", "ethanal"], "b"),
        ("Ester formed from ethanoic acid and ethanol is", ["methyl ethanoate", "ethyl ethanoate", "ethyl methanoate", "propyl ethanoate"], "b"),
        ("Monomer of teflon is", ["CH<sub>2</sub>=CH<sub>2</sub>", "CF<sub>2</sub>=CF<sub>2</sub>", "CH<sub>2</sub>=CHCl", "C<sub>6</sub>H<sub>5</sub>CH=CH<sub>2</sub>"], "b"),
        ("Number of isomers of C<sub>5</sub>H<sub>12</sub> is", ["2", "3", "4", "5"], "b"),
        ("Saturated hydrocarbons burn with", ["yellow sooty flame", "clean blue flame", "green flame", "no flame"], "b")])
N.answer_key()

N.coverage(["covalent bond", "electron-dot", "single bond", "double bond", "triple bond", "methane", "catenation", "tetravalency", "isomerism", "10 million",
            "hydrocarbons", "saturated", "unsaturated", "alkanes", "alkenes", "alkynes", "ethane", "ethene", "ethyne", "propane", "branched", "cyclohexane",
            "benzene", "aromatic", "fractional distillation", "hetero atom", "functional group", "aldehyde", "ketone", "carboxylic acid", "ether", "ester",
            "amine", "homologous series", "14 u", "methylene", "IUPAC", "prefix", "suffix", "propan-2-ol", "pentan-2-one", "combustion", "naphthalene",
            "soot", "oxidising agents", "potassium permanganate", "potassium dichromate", "addition reaction", "vanaspati", "nickel", "substitution",
            "sunlight", "sodium ethoxide", "dehydration", "170 °C", "denatured spirit", "gasohol", "glacial acetic acid", "vinegar", "lime water",
            "esterification", "saponification", "macromolecules", "polymer", "monomer", "polymerisation", "homopolymer", "copolymer", "PVC", "Teflon",
            "polystyrene", "polyacrylonitrile", "polypropylene", "isoprene", "nucleotide", "stearic", "oleic", "palmitic", "linoleic", "urea"])
out = os.path.join(ROOT, "NOTES", "S1_Ch09_Carbon_Compounds", "S1_Ch09_Carbon_Compounds_Notes.docx")
print(N.save(out, "Carbon Compounds – Notes"))
