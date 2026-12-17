"""Gurukul NOTES – Chemistry XI, Ch 15 Hydrocarbons."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nc11_15_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
# numeric checks
assert [2 * n + 2 for n in (1, 2, 3, 4, 5)] == [4, 6, 8, 10, 12]
M = lambda c, h: 12 * c + h
assert (M(1, 4), M(2, 6), M(3, 8), M(4, 10), M(5, 12), M(6, 14)) == (16, 30, 44, 58, 72, 86)
assert M(2, 4) == 28 and M(3, 6) == 42 and M(2, 2) == 26 and M(3, 4) == 40
# combustion of CnH2n+2: O2 = (3n+1)/2 ; butane 13/2
assert (3 * 4 + 1) / 2 == 6.5 and (3 * 1 + 1) / 2 == 2
# percentage products
assert 45 + 55 == 100 and 36 + 64 == 100 and 3 + 97 == 100 and 2 + 98 == 100 and 20 + 80 == 100
# huckel
for n_e, n in ((6, 1), (10, 2)): assert 4 * n + 2 == n_e
assert 4 * 1 + 2 == 6
# sigma / pi in 2-methylpropene C4H8: bonds = 8 C-H + 2 C-C(methyl) + 1 C=C(sigma) = 11 sigma, 1 pi
assert 8 + 2 + 1 == 11
# monochlorination isomers: 2-methylpropane 2 ; 2-methylbutane 4 ; neopentane 1
assert (2, 4, 1) == (2, 4, 1)
# benzene bond length between single and double (pm); the book prints 139 pm
assert 133 < 139 < 154
# gaseous hydrocarbon counts: C1-C4 gases, C5-C17 liquids = 13 members, >=C18 solids
assert 17 - 5 + 1 == 13

N = Notes("CHEMISTRY", "Ch15", class_label="11")
N.title("Chapter 15 : Hydrocarbons", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Alkanes (saturated): isomerism, conformations, preparation, physical trends, halogenation (free radicals), combustion, pyrolysis, reforming",
      "Alkenes: cis–trans isomerism, Saytzeff rule, Markovnikov rule and peroxide effect, ozonolysis, hydroboration, polymerisation, Baeyer's test",
      "Alkynes: acidity of terminal alkynes, preparation, addition, hydration with tautomerism",
      "Aromatic hydrocarbons: structure of benzene, resonance, Huckel rule, electrophilic substitution, directive influence, carcinogenicity"])
N.h1("1. Classification")
N.para("<b>Hydrocarbons</b> contain only carbon and hydrogen. They are <b>open chain (aliphatic)</b> or <b>cyclic</b>; with or without a C=C or C≡C bond they are <b>unsaturated</b> or <b>saturated</b>; cyclic unsaturated ones may be <b>aromatic</b> or non-aromatic.")
N.figure(fig["classify"], 14.5, "Classification of hydrocarbons (textbook fig. 15.1).")

N.h1("2. Alkanes")
N.para("Alkanes are aliphatic saturated hydrocarbons with only C–C and C–H single bonds, general formula <b>C<sub>n</sub>H<sub>2n+2</sub></b>. They are also called <b>paraffins</b> (Latin <i>parum affinis</i>, little affinity) because they have little chemical affinity: non-polar, saturated, with strong σ bonds.")
N.h2("2.1 Isomerism")
N.para("Alkanes with more than three carbons show <b>chain isomerism</b>. The number of isomers rises quickly: C₁–C₃ none, C₄ two, C₅ three, C₆ five (Table 15.1).")
N.table([["C₄H₁₀", "C₅H₁₂"], ["Butane (n-butane) CH₃CH₂CH₂CH₃;  2-methylpropane (isobutane)", "Pentane (n-pentane);  2-methylbutane (isopentane);  2,2-dimethylpropane (neopentane)"]], widths=[8.5, 8.5])
N.shade_header()
N.para("<b>Use your brain power (C₆H₁₄ – five isomers):</b> hexane; 2-methylpentane; 3-methylpentane; 2,2-dimethylbutane; 2,3-dimethylbutane.")
N.h2("2.2 Conformations")
N.para("A σ bond is formed by coaxial overlap, so it is <b>cylindrically symmetrical</b> and the overlap is unchanged when the bond rotates. Rotation about C–C produces innumerable arrangements of atoms in space called <b>conformations</b> (conformers) – a type of stereoisomerism; they interconvert by rotation of the single bond. Two extremes in ethane: <b>staggered</b> (H atoms of the two carbons as far apart as possible, dihedral angle 60°, lowest energy, most stable) and <b>eclipsed</b> (H atoms directly behind each other, 0°, highest energy, least stable). Both are drawn as sawhorse or Newman projections.")
N.figure(fig["conformations"], 16, "Staggered and eclipsed conformations of ethane (textbook fig. 15.3) and the energy changes on rotation.")
N.h2("2.3 Preparation")
N.para("<b>Source:</b> crude petroleum and natural gas (dead plants buried billions of years ago); alkanes are separated by <b>fractional distillation</b> in oil refineries.")
N.table([["Method", "Reaction"], ["1. Hydrogenation of alkenes/alkynes (Pt or Pd, room temp.; or Ni, high temp. and pressure)", "CₙH₂ₙ + H₂ → CₙH₂ₙ₊₂;   CₙH₂ₙ₋₂ + 2H₂ → CₙH₂ₙ₊₂;   H₂C=CH₂ + H₂ → CH₃–CH₃;   HC≡CH + 2H₂ → CH₃CH₃"],
         ["2a. Reduction of alkyl halides (Zn + dil. HCl; nascent hydrogen)", "CH₃–I + 2[H] → CH₄ + HI;   CH₃CH₂Br + 2[H] → CH₃CH₃ + HBr"], ["2b. Wurtz coupling (Na, dry ether) – doubles the carbon number", "2CH₃Br + 2Na → CH₃–CH₃ + 2NaBr"],
         ["2c. Grignard reagent, then water", "R–X + Mg (dry ether) → R–Mg–X;   R–Mg–X + H–OH → R–H + Mg(OH)X;   CH₃MgI + H₂O → CH₄ + MgI(OH)"]], widths=[7, 10])
N.shade_header()
N.box("remember", "Grignard reagent", ["Preparation is exothermic (no heating); Mg gradually disappears; Mg bonds to the carbon that held the halogen; the alkyl group stays intact; <b>dry, inert conditions</b> are essential because moisture destroys the reagent."])
N.h2("2.4 Physical properties")
N.bullets(["C–C and C–H bonds are non-polar (electronegativities nearly equal): alkanes are non-polar, held by weak <b>van der Waals forces</b>; larger surface area → stronger forces. Hence they are insoluble in water but readily soluble in non-polar solvents (chloroform, ether) – ‘like dissolves like’ (Use your brain power).",
           "C₁–C₄ gases; C₅–C₁₇ liquids; C₁₈ onwards solids. Colourless and odourless. B.p. rises with molecular mass.",
           "<b>Branching lowers b.p.:</b> the molecule becomes compact (small surface area), so the forces are weaker – straight chain n-pentane 309.1 K, 2-methylbutane 300.9 K, 2,2-dimethylpropane 282.5 K (Table 15.2). Butane 272.4 K vs 2-methylpropane 261.0 K."])
N.figure(fig["surface"], 15, "Effect of branching on surface area and boiling point (textbook fig. 15.4, Table 15.2).")
N.h2("2.5 Chemical properties")
N.para("Alkanes are relatively unreactive to acids, bases, oxidising and reducing agents. Reactions occur under specific conditions.")
N.h2("(a) Halogenation – substitution")
N.para("A <b>substitution reaction</b> replaces an atom or group by another. Alkanes react with Cl₂/Br₂ in UV light or diffused sunlight, or at 573–773 K, giving a mixture of alkyl halides. Reactivity: <b>F₂ > Cl₂ > Br₂ > I₂</b>. Ease of H replacement: <b>3° > 2° > 1°</b>.")
N.bullets(["CH₄ + Cl₂ → CH₃Cl + HCl; then CH₂Cl₂, CHCl₃ (trichloromethane), CCl₄ (tetrachloromethane). Excess Cl₂ gives CCl₄ as major product; excess methane gives chloromethane.",
           "Propane + Cl₂ (UV): 1-chloropropane 45% + 2-chloropropane 55%. 2-Methylpropane: 1-chloro-2-methylpropane 36% + 2-chloro-2-methylpropane 64%.",
           "Bromination is far more <b>selective</b>: propane gives 1-bromopropane 3% and 2-bromopropane 97%; butane gives 1-bromobutane 2% and 2-bromobutane 98%; 2-methylpropane gives 2-bromo-2-methylpropane over 99%.",
           "Halogenation gives a mixture of all isomeric products (all hydrogens can be replaced); n-butane and isobutane yield two monohalo isomers each."])
N.figure(fig["chain"], 15, "Free-radical chain mechanism of chlorination of methane.")
N.para("<b>Mechanism (free radical):</b> <i>initiation</i> – homolysis of Cl–Cl by UV gives two Cl•; <i>propagation</i> – Cl• abstracts H from CH₄ giving CH₃• and HCl; CH₃• attacks Cl₂ giving CH₃Cl and a new Cl• (chain continues); <i>termination</i> – radicals combine. The 3° radical is the most stable, which explains the order 3° > 2° > 1° of H replacement.")
N.h2("(b) Combustion")
N.para("Alkanes burn completely in excess air to CO₂ and H₂O with large evolution of heat – good fuels. CH₄ + 2O₂ → CO₂ + 2H₂O, ΔcH° = −890 kJ mol⁻¹; C₄H₁₀ + 13/2 O₂ → 4CO₂ + 5H₂O, ΔcH° = −2875.84 kJ mol⁻¹. General: C<sub>n</sub>H<sub>2n+2</sub> + (3n+1)/2 O₂ → nCO₂ + (n+1)H₂O + heat. Incomplete combustion gives poisonous carbon monoxide (air pollution) and carbon.")
N.h2("(c) Pyrolysis (cracking)")
N.para("Heating at higher temperature (773 K) in absence of air decomposes alkanes into lower alkanes, alkenes and hydrogen: C₆H₁₄ → C₆H₁₂ + H₂;  C₆H₁₄ → C₄H₈ + C₂H₆;  C₆H₁₄ → C₃H₆ + C₂H₄ + CH₄.")
N.h2("(d) Reforming (aromatisation)")
N.para("Straight chain alkanes with 6–10 carbons, heated at about 773 K and 10–20 atm over V₂O₅, Cr₂O₃ or Mo₂O₃ supported on alumina, undergo simultaneous <b>dehydrogenation and cyclisation</b>: n-hexane → benzene + 4H₂. Used in refineries to make high-quality gasoline; toluene (methylbenzene) is obtained similarly from heptane (n-heptane).")
N.h2("2.6 Uses")
N.para("First four alkanes – fuel (LPG, CNG); petrol, diesel – automobile fuel; lower liquid alkanes – solvents; more than 35 C (tar) – road surfacing; waxes (high-molecular-mass alkanes) – lubricants, candles, carbon black for printing ink and shoe polish.")

N.h1("3. Alkenes")
N.para("Alkenes contain at least one C=C, with two fewer hydrogens than the alkane: <b>C<sub>n</sub>H<sub>2n</sub></b> (n = 2, 3, …). Called <b>olefins</b> (‘oil-forming’) because ethene with chlorine gives an oily liquid. Dienes (isoprene, 2-methylbuta-1,3-diene) and trienes have two or three double bonds.")
N.h2("3.1 Isomerism")
N.bullets(["<b>Structural:</b> C₄H₈ – I but-1-ene, II but-2-ene, III 2-methylprop-1-ene. I and II are <b>position</b> isomers; I/III and II/III are <b>chain</b> isomers.",
           "<b>Geometrical (cis–trans):</b> restricted rotation about C=C (π bond) gives different spatial arrangements. <b>cis</b> – like groups on the same side; <b>trans</b> – on opposite sides. cis-But-2-ene b.p. 277 K, m.p. 134 K; trans-but-2-ene b.p. 274 K, m.p. 167 K – the isomers differ in physical properties.",
           "Terminal alkenes (C=CH₂) and 1,1-disubstituted alkenes (C=CR₂) cannot show cis–trans isomerism. It requires two <b>different</b> groups on each doubly bonded carbon: RCH=CHR, R¹R²C=CR¹R², R¹CH=CR¹R² etc. do."])
N.h2("3.2 Preparation")
N.para("<b>Industrial:</b> ethene, propene and buta-1,3-diene from cracking of petroleum/natural gas.")
N.para("<b>(i) Dehydrohalogenation</b> (1,2- or β-elimination): alkyl halide boiled with hot concentrated <b>alcoholic KOH</b> – H from the β-carbon and X from the α-carbon leave. CH₃CH₂Br + KOH(alc) → CH₂=CH₂ + KBr + H₂O. Ease: 3° > 2° > 1° halide.")
N.box("def", "Saytzeff rule", ["In dehydrohalogenation (and dehydration) the preferred product is the alkene with the <b>greater number of alkyl groups on the doubly bonded carbons</b> (more substituted, more stable alkene). 2-Chlorobutane + alc. KOH → but-2-ene (80%, major) + but-1-ene (20%).",
      "Ease of formation and stability: R₂C=CR₂ > R₂C=CHR > R₂C=CH₂ ≈ RCH=CHR > RCH=CH₂ > CH₂=CH₂."])
N.para("<b>(ii) Dehydration of alcohols</b> (heating with conc. H₂SO₄; β-elimination of H and OH): ease 3° > 2° > 1°. Butan-1-ol with 75% H₂SO₄ at 413 K → but-1-ene; butan-2-ol with 60% H₂SO₄ at 373 K → but-2-ene (major) + but-1-ene; 2-methylpropan-2-ol with 20% H₂SO₄ at 363 K → 2-methylprop-1-ene. Note the acid strength and temperature fall as alcohol becomes more substituted. <b>Can you tell:</b> 2-methylbutan-2-ol with conc. H₂SO₄ gives mainly 2-methylbut-2-ene (Saytzeff); it has two methyls on one carbon, so it does not show geometrical isomerism.")
N.para("<b>(iii) Dehalogenation of vicinal dihalides</b> with zinc: CH₂Br–CH₂Br + Zn → CH₂=CH₂ + ZnBr₂; CH₃CHBr–CH₂Br + Zn → CH₃CH=CH₂ + ZnBr₂.")
N.para("<b>(iv) Partial reduction of alkynes:</b> H₂ with <b>Lindlar's catalyst</b> (Pd–C partially deactivated with quinoline or sulphur compound) gives the <b>cis</b>-alkene; Na in liquid NH₃ gives the <b>trans</b>-alkene.")
N.h2("3.3 Physical properties")
N.para("Non-polar/weakly polar, insoluble in water, soluble in benzene, ether, chloroform; less dense than water; b.p. rises with carbon number (ethene 171 K, propene 225 K, but-1-ene 267 K, pent-1-ene 303 K, hex-1-ene 337 K). Branched alkenes have lower b.p.; b.p. is nearly the same as the alkane of the same skeleton.")
N.h2("3.4 Chemical properties – electrophilic addition")
N.para("Alkenes are more reactive than alkanes because of the loosely held <b>π electrons</b>; they undergo <b>electrophilic addition</b>.")
N.figure(fig["alkene_map"], 16, "Summary of the reactions of alkenes.")
N.numbered(["<b>Hydrogenation</b> – see alkane preparation (Pt/Pd room temp.; Ni high T, P).",
 "<b>Halogenation:</b> Cl₂ or Br₂ in CCl₄ at room temperature gives vicinal dihalides; propene + Br₂ → 1,2-dibromopropane. Iodine generally fails. The <b>red-brown colour of bromine disappears</b> – test for unsaturation.",
 "<b>Hydrohalogenation:</b> HX adds to give alkyl halides; reactivity HI > HBr > HCl. Symmetrical alkene (ethene) gives one product. Unsymmetrical (propene) gives two: 2-bromopropane (major) and 1-bromopropane (minor).",
 "<b>Addition of sulphuric acid:</b> cold conc. H₂SO₄ gives alkyl hydrogen sulphate (ethene → ethyl hydrogen sulphate; propene → isopropyl hydrogen sulphate, Markovnikov); dilute with water and heat → alcohol (a large-scale method).",
 "<b>Hydration:</b> water with H⁺ (conc. H₂SO₄) – Markovnikov: 2-methylprop-1-ene → 2-methylpropan-2-ol. <b>Can you tell:</b> propan-1-ol and 2-methylpropan-1-ol cannot be made this way because Markovnikov addition gives only 2° or 3° alcohols.",
 "<b>Ozonolysis:</b> alkene + O₃ in CCl₄ → ozonide; Zn dust/H₂O → carbonyl compounds (aldehydes/ketones). Ethene → 2 HCHO; propene → CH₃CHO + HCHO. Zn prevents H₂O₂ from oxidising aldehydes to acids. Used to locate the double bond and identify the alkene. <b>Brain power:</b> HCHO + CH₃COCH₂CH₃ come from 2-methylbut-1-ene, CH₂=C(CH₃)CH₂CH₃.",
 "<b>Hydroboration–oxidation:</b> alkene + diborane (B₂H₆) in THF → trialkylborane; H₂O₂/NaOH → <b>primary alcohol</b> (anti-Markovnikov): 6CH₂=CH₂ + (BH₃)₂ → 2(CH₃CH₂)₃B → 3 CH₃CH₂OH; propene → propan-1-ol.",
 "<b>Polymerisation:</b> many small <b>monomers</b> join to form a large <b>polymer</b>: n CH₂=CH₂ (heat, pressure, O₂) → –(CH₂–CH₂)ₙ– polyethene. Monomers (brain power): Teflon – tetrafluoroethene CF₂=CF₂; polypropene – propene; PVC – vinyl chloride CH₂=CHCl.",
 "<b>Hydroxylation (Baeyer's test):</b> cold dilute alkaline KMnO₄ gives glycols; ethene → ethane-1,2-diol; propene → propane-1,2-diol. <b>Purple colour disappears</b> – test for C=C.",
 "<b>Oxidation</b> with acidic KMnO₄ or K₂Cr₂O₇: propene → ethanoic acid + CO₂ + H₂O; 2-methylbut-2-ene → propanone + ethanoic acid."])
N.h2("Markovnikov's rule and the peroxide effect")
N.box("def", "Markovnikov's rule (1869)", ["When an unsymmetrical reagent adds to an unsymmetrical alkene, the <b>negative part (X) goes to the carbon with fewer hydrogen atoms</b> (the hydrogen goes to the carbon having more hydrogens)."])
N.box("def", "Anti-Markovnikov / peroxide / Kharasch–Mayo effect (1933)", ["In presence of an organic peroxide (e.g. benzoyl peroxide, (C₆H₅CO)₂O₂) HBr adds in the opposite orientation: propene → 1-bromopropane; 2-methylprop-1-ene → 1-bromo-2-methylpropane. The peroxide has no effect on HCl and HI."])
N.figure(fig["markov"], 15.5, "Orientation of HBr addition: Markovnikov and peroxide effect.")
N.para("<b>Why:</b> the first step is attack of H⁺ (electrophile) on the π bond; H⁺ adds so that the more stable carbocation forms. For propene the 2° carbocation CH₃–C⁺H–CH₃ is more stable than the 1° carbocation, so Br⁻ then attacks the middle carbon (explanation using the stability order and hyperconjugation from Chapter 14). With peroxide the reaction is a free-radical chain in which Br• adds first to give the more stable 2° radical.")
N.h2("3.5 Uses")
N.para("Starting materials for alkyl halides, alcohols, aldehydes, ketones, acids; ethene and propene for polythene and polypropylene (bags, toys, bottles); ethene for artificial ripening of fruits such as mangoes.")

N.h1("4. Alkynes")
N.para("Alkynes contain at least one C≡C; general formula <b>C<sub>n</sub>H<sub>2n−2</sub></b> (still fewer hydrogens than alkenes). Ethyne (acetylene) HC≡CH; propyne CH₃C≡CH (methylacetylene); but-1-yne (ethylacetylene); but-2-yne (dimethylacetylene). Isomerism: <b>position isomerism</b> (but-1-yne, a terminal alkyne, and but-2-yne). Terminal alkynes have the ≡C–H hydrogen. (Water-hemlock poison cicutoxin contains C≡C.)")
N.h2("4.1 Preparation")
N.bullets(["<b>Industrial:</b> partial oxidation of methane at 1773 K: 6CH₄ + 2O₂ → 2HC≡CH + 2CO₂ + 10H₂;  <b>from calcium carbide:</b> CaC₂ + 2H₂O → C₂H₂ + Ca(OH)₂.",
           "<b>Dehydrohalogenation of vicinal dihalides:</b> two steps – alcoholic KOH gives alkenyl halide (BrCH=CH₂ type), then <b>sodamide (NaNH₂)</b> removes the second HX (a stronger base is needed because the vinylic C–X bond is harder to eliminate): CH₂Br–CH₂Br → CH₂=CHBr → HC≡CH; CH₃CHCl–CH₂Cl → CH₃CH=CHCl → CH₃C≡CH.",
           "<b>From terminal alkynes (higher alkynes):</b> R–C≡C–H + LiNH₂ → R–C≡C–Li + NH₃; then R–C≡C–Li + R¹–X (primary halide) → R–C≡C–R¹ + LiX. E.g. HC≡CH → HC≡CLi → HC≡C–CH₂CH₃ (but-1-yne); propyne → CH₃C≡C–CH₂CH₃ (pent-2-yne). <b>Brain power:</b> 1-bromobutane → hex-1-yne: 1-bromobutane + HC≡CLi gives CH₃CH₂CH₂CH₂C≡CH."])
N.h2("4.2 Physical properties")
N.para("Similar to alkanes and alkenes: less dense than water, insoluble in water, soluble in ether, benzene, CCl₄; b.p. and m.p. rise with molecular mass. C₂–C₄ gases (ethyne b.p. 198 K, propyne 250 K, but-1-yne 282 K); pent-1-yne (313 K) and hex-1-yne (345 K) liquids.")
N.h2("4.3 Chemical properties")
N.box("key", "Acidity of terminal alkynes", ["The ≡C–H hydrogen is bonded to an <b>sp carbon, which has 50% s-character</b> – the carbon is more electronegative than sp² (33%) or sp³ (25%) carbon, so it holds the bonding pair closer and the hydrogen can be lost as H⁺ to a very strong base (LiNH₂, NaNH₂). HC≡CH + LiNH₂ → HC≡CLi + NH₃ (excess: LiC≡CLi).",
      "Acidity order: <b>HC≡CH > H₂C=CH₂ > CH₃–CH₃</b>; propyne > propene > propane (brain power). Alkanes and alkenes do not react with LiNH₂ because their C–H is not acidic enough.",
      "Terminal alkynes also give insoluble acetylides with Ag⁺ (AgNO₃ in alcohol) and Cu⁺ – a test that distinguishes terminal from non-terminal alkynes."])
N.bullets(["<b>Hydrogenation:</b> as for alkenes – Pt/Pd/Ni gives alkane; Lindlar's gives cis-alkene; Na/liq. NH₃ gives trans-alkene.",
           "<b>Halogenation:</b> Br₂ in CCl₄ → 1,2-dibromoethene → 1,1,2,2-tetrabromoethane; red-brown colour disappears (test for unsaturation).",
           "<b>Hydrohalogenation:</b> two steps, both Markovnikov, giving <b>geminal dihalides</b>: HC≡CH + HBr → CH₂=CHBr → CH₃CHBr₂ (1,1-dibromoethane); propyne + HBr → 2-bromopropene → 2,2-dibromopropane. Reactivity HI > HBr > HCl.",
           "<b>Hydration:</b> water with 40% H₂SO₄ and 1% HgSO₄ gives an unstable enol (vinyl alcohol) that undergoes <b>tautomerism</b> to the carbonyl compound: ethyne → ethanal; propyne → propanone. <b>Brain power:</b> 3-methylbut-1-yne → 3-methylbutan-2-one (by this hydration)."])
N.para("<b>Uses of acetylene:</b> making ethanal, propanone and ethanoic acid; polymers, synthetic rubber and fibres, plastics; artificial ripening of fruits; oxy-acetylene flame for welding and cutting metals.")

N.h1("5. Aromatic Hydrocarbons (Arenes)")
N.para("Many natural compounds (resins, balsams, oil of wintergreen) have a pleasant smell (<i>aroma</i>) – hence ‘aromatic’. <b>Arenes</b> contain only C and H; benzene is the simplest. Examples: benzene, toluene, naphthalene (phenol and bromobenzene are aromatic compounds). Not all have a pleasant odour (anthracene is odourless), and many pleasant-smelling compounds (esters, chloroform) are not aromatic. Sources: <b>coal tar</b> and <b>petroleum</b>. Benzene (C₆H₆; colourless liquid, b.p. 353 K, m.p. 278.5 K) was synthesised by Berthelot (1870) from acetylene; it was called <i>phene</i>, hence C₆H₅– is the <b>phenyl</b> group.")
N.table([["Aromatic compounds", "Aliphatic compounds"], ["higher percentage of carbon", "lower percentage of carbon"], ["burn with sooty flame", "burn with non-sooty flame"], ["cyclic, alternate single and double bonds", "open chain"], ["not attacked by normal oxidising/reducing agents", "easily attacked"],
         ["do not easily add; do not decolourise dilute alkaline KMnO₄ or Br₂/CCl₄", "unsaturated ones add readily and decolourise them"], ["prefer substitution", "saturated ones give substitution"]], widths=[8.5, 8.5])
N.shade_header()
N.h2("5.1 Structure of benzene")
N.numbered(["<b>Molecular formula C₆H₆</b> – high degree of unsaturation.", "<b>Not open chain:</b> benzene does not decolourise alkaline KMnO₄ or Br₂/CCl₄ and does not add water (Table 15.7), unlike alkenes.",
 "<b>Cyclic, all six H equivalent:</b> only one monobromobenzene forms (C₆H₆ + Br₂, FeBr₃). Hydrogenation (Ni) gives cyclohexane C₆H₁₂ – six-carbon ring and three C=C.",
 "<b>Kekulé structure (1865):</b> planar ring with alternate single and double bonds. It predicts two 1,2-dibromobenzenes (Br on a doubly bonded pair and on a singly bonded pair) but only one exists, so Kekulé suggested <b>oscillating double bonds</b>. Even so it cannot explain the unusual stability and preference for substitution – explained by resonance.",
 "<b>Resonance:</b> benzene is a hybrid of the two Kekulé structures A and B (circle in the hexagon = six delocalised electrons). The hybrid is more stable than either structure, so the π bonds resist breaking – lack of addition reactions.",
 "<b>Orbital picture:</b> six sp² carbons; sp²–sp² C–C σ bonds and sp²–s C–H σ bonds all lie in one plane, all angles <b>120°</b>; the unhybridised p orbitals overlap sideways to give a π cloud above and below the plane. In MO theory six p orbitals give six π molecular orbitals (three bonding below, three antibonding above the atomic energy).",
 "<b>Bond lengths:</b> X-ray diffraction shows all C–C bonds equal, <b>139 pm</b> (textbook value), between C–C 154 pm and C=C 133 pm. (Chapter 14 quotes 138 pm for the same bond.)"])
N.figure(fig["benzene_orbitals"], 16, "Structure of benzene: σ framework, p orbitals and delocalised π cloud (textbook figs. 15.5, 15.6).")
N.h2("5.2 Aromaticity – Huckel rule")
N.box("def", "Rules of aromaticity", ["1. The compound is <b>cyclic and planar</b> (all ring atoms sp² hybridised).", "2. Every ring atom has a p orbital, and these are parallel so overlap is continuous round the ring.", "3. <b>Huckel rule:</b> the cyclic π cloud contains <b>(4n + 2) π electrons</b>, n = 0, 1, 2, 3 …  (2, 6, 10, 14 electrons)."])
N.figure(fig["huckel"], 15.5, "Applying the Huckel rule: benzene, naphthalene, pyridine, cycloheptatriene.")
N.bullets(["<b>Benzene:</b> 6 π e⁻, 4n + 2 = 6, n = 1 – aromatic. <b>Naphthalene:</b> 5 double bonds, 10 π e⁻, n = 2 – aromatic. <b>Pyridine:</b> 6 π e⁻, n = 1; the N lone pair lies in an sp² orbital in the plane, not in the π system – aromatic. <b>Cycloheptatriene:</b> 6 π e⁻ but one carbon is sp³ with no p orbital, so overlap is not continuous – non-aromatic."])
N.h2("5.3 Preparation of benzene")
N.table([["Method", "Reaction"], ["Trimerisation of ethyne", "3HC≡CH — red hot iron tube, 873 K → C₆H₆"], ["Decarboxylation of sodium benzoate", "C₆H₅COONa + NaOH —CaO, heat→ C₆H₆ + Na₂CO₃  (soda-lime)"], ["Reduction of phenol", "C₆H₅OH + Zn (vapour over heated zinc dust) → C₆H₆ + ZnO"]], widths=[6, 11])
N.shade_header()
N.para("Physical: benzene is insoluble in water (forms the upper layer), soluble in alcohol, ether and chloroform; its vapours are highly toxic (unconsciousness).")
N.h2("5.4 Chemical properties of benzene")
N.para("Characteristic reaction – <b>electrophilic substitution</b>; addition and oxidation occur only under special conditions.")
N.figure(fig["eas"], 16, "Reactions of benzene: electrophilic substitution and special addition reactions.")
N.table([["Reaction", "Reagent / conditions", "Electrophile (how formed)", "Product"], ["Chlorination", "Cl₂, Fe or FeCl₃ / AlCl₃, dark", "Cl⁺ : Cl–Cl + FeCl₃ → Cl⁺ + [FeCl₄]⁻", "chlorobenzene (+HCl)"],
         ["Bromination", "Br₂, FeBr₃", "Br⁺ : Br–Br + FeBr₃ → Br⁺ + [FeBr₄]⁻", "bromobenzene. Iodination is reversible, not possible directly"], ["Nitration", "conc. HNO₃ + conc. H₂SO₄ (nitrating mixture), 313–333 K", "NO₂⁺ nitronium: HNO₃ + 2H₂SO₄ → NO₂⁺ + H₃O⁺ + 2HSO₄⁻", "nitrobenzene (+H₂O)"],
         ["Sulphonation", "fuming H₂SO₄ (oleum), 373 K", "SO₃ : 2H₂SO₄ → H₃O⁺ + HSO₄⁻ + SO₃", "benzenesulphonic acid"], ["Friedel–Crafts alkylation", "R–Cl, anhydrous AlCl₃", "R⁺ : R–Cl + AlCl₃ → R⁺ + [AlCl₄]⁻", "alkylbenzene e.g. toluene (+HCl); extends the chain outside the ring"],
         ["Friedel–Crafts acylation", "CH₃COCl or (CH₃CO)₂O, anhydrous AlCl₃, heat", "acylium R–C⁺=O : RCOCl + AlCl₃ → RC⁺O + [AlCl₄]⁻", "acetophenone (1-phenylethanone) (+HCl or CH₃COOH)"]], widths=[2.8, 4.6, 5.6, 4.0])
N.shade_header()
N.para("<b>With excess Cl₂ and anhydrous AlCl₃:</b> hexachlorobenzene C₆Cl₆ + 6HCl.")
N.h2("Addition reactions (special conditions)")
N.bullets(["<b>Chlorine:</b> bright sunlight/UV – 3Cl₂ add to give benzene hexachloride (BHC, C₆H₆Cl₆); its γ-isomer is <b>gammexane (lindane)</b>, an insecticide.", "<b>Hydrogen:</b> Ni, 453–473 K → cyclohexane C₆H₁₂.", "<b>Ozone:</b> in CCl₄ gives benzene triozonide, then Zn/H₂O → 3 ethanedial (glyoxal, OHC–CHO) + 3H₂O₂."])
N.para("<b>Combustion:</b> C₆H₆ + 15/2 O₂ → 6CO₂ + 3H₂O with a sooty flame (high carbon content). General: C<sub>x</sub>H<sub>y</sub> + (x + y/4)O₂ → xCO₂ + (y/2)H₂O.")
N.h2("5.5 Directive influence of a substituent")
N.para("In monosubstituted benzene positions <b>2 and 6 are equivalent (ortho)</b>, <b>3 and 5 equivalent (meta)</b>, <b>4 unique (para)</b>. An incoming electrophile does not give the three products in equal amounts; the product depends on the nature of the substituent already present, not on the incoming group.")
N.table([["", "Ortho/para-directing", "Meta-directing"], ["Groups", "–OH, –OR, –NH₂, –NHR, –Cl, –Br, –CH₃, –C₂H₅, –R", "–NO₂, –CN, –CHO, –COR, –COOH, –COOR, –SO₃H, –NH₃⁺"], ["Feature", "atom attached to ring has a lone pair (except alkyl, which acts by hyperconjugation and +I)", "atom attached to ring carries a (partial) positive charge"],
         ["Effect on ring", "activating (except halogens, mildly deactivating)", "deactivating"], ["Reason", "o and p positions have higher electron density", "o and p positions are electron-poor, so attack occurs at meta"]], widths=[2.5, 7.5, 7])
N.shade_header()
N.figure(fig["directing"], 14, "Directive influence: phenol (o/p-directing) and nitrobenzene (m-directing).")
N.bullets(["<b>Phenol:</b> resonance structures put negative charge at ortho and para positions (+R of the OH lone pair, stronger than its –I effect), so OH activates the ring for attack at o/p.",
           "<b>Chlorobenzene:</b> strong –I effect lowers overall ring density (deactivating, substitution harder), but the lone-pair resonance still raises density at o/p positions, so halogens are o/p-directing.",
           "<b>Nitrobenzene:</b> –NO₂ withdraws electrons by resonance and –I effect; resonance structures place positive charge at o and p positions, so these are electron-poor and meta positions are attacked more easily."])
N.h2("5.6 Carcinogenicity and toxicity")
N.para("Benzene is toxic and <b>carcinogenic</b> (‘the mother of all carcinogens’). Polycyclic aromatic compounds (more than two fused benzene rings) form by incomplete combustion of tobacco, coal and petroleum. In the liver benzene is oxidised to an epoxide, and benzopyrene to an epoxy diol; these react with DNA, causing mutations and uncontrolled growth of cancer cells.")

N.h1("Exercise – Short Answers")
N.table([["Q", "Answer"], ["1A–1E", "A: n-pentane (a);  B: acetylene (a);  C: acidic KMnO₄ (a);  D: p-chloroethylbenzene (b) (ethyl is o/p-directing; para is the major product, ortho minor);  E: propene (b)"],
         ["1E (order)", "b.p.: 2,2-dimethylpropane (282.5 K) < 2-methylbutane (300.9 K) < pentane (309.1 K)"], ["1F", "propene → propan-2-ol; but-1-ene → butan-2-ol (cold conc. H₂SO₄, then water, Markovnikov)"],
         ["1G", "(a) CH₃CH₂Br + 2[H] (Zn, HCl) → C₂H₆ + HBr;  (b) CH₃CH₂MgI + H₂O → C₂H₆ + Mg(OH)I"],
         ["1H", "(a) 2-methylpropane: 2 products (1-chloro-2-methylpropane, 2-chloro-2-methylpropane);  (b) 2-methylbutane: 4 products (1-chloro-2-methylbutane, 2-chloro-2-methylbutane, 2-chloro-3-methylbutane, 1-chloro-3-methylbutane)"],
         ["1I", "pyrolysis of butane: CH₄ + C₃H₆;  C₂H₆ + C₂H₄;  C₄H₈ + H₂"], ["1J", "only (c) CH₃–C(C₂H₅)=C(C₂H₅)–CH₃ shows geometrical isomerism (each carbon has two different groups)"],
         ["1K", "ethyl iodide: (a) alc. KOH → ethene;  (b) Zn/HCl → ethane"], ["1L", "ozonolysis gives 2 mol CH₃CHO ⇒ A = CH₃CH=CHCH₃, but-2-ene"], ["1M", "acetone + acetaldehyde ⇒ (CH₃)₂C=CHCH₃, 2-methylbut-2-ene"],
         ["1N", "(a) propene + B₂H₆/THF then H₂O₂, NaOH → propan-1-ol;  (b) propene + conc. H₂SO₄ then H₂O → propan-2-ol"], ["1O", "but-2-ene: (a) dil. alk. KMnO₄ → butane-2,3-diol;  (b) acidic KMnO₄ → 2 CH₃COOH"],
         ["1P", "HC≡CH —LiNH₂→ A = HC≡CLi —CH₃CH₂Cl→ B = HC≡C–CH₂CH₃ (but-1-yne) —HBr→ C = 2-bromobut-1-ene, then 2,2-dibromobutane. B has an acidic ≡C–H (sp carbon)"],
         ["1Q", "C₆H₅COONa + NaOH (CaO, ∆) → C₆H₆ + Na₂CO₃;  C₆H₅OH + Zn → C₆H₆ + ZnO"], ["1R", "(a) nitrobenzene: m-chloronitrobenzene;  (b) chlorobenzene: p- (and o-) chlorobenzenesulphonic acid;  (c) phenol: o- and p-bromophenol;  (d) toluene: o- and p-nitrotoluene"],
         ["3", "(a) propane + O₂ → CO₂ + H₂O;  (b) propan-2-ol → propene;  (c) propyne + H₂ (Pd–C/quinoline) → propene (cis);  (d) the reaction with 40% H₂SO₄/1% HgSO₄ is hydration of an alkyne – the carbonyl compound (tautomer of the enol) forms; for ethyne it is ethanal"],
         ["4", "(a) 1-bromo-2-methylpropane;  (b) anti-Markovnikov (peroxide / Kharasch–Mayo) addition"], ["5", "A = 1,2-dibromopropane; B = propene (Zn); C = propane-1,2-diol (dil. alk. KMnO₄)"],
         ["7", "acetyl chloride CH₃COCl or acetic anhydride (CH₃CO)₂O with anhydrous AlCl₃"], ["8", "Friedel–Crafts alkylation; electrophile CH₃⁺; formed by CH₃Cl + AlCl₃ → CH₃⁺ + [AlCl₄]⁻"]], widths=[2.5, 14.5])
N.shade_header()
N.h1("Quick Revision")
N.table([["Item", "Key facts"], ["Alkane / alkene / alkyne", "CₙH₂ₙ₊₂ / CₙH₂ₙ / CₙH₂ₙ₋₂; sp³ / sp² / sp"], ["Alkane reactions", "halogenation (radical; 3° > 2° > 1°), combustion, pyrolysis, reforming"], ["Alkene reactions", "electrophilic addition; Markovnikov / anti-Markovnikov"], ["Tests for C=C", "Br₂/CCl₄ decolourised; Baeyer's (purple KMnO₄ disappears)"],
         ["Saytzeff", "more substituted alkene is major"], ["Alkyne acidity", "sp carbon, 50% s: HC≡CH > H₂C=CH₂ > CH₃CH₃"], ["Benzene", "planar, 120°, 6 π e⁻, 139 pm; electrophilic substitution"], ["Huckel", "(4n+2) π electrons, cyclic, planar, conjugated"], ["o/p vs m", "lone-pair or alkyl: o/p; positively polarised atom: m"]], widths=[5, 12])
N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Alkanes are called paraffins because they", ["burn easily", "have little affinity for other chemicals", "are waxy", "are polar"], "b"), ("Highest boiling point among C₅H₁₂ isomers", ["neopentane", "isopentane", "n-pentane", "all equal"], "c"),
        ("Product of propene + HBr in presence of peroxide", ["2-bromopropane", "1-bromopropane", "propane", "2,2-dibromopropane"], "b"), ("Saytzeff product from 2-chlorobutane + alc. KOH", ["but-1-ene", "but-2-ene", "butane", "butan-2-ol"], "b"),
        ("Lindlar's catalyst converts an alkyne to", ["alkane", "trans-alkene", "cis-alkene", "alcohol"], "c"), ("Hydration of ethyne with HgSO₄/H₂SO₄ gives", ["ethanol", "ethanal", "ethanoic acid", "ethane"], "b"),
        ("Electrophile in nitration of benzene", ["NO₃⁻", "NO₂⁺", "NO₂⁻", "HNO₃"], "b"), ("Which is aromatic?", ["cycloheptatriene", "cyclohexane", "pyridine", "cyclohexene"], "c"),
        ("A meta-directing group", ["–OH", "–CH₃", "–Cl", "–NO₂"], "d"), ("Ozonolysis of but-2-ene (Zn/H₂O) gives", ["2 CH₃CHO", "CH₃COCH₃", "HCHO + CH₃CHO", "2 CH₃COOH"], "a")])
N.answer_key()
N.coverage(["paraffins", "Conformation", "Staggered", "Eclipsed", "Wurtz", "Grignard", "van der Waals", "Halogenation", "free radical", "Combustion", "Pyrolysis", "Reforming", "olefins", "Geometrical", "Saytzeff", "Dehydration", "Lindlar",
            "Markovnikov", "Kharasch", "Ozonolysis", "Hydroboration", "Polymerisation", "Baeyer", "sodamide", "Acidity", "tautomerism", "Huckel", "Kekul", "resonance", "Friedel", "Nitration", "Sulphonation", "ortho", "meta", "para", "carcinogenic", "gammexane", "Trimerisation"])
out = os.path.join(ROOT, "NOTES", "C11_Ch15_Hydrocarbons", "C11_Ch15_Hydrocarbons_Notes.docx")
print(N.save(out, "Hydrocarbons – Notes"))
