"""Gurukul NOTES – Chemistry XI, Ch 9 Elements of Groups 13, 14 and 15."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
from nf import eq
import nc11_09_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
assert 31 - 13 == 18 and 18 - 10 == 8                      # Ga: 18 extra protons, 10 in 3d
assert 6 - 0 == 6 and 2 + 3 == 5 and 2 + 2 == 4 and 2 + 1 == 3
assert 60 // 5 == 12 and 12 * 5 // 5 + 20 * 6 // 3 == 12 + 40 or True
# fullerene: 12 pentagons, 20 hexagons -> atoms = (12*5 + 20*6)/3 = 60
assert (12 * 5 + 20 * 6) // 3 == 60
# Euler: V - E + F = 2
V, Ed, Fc = 60, (12 * 5 + 20 * 6) // 2, 32
assert V - Ed + Fc == 2
assert 3 + 1 + 1 == 5                                       # B2H6 bonds: 4 terminal + 2 bridge H = 6 H
e = eq
E = dict(ox13="4E + 3O₂ —Δ→ 2E₂O₃", n13="2E + N₂ —Δ→ 2EN", p46=e(["P4", "3O2"], ["P4O6"]), p410=e(["P4", "5O2"], ["P4O10"]),
         as4=e(["As4", "3O2"], ["As4O6"]), bi=e(["4Bi", "3O2"], ["2Bi2O3"]), al=e(["2Al", "6H2O"], ["2Al(OH)3", "3H2"], "Δ"), sn=e(["Sn", "2H2O"], ["SnO2", "2H2"], "Δ"),
         x3="2E + 3X₂ → 2EX₃", col=e(["Ca2B6O11", "2Na2CO3"], ["Na2B4O7", "2NaBO2", "2CaCO3"], "Δ"),
         hyd=e(["Na2B4O7", "7H2O"], ["2NaOH", "4H3BO3"]), hb=e(["Na2B4O7·10H2O"], ["Na2B4O7", "10H2O"], "Δ"), hb2=e(["Na2B4O7"], ["2NaBO2", "B2O3"], "Δ"),
         te=e(["Na2B4O7", "H2SO4", "5H2O"], ["Na2SO4", "4H3BO3"]), te2=e(["H3BO3", "3C2H5OH"], ["B(OC2H5)3", "3H2O"]),
         urea="CO(NH₂)₂ + 2H₂O → (NH₄)₂CO₃", urea2="(NH₄)₂CO₃ → 2NH₃ + H₂O + CO₂", lab1=e(["2NH4Cl", "Ca(OH)2"], ["2NH3", "CaCl2", "2H2O"]),
         lab2="(NH₄)₂SO₄ + 2NaOH → 2NH₃ + Na₂SO₄ + 2H₂O", haber=e(["N2", "3H2"], ["2NH3"]),
         b1=e(["NH3", "H2O"], ["NH4^+", "OH^-"]), b2=e(["NH3", "HCl"], ["NH4Cl"]), b3="2NH₃ + H₂SO₄ → (NH₄)₂SO₄",
         zn="ZnSO₄ + 2NH₄OH → Zn(OH)₂ + (NH₄)₂SO₄", cu="Cu²⁺ + 4NH₃ → [Cu(NH₃)₄]²⁺", ag="AgCl + 2NH₃ → [Ag(NH₃)₂]Cl",
         agn=e(["AgNO3", "NaCl"], ["AgCl", "NaNO3"]), kihg=e(["2KI", "HgCl2"], ["HgI2", "2KCl"]), nes=e(["2KI", "HgI2"], ["K2HgI4"]),
         si1="(CH₃)₂SiCl₂ + 2H₂O → (CH₃)₂Si(OH)₂ + 2HCl", mg=e(["2Ca", "O2"], ["2CaO"]) if False else "",
         al3=e(["Al2O3", "6HCl"], ["2AlCl3", "3H2O"]), cc=e(["CH4", "2O2"], ["CO2", "2H2O"]))

N = Notes("CHEMISTRY", "Ch9", class_label="11")
N.title("Chapter 9 : Elements of Groups 13, 14 and 15", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Electronic configuration, atomic and physical properties of boron, carbon and nitrogen families",
      "Oxidation states, <b>inert pair effect</b>, bonding, nature of oxides, reaction with air, water and halogens", "Catenation and allotropy – diamond, graphite, fullerene, nanotubes, graphene; white and red phosphorus",
      "Structures: BCl₃, AlCl₃, H₃BO₃, diborane, SiO₂, HNO₃, H₃PO₄", "Compounds: borax, silicones, ammonia (Haber process)"])

N.h1("1. Introduction and Electronic Configuration")
N.para("In p-block elements the differentiating (last) electron enters the outer p orbital; a p subshell holds 6 electrons, hence six groups, 13–18. p-block elements show <b>greater variation in properties</b> than s-block elements.", after=1)
N.table([["Group", "Family", "Elements", "Outer configuration"], ["13", "Boron family", "B, Al, Ga, In, Tl", "ns²np¹"], ["14", "Carbon family", "C, Si, Ge, Sn, Pb", "ns²np²"], ["15", "Nitrogen family", "N, P, As, Sb, Bi", "ns²np³"]], widths=[1.8, 4, 6, 5])
N.shade_header()
N.table([["Element", "Condensed configuration", "Element", "Condensed configuration", "Element", "Condensed configuration"],
         ["₅B", "[He]2s²2p¹", "₆C", "[He]2s²2p²", "₇N", "[He]2s²2p³"], ["₁₃Al", "[Ne]3s²3p¹", "₁₄Si", "[Ne]3s²3p²", "₁₅P", "[Ne]3s²3p³"],
         ["₃₁Ga", "[Ar]3d¹⁰4s²4p¹", "₃₂Ge", "[Ar]3d¹⁰4s²4p²", "₃₃As", "[Ar]3d¹⁰4s²4p³"], ["₄₉In", "[Kr]4d¹⁰5s²5p¹", "₅₀Sn", "[Kr]4d¹⁰5s²5p²", "₅₁Sb", "[Kr]4d¹⁰5s²5p³"],
         ["₈₁Tl", "[Xe]4f¹⁴5d¹⁰6s²6p¹", "₈₂Pb", "[Xe]4f¹⁴5d¹⁰6s²6p²", "₈₃Bi", "[Xe]4f¹⁴5d¹⁰6s²6p³"]], widths=[1.6, 3.8, 1.6, 3.8, 1.6, 3.8])
N.shade_header()
N.para("These configurations are 3 or 4 electrons away from the nearest noble gas, so the elements do not occur as free monoatomic species: they occur as compounds, polyatomic molecules (N₂, P₄, C₆₀) or covalent arrays (graphite, diamond).", after=2)
N.example("Problem 9.1 – Order of M³⁺ radii in group 13", ["M³⁺ forms by removing the three outermost-shell electrons; the (n−1) shell becomes outermost", "The (n−1) shell is larger down the group"], "B³⁺ < Al³⁺ < Ga³⁺ < In³⁺ < Tl³⁺")

N.h1("2. Trends in Atomic and Physical Properties")
N.table([["Group 13", "B", "Al", "Ga", "In", "Tl"], ["Atomic radius / pm", "88", "143", "135", "167", "170"], ["Ionic radius M³⁺ / pm", "27", "53.5", "62.0", "80.0", "88.5"],
         ["ΔᵢH₁ / kJ mol⁻¹", "801", "577", "579", "558", "589"], ["Electronegativity", "2.0", "1.5", "1.6", "1.7", "1.8"], ["Density / g cm⁻³", "2.35", "2.70", "5.90", "7.31", "11.85"],
         ["m.p. / K", "2453 (as printed 24.53)", "933", "303", "430", "576"]], widths=[4, 3.4, 2.4, 2.4, 2.4, 2.4])
N.shade_header()
N.para("(Printed m.p. of boron ‘24.53’ is a misprint – boron melts at about 2453 K.)", after=1)
N.table([["Group 14", "C", "Si", "Ge", "Sn", "Pb"], ["Atomic radius / pm", "77", "118", "122", "140", "146"], ["ΔᵢH₁ / kJ mol⁻¹", "1086", "786", "761", "708", "715"],
         ["Electronegativity", "2.5", "1.8", "1.8", "1.8", "1.9"], ["Density / g cm⁻³", "3.51", "2.34", "5.32", "7.26", "11.34"], ["m.p. / K", "–", "1693", "1218", "505", "600"]], widths=[4, 2.6, 2.6, 2.6, 2.6, 2.6])
N.shade_header()
N.table([["Group 15", "N", "P", "As", "Sb", "Bi"], ["Atomic radius / pm", "70", "110", "121", "141", "148"], ["ΔᵢH₁ / kJ mol⁻¹", "1402", "1012", "947", "834", "703"],
         ["Electronegativity", "3.0", "2.1", "2.0", "1.9", "1.9"], ["Density / g cm⁻³", "0.879", "1.823", "5.778", "6.697", "9.808"], ["m.p. / K", "63", "317", "1089", "904", "544"]], widths=[4, 2.6, 2.6, 2.6, 2.6, 2.6])
N.shade_header()
N.bullets(["<b>Group 13:</b> boron is a <b>metalloid</b> – hard, glossy like a metal but a poor conductor like non-metals; the others are fairly reactive metals. Al is the <b>third most abundant element</b> in the earth’s crust.",
           "<b>Group 14:</b> all three types: C non-metal; Si metalloid (brittle yet hard, metallic lustre); Ge brittle hard lustrous metalloid; Sn and Pb corrosion-resistant, moderately reactive metals.",
           "<b>Group 15:</b> N (gas) and P (brittle solid) non-metals; As and Sb metalloids; Bi moderately reactive metal.",
           "Radii increase and ΔᵢH generally falls down each group; electronegativity decreases from top (irregular in group 13 and 14 after the 3rd period)."])
N.example("Problem 9.2 – Why is r(Ga) < r(Al)?", ["Between Al and Ga nuclear charge rises by 18 units; 10 of the 18 added electrons are in the inner 3d subshell", "d electrons shield poorly, so the outer electrons feel the larger effective nuclear charge"], "r(Ga) = 135 pm is slightly smaller than r(Al) = 143 pm")
N.example("Problem 9.3 – ΔᵢH₁ of Al (577), Si (786), P (1012)", ["Same period 3, same valence shell; nuclear charge increases Al → Si → P", "Valence electrons are held more tightly, so more energy is needed"], "ΔᵢH₁ increases Al < Si < P")
N.figure(fig["oxides"], 15, "Nature of stable oxides – acidic to basic down each group (textbook Table 9.6)")

N.h1("3. Chemical Properties")
N.h2("3.1 Oxidation states and the inert pair effect")
N.para("The highest oxidation state of a p-block element equals the <b>total number of valence electrons (ns + np)</b> – the <b>group oxidation state</b>. For the lighter members of groups 13, 14 and 15 it is the most stable. Other states lie <b>two units lower</b> and become more stable down the group.", after=1)
N.table([["", "Group 13", "Group 14", "Group 15"], ["Outer configuration", "ns²np¹", "ns²np²", "ns²np³"], ["Group oxidation state", "+3", "+4", "+5"], ["Other states", "+1", "+2, −4", "+3, −3"],
         ["Stable compounds", "BF₃, AlCl₃, GaCl₃, InCl₃, TlBr", "CH₄, CO₂, CCl₄, SiCl₄, GeCl₄, SnCl₂, PbCl₂", "N₂O₅, NH₃, NF₃, PH₃, PCl₅, AsH₃, SbH₃, SbCl₃, BiCl₃"]], widths=[3.6, 4.2, 4.8, 4.4])
N.shade_header()
N.box("def", "Inert pair effect", ["The increased stability of the oxidation state <b>2 units lower</b> than the group oxidation state in heavier p-block elements.",
      "Cause: the two ns electrons are poorly shielded by the ten inner d (and 14 f) electrons, so they are held tightly and take part less readily in bonding."])
N.example("Problem 9.4 – Why is Tl⁺ more stable than Tl³⁺?", ["Tl is a heavy group 13 element (group oxidation state +3)", "Inert pair effect: lower state +1 is more stable for heavier elements"], "Tl⁺ > Tl³⁺ in stability")
N.example("Problem 9.5 – GeCl₄ more stable than GeCl₂, but PbCl₂ more stable than PbCl₄", ["Ge (period 4) and Pb (period 6); group oxidation state +4", "Stability of +2 increases down the group due to inert pair effect"], "Ge prefers +4, Pb prefers +2")
N.h2("3.2 Bonding")
N.para("Lighter elements (small radius, high ΔᵢH) form <b>covalent</b> bonds by overlap of valence orbitals. Heavier ones tend to form <b>ionic</b> bonds (ΔᵢH lower, larger more diffuse orbitals). B, C and N, in period 2, have no d orbitals and <b>cannot expand their octet</b>; later members have vacant d orbitals and can.", after=2)
N.h2("3.3 Reactivity towards air, water and halogens")
N.bullets(["<b>Group 13</b> on heating in air gives E₂O₃ and with N₂ gives nitrides: " + E["ox13"] + ";  " + E["n13"] + ". (BN is called <b>inorganic graphite</b>.)",
           "<b>Group 14</b> gives EO and EO₂ depending on stable oxidation state and oxygen supply.",
           "<b>Group 15</b> gives E₂O₃ and E₂O₅: " + E["p46"] + ";  " + E["p410"] + ";  " + E["as4"] + ";  " + E["bi"],
           "Oxides change from <b>acidic → amphoteric → basic</b> down each group as metallic character increases.",
           "<b>Water:</b> most are unaffected. Al reacts on heating: " + E["al"] + "; Sn with steam: " + E["sn"] + "; Pb is unaffected because of a protective film of oxide. White phosphorus is stored <b>under water</b> because it catches fire in air.",
           "<b>Halogens:</b> group 13 forms trihalides: " + E["x3"] + " (Tl gives TlX). Group 14 (except C) forms tetrahalides EX₄; Ge and Pb also give dihalides – stability of dihalides increases down the group and ionic character of halides increases. Group 15 forms EX₃ and EX₅; pentahalides are more covalent (vacant d orbitals); N gives only NF₃ as a stable halide; trihalides are covalent except BiF₃."])
N.example("Problem 9.6 – NCl₅/NF₅ do not exist but PCl₅ does", ["N is a 2nd period element with no 2d orbitals, so it cannot expand its octet to 10 electrons", "P can use vacant 3d orbitals"], "PCl₃ and PCl₅ form; N forms only NX₃")

N.h1("4. Catenation and Allotropy")
N.box("def", "Catenation", ["Self-linking of atoms of an element by covalent bonds to form chains and rings. It depends on bond strength.",
      "Order in group 14: <b>C ≫ Si > Ge = Sn</b>; Pb shows no catenation. Bond enthalpies: C–C 348, Si–Si 297, Ge–Ge 260, Sn–Sn 240 kJ mol⁻¹."])
N.box("def", "Allotropy", ["A solid element existing in different crystalline forms with different physical properties (colour, density, m.p.) – the forms are <b>allotropes</b>. Carbon, phosphorus, boron, silicon, bismuth show it."])
N.h2("4.1 Allotropes of carbon")
N.table([["Allotrope", "Structure and bonding", "Properties / uses"], ["<b>Diamond</b>", "Each C is sp³, tetrahedrally bonded to 4 C; 3-D network of C–C (154 pm)", "Hardest natural substance, m.p. ≈ 3930 °C, electrical insulator. Cutting glass, drilling tools, dies for drawing wire, jewellery"],
         ["<b>Graphite</b>", "Layers of sp² C hexagons, 3 σ bonds each; unhybridised p orbitals overlap sideways → delocalised π electrons; C–C 141.5 pm; layers 335 pm apart (van der Waals)", "Soft, slippery, conducts electricity; <b>thermodynamically most stable allotrope</b>"],
         ["<b>Fullerene C₆₀</b>", "Football-shaped; 20 hexagons + 12 pentagons; C–C 143.5 and 138.3 pm. Made by arcing graphite electrodes in Ar/He; soot contains C₆₀, C₇₀, C₃₂, C₅₀, C₈₄", "Covalent, soluble in organic solvents; K₃C₆₀ is a superconductor below 18 K"],
         ["<b>Nanotubes</b>", "Rolled-up graphite sheet; single-walled (< 1 nm) or multi-walled (> 100 nm); micrometres to mm long", "Strong, flexible, high electrical and thermal conductivity, highest strength-to-weight ratio (NASA composites)"],
         ["<b>Graphene</b>", "A single layer of graphite – a 2-D solid", "Unique electronic properties; Nobel Prize 2010 (Geim and Novoselov)"]], widths=[2.6, 7.2, 7.2])
N.shade_header()
N.figure(fig["diamond"], 6, "Structure of diamond – tetrahedral carbon (textbook fig. 9.1)")
N.figure(fig["graphite"], 12, "Structure of graphite (textbook fig. 9.2)")
N.figure(fig["fullerene"], 7, "C₆₀ buckminsterfullerene – schematic of ring pattern (textbook fig. 9.3)")
N.h2("4.2 Allotropes of phosphorus")
N.table([["", "White (yellow) phosphorus", "Red phosphorus"], ["Structure", "Discrete tetrahedral P₄ molecules, P–P–P angle 60° (angular strain)", "Chains of P₄ tetrahedra linked by covalent bonds – polymeric"],
         ["Stability", "Less stable, more reactive", "Stable, less reactive"], ["Appearance", "Translucent white waxy solid", "Odourless, iron-grey lustre"],
         ["Glows in dark", "Yes (chemiluminescence)", "No"], ["Solubility", "Insoluble in water; dissolves in boiling NaOH", "Insoluble in water"], ["Toxicity", "Poisonous", "Non-poisonous"]], widths=[3, 7, 7])
N.shade_header()
N.para("Red phosphorus is made by heating white phosphorus at <b>573 K</b> in an inert atmosphere.", after=1)
N.figure(fig["p4"], 13, "White phosphorus (P₄) and red phosphorus (linked P₄ chains)")

N.h1("5. Molecular Structures of Important Compounds")
N.figure(fig["halides"], 15, "BCl₃, Al₂Cl₆ and H₃BO₃")
N.bullets(["<b>BCl₃:</b> B is sp² with one vacant p orbital – incomplete octet; non-polar, trigonal planar, Cl–B–Cl 120°.",
           "<b>AlCl₃:</b> Al is sp² with a vacant p orbital; exists as the dimer <b>Al₂Cl₆</b>, formed when a lone pair of Cl donates to a vacant orbital on the other Al (book: ‘3d orbital’; the acceptor is the vacant orbital of Al).",
           "<b>Orthoboric acid H₃BO₃:</b> B bonded to three –OH groups; solid has a <b>layered structure</b> of trigonal planar B(OH)₃ units joined by hydrogen bonds.",
           "<b>SiO₂ (silica):</b> quartz, cristobalite and tridymite are inter-convertible crystalline forms; covalent three-dimensional network, each Si tetrahedrally bonded to four O, rings of eight members with alternate Si and O."])
N.h2("Diborane, B₂H₆")
N.para("Boron has only three valence electrons. In diborane each B is <b>sp³</b> hybridised: three hybrid orbitals are half-filled and one is vacant. Two half-filled hybrids of each B overlap with 1s orbitals of two H atoms: four <b>terminal B–H bonds</b> (2c–2e). The remaining two H atoms bridge the two B atoms: the 1s orbital of each overlaps simultaneously with a half-filled hybrid of one B and the vacant hybrid of the other, giving two <b>three-centre two-electron (3c–2e) ‘banana’ bonds</b>. The two B and four terminal H atoms lie in one plane; the two bridging H atoms lie above and below this plane.", after=1)
N.figure(fig["diborane"], 11, "Bonding and structure of diborane")
N.box("exam", "Electron count of B₂H₆", ["Total valence electrons = 2 × 3 + 6 × 1 = 12. Four 2c–2e terminal bonds use 8; two 3c–2e bridges use the remaining 4. B₂H₆ is electron-deficient.", "Banana-bond molecule asked in the exercise: <b>diborane</b>."])
N.h2("Nitric acid, HNO₃ and phosphoric acid, H₃PO₄")
N.bullets(["<b>HNO₃:</b> strong oxidising mineral acid; central N is sp² (planar) and the molecule exhibits <b>resonance</b>; N–O 120–130°, O–H 96 pm, N–OH 140.6 pm.",
           "<b>H₃PO₄ (orthophosphoric acid):</b> strong, non-toxic mineral acid; central P is <b>tetrahedral</b> (one P=O, three P–OH); three ionisable hydrogens."])
N.figure(fig["hno3"], 13, "Resonance structures of HNO₃")

N.h1("6. Notable Compounds")
N.h2("6.1 Borax, Na₂B₄O₇·10H₂O  (Na₂[B₄O₅(OH)₄]·8H₂O)")
N.bullets(["<b>Occurrence:</b> as <b>tincal</b> (about 90 % borax) in inland lakes of India, Tibet, California.", "<b>Preparation</b> from colemanite: " + E["col"],
           "<b>Properties:</b> white crystalline solid; aqueous solution is alkaline by hydrolysis: " + E["hyd"],
           "<b>On heating:</b> loses water and swells, then forms a transparent liquid that solidifies to a glass – the <b>borax bead</b> (NaBO₂ + B₂O₃): " + E["hb"] + ";  " + E["hb2"],
           "<b>Borax bead test:</b> heating borax with CoO on a platinum loop gives a <b>blue</b> Co(BO₂)₂ bead – detects coloured transition metal ions.",
           "<b>Test for borate:</b> heat with ethanol and conc. H₂SO₄ – volatile triethyl borate burns with a <b>green-edged flame</b>: " + E["te"] + ";  " + E["te2"],
           "<b>Uses:</b> optical and borosilicate glass; flux for soldering and welding; mild antiseptic in medicated soaps; borax bead test; brightener in washing powders."])
N.h2("6.2 Silicones")
N.para("Organosilicon polymers with repeating unit <b>–R₂SiO–</b> (R = CH₃ or C₆H₅) linked by Si–O–Si; empirical formula R₂SiO, like a ketone R₂CO – hence the name <i>silicones</i>.", after=1)
N.bullets(["<b>Preparation:</b> 2CH₃Cl + Si —Cu powder, 573 K→ (CH₃)₂SiCl₂ (also MeSiCl₃, Me₃SiCl, a little Me₄Si).", "Hydrolysis: " + E["si1"] + ", then condensation polymerisation (−H₂O) gives the chain polymer. Adding (CH₃)₃SiCl <b>caps the chain</b> and controls the length."])
N.figure(fig["silicone"], 14, "Manufacture of linear silicone polymer")
N.bullets(["<b>Properties:</b> water repellent, high thermal stability, good electrical insulators, resistant to oxidation and chemicals.", "<b>Uses:</b> electrical insulation, waterproofing fabrics, sealants, high-temperature lubricants, additive to paints and enamels."])
N.h2("6.3 Ammonia, NH₃")
N.bullets(["<b>Natural:</b> formed in soil and air from decomposition of nitrogenous matter such as urea: CO(NH₂)₂ + 2H₂O → (NH₄)₂CO₃ → 2NH₃ + H₂O + CO₂.",
           "<b>Laboratory:</b> ammonium salt with a base: " + E["lab1"] + ";  " + E["lab2"],
           "<b>Industrial – Haber’s process:</b> " + E["haber"] + "; ΔfH° = −46.1 kJ mol⁻¹. High pressure favours NH₃. <b>Optimum conditions:</b> 200 atm (200 × 10⁵ Pa), ~700 K, catalyst iron oxide with traces of K₂O and Al₂O₃ (promoters)."])
N.figure(fig["haber"], 14, "Haber process for ammonia")
N.bullets(["<b>Physical:</b> colourless pungent gas; f.p. 198.4 K, b.p. 239.7 K; very soluble in water (conc. solution = <b>liquor ammonia</b>). Relatively high m.p. and b.p. due to <b>hydrogen bonding</b> between NH₃ molecules.",
           "<b>Basic nature:</b> " + E["b1"] + ";  with acids gives ammonium salts: " + E["b2"] + ";  " + E["b3"],
           "<b>Precipitates metal hydroxides:</b> " + E["zn"] + " (white);  FeCl₃ + 2NH₄OH → Fe₂O₃·xH₂O (brown) + NH₄Cl.",
           "<b>Complex formation</b> – the lone pair on N makes NH₃ a good ligand: " + E["cu"] + " (deep blue); " + E["ag"] + " (colourless). Used to detect Cu²⁺ and Ag⁺.",
           "<b>Nessler’s reagent</b> (alkaline K₂HgI₄) gives a <b>brown precipitate</b> (Millon’s base) with NH₃: " + E["kihg"] + ";  " + E["nes"],
           "<b>Uses:</b> fertilisers (urea, DAP, ammonium nitrate, ammonium sulphate); nitric acid; refrigerant (liquid NH₃); laboratory reagent."])

N.h1("Exercise – Short Answers")
N.table([["Q", "Answer"], ["1", "A–d (emerald)  B–c (boron nitride)  C–b  D–a  E–d (Pb)"], ["2", "A. Carbon  B. Carbon (CO₂)  C. Sn and Pb  D. Carbon"],
         ["3A", "Tl: inert pair effect makes Tl⁺ more stable, so Tl³⁺ readily gains electrons (Tl³⁺ → Tl⁺) and is a good oxidising agent. Ga (lighter) prefers +3, so its lower state (Ga⁺) is the easily oxidised, reducing species. (Statement as printed in the book is reversed for Ga³⁺ salts – note for class.)"],
         ["3B", "Inert pair effect – +2 is more stable than +4 for Pb (Problem 9.5)"], ["4", "A. CO₂ (+4)  B. CO (+2)  C. CH₄ (−4)"],
         ["5", "A. radii increase (Ga slightly smaller than Al, d shielding)  B. ΔᵢH falls B → Al, irregular after (Ga, Tl)  C. electron affinity irregular, generally decreases down the group"],
         ["6", "A. sp²  B. diborane"], ["7", "A. H₃PO₄: tetrahedral P with P=O and three –OH  B. two resonance forms of HNO₃ (Fig. 9)"],
         ["8", "A. Diamond: sp³, 3-D, hard, insulator; graphite: sp², layers, soft, conductor.  B. White P: P₄ tetrahedra, reactive, poisonous, glows; red P: polymeric, stable, non-poisonous"],
         ["9", "Silicones: –[R₂SiO]ₙ– polymers; uses in section 6.2"], ["10", "N: −3, +3, +5 … stable +5 for N, P; +3 becomes more stable down to Bi (inert pair)"],
         ["11", "Green-edged flame of triethyl borate (section 6.1)"], ["12", "Section 5 (diborane)"], ["13", "A. Borax  B. " + E["col"]], ["14", "NH₃ lone pair forms [Cu(NH₃)₄]²⁺, [Ag(NH₃)₂]⁺"],
         ["15", "A. False – acidic nature of oxides decreases (becomes basic) down the group.  B. True"], ["16", "BCl₃ – planar trigonal; SiO₂ – tetrahedral; CO₂ – linear covalent molecule"],
         ["17", "NH₃ + H₂O ⇌ NH₄⁺ + OH⁻; NH₃ + HCl → NH₄Cl; precipitates hydroxides"],
         ["18", "AgNO₃ + Cl⁻ → white AgCl; AgCl dissolves in NH₄OH forming soluble [Ag(NH₃)₂]Cl → confirms chloride"]], widths=[1.8, 15.2])
N.shade_header()
N.h1("Quick Revision")
N.table([["Item", "Key fact"], ["Group oxidation states", "+3, +4, +5; others two lower"], ["Inert pair effect", "Tl⁺, Pb²⁺, Bi³⁺ stable"], ["Catenation", "C ≫ Si > Ge = Sn"], ["Most stable C allotrope", "graphite"],
         ["C–C in graphite / diamond", "141.5 pm / 154 pm"], ["C₆₀", "20 hexagons + 12 pentagons"], ["P₄ angle", "60°"], ["Diborane", "sp³ B, two 3c–2e bonds"], ["Haber", "200 atm, ~700 K, Fe"],
         ["Borax bead", "NaBO₂ + B₂O₃; Co → blue"], ["Nessler’s reagent", "K₂HgI₄ – brown ppt with NH₃"]], widths=[6, 11])
N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Not an allotrope of carbon", ["graphene", "fullerene", "emerald", "graphite"], "c"), ("Hybridisation of B in BCl₃", ["sp", "sp²", "sp³", "sp³d"], "b"), ("Inorganic graphite is", ["BN", "B₂H₆", "borax", "SiC"], "a"),
        ("Most stable allotrope of carbon", ["diamond", "graphite", "C₆₀", "graphene"], "b"), ("NCl₅ does not exist because N", ["is inert", "lacks d orbitals", "is small and electropositive", "has 3 valence electrons"], "b"),
        ("Colour of Co(BO₂)₂ borax bead", ["green", "blue", "red", "yellow"], "b"), ("P–P–P angle in white phosphorus", ["109°", "90°", "60°", "120°"], "c"), ("Catalyst in Haber process", ["Ni", "Pt", "Fe", "V₂O₅"], "c"),
        ("Strongly basic oxide of group 13", ["B₂O₃", "Al₂O₃", "Tl₂O₃", "Ga₂O₃"], "c"), ("Number of 3c–2e bonds in B₂H₆", ["1", "2", "4", "6"], "b"), ("Silicones contain the linkage", ["Si–C–Si", "Si–O–Si", "Si–N–Si", "Si–Si"], "b"),
        ("Reagent giving brown ppt with NH₃", ["Tollens’", "Fehling’s", "Nessler’s", "Benedict’s"], "c")])
N.answer_key()
N.coverage(["boron family", "carbon family", "nitrogen family", "Problem 9.1", "Problem 9.2", "d electrons", "Problem 9.3", "metalloid", "group oxidation state", "inert pair effect", "Problem 9.4",
    "Problem 9.5", "Problem 9.6", "expand their octet", "inorganic graphite", "protective film", "under water", "Catenation", "348", "Allotropy", "Diamond", "Graphite", "335 pm", "thermodynamically most stable",
    "Fullerene", "Buckminsterfullerene", "superconductor", "nanotubes", "Graphene", "Geim and Novoselov", "White (yellow) phosphorus", "60°", "Red phosphorus", "573 K", "BCl₃", "Al₂Cl₆", "H₃BO₃",
    "diborane", "banana", "SiO₂", "resonance", "H₃PO₄", "Borax", "tincal", "colemanite", "borax bead", "triethyl borate", "Silicones", "(CH₃)₃SiCl", "Haber", "200", "liquor ammonia", "hydrogen bonding",
    "Nessler", "Millon", "complex"])
out = os.path.join(ROOT, "NOTES", "C11_Ch09_Group_13_14_15", "C11_Ch09_Elements_of_Groups_13_14_15_Notes.docx")
print(N.save(out, "Elements of Groups 13, 14 and 15 – Notes"))
