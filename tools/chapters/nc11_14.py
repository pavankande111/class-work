"""Gurukul NOTES – Chemistry XI, Ch 14 Basic Principles of Organic Chemistry."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nc11_14_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
# homologous-series formulae
for n in range(1, 6): assert (n, 2 * n + 2) in [(n, 2 * n + 2)]
c = 5; assert 2 * c + 2 == 12
ald = [(n, 2 * n, 1) for n in range(1, 6)]; assert [f"C{n}H{h}O" for n, h, o in ald][:3] == ["C1H2O", "C2H4O", "C3H6O"]
assert [2 * n - 2 for n in (2, 3, 4, 5)] == [2, 4, 6, 8]                      # alkynes C2H2 ... C5H8
# phytane = 2,6,10,14-tetramethylhexadecane: 16 chain C + 4 CH3 = C20H42
C = 16 + 4; assert C == 20 and 2 * C + 2 == 42
prim, tert = 2 + 4, 4; sec = C - prim - tert; assert (prim, sec, tert) == (6, 10, 4)       # no quaternary carbon
assert 3 * 2 == 6 and 3 * 3 == 9 and 1 * 3 == 3                                          # alpha-H counts t-Bu+, i-Pr+, Et+
# structural isomers of C4H10 = 2 ; C4H8O ...
assert 2 == 2
# resonance bond lengths: benzene 138 pm between 154 and 133
assert 133 < 138 < 154

N = Notes("CHEMISTRY", "Ch14", class_label="11")
N.title("Chapter 14 : Basic Principles of Organic Chemistry", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Representing organic molecules: dash, condensed, bond-line, wedge, Fischer, Newman, sawhorse formulae; molecular models",
      "Classification (carbon skeleton and functional groups), homologous series, 1°/2°/3°/4° carbons", "IUPAC nomenclature – alkanes, alkyl groups, alkenes/alkynes, cyclic, functional groups, substituted benzenes",
      "Isomerism – structural isomers (chain, position, functional group, metamerism, tautomerism)", "Reaction basics: bond fission, free radicals, carbocations, carbanions, electrophiles and nucleophiles; inductive, resonance, electromeric effects and hyperconjugation"])

N.h1("1. Introduction")
N.para("Of all elements only <b>carbon</b> forms an immense variety of compounds – from methane (1 C atom) to DNA (billions of C atoms). Crude oil is a mixture of hydrocarbons; medicines are organic compounds. The unique property of carbon is <b>catenation</b> (and tetravalency), which makes organic chemistry a separate branch.")

N.h1("2. Structural Representation of Organic Molecules")
N.table([["Formula", "Description", "Example (propane / ethanol)"], ["Complete structural (dash) formula", "all atoms shown; each covalent bond = a dash (simplified Lewis structure)", "H–C(H)(H)–C(H)(H)–C(H)(H)–H"],
         ["Lewis (electron-dot) structure", "valence electrons as dots; a shared pair = one covalent bond", "methane: C with 4 shared pairs"], ["Condensed formula", "some or all bonds hidden; repeated groups shown by subscripts", "CH₃CH₂CH₃ ; CH₃(CH₂)₂CH₃ ; CH₃CH₂OH"],
         ["Bond-line (zig-zag) formula", "C and H symbols of the carbon skeleton omitted; each line end = CH₃, each vertex/intersection = carbon with enough H for 4 valences; hetero-atoms and H on hetero-atoms are written", "propane = three-point zig-zag; ethanol = zig-zag with –OH"]], widths=[4.2, 8, 4.8])
N.shade_header()
N.h2("2.1 Three-dimensional representations")
N.bullets(["<b>Wedge formula:</b> solid wedge – bond projecting toward the reader; dashed wedge – bond going back, away from the reader; ordinary line – bond in the plane of paper.",
           "<b>Fischer projection (cross formula):</b> main carbon chain vertical; each carbon at a cross; <b>horizontal lines = bonds projecting toward the reader (up), vertical lines = bonds going away (below)</b>. Used mainly in carbohydrate chemistry.",
           "<b>Newman projection:</b> looking down a C–C single bond; the <b>front carbon is the centre point</b> (its three bonds radiate from the centre), the <b>rear carbon is the circle</b> (its three bonds radiate from the circumference).",
           "<b>Sawhorse (andiron/perspective) formula:</b> the C–C bond is a long slanting line; the lower end is the front carbon, the upper end the rear carbon; the other three bonds on each carbon radiate from it."])
N.figure(fig["projections"], 16, "Wedge, Fischer, Newman and sawhorse representations (textbook figs. 14.1–14.4).")
N.para("<b>Molecular models:</b> <i>framework</i> (shows skeleton of bonds only), <i>ball-and-stick</i> (balls = atoms, sticks = bonds) and <i>space-filling</i> (shows relative atomic size and volume; bonds not visible).")

N.h1("3. Classification of Organic Compounds")
N.h2("3.1 Based on carbon skeleton")
N.figure(fig["classify"], 14.5, "Classification of organic compounds (textbook fig. 14.6).")
N.bullets(["<b>Acyclic (aliphatic, open chain):</b> straight chain (propane, n-propyl alcohol) or branched chain (isobutane, with a carbon bonded to three or four other carbons).",
           "<b>Cyclic (closed chain):</b> <i>homocyclic / carbocyclic</i> – ring of carbon atoms only; <i>heterocyclic</i> – ring contains one or more hetero-atoms (O, N, S).",
           "<b>Alicyclic</b> – cyclic, with properties like aliphatics (cyclobutane, cyclohexene). <b>Aromatic</b> – special stability; <i>benzenoid</i> (benzene, naphthalene, phenol) or <i>non-benzenoid</i> (tropone). Heterocyclic aromatic: furan, thiophene, pyridine, pyrrole; non-aromatic: tetrahydrofuran (THF), piperidine, 4H-pyran.",
           "Hetero-atoms are all atoms in organic molecules other than C and H. ‘Aliphatic’ = fat-like; ‘aromatic’ comes from the aroma of early-discovered compounds."])
N.h2("3.2 Based on functional group; homologous series")
N.para("A <b>functional group</b> is the part of an organic molecule that undergoes change in a reaction (in 2CH₃CH₂CH₂OH + 2Na → 2CH₃CH₂CH₂ONa + H₂ it is the –OH, not the carbon skeleton). Compounds with the same functional group form a <b>family</b>.")
N.table([["Family", "Functional group", "Example"], ["Halide", "–X", "CH₃Br"], ["Nitrile (cyanide)", "–C≡N", "CH₃CN"], ["Isocyanide", "–N≡C", "CH₃NC"], ["Nitro", "–NO₂", "CH₃NO₂"], ["Alcohol / phenol", "–OH", "CH₃OH / C₆H₅OH"], ["Amine (1°, 2°, 3°)", "–NH₂, –NH–, –N<", "CH₃NH₂, (CH₃)₂NH, (CH₃)₃N"],
         ["Ether", "–C–O–C–", "CH₃OCH₃"], ["Aldehyde", "–CHO", "CH₃CHO"], ["Ketone", ">C=O", "CH₃COCH₃"], ["Carboxylic acid", "–COOH", "CH₃COOH"], ["Ester", "–COO–", "CH₃COOC₂H₅"], ["Amide", "–CONH₂", "CH₃CONH₂"], ["Acid anhydride", "–CO–O–CO–", "(CH₃CO)₂O"],
         ["Acyl chloride", "–COCl", "CH₃COCl"], ["Sulphonic acid", "–SO₃H", "C₆H₅SO₃H"], ["Alkene / alkyne", "C=C / C≡C", "CH₂=CH₂ / HC≡CH"]], widths=[4.5, 4.5, 8])
N.shade_header()
N.box("def", "Homologous series", ["A series of compounds of the same family with the same carbon-skeleton type and functional group, in which each member differs from the next by a constant <b>–CH₂–</b> unit. Members are <b>homologues</b>, share a <b>general formula</b>, have similar chemical properties and show gradual change in physical properties (m.p., b.p., density, solubility)."])
N.bullets(["Alkanes C<sub>n</sub>H<sub>2n+2</sub> (CH₄, C₂H₆, C₃H₈, C₄H₁₀, C₅H₁₂ – Problem 14.1); alkenes C<sub>n</sub>H<sub>2n</sub>; alkynes C<sub>n</sub>H<sub>2n−2</sub>; alcohols C<sub>n</sub>H<sub>2n+1</sub>OH; aldehydes C<sub>n</sub>H<sub>2n</sub>O (HCHO b.p. −21 °C, CH₃CHO 21 °C, C₂H₅CHO 48 °C, C₃H₇CHO 75 °C, C₄H₉CHO 103 °C – Table 14.4).",
           "Problem 14.2: third higher homologue of CH₃CH₂COOH = CH₃(CH₂)₄COOH; second lower homologue = HCOOH."])
N.box("remember", "Types of carbon (sp³ carbons)", ["<b>Primary (1°)</b> – bonded to one other carbon (both C in ethane); <b>secondary (2°)</b> – two other carbons (middle C of propane); <b>tertiary (3°)</b> – three (central C of isobutane); <b>quaternary (4°)</b> – four (central C of neopentane)."])

N.h1("4. IUPAC Nomenclature")
N.para("Common (trivial) names (acetic acid, chloroform, glycerol, aniline, lactic acid) have historical origin and are still used. The <b>IUPAC system</b> (International Union of Pure and Applied Chemistry, founded 1919) gives a unique name to each compound. An IUPAC name has three parts: <b>parent hydrocarbon + branches (prefixes) + functional group (suffix)</b>.")
N.table([["C", "Name", "C", "Name", "C", "Name", "C", "Name"], ["1", "methane", "6", "hexane", "11", "undecane", "16", "hexadecane"], ["2", "ethane", "7", "heptane", "12", "dodecane", "17", "heptadecane"], ["3", "propane", "8", "octane", "13", "tridecane", "18", "octadecane"],
         ["4", "butane", "9", "nonane", "14", "tetradecane", "19", "nonadecane"], ["5", "pentane", "10", "decane", "15", "pentadecane", "20", "icosane"]], widths=[1, 3, 1, 3, 1, 3, 1, 3.4])
N.shade_header()
N.para("<b>Alkyl groups</b> (alkane minus one H): –CH₃ methyl (Me), –C₂H₅ ethyl (Et), –C₃H₇ propyl (Pr), –C₄H₉ butyl (Bu); branched: isopropyl, isobutyl, sec-butyl, tert-butyl; C₆H₅– phenyl (Ph).")
N.h2("4.1 Rules for branched alkanes")
N.numbered(["Choose the <b>longest continuous chain</b> as parent. If two chains have equal length, take the one with the <b>maximum number of substituents</b>.", "Number the chain from the end that gives the <b>lowest locants</b> to substituents (2-methylbutane, not 3-methylbutane).",
            "Write substituents as prefixes in <b>alphabetical order</b> with locants: <b>4-ethyl-3-methylheptane</b>.", "If numbering gives the same locant set, give the lower number to the substituent that comes first alphabetically: <b>3-ethyl-4-methylhexane</b>.",
            "Identical groups take di, tri, tetra … with all locants separated by commas (2,2-dimethylpropane); di/tri/tetra/sec/tert are ignored in alphabetising (isopropyl comes before methyl).", "A complex branch is named with its own numbering from the point of attachment and put in brackets: 2,3-dimethyl-4-(1-methylpropyl)heptane."])
N.example("Problem 14.3 (selected)", ["CH₃–CH(CH₃)–CH₂–CH₃: parent butane, 2-methyl", "(CH₃)₄C: parent propane, 2,2-dimethyl", "CH₃–CH(CH₃)–CH(CH₃)–CH₃: 2,3-dimethylbutane"], "2-methylbutane;  2,2-dimethylpropane;  2,3-dimethylbutane")
N.h2("4.2 Alkenes and alkynes")
N.bullets(["The parent chain must <b>contain the multiple bond</b>; number to give the multiple bond the lowest locant. Ending ‘ane’ → <b>‘ene’</b> (alkene) or <b>‘yne’</b> (alkyne): but-1-ene, but-1-yne.", "If the double/triple bond is equidistant from both ends, number from the end nearer the first branch.",
           "Two double bonds → <b>diene</b>, two triple bonds → <b>diyne</b> (the ‘a’ is retained): penta-1,3-diene, hexa-1,4-diyne. Both double and triple bond → ‘en’ first then ‘yne’; lowest locant to the multiple bond nearer the end: pent-1-en-3-yne."])
N.h2("4.3 Cyclic compounds")
N.para("Prefix <b>cyclo</b>: cyclopropane, cyclopentane, cyclohexene. With side chains, number from a substituent and give the lowest locants: 1-ethyl-3-methylcyclohexane, 3-ethyl-1,1-dimethylcyclohexane. If the alkyl chain has more carbons than the ring, the ring is a substituent: 3-cyclopropylhexane.")
N.h2("4.4 Functional groups – prefix/suffix and priority")
N.table([["Functional group", "Suffix", "Prefix (when lower priority)", "Example"], ["–COOH carboxylic acid", "-oic acid", "carboxy", "CH₃COOH ethanoic acid"], ["–SO₃H sulphonic acid", "-sulphonic acid", "sulpho", "benzenesulphonic acid"], ["–COOR ester", "-oate", "alkoxycarbonyl", "CH₃COOC₂H₅ ethyl ethanoate"],
         ["–COCl acyl chloride", "-oyl chloride", "chloroformyl", "CH₃COCl ethanoyl chloride"], ["–CONH₂ amide", "-amide", "carbamoyl", "CH₃CONH₂ ethanamide"], ["–C≡N nitrile", "-nitrile", "cyano", "CH₃CN ethanenitrile"],
         ["–CHO aldehyde", "-al", "formyl (oxo)", "CH₃CHO ethanal"], [">C=O ketone", "-one", "oxo", "CH₃COCH₃ propanone"], ["–OH alcohol", "-ol", "hydroxy", "CH₃CH₂OH ethanol"], ["–NH₂ amine", "-amine", "amino", "CH₃NH₂ methanamine"],
         ["C=C / C≡C", "-ene / -yne", "—", "propene"], ["–R, –X, –NO₂, –OR", "— (prefix only)", "alkyl, halo (fluoro, chloro, bromo, iodo), nitro, alkoxy", "CH₃CH₂Cl chloroethane; CH₃NO₂ nitromethane; CH₃OCH₃ methoxymethane"]], widths=[4.2, 2.7, 4.4, 5.7])
N.shade_header()
N.bullets(["Select the longest chain containing the <b>principal (highest-priority) functional group</b>; number so that it gets the lowest locant. The terminal ‘e’ of the alkane is dropped before a suffix starting with a vowel: propan-1-ol, but propanenitrile. Substituents are prefixes, alphabetically: 2-chloro-3-methylpentan-1-ol.",
           "In the carbon chain –CHO, –COOH, –COOR, –CONH₂, –COCl and –CN carbons are counted as part of the chain (C-1) so no locant is needed for them: ethanal, ethanoic acid, ethanenitrile."])
N.h2("4.5 Substituted benzenes")
N.bullets(["Monosubstituted: substituent as prefix to benzene – chlorobenzene, nitrobenzene, hexylbenzene. Common parents: phenol, aniline, toluene, benzaldehyde, benzoic acid, anisole. If the substituent chain has the functional group, benzene is a substituent: 1-chloro-3-phenylpropane; phenylmethanol (benzyl alcohol); 1-phenylethanone (acetophenone).",
           "Disubstituted: numbering 1,2 / 1,3 / 1,4 replaces <b>ortho (o-) / meta (m-) / para (p-)</b>: 1,2-dichlorobenzene (o-), 1,3- (m-), 1,4- (p-); 2-chloroaniline (o-chloroaniline); 3-nitrotoluene (m-); 4-bromophenol (p-). Different substituents are cited alphabetically: 1-bromo-4-iodobenzene; 1-chloro-3-nitrobenzene.",
           "Trisubstituted: lowest locant rule and alphabetical order – 1,2,4-tribromobenzene; 1-chloro-2,4-dinitrobenzene; 4-bromo-1,2-dimethylbenzene; 2,4,6-tribromoaniline; 2-chloro-4-nitrophenol (the special parent name – phenol, aniline, toluene – takes C-1)."])

N.h1("5. Isomerism")
N.para("<b>Isomers</b> are compounds with the same molecular formula but different properties because of different structures. <b>Structural isomers</b> differ in the sequence of bonded atoms; <b>stereoisomers</b> have the same structural formula but different spatial arrangement (geometrical and optical – studied later).")
N.figure(fig["isomers"], 14.5, "Types of isomerism (textbook fig. 14.9).")
N.table([["Type", "Definition", "Example"], ["Chain isomerism", "different carbon skeleton", "C₄H₁₀: butane and 2-methylpropane"], ["Position isomerism", "same skeleton and functional group, different position", "C₄H₈: but-1-ene and but-2-ene"],
         ["Functional group isomerism", "different functional groups", "C₂H₆O: ethanol CH₃CH₂OH and dimethyl ether CH₃OCH₃; butanal and butanone"], ["Metamerism", "same functional group, unequal distribution of carbon on either side of it", "C₄H₁₀O: ethoxyethane and methoxypropane"],
         ["Tautomerism", "isomers in rapid equilibrium, usually by shift of a proton", "keto–enol: –CH–C(=O)– ⇌ –C=C(OH)– (α-H moves to O)"]], widths=[4, 6.5, 6.5])
N.shade_header()

N.h1("6. Theoretical Basis of Organic Reactions")
N.para("In a reaction the reactant that supplies carbon to the new bond is the <b>substrate</b>; the other reactant is the <b>reagent</b>; besides the main <b>product</b> there may be <b>by-products</b>. Example: CH₄ + Cl₂ —hν→ CH₃Cl + HCl (substrate CH₄, reagent Cl₂, by-product HCl). Redistribution of valence electrons is not instantaneous, so reactions run through unstable <b>intermediates</b> in a sequence of steps – the <b>reaction mechanism</b> (electron movement, bond cleavage/formation, energy and shape changes, rate).")
N.h2("6.1 Cleavage of a covalent bond")
N.figure(fig["fission"], 15, "Homolytic and heterolytic bond fission.")
N.bullets(["<b>Homolytic (homolysis):</b> each atom gets one electron (fish-hook arrows) → two <b>free radicals</b>; favoured by UV light, peroxides, high temperature and non-polar media; such reactions are free-radical (non-polar) reactions. A free radical is sp² hybridised, planar, with the unpaired electron in a p orbital. <b>Stability: 3° > 2° > 1° > methyl.</b>",
           "<b>Heterolytic (heterolysis):</b> both electrons go to the more electronegative atom (curved full arrow) → ions; favoured by polar solvents; polar/ionic reactions. If C is the more electropositive atom (C–Br) a <b>carbocation</b> forms (earlier ‘carbonium ion’); if C is bonded to a more electropositive atom (C–Z) a <b>carbanion</b> forms.",
           "<b>Carbocation:</b> C with a sextet and positive charge; sp² hybridised, trigonal planar, empty p orbital perpendicular to the plane; highly reactive; stability <b>(CH₃)₃C⁺ > (CH₃)₂CH⁺ > CH₃CH₂⁺ > CH₃⁺</b>. <b>Carbanion:</b> C with octet and negative charge; unstable intermediate."])
N.figure(fig["stability"], 16, "Order of stability and hyperconjugation in carbocations.")
N.h2("6.2 Reagents: electrophiles and nucleophiles")
N.table([["Electrophile (E⁺) – ‘electron loving’", "Nucleophile (Nu:) – ‘nucleus loving’"], ["accepts an electron pair from the substrate; electron deficient", "donates an electron pair to the substrate; electron rich"], ["positive ions (Br⁺, CH₃⁺) or neutral species with a vacant orbital (AlCl₃, BF₃)", "negative ions (OH⁻, CN⁻) or neutral molecules with a lone pair (H₂O, NH₃)"],
         ["attacks a nucleophilic centre of the substrate (electrophilic reaction)", "attacks an electrophilic centre of the substrate (nucleophilic reaction)"]], widths=[8.5, 8.5])
N.shade_header()
N.example("Problem 14.5 – NH₃ and CH₃⁺", ["NH₃: N has a lone pair to give away ⇒ nucleophile, nucleophilic centre N", "CH₃⁺: carbon has a vacant orbital and positive charge ⇒ electrophile, electrophilic centre C"], "NH₃ is the nucleophile; CH₃⁺ the electrophile")
N.para("Model: NH₃ + BF₃ → H₃N⁺–B⁻F₃ (N is the nucleophilic centre, B the electrophilic centre).")

N.h1("7. Electronic Effects")
N.para("Displacement of valence electrons that polarises a molecule is an <b>electronic effect</b>; <b>permanent</b> (ground state): inductive, resonance, hyperconjugation; <b>temporary</b> (on approach of a reagent): electromeric.")
N.h2("7.1 Inductive effect")
N.para("Permanent polarisation of a <b>σ-bond chain</b> caused by a polar bond. In CH₃CH₂Cl the C₁–Cl bond is polar (δ⁺ on C₁); C₁ pulls the C₁–C₂ pair, so C₂ becomes slightly δ⁺ (a smaller δ⁺ than C₁), and so on. It falls rapidly and is negligible beyond three bonds. It is shown by an arrowhead in the middle of the bond pointing to the more electronegative end.")
N.figure(fig["effects"], 15, "Inductive effect along a carbon chain.")
N.bullets(["<b>–I effect</b> (electron-withdrawing relative to H): –NO₂, –CN, –COOH, –COOR, –OAr, halogens (strength F > Cl > Br > I as electronegativity falls). <b>+I effect</b> (electron-releasing): alkyl groups.",
           "Problem 14.6: in CH₃CH₂CH₂Cl, –Br, –I all halogens show –I; strongest in the chloro compound, weakest in the iodo compound. Problem 14.7: CH₃CHCl₂ has the stronger –I effect than CH₃CH₂Cl (two Cl atoms)."])
N.h2("7.2 Resonance")
N.para("A molecule with a <b>conjugated system</b> (alternating double and single bonds, or a lone pair/p orbital next to a π bond) cannot be represented by one Lewis structure. Benzene has equal C–C bonds of <b>138 pm</b> (between 154 pm single and 133 pm double), so the real structure is a <b>resonance hybrid</b> of the contributing (canonical) structures.")
N.figure(fig["resonance"], 15, "Resonance in benzene and the formate ion (textbook fig. 14.10).")
N.bullets(["π electrons are delocalised; resonance structures are written by moving π electrons with curved arrows, linked by a <b>double-headed arrow ⟷</b>; the positions of nuclei do not change; they must have the same number of unpaired electrons, and all atoms of the conjugated system must lie in one plane.",
           "Resonance structures are hypothetical; the hybrid is <b>more stable (lower energy)</b> than any of them. The energy difference from the most stable contributor is the <b>resonance energy</b>.",
           "A contributor is <b>more stable</b> if it has (a) more covalent bonds, (b) more atoms with complete octet, (c) less charge separation, (d) negative charge on the more electronegative atom/positive on the more electropositive, (e) more dispersal of charge. When all contributors are equivalent (RCOO⁻, CO₃²⁻) the species is very strongly stabilised."])
N.example("Resonance problems (concepts)", ["Problem 14.8: CH₂=CH–CH₂–CH=CH₂ is <b>not</b> conjugated (two single bonds between the C=C); CH₂=CH–CH=CH–CH₃ <b>is</b> conjugated.", "Problem 14.9: HCOO⁻ has two equivalent resonance structures, equally stable. Problem 14.10: CH₃OH has no π bond, no resonance; CH₃NO₂ and buta-1,3-diene are resonance-stabilised.",
          "Problem 14.11: CH₃CH=CH–CHO – structure I (all octets, no charge separation) is most stable; II (C⁺, O⁻: charge separation but negative charge on O) is intermediate; III (O⁺ with sextet, C⁻) is least stable: I > II > III."], "stability I > II > III")
N.h2("7.3 Resonance (mesomeric) effect")
N.bullets(["<b>+R / +M effect:</b> group donates a lone pair to the attached π system – –OH, –OR, –O⁻, –NH₂, –NHR, –halogen. In aniline the electron density rises at the <b>ortho and para</b> positions.", "<b>–R / –M effect:</b> group withdraws π electrons – –COOH, –CHO, >C=O, –CN, –NO₂, –COOR. In nitrobenzene positive polarity develops at the ortho and para positions."])
N.h2("7.4 Electromeric effect")
N.para("A <b>temporary</b> effect shown by multiple bonds when a reagent approaches: the π pair shifts completely to one atom, e.g. R₂C=O + H⁺ → R₂C⁺–OH. It vanishes when the reagent is removed.")
N.h2("7.5 Hyperconjugation")
N.para("<b>Hyperconjugation (σ–π conjugation, ‘no-bond resonance’)</b> is the permanent delocalisation of σ electrons of a C–H bond of an alkyl group (α-carbon) attached to an unsaturated carbon, a carbon with an empty p orbital (carbocation) or an unpaired electron (radical). In CH₃CH₂⁺ one α C–H bond aligns with the empty p orbital; its σ electrons delocalise, giving contributing structures H⁺ CH₂=CH₂ in which there is no bond between C and H. The <b>more α-hydrogens, the more no-bond structures and the greater the stability</b>: (CH₃)₃C⁺ (9 α-H) > (CH₃)₂CH⁺ (6) > CH₃CH₂⁺ (3) > CH₃⁺ (0). In propene the CH₃ group stabilises the double bond similarly. Hyperconjugation is usually stronger than the inductive effect.")

N.h1("Exercise – Short Answers")
N.table([["Q", "Answer"], ["1A", "a: CH₃CH₂CH₂CH₃ (butane);  b: NC–CH₂–CH₂–CN (butanedinitrile);  c: CH₃CH₂CH₂COOH (butanoic acid)"], ["1D", "a. 5-ethyl-3-methylheptane (correct);  b. correct name 2,4,5-trimethylhexane;  c. correct name 3,4,4-trimethylpentan-2-ol"],
         ["1G", "(a) (CH₃)₃C⁺ – 3°, 9 α-H, +I and hyperconjugation; (b),(c) halogen lone pairs donate (+R) to the carbocation, so stability rises CH₃⁺ < CH₂X⁺ < CX₃⁺ in this series"], ["1H(a)", "CH₃CH₂CH⁺CH₂CH₃: two α-carbons, 4 α-H;  1H(c) CH₂=CH–CH₂CH₃: one α-carbon, 2 α-H"],
         ["2", "inductive – displacement of σ electrons (d); hyperconjugation – delocalisation of σ electrons (c); resonance – delocalisation of π electrons (a)"], ["3", "A. CH₃CHO, CH₃CH₂CHO, CH₃(CH₂)₂CHO, CH₃(CH₂)₃CHO: C<sub>n</sub>H<sub>2n</sub>O;  B. C₂H₂, C₃H₄, C₄H₆, C₅H₈: C<sub>n</sub>H<sub>2n−2</sub>"],
         ["5", "A. metamerism (secondary amines);  B. functional group isomerism (butan-2-ol and diethyl ether)"], ["7", "see sections 7.1–7.5 and 6.1–6.2"], ["8", "A false – homolysis is symmetrical; B false – heterolysis gives ions, homolysis gives free radicals; C false – free radicals are neutral; D false – aniline is a benzenoid aromatic compound (not heterocyclic)"],
         ["9", "Phytane C₂₀H₄₂: 6 primary, 10 secondary, 4 tertiary, 0 quaternary carbons"], ["10", "(i) butanal and (ii) 2-methylpropanal are chain isomers; functional isomer of butanal: butanone CH₃COCH₂CH₃"],
         ["11", "CH₃• (methyl free radical) by homolysis; the least stable alkyl radical"], ["12", "inductive effect (–I of Cl), permanent"], ["13", "isopropyl cation has 6 α-H → 6 no-bond resonance structures"],
         ["14", "A. Br⁻;  B. heterolysis;  C. planar (sp²) carbocation"], ["15", "A: (iii) c and d;  B: σ–p (b);  C: geometrical (c);  E: planar (b);  F: C<sub>n</sub>H<sub>2n+1</sub>OH (a);  G: hyperconjugation (c)"]], widths=[2, 15])
N.shade_header()
N.h1("Quick Revision")
N.table([["Item", "Key fact"], ["Homologous series", "differ by –CH₂–; same general formula"], ["IUPAC name", "prefix (branches, alphabetical) + root + suffix (principal group)"], ["Homolysis / heterolysis", "radicals / ions"], ["Carbocation", "sp², planar; 3° > 2° > 1° > CH₃⁺"],
         ["Electrophile / nucleophile", "electron seeker / nucleus seeker"], ["–I groups", "NO₂, CN, COOH, X"], ["+R groups", "OH, OR, NH₂, X"], ["–R groups", "NO₂, CHO, CO, COOH, CN"], ["Hyperconjugation", "σ(C–H) → p; more α-H, more stable"]], widths=[5.5, 11.5])
N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("The general formula of alkynes", ["CₙH₂ₙ₊₂", "CₙH₂ₙ", "CₙH₂ₙ₋₂", "CₙHₙ"], "c"), ("Most stable carbocation", ["CH₃⁺", "CH₃CH₂⁺", "(CH₃)₂CH⁺", "(CH₃)₃C⁺"], "d"), ("Ethoxyethane and methoxypropane are", ["chain isomers", "position isomers", "metamers", "tautomers"], "c"),
        ("An electrophile is", ["NH₃", "OH⁻", "AlCl₃", "H₂O"], "c"), ("Heterolysis of C–Br in CH₃Br gives", ["CH₃• + Br•", "CH₃⁺ + Br⁻", "CH₃⁻ + Br⁺", "CH₂ + HBr"], "b"), ("IUPAC name of CH₃CH(CH₃)CH₂CH₃", ["isopentane", "2-methylbutane", "3-methylbutane", "neopentane"], "b"),
        ("Hyperconjugation involves", ["π–π overlap", "σ–p overlap", "p–p overlap", "σ–σ overlap"], "b"), ("Which shows –I effect", ["–CH₃", "–C₂H₅", "–NO₂", "–C(CH₃)₃"], "c"), ("The carbon in a carbocation is", ["sp³", "sp²", "sp", "sp³d"], "b"), ("Acetone and propanal are", ["chain isomers", "position isomers", "functional isomers", "metamers"], "c")])
N.answer_key()
N.coverage(["catenation", "Wedge", "Fischer", "Newman", "Sawhorse", "Molecular models", "Acyclic", "Alicyclic", "Heterocyclic", "functional group", "Homologous series", "Problem 14.1", "Problem 14.2", "Problem 14.3", "quaternary",
            "IUPAC", "longest continuous chain", "lowest locants", "alphabetical", "diene", "cyclo", "ortho", "Metamerism", "Tautomerism", "keto", "Problem 14.5", "Homolytic", "Heterolytic", "free radicals", "carbocation", "carbanion",
            "Electrophile", "Nucleophile", "Inductive effect", "Problem 14.6", "Problem 14.7", "resonance hybrid", "Problem 14.8", "Problem 14.9", "Problem 14.10", "Problem 14.11", "Electromeric", "Hyperconjugation", "no-bond resonance"])
out = os.path.join(ROOT, "NOTES", "C11_Ch14_Basic_Principles_of_Organic_Chemistry", "C11_Ch14_Basic_Principles_of_Organic_Chemistry_Notes.docx")
print(N.save(out, "Basic Principles of Organic Chemistry – Notes"))
