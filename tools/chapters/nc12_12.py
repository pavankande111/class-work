"""Gurukul NOTES – Chemistry XII, Ch 12 Aldehydes, Ketones and Carboxylic Acids."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nc12_12_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
# charge / atom balance
assert 2 * (+1) + 3 * (-1) == -1 and -1 + 0 == -1                 # Tollens: 2[Ag(NH3)2]+ + 3OH-  ->  RCOO-
assert 2 * 2 + 5 * (-1) == -1                                     # Fehling: 2Cu2+ + 5OH-  ->  RCOO-
assert 1 + 5 == 2 + 1 + 3                                         # O count in Fehling equation
assert 3 == 1 + 2                                                 # Na in CH3COCH3 + 3NaOI -> CHI3 + CH3COONa + 2NaOH
assert 272 < 281 < 322 < 329 < 370 < 391                          # Table 12.6
assert 0.6 < 1.26 < 2.86 and 2.56 < 2.86 < 2.90 < 3.18 < 4.76   # pKa series
assert 16 > 10 > 4.5
assert (4 * 12 + 8 + 32) == 2 * (2 * 12 + 4 + 16)

N = Notes("CHEMISTRY", "Ch12", class_label="12")
N.title("Chapter 12 : Aldehydes, Ketones and Carboxylic Acids", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Carbonyl group C=O; classification and IUPAC naming of aldehydes, ketones and carboxylic acids",
      "Preparation: oxidation, ozonolysis, Rosenmund, Stephen, Etard, Gatterman–Koch, Friedel–Crafts, nitriles, esters, Grignard + CO₂",
      "Nucleophilic addition and addition–elimination, aldol, Cannizzaro, haloform, Clemmensen / Wolff–Kishner; tests (Schiff, Tollens, Fehling, nitroprusside); acidity and reactions of carboxylic acids"])
N.h1("1. Introduction and Classification")
N.para("The carbonyl group C=O is one of the most important functional groups. In <b>aldehydes</b> the carbonyl carbon is bonded to at least one hydrogen (the group –CHO, formyl); in <b>ketones</b> it is bonded to two alkyl/aryl groups; in <b>carboxylic acids</b> it also bears an –OH (the carboxyl group –COOH).")
N.bullets(["<b>Aldehydes:</b> aliphatic (CH₃CHO, HCHO – formaldehyde is counted as aliphatic) and aromatic (benzaldehyde, salicylaldehyde, p-nitrobenzaldehyde).",
           "<b>Ketones:</b> aliphatic – simple/symmetrical (acetone, diethyl ketone) and mixed/unsymmetrical (ethyl methyl ketone); aromatic – benzophenone (diphenyl ketone), acetophenone (methyl phenyl ketone).",
           "<b>Carboxylic acids:</b> aliphatic (fatty acids; HCOOH counted as aliphatic) and aromatic (–COOH directly on the ring: benzoic, phthalic, aspirin); also mono-, di- (oxalic), tri- (citric) carboxylic. Phenylacetic acid, C₆H₅CH₂COOH, is a <i>side-chain aromatic acid</i> – COOH is not on the ring."])
N.para("<i>Do you know:</i> benzaldehyde – bitter almond; vanillin – vanilla; cinnamaldehyde – cinnamon; butyraldehyde – buttery odour; acetophenone – pistachio; butane-2,3-dione – butter flavour of popcorn; L-lactic acid – curd; citric acid – lemons; acetic acid – vinegar.")
N.h1("2. Nomenclature")
N.bullets(["<b>Aldehydes (IUPAC):</b> alkane → <b>alkanal</b> (drop the final 'e', add 'al'); –CHO carbon is C-1. Dialdehyde: alkanedial. Ring-attached: <b>carbaldehyde</b> (cyclohexanecarbaldehyde); as a substituent: <b>formyl</b>. Trivial names come from the acid: formic → formaldehyde, acetic → acetaldehyde, propionic → propionaldehyde; substituent positions are α, β, γ.",
           "<b>Carboxylic acids:</b> alkane → <b>alkanoic acid</b>; diacid: alkane<b>dioic</b> acid; ring-attached: cycloalkane<b>carboxylic</b> acid.",
           "<b>Ketones:</b> alkane → <b>alkanone</b>, numbered from the end nearer to C=O; diketone: <b>dione</b>; when C=O is of lower priority use <b>oxo</b> (3-oxobutanal); aromatic ketones are named as <b>-phenones</b>; cyclic: cyclohexanone with C=O as C-1.",
           "When different groups are present the higher-priority group gets the lower number (acid > aldehyde > ketone > alcohol)."])
N.table([["Structure", "Trivial name", "IUPAC name"], ["HCOOH / HCHO", "formic acid / formaldehyde", "methanoic acid / methanal"], ["CH₃COOH / CH₃CHO", "acetic acid / acetaldehyde", "ethanoic acid / ethanal"], ["CH₃CH₂COOH / CH₃CH₂CHO", "propionic acid / propionaldehyde", "propanoic acid / propanal"], ["CH₃CH₂CH₂COOH / CH₃CH₂CH₂CHO", "n-butyric acid / butyraldehyde", "butanoic acid / butanal"], ["(CH₃)₂CHCOOH", "isobutyric acid", "2-methylpropanoic acid"], ["CH₂=CHCOOH / CH₂=CHCHO", "acrylic acid / acrolein", "prop-2-enoic acid / prop-2-enal"], ["HOOC–COOH / OHC–CHO", "oxalic acid / glyoxal", "ethanedioic acid / ethanedial"], ["C₆H₅COOH / C₆H₅CHO", "benzoic acid / benzaldehyde", "benzoic acid (benzenecarboxylic) / benzenecarbaldehyde"],
         ["o-HOC₆H₄COOH", "salicylic acid", "2-hydroxybenzoic acid"], ["o-C₆H₄(COOH)₂", "phthalic acid", "benzene-1,2-dicarboxylic acid"], ["CH₃COCH₃", "acetone (dimethyl ketone)", "propanone"], ["CH₃COCH₂CH₃", "ethyl methyl ketone", "butanone"], ["CH₃COCH₂CH₂CH₃", "methyl n-propyl ketone", "pentan-2-one"], ["CH₃CH₂COCH₂CH₃", "diethyl ketone", "pentan-3-one"], ["(CH₃)₂C=CH–CO–CH₃", "mesityl oxide", "4-methylpent-3-en-2-one"], ["CH₃COCH₂COCH₂CH₃", "–", "hexane-2,4-dione"], ["CH₃COCH₂CHO", "–", "3-oxobutanal"], ["C₆H₅COC₆H₅ / C₆H₅COCH₃", "benzophenone / acetophenone", "diphenylmethanone / 1-phenylethanone"]], widths=[5.5, 5.5, 6]); N.shade_header()
N.box("remember", "Dicarboxylic and fatty acids – common names", ["Oxalic (C₂), malonic (C₃), succinic (C₄), glutaric (C₅), adipic (C₆).  Acetic, propionic, butyric, valeric, caproic (C₂–C₆). Formic acid is from ants (<i>Formica</i>), acetic from <i>acetum</i> (vinegar), butyric from <i>butyrum</i> (butter)."])
N.h1("3. Preparation of Aldehydes and Ketones")
N.h2("3.1 General methods")
N.bullets(["<b>Oxidation of alcohols:</b> 1° → aldehyde (PCC stops at the aldehyde), 2° → ketone (Chapter 11).",
           "<b>Dehydrogenation:</b> vapours of 1° / 2° alcohols over hot Cu (573 K) → aldehyde / ketone (industrial).",
           "<b>Ozonolysis of alkenes:</b> alkene + O₃ → ozonide; Zn/H₂O → aldehydes and/or ketones.",
           "<b>Hydration of alkynes:</b> 40 % H₂SO₄ + 1 % HgSO₄: ethyne → acetaldehyde, other alkynes → ketones."])
N.h2("3.2 Other methods")
N.bullets(["<b>Rosenmund reduction</b> (aldehydes): acyl chloride + H₂, Pd–BaSO₄ (poisoned catalyst, stops at the aldehyde) → RCHO + HCl. Pure Pd would over-reduce to the alcohol. (Ethanoyl chloride → ethanal; benzoyl chloride → benzaldehyde.)",
           "<b>Ketones from acyl chlorides:</b> 2R′COCl + R₂Cd → 2R′COR + CdCl₂ (R₂Cd from 2RMgX + CdCl₂): 2CH₃COCl + (CH₃)₂Cd → 2CH₃COCH₃. Aromatic ketones: <b>Friedel–Crafts acylation</b> (arene + RCOCl / anhydrous AlCl₃). <i>Brain power:</i> benzophenone from benzene + benzoyl chloride (or from benzoyl chloride and benzene via AlCl₃).",
           "<b>Stephen reaction</b> (aldehydes from nitriles): R–C≡N + 2[H] (SnCl₂ / HCl) → R–CH=NH·HCl (imine hydrochloride); H₃O⁺ → RCHO + NH₄Cl. DIBAL-H (AlH(i-Bu)₂) then H₃O⁺ also gives aldehydes and does not reduce C=C (pent-3-enenitrile → pent-3-enal).",
           "<b>Ketones from nitriles:</b> R–C≡N + R′MgX (dry ether) → imine salt; H₃O⁺ → ketone R–CO–R′ (+ NH₃ + Mg(X)OH): CH₃CN + CH₃MgCl → acetone; C₆H₅CN + C₆H₅MgBr → benzophenone.",
           "<b>Aldehydes from esters:</b> DIBAL-H at 195 K, then H₃O⁺ (low temperature prevents further reduction)."])
N.h2("3.3 Aromatic aldehydes and ketones from hydrocarbons")
N.bullets(["<b>Etard reaction:</b> toluene + CrO₂Cl₂ (chromyl chloride) in CS₂ → chromium complex; H₃O⁺ → benzaldehyde.",
           "<b>CrO₃ in acetic anhydride</b> (273–278 K): toluene → benzylidene diacetate; acid hydrolysis → benzaldehyde.",
           "<b>Side-chain chlorination:</b> toluene + Cl₂ (hν) → benzal chloride C₆H₅CHCl₂; hydrolysis (H₃O⁺, 373 K) → benzaldehyde (commercial method).",
           "<b>Gatterman–Koch formylation:</b> benzene + CO + HCl, anhydrous AlCl₃ (or CuCl), high pressure → benzaldehyde (the reacting species is formyl chloride HCOCl).",
           "<b>Friedel–Crafts acylation</b> gives aromatic ketones (acetophenone from benzene + CH₃COCl)."])
N.h1("4. Preparation of Carboxylic Acids")
N.numbered(["<b>Nitriles and amides:</b> R–CN + 2H₂O + dil. HCl (Δ) → RCOOH + NH₄Cl (via amide RCONH₂).",
            "<b>Acyl chlorides and anhydrides:</b> hydrolysed by water to the acid: RCOCl + H₂O → RCOOH + HCl; (RCO)₂O + H₂O → 2RCOOH.",
            "<b>Esters:</b> acid hydrolysis (dil. H₂SO₄, Δ) → acid + alcohol; alkaline hydrolysis (dil. NaOH) → sodium carboxylate + alcohol, then conc. HCl liberates the acid. Alkaline hydrolysis of fats is <b>saponification</b> (soap = sodium/potassium salts of higher fatty acids).",
            "<b>Oxidation of alkylbenzenes:</b> KMnO₄ / KOH, Δ (or dilute HNO₃, chromic acid), then H₃O⁺ → benzoic acid. The whole side chain, whatever its length (toluene, ethylbenzene, cumene), becomes –COOH; a tertiary alkyl group (no benzylic H) is not oxidised.",
            "<b>Oxidation of alkenes:</b> KMnO₄ / dil. H₂SO₄: styrene → benzoic acid; cyclohexene → adipic acid.",
            "<b>Grignard reagent + CO₂ (dry ice):</b> R–MgX + O=C=O (dry ether) → R–COOMgX; dil. HCl / H₂O → RCOOH + Mg(X)OH. (Dry ice is also the coolant in this reaction.)"])
N.para("<i>Use your brain power:</i> CH₃CH₂CN + dil. HCl, Δ → propanoic acid; CH₃CONH₂ + dil. HCl → acetic acid + NH₄Cl; C₆H₅CH₂CH₃ + alk. KMnO₄ → benzoic acid; C₆H₅COOC₂H₅ + dil. H₂SO₄ → benzoic acid + ethanol; CH₃MgBr + CO₂ then H₃O⁺ → acetic acid.")
N.h1("5. Physical Properties")
N.bullets(["The C=O bond is polar, so aldehydes and ketones have <b>dipole–dipole attraction</b> (no H-bonding between their own molecules): boiling points are higher than alkanes/ethers but lower than alcohols of similar mass. Ketones boil slightly higher than the isomeric aldehydes (propanal 319 K, propanone 329 K).",
           "HCHO is a gas (irritating); CH₃CHO a very volatile liquid; higher aldehydes have pleasant smells. Lower aldehydes and ketones dissolve in water (C=O···H–O hydrogen bond with water); solubility falls as the hydrocarbon part grows.",
           "<b>Carboxylic acids</b> have the strongest intermolecular forces: in the liquid (and even in the gas phase for acetic acid) they exist as <b>dimers</b> held by <b>two hydrogen bonds</b> – hence the highest boiling points. Acids up to C₄ are miscible with water; higher ones are insoluble (hydrophobic chain); benzoic acid is nearly insoluble in cold water. Boiling points (K): HCOOH 373, CH₃COOH 391, C₂H₅COOH 414, C₃H₇COOH 437, valeric 460.",
           "Order of boiling points for comparable mass: <b>carboxylic acid > alcohol > ketone > aldehyde > ether > alkane</b> (H-bond > dipole–dipole > van der Waals)."])
N.figure(fig["bp"], 15.5, "Boiling points of compounds of similar molar mass, and the hydrogen-bonded dimer of acetic acid.")
N.box("remember", "Commercial forms of aldehydes", ["<b>Formalin</b> = 40 % aqueous HCHO (preserves biological specimens); paraformaldehyde HO[CH₂O]ₙH and trioxane (CH₂O)₃ are solid sources of HCHO; acetaldehyde is stored as the trimer paraldehyde or the tetramer metaldehyde."])
N.h1("6. Polarity and Reactivity of the Carbonyl Group")
N.para("Oxygen is more electronegative than carbon, and the resonance structure C⁺–O⁻ contributes, so the carbonyl carbon is <b>electron-deficient (electrophilic)</b> and is attacked by nucleophiles. <b>Aldehydes are more reactive than ketones</b> because (1) <i>electronic:</i> a ketone has two electron-donating (+I) alkyl groups lowering the positive charge on C, an aldehyde only one; (2) <i>steric:</i> two bulky groups hinder the approaching nucleophile in ketones. <b>Aromatic aldehydes are less reactive than aliphatic ones</b> because the ring donates electrons by resonance.")
N.figure(fig["carbonyl"], 15.5, "Polarity of C=O and the general course of nucleophilic addition.")
N.h1("7. Laboratory Tests")
N.table([["Test", "Reagent", "Observation / equation"], ["Schiff test (aldehyde)", "Schiff's reagent (SO₂ decolourised magenta p-rosaniline)", "pink / red / magenta colour"], ["Tollens' (silver mirror, aldehyde)", "ammoniacal AgNO₃, [Ag(NH₃)₂]⁺", "RCHO + 2[Ag(NH₃)₂]⁺ + 3OH⁻ → RCOO⁻ + 2Ag↓ + 4NH₃ + 2H₂O"], ["Fehling (aliphatic aldehyde)", "Cu²⁺ in alkaline tartrate (Fehling A + B)", "RCHO + 2Cu²⁺ + 5OH⁻ → RCOO⁻ + Cu₂O↓ (red) + 3H₂O"], ["Nitroprusside (ketone)", "sodium nitroprusside + NaOH", "red coloured complex with the ketone enolate anion"], ["Iodoform", "I₂ / NaOH", "yellow CHI₃ with CH₃CO– and CH₃CH(OH)– compounds"]], widths=[4, 5.5, 7.5]); N.shade_header()
N.para("Aldehydes are oxidised easily (reducing agents); ketones have no H on the carbonyl carbon, so mild oxidants (Tollens, Fehling) do not affect them – this separates the two. Ethers, alcohols, hydrocarbons and ketones do not reduce Tollens' reagent. <b>Benzaldehyde does not give Fehling's test</b> (aromatic aldehydes do not reduce it) though it does give Tollens' test. α-Hydroxy ketones also reduce Tollens/Fehling. <i>Note:</i> the book states Fehling A is CuSO₄ dissolved in conc. H₂SO₄; it is in fact an <i>aqueous</i> CuSO₄ solution, and Fehling B is sodium potassium tartrate in NaOH.")
N.h1("8. Chemical Reactions of Aldehydes and Ketones")
N.h2("8.1 Nucleophilic addition")
N.bullets(["<b>HCN</b> (acid/base catalyst) → <b>cyanohydrin</b> R(R′)C(OH)CN: CH₃CHO → CH₃CH(OH)CN. It is a 'step-up' reaction (new C–C bond); –CN can be converted to –COOH or –CH₂NH₂.",
           "<b>NaHSO₃</b> (saturated) → crystalline <b>bisulfite adduct</b> R(R′)C(OH)SO₃Na; regenerates the carbonyl compound with dilute acid/base – used to separate and purify aldehydes and ketones.",
           "<b>Alcohols:</b> aldehyde + R′OH (dry HCl) → <b>hemiacetal</b> (unstable) + R′OH → <b>acetal</b> (gem-dialkoxy, stable) + H₂O; CH₃CHO + 2C₂H₅OH → CH₃CH(OC₂H₅)₂ (1,1-diethoxyethane). Ketones form hemiketal / <b>ketal</b>; with ethane-1,2-diol a five-membered cyclic ketal, used as a <b>protecting group</b> for the C=O (removed by aqueous acid).",
           "<b>Grignard reagent</b> then H₃O⁺ → alcohols (Chapter 11)."])
N.h2("8.2 Addition–elimination with ammonia derivatives (H₂N–Z)")
N.para("C=O + H₂N–Z → C(OH)–NH–Z → C=N–Z + H₂O; weakly acidic medium (in strong acid the –NH₂ is protonated and no longer nucleophilic). The products are crystalline solids, useful for identification.")
N.table([["Reagent H₂N–Z", "Product (C=N–Z)"], ["hydroxylamine NH₂OH", "oxime  (CH₃CH=NOH acetaldoxime)"], ["hydrazine NH₂NH₂", "hydrazone"], ["phenylhydrazine C₆H₅NHNH₂", "phenylhydrazone"], ["semicarbazide NH₂NHCONH₂", "semicarbazone"], ["2,4-dinitrophenylhydrazine", "2,4-dinitrophenylhydrazone (orange-red solid)"], ["primary amine R–NH₂", "imine (Schiff's base)"]], widths=[7, 10]); N.shade_header()
N.h2("8.3 Haloform (iodoform) reaction")
N.para("Given by acetaldehyde, methyl ketones (CH₃CO–R) and alcohols containing the CH₃–CH(OH)– group (first oxidised to CH₃CO–). Warming with NaOH + I₂ (NaOI formed in situ) gives <b>yellow iodoform</b> CHI₃ and the sodium salt of the acid with one carbon less: CH₃COCH₃ + 3NaOI → CHI₃↓ + CH₃COONa + 2NaOH. A C=C is not attacked by hypohalite; non-methyl ketones are negative. <i>Try this:</i> propan-2-ol + I₂/NaOH → CH₃COCH₃ → CHI₃ + CH₃COONa.")
N.h2("8.4 Aldol condensation")
N.para("Aldehydes (and ketones) with at least one (ketones: two) <b>α-hydrogen</b>, in dilute NaOH (or KOH, Na₂CO₃, Ba(OH)₂), add to each other: 2CH₃CHO → CH₃CH(OH)CH₂CHO (3-hydroxybutanal, <b>aldol</b> – an addition reaction). On warming it loses water to give an α,β-unsaturated aldehyde, <b>but-2-enal</b> (crotonaldehyde): CH₃CH(OH)CH₂CHO → CH₃CH=CHCHO + H₂O. Acetone (Ba(OH)₂) gives the <b>ketol</b> 4-hydroxy-4-methylpentan-2-one → 4-methylpent-3-en-2-one. The overall process is <b>addition then elimination</b> (condensation).")
N.bullets(["<b>Cross aldol:</b> between two different carbonyl compounds each having α-H (ethanal + propanal) – a mixture of four products (but-2-enal, 2-methylpent-2-enal, 2-methylbut-2-enal, pent-2-enal). If one partner has no α-H (benzaldehyde + acetophenone → 1,3-diphenylprop-2-en-1-one, chalcone) a single product is formed.",
           "<i>Try this:</i> the aldol has –OH and –CHO groups; a second product is not formed – 2 C₂H₄O = C₄H₈O₂ (atoms conserved, so it is an addition reaction)."])
N.h2("8.5 Cannizzaro reaction")
N.para("Aldehydes with <b>no α-hydrogen</b> (HCHO, benzaldehyde) heated with concentrated NaOH/KOH undergo <b>disproportionation</b>: one molecule is oxidised to the carboxylate, another reduced to the alcohol. 2HCHO + NaOH → HCOONa + CH₃OH;  2C₆H₅CHO + KOH → C₆H₅COOK + C₆H₅CH₂OH. <b>Cross-Cannizzaro:</b> HCHO + benzaldehyde (conc. NaOH) → HCOONa + C₆H₅CH₂OH (formaldehyde is the better reducing agent and gets oxidised). Isobutyraldehyde has an α-H and so does not give the Cannizzaro reaction (it undergoes aldol instead).")
N.h2("8.6 Oxidation and reduction")
N.bullets(["<b>Oxidation:</b> aldehydes → acids with dilute HNO₃, KMnO₄, K₂Cr₂O₇/H⁺. Ketones resist oxidation; with strong oxidants (CrO₃, alkaline KMnO₄, hot conc. HNO₃) the C–C bond breaks, giving a mixture of acids with fewer carbons (acetone → acetic acid; butan-2-one → acetic + propanoic acids).",
           "<b>Clemmensen reduction:</b> C=O + 4[H] (Zn–Hg / conc. HCl, Δ) → CH₂ + H₂O (acetone → propane).",
           "<b>Wolff–Kishner reduction:</b> C=O + H₂N–NH₂ → hydrazone; KOH, ethylene glycol, Δ → CH₂ + N₂ (ethyl phenyl ketone → n-propylbenzene). It makes straight-chain alkylbenzenes, which Friedel–Crafts alkylation cannot (rearrangement)."])
N.h2("8.7 Electrophilic substitution (aromatic carbonyl compounds)")
N.para("–CHO and –CO– groups withdraw electrons (–I, –R), deactivating the ring and directing the electrophile to the <b>meta</b> position: benzaldehyde + conc. HNO₃/H₂SO₄ → m-nitrobenzaldehyde.")
N.figure(fig["aldmap"], 15.5, "Summary of the reactions of aldehydes and ketones.")
N.h1("9. Carboxylic Acids – Acidity")
N.para("In water RCOOH + H₂O ⇌ RCOO⁻ + H₃O⁺. The carboxylate ion is stabilised by <b>two equivalent resonance structures</b> (negative charge shared equally over two oxygens – C–O bond lengths equal), giving acids their acidity. Lower pKa = higher Kₐ = stronger acid.")
N.example("Problem 12.1 – why pKa: alcohol 16, phenol 10, carboxylic acid 4.5?", ["Acid strength depends on how well the conjugate base is stabilised.", "RO⁻: +I of R destabilises the anion – weakest acid.", "ArO⁻: resonance into the ring stabilises it moderately (the structures are not equivalent).", "RCOO⁻: delocalisation over two equivalent oxygens – best stabilised."], "carboxylic acid > phenol > alcohol (pKa 4.5 < 10 < 16)")
N.figure(fig["pka"], 15.5, "pKa values: alcohol, phenol and acid; effect of halogen substituents (Tables 12.8, 12.9).")
N.bullets(["<b>Electron-withdrawing groups</b> (–F, –Cl, –Br, –I, –NO₂, –CN) stabilise the carboxylate by the –I effect and increase acidity; the more of them and the closer, the stronger the acid: FCH₂COOH (2.56) > ClCH₂COOH (2.86) > BrCH₂COOH (2.90) > ICH₂COOH (3.18) > CH₃COOH (4.76); CCl₃COOH (0.6) > CHCl₂COOH (1.26) > CH₂ClCOOH (2.86).",
           "<b>Electron-releasing groups</b> (CH₃, –OH, –OCH₃, –NH₂) decrease acidity. Formic acid is stronger than acetic acid because the CH₃ group of acetic acid donates electrons (+I) and destabilises acetate.",
           "<b>Aromatic acids:</b> benzoic acid (pKa 4.2) is stronger than acetic acid (4.76) because the sp² carbon of the ring is electron-withdrawing; 4-nitrobenzoic acid (3.41) is stronger and 4-methylbenzoic acid (4.4) weaker than benzoic acid."])
N.para("<i>Try this:</i> decreasing acidity of CH₃CH(Cl)CH₂COOH (β-chloro), CCl₃CH₂COOH and CH₃COOH – CCl₃CH₂COOH > CH₃CH(Cl)CH₂COOH > CH₃COOH (three Cl closer to COOH have the largest –I effect). Increasing acidity: benzoic acid < m-nitrobenzoic acid < α-chlorobutyric acid < trichloroacetic acid (as read from typical pKa values).")
N.h1("10. Tests for the Carboxyl Group")
N.bullets(["<b>Litmus:</b> blue litmus turns red (phenols too).",
           "<b>NaHCO₃ test:</b> brisk effervescence of CO₂ – <b>distinguishes carboxylic acids from phenols</b> (phenols do not liberate CO₂). A water-insoluble acid dissolves and is reprecipitated by conc. HCl.",
           "<b>Ester test:</b> warm with ethanol and a drop of conc. H₂SO₄, pour into water – fruity smell of ester."])
N.h1("11. Reactions of Carboxylic Acids")
N.bullets(["<b>Acyl chlorides:</b> RCOOH + SOCl₂ (Δ) → RCOCl + SO₂↑ + HCl↑ (preferred: gaseous by-products); 3RCOOH + PCl₃ → 3RCOCl + P(OH)₃ (H₃PO₃); RCOOH + PCl₅ → RCOCl + POCl₃ + HCl.",
           "<b>Amides:</b> RCOOH + NH₃ → RCOONH₄ (ammonium salt); strong heating (–H₂O) → RCONH₂. Phthalic acid + NH₃ → ammonium salt → phthalamide → (Δ, –NH₃) <b>phthalimide</b>. Acyl chloride + NH₃ → amide + HCl.",
           "<b>Anhydrides:</b> two molecules of acid heated with P₂O₅ or conc. H₂SO₄ (–H₂O); better: RCOONa + R′COCl → anhydride + NaCl.",
           "<b>Esterification:</b> RCOOH + R′OH ⇌ RCOOR′ + H₂O (H⁺).",
           "<b>Decarboxylation:</b> RCOONa + NaOH (CaO, Δ; soda lime) → R–H + Na₂CO₃, a hydrocarbon with one carbon less (CH₃COONa → CH₄).",
           "<b>Reduction:</b> LiAlH₄ (dry ether) or B₂H₆ → R–CH₂OH. Diborane does not reduce –COOR, –NO₂, –X; NaBH₄ does not reduce –COOH.",
           "<b>Salt formation:</b> with NaOH, Na or NaHCO₃."])
N.figure(fig["acidmap"], 15.5, "Summary of the reactions of a carboxylic acid.")
N.h1("Exercise – Answers")
N.table([["Q", "Answer"], ["1", "i-c (4, 6: O has two lone pairs in C=O and three in C⁺–O⁻);  ii-c (hydrazones);  iii-d (addition–elimination);  iv-d (the methoxy-substituted acid – electron donating, lowest acidity);  v-d (acid group; also reduces –COOH selectively, not –COOR, –NO₂, –X);  vi-d (Fehling)"],
         ["2 i–iv", "i. C=O attached to two aryl groups or to one aryl and one alkyl group;  ii. no – COOH is not on the ring (side-chain acid);  iii. CH₃CN →(SnCl₂/HCl, H₃O⁺) CH₃CHO →(LiAlH₄ or H₂/Ni) CH₃CH₂OH;  iv. propanal CH₃CH₂CHO"],
         ["2 v–viii", "v. p-tolualdehyde (4-methylbenzaldehyde) via Gatterman–Koch;  vi. C₆H₅CN + H₂O/H⁺ → C₆H₅CONH₂ → C₆H₅COOH;  vii. phthalic acid (benzene-1,2-dicarboxylic acid) – the whole alkyl ring part is oxidised;  viii. 40 % aqueous formaldehyde"],
         ["2 ix–x", "ethane (184 K) < formaldehyde (252 K) < methyl alcohol (338 K);  dry ice (solid CO₂)"],
         ["3 i–ii", "i. Ag⁺ → Ag (oxidation number +1 → 0, reduced) and –CHO → –COO⁻ (C: +1 → +3, oxidised) – a redox reaction;  ii. acetate is destabilised by the +I group CH₃, formate has none (and H is slightly electron-withdrawing), so HCOOH is the stronger acid"],
         ["3 iii–vi", "iii. cyclopentanone + NH₂NH₂ → hydrazone; KOH / ethylene glycol, Δ → cyclopentane + N₂;  iv. CH₃CHO + 2CH₃OH (dry HCl) → CH₃CH(OCH₃)₂ (acetaldehyde dimethyl acetal);  v. see section 6 (electronic + steric);  vi. CH₃CH₂CN + dilute NaOH (Δ) → CH₃CH₂COONa + NH₃, with dilute HCl → CH₃CH₂COOH + NH₄Cl"],
         ["4 i–ii", "Cannizzaro (8.5) and Stephen (3.2);  toluene: a. alk. KMnO₄ then dil. HCl → benzoic acid;  b. CrO₂Cl₂/CS₂ then H₃O⁺ → benzaldehyde;  c. CH₃COCl / AlCl₃ → 4-methylacetophenone (major) + 2-isomer"],
         ["4 iv–v", "p-BrC₆H₄CH(CH₃)₂ + Mg (dry ether) → ArMgBr; + CO₂ (dry ice); then H₃O⁺ → 4-isopropylbenzoic acid;  aldol of cyclohexanone: 2 C₆H₁₀O →(Ba(OH)₂) 2-(1-hydroxycyclohexyl)cyclohexanone →(Δ, –H₂O) 2-cyclohexylidenecyclohexanone"]], widths=[2, 15]); N.shade_header()
N.h1("Quick Revision")
N.table([["Item", "Key fact"], ["Rosenmund / Stephen / Etard", "RCOCl → RCHO (Pd–BaSO₄); RCN → RCHO (SnCl₂/HCl); toluene → benzaldehyde (CrO₂Cl₂)"], ["Gatterman–Koch", "benzene + CO/HCl, AlCl₃ → benzaldehyde"], ["Aldol", "α-H needed; β-hydroxy carbonyl → α,β-unsaturated carbonyl"], ["Cannizzaro", "no α-H; disproportionation to alcohol + acid salt"], ["Haloform", "CH₃CO– or CH₃CH(OH)– → yellow CHI₃"], ["Reduction to CH₂", "Clemmensen (acid) / Wolff–Kishner (base)"], ["Acid strength", "RCOOH > ArOH > ROH; –I groups increase, +I decrease"], ["Tests", "Schiff, Tollens, Fehling (aldehydes); nitroprusside (ketone); NaHCO₃ (acid)"]], widths=[4.5, 12.5]); N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Rosenmund reduction converts", ["RCOOH to RCHO", "RCOCl to RCHO", "RCN to RCHO", "RCHO to RCH₂OH"], "b"), ("Which gives the Cannizzaro reaction?", ["CH₃CHO", "C₆H₅CHO", "CH₃COCH₃", "CH₃CH₂CHO"], "b"), ("Iodoform test is given by", ["propanal", "pentan-3-one", "propanone", "benzaldehyde"], "c"), ("Reagent that reduces C=O to CH₂ in basic medium", ["Zn–Hg/HCl", "N₂H₄/KOH", "LiAlH₄", "NaBH₄"], "b"),
        ("Strongest acid", ["CH₃COOH", "ClCH₂COOH", "Cl₂CHCOOH", "Cl₃CCOOH"], "d"), ("Benzaldehyde + conc. HNO₃/H₂SO₄ gives mainly", ["o-nitro", "m-nitro", "p-nitro", "2,4-dinitro"], "b"), ("The reagent that distinguishes a carboxylic acid from a phenol", ["FeCl₃", "NaOH", "NaHCO₃", "Na"], "c"), ("2CH₃CHO with dilute NaOH gives", ["aldol", "acetal", "cyanohydrin", "oxime"], "a"),
        ("Carboxylic acids exist as dimers because of", ["covalent bonds", "two H-bonds", "ionic bonds", "van der Waals only"], "b"), ("Sodium acetate heated with soda lime gives", ["ethane", "methane", "acetone", "acetic acid"], "b")])
N.answer_key()
N.coverage(["Rosenmund", "Stephen", "Etard", "Gatterman", "Tollens", "Fehling", "Schiff", "nitroprusside", "cyanohydrin", "bisulfite", "hemiacetal", "acetal", "Cannizzaro", "Clemmensen", "Wolff", "aldol", "Aldol condensation", "dimer", "Problem 12.1", "formalin", "Wolff–Kishner", "decarboxylation", "saponification"])
out = os.path.join(ROOT, "NOTES", "C12_Ch12_Aldehydes_Ketones_Carboxylic_Acids", "C12_Ch12_Aldehydes_Ketones_Carboxylic_Acids_Notes.docx")
print(N.save(out, "Aldehydes, Ketones and Carboxylic Acids – Notes"))
