"""Gurukul NOTES – Chemistry XII, Ch 11 Alcohols, Phenols and Ethers."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nc12_11_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
M = lambda c, h, o=0: 12 * c + h + 16 * o
assert M(7, 16) == 100 and M(6, 14, 1) == 102 and M(6, 14, 1) == 102   # n-heptane, methyl n-pentyl ether (C6H14O), n-hexanol (C6H14O)
assert M(2, 6, 1) == 46 and M(5, 12, 1) == 88                           # ethanol; ether A C5H12O
assert 118 > 108 > 99.5 > 83 and 0.2 < 1.7                              # butanol b.p.; nitrophenol solubility
assert 248 < 284 < 308                                                  # CH3OCH3 < CH3OC2H5 < C2H5OC2H5
assert 2 + 3 == 5                                                       # ethyl (C2) + isopropyl (C3) = C5 ether

N = Notes("CHEMISTRY", "Ch11", class_label="12")
N.title("Chapter 11 : Alcohols, Phenols and Ethers", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Classification and nomenclature of alcohols, phenols and ethers",
      "Preparation: hydration, hydroboration–oxidation, reduction, Grignard; Dow, cumene; dehydration and Williamson synthesis",
      "Properties: hydrogen bonding, acidity (phenol vs alcohol), esterification, oxidation, Reimer–Tiemann, Kolbe; ether cleavage and electrophilic substitution; tests (Lucas, FeCl₃)"])
N.h1("1. Introduction and Classification")
N.para("<b>Alcohols</b> contain a hydroxyl group (–OH) on a saturated (sp³) carbon. <b>Phenols</b> have –OH directly on a benzene-ring carbon; if –OH is on a side-chain carbon the compound is an <b>aromatic alcohol</b> (C₆H₅CH₂OH). <b>Ethers</b> have an oxygen bonded to two alkyl / aryl groups (R–O–R′, R–O–Ar, Ar–O–Ar′); they are organic oxides and can be considered anhydrides of alcohols. <b>Epoxides</b> are cyclic ethers with a three-membered ring (ethylene oxide, 1,2-epoxyethane).")
N.figure(fig["classify"], 15.5, "Classification of alcohols, phenols and ethers.")
N.bullets(["<b>Mono-, di-, tri-, polyhydric</b> according to the number of –OH groups (ethanol; ethylene glycol; glycerol).",
           "<b>Alcohols with sp³ C–OH</b> are 1°, 2° or 3° depending on whether the carbon bonded to OH is attached to one, two or three other carbons; each may also be <b>allylic</b> (the carbinol carbon is attached to C=C, e.g. CH₂=CH–CH₂OH) or <b>benzylic</b> (attached to a benzene ring, e.g. C₆H₅CH₂OH). <b>Vinylic alcohols</b> have –OH on a C=C carbon (CH₂=CH–OH).",
           "<b>Ethers:</b> symmetrical (simple) – both groups same (CH₃OCH₃, C₆H₅OC₆H₅); unsymmetrical (mixed) – different (CH₃OC₂H₅, C₆H₅OCH₃)."])
N.para("<i>Use your brain power:</i> CH₂=CH–CH₂OH – primary allylic; CH₂=CH–CH(OH)CH₃ – secondary allylic; CH₂=CH–C(CH₃)₂OH – tertiary allylic; C₆H₅CH₂OH – primary benzylic; C₆H₅CH(OH)CH₃ – secondary benzylic.")
N.h1("2. Nomenclature")
N.bullets(["<b>Common names:</b> alkyl group + alcohol (n-propyl alcohol, sec-butyl alcohol).",
           "<b>Carbinol system:</b> methanol is called carbinol; alkyl groups on the carbinol carbon are named alphabetically then 'carbinol' (ethanol = methylcarbinol; tert-butyl alcohol = trimethylcarbinol).",
           "<b>IUPAC:</b> alkanol – replace the final 'e' of the alkane by 'ol' and number to give –OH the lowest locant; polyols keep the 'e' (ethane-1,2-diol); cyclic alcohols: cyclobutanol, 2-ethylcyclopentanol (C-1 carries OH).",
           "<b>Ethers:</b> common – two alkyl names alphabetically + ether (ethyl methyl ether); IUPAC – <b>alkoxyalkane</b>, the larger group being the parent (CH₃OCH(CH₃)₂ = 2-methoxypropane)."])
N.table([["Structure", "Common name", "IUPAC name"], ["CH₃OH", "methyl alcohol", "methanol"], ["CH₃CH₂CH₂OH", "n-propyl alcohol", "propan-1-ol"], ["CH₃CH₂CH(OH)CH₃", "sec-butyl alcohol", "butan-2-ol"], ["(CH₃)₂CHCH₂OH", "isobutyl alcohol", "2-methylpropan-1-ol"], ["(CH₃)₃COH", "tert-butyl alcohol", "2-methylpropan-2-ol"], ["HOCH₂CH₂OH", "ethylene glycol", "ethane-1,2-diol"], ["HOCH₂CH(OH)CH₂OH", "glycerol", "propane-1,2,3-triol"], ["CH₃CH=CHCH₂OH", "crotonyl alcohol", "but-2-en-1-ol"],
         ["C₆H₅OH", "phenol", "benzenol / phenol"], ["o-CH₃C₆H₄OH", "o-cresol", "2-methylphenol"], ["p-NO₂C₆H₄OH", "p-nitrophenol", "4-nitrophenol"], ["1,2-C₆H₄(OH)₂", "catechol", "benzene-1,2-diol"], ["1,3-C₆H₄(OH)₂", "resorcinol", "benzene-1,3-diol"], ["1,4-C₆H₄(OH)₂", "hydroquinone", "benzene-1,4-diol"], ["1,3,5-C₆H₃(OH)₃", "phloroglucinol", "benzene-1,3,5-triol"], ["1,2,3-C₆H₃(OH)₃", "pyrogallol", "benzene-1,2,3-triol"],
         ["CH₃OCH₃", "dimethyl ether", "methoxymethane"], ["CH₃OC₂H₅", "ethyl methyl ether", "methoxyethane"], ["CH₃OCH₂CH₂CH₃", "methyl n-propyl ether", "1-methoxypropane"], ["C₆H₅OCH₃", "anisole", "methoxybenzene"]], widths=[5, 5.5, 6.5]); N.shade_header()
N.example("Problem 11.1 – structures", ["2,5-Diethylphenol: benzene ring, OH at C-1, ethyl at C-2 and C-5.  Prop-2-en-1-ol: CH₂=CH–CH₂OH.  2-Methoxypropane: CH₃CH(OCH₃)CH₃.  Phenylmethanol: C₆H₅CH₂OH (benzyl alcohol)."], "see structures above")
N.h1("3. Preparation of Alcohols")
N.numbered(["<b>Hydrolysis of alkyl halides</b> with aqueous alkali or moist Ag₂O (Chapter 10): R–X + OH⁻ → R–OH + X⁻.",
            "<b>Acid-catalysed hydration of alkenes</b> (Markovnikov): the alkene adds H⁺ to give a carbocation (step 1), water attacks it (step 2), loss of H⁺ gives the alcohol (step 3). CH₃CH=CH₂ + H₂O/H⁺ → CH₃CH(OH)CH₃. (Via conc. H₂SO₄ the intermediate is alkyl hydrogen sulfate, hydrolysed by water.)",
            "<b>Hydroboration–oxidation</b> (anti-Markovnikov hydration): alkene + B₂H₆ (in THF) → trialkylborane R₃B; then H₂O₂ / OH⁻ → alcohol. Propene gives <b>propan-1-ol</b>; 1-methylcyclohexene gives the alcohol with OH on the less substituted carbon (<i>brain power</i>).",
            "<b>Reduction of carbonyl compounds:</b> aldehydes → primary alcohols and ketones → secondary alcohols with H₂/Ni (Pd) or LiAlH₄ then H₃O⁺. Carboxylic acids need the strong LiAlH₄ to give 1° alcohols; industrially the acid is first esterified, then the ester is hydrogenated: RCOOR′ + 2H₂ (Ni, Δ) → RCH₂OH + R′OH.",
            "<b>Grignard reagent</b> + carbonyl compound, then hydrolysis (H₃O⁺): HCHO → 1° alcohol; other aldehydes R′CHO → 2° alcohol; ketones → 3° alcohol (Table 11.4). Epoxide + RMgX, then H₃O⁺ → primary alcohol R–CH₂CH₂–OH (two carbons longer)."])
N.box("remember", "LiAlH₄ versus H₂/Ni", ["H₂/Ni reduces C=O <b>and</b> isolated C=C; LiAlH₄ reduces only C=O. So LiAlH₄ converts unsaturated aldehydes/ketones into <b>unsaturated alcohols</b>."])
N.example("Problem 11.2 – CH₃CH=CH–CH₂–CHO with (i) H₂/Ni and (ii) LiAlH₄ then H₃O⁺", ["H₂/Ni saturates both C=C and CHO; LiAlH₄ reduces only the aldehyde group."], "(i) CH₃CH₂CH₂CH₂CH₂OH (pentan-1-ol);  (ii) CH₃CH=CH–CH₂CH₂OH (pent-3-en-1-ol)")
N.h1("4. Preparation of Phenol")
N.numbered(["<b>Dow process (chlorobenzene):</b> C₆H₅Cl + NaOH (623 K, 300 atm) → C₆H₅ONa (sodium phenoxide); dilute HCl → phenol.",
            "<b>Cumene process (commercial method):</b> cumene (isopropylbenzene) + O₂ (air, Co-naphthenate, 423 K) → cumene hydroperoxide; dilute acid (H⁺, Δ) → <b>phenol + acetone</b> (valuable by-product). Cumene is itself made from benzene + propene.",
            "<b>From benzenesulfonic acid:</b> C₆H₅SO₃H + NaOH → C₆H₅SO₃Na; fuse with solid NaOH at 573 K → sodium phenoxide; dilute HCl → phenol.",
            "<b>From aniline:</b> C₆H₅NH₂ + NaNO₂/HCl (273 K) → benzenediazonium chloride; warm with water → phenol + N₂ + HCl (Chapter 13)."])
N.h1("5. Physical Properties of Alcohols and Phenols")
N.bullets(["<b>Hydrogen bonding.</b> The O–H bond is highly polar (O–H > N–H > C–H in polarity). Alcohol and phenol molecules associate through intermolecular O–H···O hydrogen bonds.",
           "<b>State:</b> lower alcohols are colourless toxic liquids with a characteristic odour; phenol is a colourless, toxic, low-melting solid (m.p. 41 °C, b.p. 182 °C) with carbolic odour.",
           "<b>Boiling point</b> rises with molar mass and falls with branching (butanols: n 118 °C, iso 108 °C, sec 99.5 °C, tert 83 °C – weaker van der Waals forces because the molecule is more compact; the primary isobutyl alcohol boils higher than secondary sec-butyl).",
           "<b>Solubility:</b> phenol and alcohols up to three carbons are soluble in water because they H-bond with it; solubility falls as the hydrocarbon part grows. Phenol dissolves 9.3 g in 100 g water."])
N.figure(fig["bp"], 15.5, "Branching lowers boiling point; hydrogen bonding makes alcohols boil far higher than ethers/alkanes of similar mass; o-nitrophenol is less soluble than p-nitrophenol.")
N.example("Problem 11.4 – solubility of o-nitrophenol 0.2 g and p-nitrophenol 1.7 g per 100 g water", ["o-Nitrophenol has strong <b>intramolecular</b> hydrogen bonding (OH···O of NO₂), so it has little attraction left for water molecules and is a volatile, sparingly soluble compound.", "p-Nitrophenol cannot do this; its OH and NO₂ form strong intermolecular hydrogen bonds with water."], "p-nitrophenol is more soluble")
N.h1("6. Chemical Properties of Alcohols and Phenols")
N.h2("6.1 Laboratory tests")
N.table([["Test", "Alcohol", "Phenol"], ["Litmus (aqueous solution)", "neutral", "turns blue litmus red (weak acid)"], ["NaHCO₃", "no reaction", "no reaction (too weak an acid)"], ["NaOH(aq)", "no reaction", "dissolves → sodium phenoxide; reprecipitated by HCl"], ["Sodium metal", "H₂↑ (alkoxide) – detects –OH", "H₂↑"], ["Neutral FeCl₃", "no colour", "deep violet / purple / green colour (ferric phenoxide), 3ArOH + FeCl₃ → (ArO)₃Fe + 3HCl"]], widths=[4.5, 6, 6.5]); N.shade_header()
N.box("remember", "Lucas test (1° / 2° / 3° alcohols)", ["Lucas reagent = conc. HCl + anhydrous ZnCl₂. The alcohol dissolves but the alkyl chloride formed does not, so the clear solution turns turbid.", "<b>3°</b> – turbidity immediately; <b>2°</b> – slowly (about 5 min); <b>1°</b> – only on heating."])
N.h2("6.2 Reactions involving the O–H bond")
N.para("<b>Acidity.</b> Alcohols are neutral in water; only a strong base or active metal (Na, K) removes H⁺: 2R–OH + 2Na → 2R–O⁻Na⁺ + H₂↑. Phenols are weakly acidic. Acid strength depends on the stability of the conjugate base:")
N.bullets(["<b>Alkoxide</b> R–O⁻ is destabilised by the +I effect of alkyl groups (no delocalisation); more alkyl groups – weaker acid: 3° < 2° < 1° < CH₃OH.",
           "<b>Phenoxide</b> is stabilised by resonance – the negative charge is delocalised into the ring (five resonance structures), so phenol ionises to a moderate extent.",
           "An electron-withdrawing group (–NO₂) in the ortho/para position stabilises the phenoxide further (six structures; charge on the electronegative nitro oxygens) and increases acidity; electron-releasing groups (–CH₃, –OCH₃) decrease it, while –Cl, being –I, increases it."])
N.figure(fig["acid"], 15, "Acid-strength order and the reason (stability of the conjugate base).")
N.example("Problem 11.5 – arrange in decreasing acid strength: ethanol, tert-butyl alcohol, phenol, p-nitrophenol", ["Phenols are more acidic than alcohols (resonance-stabilised conjugate bases).", "p-Nitrophenoxide has one more resonance structure than phenoxide, with the charge on electronegative O only.", "tert-Butoxide is destabilised by three +I groups, ethoxide by one."], "p-nitrophenol > phenol > ethanol > tert-butyl alcohol")
N.bullets(["<b>Esterification:</b> R–OH + R′COOH ⇌ R–O–CO–R′ + H₂O (conc. H₂SO₄; reversible – remove water to push forward). With acid anhydrides (H⁺ catalyst) or acid chlorides (in <b>pyridine</b>, which absorbs the HCl) the reaction is complete. Phenols form esters the same way.",
           "<b>Acetylation:</b> the CH₃CO– group is introduced to give acetyl derivatives; the number of acetyl groups taken up tells the number of –OH groups. Aspirin is the acetyl derivative of salicylic acid: salicylic acid + (CH₃CO)₂O → acetylsalicylic acid + CH₃COOH."])
N.h2("6.3 Reactions involving the C–O bond of alcohols")
N.bullets(["<b>With HX:</b> R–OH + HX → R–X + H₂O; reactivity 3° > 2° > 1° and HI > HBr > HCl (HCl needs anhydrous ZnCl₂).  With PCl₅ / PX₃ / SOCl₂ also gives alkyl halides (Chapter 10).",
           "<b>Dehydration to alkene:</b> conc. H₂SO₄ (443 K), H₃PO₄ or alumina. Mechanism: (1) fast protonation of –OH → R–OH₂⁺; (2) slow loss of water → carbocation; (3) fast loss of H⁺ → alkene. The more substituted alkene is major (Saytzeff). The order of ease: 3° > 2° > 1°."])
N.example("Problem 11.6 – butan-2-ol heated with conc. H₂SO₄", ["Dehydration follows the Saytzeff rule."], "but-2-ene (major) + but-1-ene (minor)")
N.example("Problem 11.7 – propan-1-ol to propan-2-ol", ["Dehydrate: CH₃CH₂CH₂OH → (Al₂O₃, 623 K) CH₃CH=CH₂.  Hydrate by Markovnikov addition: propene + conc. H₂SO₄, then H₂O."], "CH₃CH(OH)CH₃")
N.h2("6.4 Oxidation of alcohols")
N.bullets(["<b>1° alcohol:</b> with PCC (pyridinium chlorochromate) or CrO₃ → <b>aldehyde</b> (stops there); with KMnO₄, K₂Cr₂O₇ or HNO₃ → aldehyde → further oxidised to <b>carboxylic acid</b> of the same carbon number.",
           "<b>2° alcohol:</b> CrO₃ (or other oxidant) → <b>ketone</b> (R₂CHOH → R₂C=O).",
           "<b>3° alcohol:</b> resists oxidation; vigorous oxidation at high temperature breaks C–C bonds to give a mixture of acids with fewer carbons.",
           "<b>Over hot copper (573 K):</b> 1° → aldehyde, 2° → ketone (dehydrogenation), 3° → alkene (dehydration, e.g. (CH₃)₃COH → isobutene). This also distinguishes the three classes."])
N.example("Problem 11.8 – compound liberates H₂ with sodium and gives an aldehyde C₂H₄O with PCC", ["The aldehyde C₂H₄O is CH₃CHO, so the alcohol is ethanol CH₃CH₂OH."], "2CH₃CH₂OH + 2Na → 2CH₃CH₂ONa + H₂↑;  CH₃CH₂OH + [O] (PCC) → CH₃CHO + H₂O")
N.figure(fig["alcmap"], 15.5, "Summary of the reactions of an alcohol.")
N.h2("6.5 Reactions of phenol (electrophilic substitution and others)")
N.para("The –OH group is <b>ring-activating and ortho-/para-directing</b>, so phenol undergoes electrophilic substitution much more readily than benzene.")
N.bullets(["<b>Halogenation:</b> phenol + 3Br₂ (aq) → 2,4,6-tribromophenol (white ppt) + 3HBr. In a low-polarity solvent (CHCl₃, CS₂, low temperature) a mixture of o- and p-bromophenol is formed, p- major.",
           "<b>Nitration:</b> dilute HNO₃ (low temperature) → o- and p-nitrophenol; conc. HNO₃ / conc. H₂SO₄ → <b>2,4,6-trinitrophenol (picric acid)</b>.",
           "<b>Sulfonation:</b> conc. H₂SO₄ at 293 K → o-phenolsulfonic acid; at 373 K → p-phenolsulfonic acid.",
           "<b>Reimer–Tiemann reaction:</b> phenol + CHCl₃ + aq. NaOH, then H₃O⁺ → <b>salicylaldehyde</b> (o-hydroxybenzaldehyde) – via the intermediate –CHCl₂ product. With CCl₄ in place of CHCl₃ salicylic acid is formed.",
           "<b>Kolbe reaction:</b> sodium phenoxide + CO₂ (398 K, 6 atm), then H₃O⁺ → <b>salicylic acid</b> (o-hydroxybenzoic acid). Phenoxide is more reactive than phenol, so it can attack even the weak electrophile CO₂.",
           "<b>Oxidation:</b> CrO₃ or Na₂Cr₂O₇/H₂SO₄ → p-benzoquinone; in air phenol slowly darkens.",
           "<b>Hydrogenation:</b> phenol vapour + H₂ over Ni at 433 K → cyclohexanol.   <b>Reduction:</b> heating with zinc dust → benzene + ZnO."])
N.figure(fig["phenmap"], 15.5, "Summary of the reactions of phenol.")
N.h1("7. Ethers")
N.h2("7.1 Preparation")
N.bullets(["<b>Dehydration of alcohols:</b> 2C₂H₅OH (conc. H₂SO₄, <b>413 K</b>) → C₂H₅OC₂H₅ + H₂O, whereas at <b>443 K</b> ethene is formed. Gives symmetrical ethers from 1° alcohols; 2°/3° alcohols or higher temperature give alkenes. Mechanism: protonation of ROH; SN2 attack of a second alcohol molecule on the protonated one (slow); fast deprotonation.",
           "<b>Williamson synthesis:</b> R–X + R′O⁻Na⁺ → R–O–R′ + NaX (SN2, back-side attack of alkoxide/phenoxide). The alkyl halide must be <b>primary</b>; secondary and tertiary halides give alkenes by elimination. Aryl halides do not react. t-Butyl methyl ether is made from CH₃Br + sodium t-butoxide (not from t-butyl chloride + sodium methoxide)."])
N.example("Problem 11.9 – ethyl isopropyl ether does not form from sodium ethoxide + isopropyl chloride", ["Isopropyl chloride is secondary, so the strongly basic ethoxide brings about elimination: main product propene (+ ethanol + NaCl).", "Correct route: ethyl chloride (primary) + sodium isopropoxide."], "C₂H₅Cl + (CH₃)₂CHONa → C₂H₅–O–CH(CH₃)₂ + NaCl")
N.h2("7.2 Physical properties")
N.bullets(["CH₃OCH₃ and CH₃OC₂H₅ are gases; the rest are volatile, highly inflammable pleasant-smelling liquids. b.p.: CH₃OCH₃ 248 K, CH₃OC₂H₅ 284 K, C₂H₅OC₂H₅ 308 K.",
           "The C–O–C angle is 110°, not 180°, so the bond dipoles do not cancel – a small net dipole (diethyl ether 1.18 D). Ethers have no O–H, so b.p. is like an alkane of similar mass: n-heptane (M 100) 371 K, methyl n-pentyl ether (102) 373 K, but n-hexyl alcohol (102) 430 K.",
           "Ethers accept hydrogen bonds from water through O, so solubility is like alcohols of comparable mass (diethyl ether 7.5 g, n-butyl alcohol 9 g per 100 g water)."])
N.h2("7.3 Chemical properties")
N.bullets(["Ethers are neutral and unreactive to bases, cold dilute acids, oxidants, reductants and active metals. They dissolve in cold conc. H₂SO₄ forming <b>oxonium salts</b> [R₂OH]⁺HSO₄⁻ – this distinguishes ethers from alkanes (hydrocarbons).",
           "<b>Peroxide formation:</b> on long contact with air ethers form hydroperoxides (CH₃CH(OOH)OC₂H₅ from diethyl ether), which explode on heating – hence ethers are stored in air-tight <b>brown</b> bottles, and tested/removed before distillation.",
           "<b>Hydrolysis:</b> hot dilute H₂SO₄ under pressure: R–O–R′ + H₂O → R–OH + R′–OH (phenols for aryl alkyl ethers).",
           "<b>With PCl₅:</b> R–O–R′ + PCl₅ → R–Cl + R′–Cl + POCl₃.",
           "<b>With hot conc. HI or HBr (cleavage):</b> R–O–R + HX → R–X + R–OH; excess HX converts the alcohol into RX. HI > HBr > HCl. Mechanism: protonation to an oxonium ion, then SN2 attack of I⁻ on the <b>less substituted</b> carbon: CH₃OC₂H₅ + HI → CH₃I + C₂H₅OH. If one group is tertiary the cleavage is SN1: (CH₃)₃C–OCH₃ + HI → (CH₃)₃C–I + CH₃OH.",
           "<b>Aryl alkyl ethers</b> have a strong, short O–aryl bond (partial double bond by resonance), so HI cleaves the O–alkyl bond: anisole + HI (398 K) → phenol + CH₃I (never iodobenzene)."])
N.para("<b>Electrophilic substitution in aryl ethers:</b> the –OR group is ring-activating and o-/p-directing (+R effect). Anisole: bromination (Br₂ in acetic acid, no FeBr₃ needed) → p-bromoanisole (major) + o-; Friedel–Crafts alkylation (CH₃Cl/AlCl₃) → 4-methoxytoluene (major) + 2-; acylation (CH₃COCl/AlCl₃) → 4-methoxyacetophenone (major) + 2-; nitration (conc. HNO₃/H₂SO₄) → 4-nitroanisole (major) + 2-nitroanisole.")
N.h1("8. Uses")
N.bullets(["<b>Methanol</b> – solvent for paints and varnishes. <b>Ethanol</b> – antifreeze in car radiators, solvent.", "<b>Phenol</b> – phenol–formaldehyde resin (Bakelite); antiseptic in air fresheners, deodorants, mouthwash, calamine lotion, floor cleaners.", "<b>Diethyl ether</b> – formerly a general anaesthetic; solvent for Grignard reagents, fats, waxes, oils."])
N.h1("Exercise – Answers")
N.table([["Q", "Answer"], ["1", "i-D (ether < t-butyl alcohol < n-butyl alcohol: (2) < (3) < (1));  ii-D (hydroboration–oxidation, as the product has OH on the less substituted carbon – read from the printed figure);  iii-A (CH₃CH₂ONa is ionic);  iv-C ((CH₃)₃COH, tertiary);  v-B (resorcinol + Zn → benzene);  vi-C (phenol + CH₃I);  vii-B (p-cresol, the electron-releasing methyl group, is the least acidic);  viii-B (butane cannot H-bond with water);  ix-C (explosive peroxide);  x-A (oxonium salt)"],
         ["2", "i. propan-1-ol;  ii. 2-methylpropan-2-ol;  iii. butan-2-ol (CH₃CH(OH)CH₂CH₃, chiral);  iv. CO₂ (carbon dioxide)"],
         ["3 i–iii", "phenoxide is resonance-stabilised, ethoxide is destabilised by +I; p-nitrophenoxide has an extra resonance structure with the charge on nitro oxygen (section 6.2); phenol – acidic, turns FeCl₃ violet, brominates readily (o-/p-), solid; ethanol – neutral, no FeCl₃ colour, no bromination, liquid"],
         ["3 iv–vi", "a. NaOH, 623 K, 300 atm then HCl;  b. fuse with NaOH at 573 K (after NaOH neutralisation) then dilute HCl;  v. cumene + O₂ (Co-naphthenate) → hydroperoxide → dil. acid → phenol + acetone;  vi. sodium metal – ethanol evolves H₂, ethyl bromide does not"],
         ["4", "A = ethyl isopropyl ether CH₃CH₂–O–CH(CH₃)₂; excess HI gives C₂H₅I and (CH₃)₂CHI which hydrolyse to B = ethanol and C = propan-2-ol; oxidation: D = acetic acid (from B), E = acetone (from C)"],
         ["5", "a. CH₃CH₂CH(OCH₃)CH₂CH₂CH₃;  b. CH₂=CH–O–CH₃;  c. cyclohexane with OH and C₂H₅ on the same carbon;  d. CH₃CH(OH)CH₂CH₂CH₂OH;  e. cyclohexene ring with OH on C-1 and the double bond C-2=C-3"],
         ["6", "name the substituted alcohols/phenols using section 2 (alkanol rules; locants for –OH lowest; anisole = methoxybenzene)"]], widths=[2, 15]); N.shade_header()
N.h1("Quick Revision")
N.table([["Topic", "Key fact"], ["Preparation of alcohols", "hydration (Markovnikov), hydroboration (anti-Markovnikov), reduction of C=O, Grignard + C=O"], ["Phenol", "cumene process → phenol + acetone"], ["Acidity", "p-nitrophenol > phenol > ethanol > tert-butanol"], ["Tests", "Lucas (1°/2°/3°); neutral FeCl₃ violet (phenol); Na/H₂ (–OH)"], ["Oxidation", "1° → aldehyde (PCC) → acid; 2° → ketone; 3° resists"], ["Phenol reactions", "o/p substitution; Reimer–Tiemann (CHO); Kolbe (COOH)"], ["Ethers", "Williamson (1° halide); HI cleavage at less hindered C; peroxides"]], widths=[4.5, 12.5]); N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Hydroboration–oxidation of propene gives", ["propan-2-ol", "propan-1-ol", "propanal", "propane"], "b"), ("The commercial method of making phenol", ["Dow", "cumene", "Kolbe", "Reimer–Tiemann"], "b"), ("Most acidic", ["ethanol", "phenol", "p-nitrophenol", "p-cresol"], "c"), ("Lucas reagent gives turbidity immediately with", ["methanol", "propan-1-ol", "propan-2-ol", "2-methylpropan-2-ol"], "d"),
        ("Phenol + CHCl₃ + aq. NaOH gives", ["salicylic acid", "salicylaldehyde", "picric acid", "benzoic acid"], "b"), ("Alcohol that resists oxidation", ["ethanol", "propan-2-ol", "tert-butyl alcohol", "butan-2-ol"], "c"), ("Anisole + HI gives", ["iodobenzene + methanol", "phenol + iodomethane", "benzene", "toluene"], "b"), ("Williamson synthesis works best with", ["primary alkyl halide", "tertiary alkyl halide", "aryl halide", "vinyl halide"], "a"),
        ("Ethers are stored in brown bottles to avoid", ["peroxide formation", "evaporation", "hydrolysis", "polymerisation"], "a"), ("Phenol gives a coloured complex with", ["Tollens' reagent", "neutral FeCl₃", "Fehling's solution", "NaHCO₃"], "b")])
N.answer_key()
N.coverage(["Carbinol", "Hydroboration", "Dow", "Cumene", "Lucas", "Reimer", "Kolbe", "Williamson", "Saytzeff", "PCC", "Problem 11.1", "Problem 11.2", "Problem 11.4", "Problem 11.5", "Problem 11.6", "Problem 11.7", "Problem 11.8", "Problem 11.9", "Bakelite", "oxonium", "peroxide", "picric acid"])
out = os.path.join(ROOT, "NOTES", "C12_Ch11_Alcohols_Phenols_Ethers", "C12_Ch11_Alcohols_Phenols_Ethers_Notes.docx")
print(N.save(out, "Alcohols, Phenols and Ethers – Notes"))
