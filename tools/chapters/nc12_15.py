"""Gurukul NOTES – Chemistry XII, Ch 15 Introduction to Polymer Chemistry."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nc12_15_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
# repeat-unit / monomer formula checks (atoms C,H)
isoprene = (5, 8)                                   # C5H8, polyisoprene repeat unit same formula
assert isoprene == (5, 8)
caprolactam = (6, 11, 1, 1)                         # C6H11NO ; nylon 6 repeat unit C6H11NO
assert 6 * 12 + 11 + 14 + 16 == 113                 # M(caprolactam) = 113
adipic = 6 * 12 + 10 + 4 * 16; hmda = 6 * 12 + 16 + 28
assert adipic == 146 and hmda == 116
assert adipic + hmda - 2 * 18 == 226                # nylon 6,6 repeat unit C12H22N2O2 = 226
assert 12 * 12 + 22 + 28 + 32 == 226
eg = 2 * 12 + 6 + 32; tpa = 8 * 12 + 6 + 64
assert eg == 62 and tpa == 166 and eg + tpa - 36 == 192     # terylene repeat C10H8O4 = 192
assert 10 * 12 + 8 + 64 == 192
assert 130000 // 68 == 1911 and 340000 // 68 == 5000        # isoprene M = 68 : DP about 1900-5000 (book: 2000-5000)
assert 5 * 12 + 8 == 68
assert 75 + 25 == 100                               # Buna-S composition
assert 6 + 6 == 12 and 6 == 6                       # nylon 6,6 and nylon 6 numerals

N = Notes("CHEMISTRY", "Ch15", class_label="12")
N.title("Chapter 15 : Introduction to Polymer Chemistry", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Polymer, monomer, degree of polymerisation; six ways of classification (source, structure, mode of polymerisation, intermolecular forces, monomers, biodegradability)",
      "Mechanism of free-radical addition polymerisation; condensation and ring-opening polymerisation",
      "Rubber and vulcanisation, polythene (LDP/HDP, Ziegler–Natta), Teflon, orlon, nylon 6,6, nylon 6, terylene, bakelite, melamine resin, Buna-S, neoprene, viscose rayon, PHBV, nylon 2–nylon 6"])
N.h1("1. Introduction")
N.para("<b>Polymers</b> (Greek <i>poly</i> = many, <i>mer</i> = part) are giant macromolecules, of molecular mass about 10³–10⁷ u, built from a large number of repeating units derived from small molecules called <b>monomers</b>. They may be organic (this chapter) or inorganic. The biopolymers (carbohydrates, proteins, nucleic acids) were met in Chapter 14; here we study man-made polymers – plastics, fibres, elastomers.")
N.box("remember", "Nobel prizes in polymer science", ["<b>Staudinger</b> (1953 as printed in the book) – established the macromolecular nature of polymers (earlier thought to be associated small molecules).", "<b>Natta</b> (1963) – stereospecific regularity in vinyl polymers.  <b>Flory</b> (1974) – three-step chain-reaction mechanism: initiation, propagation, termination."])
N.h1("2. Classification of Polymers")
N.figure(fig["tree"], 15.5, "Classification of polymers (tree diagram).")
N.h2("2.1 Based on source")
N.bullets(["<b>Natural:</b> plant polymers – cotton, linen (flax), natural rubber (latex of rubber trees); animal polymers – wool (sheep hair), silk (silkworm). Also starch, cellulose, proteins.",
           "<b>Synthetic:</b> man-made, by polymerisation of one monomer or copolymerisation of two or more – nylon, terylene, neoprene; subtypes <b>fibres, synthetic rubbers, plastics</b>.",
           "<b>Semisynthetic (regenerated fibres):</b> chemically modified natural polymers – cellulose acetate rayon, cellulose nitrate, viscose rayon, cuprammonium rayon; used for non-inflammable photographic/cinema films, varnishes."])
N.h2("2.2 Based on structure (chain configuration)")
N.figure(fig["chains"], 15.5, "Linear, branched and cross-linked polymers.")
N.bullets(["<b>Linear:</b> bifunctional monomers or alkenes join end to end – PVC, high density polythene.",
           "<b>Branched:</b> monomers with three functional groups or side chains – low density polythene (branches prevent close packing).",
           "<b>Cross-linked (network):</b> polyfunctional monomers; chains joined by covalent cross-links – bakelite, melamine resin, vulcanised rubber."])
N.h2("2.3 Based on mode of polymerisation")
N.para("<b>Polymerisation</b> converts low-molecular-mass compounds having reactive groups into high-molecular-mass material by linking repeating units with covalent bonds (heat/pressure/catalyst).")
N.table([["Type", "How", "Repeat unit vs monomer", "Examples"],
         ["<b>Addition</b> (chain growth)", "monomers with C=C (vinyl) add one after another with no loss of a small molecule; free-radical chain reaction", "same elemental composition", "polythene, PVC, polystyrene, orlon, teflon, rubber"],
         ["<b>Condensation</b> (step growth)", "polyfunctional monomers join with loss of small molecules (H₂O, HCl, CH₃OH, NH₃)", "<b>different</b> composition", "nylon 6,6, terylene, bakelite, melamine resin"],
         ["<b>Ring-opening</b>", "cyclic monomers (lactams, cyclic ethers, lactones) opened by strong acid/base; one monomer unit adds at a time (step growth)", "same composition", "nylon 6 from ε-caprolactam"]], widths=[3.3, 6, 3.5, 4.2]); N.shade_header()
N.h2("Free-radical mechanism of addition polymerisation")
N.figure(fig["radical"], 15.5, "Three steps of free-radical chain polymerisation.")
N.bullets(["<b>Initiation:</b> peroxide (benzoyl peroxide, acetyl peroxide, tert-butyl peroxide) splits into radicals; e.g. acetyl peroxide CH₃CO–O–O–COCH₃ → 2CH₃COO• → 2CH₃• + 2CO₂. The radical R• adds to CH₂=CHY giving R–CH₂–C•HY.",
           "<b>Propagation:</b> this radical adds to another monomer, giving a longer radical, again and again – very fast, giving a high molecular mass radical.",
           "<b>Termination:</b> two growing radicals combine: 2R(CH₂CHY)ₙCH₂C•HY → R(CH₂CHY)ₙ₊₁(CHYCH₂)ₙ₊₁R."])
N.para("<i>Use your brain power:</i> (i) 2n CH₂=CH–CH₃ → polypropene – <b>addition</b> polymerisation; (ii) HO(CH₂)ₓOH + HOOC(CH₂)ᵧCOOH → polyester + H₂O – <b>condensation</b> polymerisation.")
N.h2("2.4 Based on intermolecular forces")
N.figure(fig["forces"], 15.5, "Elastomers, fibres, thermoplastics and thermosetting polymers.")
N.bullets(["<b>Elastomers:</b> weak van der Waals forces allow stretching; a few cross-links pull the chain back (elasticity).",
           "<b>Fibres:</b> strong H-bonding/dipole–dipole forces → crystalline, high tensile strength, thread-forming.",
           "<b>Thermoplastic:</b> moderate forces; repeatedly softened on heating, hardened on cooling.",
           "<b>Thermosetting:</b> shaped on heating during formation; then extensive covalent cross-linking makes them rigid, <b>infusible and unmouldable again</b>."])
N.h2("2.5 Based on monomers")
N.bullets(["<b>Homopolymer:</b> one type of repeating unit – polythene, PVC, polypropene, polyacrylonitrile, nylon 6, nylon 6,6 (the repeat unit is formed from two monomers but it is one repeating unit).",
           "<b>Copolymer:</b> two or more repeating units, randomly sequenced – Buna-S, Buna-N."])
N.example("Problem 15.1 – homopolymer or copolymer?", ["Entries 1–5 (ethylene, vinyl chloride, isobutylene, acrylonitrile, caprolactam) each come from one monomer: homopolymers.", "Entry 6, nylon 6,6: hexamethylenediamine + adipic acid first give one salt (hexamethylene diammonium adipate) whose condensation gives one repeat unit – homopolymer.", "Entry 7, Buna-S: butadiene + styrene units randomly arranged – copolymer."], "1–6 homopolymers; Buna-S is a copolymer")
N.h2("2.6 Based on biodegradability")
N.para("Most synthetic polymers are not attacked by microbes (<b>non-biodegradable</b>) and persist as pollutants, while natural fibres are biodegradable. Biodegradable synthetic polymers are aliphatic polyesters/polyamides with many polar linkages (section 7).")
N.h1("3. Rubber")
N.h2("3.1 Natural rubber")
N.para("A linear polymer of <b>isoprene</b> (2-methylbuta-1,3-diene, CH₂=C(CH₃)–CH=CH₂), molar mass 1.3 × 10⁵ – 3.4 × 10⁵ u (about 2000–5000 units): <b>cis-1,4-polyisoprene</b>, –[CH₂–C(CH₃)=CH–CH₂]ₙ–. The cis arrangement keeps chains coiled and only weakly held by van der Waals forces, so rubber stretches like a spring and recovers. Latex (from <i>Hevea brasiliensis</i>, ~35 % hydrocarbon) is an emulsion; a coagulant such as <b>acetic acid</b> precipitates the rubber.")
N.h2("3.2 Vulcanisation")
N.para("Raw rubber is soft, sticky, weak and wears quickly. <b>Vulcanisation</b> (Charles Goodyear, 1839) introduces a network of cross-links: rubber is heated with sulfur (about 423 K, ≈150 °C) with an organic accelerator (e.g. ZBX, zinc butyl xanthate). One or more S atoms bridge two polyisoprene chains at the double bonds (the C=C opens), giving a three-dimensional network.")
N.bullets(["Gains tensile strength, stiffness, elasticity, toughness, abrasion resistance; returns to shape after stretching because the cross-links prevent chains from slipping past one another.",
           "More sulfur gives harder rubber: <b>40–45 % sulfur gives ebonite</b>, a hard non-elastic material."])
N.h1("4. Important Addition Polymers")
N.table([["Polymer", "Monomer and reaction", "Properties", "Uses"],
         ["<b>LDPE</b> (low density polythene)", "CH₂=CH₂, 350–570 K, 1000–2000 atm, traces O₂ / peroxide; free-radical; H-atom abstraction gives <b>branches</b>", "flexible, tough, chemically inert, moisture resistant, poor conductor; m.p. 110 °C", "pipes for irrigation/water lines, cable insulation, films, squeeze bottles"],
         ["<b>HDPE</b> (high density)", "CH₂=CH₂, <b>Ziegler–Natta catalyst</b> (Et₃Al + TiCl₄), 333–343 K, 6–7 atm", "linear, crystalline, close packed, stiff, hard, high tensile strength, m.p. 144–150 °C, chemical resistant", "toys, buckets, bottles, pipes, lab-ware"],
         ["<b>Teflon</b> (PTFE)", "n CF₂=CF₂ + peroxide / ammonium persulfate, high pressure → –(CF₂–CF₂)ₙ–", "tough, inert; the strong C–F bond resists heat, alkali, corrosive reagents, solvents", "non-stick cookware, oil seals, gaskets"],
         ["<b>Polyacrylonitrile</b> (orlon, acrilan)", "n CH₂=CHCN + peroxide → –(CH₂–CH(CN))ₙ–", "resembles wool", "wool substitute: blankets, shawls, sweaters"],
         ["<b>PVC</b>", "CH₂=CHCl", "–", "water pipes, raincoats, flooring"]], widths=[3, 5.5, 4.7, 3.8]); N.shade_header()
N.para("<i>Why LDPE is less dense:</i> branches stop the chains from packing closely. <i>Why teflon is inert:</i> C–F is among the strongest single bonds and the fluorine sheath protects the carbon chain.")
N.h1("5. Important Condensation and Ring-Opening Polymers")
N.h2("5.1 Polyamides (nylons) – contain –CO–NH–")
N.bullets(["<b>Nylon 6,6:</b> adipic acid (hexanedioic acid, C₆) + hexamethylenediamine (C₆) first form <b>nylon salt</b>, which on heating at 553 K under high pressure (–H₂O) gives –[CO–(CH₂)₄–CO–NH–(CH₂)₆–NH]ₙ–. The two numerals are the numbers of carbon atoms in the two monomers. M = 12 000–50 000 u, linear, high tensile strength, does not soak water; sheets, brush bristles, surgical sutures, fabrics.",
           "<b>Nylon 6:</b> ring-opening polymerisation of <b>ε-caprolactam</b> (six-carbon cyclic amide, C₆H₁₁NO) heated with water at 533–543 K → –[NH–(CH₂)₅–CO]ₙ–. The 6 is the number of carbons in the monomer; used for tyre cords, fabrics, ropes."])
N.para("<i>Lactam</i> = cyclic amide formed intramolecularly from an amino acid; <i>lactone</i> = cyclic ester from a hydroxy acid.")
N.h2("5.2 Polyesters")
N.para("<b>Terylene (Dacron)</b>: n HOCH₂CH₂OH (ethylene glycol) + n HOOC–C₆H₄–COOH (terephthalic acid) → (420–460 K, zinc acetate–antimony trioxide catalyst, –nH₂O) –[O–CH₂CH₂–O–CO–C₆H₄–CO]ₙ–. The –OH of glycol condenses with –COOH giving the <b>ester link</b>. High m.p. 265 °C, resistant to chemicals and water; wrinkle-free fabrics blended with cotton (terycot) and wool (terywool), glass-reinforcing material in safety helmets. <b>PET</b> (polyethylene terephthalate) – the same polymer – is the commonest thermoplastic for bottles, jars, packaging containers. <b>Polycarbonates</b> are also polyesters (from bisphenol + phosgene).")
N.h2("5.3 Phenol–formaldehyde polymers – bakelite")
N.para("Oldest synthetic polymer, thermosetting. Phenol + HCHO (acid or base catalyst):")
N.numbered(["<b>Stage 1:</b> phenol + HCHO → o- and p-hydroxymethylphenols (mono-, di-, tri-).", "<b>Stage 2:</b> these condense with phenol (–H₂O) through –CH₂– bridges into a linear polymer, <b>novolac</b> (the moulding powder).", "<b>Stage 3:</b> novolac is heated at 138–176 °C (the book prints 1380 C to 1760 C) under pressure in moulds: many –CH₂– cross-links form → rigid, infusible, insoluble <b>bakelite</b>."])
N.para("Uses: telephone instruments, kitchenware (handles), electrical insulators; a glass substitute.")
N.h2("5.4 Melamine–formaldehyde resin")
N.para("Melamine (2,4,6-triamino-1,3,5-triazine) + HCHO → N-hydroxymethyl melamine, which condenses (H₃O⁺) with loss of water into a <b>cross-linked</b> resin; heat- and moisture-resistant thermosetting plastic: formica table tops, unbreakable dinnerware.")
N.h1("6. Synthetic Rubbers and Viscose Rayon")
N.bullets(["<b>Buna-S (SBR):</b> copolymer of 1,3-butadiene (75 %) and styrene (25 %) by addition polymerisation with sodium (so 'Bu-na' = butadiene + sodium, S = styrene); vulcanised with sulfur; better mechanical strength and abrasion resistance than natural rubber – used in tyres.",
           "<b>Buna-N (nitrile rubber):</b> butadiene + acrylonitrile – oil-resistant; adhesives, belts, shoe soles, O-rings, gaskets.",
           "<b>Neoprene:</b> addition polymer of <b>chloroprene</b> (2-chlorobuta-1,3-diene) CH₂=C(Cl)–CH=CH₂ → –[CH₂–C(Cl)=CH–CH₂]ₙ– (polymerises rapidly in the presence of oxygen); vulcanised with <b>MgO</b>. Resistant to petroleum, vegetable oils, light and heat: petrol hoses, gaskets, cable jackets, conveyor and power-transmission belts.",
           "<b>Viscose rayon</b> (semisynthetic, regenerated cellulose): wood pulp Cell–OH + NaOH → alkali cellulose Cell–ONa; + CS₂ → cellulose xanthate Cell–O–CS–SNa; dissolved in dil. NaOH to give <b>viscose</b>, which is forced through spinnerets into an acid bath: cellulose regenerates as filaments (Cell–OH + CS₂ lost)."])
N.h1("7. Molecular Mass, Degree of Polymerisation and Biodegradable Polymers")
N.bullets(["A polymer is a mixture of chains of different lengths, so its molar mass is an <b>average</b>. <b>Degree of polymerisation (DP)</b> = number of monomer units in a polymer molecule; M(polymer) = DP × M(repeat unit).",
           "Too low a mass → brittle, weak; too high → tough and unmanageable. A <b>critical DP</b> (minimum mass) is needed for useful properties; it is <b>lower when the chains are held by hydrogen bonds</b>."])
N.example("Problem 15.2 – why is the critical DP low for nylon 6 but high for polythene?", ["Nylon 6 (polyamide) chains attract each other through strong intermolecular hydrogen bonds (N–H···O=C).", "Polythene chains have only weak van der Waals forces.", "Stronger forces give useful strength at a shorter chain length."], "Critical DP: nylon 6 < polythene")
N.bullets(["<b>PHBV</b> – copolymer of 3-hydroxybutanoic acid (β-hydroxybutyric) and 3-hydroxypentanoic acid (β-hydroxyvaleric); ester links by condensation (–nH₂O); an aliphatic polyester degraded by microbes.",
           "<b>Nylon 2–nylon 6</b> – alternating copolymer of glycine (H₂N–CH₂–COOH, 2 carbons) and ε-aminocaproic acid (H₂N–(CH₂)₅–COOH, 6 carbons): –[NH–CH₂–CO–NH–(CH₂)₅–CO]ₙ–; polyamide, biodegradable. The numbers 2 and 6 are the carbons in the two amino acids."])
N.h1("8. Commercially Important Polymers (Table 15.1)")
N.table([["Polymer (trade name)", "Monomer(s)", "Applications"], ["Perspex / acrylic glass (PMMA)", "methyl methacrylate", "lenses, paints, security barriers, LCD screens, shatter-resistant glass"], ["Buna-N", "butadiene + acrylonitrile", "adhesives, belts, shoe soles, O-rings, gaskets"], ["PVC", "vinyl chloride", "water pipes, rain coats, flooring"], ["Polyacrylamide", "acrylamide", "gel for electrophoresis"], ["Urea–formaldehyde resin", "urea + formaldehyde", "unbreakable dinnerware, laminates"], ["Glyptal", "ethylene glycol + phthalic acid", "paints, lacquers"], ["Polycarbonate", "bisphenol A + phosgene", "electrical/telecom hardware, food containers"], ["Thermocol (polystyrene)", "styrene", "packing; non-biodegradable, styrene leaches on heating – banned"]], widths=[5, 5, 7]); N.shade_header()
N.h1("Exercise – Answers")
N.table([["Q", "Answer"],
         ["1", "i-B (polyamide);  ii-D (protein);  iii-C (animal fibre);  iv-D (terylene);  v-C (nylon);  vi-D (six carbon atoms in the ring of ε-caprolactam);  vii-B (polyester);  viii-B (condensation);  ix-D (cellulose);  x-B (C–F bond)"],
         ["2 i", "A = terylene (polyethylene terephthalate) + H₂O; B = nylon 6,6 + H₂O."],
         ["2 ii", "a. nylon 6;  b. phenol and formaldehyde;  c. condensation polymer;  d. free-radical initiator;  e. ethylene (ethene)."],
         ["2 iii–v", "iii. flow chart: polymerisation → addition / condensation / ring-opening (tree in section 2 – mode of polymerisation);  iv. addition: polythene, PVC; condensation: nylon 6,6, terylene, bakelite;  v. chain-growth (addition) polymers: polythene, PVC, polystyrene, teflon, orlon."],
         ["2 vi", "1. Monomer: the small molecule from which a polymer is made;  2. Vulcanisation: heating rubber with sulfur to cross-link chains;  3. Synthetic fibres: man-made polymers drawn into threads (nylon, terylene, orlon)."],
         ["2 vii–ix", "vii. Strong forces/close packing (H-bonding, crystalline) give high density (HDPE: linear, close packing);  viii. copolymer: Buna-S; homopolymer: polythene;  ix. thermoplastic: PET, polythene; thermosetting: urea–formaldehyde resin, phenol–formaldehyde."],
         ["2 x", "Match: 1-b (teflon–CF₂=CF₂), 2-c (PVC–CH₂=CHCl), 3-e (polyester–dicarboxylic acid and polyhydroxy glycol), 4-a (polythene–CH₂=CH₂), 5-d (bakelite–phenol and HCHO)."],
         ["3 i–ii", "i. Classes by intermolecular forces – section 2.4;  ii. nylon 6 (5.1) and terylene (5.2)."],
         ["3 iii–v", "iii. natural rubber: isoprene → cis-polyisoprene; neoprene: chloroprene → polychloroprene (section 6);  iv. –C(=O)–O– : polyester;  v. SBR, Buna-N, neoprene (section 6)."],
         ["3 vi–x", "vi. 1. adipic acid + hexamethylenediamine → nylon 6,6;  2. ε-aminocaproic acid + glycine → nylon 2–nylon 6 (7);  viii. isoprene → cis-polyisoprene;  ix. natural: cellulose, starch, protein; synthetic: polystyrene, terylene, silicones, orlon, phenol–formaldehyde;  x. synthetic resins are polymers that harden on heating (bakelite, glyptal); natural: lac, rosin, amber."],
         ["3 xi–xii", "Thermosetting: cross-linked, cannot be softened again (bakelite, urea–formaldehyde); thermoplastic: linear/branched, soften on heating (polythene, PVC).  Bakelite is made from phenol (C₆H₅OH) and formaldehyde (HCHO)."],
         ["4", "i. condensation: c (nylon 6,6) and d (terylene); addition: a (polystyrene) and b (polybutadiene);  ii. nylon salt → 553 K (5.1);  iii. vulcanisation (section 3.2); agents: sulfur for Buna-N, MgO for neoprene;  iv. teflon (4), bakelite (5.3);  v. LDP: branched, 1000–2000 atm, free radical; HDP: linear, Ziegler–Natta, 6–7 atm;  vi. teflon (4);  vii. a. linear (polyacrylonitrile), b. branched, c. cross-linked (bakelite)."],
         ["5", "i. polythene (4);  ii. yes – synthetic rubbers resist oil, heat and abrasion better;  iii. Buna-S: abrasion resistant, tyres; neoprene: oil/petrol resistant;  iv. isoprene → polyisoprene;  v. free-radical mechanism (2.3)."]], widths=[2, 15]); N.shade_header()
N.para("<i>Note:</i> the caprolactam ring is seven-membered – six carbons and one nitrogen.")
N.h1("Quick Revision")
N.table([["Polymer", "Monomer(s)", "Type"], ["Polythene", "ethene", "addition, thermoplastic"], ["PVC / orlon / teflon", "CH₂=CHCl / CH₂=CHCN / CF₂=CF₂", "addition"], ["Nylon 6,6", "adipic acid + hexamethylenediamine", "condensation, fibre"], ["Nylon 6", "ε-caprolactam", "ring opening, fibre"], ["Terylene", "ethylene glycol + terephthalic acid", "condensation, polyester"], ["Bakelite", "phenol + HCHO", "condensation, thermosetting"], ["Buna-S / Buna-N", "butadiene + styrene / acrylonitrile", "copolymer rubbers"], ["Neoprene", "chloroprene", "addition rubber"], ["Natural rubber", "isoprene (cis)", "vulcanise with S"], ["PHBV, nylon 2–6", "hydroxy acids / amino acids", "biodegradable"]], widths=[4, 7, 6]); N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Monomer of natural rubber", ["butadiene", "isoprene", "chloroprene", "styrene"], "b"), ("Ziegler–Natta catalyst", ["Et₃Al + TiCl₄", "Pd/C", "V₂O₅", "Ni"], "a"), ("Nylon 6,6 is formed from", ["caprolactam", "adipic acid + hexamethylenediamine", "glycol + terephthalic acid", "phenol + HCHO"], "b"), ("Thermosetting polymer", ["polythene", "PVC", "bakelite", "nylon"], "c"),
        ("Vulcanising agent of neoprene", ["sulfur", "MgO", "CS₂", "peroxide"], "b"), ("Dacron is", ["polyamide", "polyester", "polyolefin", "rayon"], "b"), ("Buna-S contains butadiene : styrene in", ["25:75", "50:50", "75:25", "90:10"], "c"), ("Ebonite contains sulfur about", ["5 %", "10 %", "20 %", "40–45 %"], "d"),
        ("Biodegradable polymer", ["PVC", "PHBV", "teflon", "polythene"], "b"), ("Free-radical polymerisation termination occurs by", ["adding monomer", "combination of two radicals", "heating", "loss of H₂O"], "b")])
N.answer_key()
N.coverage(["Problem 15.1", "Problem 15.2", "initiation", "propagation", "termination", "vulcanisation", "Ziegler–Natta", "novolac", "nylon 6,6", "nylon 6", "terylene", "bakelite", "neoprene", "Buna-S", "viscose", "PHBV", "nylon 2–nylon 6", "thermosetting", "elastomers", "isoprene"])
out = os.path.join(ROOT, "NOTES", "C12_Ch15_Polymer_Chemistry", "C12_Ch15_Polymer_Chemistry_Notes.docx")
print(N.save(out, "Introduction to Polymer Chemistry – Notes"))
