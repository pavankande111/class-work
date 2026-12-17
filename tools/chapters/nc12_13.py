"""Gurukul NOTES – Chemistry XII, Ch 13 Amines."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nc12_13_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
assert 350.8 > 329.3 > 310.5 and 414.4 > 390.3 > 350.8          # Table 13.3
assert 3.27 < 3.38 < 4.22 < 4.75 < 9.38                          # pKb: R2NH strongest, aromatic weakest
assert 4 * 12 + 11 + 14 == 73 and 3 * 12 + 9 + 14 == 59          # C4H11N M = 73
assert 8 == 4 + 4                                                # 8 isomers of C4H11N: 4 primary + 3 secondary + 1 tertiary
assert 4 + 3 + 1 == 8
assert 2 * 5 + 1 == 11 and 1 + 1 == 2                            # Hofmann: RCONH2 + Br2 + 4KOH -> RNH2 + 2KBr + K2CO3 + 2H2O; K: 4 = 2 + 2
assert 4 == 2 + 2 and 4 + 1 == 1 + 4                             # K balance; Br, O, H counted below
H_left, H_right = 2 + 4, 2 + 2 * 2                                 # amide NH2 (2) + 4 KOH (4)  ->  RNH2 (2) + 2 H2O (4)
assert H_left == H_right

N = Notes("CHEMISTRY", "Ch13", class_label="12")
N.title("Chapter 13 : Amines", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Classification (1°, 2°, 3°; aliphatic/aromatic) and nomenclature; isomers of C₄H₁₁N",
      "Preparation: ammonolysis, reduction of nitro compounds / nitriles / amides, Gabriel phthalimide, Hofmann bromamide",
      "Physical properties; basicity of aliphatic and aromatic amines (pKb); reactions – alkylation, acylation, carbylamine, HNO₂, Hinsberg, electrophilic substitution; diazonium salts (Sandmeyer, coupling)"])
N.h1("1. Classification")
N.para("Amines are nitrogen compounds with <b>basic</b> character – derivatives of ammonia in which one, two or three hydrogens are replaced by alkyl/aryl groups. They occur in proteins, vitamins, hormones and alkaloids like nicotine.")
N.figure(fig["classify"], 15.5, "Classification of amines by the number of alkyl/aryl groups on nitrogen.")
N.bullets(["<b>Primary (1°)</b> R–NH₂ (functional group amino –NH₂); <b>secondary (2°)</b> R₂NH (imino >NH); <b>tertiary (3°)</b> R₃N (tertiary nitrogen).",
           "2° and 3° amines are <b>simple</b> (symmetrical – same groups, e.g. (C₂H₅)₂NH) or <b>mixed</b> (unsymmetrical, e.g. C₂H₅NHCH₃).",
           "<b>Aliphatic</b> (all alkyl) or <b>aromatic</b> (aryl on N: C₆H₅NH₂, C₆H₅NHCH₃).",
           "Unlike alcohols/halides (1°, 2°, 3° by the carbon), amines are classified by the number of groups on N: isopropylamine (CH₃)₂CHNH₂ is a 1° amine."])
N.para("<i>Use your brain power:</i> (C₂H₅)₂NH – simple 2° aliphatic; (CH₃)₃N – simple 3° aliphatic; C₂H₅NHCH₃ – mixed 2° aliphatic; C₆H₅NH₂ – 1° aromatic; (CH₃)₂CHNH₂ and (CH₃)₃CNH₂ – 1° aliphatic; C₆H₅N(CH₃)₂ – 3° aromatic (N,N-dimethylaniline); C₆H₅NHC₆H₅ – simple 2° aromatic.")
N.h1("2. Nomenclature")
N.bullets(["<b>Common:</b> alkyl group names + <b>amine</b>, written as one word (alphabetical for mixed; di-, tri- for identical groups): ethylamine, ethylmethylamine, trimethylamine. C₆H₅NH₂ = aniline.",
           "<b>IUPAC:</b> 1° amines: alkane – 'e' + <b>amine</b> (alkanamine) with locant: propan-2-amine; diamines keep the 'e': ethane-1,2-diamine, hexane-1,6-diamine. 2° and 3° amines are <b>N-substituted</b> derivatives of the 1° amine with the longest chain as parent: CH₃NHCH₃ = N-methylmethanamine; (CH₃)₃N = N,N-dimethylmethanamine; C₂H₅N(CH₃)C₃H₇ = N-ethyl-N-methylpropan-1-amine; arylamines: benzenamine (aniline)."])
N.table([["Structure", "Common name", "IUPAC name"], ["CH₃NH₂", "methylamine", "methanamine"], ["CH₃CH₂CH₂NH₂", "n-propylamine", "propan-1-amine"], ["(CH₃)₂CHNH₂", "isopropylamine", "propan-2-amine"], ["H₂NCH₂CH₂NH₂", "ethylenediamine", "ethane-1,2-diamine"], ["CH₂=CHCH₂NH₂", "allylamine", "prop-2-en-1-amine"], ["C₆H₅NH₂", "aniline", "benzenamine / aniline"], ["p-CH₃C₆H₄NH₂", "p-toluidine", "4-methylaniline"], ["C₆H₅CH₂NH₂", "benzylamine", "phenylmethanamine"], ["C₆H₁₁NH₂", "cyclohexylamine", "cyclohexanamine"], ["CH₃NHCH₃", "dimethylamine", "N-methylmethanamine"], ["C₆H₅NHC₆H₅", "diphenylamine", "N-phenylbenzenamine"], ["(CH₃)₃N", "trimethylamine", "N,N-dimethylmethanamine"], ["C₆H₅N(CH₃)₂", "N,N-dimethylaniline", "N,N-dimethylbenzenamine"]], widths=[5, 5.5, 6.5]); N.shade_header()
N.para("<i>Try this:</i> the eight isomeric amines of C₄H₁₁N – primary: butan-1-amine, butan-2-amine, 2-methylpropan-1-amine, 2-methylpropan-2-amine; secondary: N-methylpropan-1-amine, N-methylpropan-2-amine, N-ethylethanamine (diethylamine); tertiary: N,N-dimethylethanamine.")
N.h1("3. Preparation of Amines")
N.h2("3.1 Ammonolysis of alkyl halides")
N.para("R–X + NH₃ (alc., excess, sealed tube, 373 K) → R–NH₂ + HX (nucleophilic substitution; reactivity RI > RBr > RCl). The 1° amine formed is a stronger nucleophile than NH₃, so it reacts further with R–X to give 2°, 3° amines and finally the quaternary ammonium salt – hence a large excess of NH₃ is used, and the method still gives mixtures (not suitable as a pure 1° amine synthesis). Tertiary halides give alkene by elimination (tert-butyl bromide → isobutylene).")
N.para("<i>Use your brain power:</i> C₂H₅I + NH₃ → C₂H₅NH₂ + HI; benzyl chloride + NH₃ → benzylamine, then with 2 mol CH₃I → C₆H₅CH₂N(CH₃)₂ (N,N-dimethylbenzylamine).")
N.h2("3.2 Reduction methods")
N.bullets(["<b>Nitro compounds</b> (aliphatic or aromatic): R–NO₂ + 6[H] → R–NH₂ + 2H₂O with Sn/HCl, Fe/HCl or Zn/HCl, catalytic H₂ (Ni, Pt, Pd) or LiAlH₄. Nitrobenzene + Sn/conc. HCl → aniline.",
           "<b>Nitriles (Mendius reduction):</b> R–C≡N + 4[H] (Na / C₂H₅OH or LiAlH₄) → R–CH₂NH₂. The product has <b>one more carbon</b> than the starting alkyl halide (step-up).",
           "<b>Amides:</b> RCONH₂ + 4[H] (LiAlH₄ in ether, or Na/C₂H₅OH) → RCH₂NH₂ + H₂O (same number of carbons)."])
N.example("Problem 13.1 (a) – convert methyl bromide into ethylamine; comment on the number of carbons", ["CH₃Br + KCN → CH₃CN + KBr (nucleophilic substitution, C attacks)", "CH₃CN + 4[H] (Na/C₂H₅OH) → CH₃CH₂NH₂", "The starting compound has 1 carbon, the product 2."], "A <b>step-up</b> conversion (carbon chain lengthened)")
N.para("<i>Use your brain power:</i> (i) CH₃I + KCN → A = CH₃CN → Na/C₂H₅OH → B = CH₃CH₂NH₂; (ii) CH₃Br + AgNO₂ → A = CH₃NO₂ → Sn/HCl → B = CH₃NH₂; (iii) C₂H₅I + AgCN → A = C₂H₅NC (isocyanide) → Na/C₂H₅OH → B = C₂H₅NHCH₃ (N-methylethanamine).")
N.h2("3.3 Gabriel phthalimide synthesis (pure 1° aliphatic amines)")
N.numbered(["Phthalimide + alcoholic KOH → potassium phthalimide (the N–H is acidic).", "Potassium phthalimide + R–X → N-alkylphthalimide + KX (SN2).", "Alkaline hydrolysis (NaOH(aq)) of N-alkylphthalimide → sodium phthalate + R–NH₂ (1° amine)."])
N.para("Aromatic amines cannot be made this way because aryl halides do not undergo nucleophilic substitution with the phthalimide anion.")
N.h2("3.4 Hofmann bromamide (hypobromite) degradation")
N.para("<b>RCONH₂ + Br₂ + 4KOH(aq) → R–NH₂ + 2KBr + K₂CO₃ + 2H₂O</b> (warm). The primary amine contains <b>one carbon less</b> than the amide (the –CO– group is lost as carbonate) – a <b>step-down</b> reaction. CH₃CONH₂ → CH₃NH₂; C₆H₅CONH₂ → C₆H₅NH₂.")
N.para("<i>Use your brain power:</i> methyl chloride to ethylamine – KCN then Na/C₂H₅OH; benzamide to aniline – Br₂/KOH (Hofmann); benzamide to benzylamine – LiAlH₄; 1,4-dichlorobutane to hexane-1,6-diamine – 2KCN, then reduce with Na/C₂H₅OH.")
N.figure(fig["prep"], 15.5, "Summary of methods of preparing primary amines.")
N.h1("4. Physical Properties")
N.bullets(["The N–H bond is polar (N 3.0, H 2.1), so 1° and 2° amines form intermolecular N–H···N hydrogen bonds (stronger in 1°, which have two N–H); 3° amines have no N–H and show only dipole–dipole attraction. <b>b.p.: 1° > 2° > 3°</b> for isomers: n-butylamine 350.8 K > diethylamine 329.3 K > ethyldimethylamine 310.5 K (M = 73).",
           "Order of b.p. for comparable molar mass: <b>alkane < amine < alcohol < carboxylic acid</b> (N–H is less polar than O–H): 2-methylbutane 300.8 K, tert-butylamine 318 K, n-butanol 390.3 K, propionic acid 414.4 K.",
           "Lower aliphatic amines are gases with a fishy odour; middle members liquids; higher ones solids. Aniline is a colourless liquid that darkens on air oxidation.",
           "Lower amines dissolve in water (H-bond with water); solubility falls with the size of the alkyl group. Aromatic and higher aliphatic amines are insoluble. Solubility order for similar mass: alcohols > amines > alkanes."])
N.para("<i>Use your brain power:</i> (a) b.p.: C₂H₅OH (351 K) > C₂H₅NH₂ (289 K) > (CH₃)₂NH (280 K); (b) solubility in water: C₆H₅NH₂ < C₃H₇NH₂ < C₂H₅NH₂.")
N.h1("5. Basicity of Amines")
N.para("The lone pair on nitrogen makes amines <b>Lewis bases</b> (Me₃N donates to BF₃) and <b>Brønsted bases</b>: R₃N + H₂O ⇌ R₃NH⁺ + OH⁻. The stronger the base, the larger Kb and the smaller pKb; the more stable the conjugate acid, the stronger the base.")
N.figure(fig["basic"], 15.5, "Basic strength (pKb, Table 13.4) and boiling points (Table 13.3) of amines.")
N.h2("5.1 Aliphatic amines")
N.para("Observed order of basic strength in aqueous solution: <b>R₂NH > R₃N ~ RNH₂ > NH₃</b> – secondary amines are strongest (pKb: (CH₃)₂NH 3.27, CH₃NH₂ 3.38, (CH₃)₃N 4.22, NH₃ 4.75; (C₂H₅)₂NH 3.00, (C₂H₅)₃N 3.25). Two effects act on the conjugate ion:")
N.bullets(["<b>+I effect:</b> each alkyl group releases electrons and stabilises R–NH₃⁺, R₂NH₂⁺, R₃NH⁺ – expected order NH₃ < RNH₂ < R₂NH < R₃N (this is the order in the gas phase).",
           "<b>Solvation:</b> water stabilises the ammonium ion by H-bonding through the N⁺–H hydrogens; their number falls from 4 in NH₄⁺ to 1 in R₃NH⁺, so solvation stabilisation decreases NH₄⁺ > RNH₃⁺ > R₂NH₂⁺ > R₃NH⁺."])
N.para("The two effects oppose; the net result is that the +I effect wins from NH₃ to R₂NH, but for the 3° amine the poor solvation of R₃NH⁺ makes it weaker than the 2° amine. <i>Use your brain power:</i> CH₃NH₂ < (CH₃)₂NH; (C₂H₅)₂NH > (C₂H₅)₃N; (CH₃)₂CHNH₂ > NH₃.")
N.h2("5.2 Aromatic amines")
N.para("Arylamines are <b>weaker bases than ammonia and aliphatic amines</b> (aniline pKb 9.38; N-methylaniline 9.30; N,N-dimethylaniline 8.92). The nitrogen lone pair is conjugated with the ring (five resonance structures of aniline, with negative charge on the ortho/para carbons) and is less available for protonation. The anilinium ion C₆H₅NH₃⁺ has no lone pair on N and only two resonance structures (the Kekulé forms), so it is much less stabilised – the equilibrium lies to the left. Decreasing basic strength: (CH₃)₂NH > CH₃NH₂ > NH₃ > C₆H₅NH₂.")
N.box("remember", "Electron-withdrawing groups", ["Substituents like –NO₂ on the ring lower basicity further (p-nitroaniline is much weaker than aniline); electron-donating groups (–CH₃, –OCH₃) raise it slightly."])
N.h1("6. Chemical Properties")
N.h2("6.1 Laboratory tests")
N.bullets(["<b>As a base:</b> aqueous solutions of soluble amines turn red litmus blue. A water-insoluble amine dissolves in dilute HCl (forming a soluble substituted ammonium chloride R₃NH⁺Cl⁻) and is regenerated with excess NaOH.",
           "<b>Orange-dye (diazotisation) test for aromatic 1° amines:</b> amine + conc. HCl + NaNO₂ at 0 °C → diazonium salt; add to alkaline β-naphthol → <b>orange-red azo dye</b>.",
           "<b>Carbylamine test</b> for 1° amines (aliphatic and aromatic) – foul smell of isocyanide (6.5)."])
N.h2("6.2 Alkylation – Hofmann's exhaustive alkylation")
N.para("1° amine + excess R–X → 2° amine → 3° amine → <b>quaternary ammonium salt</b> R₄N⁺X⁻ (crystalline solid; in the presence of mild NaHCO₃ to neutralise HX). With CH₃I it is exhaustive methylation: CH₃NH₂ + 3CH₃I → (CH₃)₄N⁺I⁻ + 3HI. A 1°, 2°, 3° amine consumes 3, 2, 1 mol of alkyl halide to reach the quaternary salt. <i>Use your brain power:</i> C₂H₅NH₂ + excess C₂H₅I → (C₂H₅)₄N⁺I⁻; (C₂H₅)₂NH + excess CH₃I → (C₂H₅)₂N⁺(CH₃)₂ I⁻; aniline + excess CH₃I → C₆H₅N⁺(CH₃)₃ I⁻.")
N.para("<b>Hofmann elimination:</b> quaternary ammonium halide + moist Ag₂O (AgOH) → quaternary ammonium hydroxide (strongly basic, like NaOH); strong heating → β-elimination to an alkene + tertiary amine. The <b>least substituted alkene</b> is the major product (opposite of Saytzeff): N,N,N-triethylpropylammonium hydroxide → ethene + N,N-diethylpropan-1-amine. (CH₃CH₂N⁺(CH₃)₃ I⁻ + Ag₂O/H₂O, Δ → ethene + trimethylamine + H₂O.) Acetylcholine, the neurotransmitter, and cationic detergents are quaternary ammonium compounds.")
N.h2("6.3 Acylation")
N.para("1° and 2° amines (they have a replaceable H on N) react with acid chlorides or anhydrides in the presence of a base (pyridine, which neutralises HCl) to give <b>amides</b> (N-substituted): C₂H₅NH₂ + CH₃COCl → C₂H₅NHCOCH₃ (N-ethylethanamide) + HCl; N-methylaniline + CH₃COCl → N-methyl-N-phenylethanamide. Amides are less basic than amines. 3° amines have no N–H and do not react (CH₃NH₂ + PhCOCl → N-methylbenzamide; (CH₃)₃N + PhCOCl → no reaction).")
N.h2("6.4 Carbylamine reaction")
N.para("Aliphatic or aromatic <b>primary</b> amine + CHCl₃ + 3KOH (alcoholic, heat) → R–N≡C (isocyanide, <b>foul smell</b>) + 3KCl + 3H₂O. 2° and 3° amines do not respond. Aniline: C₆H₅NH₂ + CHCl₃ + 3KOH → C₆H₅NC + 3KCl + 3H₂O.")
N.h2("6.5 Reaction with nitrous acid (HNO₂ is made in situ: NaNO₂ + HCl, 273–278 K)")
N.bullets(["<b>Aliphatic 1° amine</b> → unstable alkyldiazonium chloride → alcohol + N₂↑ + HCl: R–NH₂ + HNO₂ → R–OH + N₂ + H₂O.",
           "<b>Aromatic 1° amine</b> → <b>benzenediazonium chloride</b>, stable at 273 K: C₆H₅NH₂ + NaNO₂ + 2HCl → C₆H₅N₂⁺Cl⁻ + NaCl + 2H₂O (<b>diazotisation</b>). The aryldiazonium ion is resonance stabilised."])
N.h1("7. Reactions of Arene Diazonium Salts")
N.h2("7.1 Replacement of the diazo group (–N₂⁺ is an excellent leaving group; N₂ escapes)")
N.table([["Name / reagent", "Product"], ["Sandmeyer: CuCl / HCl; CuBr / HBr; CuCN / KCN (good yield)", "Ar–Cl, Ar–Br, Ar–CN"], ["Gattermann: Cu powder / HCl or HBr", "Ar–Cl, Ar–Br"], ["KI", "Ar–I (iodoarene)"], ["HBF₄ → ArN₂⁺BF₄⁻ (ppt), then heat", "Ar–F + N₂ + BF₃"], ["aq. NaNO₂ / Cu, heat (from the fluoroborate)", "Ar–NO₂"], ["H₃PO₂ + H₂O (mild reduction) or C₂H₅OH", "Ar–H (Ar–H + N₂ + H₃PO₃; ethanol gives CH₃CHO)"], ["H₂O, 283 K", "Ar–OH (phenol)"]], widths=[9.5, 7.5]); N.shade_header()
N.h2("7.2 Coupling reactions (the diazo group is retained)")
N.para("An aryldiazonium ion is a weak electrophile and attacks activated rings (phenols, arylamines) – electrophilic aromatic substitution, usually at the <b>para</b> position – giving brightly coloured <b>azo compounds</b> Ar–N=N–Ar′ (extended conjugation) that are used as dyes. Benzenediazonium chloride + phenol (mild alkaline) → <b>p-hydroxyazobenzene</b> (orange); + aniline (mild alkaline) → <b>p-aminoazobenzene</b> (yellow); + β-naphthol (NaOH) → orange-red dye (test for 1° aromatic amines). Methyl orange (an acid–base indicator) is an azo dye.")
N.figure(fig["diazo"], 15.5, "Reactions of benzenediazonium chloride.")
N.h1("8. Hinsberg's Test")
N.para("Benzenesulfonyl chloride C₆H₅SO₂Cl (Hinsberg's reagent) distinguishes the three types of amine:")
N.table([["Amine", "Product with C₆H₅SO₂Cl", "In aqueous NaOH"], ["1° (C₂H₅NH₂)", "N-ethylbenzenesulfonamide C₆H₅SO₂NHC₂H₅ – the remaining N–H is acidic", "<b>dissolves</b> (forms sodium salt)"], ["2° ((C₂H₅)₂NH)", "N,N-diethylbenzenesulfonamide – no H on N", "insoluble"], ["3° ((CH₃)₃N)", "no reaction (no N–H)", "–"]], widths=[3.5, 8.5, 5]); N.shade_header()
N.para("<i>Use your brain power:</i> methylamine – its sulfonamide dissolves in NaOH; dimethylamine – the sulfonamide forms but stays insoluble; trimethylamine – no reaction.")
N.h1("9. Electrophilic Substitution in Aromatic Amines")
N.para("–NH₂ is a powerful ring-activating, ortho-/para-directing group, so aniline substitutes readily.")
N.bullets(["<b>Bromination:</b> aniline + bromine water (room temperature) → <b>2,4,6-tribromoaniline</b> (white ppt) + 3HBr – cannot be stopped at mono-bromination.",
           "<b>Nitration:</b> direct nitration with conc. HNO₃ + conc. H₂SO₄ (288 K) gives a mixture (p 51 %, m 47 %, o 2 %), because in the strongly acidic medium –NH₂ is protonated to the meta-directing, deactivating –NH₃⁺ (anilinium) group. To get p-nitroaniline <b>protect –NH₂ by acetylation</b> (acetic anhydride/pyridine → acetanilide), nitrate, then hydrolyse (H⁺).",
           "<b>Sulfonation:</b> aniline + conc. H₂SO₄ → anilinium hydrogensulfate; heat at 453–473 K → <b>sulfanilic acid</b> (p-aminobenzenesulfonic acid), which exists as the dipolar <b>zwitter ion</b> H₃N⁺–C₆H₄–SO₃⁻.",
           "<b>Friedel–Crafts</b> reaction fails: –NH₂ (a Lewis base) forms a salt with the Lewis acid AlCl₃ and the ring becomes deactivated."])
N.example("Problem 13.1 (b) – prepare p-bromoaniline from aniline", ["Direct bromination gives 2,4,6-tribromoaniline because –NH₂ lone-pair resonance strongly activates the ring.", "Acetylate: aniline + (CH₃CO)₂O/CH₃COCl, base → acetanilide (the N lone pair is now shared with C=O, so the activation is reduced).", "Brominate: Br₂ in acetic acid → p-bromoacetanilide (para, steric hindrance blocks ortho).", "Hydrolyse (H⁺ or OH⁻) → p-bromoaniline."], "aniline → acetanilide → p-bromoacetanilide → p-bromoaniline")
N.para("<i>Note:</i> the book numbers two different problems \"Problem 13.1\"; they are labelled (a) and (b) here.")
N.h1("Exercise – Answers")
N.table([["Q", "Answer"], ["1", "i-c (sp³);  ii-c (1° amine);  iii-a (n-butylamine – straight chain, most H-bonding);  iv-d (dimethylamine);  v-a (primary amine);  vi-a (primary);  vii-c ((C₂H₅)₃N);  viii-a (ethylamine's sulfonamide dissolves in NaOH);  ix-d (CH₃CH₂OH – the ethanamine formed gives ethyl diazonium chloride, which hydrolyses to ethanol);  x-b (p-hydroxyazobenzene)"],
         ["2 i–iv", "i. p-CH₃C₆H₄SO₂Cl + (C₂H₅)₂NH → p-CH₃C₆H₄SO₂N(C₂H₅)₂ + HCl;  ii. 2 mol of CH₃Br;  iii. propanamide CH₃CH₂CONH₂ (one carbon more than the amine);  iv. gas phase (only +I effect): R₃N > R₂NH > RNH₂ > NH₃"],
         ["2 v–x", "v. +I effect of the alkyl group stabilises R–NH₃⁺ (and the lone pair is more available);  vi. aniline;  vii. phenylmethanamine;  viii. trimethylamine < ethylmethylamine < n-propylamine;  ix. 2(C₂H₅)₂NH + H₂SO₄ → [(C₂H₅)₂NH₂]₂SO₄ (diethylammonium sulfate);  x. cyclohexylamine < aniline < 4-nitroaniline (increasing pKb)"],
         ["3 i–iii", "i. A = C₆H₅CH₂CN, B = C₆H₅CH₂CH₂NH₂;  ii. section 5;  iii. diazotisation: C₆H₅NH₂ + NaNO₂ + 2HCl (273–278 K) → C₆H₅N₂⁺Cl⁻ + NaCl + 2H₂O"],
         ["3 iv–vi", "iv. CH₃COOH + NH₃ → CH₃COONH₄ → (Δ) CH₃CONH₂ → Br₂/KOH → CH₃NH₂;  v. coupling (7.2);  vi. Gabriel (3.3)"],
         ["3 vii–xi", "vii. carbylamine (6.4);  viii. (i) CH₃NH₂ + HNO₂ → CH₃OH → PCl₅ or SOCl₂ → CH₃Cl → KCN → CH₃CN → Na/C₂H₅OH → C₂H₅NH₂;  (ii) aniline → acetanilide → Br₂ → hydrolysis → p-bromoaniline;  ix. a. C₆H₅N₂⁺Cl⁻ + C₂H₅OH → C₆H₆ + CH₃CHO + N₂ + HCl;  b. 2,4,6-tribromoaniline;  x. ammonolysis (3.1);  xi. C₂H₅NH₂ + HNO₂ → C₂H₅OH → [O] CH₃COOH → NH₃, Δ → CH₃CONH₂ → Br₂/KOH → CH₃NH₂"],
         ["4", "i. a. N-ethyl-N-methylpropan-1-amine;  b. 3,3-dimethylbutan-1-amine;  c. N-ethylpropan-2-amine;  iii-a. hexane-1,6-diamine;  iv. a. CH₃CN + 4[H] (Na/C₂H₅OH); b. CH₃CH₂NO₂ + 6[H] (Sn/HCl); c. CH₃CH₂CONH₂ + Br₂ + 4KOH (Hofmann);  v. (CH₃CO)₂O: ethylamine and diethylamine are acetylated (N-ethylethanamide, N,N-diethylethanamide), triethylamine does not react;  vii. Hinsberg (section 8);  viii. a. aniline → acetanilide → HNO₃/H₂SO₄ → hydrolysis → p-nitroaniline;  b. aniline + conc. H₂SO₄, 453–473 K → sulfanilic acid"]], widths=[2, 15]); N.shade_header()
N.h1("Quick Revision")
N.table([["Topic", "Key fact"], ["Step down", "Hofmann bromamide: RCONH₂ → RNH₂ (one C less)"], ["Step up", "RX → RCN → RCH₂NH₂ (Mendius)"], ["Pure 1° amine", "Gabriel phthalimide (not for aromatic)"], ["Basicity (aq.)", "R₂NH > RNH₂ > R₃N > NH₃ > ArNH₂"], ["b.p.", "1° > 2° > 3° (H-bonding)"], ["Tests", "carbylamine (1°); Hinsberg (1°, 2°, 3°); diazotisation/β-naphthol (aromatic 1°)"], ["Diazonium salts", "Sandmeyer (Cl, Br, CN), KI, HBF₄ (F), H₃PO₂ (H), H₂O (OH), coupling (azo dyes)"], ["Aniline", "o/p-directing; protect by acetylation; no Friedel–Crafts"]], widths=[4, 13]); N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Hofmann bromamide degradation of CH₃CONH₂ gives", ["CH₃CH₂NH₂", "CH₃NH₂", "CH₃COOH", "CH₃CN"], "b"), ("Strongest base in aqueous solution", ["NH₃", "CH₃NH₂", "(CH₃)₂NH", "C₆H₅NH₂"], "c"), ("Carbylamine test is given by", ["1° amine", "2° amine", "3° amine", "quaternary salt"], "a"), ("Benzenediazonium chloride + phenol (alkaline) gives", ["azo dye", "aniline", "chlorobenzene", "benzene"], "a"),
        ("Gabriel synthesis gives", ["1° amines", "2° amines", "3° amines", "aromatic amines"], "a"), ("Sulfonamide of a primary amine is soluble in NaOH because", ["it is ionic", "N–H is acidic", "it has –OH", "it is basic"], "b"), ("Ar–N₂⁺Cl⁻ + H₃PO₂ gives", ["Ar–OH", "Ar–H", "Ar–Cl", "Ar–NO₂"], "b"), ("Aniline + Br₂ water gives", ["o-bromoaniline", "p-bromoaniline", "2,4,6-tribromoaniline", "m-bromoaniline"], "c"),
        ("Highest boiling point among isomers", ["(CH₃)₃N", "C₂H₅NHCH₃", "n-C₃H₇NH₂", "all same"], "c"), ("Amine that cannot be acetylated", ["CH₃NH₂", "(CH₃)₂NH", "(CH₃)₃N", "C₆H₅NH₂"], "c")])
N.answer_key()
N.coverage(["Gabriel", "Hofmann", "Mendius", "carbylamine", "Hinsberg", "Sandmeyer", "Gattermann", "diazotisation", "zwitter", "Problem 13.1", "exhaustive", "ammonolysis", "quaternary", "acetylation", "azo", "sulfanilic", "step down", "step-up"])
out = os.path.join(ROOT, "NOTES", "C12_Ch13_Amines", "C12_Ch13_Amines_Notes.docx")
print(N.save(out, "Amines – Notes"))
