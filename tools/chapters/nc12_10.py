"""Gurukul NOTES – Chemistry XII, Ch 10 Halogen Derivatives."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nc12_10_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
bp = dict(F=194.6, Cl=248.8, Br=276.6, I=315.4)
assert bp["F"] < bp["Cl"] < bp["Br"] < bp["I"]
ln = dict(F=139, Cl=178, Br=193, I=214); en = dict(F=452, Cl=351, Br=293, I=234)
assert ln["F"] < ln["Cl"] < ln["Br"] < ln["I"] and en["F"] > en["Cl"] > en["Br"] > en["I"]
assert 59 < 71 < 91 < 102                                        # 2-BrPr < 1-BrPr < iBuBr < nBuBr (Ex 2 vii)
assert 375 > 364 > 346                                           # n-, sec-, tert-butyl bromide
assert 453 > 448 > 446 and 323 > 256 > 249                       # dichlorobenzene b.p. o > p > m ; m.p. p > o > m
assert 2 * 5 + 2 * 1 == 12 and 6 + 6 == 12                       # neopentane C5H12 ; Wurtz dimer C10 (2,2,5,5-tetramethylhexane C10H22)
assert 10 * 2 + 2 == 22

N = Notes("CHEMISTRY", "Ch10", class_label="12")
N.title("Chapter 10 : Halogen Derivatives", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Classification and IUPAC naming of haloalkanes and haloarenes; methods of preparation (Lucas, SOCl₂, Finkelstein, Swarts, Sandmeyer)",
      "Physical properties; chirality and optical isomerism (enantiomers, racemic mixture, Fischer projection)",
      "Nucleophilic substitution SN1 / SN2, elimination (Saytzeff), Grignard and Wurtz reactions; haloarenes (Wurtz–Fittig, SNAr, electrophilic substitution); uses and environmental effects (DDT, freons)"])
N.h1("1. Classification")
N.para("Halogen derivatives are formed when one or more hydrogen atoms of a hydrocarbon are replaced by halogen atoms (F, Cl, Br, I). They are classified (a) by the hydrocarbon skeleton – <b>haloalkanes, haloalkenes, haloalkynes, haloarenes</b> – and (b) by the number of halogen atoms – <b>mono, di, tri and polyhalogen</b> compounds.")
N.figure(fig["classify"], 15.5, "Classification of halogen derivatives; reactivity in nucleophilic substitution depends on the type of carbon bearing X.")
N.table([["Type", "Halogen attached to", "Example"], ["Alkyl halide (1°, 2°, 3°)", "sp³ C of an alkyl group (bearing 1, 2 or 3 other carbons)", "CH₃CH₂Br, (CH₃)₂CHCl, (CH₃)₃CBr"], ["Allylic halide", "sp³ C next to a C=C", "CH₂=CH–CH₂Br (3-bromopropene)"], ["Benzylic halide", "sp³ C next to a benzene ring", "C₆H₅CH₂I (benzyl iodide)"], ["Vinylic halide", "sp² C of a C=C", "CH₂=CHCl (vinyl chloride)"], ["Aryl halide", "sp² C of the benzene ring", "C₆H₅Cl, p-iodotoluene"]], widths=[4, 7, 6]); N.shade_header()
N.h1("2. Nomenclature")
N.para("The halogen is a substituent (fluoro, chloro, bromo, iodo) on the parent chain, numbered to give the lowest locants; substituents are cited alphabetically. Common names use the alkyl group + halide.")
N.table([["Structure", "Common name", "IUPAC name"], ["CH₂Cl₂", "methylene chloride", "dichloromethane"], ["CH₃CH(Cl)CH₃", "isopropyl chloride", "2-chloropropane"], ["(CH₃)₃CBr", "tert-butyl bromide", "2-bromo-2-methylpropane"], ["(CH₃)₃CCH₂Cl", "neopentyl chloride", "1-chloro-2,2-dimethylpropane"], ["CH₂=CHCl", "vinyl chloride", "chloroethene"], ["CH₂=CHCH₂Br", "allyl bromide", "3-bromopropene"], ["C₆H₅CH₂I", "benzyl iodide", "(iodomethyl)benzene"], ["p-CH₃C₆H₄I", "p-iodotoluene", "1-iodo-4-methylbenzene"], ["m-C₆H₄Cl₂", "m-dichlorobenzene", "1,3-dichlorobenzene"]], widths=[4.5, 5.5, 7]); N.shade_header()
N.h1("3. Methods of Preparation")
N.h2("3.1 From alcohols")
N.bullets(["<b>With halogen acids:</b> R–OH + HX → R–X + H₂O. Reactivity of alcohols 3° > 2° > 1°; of acids HI > HBr > HCl. For chlorides the <b>Lucas reagent</b> (conc. HCl + anhydrous ZnCl₂) is used; bromides from NaBr + H₂SO₄; iodides from NaI in 95 % H₃PO₄ (H₂SO₄ would oxidise HI to I₂).",
           "<b>With phosphorus halides:</b> R–OH + PCl₅ → RCl + POCl₃ + HCl;  3 R–OH + PX₃ → 3 R–X + H₃PO₃ (X = Br, I – PBr₃ and PI₃ are made in situ from red P + Br₂ or I₂).",
           "<b>With thionyl chloride (best method):</b> R–OH + SOCl₂ → R–Cl + SO₂↑ + HCl↑. The by-products are gases, so the haloalkane is obtained pure and in good yield."])
N.h2("3.2 From hydrocarbons")
N.bullets(["<b>Addition of HX to alkenes:</b> Markovnikov addition (X goes to the carbon with fewer H); with HBr and a peroxide the <b>anti-Markovnikov</b> (free-radical) product forms. <i>Problem 10.1:</i> 1-bromo-1-methylcyclohexane is made by adding HBr to either methylenecyclohexane or 1-methylcyclohexene – both give the tertiary carbocation / Markovnikov product.",
           "<b>Addition of X₂</b> to alkenes gives vicinal dihalides: CH₂=CH₂ + Br₂ → BrCH₂CH₂Br.",
           "<b>Allylic halogenation</b> of alkenes at high temperature replaces the allylic H: CH₃CH=CH₂ + Cl₂ (500–600 °C) → ClCH₂CH=CH₂ + HCl.",
           "<b>Free-radical halogenation of alkanes</b> gives a mixture of isomers and polyhalides, so it is not a good laboratory method (Ex 3 iv)."])
N.h2("3.3 Halogen exchange")
N.bullets(["<b>Finkelstein reaction:</b> R–Cl (or R–Br) + NaI → R–I + NaCl↓ in dry acetone. NaCl/NaBr are insoluble in acetone and precipitate, driving the equilibrium forward.",
           "<b>Swarts reaction:</b> alkyl chloride/bromide heated with a metallic fluoride (AgF, Hg₂F₂, CoF₂ or SbF₃) gives the alkyl fluoride: 2 CH₃Br + Hg₂F₂ → 2 CH₃F + Hg₂Br₂. It is the best method for alkyl fluorides."])
N.h2("3.4 Haloarenes")
N.bullets(["<b>Electrophilic substitution:</b> arene + Cl₂ or Br₂ with Fe / FeCl₃ / AlCl₃ (Lewis acid). Toluene + Br₂/Fe → o- and p-bromotoluene (mixture, separated by fractional distillation). Iodination is reversible, so an oxidant (HNO₃ or HIO₄) is added to remove the HI formed.",
           "<b>Sandmeyer reaction</b> from benzenediazonium salts with CuCl/HCl, CuBr/HBr (Chapter 13); aryl fluorides and iodides use HBF₄ (Balz–Schiemann) and KI."])
N.h1("4. Physical Properties")
N.para("The C–X bond is polar (C δ⁺ – X δ⁻) because halogens are more electronegative than carbon. Haloalkanes are therefore polar but cannot form hydrogen bonds with water – they are <b>insoluble in water</b> (energy needed to break H-bonds in water is not repaid) and dissolve in organic solvents.")
N.figure(fig["trends"], 15.5, "Trends down the halogen group: bond length and boiling point rise, bond enthalpy falls (Table 10.2).")
N.table([["C–X", "Bond length (pm)", "Bond enthalpy (kJ/mol)", "Dipole moment (D)"], ["C–F", "139", "452", "1.847"], ["C–Cl", "178", "351", "1.860"], ["C–Br", "193", "293", "1.830"], ["C–I", "214", "234", "1.636"]], widths=[3, 4.5, 5, 4.5]); N.shade_header()
N.bullets(["<b>Boiling point:</b> RI > RBr > RCl > RF (CH₃F 194.6 K, CH₃Cl 248.8 K, CH₃Br 276.6 K, CH₃I 315.4 K) – larger, more polarisable halogen means stronger van der Waals forces. For the same halogen b.p. rises with the number of carbon atoms and <b>falls with branching</b> (surface area decreases): n-butyl bromide 375 K, sec-butyl 364 K, tert-butyl 346 K.",
           "<b>Dichlorobenzenes:</b> b.p. ortho 453 K, meta 446 K, para 448 K; m.p. ortho 256 K, meta 249 K, <b>para 323 K</b>. The para isomer is symmetrical and packs best in the crystal lattice, hence the highest melting point.",
           "<b>Problem 10.2</b> (arrange by b.p.): CH₃Cl < CH₃Br < CH₂Br₂ < CHBr₃ – more and heavier halogens give more polarisable molecules."])
N.h1("5. Optical Isomerism")
N.para("A carbon bonded to <b>four different groups</b> is a <b>chiral (asymmetric) centre</b> (C*). A molecule with one chiral centre, such as 2-chlorobutane CH₃–C*HCl–CH₂CH₃, is non-superimposable on its mirror image – it exists as a pair of <b>enantiomers</b> (Pasteur). A chiral molecule is <b>optically active</b>: it rotates the plane of plane-polarised light (light produced by passing ordinary light through a Nicol prism). The enantiomer rotating clockwise is <b>dextrorotatory, d or (+)</b>; the other, anticlockwise, is <b>laevorotatory, l or (–)</b>; both rotate by the same angle.")
N.figure(fig["chiral"], 15.5, "Enantiomers of 2-chlorobutane (wedge formulae) – mirror images that cannot be superposed.")
N.bullets(["An equimolar (1 : 1) mixture of d and l forms is a <b>racemic mixture</b>, denoted (±) or dl. It is optically inactive by <b>external compensation</b> – the rotations cancel.",
           "<b>Fischer projection:</b> the chiral carbon is at the intersection of a cross; vertical bonds go back from the viewer, horizontal bonds come forward. Swapping any two groups converts one enantiomer into the other. <i>Try this:</i> draw the two enantiomers of lactic acid CH₃CH(OH)COOH and the wedge formula of 2-bromobutane.",
           "Compounds that are NOT chiral: 1-bromobutane, 1,1-dibromobutane, 2,3-dibromobutane (meso form has a plane of symmetry – see Ex 1 v: only 2-bromobutane is chiral among the options)."])
N.h1("6. Chemical Properties")
N.para("<b>Test for halogen (lab):</b> boil the compound with aqueous NaOH (the halide is converted to X⁻), acidify with dilute HNO₃ and add AgNO₃ – AgCl (white), AgBr (pale yellow), AgI (yellow) precipitate.")
N.h2("6.1 Nucleophilic substitution (SN) reactions")
N.para("A nucleophile (electron-pair donor) attacks the electrophilic carbon and the halide leaves (<b>leaving group</b>, taking the bond pair). Reactivity: RI > RBr > RCl (weaker C–X bond, better leaving group); and 1°, 2°, 3° depends on the mechanism (6.2).")
N.table([["Reagent", "Product", "Notes"], ["aq. NaOH / KOH (or moist Ag₂O)", "R–OH alcohol", "hydrolysis"], ["NaOR′ (alkoxide)", "R–O–R′ ether", "Williamson synthesis"], ["R′COOAg", "R′COOR ester", "silver carboxylate"], ["NH₃ (alc., pressure, excess)", "R–NH₂ primary amine + HX", "excess NH₃ avoids further alkylation"], ["KCN (alc.)", "R–CN alkyl cyanide (nitrile)", "attack through carbon"], ["AgCN (alc.)", "R–NC isocyanide + AgX↓", "attack through nitrogen"], ["KNO₂", "R–O–N=O alkyl nitrite", "attack through oxygen"], ["AgNO₂", "R–NO₂ nitroalkane + AgX↓", "attack through nitrogen"]], widths=[5, 6, 6]); N.shade_header()
N.box("remember", "Ambident nucleophiles", ["CN⁻ and NO₂⁻ can attack through two different atoms. KCN is predominantly <b>ionic</b>, so free cyanide ion attacks through <b>C</b> (C–C bond is stronger than C–N) → R–CN. AgCN is mainly <b>covalent</b>: carbon is tied to Ag, so N donates its pair → R–NC.",
        "In the same way KNO₂ (ionic) gives R–ONO (attack through O) whereas AgNO₂ (covalent) gives R–NO₂ (attack through N). <i>Can you tell:</i> that is why silver nitrite gives nitroalkane and sodium nitrite gives alkyl nitrite."])
N.h2("6.2 Mechanisms of SN reactions")
N.para("The mechanism is deduced from kinetics. Two limiting mechanisms operate.")
N.h2("(a) SN2 – substitution nucleophilic bimolecular")
N.para("CH₃Br + OH⁻ → CH₃OH + Br⁻ obeys second-order kinetics: <b>rate = k [CH₃Br][OH⁻]</b>. Both reactants are in the slow (and only) step, so bond making and bond breaking are <b>simultaneous</b>.")
N.figure(fig["sn2"], 15.5, "SN2 mechanism: one step, pentacoordinate transition state and energy profile with a single maximum.")
N.bullets(["Single-step mechanism; the nucleophile attacks from the <b>back side</b> (opposite to the leaving group) to avoid steric and electrostatic repulsion.",
           "In the transition state carbon is pentacoordinate: three σ bonds in one plane at 120°, and the partial Nu···C···X bonds along a line perpendicular to this plane; the negative charge is spread over Nu and X.",
           "At a chiral carbon the product has the <b>opposite configuration</b> – <b>Walden inversion</b> (like an umbrella turning inside out)."])
N.h2("(b) SN1 – substitution nucleophilic unimolecular")
N.para("(CH₃)₃CBr + OH⁻ → (CH₃)₃COH + Br⁻ follows first-order kinetics: <b>rate = k [(CH₃)₃CBr]</b>; the nucleophile does not appear in the rate law.")
N.figure(fig["sn1"], 15.5, "SN1 mechanism: slow ionisation to a planar carbocation, fast attack by the nucleophile.")
N.bullets(["<b>Step I (slow, rate-determining, reversible):</b> heterolysis of C–Br gives a planar carbocation (CH₃)₃C⁺ and Br⁻.",
           "<b>Step II (fast):</b> the nucleophile uses its lone pair to bond to the carbocation.",
           "At a chiral carbon the nucleophile can attack the flat carbocation from either face, giving both enantiomers in nearly equal amounts – <b>racemisation</b>."])
N.table([["Feature", "SN1", "SN2"], ["Kinetics", "first order, rate = k[RX]", "second order, rate = k[RX][Nu⁻]"], ["Steps", "two (carbocation intermediate)", "one (transition state only)"], ["Stereochemistry", "racemisation", "inversion (Walden)"], ["Substrate order", "3° > 2° > 1° > CH₃X", "CH₃X > 1° > 2° > 3°"], ["Nucleophile", "strength does not matter", "strong nucleophile favours"], ["Solvent", "polar protic (stabilises ions)", "polar aprotic / low polarity"]], widths=[4, 6.5, 6.5]); N.shade_header()
N.para("<i>Use your brain power:</i> compound (A) CH₃–C(Br)(C₂H₅)(n-C₃H₇) reacting with OH⁻ by SN1 gives two enantiomeric alcohols (racemic mixture); compound (B) with chiral C(H)(CH₃)(C₂H₅)Cl reacting by SN2 gives the single alcohol of inverted configuration.")
N.h2("(c) Factors affecting the mechanism")
N.bullets(["<b>Nature of substrate.</b> SN2: the crowded pentacoordinate transition state is least strained for methyl and primary halides. SN1: the planar carbocation relieves crowding and is stabilised by +I effect and hyperconjugation of the α-hydrogens, so tertiary halides are best. Secondary halides use either or a mixed mechanism depending on conditions.",
           "<b>Nucleophile.</b> A stronger nucleophile favours SN2; SN1 is independent of it. An anion is a better nucleophile than its conjugate acid (RO⁻ > ROH); across a period nucleophilicity falls left to right (NH₃ > H₂O); down a group it rises (I⁻ > Cl⁻).",
           "<b>Solvent.</b> Polar protic solvents solvate and stabilise the ions – they speed up SN1 but slow SN2 (the nucleophile is deactivated by solvation). Aprotic or low-polarity solvents favour SN2."])
N.example("Problem 10.4 – why do primary allylic and benzylic halides react readily by SN1?", ["SN1 needs a carbocation. The allyl cation CH₂=CH–CH₂⁺ ↔ ⁺CH₂–CH=CH₂ and the benzyl cation (positive charge delocalised over the ring) are resonance stabilised, so the first step is easy."], "Resonance stabilisation of the carbocation intermediate")
N.example("Problem 10.5 – which reacts faster by SN2: 1-chlorobutane or 2-chlorobutane?", ["SN2 is hindered by crowding in the transition state: primary > secondary > tertiary. 1-Chlorobutane is primary."], "1-Chlorobutane")
N.h2("6.3 Elimination – dehydrohalogenation")
N.para("A haloalkane with at least one β-hydrogen, boiled with <b>alcoholic KOH</b>, loses H (from the β-carbon) and X (from the α-carbon) to form an alkene (β- or 1,2-elimination). With aqueous KOH substitution (alcohol) is the main reaction; alcoholic KOH, a stronger base, favours elimination.")
N.para("2-Bromobutane + alc. KOH, Δ → but-2-ene (major, ~80 %) + but-1-ene (minor). <b>Saytzeff rule:</b> the preferred product is the alkene with the greater number of alkyl groups on the doubly bonded carbons (the more stable alkene). Stability: R₂C=CR₂ > R₂C=CHR > R₂C=CH₂, RCH=CHR > RCH=CH₂.")
N.box("remember", "Elimination versus substitution", ["Tertiary halides prefer elimination, primary prefer substitution.", "Bulky, strong bases (they abstract H⁺) favour elimination; weaker bases that act as nucleophiles favour substitution.", "Less polar solvent and high temperature favour elimination; polar solvent and low temperature favour substitution."])
N.h2("6.4 Reaction with metals")
N.bullets(["<b>Grignard reagent:</b> R–X + Mg (dry ether) → R–Mg–X. The C–Mg bond is polar (Cδ⁻–Mg δ⁺), so carbon is nucleophilic. It is destroyed by anything with an acidic hydrogen: R–MgX + H₂O → R–H + Mg(OH)X; with CH₃OH → R–H + Mg(OCH₃)X; with NH₃ → R–H + Mg(NH₂)X. Hence the reaction must be done under <b>anhydrous</b> conditions (Ex 3 iii). Victor Grignard received the 1912 Nobel Prize for this work. Vinyl and aryl halides also form Grignard reagents.",
           "<b>Wurtz reaction:</b> 2 R–X + 2 Na (dry ether) → R–R + 2 NaX; 2 C₂H₅Br + 2 Na → CH₃CH₂CH₂CH₃ + 2 NaBr. A mixture of two different halides gives all three alkanes (CH₃Br + C₂H₅Br → ethane, propane and butane).",
           "<b>Reduction:</b> R–X + 2[H] (Zn–Cu / alcohol, or LiAlH₄) → R–H + HX."])
N.h1("7. Haloarenes")
N.h2("7.1 Low reactivity towards nucleophilic substitution")
N.bullets(["<b>Resonance:</b> a lone pair on Cl is conjugated with the ring, giving the C–Cl bond partial double-bond character. C–Cl is therefore shorter and stronger in chlorobenzene (169 pm) than in chloroalkanes (178 pm).",
           "<b>sp² carbon:</b> the carbon bonded to X is sp² hybridised (more s-character, holds the halogen more tightly).",
           "SN1 is ruled out because the phenyl cation is not resonance-stabilised; SN2 is ruled out because the ring blocks back-side attack."])
N.para("Electron-withdrawing groups (–NO₂) at the <b>ortho / para</b> positions activate the halogen towards substitution; more such groups give higher reactivity, while a meta nitro group has almost no effect.")
N.table([["Substrate", "Conditions", "Product"], ["chlorobenzene", "NaOH, 623 K, 300 atm; then H₃O⁺", "phenol"], ["p-nitrochlorobenzene", "NaOH, 433 K; then H₃O⁺", "p-nitrophenol"], ["2,4-dinitrochlorobenzene", "aq. Na₂CO₃, 403 K; then H₃O⁺", "2,4-dinitrophenol"], ["2,4,6-trinitrochlorobenzene", "warm water", "2,4,6-trinitrophenol (picric acid)"]], widths=[5.5, 6.5, 5]); N.shade_header()
N.para("<i>Why does the p-nitro group help?</i> The OH⁻ adds in the slow step to give a carbanion intermediate; the nitro group at the para position extends conjugation and stabilises it by resonance (one structure puts the negative charge on the nitro oxygen). In the fast step Cl⁻ is lost.")
N.h2("7.2 Reactions with metals – Wurtz–Fittig and Fittig")
N.bullets(["<b>Wurtz–Fittig:</b> aryl halide + alkyl halide + 2 Na (dry ether) → alkylbenzene: C₆H₅Br + CH₃Br + 2 Na → C₆H₅CH₃ (toluene) + 2 NaBr.",
           "<b>Fittig:</b> two aryl halide molecules only: 2 C₆H₅Cl + 2 Na → C₆H₅–C₆H₅ (biphenyl) + 2 NaCl."])
N.h2("7.3 Electrophilic substitution")
N.para("The –I effect of Cl is stronger than its +R effect, so the ring is <b>deactivated</b> (slower than benzene) but the halogen is <b>o-/p- directing</b> (resonance puts extra electron density on those positions). The para product usually predominates because ortho is sterically hindered.")
N.table([["Reaction", "Reagent", "Products from chlorobenzene"], ["Halogenation", "Cl₂ / anhyd. FeCl₃", "1,4-dichlorobenzene (major) + 1,2-dichlorobenzene"], ["Nitration", "conc. HNO₃ + conc. H₂SO₄, Δ", "1-chloro-4-nitrobenzene (major) + 1-chloro-2-nitrobenzene"], ["Sulfonation", "fuming H₂SO₄, Δ", "4-chlorobenzenesulfonic acid + 2-isomer"], ["Friedel–Crafts alkylation", "CH₃Cl / anhyd. AlCl₃", "4-chlorotoluene (major) + 2-chlorotoluene"], ["Friedel–Crafts acylation", "CH₃COCl / anhyd. AlCl₃", "4-chloroacetophenone (major) + 2-isomer"]], widths=[4, 5.5, 7.5]); N.shade_header()
N.figure(fig["summary"], 15.5, "Summary of the reactions of an alkyl halide R–X.")
N.h1("8. Uses and Environmental Effects of Polyhalogen Compounds")
N.table([["Compound", "Uses", "Harmful effects"], ["Dichloromethane CH₂Cl₂", "solvent, aerosol propellant", "dizziness, nausea, headache; damages cornea"], ["Chloroform CHCl₃", "solvent for gums, fats, resins; makes refrigerant R-22; source of dichlorocarbene", "depresses the CNS, harms liver; forms poisonous <b>phosgene</b> (COCl₂) in air and light – stored in dark, filled air-tight bottles"], ["Carbon tetrachloride CCl₄", "solvent for oils, fats; cleaning agent; source of chlorine", "toxic to liver, suspected carcinogen, greenhouse gas"], ["Iodoform CHI₃", "antiseptic (limited use); yellow solid", "skin and eye irritation, CNS depression"], ["Freons (CFCs), e.g. CF₂Cl₂ (Freon-12), CHF₂Cl (R-22), CFCl₃ (R-11)", "refrigerants, aerosol propellants, foam blowing agents", "ozone depletion; breathing problems on heavy inhalation"], ["DDT", "insecticide against malaria mosquito and typhus lice", "persistent organic pollutant; accumulates in fatty tissue; banned"]], widths=[4.5, 6, 6.5]); N.shade_header()
N.box("remember", "How CFCs destroy ozone", ["UV light splits CFCl₃ → ·CFCl₂ + Cl·", "Cl· + O₃ → O₂ + ClO·;  ClO· + O → O₂ + Cl·  – the chlorine atom is regenerated (a chain), so one Cl atom can destroy up to 100,000 ozone molecules."])
N.para("<b>DDT</b> (dichlorodiphenyltrichloroethane): first prepared in 1873; its insecticidal action was found in 1939 by Paul Müller, who received the 1948 Nobel Prize in Medicine and Physiology. Insects developed resistance, it is toxic to fish and is stored in fatty tissues, so its use was banned (in the United States in 1973).")
N.h1("Exercise – Answers")
N.table([["Q", "Answer"], ["1", "i-a (aryl halides least reactive; the book's structures I–II are read from the printed figure);  ii-c (HI + propene: Markovnikov, 2-iodopropane);  iii-a (only the secondary chiral halide I racemises);  iv-b (Swarts);  v-d (2-bromobutane);  vi-a ((CH₃)₃C–CH₂Cl, neopentyl chloride – Wurtz gives 2,2,5,5-tetramethylhexane, reduction gives neopentane C₅H₁₂);  vii-d (n-propyl chloride + KCN gives C₃H₇CN, butanenitrile);  viii-c (2-iodo-2-methylbutane, tertiary);  ix – B is the hydrocarbon from ArMgCl + H₂O;  x-b (chloroform)"],
         ["2 ii", "a. (CH₃)₂CHCH₂I, 1-iodo-2-methylpropane (Finkelstein);  b. CH₃CH₂F, fluoroethane (Swarts)"], ["2 iv", "a. benzylic C₆H₅CH₂Cl reacts faster than the aryl chloride;  b. CH₃CH₂CH₂I faster than the chloride (better leaving group)"],
         ["2 vi", "a. sodium ethoxide;  b. AgNO₂;  c. AgCN;  d. Na in dry ether (Fittig)"], ["2 vii", "2-bromopropane < 1-bromopropane < 1-bromo-2-methylpropane < 1-bromobutane (b < a < d < c)"], ["2 viii", "a–ii, b–iii, c–i; benzyl halide – iv; aryl halide – v"],
         ["3", "i. resonance and sp² carbon (7.1);  ii. cannot H-bond with water;  iii. R–MgX is decomposed by water (gives R–H);  iv. mixture of isomeric mono- and polyhalides"], ["4", "see the SN1 / SN2 comparison table in 6.2"], ["5", "see section 5 (chiral C*, enantiomers d and l, racemic mixture)"],
         ["6", "i. propene + HBr/peroxide, then aq. KOH;  ii. PCl₅ or SOCl₂, then KCN;  iii. ethanol + PBr₃, then KCN;  iv. HBr/peroxide, then NaI in acetone;  v. alc. KOH → propene; HBr/peroxide; aq. KOH;  vi. alc. KOH → isobutene; HBr/peroxide;  vii. NaOH 433 K, then H₃O⁺;  viii. HBr/peroxide, then AgNO₂"],
         ["7", "i. A = 2-methylpropene (isobutene), B = tert-butyl chloride, C = tert-butyl alcohol;  ii-a. A = but-2-ene, B = 2,3-dibromobutane, C = but-2-yne;  ii-b. A = 2-bromopropane, B = isopropylamine;  iii. vinyl halide; C–X is shorter (resonance, sp²); no SN1 – the vinyl cation is unstable"]], widths=[2, 15]); N.shade_header()
N.h1("Quick Revision")
N.table([["Topic", "Key fact"], ["Lucas / SOCl₂", "ROH → RCl; SOCl₂ best (gaseous by-products)"], ["Finkelstein / Swarts", "RCl → RI (NaI, acetone) / RCl → RF (AgF, SbF₃)"], ["SN2", "1 step, inversion, 1° fastest"], ["SN1", "2 steps, carbocation, racemisation, 3° fastest"], ["Saytzeff", "more substituted alkene is major"], ["Ambident", "KCN → RCN; AgCN → RNC; KNO₂ → RONO; AgNO₂ → RNO₂"], ["Haloarenes", "inert to SN unless o/p NO₂; o/p-directing, deactivating"]], widths=[4.5, 12.5]); N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Best method for preparing alkyl fluorides", ["Finkelstein", "Swarts", "Sandmeyer", "Wurtz"], "b"), ("Which undergoes SN1 fastest?", ["CH₃Br", "CH₃CH₂Br", "(CH₃)₂CHBr", "(CH₃)₃CBr"], "d"), ("SN2 reaction at a chiral carbon gives", ["retention", "inversion", "racemic mixture", "no change"], "b"), ("AgCN with R–X gives mainly", ["R–CN", "R–NC", "R–OH", "R–NO₂"], "b"),
        ("A racemic mixture is", ["d only", "l only", "1 : 1 of d and l, inactive", "meso"], "c"), ("Major product of 2-bromobutane with alc. KOH", ["but-1-ene", "but-2-ene", "butan-2-ol", "butane"], "b"), ("Chlorobenzene is unreactive to SN because of", ["resonance and sp² C", "high b.p.", "chirality", "no lone pair"], "a"), ("Fittig reaction of chlorobenzene gives", ["toluene", "biphenyl", "phenol", "benzene"], "b"),
        ("Grignard reagent must be prepared in", ["water", "dry ether", "alcohol", "acetone"], "b"), ("Chloroform stored in dark bottles to avoid", ["phosgene formation", "hydrolysis", "freezing", "polymerisation"], "a")])
N.answer_key()
N.coverage(["Lucas", "Finkelstein", "Swarts", "Sandmeyer", "racemic", "Fischer", "Walden", "Saytzeff", "Grignard", "Wurtz", "Fittig", "ambident", "Problem 10.1", "Problem 10.2", "Problem 10.4", "Problem 10.5", "DDT", "Freons", "phosgene", "Nicol"])
out = os.path.join(ROOT, "NOTES", "C12_Ch10_Halogen_Derivatives", "C12_Ch10_Halogen_Derivatives_Notes.docx")
print(N.save(out, "Halogen Derivatives – Notes"))
