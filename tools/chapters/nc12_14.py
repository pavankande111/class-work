"""Gurukul NOTES – Chemistry XII, Ch 14 Biomolecules."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nc12_14_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
assert (174 - 90) / 42 == 2                       # Problem 14.1: acetylation, each OH adds 42 u
assert 2 ** 4 == 16 and 2 ** 3 == 8               # aldohexose 4 chiral C ; ketohexose 3
assert 6 * 12 + 12 + 6 * 16 == 180 and 342 - 18 == 324 and 12 * 12 + 22 + 11 * 16 == 342   # glucose, sucrose
assert 342 + 18 == 180 + 180                      # sucrose hydrolysis mass balance
# invert sugar: (+52.7 + -92.4)/2 = -19.85  (negative)
assert (52.7 + (-92.4)) / 2 < 0 and 66.5 > 0
# Problem 14.6 complementary strand
comp = {"A": "T", "T": "A", "C": "G", "G": "C"}
def rc(s): return "".join(comp[c] for c in s)[::-1]            # 5'->3' of the complement
assert "".join(comp[c] for c in "ACGTAC") == "TGCATG"           # written 3'->5'
a, b = "CGTTTAAG", "CCGGTTAATACGGC"
assert "".join(comp[c] for c in a) == "GCAAATTC" and "".join(comp[c] for c in b) == "GGCCAATTATGCCG"
assert 3 ** 2 == 9 and 3 * 2 == 6                 # 3 amino acids -> 6 dipeptides (3x2), 9 incl. repeats
assert 2 * 2 == 4 and 2 + 3 == 5                  # H-bonds in AT/GC

N = Notes("CHEMISTRY", "Ch14", class_label="12")
N.title("Chapter 14 : Biomolecules", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Carbohydrates: classification, structure of glucose (open chain, evidence, Fischer, D/L, Haworth α/β), fructose, sucrose, maltose, lactose, starch, cellulose, glycogen",
      "Proteins: α-amino acids, zwitter ion, peptide bond, four levels of structure, denaturation, enzymes (lock-and-key)",
      "Nucleic acids: nucleotide, DNA/RNA, phosphodiester backbone, Watson–Crick double helix, complementary strands"])
N.h1("1. Introduction")
N.para("Living organisms are built from and run by large organic molecules – <b>carbohydrates, proteins, nucleic acids</b> (and lipids). These are polymers of small units (monosaccharides, amino acids, nucleotides) and are called <b>biomolecules</b>. They supply energy, form body structure and carry genetic information.")
N.h1("2. Carbohydrates")
N.para("Carbohydrates are <b>polyhydroxy aldehydes or ketones, or compounds that give them on hydrolysis</b>. Many have the general formula Cₓ(H₂O)ᵧ (hence 'hydrates of carbon'; glucose C₆H₁₂O₆), but the formula is not a definition (rhamnose C₆H₁₂O₅ is a sugar, acetic acid C₂H₄O₂ is not). <i>Sakkharon</i> (Greek) = sugar; the sweet ones are 'sugars'.")
N.h2("2.1 Classification")
N.figure(fig["classify"], 15.5, "Classification of carbohydrates by the number of sugar units.")
N.bullets(["<b>Monosaccharides</b> cannot be hydrolysed further. Named <b>aldose</b> (–CHO) or <b>ketose</b> (>C=O) with the number of carbons: aldohexose (glucose), ketohexose (fructose), aldopentose (ribose).",
           "<b>Oligosaccharides</b> give 2–10 monosaccharide units on hydrolysis: disaccharides (sucrose, maltose, lactose), trisaccharide (raffinose), tetrasaccharide (stachyose).",
           "<b>Polysaccharides</b> give a large number of units: starch, glycogen, cellulose."])
N.h2("2.2 Glucose – occurrence, preparation")
N.bullets(["Present in sweet fruits, honey, blood (~0.1 %); also called <b>dextrose</b> (dextrorotatory).",
           "<b>From sucrose:</b> C₁₂H₂₂O₁₁ + H₂O →(dil. acid) C₆H₁₂O₆ (glucose) + C₆H₁₂O₆ (fructose); glucose is separated from fructose with ethanol.",
           "<b>Commercially from starch:</b> (C₆H₁₀O₅)ₙ + nH₂O →(dil. H₂SO₄, 393 K, 2–3 atm) nC₆H₁₂O₆."])
N.h2("2.3 Structure of glucose – the evidence")
N.table([["Observation", "Conclusion"],
         ["Elemental analysis and molar mass 180", "Molecular formula C₆H₁₂O₆"],
         ["Prolonged heating with HI gives n-hexane", "All six carbons are in a <b>straight chain</b>"],
         ["Forms an oxime with NH₂OH and a cyanohydrin with HCN", "Contains a carbonyl group (C=O)"],
         ["Oxidised by mild Br₂/H₂O to gluconic acid (six C) ; Tollens and Fehling tests positive", "The carbonyl is an <b>aldehyde</b> (–CHO), at one end of the chain"],
         ["Acetylation gives a <b>pentaacetate</b>", "Five –OH groups, on five different carbons"],
         ["Oxidation with HNO₃ gives saccharic acid (dicarboxylic); gluconic acid also gives saccharic acid", "The sixth carbon is a <b>primary alcohol</b> –CH₂OH"]], widths=[8.5, 8.5]); N.shade_header()
N.para("Hence glucose is <b>pentahydroxyhexanal</b>: CHO–(CHOH)₄–CH₂OH.")
N.example("Problem 14.1 – an alcoholic compound of molar mass 90 u gives an acetyl derivative of mass 174 u; how many –OH groups?", ["In acetylation the H of –OH is replaced by –COCH₃, so the mass rises by (12 + 16 + 12 + 3) − 1 = 42 u per –OH.", "Total increase = 174 − 90 = 84 u.", "Number of –OH = 84 / 42 = 2."], "2 hydroxyl groups")
N.h2("2.4 Optical isomerism and D/L configuration")
N.bullets(["Open-chain glucose has <b>four chiral carbons (C-2 to C-5)</b>, so 2⁴ = <b>16 stereoisomers</b> (8 D + 8 L aldohexoses). A ketohexose like fructose has 3 chiral carbons, 2³ = 8.",
           "Natural glucose is <b>dextrorotatory</b>, [α]D = +52.7°, written D-(+)-glucose. Fructose is laevorotatory, [α]D = −92.4°: D-(−)-fructose. D/L does <b>not</b> tell the direction of rotation.",
           "<b>D/L rule:</b> in the Fischer projection (CHO at the top), if the –OH on the <b>lowest chiral carbon</b> (the one farthest from CHO, i.e. C-5 in glucose) is on the <b>right</b> the sugar is <b>D</b>; if on the left it is <b>L</b>. The reference is D-(+)-glyceraldehyde.",
           "Natural sugars are almost all D; natural amino acids are L."])
N.para("<i>Problem 14.2:</i> in the structures given, the –OH on the lowest chiral carbon of threose is on the right → D-threose; for ribose it is on the left as drawn → L-ribose (natural ribose is D).")
N.h2("2.5 Ring (cyclic) structure – pyranose form and anomers")
N.para("Open-chain glucose fails to give some aldehyde reactions: it does not give the Schiff's test and the NaHSO₃ addition product, and its penta-acetate does not react with NH₂OH. The explanation is a <b>cyclic hemiacetal</b>: the –OH on <b>C-5</b> adds to the C-1 aldehyde to form a six-membered ring (one O + five C) called the <b>pyranose</b> ring (like pyran). C-1 becomes a new chiral centre, the <b>anomeric carbon</b>, with a hemiacetal –OH.")
N.figure(fig["haworth"], 15.5, "Haworth structures of α- and β-D-glucopyranose.")
N.bullets(["Two ring forms (<b>anomers</b>) that differ only in the configuration at C-1: <b>α</b> (C-1 –OH trans to CH₂OH, down) [α]D = +112°; <b>β</b> (C-1 –OH cis to CH₂OH, up) [α]D = +19°.",
           "<b>Fischer → Haworth rule:</b> groups on the <b>right</b> in the Fischer projection go <b>down</b> in the Haworth ring; groups on the left go up. So in D-glucose: C-2 OH down, C-3 OH up, C-4 OH down, and CH₂OH up.",
           "In solution α and β forms interconvert through the open-chain aldehyde until the equilibrium value [α]D = +52.7° is reached – <b>mutarotation</b> (about 36 % α, 64 % β with a trace of open chain).",
           "The free hemiacetal –OH at C-1 can open to give –CHO, so glucose is a <b>reducing sugar</b> (Tollens, Fehling positive)."])
N.h2("2.6 Fructose")
N.para("Fructose C₆H₁₂O₆ is a <b>ketohexose</b> (C=O at C-2) CH₂OH–CO–(CHOH)₃–CH₂OH, the sweetest sugar, found in honey and fruits; laevorotatory (−92.4°). Free fructose is a six-membered ring, but in combined state (sucrose) it is a five-membered <b>furanose</b> ring (like furan). It is a reducing sugar too (the α-hydroxy ketone is oxidised under alkaline conditions).")
N.h2("2.7 Disaccharides and the glycosidic linkage")
N.para("Two monosaccharides join by loss of water between their hemiacetal –OH groups – an <b>oxygen bridge called the glycosidic linkage</b> (an acetal).")
N.table([["Disaccharide", "Units", "Linkage", "Reducing?", "Notes"],
         ["Sucrose (cane sugar)", "α-D-glucose + β-D-fructose", "C-1 of glucose to C-2 of fructose (α,β-1,2)", "<b>No</b> – both anomeric carbons are tied up", "[α]D = +66.5°; hydrolysis gives a <b>laevorotatory</b> mixture"],
         ["Maltose", "two α-D-glucose", "C-1 of one to C-4 of other (α-1,4)", "<b>Yes</b> – one free hemiacetal –OH", "from starch by amylase"],
         ["Lactose (milk sugar)", "β-D-galactose + β-D-glucose", "C-1 of galactose to C-4 of glucose (β-1,4)", "<b>Yes</b>", "in milk; lactase hydrolyses"]], widths=[3, 3.5, 4.5, 3, 3]); N.shade_header()
N.box("key", "Inversion of cane sugar", ["Sucrose (+66.5°) + H₂O →(H⁺ or enzyme invertase) D-glucose (+52.7°) + D-fructose (−92.4°).",
      "Equimolar mixture rotates (52.7 − 92.4)/2 ≈ −19.9°, i.e. <b>laevorotatory</b>: the sign of rotation changes (inverts) from + to −, so the mixture is called <b>invert sugar</b> and the process <b>inversion</b>."])
N.h2("2.8 Polysaccharides")
N.table([["Polysaccharide", "Monomer / linkage", "Structure and properties"],
         ["Starch", "α-D-glucose; α-1,4 (+ α-1,6 branches)", "Plant storage food. <b>Amylose</b> 15–20 %: water-soluble, unbranched helix of 200–1000 units, blue colour with I₂. <b>Amylopectin</b> 80–85 %: insoluble, branched through α-1,6 links at every 20–25 units, blue-violet/red-violet with I₂"],
         ["Cellulose", "β-D-glucose; β-1,4", "Straight chains, H-bonded into fibres; main structural material of plants (cotton ~90 %); <b>not digested by humans</b> (no enzyme to cleave β-links) but forms dietary fibre; digested by termites/ruminants through gut bacteria"],
         ["Glycogen", "α-D-glucose; α-1,4 and α-1,6", "Animal starch stored in liver and muscles; <b>more highly branched</b> than amylopectin; converted to glucose when needed"]], widths=[3, 4.5, 9.5]); N.shade_header()
N.para("<i>Can you think:</i> bread tastes sweet on prolonged chewing because salivary <b>amylase</b> hydrolyses starch to maltose and glucose.")
N.h1("3. Proteins")
N.para("Proteins are biopolymers of about 20 different <b>α-amino acids</b> joined by peptide (amide) bonds. They form enzymes, hormones (insulin), antibodies, muscle (myosin), skin/hair (keratin) and haemoglobin.")
N.h2("3.1 α-Amino acids")
N.para("General formula H₂N–CH(R)–COOH – both –NH₂ and –COOH on the same (α) carbon. All natural α-amino acids except glycine (R = H, achiral) have the <b>L-configuration</b> (–NH₂ on the left in the Fischer projection with COOH at top).")
N.bullets(["<b>Neutral</b> (one –NH₂, one –COOH): Gly, Ala, Val, Leu, Ile, Ser, Thr, Cys, Met, Phe, Tyr, Trp, Pro, Asn, Gln. <b>Acidic</b> (extra –COOH): aspartic acid Asp, glutamic acid Glu. <b>Basic</b> (extra N): lysine Lys, arginine Arg, histidine His.",
           "<b>Essential amino acids</b> cannot be synthesised by the body and must come from the diet: valine, leucine, isoleucine, threonine, methionine, phenylalanine, tryptophan, lysine, arginine, histidine (10, those starred in the book's Table 14.1; arginine is conditionally essential).",
           "Book misprints: the one-letter code of Glu is E (printed G) and Gln is spelt 'Gin'."])
N.h2("3.2 Zwitter ion")
N.para("The acidic –COOH transfers a proton to the basic –NH₂ within the same molecule giving the dipolar <b>zwitter ion</b> H₃N⁺–CH(R)–COO⁻. Hence amino acids behave like salts: <b>crystalline, high melting (alanine 293.5 °C), soluble in water, insoluble in non-polar solvents</b> – far higher than amines or acids of similar mass.")
N.figure(fig["zwitter"], 15.5, "Forms of alanine at different pH – the zwitter ion predominates near neutrality.")
N.h2("3.3 Peptide bond")
N.para("The –COOH of one amino acid condenses with the –NH₂ of another with loss of H₂O: –CO–NH–, the <b>peptide (secondary amide) bond</b>. Glycylalanine (Gly–Ala): H₂N–CH₂–CO–NH–CH(CH₃)–COOH; the amino acid with the free –NH₂ is the <b>N-terminal</b> (written on the left) and the one with free –COOH the <b>C-terminal</b> (right). Gly–Ala and Ala–Gly are different (structural isomers) dipeptides.")
N.bullets(["Di-, tri-, … peptides; <b>polypeptide</b> > 10 residues; <b>protein</b> usually > 100 residues (molar mass > 10 000).",
           "<b>Globular</b> proteins (insulin, albumin) are folded, spherical and water-soluble; <b>fibrous</b> proteins (keratin, myosin, collagen) are thread-like, insoluble in water."])
N.example("Problem 14.4 – amino acids in the peptide CH₃CH(NH₂)CO–NH–CH(CH₂SH)CO–NH–CH(CH₂OH)COOH", ["Add one H₂O across each of the two amide bonds.", "Fragments: CH₃CH(NH₂)COOH = alanine; H₂N–CH(CH₂SH)–COOH = cysteine; H₂N–CH(CH₂OH)–COOH = serine."], "Ala–Cys–Ser (tripeptide)")
N.example("Problem 14.3 – chymotrypsin hydrolysis of Gly–Tyr–Gly–Ala–Phe–Val", ["Chymotrypsin cleaves the amide bond whose C=O comes from Phe, Tyr or Trp (the bond on their C-terminal side).", "Cleavage after Tyr and after Phe."], "Gly–Tyr (dipeptide), Gly–Ala–Phe (tripeptide) and Val (free amino acid)")
N.h2("3.4 Structure of proteins – four levels")
N.figure(fig["levels"], 15.5, "Four levels of protein structure and the forces that hold each.")
N.bullets(["<b>Primary:</b> the sequence of amino acids (N-terminal → C-terminal), e.g. Ala–Gly–Ser–Tyr–Gly–Gly–Lys. Any change in sequence gives a different protein (the basis of sickle-cell anaemia – one residue changed).",
           "<b>Secondary:</b> local 3-D arrangement due to <b>hydrogen bonds</b> between N–H of one amide and C=O of another. <b>α-Helix:</b> right-handed spiral, 3.6 residues per turn, C=O of one residue bonded to N–H of the fourth residue ahead, H-bonds parallel to the axis, R groups outward (α-keratin in hair, myosin). <b>β-Pleated sheet:</b> extended strands side by side, H-bonds between neighbouring strands, R groups above and below the sheet, favoured by small R groups (silk fibroin). Collagen has a left-handed helix of three chains twisted into a right-handed triple helix.",
           "<b>Tertiary:</b> overall 3-D folding of the whole chain, held by H-bonding, dipole–dipole, electrostatic (–COO⁻/–NH₃⁺) attraction, London forces and the covalent <b>disulfide bond</b> (–S–S–, from two cysteine –SH groups).",
           "<b>Quaternary:</b> assembly of two or more folded chains (subunits); haemoglobin has four subunits and carries O₂ only when all four are together."])
N.para("<i>Use your brain power:</i> Ser (–CH₂OH) with Asn (–CH₂CONH₂): hydrogen bond; Phe (–CH₂Ph) with Leu (–CH₂CHMe₂): London dispersion (hydrophobic); Ser with Ser or Asn: H-bond; two Cys: –S–S– covalent bond.")
N.h2("3.5 Denaturation")
N.para("Heat, acid, base or agitation break the <b>non-covalent</b> interactions (secondary, tertiary, quaternary structure) without breaking the peptide bonds of the primary structure: the protein uncoils (loses its shape and biological activity) and often becomes insoluble because hydrophobic groups get exposed. <i>Examples:</i> boiling an egg makes the soluble albumin opaque white and insoluble; lemon juice (acid) curdles milk (casein).")
N.h2("3.6 Enzymes")
N.para("Enzymes are <b>biological catalysts</b>, chemically proteins, that work at body temperature (310 K, 37 °C) and physiological pH 7.4. They lower the activation energy by forming an enzyme–substrate complex. Features: highly <b>specific</b> (one reaction or a group of similar ones), very efficient (one molecule can convert up to 10 000 substrate molecules per second), and are regenerated.")
N.bullets(["<b>Lock-and-key mechanism:</b> the enzyme has an <b>active site</b> whose size and shape fit the substrate. Substrate binds → enzyme–substrate complex (correct orientation) → products formed and released → enzyme free for the next molecule.",
           "Examples: amylase hydrolyses starch; insulin is a hormone controlling blood sugar. Industrial uses: glucose isomerase (glucose → sweeter fructose), penicillin G acylase (antibiotics), proteases in detergents."])
N.h1("4. Nucleic Acids")
N.para("Nucleic acids carry and express the <b>genetic information</b> that lets cells reproduce themselves; they are unbranched polymers of <b>nucleotides</b>. <b>DNA</b> (deoxyribonucleic acid) is mainly in the nucleus (chromosomes; a <b>gene</b> is the DNA portion coding one protein) and stores information; <b>RNA</b> (in cytoplasm) translates it into protein synthesis.")
N.h2("4.1 Components – nucleoside and nucleotide")
N.figure(fig["nucleo"], 15.5, "Sugar + base → nucleoside; + phosphate → nucleotide.")
N.table([["", "DNA", "RNA"], ["Sugar", "2-deoxy-D-ribose (no –OH at C-2)", "D-ribose"], ["Purine bases (two rings)", "Adenine (A), Guanine (G)", "A, G"], ["Pyrimidine bases (one ring)", "Cytosine (C), <b>Thymine (T)</b>", "C, <b>Uracil (U)</b>"], ["Strands", "Double stranded helix", "Single stranded"], ["Size", "Millions of nucleotides", "A few thousand"], ["Function", "Stores genetic information", "Protein synthesis"]], widths=[5, 6, 6]); N.shade_header()
N.bullets(["<b>Nucleoside</b> = sugar + base: the anomeric C-1′ of the furanose sugar is bonded to N-1 of a pyrimidine or N-9 of a purine (primes ′ number the sugar atoms).",
           "<b>Nucleotide</b> = nucleoside + phosphate at the 5′-OH (monophosphate of a nucleoside): AMP (adenosine monophosphate); dCMP (deoxycytidine monophosphate – small d for deoxyribose)."])
N.h2("4.2 Structure of a nucleic acid")
N.para("The 3′-OH of one nucleotide joins the 5′-phosphate of the next through a <b>phosphodiester linkage</b>, giving a backbone of alternating sugar–phosphate (P–S–P–S) with a base on each sugar. One end carries a free 5′-phosphate (<b>5′ end</b>), the other a free 3′-OH (<b>3′ end</b>). The <b>primary structure</b> is the sequence of bases, read from the 5′ end (e.g. CATG = cytosine, adenine, thymine, guanine); the base sequence carries the genetic information.")
N.h2("4.3 DNA double helix (Watson and Crick, 1953)")
N.bullets(["Two polynucleotide strands wind into a <b>right-handed double helix</b>; the strands are <b>antiparallel</b> (5′→3′ and 3′→5′).",
           "The sugar–phosphate backbone is outside; bases are inside, perpendicular to the helix axis, like the rungs of a ladder.",
           "Stabilised by hydrogen bonds between <b>complementary</b> bases: <b>A = T (two H-bonds)</b> and <b>G ≡ C (three H-bonds)</b> – always a purine with a pyrimidine, so the width is constant. Therefore the amounts: A = T and G = C."])
N.figure(fig["pairs"], 15.5, "Complementary base pairs of DNA held by hydrogen bonds.")
N.example("Problem 14.6 – complementary strand of 5′-ACGTAC-3′", ["Pair each base: A–T, C–G, G–C, T–A, A–T, C–G.", "The new strand runs antiparallel."], "3′-TGCATG-5′ (written 5′-GTACGT-3′)")
N.para("<i>Problem 14.5:</i> the trinucleotide 5′-ACT-3′ of DNA is drawn as 5′–Phosphate–deoxyribose(A)–Phosphate–deoxyribose(C)–Phosphate–deoxyribose(T) –3′ (OH at the 3′ end), the sugar being deoxyribose.")
N.h1("Exercise – Answers")
N.table([["Q", "Answer"],
         ["1", "i-d (ketoheptose: seven carbons, C=O at C-2);  ii-b (anomeric hydroxyl is only in the ring form);  iii-b (glycine is achiral, so 'L-amino acid' does not apply);  iv-c (cannot be synthesised by the body);  v-c (tertiary);  vi-a (A–U base pairing)"],
         ["2 i", "Sucrose has no free anomeric –OH (the C-1 of glucose and C-2 of fructose form the glycosidic bond), so cannot open to a free –CHO: Tollens negative. Maltose has one free hemiacetal –OH on a glucose unit: opens to –CHO: Tollens positive."],
         ["2 ii–v", "ii. Complementary pairing A = T (two H-bonds), so DNA contains equal amounts of A and T;  iii. zwitter-ion (salt-like) ionic lattice needs high energy to break; amines/acids of similar mass have only hydrogen bonds/dipole forces;  iv. hydrolysis changes the rotation from dextro (+66.5°) to laevo (equimolar glucose + fructose, −19.9°);  v. heating denatures albumin: it uncoils and coagulates – insoluble opaque white."],
         ["3 i", "a. DNA only (double stranded) ;  b. RNA only (uracil);  c. RNA only (D-ribose);  d. both (guanine)."],
         ["3 ii", "a. 5′-CGTTTAAG-3′ → complementary 3′-GCAAATTC-5′;  b. 5′-CCGGTTAATACGGC-3′ → 3′-GGCCAATTATGCCG-5′."],
         ["3 iii", "Dipeptides from Ala, Gly, Tyr (two different amino acids): Ala–Gly, Gly–Ala, Ala–Tyr, Tyr–Ala, Gly–Tyr, Tyr–Gly (6; with repeats (e.g. Ala–Ala) there are 9). Each is drawn as H₂N–CHR–CO–NH–CHR′–COOH."],
         ["3 iv", "Evidence for –CHO: (1) gives oxime/cyanohydrin (C=O); (2) mild oxidation with Br₂/H₂O gives gluconic acid with the same six carbons, and positive Tollens/Fehling tests (aldehyde)."],
         ["4", "Neat diagrams: i. Fig. in 2.5;  ii. zwitter ion H₃N⁺–CHR–COO⁻;  iii. maltose: two α-glucopyranose rings joined by α-1,4 O-link;  iv. α-helix/β-sheet with dotted N–H···O=C bonds (3.4);  v. AMP: adenine–ribose–5′-phosphate;  vi. dAMP: deoxyribose;  vii. adenine or guanine (purine, two rings);  viii. lock-and-key (3.6)."]], widths=[2, 15]); N.shade_header()
N.h1("Quick Revision")
N.table([["Topic", "Key fact"], ["Glucose", "pentahydroxy hexanal; D-(+) +52.7°; 4 chiral C; 16 isomers; α +112°, β +19° (mutarotation)"], ["Sucrose", "α,β-1,2 link; non-reducing; invert sugar is laevorotatory"], ["Maltose / lactose", "α-1,4 (glucose + glucose) / β-1,4 (galactose + glucose); both reducing"], ["Starch / cellulose", "α-1,4 amylose (+ α-1,6 amylopectin) / β-1,4"], ["Zwitter ion", "H₃N⁺–CHR–COO⁻; high m.p., water soluble"], ["Peptide bond", "–CO–NH–; N-terminal left, C-terminal right"], ["Protein structure", "primary seq.; secondary H-bonds (α, β); tertiary S–S etc.; quaternary subunits"], ["Denaturation", "non-covalent forces lost, peptide bonds intact"], ["DNA vs RNA", "deoxyribose, T, double helix / ribose, U, single strand"], ["Base pairing", "A=T (2), G≡C (3); strands antiparallel"]], widths=[4, 13]); N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Number of stereoisomers of an aldohexose", ["4", "8", "16", "32"], "c"), ("Sucrose on hydrolysis gives", ["glucose + glucose", "glucose + fructose", "glucose + galactose", "fructose + fructose"], "b"), ("Non-reducing sugar", ["maltose", "lactose", "sucrose", "glucose"], "c"), ("The linkage between amino acids in proteins", ["glycosidic", "peptide", "phosphodiester", "ester"], "b"),
        ("Cellulose is made of", ["α-glucose, α-1,4", "β-glucose, β-1,4", "fructose", "α-glucose, α-1,6"], "b"), ("DNA contains the base", ["uracil", "thymine", "both", "none"], "b"), ("Number of H-bonds in a G–C pair", ["1", "2", "3", "4"], "c"), ("Disulfide bonds stabilise the ___ structure", ["primary", "secondary", "tertiary only", "tertiary"], "d"),
        ("Complement of 5′-ATGC-3′", ["3′-TACG-5′", "3′-UACG-5′", "3′-ATGC-5′", "3′-TAGC-5′"], "a"), ("Amino acid that is achiral", ["alanine", "glycine", "serine", "valine"], "b")])
N.answer_key()
N.coverage(["Haworth", "glycosidic", "zwitter", "peptide", "anomer", "invert sugar", "amylopectin", "essential", "Problem 14.1", "Problem 14.3", "Problem 14.4", "Problem 14.6", "denaturation", "lock-and-key", "phosphodiester", "mutarotation", "Watson"])
out = os.path.join(ROOT, "NOTES", "C12_Ch14_Biomolecules", "C12_Ch14_Biomolecules_Notes.docx")
print(N.save(out, "Biomolecules – Notes"))
