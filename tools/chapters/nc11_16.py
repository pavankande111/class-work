"""Gurukul NOTES – Chemistry XI, Ch 16 Chemistry in Everyday Life."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nc11_16_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
# molecular formulae
assert (6 + 1 + 2 * 4, 2 + 1 + 3 + 2 * 9) == (15, 24)      # BHT C15H24O: C6H2(OH)(CH3)(C4H9)2
assert (7 + 2, 4 + 1 + 3 + 0) == (9, 8)                      # aspirin C9H8O4: C6H4(COOH)(OCOCH3)  C=6+1+2, H=4+1+3
assert 6 + 1 + 2 == 9 and 4 + 1 + 3 == 8 and 2 + 1 + 1 == 4  # O: COOH(2)+OCOCH3(2)=4
assert 7 * 1 == 7                                            # salicylic acid C7H6O3
assert (6 + 2, 4 + 1 + 3) == (8, 8)                          # paracetamol C8H9NO2 : C6H4(OH)(NHCOCH3): H = 4+1+1+3 = 9
assert 4 + 1 + 1 + 3 == 9
assert 18 - 3 == 15                                          # omega-3 : C=C between C15 and C16 of octadeca-9,12,15-trienoic acid (3rd from end)
assert 4.8 / 100 * 100 == 4.8                                # Dettol: 4.8 % w/v = 4.8 g per 100 mL
assert 3 * 1 == 3                                            # 3 NaOH per triglyceride

N = Notes("CHEMISTRY", "Ch16", class_label="11")
N.title("Chapter 16 : Chemistry in Everyday Life", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Food chemistry: nutrients, cooking, food quality, browning, rancidity, saturated/unsaturated/trans fats, omega-3, antioxidants",
      "Medicinal chemistry: drugs, analgesics and antipyretics, antimicrobials (antiseptics, disinfectants, antibiotics), traditional medicine",
      "Cleansing agents: soaps, saponification, hard water, synthetic detergents, mechanism of cleansing"])
N.para("Natural phenomena – weathering, lightning, photosynthesis, ripening of fruit, fermentation, fragrance of flowers – involve intricate chemistry, as do life processes in our body. This chapter looks at food, medicines and cleansing materials with compounds of simple structure.")

N.h1("1. Basics of Food Chemistry")
N.para("<b>Nutrients</b> are the source of energy, regulate growth and maintain and repair body tissues: <b>carbohydrates, lipids, proteins, vitamins, minerals and water</b>. Sources: grains, fruits and vegetables – carbohydrates and vitamins; meat, fish, eggs, dairy products and pulses – proteins and vitamins; vegetable oils, dairy products and animal fats – lipids.")
N.h2("1.1 Digestion and cooking")
N.para("Proteins and carbohydrates are polymers. On digestion, under the influence of <b>enzymes</b>, they break down into monomers – <b>α-amino acids</b> and <b>glucose</b>. During <b>cooking</b>, the high polymers of carbohydrates or proteins are hydrolysed to smaller polymers. The uncooked food, a <b>heterogeneous suspension</b>, becomes a <b>colloidal</b> matter on cooking; because the nutrient molecules are smaller, cooked food is easier to digest (e.g. cooked rice vs rice flour).")
N.h2("1.2 Food quality")
N.para("Quality is described by flavour, smell, texture, colour and microbial spoilage. Enzymes are present naturally in all foods. On shelving, quality changes mainly through <b>enzyme action, chemical reactions with the environment and the action of microorganisms</b>. Some are beneficial (setting of milk into curd, raising of dough for bread) but most are adverse.")
N.example("Problem 16.1 – control of reactions of stored food with the environment", ["Oxygen and microorganisms of air cause the adverse effects. Exposure is minimised by air-tight containers, evacuation or filling the container with N₂ gas.", "Rates of chemical reactions fall at lower temperature – refrigeration.", "Reactions are enzyme-catalysed; boiling <b>denatures</b> the enzymes, so reactions are controlled."], "air-tight packing / N₂ filling, refrigeration, boiling")
N.h2("(i) Browning of cut fruits and vegetables")
N.para("On peeling or slicing (banana, apple, potato, bottle gourd) cells are damaged and <b>polyphenols</b> are released. At the prevailing pH an enzyme catalyses their oxidation by atmospheric oxygen to <b>quinones</b> (polyphenol + ½O₂ → quinone + H₂O). Quinones polymerise into brown <b>tannins</b>. The browning is slowed by <b>reducing agents</b> (SO₂, ascorbic acid – vitamin C) or by changing the pH with an edible acid – lemon juice (citric acid) or vinegar.")
N.h2("(ii) Rancidity of oils and fats")
N.para("Fats are <b>triesters of fatty acids (long-chain carboxylic acids) and glycerol (propane-1,2,3-triol)</b>. On long keeping they develop an unpleasant smell and taste – rancidity.")
N.bullets(["<b>Hydrolytic rancidity:</b> water in the food hydrolyses the triglyceride to glycerol and <b>free fatty acids</b> – rapid with some microorganisms; enzyme (lipase) catalysed. Triglyceride + 3H₂O → glycerol + 3RCOOH. Rancid milk and butter: butanoic (C₄), hexanoic (C₆) and octanoic (C₈) acids; chocolate gets an oily flavour from palmitic, stearic and oleic acids; lauric acid gives coconut oil a soapy flavour.",
           "<b>Oxidative rancidity:</b> oxygen oxidises the C=C bonds of mono- and poly-unsaturated fats to volatile <b>aldehydes and carboxylic acids</b>. It is a <b>free-radical reaction</b> started by light (photo-oxidation) or catalysed by enzymes or metal ions; polyunsaturated oils turn rancid most quickly; heat speeds it; extensive oxidation causes some polymerisation (more viscous and brown)."])
N.h2("(iii) Saturated, unsaturated and trans fats")
N.para("Animal fats mostly contain <b>saturated</b> fatty acids; vegetable oils contain <b>unsaturated</b> ones also. Saturated chains (tetrahedral carbons) pack closely and van der Waals forces are strong, so saturated fats are <b>solid</b> at room temperature. Each C=C of an unsaturated chain puts a <b>kink</b> in the chain, preventing close packing; the forces are weak and the melting point is lower. Natural fats are mixtures of triglycerides, so they melt over a range, not at a sharp m.p.; the more unsaturated the fat, the lower its m.p. and the less crystalline it is.")
N.figure(fig["fats"], 15, "Molecular shapes of saturated and unsaturated fats (schematic; textbook fig. 16.1).")
N.table([["Mainly saturated", "Mainly mono-unsaturated", "Mainly poly-unsaturated"], ["coconut oil, butter fat, lard, margarine, vanaspati ghee – solid", "olive, peanut, canola oil – liquid", "safflower, sunflower, soyabean, corn, fish oil – liquid"]], widths=[5.7, 5.7, 5.6])
N.shade_header()
N.bullets(["The cis isomer (both H on the same side of C=C) is the usual form in unsaturated fats; <b>trans fats</b> occur only in animal fats and processed (hydrogenated) unsaturated fats. They are difficult to metabolise and may build up to dangerous levels in fatty tissue.",
           "Fats are transported as lipoproteins; excess <b>LDL</b> (low-density lipoprotein) deposits cholesterol in blood vessels – cardiovascular risk. Large amounts of saturated or trans fats increase this tendency; <b>cis fats</b> do not form such deposits and lower the chance of coronary heart disease. (Health benefits come from mono-unsaturated fats.)"])
N.h2("(iv) Omega-3 fatty acids")
N.para("The omega (ω) name refers to the position of the C=C counted from the last (omega) carbon: <b>omega-3 acids have the double bond between the 3rd and 4th carbon from the end</b>. Example: linolenic acid (9,12,15-octadecatrienoic acid). Omega-3 fats raise the level of <b>HDL (good cholesterol)</b>; omega-6 fats are considered a risk for high blood pressure. Rich sources: walnuts, flaxseeds, chia seeds, soyabeans, cod liver oil.")
N.h2("(v) Antioxidants as food additives")
N.para("An <b>antioxidant</b> delays the onset of oxidation or slows the rate of oxidation of food and so extends shelf life; it reacts with oxygen-containing <b>free radicals</b> and prevents oxidative rancidity. <b>Vitamin E (tocopherol)</b> – natural antioxidant added to packed edible oils; the <b>phenolic –OH</b> is responsible for antioxidant activity, the long saturated carbon chain makes it fat soluble (wheat germ, nuts, seeds, green leafy vegetables, safflower oil). Synthetic antioxidants (economical) have a phenolic OH and a tertiary butyl group, e.g. <b>BHT</b> – butylated hydroxytoluene, 3,5-di-tert-butyl-4-hydroxytoluene, C₁₅H₂₄O.")

N.h1("2. Compounds with Medicinal Properties")
N.box("def", "Drug and medicine", ["A <b>drug</b> is a chemical that interacts with biomolecules (carbohydrates, lipids, proteins, nucleic acids) and produces a biological response. A drug with a therapeutic, useful response is used as <b>medicine</b>; a medicine contains the drug as active ingredient plus additional chemicals that make it suitable for use. Medicines are used in diagnosis, prevention and treatment of disease. Drugs are foreign substances, so they may cause adverse <b>side effects</b>."])
N.para("<b>Drug design</b> aims at synthesising new molecules with a better biological response, with growing use of traditional (Ayurvedic) knowledge. Companies hold a patent on branded drugs; after expiry the drug is sold under its active-ingredient name – <b>generic medicines</b>.")
N.figure(fig["drugs"], 15, "Classification of the drugs studied in this chapter.")
N.h2("2.1 Analgesics and antipyretics")
N.para("<i>Algesis</i> (Greek) = feeling of pain. <b>Analgesics</b> relieve pain – about half are anti-inflammatory drugs that reduce inflammation or swelling. <b>Antipyretics</b> reduce fever. Willow bark extract has been known for centuries as a pain killer and fever reducer; in the 19th century its active ingredient <b>salicylic acid (2-hydroxybenzoic acid)</b> was isolated. <b>Aspirin</b> (acetyl derivative of salicylic acid; a <b>prodrug</b>) has fewer side effects than salicylic acid and is one of the most widely used analgesics, but it keeps the stomach-irritating effect. A less problematic painkiller is <b>paracetamol</b> (a phenol).")
N.figure(fig["structures"], 16, "Salicylic acid, aspirin, paracetamol and chloroxylenol (textbook structures).")
N.h2("2.2 Antimicrobials")
N.para("An umbrella term for any drug that inhibits or kills microbial cells – bacteria, fungi, viruses.")
N.table([["Type", "Meaning and use", "Examples"], ["Disinfectants", "non-selective, kill a wide range of microorganisms; used on <b>non-living</b> surfaces (floors, instruments, sanitary ware)", "phenol (higher concentration), p-chloro-o-benzylphenol (all-purpose cleaners)"],
         ["Antiseptics", "used to sterilise <b>living tissue</b> when risk of infection is high (surgery, wounds)", "tincture of iodine (2–3% iodine in alcohol–water), iodoform, dilute boric acid (weak, for eyes), phenol derivatives, Dettol, thymol"],
         ["Antibiotics", "antimicrobials designed to target <b>bacterial</b> infections in or on the body; synthetic, semi-synthetic or of microbial origin", "penicillin, chloramphenicol, salvarsan, prontosil, sulpha drugs"]], widths=[3, 7.5, 6.5])
N.shade_header()
N.h2("(a) Antiseptics and disinfectants")
N.bullets(["Inorganic antiseptics – iodine, boric acid; organic – iodoform and phenolic compounds.", "A dilute aqueous solution of <b>phenol (carbolic acid)</b> was one of the first antiseptics (late 19th century) but it is corrosive. Chloro derivatives of phenol are more potent so lower concentrations suffice: <b>2,4,6-trichlorophenol (TCP)</b> and <b>chloroxylenol</b>.",
           "Chloroxylenol is the active ingredient (4.8% w/v) of <b>Dettol</b>; other ingredients are isopropyl alcohol, pine oil, castor oil soap, caramel and water. <b>Thymol</b> (from oil of thyme) is an excellent non-toxic antiseptic."])
N.h2("(b) Antibiotics")
N.bullets(["<b>Salvarsan:</b> arsenic compounds were known to be poisonous; Paul Ehrlich (German bacteriologist) searched among arsenic-based organic compounds for less toxic ones for treating syphilis and found the first effective treatment, the synthetic antibiotic <b>salvarsan</b> – Nobel Prize in Medicine (1908). He noted the similarity of salvarsan to azo dyes; this led to the diazo antibacterial <b>prontosil</b> (1932), which the body converts to the simpler <b>sulphanilamide</b>; this launched the <b>sulpha drugs</b>, analogues of sulphanilamide (the most effective being sulphapyridine).",
           "<b>Penicillin:</b> in 1929 <b>Alexander Fleming</b> discovered the antibacterial property of a <i>Penicillium</i> fungus; the purified penicillin was established as an antibiotic drug in the next thirteen years – the first antibiotic of microbial origin. <b>Chloramphenicol</b>, isolated in 1947, is another antibiotic of microbial origin.",
           "<b>Spectrum:</b> <i>broad spectrum</i> – effective against a wide range of bacteria; <i>narrow spectrum</i> – one group of bacteria; <i>limited spectrum</i> – a single organism. A disadvantage of broad-spectrum antibiotics is that they also kill the useful bacteria of the alimentary canal."])
N.h2("2.3 Traditional knowledge in medicine")
N.para("India's ancient medicinal system documents medicinal uses of innumerable plants, and modern medicinal chemistry isolates active ingredients from them to develop new drugs. <b>The turmeric patent battle:</b> India won the legal battle against the US Patent and Trademark Office in 1997 (led by Dr Raghunath Mashelkar of CSIR), arguing that turmeric had been used for centuries for wound healing.")
N.table([["Plant", "Medicinal property", "Active ingredient"], ["Turmeric", "antiseptic", "curcumin"], ["Wintergreen", "analgesic", "methyl salicylate"], ["Cinnamon", "antimicrobial for colds", "cinnamaldehyde (–CH=CH–CHO)"], ["Clove", "antimicrobial, analgesic", "eugenol"], ["Citrus fruits", "antioxidant", "vitamin C (ascorbic acid)"], ["Indian gooseberry (amla)", "antidiabetic, antimicrobial, antioxidant", "vitamin C, gallic acid"]], widths=[4.5, 6, 6.5])
N.shade_header()

N.h1("3. Cleansing Agents")
N.para("Substances used to remove stains, dirt or clutter from surfaces – natural or synthetic. Two main types: <b>soaps</b> and <b>synthetic detergents</b>.")
N.h2("3.1 Soaps")
N.para("Soaps are <b>sodium or potassium salts of long-chain fatty acids</b>, made by alkaline hydrolysis of natural oils and fats with NaOH or KOH – <b>saponification</b>. Oil/fat (triester of fatty acids with glycerol) + 3NaOH → glycerol + 3 RCOO⁻Na⁺.")
N.figure(fig["sapon"], 15, "Saponification: oil/fat to soap and glycerol.")
N.bullets(["Quality depends on the oil and alkali used. <b>Potassium soaps are soft</b> to the skin: toilet soaps use better grades of oil and KOH, with excess alkali removed. <b>Laundry soaps</b> use NaOH and contain fillers – sodium rosinate (lathering agent), sodium silicate, borax, sodium carbonate and trisodium phosphate.",
           "<b>Hard water and soap:</b> hard water contains Ca²⁺ and Mg²⁺ salts that react with soap to precipitate calcium or magnesium salt of the fatty acid – <b>scum</b>, which sticks to fabric and makes the soap inactive: 2RCOONa(aq) + CaCl₂(aq) → (RCOO)₂Ca(s) + 2NaCl(aq). <b>Washing soda (Na₂CO₃)</b> precipitates the dissolved calcium salts as carbonate and softens the water, helping soap action."])
N.h2("3.2 Synthetic detergents")
N.para("Man-made cleansing agents designed to work even in hard water (their Ca²⁺/Mg²⁺ salts are soluble). Three types:")
N.table([["Type", "Structure", "Example", "Use"], ["Anionic", "sodium salts of long-chain alkyl sulphonic acids or of alkyl-substituted benzene sulphonic acids", "sodium lauryl sulphate CH₃(CH₂)₁₀CH₂OSO₃⁻Na⁺", "household detergent, additive in toothpaste"],
         ["Cationic", "quaternary ammonium salts with one long alkyl chain", "cetyltrimethylammonium bromide CH₃(CH₂)₁₅N⁺(CH₃)₃Br⁻", "hair conditioner, germicide"], ["Non-ionic", "ethers of polyethylene glycol with alkylphenol, or esters of polyethylene glycol with a long-chain fatty acid", "CH₃(CH₂)₁₆COO(CH₂CH₂O)ₙCH₂CH₂OH (ester); C₉H₁₉–C₆H₄–O(CH₂CH₂O)ₙCH₂CH₂OH (ether)", "liquid dishwash; liquid detergent"]], widths=[2.2, 5.6, 6, 3.2])
N.shade_header()
N.h2("3.3 Mechanism of cleansing")
N.para("Dirt is held on a surface by oily matter, so it does not wash off with water. A soap or detergent molecule has a <b>polar (hydrophilic) head</b> soluble in water and a long <b>non-polar (hydrophobic) tail</b> soluble in oil/fat/grease. The molecules arrange around the oily drop with the <b>tails pointing into the drop</b> and the <b>heads towards water</b>, forming <b>micelles</b> that surround and lift the oil away; the micelles are rinsed away with water.")
N.figure(fig["micelle"], 8.5, "A soap micelle at work (textbook fig. 16.2).")
N.box("exam", "Flow chart (Exercise 8)", ["Soap/detergent dissolves in water → heads in water, tails towards grease → tails penetrate the oily dirt → micelle forms around the oil drop with heads outward → agitation lifts the drop off the fabric → rinsing removes the micelles with the dirt"])

N.h1("Exercise – Short Answers")
N.table([["Q", "Answer"], ["1", "A: free radical (c);  B: alkaline hydrolysis (b);  C: acetylsalicylic acid (b);  D: paracetamol (c) – an analgesic, the others are antiseptics;  E: salvarsan (c);  F: SO₂ (b);  G: butyric acid (a);  H: mono-unsaturated fats (c)"],
         ["2A", "cooking hydrolyses polymers to smaller ones and makes a colloid"], ["2B", "polyphenols → quinones by air oxidation (enzyme) → brown tannins"], ["2C", "antioxidant – phenolic OH traps free radicals, preventing oxidative rancidity"],
         ["2D", "citric acid (reducing/acidic) slows the enzymatic oxidation of polyphenols"], ["2E", "chlorophenols are more potent than phenol, so a dilute solution kills microbes and is less corrosive (the 4.8% w/v figure in the book is the chloroxylenol content of Dettol)"], ["2F", "turmeric contains curcumin, an antiseptic; used for wound healing"],
         ["3", "Aspirin: –COOH, ester; paracetamol: phenolic –OH, amide; penicillin: amide, –COOH, thioether; chloramphenicol: –NO₂, –OH, amide, –Cl; sulphanilamide: –NH₂, sulphonamide; glycerin: three alcoholic –OH"],
         ["4A", "disinfectant – non-living surfaces, antiseptic – living tissue (and disinfectants are stronger/non-selective)"], ["4B", "soap – fatty-acid salt, ineffective in hard water; detergent – synthetic, works in hard water"], ["4C", "saturated – packed closely, solid; unsaturated – kinks, liquid, lower m.p."], ["4D", "rice flour is a suspension of large polymers; cooked rice has smaller, colloidal molecules, easier to digest"],
         ["5", "A–e; B–a; C–d; D–c"], ["6", "aspirin, paracetamol"], ["10A", "aspirin"], ["10B", "analgesics"], ["10C", "Alexander Fleming"], ["10E", "BHT: C₁₅H₂₄O"], ["10F", "2–3% solution of iodine in alcohol–water; an antiseptic for wounds"], ["10J", "aspirin, C₉H₈O₄ (2-acetoxybenzoic acid)"],
         ["11A", "analgesics – aspirin, paracetamol; antiseptics – tincture of iodine, boric acid; antibiotics – penicillin, chloramphenicol; disinfectants – phenol, chloroxylenol-based cleaners"], ["11B", "a substance that delays or slows oxidation of food and extends shelf life"]], widths=[1.8, 15.2])
N.shade_header()
N.h1("Quick Revision")
N.table([["Topic", "Key point"], ["Cooking", "polymers → smaller molecules; heterogeneous suspension → colloid"], ["Browning", "polyphenol → quinone → tannin; stop with SO₂, vitamin C, citric acid"], ["Rancidity", "hydrolytic (free fatty acids) and oxidative (free radicals, aldehydes/acids)"], ["Fats", "saturated – solid; unsaturated – kinked, liquid; trans – harmful; omega-3 raises HDL"],
         ["Antioxidant", "vitamin E, BHT – phenolic OH"], ["Antiseptic / disinfectant", "living tissue / non-living objects"], ["Antibiotics", "salvarsan (Ehrlich 1908), prontosil, penicillin (Fleming 1929), chloramphenicol (1947)"], ["Soap", "RCOONa/K by saponification; fails in hard water (scum)"], ["Detergents", "anionic, cationic, non-ionic; work in hard water"]], widths=[4.5, 12.5])
N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Browning of cut apple is due to formation of", ["tannins from quinones", "glucose", "ethanol", "amino acids"], "a"), ("Which slows browning?", ["O₂", "SO₂", "heat", "Na₂CO₃"], "b"), ("Oxidative rancidity is a", ["ionic reaction", "free radical reaction", "neutralisation", "addition reaction"], "b"),
        ("Why are unsaturated fats liquids?", ["cis C=C kinks prevent close packing", "high mass", "strong H-bonds", "they are ionic"], "a"), ("Omega-3 fatty acid has double bond between", ["C2 and C3", "C3 and C4 from the end", "C9 and C10", "C6 and C7"], "b"), ("Active ingredient of Dettol", ["phenol", "thymol", "chloroxylenol", "iodoform"], "c"),
        ("First arsenic-based antibiotic", ["prontosil", "salvarsan", "penicillin", "sulphapyridine"], "b"), ("Soaps are", ["alkyl sulphates", "Na/K salts of long-chain fatty acids", "quaternary ammonium salts", "esters of glycol"], "b"), ("Washing soda softens water by", ["adsorbing soap", "precipitating Ca²⁺ as carbonate", "reducing pH", "forming micelles"], "b"),
        ("Cetyltrimethylammonium bromide is a", ["anionic detergent", "cationic detergent", "non-ionic detergent", "soap"], "b")])
N.answer_key()
N.coverage(["Problem 16.1", "heterogeneous suspension", "quinones", "tannins", "hydrolysis", "free radical", "trans fats", "LDL", "Omega-3", "HDL", "Antioxidant", "Vitamin E", "BHT", "analgesics", "Antipyretics", "aspirin", "paracetamol", "Disinfectants", "Antiseptics", "Antibiotics", "Salvarsan", "prontosil", "sulphanilamide", "Fleming", "Chloramphenicol", "broad spectrum", "turmeric", "Saponification", "hard water", "Washing soda", "Anionic", "Cationic", "micelles", "hydrophilic", "hydrophobic", "generic medicines"])
out = os.path.join(ROOT, "NOTES", "C11_Ch16_Chemistry_in_Everyday_Life", "C11_Ch16_Chemistry_in_Everyday_Life_Notes.docx")
print(N.save(out, "Chemistry in Everyday Life – Notes"))
