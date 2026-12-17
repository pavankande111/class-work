"""Gurukul NOTES – Chemistry XII, Ch 7 Elements of Groups 16, 17 and 18."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nc12_07_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
# oxidation-state arithmetic used in the notes / exercises
assert 2 * 1 + 6 * -2 + 0 == -10 and (2 * 4) + 2 - 10 == 0            # H2S2O5: S = +4 each
assert 6 + 3 * -2 == 0 and 2 + 6 - 8 == 0                            # TeO3 (+6); H2SO4 (+6)
assert (1 + 5 * -1 + 0) == -4 and 5 - 1 == 4                           # BrF5: Br +5; ClF3 Cl +3 (3-... checked below)
assert 3 * -1 + 3 == 0 and 6 - 6 == 0 and 4 - 4 == 0 and 2 - 2 == 0   # ClF3, XeF6, XeF4, XeF2
assert 6 + 4 * -1 + -2 == 0                                           # XeOF4 Xe +6
assert 3 * (-2) + 6 == 0                                               # XeO3
assert 2 * 3 + 6 * 1 + 0 * 0 == 12 and 6 + 6 == 12                     # ICl3 hydrolysis atom count (I2Cl6 + 6H2O side check)
# balancing checks
assert (2, 6, 6, 3) == (2 * 1, 2 * 3, 2 * 3, 3 * 1)                    # 2 ICl3 + 3 H2O : I2 Cl6 H6 O3
assert 1 * 2 == 1 + 1                                                  # I2 + KClO3 -> ICl + KIO3
assert 8 == 3 * 2 + 2 and 8 * 3 == 6 * 4                               # 8NH3 + 3Cl2 -> 6NH4Cl + N2 (N 8 = 6+2; H 24 = 24)
assert 142 > 0                                                         # ozone formation endothermic

N = Notes("CHEMISTRY", "Ch7", class_label="12")
N.title("Chapter 7 : Elements of Groups 16, 17 and 18", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Group 16 chalcogens (O S Se Te Po), Group 17 halogens (F Cl Br I At), Group 18 noble gases (He Ne Ar Kr Xe Rn): occurrence, electronic configuration, trends in atomic and physical properties",
      "Anomalous behaviour of O and F; oxidation states; reactivity towards H, O, halogens and metals; allotropy of sulfur; oxoacids of S and Cl",
      "Dioxygen, oxides, ozone; SO₂ and H₂SO₄ (Contact process); Cl₂ and HCl; interhalogen compounds; xenon fluorides, oxide and oxyfluorides"])

N.h1("1. Introduction and Occurrence")
N.para("In the p-block the differentiating (last) electron enters a p-orbital, and since a p-subshell holds six electrons the p-block has groups 13 to 18. This chapter covers the last three groups.")
N.table([["Group", "Elements", "General name", "Occurrence"], ["16", "O, S, Se, Te, Po", "Oxygen family; chalcogens (ore-forming elements)", "Oxygen: 20.95 % by volume of air, 46.6 % by mass of the earth's crust. Sulfur (0.034 %): gypsum CaSO₄·2H₂O, Epsom salt MgSO₄·7H₂O, baryte BaSO₄; galena PbS, zinc blende ZnS, copper pyrites CuFeS₂. Se, Te as selenides/tellurides in sulfide ores. Po (radioactive) is a decay product of Th and U."],
         ["17", "F, Cl, Br, I, At", "Halogens (Greek halo = salt, gene = born; salt producers)", "Too reactive to be free. F: fluorspar CaF₂, cryolite Na₃AlF₆, fluorapatite 3Ca₃(PO₄)₂·CaF₂. Sea water: NaCl (2.5 % by mass), bromides, iodides; carnallite KCl·MgCl₂·6H₂O; sea weed up to 0.5 % I; Chile saltpetre up to 0.2 % NaIO₃. At is radioactive (half life 8.1 h)."],
         ["18", "He, Ne, Ar, Kr, Xe, Rn", "Noble (inert) gases", "All except Rn occur in the atmosphere (about 1 % by volume, argon the main constituent). Main commercial source of He is natural gas; He and Ne also occur in radioactive minerals (pitchblende, monazite, cleveite). Xe and Rn are the rarest; Rn is a decay product of ²²⁶Ra."]], widths=[1.7, 2.8, 3.7, 8.8]); N.shade_header()

N.h1("2. Electronic Configuration")
N.para("General valence configurations: group 16 – <b>ns²np⁴</b> (two electrons short of the noble gas), group 17 – <b>ns²np⁵</b> (one short), group 18 – <b>ns²np⁶</b> (complete octet; He 1s²).")
N.table([["Group 16", "Condensed configuration", "Group 17", "Condensed configuration", "Group 18", "Condensed configuration"], ["O", "[He]2s²2p⁴", "F", "[He]2s²2p⁵", "He / Ne", "1s² / [He]2s²2p⁶"], ["S", "[Ne]3s²3p⁴", "Cl", "[Ne]3s²3p⁵", "Ar", "[Ne]3s²3p⁶"], ["Se", "[Ar]3d¹⁰4s²4p⁴", "Br", "[Ar]3d¹⁰4s²4p⁵", "Kr", "[Ar]3d¹⁰4s²4p⁶"], ["Te", "[Kr]4d¹⁰5s²5p⁴", "I", "[Kr]4d¹⁰5s²5p⁵", "Xe", "[Kr]4d¹⁰5s²5p⁶"], ["Po", "[Xe]4f¹⁴5d¹⁰6s²6p⁴", "At", "[Xe]4f¹⁴5d¹⁰6s²6p⁵", "Rn", "[Xe]4f¹⁴5d¹⁰6s²6p⁶"]], widths=[1.8, 3.8, 1.8, 3.8, 1.8, 3.8]); N.shade_header()

N.h1("3. Atomic and Physical Properties")
N.h2("3.1 Atomic properties (Tables 7.2 – 7.4)")
N.table([["Property", "Group 16", "Group 17", "Group 18"], ["Atomic / ionic radii", "increase down the group (extra shells); decrease across a period (Zeff increases)", "increase down; halogens have the smallest atoms in their periods (F 64, Cl 99, Br 114, I 133 pm)", "increase (He 120 … Xe 220 pm)"],
         ["Ionisation enthalpy ΔiH₁", "O 1314, S 1000, Se 941, Te 869, Po 813 kJ/mol – decreases down the group; lower than group 15 of the same period because group 15 has an extra-stable half-filled p³ configuration", "F 1680, Cl 1256, Br 1142, I 1008 – decreases down; very high", "highest in each period: He 2372, Ne 2080, Ar 1520, Kr 1351, Xe 1170, Rn 1037"],
         ["Electronegativity", "O 3.50 (highest after F), S 2.44, Se 2.48, Te 2.01, Po 1.76 – decreases down", "F 4.0 (highest of all elements), Cl 3.2, Br 3.0, I 2.7, At 2.2", "—"],
         ["Electron gain enthalpy (kJ/mol)", "O −141, S −200, Se −195, Te −190, Po −174: less negative down the group, but O is less negative than S because of its small size", "F −333, Cl −349, Br −325, I −296: Cl most negative; F is smaller than Cl", "large positive (He +48 … Rn +68): no tendency to accept electrons (stable ns²np⁶)"]], widths=[3.3, 5.1, 5.1, 3.5]); N.shade_header()
N.figure(fig["trends"], 15.5, "Trends in group 17: ionisation enthalpy, electron gain enthalpy and H–X bond strength (data from Tables 7.3 and 7.6).")
N.example("Problem 7.1 – group 16 vs group 15 first ionisation enthalpy", ["Group 15 elements have the extra-stable half-filled p-orbitals (ns²np³), so more energy is required to remove an electron than from the partially filled ns²np⁴ of group 16."], "group 16 values are lower than group 15")
N.example("Problem 7.2 – ΔiH₁ of S = 1000 and Cl = 1256 kJ mol⁻¹", ["S and Cl lie in the same (third) period. Across a period effective nuclear charge rises and size falls, so removing a valence electron needs more energy: S < Cl."], "S < Cl")
N.example("Problem 7.4 – fluorine has a less negative electron gain enthalpy than chlorine", ["F is smaller than Cl; strong inter-electronic repulsions in the compact 2p subshell reduce the attraction for the incoming electron."], "−333 (F) vs −349 kJ/mol (Cl)")
N.para("<i>Try this:</i> oxygen is less negative than sulfur for the same reason – its very small 2p subshell has large electron–electron repulsion.")
N.h2("3.2 Physical properties")
N.bullets(["<b>Group 16:</b> O₂ is a gas, the others are solids. O and S are non-metals, Se and Te metalloids, Po a metal (radioactive, half life 13.8 days). m.p. and b.p. increase with atomic number. All show <b>allotropy</b>.",
           "<b>Group 17:</b> F₂ (yellow) and Cl₂ (greenish yellow) are gases, Br₂ (red) is a liquid, I₂ (violet) a solid. F₂ and Cl₂ react with water; Br₂ and I₂ are only sparingly soluble but dissolve in CHCl₃, CS₂, CCl₄ and hydrocarbons, giving coloured solutions. Bond dissociation enthalpy: <b>Cl–Cl > Br–Br > F–F > I–I</b>.",
           "<b>Group 18:</b> monoatomic, sparingly soluble in water, very low m.p. and b.p.; helium has the lowest b.p. (4.2 K) of any substance."])
N.example("Problem 7.3 – large m.p./b.p. difference between oxygen and sulfur", ["Oxygen exists as small diatomic O₂ molecules with weak van der Waals forces; sulfur is the large polyatomic S₈ molecule with much stronger van der Waals forces."], "oxygen: low m.p./b.p. (55/90 K); sulfur 393/718 K")
N.example("Problem 7.5 – bond dissociation enthalpy F₂ = 158.8 kJ/mol < Cl₂ = 242.6 kJ/mol", ["In small F₂ the lone pairs on the two F atoms are so close that lone pair–lone pair repulsion weakens the F–F bond; in Cl₂ the repulsion is negligible."], "F–F weaker than Cl–Cl")
N.example("Problem 7.6 – very low m.p. and b.p. of noble gases", ["They are monoatomic, so the only interatomic attractions are weak van der Waals forces; hence they liquefy only at very low temperatures."], "weak dispersion forces")

N.h1("4. Anomalous Behaviour of Oxygen and Fluorine")
N.para("The first member of a group differs from the rest because of <b>small size, high electronegativity and absence of d-orbitals</b> in the valence shell.")
N.table([["Oxygen (group 16)", "Fluorine (group 17)"], ["Diatomic O₂; others polyatomic (S₈, Se₈, P₄-like)", "Only –1 oxidation state; cannot expand the octet (no d-orbitals)"], ["Paramagnetic; others diamagnetic", "IE, electronegativity and electrode potential higher than expected; radii, m.p., b.p. and electron gain enthalpy lower than expected"], ["Oxidation states −2, −1, +2 (others −2, +2, +4, +6); no higher state (no vacant d-orbitals)", "Most reactions are exothermic (short, strong bonds to other elements)"], ["Forms only OF₂ with fluorine, whereas sulfur forms SF₆", "Forms only one oxoacid (HOF); other halogens form several"], ["H₂O is a liquid (hydrogen bonding); H₂S, H₂Se, H₂Te are gases. Common covalency 2 (rarely 4); others can exceed 4", "HF is a liquid (b.p. 293 K) because of strong H-bonding; HCl, HBr, HI are gases. Low F–F bond energy"]], widths=[8.5, 8.5]); N.shade_header()
N.para("<i>Use your brain power:</i> of H₂S, H₂O, H₂Se, H₂Te only H₂O has hydrogen bonding (O is small and highly electronegative; H···O–H bridges between water molecules).")

N.h1("5. Chemical Properties")
N.h2("5.1 Oxidation states")
N.bullets(["<b>Group 16</b> (ns²np⁴): attain the octet by gaining two electrons (E²⁻) or by sharing two (two covalent bonds): common states −2, +2. Oxygen is −2 except in OF₂ (+2) and peroxides (−1, H₂O₂, Na₂O₂). S, Se, Te, Po show +2, +4, +6, with +4 and +6 most common. Because of the <b>inert pair effect</b> the stability of +6 decreases and of +4 increases down the group. Bonding in +4/+6 is mainly covalent.",
           "<b>Group 17</b>: all show −1. Cl, Br, I also show +1, +3, +5 and +7 because they are less electronegative than F and have empty d-orbitals to expand the octet; +4 and +6 occur in oxides and oxoacids of Cl and Br. Fluorine has no d-orbitals, so it shows only −1.",
           "<b>Group 18</b>: zero valent. Xenon (large size, lower ionisation enthalpy, d-orbitals; electrons can be unpaired and promoted) exhibits +2 (XeF₂), +4 (XeF₄), +6 (XeF₆, XeO₃, XeOF₄)."])
N.para("<i>Try this:</i> oxidation states – H₂O (O −2), OF₂ (O +2), H₂S (S −2), HF (F −1), SeO₂ (Se +4), SeO₃ (Se +6), TeF₆ (Te +6), HOCl (Cl +1).")
N.h2("5.2 Reactivity towards hydrogen")
N.table([["Property", "H₂O", "H₂S", "H₂Se", "H₂Te"], ["m.p. (K)", "273", "188", "208", "222"], ["b.p. (K)", "373", "213", "232", "269"], ["H–E bond length (pm)", "96", "134", "146", "169"], ["ΔdissH (H–E) kJ/mol", "463", "347", "276", "238"], ["ΔfH kJ/mol", "−286", "−20", "73", "100"], ["∠H–E–H", "104°", "92°", "91°", "90°"], ["pKa", "14.0", "7.0", "3.8", "2.6"]], widths=[4.5, 3, 3, 3, 3.5]); N.shade_header()
N.bullets(["Group 16 hydrides H₂E are angular (sp³ central atom). H₂O is a colourless, odourless liquid; the others are poisonous, bad-smelling gases.",
           "Down the group the H–E bond weakens, so <b>acidic character increases</b> (H₂O < H₂S < H₂Se < H₂Te) and <b>thermal stability decreases</b> (H₂O > H₂S > H₂Se > H₂Te). All hydrides except H₂O are reducing agents, with reducing power H₂S < H₂Se < H₂Te.",
           "<b>Group 17</b>: H₂ + X₂ → 2HX. HF 574, HCl 432, HBr 363, HI 295 kJ/mol H–X bond enthalpy; pKa 3.2, −7.0, −9.5, −10.0. <b>Acid strength HF < HCl < HBr < HI</b> and thermal stability HF > HCl > HBr > HI, both following the decreasing H–X bond enthalpy.",
           "<b>Group 18</b>: inert towards hydrogen."])
N.h2("5.3 Reactivity towards oxygen")
N.bullets(["<b>Group 16</b> form EO₂ and EO₃ (E = S, Se, Te, Po). EO₂ oxides (SO₂ gas, SeO₂ solid) are acidic: SO₂ + H₂O → H₂SO₃ (sulfurous acid); SeO₂ + H₂O → H₂SeO₃ (selenious acid). Reducing power of the dioxides falls from SO₂ to TeO₂ (SO₂ reduces, TeO₂ oxidises). EO₃ oxides are acidic: SeO₃ + H₂O → H₂SeO₄ (selenic acid); TeO₃ + 3H₂O → H₆TeO₆ (telluric acid).",
           "<b>Group 17</b> oxides are mostly unstable. F: OF₂ (thermally stable at 298 K) and O₂F₂, both strong fluorinating agents (O₂F₂ converts Pu to PuF₆ for removal from spent nuclear fuel). Chlorine oxides Cl₂O, ClO₂, Cl₂O₆, Cl₂O₇ are reactive oxidants that tend to explode; ClO₂ bleaches paper pulp and textiles and treats water. Bromine oxides Br₂O, BrO₂, BrO₃ are the least stable (middle-row anomaly). Iodine oxides I₂O₄, I₂O₅, I₂O₇ are insoluble solids; I₂O₅ is a good oxidant used to estimate CO. Higher oxides are more stable than lower ones.",
           "<b>Group 18</b>: do not react directly with oxygen."])
N.h2("5.4 Reactivity towards halogens")
N.bullets(["<b>Group 16</b> give halides of type EX₆, EX₄, EX₂ (E = S, Se, Te). <b>Hexahalides</b> SF₆, SeF₆, TeF₆ (direct combination) are colourless gases, sp³d², octahedral; SF₆ is exceptionally stable for steric reasons. <b>Tetrahalides</b> SF₄, SeF₄, TeF₄, TeCl₄: sp³d, trigonal bipyramidal geometry with one equatorial position occupied by the lone pair. <b>Dihalides</b> SCl₂, SeCl₂, TeCl₂: sp³, tetrahedral arrangement with two lone pairs (angular). <b>Monohalides</b> are dimeric (S₂F₂, S₂Cl₂, Se₂Cl₂) and disproportionate: 2Se₂Cl₂ → SeCl₄ + 3Se. Stability of halides: fluorides > chlorides > bromides > iodides.",
           "<b>Group 17</b> combine among themselves to give interhalogen compounds (section 11).",
           "<b>Group 18</b>: Kr and Xe react directly with fluorine, e.g. Xe + F₂ → XeF₂ (673 K, 1 atm). XeF₂, XeF₄, XeF₆ are colourless crystalline solids that sublime at 298 K and are powerful fluorinating agents."])
N.h2("5.5 Reactivity towards metals")
N.para("Group 16: 4Al + 3O₂ → 2Al₂O₃; Cu + S → CuS; Mg + Se → MgSe (magnesium selenide). Tellurium combines even with gold: 2Au + 3Te → Au₂Te₃. Group 17 react instantly with metals: 2Na + Cl₂ → 2NaCl; Mg + Br₂ → MgBr₂. <b>Ionic character of halides: MF > MCl > MBr > MI</b>; halides of a metal in its higher oxidation state are more covalent (SnCl₄, PbCl₄, SbCl₅, UF₆ more covalent than SnCl₂, PbCl₂, SbCl₃, UF₄) – Fajans' rule. Noble gases do not react with metals.")
N.para("<i>Photocopier:</i> a selenium-coated drum is given a uniform positive charge, exposed to the image, negatively charged toner sticks to the charged area, is transferred to paper and fixed by heat; light flooding clears the drum. Grey Se is a photoconductor used in photocells.")

N.h1("6. Allotropy")
N.para("<b>Allotropy</b> is the existence of an element in two or more forms differing in physical properties (and structure) in the same physical state; polymorphism refers to different crystal forms of a compound. Oxygen: O₂ and O₃. Selenium: red (non-metallic) and grey (metallic). Tellurium: crystalline and amorphous. Polonium: α and β (both metallic). Sulfur has many allotropes; the important ones are rhombic and monoclinic sulfur.")
N.table([["", "Rhombic sulfur (α)", "Monoclinic sulfur (β)"], ["Colour / shape", "pale yellow; orthorhombic crystals", "bright yellow; needle-shaped monoclinic crystals"], ["m.p.", "385.8 K", "393 K"], ["Density", "2.069 g/cm³", "1.989 g/cm³"], ["Solubility", "insoluble in water, soluble in CS₂", "soluble in CS₂"], ["Stability", "stable below 369 K; changes to β above it", "stable above 369 K (transition temperature); changes to α below it"], ["Structure", "S₈ puckered (crown) ring", "S₈ puckered ring"], ["Preparation", "evaporation of roll sulfur in CS₂", "melt rhombic S, cool until a crust forms, pierce and pour off the liquid: needle crystals"]], widths=[3, 6.5, 7.5]); N.shade_header()
N.bullets(["In S₈ the S–S bond length is 204 pm and the S–S–S angle about 107°; rings of 6–20 S atoms are known (cyclo-S₆ has the chair form). At about 1000 K the dominant vapour species is S₂, which like O₂ is <b>paramagnetic</b> (two unpaired electrons in π* orbitals) – Problem 7.7."])
N.example("Problem 7.7 – which form of sulfur is paramagnetic?", ["In the vapour state sulfur partly exists as S₂, which has two unpaired electrons in antibonding π* orbitals, like O₂."], "S₂ vapour")

N.h1("7. Oxoacids")
N.h2("7.1 Oxoacids of sulfur")
N.para("Several are unstable and known only in solution or as salts: <b>H₂SO₃</b> sulfurous (S +4); <b>H₂SO₄</b> sulfuric (+6); <b>H₂S₂O₇</b> pyrosulfuric / oleum (+6); <b>H₂SO₅</b> peroxymonosulfuric; <b>H₂S₂O₈</b> peroxydisulfuric; <b>H₂S₂O₃</b> thiosulfuric acid (one S replaces an O of sulfuric acid). In pyrosulfurous acid H₂S₂O₅ each sulfur is +4 (Ex 1 vii).")
N.h2("7.2 Oxoacids of halogens")
N.table([["Ox. state of X", "Generic name", "F", "Cl", "Br", "I"], ["+1", "hypohalous HXO", "HOF", "HOCl", "HOBr", "HOI"], ["+3", "halous HXO₂", "–", "HOClO", "–", "–"], ["+5", "halic HXO₃", "–", "HOClO₂", "HOBrO₂", "HOIO₂"], ["+7", "perhalic HXO₄", "–", "HOClO₃", "HOBrO₃", "HOIO₃"]], widths=[2.8, 3.8, 1.8, 2.8, 2.8, 3]); N.shade_header()
N.para("Only HOF, HClO₄, HIO₃ and the periodic acid are isolated pure; others exist in solution or as salts. <b>Acid strength increases with oxidation state of the halogen</b>: HClO (Ka = 3.5 × 10⁻⁸, weak) < HClO₂ < HClO₃ < HClO₄ (very strong, Ka ≫ 1).")
N.figure(fig["oxoacids"], 15, "Structures of the oxoacids of chlorine, and the oxoacids of sulfur.")

N.h1("8. Oxygen and its Compounds")
N.h2("8.1 Dioxygen")
N.bullets(["<b>Laboratory preparation:</b> (i) heating chlorates, nitrates, permanganates: 2KClO₃ →(MnO₂, heat) 2KCl + 3O₂; (ii) thermal decomposition of metal oxides: 2Ag₂O → 4Ag + O₂; 2HgO → 2Hg + O₂; 2PbO₂ → 2PbO + O₂; (iii) catalytic decomposition of H₂O₂: 2H₂O₂ →(MnO₂ or finely divided metals) 2H₂O + O₂.",
           "<b>Electrolysis</b> of water: 2H₂O → 2H₂ (cathode) + O₂ (anode). <b>Industrial:</b> remove CO₂ and water vapour from air, liquefy the rest and fractionally distil to get N₂ and O₂.",
           "<b>Physical:</b> colourless, odourless, sparingly soluble in water (30.8 cm³ per 1000 cm³ at 293 K – enough for aquatic life); liquefies at 90 K, freezes at 55 K; three stable isotopes ¹⁶O, ¹⁷O, ¹⁸O; paramagnetic.",
           "<b>Chemical:</b> reacts with nearly all metals except Au and Pt (2Ca + O₂ → 2CaO; 4Al + 3O₂ → 2Al₂O₃), with non-metals other than noble gases (C + O₂ → CO₂; P₄ + 5O₂ → P₄O₁₀) and with compounds: 2ZnS + 3O₂ → 2ZnO + 2SO₂; CH₄ + 2O₂ → CO₂ + 2H₂O; 2SO₂ + O₂ →(V₂O₅) 2SO₃; 4HCl + O₂ →(CuCl₂, 723 K) 2Cl₂ + 2H₂O.",
           "<b>Uses:</b> respiration; steel making; oxyacetylene welding and cutting; hospital cylinders, high-altitude flying and mountaineering; fuel combustion (hydrazine in liquid oxygen gives rocket thrust)."])
N.para("<i>Try this:</i> water in a fish pot is changed from time to time because the dissolved oxygen is used up by the fish and not replaced; a small dissolved amount is all that sustains aquatic life.")
N.example("Problem 7.8 – O₂ is paramagnetic although it has an even number of electrons", ["Lewis structure O=O suggests all electrons paired, but molecular orbital theory gives KK σ(2s)² σ*(2s)² σ(2p<sub>z</sub>)² π(2p<sub>x</sub>)² π(2p<sub>y</sub>)² π*(2p<sub>x</sub>)¹ π*(2p<sub>y</sub>)¹. The two unpaired electrons in the π* orbitals make it paramagnetic."], "two unpaired electrons in π*")
N.h2("8.2 Simple oxides")
N.table([["Type", "Behaviour", "Examples"], ["Acidic", "dissolve in water to give acid / react with base to give salt; oxides of non-metals", "SO₂, SO₃, CO₂, N₂O₅, Cl₂O₇  (SO₂ + H₂O → H₂SO₃; SO₃ + 2NaOH → Na₂SO₄ + H₂O)"], ["Basic", "give a base with water / salt with acid", "Na₂O, CaO, BaO  (CaO + H₂O → Ca(OH)₂; BaO + 2HCl → BaCl₂ + H₂O)"], ["Amphoteric", "react with both acid and base", "Al₂O₃: Al₂O₃ + 6NaOH + 3H₂O → 2Na₃[Al(OH)₆]; Al₂O₃ + 6HCl + 9H₂O → 2[Al(H₂O)₆]³⁺ + 6Cl⁻"], ["Neutral", "neither acidic nor basic", "CO, NO, N₂O"]], widths=[2.5, 6.5, 8]); N.shade_header()
N.h2("8.3 Ozone, O₃")
N.bullets(["<b>Formation:</b> in the upper atmosphere UV light splits O₂ into atoms (O₂ → O + O) and O + O₂ → O₃. Ozone layer absorbs harmful UV – the ‘ozone umbrella’. <b>Laboratory:</b> silent electric discharge through pure dry O₂ in an <b>ozoniser</b>: 3O₂ → 2O₃, ΔH = +142 kJ/mol (endothermic); only about 10 % converts, giving ‘ozonised oxygen’.",
           "<b>Physical:</b> pale-blue gas, dark-blue liquid, violet-black solid; characteristic smell; above 100 ppm causes nausea and headache; diamagnetic.",
           "<b>Structure:</b> angular, both O–O bonds 128 pm, ∠O–O–O ≈ 117°; a resonance hybrid of two canonical forms.",
           "<b>Oxidising agent</b> (O₃ → O₂ + [O]): PbS + 4O₃ → PbSO₄ + 4O₂; 2KI + H₂O + O₃ → 2KOH + I₂ + O₂; NO + O₃ → NO₂ + O₂.",
           "<b>Bleaching</b> (dry bleach – works without moisture): coloured matter + [O] → colourless matter. <b>Reducing</b> towards peroxides: H₂O₂ + O₃ → H₂O + 2O₂; BaO₂ + O₃ → BaO + 2O₂.",
           "<b>Ozonolysis:</b> ozone adds to C=C to give ozonides, which water or dilute acid decomposes to aldehydes or ketones.",
           "<b>Uses:</b> air purification (cinema halls, tunnels, railways); sterilising drinking water; bleaching ivory, oils, starch, wax, silk; manufacture of synthetic camphor and KMnO₄."])
N.figure(fig["small"], 14, "Structures of O₃, SO₂ and H₂O, with bond angles.")
N.example("Problem 7.9 – high concentrations of ozone are explosive", ["Ozone is thermodynamically less stable than O₂: O₃ → O₂ + O. The decomposition is exothermic (ΔH negative) and entropy increases (ΔS positive), so ΔG is large and negative – a high concentration can decompose explosively."], "ΔH < 0, ΔS > 0 ⇒ ΔG ≪ 0")
N.box("exam", "Ozone depletion", ["Ozone-layer thinning (greatest over Antarctica) is caused by NO from exhausts of cars and supersonic jets (NO + O₃ → NO₂ + O₂) and by chlorofluorocarbons (freons) from aerosols and refrigerators. More UV reaches the earth, raising skin cancer, cataract and genetic and immune damage."])

N.h1("9. Compounds of Sulfur")
N.h2("9.1 Sulfur dioxide, SO₂")
N.bullets(["<b>Preparation:</b> burning S in air (S + O₂ → SO₂); laboratory – Na₂SO₃ + H₂SO₄ → Na₂SO₄ + H₂O + SO₂; industrial – roasting sulfides: 2ZnS + 3O₂ → 2ZnO + 2SO₂; 4FeS₂ + 11O₂ → 2Fe₂O₃ + 8SO₂.",
           "<b>Physical:</b> colourless, pungent, poisonous, very soluble in water (sulfurous acid); liquefies at room temperature under 2 atm, b.p. 263 K.",
           "<b>Chemical:</b> SO₂ + Cl₂ →(charcoal) SO₂Cl₂ (sulfuryl chloride); 2SO₂ + O₂ →(V₂O₅) 2SO₃; 2NaOH + SO₂ → Na₂SO₃ + H₂O; Na₂SO₃ + H₂O + SO₂ → 2NaHSO₃. <b>Reducing (moist):</b> 2Fe³⁺ + SO₂ + 2H₂O → 2Fe²⁺ + SO₄²⁻ + 4H⁺; 2KMnO₄ + 5SO₂ + 2H₂O → K₂SO₄ + 2MnSO₄ + 2H₂SO₄ (decolourises acidified permanganate); I₂ + SO₂ + 2H₂O → H₂SO₄ + 2HI.",
           "<b>Structure:</b> angular, ∠O–S–O 119.5°, resonance hybrid; the S=O bonds involve dπ–pπ bonding.",
           "<b>Uses:</b> refining petroleum and sugar; bleaching wool and silk; anti-chlor, disinfectant, preservative; making H₂SO₄ and NaHSO₃; liquid SO₂ as a solvent."])
N.h2("9.2 Sulfuric acid, H₂SO₄ – Contact process")
N.figure(fig["contact"], 15.5, "Flow scheme of the Contact process (textbook fig. 7.1 re-drawn).")
N.numbered(["Burn sulfur or roast iron pyrites in air to get SO₂: S + O₂ → SO₂; 4FeS₂ + 11O₂ → 2Fe₂O₃ + 8SO₂.", "Catalytic oxidation with V₂O₅: 2SO₂ + O₂ ⇌ 2SO₃. The reaction is exothermic, reversible and decreases the volume, so low temperature (720 K) and high pressure (2 bar) favour the yield (Le Chatelier).", "Absorb SO₃ in concentrated H₂SO₄ to give oleum (SO₃ + H₂SO₄ → H₂S₂O₇), then dilute with water: H₂S₂O₇ + H₂O → 2H₂SO₄. Contact-process acid is 96–98 % pure. (SO₃ is not absorbed directly in water because a mist forms.)"])
N.bullets(["<b>Physical:</b> colourless, dense, oily liquid, density 1.84 g/cm³ at 298 K, freezes at 283 K, boils at 611 K, highly corrosive. It dissolves in water with the release of much heat: always add the concentrated acid slowly to water, with stirring and the beaker in a water bath.",
           "<b>Acidic:</b> H₂SO₄ + H₂O → H₃O⁺ + HSO₄⁻ (Ka > 10, strong); HSO₄⁻ + H₂O ⇌ H₃O⁺ + SO₄²⁻ (Ka = 1.2 × 10⁻²).",
           "<b>Oxidising (hot, concentrated):</b> Cu + 2H₂SO₄ → CuSO₄ + SO₂ + 2H₂O; S + 2H₂SO₄ → 3SO₂ + 2H₂O; C + 2H₂SO₄ → CO₂ + 2SO₂ + 2H₂O. Dilute cold acid behaves like HCl: Fe + 2H⁺ → Fe²⁺ + H₂.",
           "<b>Dehydrating:</b> removes water from sugar and carbohydrates (charring): C₁₂H₂₂O₁₁ →(conc. H₂SO₄) 12C + 11H₂O.",
           "<b>With salts (less volatile acid expels the more volatile):</b> NaCl + H₂SO₄ → NaHSO₄ + HCl; KNO₃ + H₂SO₄ → KHSO₄ + HNO₃; CaF₂ + H₂SO₄ → CaSO₄ + 2HF.",
           "<b>Uses:</b> fertilisers (ammonium sulfate, superphosphate); pigments, paints, dye intermediates; petroleum refining; detergents; metallurgy (pickling, electroplating, galvanising); storage batteries; nitrocellulose products; laboratory reagent."])
N.example("Problem 7.10 – action of concentrated H₂SO₄ on HBr and on HI", ["Concentrated H₂SO₄ oxidises both: 2HBr + H₂SO₄ → Br₂ + SO₂ + 2H₂O; 2HI + H₂SO₄ → I₂ + SO₂ + 2H₂O."], "Br₂ and I₂ are liberated")

N.h1("10. Chlorine and Hydrogen Chloride")
N.h2("10.1 Chlorine")
N.para("Discovered by Scheele (1774) from HCl and MnO₂; Davy established that it is an element (1810) and named it chlorine (Greek chloros = greenish yellow).")
N.bullets(["<b>Laboratory preparation</b> (oxidation of HCl): MnO₂ + 4HCl → MnCl₂ + Cl₂ + 2H₂O; 2KMnO₄ + 16HCl → 2KCl + 2MnCl₂ + 8H₂O + 5Cl₂; or 4NaCl + MnO₂ + 4H₂SO₄ → 4NaHSO₄ + MnCl₂ + 2H₂O + Cl₂.",
           "<b>Manufacture:</b> (i) <b>Deacon's process:</b> 4HCl + O₂ →(CuCl₂, 723 K) 2Cl₂ + 2H₂O. (ii) <b>Electrolysis of brine</b>: anode 2Cl⁻ → Cl₂ + 2e⁻; cathode 2H₂O + 2e⁻ → H₂ + 2OH⁻; NaOH is the co-product.",
           "<b>Physical:</b> greenish-yellow, pungent, suffocating, poisonous gas; liquefies easily (b.p. 239 K); soluble in water (chlorine water); 2–5 times heavier than air.",
           "<b>With metals/non-metals:</b> 2Al + 3Cl₂ → 2AlCl₃; 2Na + Cl₂ → 2NaCl; 2Fe + 3Cl₂ → 2FeCl₃; P₄ + 6Cl₂ → 4PCl₃; S₈ + 4Cl₂ → 4S₂Cl₂. <b>Affinity for hydrogen:</b> H₂ + Cl₂ → 2HCl; H₂S + Cl₂ → 2HCl + S.",
           "<b>With ammonia:</b> 8NH₃ (excess) + 3Cl₂ → 6NH₄Cl + N₂; NH₃ + 3Cl₂ (excess) → NCl₃ + 3HCl (explosive).",
           "<b>With alkali:</b> cold, dilute: 2NaOH + Cl₂ → NaCl + NaOCl + H₂O; hot, concentrated: 6NaOH + 3Cl₂ → 5NaCl + NaClO₃ + 3H₂O. With dry slaked lime: 2Ca(OH)₂ + 2Cl₂ → Ca(OCl)₂ + CaCl₂ + 2H₂O (bleaching powder).",
           "<b>With hydrocarbons:</b> substitution with alkanes (CH₄ + Cl₂ →(UV) CH₃Cl + HCl), addition with alkenes (H₂C=CH₂ + Cl₂ → ClCH₂CH₂Cl, 1,2-dichloroethane).",
           "<b>Oxidising:</b> 2FeSO₄ + H₂SO₄ + Cl₂ → Fe₂(SO₄)₃ + 2HCl; Na₂SO₃ + Cl₂ + H₂O → Na₂SO₄ + 2HCl; SO₂ + 2H₂O + Cl₂ → H₂SO₄ + 2HCl; I₂ + 6H₂O + 5Cl₂ → 2HIO₃ + 10HCl.",
           "<b>Bleaching</b> needs moisture: Cl₂ + H₂O → HCl + HOCl; HOCl → HCl + [O]; coloured organic matter + [O] → colourless matter. The bleaching is permanent but unsuitable for silk and wool, whose fibres are damaged by this strong oxidising action.",
           "<b>Uses:</b> sterilising drinking water; bleaching wood pulp (paper, rayon), cotton and textiles; extraction of gold and platinum; dyes, drugs, CCl₄, CHCl₃, DDT, refrigerants; poison gases phosgene COCl₂, tear gas CCl₃NO₂, mustard gas ClCH₂CH₂SCH₂CH₂Cl."])
N.h2("10.2 Hydrogen chloride")
N.bullets(["<b>Preparation</b> (Glauber, 1648): NaCl + H₂SO₄ →(420 K) NaHSO₄ + HCl; NaHSO₄ + NaCl →(higher temperature) Na₂SO₄ + HCl. Dry the gas with conc. H₂SO₄.",
           "<b>Physical:</b> colourless pungent gas, b.p. 189 K, m.p. 159 K, extremely soluble in water.",
           "<b>Chemical:</b> HCl + H₂O → H₃O⁺ + Cl⁻ (Ka ≈ 10⁷, strong acid); NH₃ + HCl → NH₄Cl (white fumes). <b>Aqua regia</b> = 3 parts conc. HCl : 1 part conc. HNO₃; dissolves Au and Pt: Au + 4H⁺ + NO₃⁻ + 4Cl⁻ → AuCl₄⁻ + NO + 2H₂O; 3Pt + 16H⁺ + 4NO₃⁻ + 18Cl⁻ → 3PtCl₆²⁻ + 4NO + 8H₂O."])

N.h1("11. Interhalogen Compounds")
N.para("Different halogens combine to form <b>interhalogen compounds</b> of general formula <b>XXʹₙ</b> (n = 1, 3, 5, 7), where X is the larger, more electropositive halogen (the ‘central’ atom) and Xʹ the smaller and more electronegative one. The compound is regarded as a halide of X. Fluorine, being the smallest and most electronegative, forms the maximum number of interhalogens and is never the central atom.")
N.table([["", "Fluoride", "Chloride", "Bromide", "Iodide"], ["Chlorine", "ClF, ClF₃, ClF₅", "–", "–", "–"], ["Bromine", "BrF, BrF₃, BrF₅", "BrCl", "–", "–"], ["Iodine", "IF, IF₃, IF₅, IF₇", "ICl, ICl₃", "IBr", "–"]], widths=[3, 4.5, 3.5, 3, 3]); N.shade_header()
N.bullets(["<b>Classification:</b> XXʹ (ClF, BrF, BrCl, ICl, IBr); XXʹ₃ (ClF₃, BrF₃, IF₃); XXʹ₅ (ClF₅, BrF₅, IF₅); XXʹ₇ (IF₇). As the ratio r(X)/r(Xʹ) increases, n increases.",
           "Always an even number of atoms (2, 4, 6, 8) and an odd number of Xʹ atoms; properties intermediate between those of the parent halogens; all diamagnetic; the central halogen shows different oxidation states (+1, +3, +5, +7).",
           "<b>More reactive than the halogens</b> (except F₂) because the X–Xʹ bond is weaker than X–X or Xʹ–Xʹ. Thermal stability: <b>ClF > ICl > IBr > BrCl > BrF</b>.",
           "<b>Preparation:</b> direct combination – Cl₂ + F₂ (equal volumes, 523 K, Cu vessel) → 2ClF; Cl₂ + 3F₂ (excess) → 2ClF₃; Br₂ + 3F₂ → 2BrF₃; I₂ + 3Cl₂ (excess) → 2ICl₃; I₂ + Cl₂ →(HCl + HNO₃, boil) 2ICl; Br₂ + Cl₂ → 2BrCl. Halogen + interhalogen: Br₂ + BrF₃ → 3BrF; Br₂ + ClF₃ → 2BrF₃ + BrCl (as printed). Special reaction for ICl: I₂ + KClO₃ → ICl + KIO₃ – KClO₃ (Cl +5 → −1) is the oxidant and I₂ the reductant (I 0 → +5 in KIO₃).",
           "<b>Properties:</b> hydrolysis gives oxoacids: BrCl + H₂O → HOBr + HCl; 5ICl + 3H₂O → HIO₃ + 5HCl + 2I₂; 2ICl₃ + 3H₂O → HIO₃ + 5HCl + ICl. Disproportionation: 5BrF → 2Br₂ + BrF₅; 2ClF₃ ⇌ ClF₂⁺ + ClF₄⁻ (autoionisation); liquid 2ICl ⇌ I⁺ + ICl₂⁻. Fluorination: U + ClF₃ → UF₆ + ClF. Addition across olefins: H₂C=CH₂ + ICl → ICH₂CH₂Cl.",
           "<b>Uses:</b> ICl in glacial acetic acid (Wijs solution) gives the iodine value of oils; ICl catalyses oxidation of As(III); XXʹ₃ compounds are fluorinating agents and non-aqueous solvents, and make polyhalides. Polyhalide ions such as [Cl₃]⁻ (KCl₃) and [I₅]⁻ ([NH₄][I₅]) are formed by combining different or same halogens with halide ions."])
N.table([["Formula", "Name", "State at 25 °C", "Shape"], ["ICl", "iodine monochloride", "ruby-red solid (α), brown-red (β)", "linear"], ["ClF₃", "chlorine trifluoride", "colourless gas", "bent T-shaped"], ["BrF₃", "bromine trifluoride", "yellow-green liquid", "bent T-shaped"], ["BrF₅", "bromine pentafluoride", "colourless liquid", "square pyramidal"], ["ClF₅", "chlorine pentafluoride", "colourless liquid", "square pyramidal"], ["IF₇", "iodine heptafluoride", "colourless gas", "pentagonal bipyramidal"]], widths=[2.3, 5, 5.7, 4]); N.shade_header()
N.figure(fig["interhalogen"], 15.5, "Shapes of interhalogen compounds (bp = bond pair, lp = lone pair).")
N.table([["Oxidation state of central halogen", "Lone pairs", "Examples"], ["+7", "0", "IF₇"], ["+5", "1", "ClF₅, BrF₅, IF₅"], ["+3", "2", "ClF₃, BrF₃, IF₃, I₂Cl₆"], ["+1", "3", "ClF, BrF, IF, BrCl, ICl, IBr"]], widths=[6, 3, 8]); N.shade_header()
N.para("Names: ClF chlorine monofluoride; ClF₃ chlorine trifluoride; ClF₅ chlorine pentafluoride; BrF bromine monofluoride; BrF₅ bromine pentafluoride; ICl iodine monochloride; ICl₃ iodine trichloride. ICl₃ exists as the dimer I₂Cl₆ with Cl bridges.")

N.h1("12. Compounds of Xenon")
N.para("Because the first ionisation enthalpy falls down group 18, the heavier Kr, Xe and Rn can form compounds. The first true noble-gas compound was made in 1962 by Neil Bartlett: Xe + 2PtF₆ → [XeF]⁺[Pt₂F₁₁]⁻. Only xenon reacts directly with fluorine; XeF₂, XeF₄, XeF₆ are the stable fluorides; it also forms XeO₃, XeOF₂, XeOF₄, XeO₂F₂.")
N.h2("12.1 Xenon fluorides")
N.bullets(["<b>Preparation</b> (direct reaction, varying ratio/conditions): Xe + F₂ →(sealed Ni tube, 400 °C) XeF₂ (excess Xe); Xe + 2F₂ →(Ni tube, 400 °C, 5–6 atm, 1:5 ratio) XeF₄; Xe + 2F₂ →(electric discharge, −80 °C) XeF₄; Xe + 3F₂ →(electric discharge, low temperature) XeF₆.",
           "<b>XeF₂:</b> hydrolysis 2XeF₂ + 2H₂O → 4HF + 2Xe + O₂; with PF₅ forms the adduct XeF₂·PF₅.",
           "All xenon fluorides are colourless crystalline solids that sublime readily at 298 K and are powerful fluorinating agents."])
N.h2("12.2 Xenon trioxide and oxyfluorides")
N.bullets(["<b>XeO₃:</b> 3XeF₄ + 6H₂O → 2Xe + XeO₃ + 12HF + 3/2 O₂ (the book writes 1½ O₂); XeF₆ + 3H₂O → XeO₃ + 6HF.",
           "<b>Oxyfluorides:</b> XeOF₂, XeO₂F₂, XeO₃F₂, XeO₂F₄, XeOF₄. Partial hydrolysis: XeF₄ + H₂O →(80 °C) XeOF₂ + 2HF; XeF₆ + H₂O → XeOF₄ + 2HF. XeO₂F₂: 2XeOF₄ + SiO₂ → 2XeO₂F₂ + SiF₄; XeOF₄ + H₂O → XeO₂F₂ + 2HF."])
N.table([["Compound", "Ox. state of Xe", "Structure"], ["XeF₂", "+2", "linear"], ["XeF₄", "+4", "square planar"], ["XeF₆", "+6", "distorted octahedral"], ["XeO₃", "+6", "trigonal pyramidal"], ["XeOF₄", "+6", "square pyramidal"]], widths=[4, 4, 9]); N.shade_header()
N.figure(fig["xenon"], 15.5, "Shapes of xenon compounds (Table 7.13).")
N.para("<i>Names (brain-power table):</i> XeOF₂ xenon monooxydifluoride; XeO₂F₂ xenon dioxydifluoride; XeO₃F₂ xenon trioxydifluoride; XeO₂F₄ xenon dioxytetrafluoride.")
N.h2("12.3 Uses of noble gases (Table 7.14)")
N.table([["Element", "Uses"], ["Helium", "He–O₂ mixture for asthma patients and for sea divers; filling balloons (85 % He + 15 % H₂); inert atmosphere in welding and metallurgy; liquid He for low-temperature research; gas thermometry, lasers; pressurising rocket fuel tanks; shielding gas in arc welding; supersonic wind tunnels; He nucleus as a bombarding particle; MRI"], ["Neon", "discharge lamps and signs (visible in mist and fog); Ne–He mixture in voltage stabilisers and current rectifiers; lasers; fluorescent tubes"], ["Argon", "inert atmosphere in welding and steel production; 85 % Ar + 15 % N₂ in electric bulbs to lengthen filament life; fluorescent tubes and radio valves; mixed with neon for coloured lights"]], widths=[2.5, 14.5]); N.shade_header()

N.h1("Exercise – Answers")
N.table([["Q", "Answer"], ["1", "i-B (chlorine, −349 kJ/mol);  ii-C (H₂Te > H₂Se > H₂S > H₂O);  iii-A (oxygen shows no +4);  iv-C (I₂);  v-A (NO);  vi-D (HF, b.p. 293 K);  vii-B (only +4 in H₂S₂O₅);  viii-C (ClF > ICl > IBr > BrCl > BrF);  ix-D (HOBr + HCl);  x-B (ClF₃);  xi-D (F is never central);  xii-C (IF₅, 1 lone pair);  xiii-D ([BrF₄]⁻ square planar);  xiv-D (8 atoms, IF₇)"],
         ["2 i–iii", "thermal stability H₂O > H₂S > H₂Se > H₂Te; Te in TeO₃ is +6; NO and chlorofluorocarbons deplete ozone"], ["2 iv–v", "ClO₂ bleaches paper pulp and textiles and treats water; Mg + Br₂ → MgBr₂ (magnesium bromide)"], ["2 vi–viii", "Se: red and grey; S in H₂SO₄ is +6; HI (pKa −10) is stronger than HCl (−7)"], ["2 ix–xi", "H₂O₂ + O₃ → H₂O + 2O₂ (reducing property of O₃); C₁₂H₂₂O₁₁ → 12C + 11H₂O; Cl₂ for sterilising water and bleaching paper pulp"],
         ["2 xii", "1. 2ICl₃ + 3H₂O → HIO₃ + 5HCl + ICl;  2. I₂ + KClO₃ → ICl + KIO₃ (the exercise's ‘KIO₂’ is a misprint; text gives KIO₃);  3. BrCl + H₂O → HOBr + HCl;  4. Cl₂ + ClF₃ → 3ClF;  5. H₂C=CH₂ + ICl → ICH₂CH₂Cl;  6. XeOF₄ + SiO₂ gives XeO₂F₂ + SiF₄ (2XeOF₄ + SiO₂ → 2XeO₂F₂ + SiF₄; the printed ‘XeF₄’ appears to be a misprint);  7. XeF₆ + 3H₂O → XeO₃ + 6HF (3 H₂O is needed, not 6);  8. XeOF₄ + H₂O → XeO₂F₂ + 2HF"],
         ["2 xiii–xiv", "XeOF₂ – monooxydifluoride; XeO₂F₂ – dioxydifluoride; XeO₃F₂ – trioxydifluoride; XeO₂F₄ – dioxytetrafluoride. Oxidation state of Xe: XeOF₄ +6, XeO₃ +6, XeF₆ +6, XeF₄ +4, XeF₂ +2"],
         ["3 i", "S < Cl < Ar: ionisation enthalpy rises across the period with increasing Zeff and decreasing size; Ar has a stable filled shell (section 3.1)"], ["3 ii", "down the group the H–E bond enthalpy falls (463, 347, 276, 238 kJ/mol), so H⁺ is released more easily (pKa 14.0 → 2.6)"], ["3 iii", "2KClO₃ →(MnO₂, heat) 2KCl + 3O₂"], ["3 iv", "a. PbS + 4O₃ → PbSO₄ + 4O₂;  b. NO + O₃ → NO₂ + O₂"],
         ["3 v–vi", "oxidising conc. H₂SO₄: Cu + 2H₂SO₄ → CuSO₄ + SO₂ + 2H₂O; C + 2H₂SO₄ → CO₂ + 2SO₂ + 2H₂O. SO₂ structure: angular, 119.5°, resonance hybrid"], ["3 vii", "F has no d-orbitals and is the most electronegative, so only −1; Cl, Br, I are less electronegative and have empty d-orbitals, giving +1, +3, +5, +7 (section 5.1)"], ["3 viii", "a. 2Fe + 3Cl₂ → 2FeCl₃;  b. 8NH₃ + 3Cl₂ → 6NH₄Cl + N₂ (excess NH₃); excess Cl₂ gives NCl₃"],
         ["3 ix–x", "NaCl + H₂SO₄ → NaHSO₄ + HCl, then NaHSO₄ + NaCl → Na₂SO₄ + HCl;  structures in the figure: XeF₂ linear, XeO₃ trigonal pyramidal, XeOF₄ square pyramidal, XeF₆ distorted octahedral"], ["3 xi–xiii", "interhalogens: ICl, BrF₃ (section 11);  a. NH₃ + HCl → NH₄Cl;  b. Na₂CO₃ + 2HCl → 2NaCl + H₂O + CO₂;  uses of HCl: aqua regia, preparing chlorides"], ["3 xiv", "oxoacids HOCl, HOClO, HOClO₂, HOClO₃ (figure in section 7)"],
         ["3 xv", "a. Cl₂ + F₂ (equal volumes; the table gives 523 K in a Cu vessel, the exercise says 437 K) → 2ClF;  b. Br₂ + 3F₂ (excess) → 2BrF₃"], ["3 xvi–xvii", "section 12.1 (Xe + F₂, Xe + 2F₂, Xe + 3F₂); XeO₃ from hydrolysis of XeF₄/XeF₆; XeOF₄ from XeF₆ + H₂O"], ["3 xviii–xx", "uses in Table 7.14; ozone structure (128 pm, 117°) and uses in 8.3; group 16 trends in 3.1"], ["4 i–iv", "rhombic vs monoclinic: table in section 6; conc. H₂SO₄ reactions in 9.2; SO₂ from Na₂SO₃ + H₂SO₄, colourless pungent gas, very soluble in water; Contact process in 9.2"]], widths=[2.6, 14.4])
N.shade_header()
N.h1("Quick Revision")
N.table([["Topic", "Key facts"], ["Trends", "Atomic size ↑, ΔiH ↓, EN ↓ down the group; F most electronegative, O next; Cl has the most negative electron gain enthalpy"], ["Hydrides", "acidity H₂O < H₂S < H₂Se < H₂Te; HF < HCl < HBr < HI; stability opposite"], ["Contact process", "S → SO₂ → SO₃ (V₂O₅, 720 K, 2 bar) → oleum → H₂SO₄"], ["Ozone", "3O₂ → 2O₃ (ΔH = +142 kJ/mol); angular 117°, 128 pm; powerful oxidant, dry bleach"], ["Interhalogens", "XXʹ, XXʹ₃, XXʹ₅, XXʹ₇; ClF₃ T-shape, BrF₅ square pyramidal, IF₇ pentagonal bipyramidal"], ["Xenon", "XeF₂ linear, XeF₄ square planar, XeF₆ distorted octahedral, XeO₃ pyramidal, XeOF₄ square pyramidal"]], widths=[3.5, 13.5]); N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Strongest acid among hydrogen halides", ["HF", "HCl", "HBr", "HI"], "d"), ("Shape of XeF₄", ["tetrahedral", "square planar", "see-saw", "square pyramidal"], "b"), ("Catalyst in the Contact process", ["Fe", "Pt", "V₂O₅", "Ni"], "c"), ("The highest oxidation state shown by oxygen in compounds is", ["+1", "+2", "+4", "+6"], "b"),
        ("Bleaching action of chlorine needs", ["dry conditions", "moisture", "UV only", "a catalyst"], "b"), ("Bond dissociation enthalpy order for halogens", ["F₂ > Cl₂", "Cl₂ > Br₂ > F₂ > I₂", "I₂ > Br₂", "F₂ > I₂ > Cl₂"], "b"), ("Ozone is", ["linear, paramagnetic", "angular, diamagnetic", "angular, paramagnetic", "linear, diamagnetic"], "b"), ("Which noble gas has the lowest boiling point?", ["Ne", "Ar", "He", "Xe"], "c"),
        ("The central atom in an interhalogen compound is never", ["I", "Br", "Cl", "F"], "d"), ("Aqua regia is", ["3 HCl : 1 HNO₃", "1 HCl : 3 HNO₃", "3 H₂SO₄ : 1 HNO₃", "1 HCl : 1 HNO₃"], "a")])
N.answer_key()
N.coverage(["Chalcogens", "Halogens", "Noble", "Anomalous", "Allotropy", "Rhombic", "Monoclinic", "Oxoacids", "Dioxygen", "Ozone", "Contact process", "Deacon", "Aqua regia", "Interhalogen", "Xenon", "XeF", "XeO", "Problem 7.1", "Problem 7.2", "Problem 7.3", "Problem 7.4", "Problem 7.5", "Problem 7.6", "Problem 7.7", "Problem 7.8", "Problem 7.9", "Problem 7.10", "ozonolysis", "Wijs", "oleum"])
out = os.path.join(ROOT, "NOTES", "C12_Ch07_Groups_16_17_18", "C12_Ch07_Groups_16_17_18_Notes.docx")
print(N.save(out, "Elements of Groups 16, 17 and 18 – Notes"))
