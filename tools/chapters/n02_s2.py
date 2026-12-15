"""Gurukul NOTES – Std 10 Science & Technology Part 2, Ch 2 Life Processes in Living Organisms Part 1."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
from nf import eq, check
import n02_s2_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- checks ----------------
# ATP balance of aerobic respiration of 1 glucose (book values: NADH2 = 3 ATP, FADH2 = 2 ATP)
glyc = 2 + 2 * 3                  # 2 ATP net + 2 NADH2
link = 2 * 3                      # pyruvic acid -> acetyl-CoA : 2 NADH2
krebs = 2 * (1 + 3 * 3 + 1 * 2)   # 2 turns : 1 ATP + 3 NADH2 + 1 FADH2 each
assert (glyc, link, krebs) == (8, 6, 24) and glyc + link + krebs == 38
assert 2 * 3 == 6 and 2 * 1 == 2   # per glucose : 6 NADH2 and 2 FADH2 in Krebs (2 turns)
E_aer = eq(["C6H12O6", "6O2"], ["6CO2", "6H2O"]) + " + energy (38 ATP)"
E_yeast = eq(["C6H12O6"], ["2C2H5OH", "2CO2"], "yeast (zymase)") + " + energy (2 ATP)"
E_lact = eq(["C6H12O6"], ["2C3H6O3"], "muscle cells") + " (lactic acid) + energy (2 ATP)"
E_pyr = eq(["C6H12O6"], ["2C3H4O3", "4H"]) + "   (2 pyruvic acid + 2 NADH<sub>2</sub> carry the 4 H)"
E_cit = eq(["C2H3O-SCoA", "C4H4O5", "H2O"], ["C6H8O7", "HSCoA"]) if False else None
check(["C4H4O5", "C2H4O2"], ["C6H8O7"])   # oxaloacetic (4C) + acetyl (2C) part -> citric acid (6C) atom check
kcal = 50 * 4 + 10 * 9 + 20 * 4; assert kcal == 370

N = Notes("SCIENCE & TECHNOLOGY – II", "Ch2", class_label="10")
N.title("Chapter 2 : Life Processes in Living Organisms Part – 1", "Complete notes for SSC Board  •  with CET / NEET / JEE foundation points")
N.box("key", "Chapter at a glance", ["Living organisms and life processes; nutrients and energy",
      "Cellular respiration – aerobic (glycolysis, Krebs cycle, electron transfer chain) and anaerobic (fermentation)",
      "ATP – energy currency; energy from carbohydrates, proteins, lipids; vitamins, water and fibres",
      "Cell division – mitosis (karyokinesis + cytokinesis) and meiosis (meiosis I and II, prophase-I sub-stages)"])
N.box("remember", "Can you recall? – quick answers", [
    "Food gives energy (carbohydrates, fats), body-building materials (proteins) and protection (vitamins, minerals). A <b>balanced diet</b> gives all nutrients in proper proportion.",
    "Muscles help in movement, locomotion, heartbeat, breathing, peristalsis and posture.",
    "Digestive juices contain <b>enzymes</b> that break complex food into simple absorbable substances.",
    "Excretory system removes wastes; circulatory system carries food and O<sub>2</sub> to cells for energy production.",
    "Body processes are controlled in two ways – <b>nervous control</b> and <b>chemical (hormonal) control</b>."])

# ---------------- 1 ----------------
N.h1("1. Living Organisms and Life Processes")
N.bullets(["Digestive, respiratory, circulatory, excretory and control systems work independently but in complete co-ordination.",
           "All organisms need a <b>continuous source of energy</b>. Carbohydrates, fats and lipids are the main sources; energy is harvested by the <b>mitochondria</b> of each cell.",
           "Food alone is not enough – <b>oxygen</b> is also necessary. Food and O<sub>2</sub> reach cells through the circulatory system; the control system co-ordinates everything.",
           "Each life process contributes to energy production, and each life process also <b>requires</b> energy.",
           "Plants are <b>autotrophs</b>: they make food and store the extra in fruits, leaves, stem and roots; we eat these to get nutrients."])
N.h2("Carbohydrates – the main energy source")
N.para("Sources: milk, fruits, jaggery, cane sugar, vegetables, potatoes, sweet potatoes, sweetmeats, and cereals like wheat, maize, ragi, jowar, millet, rice. "
       "<b>1 g of carbohydrate gives 4 kcal</b> of energy.", after=3)
N.box("ex", "Use your brain power – Why do players eat food during breaks?", [
    "Players eat glucose, bananas, energy bars or drink glucose water. These carbohydrates are digested and absorbed quickly; glucose is oxidised in cells to give ATP immediately, so the lost energy is restored and tiredness is reduced."])

# ---------------- 2 ----------------
N.h1("2. Living Organisms and Energy Production – Respiration")
N.para("Respiration occurs at two levels: (i) <b>body level</b> – exchange of O<sub>2</sub> and CO<sub>2</sub> between body and surroundings (breathing); "
       "(ii) <b>cellular level</b> – food is oxidised with or without oxygen to release energy.", after=3)
N.figure(fig["respiratory"], 11.5, "Human respiratory system (Fig. 2.1 – label diagram)")
N.box("ex", "Can you tell? – Glucose", [
    "A glucose molecule C<sub>6</sub>H<sub>12</sub>O<sub>6</sub> has <b>6 C, 12 H and 6 O</b> atoms.",
    "The atoms are joined by <b>covalent bonds</b> (C–C, C–H, C–O, O–H).",
    "Oxidation means <b>gain of oxygen / loss of hydrogen / loss of electrons</b>. When glucose is oxidised its bonds break, H is removed step by step and energy is released."])
N.box("def", "Definitions", [
    "<b>Cellular respiration:</b> step-by-step oxidation of glucose (food) in the cells to release energy in the form of ATP.",
    "<b>Aerobic respiration:</b> cellular respiration in the presence of oxygen; glucose is completely oxidised to CO<sub>2</sub> and H<sub>2</sub>O.",
    "<b>Anaerobic respiration:</b> cellular respiration without oxygen; glucose is incompletely oxidised; less energy is released."])
N.para("<b>Overall equation of aerobic respiration:</b>", after=1)
N.para(E_aer, align=1, after=5)
N.figure(fig["overview"], 15.0, "Three steps of aerobic respiration and their location")

N.h2("Step 1 : Glycolysis (in cytoplasm)")
N.bullets(["Occurs in the <b>cytoplasm</b>; does not need oxygen.",
           "One molecule of glucose (6C) is oxidised step by step to form <b>2 molecules each of pyruvic acid (3C), ATP, NADH<sub>2</sub> and water</b>.",
           "Pyruvic acid molecules are converted into <b>acetyl-coenzyme-A</b>; <b>2 NADH<sub>2</sub> and 2 CO<sub>2</sub></b> are released in this step.",
           "Glycolysis was discovered by <b>Gustav Embden, Otto Meyerhof and Jacob Parnas</b> (experiments on muscles) – so it is called the <b>EMP pathway</b>."])
N.para(E_pyr, align=1, after=4)

N.h2("Step 2 : Tricarboxylic acid cycle (Krebs cycle) – in mitochondria")
N.figure(fig["mitochondrion"], 11.5, "Mitochondrion – site of Krebs cycle (matrix) and electron transfer chain (inner membrane)")
N.bullets(["Both acetyl-CoA molecules enter the <b>mitochondria</b> (double membrane; inner membrane folded into cristae; inner fluid = matrix).",
           "A cyclic chain of reactions oxidises the acetyl part completely, producing <b>CO<sub>2</sub>, H<sub>2</sub>O, NADH<sub>2</sub> and FADH<sub>2</sub></b>.",
           "Discovered by <b>Sir Hans Krebs</b> (1900-1981), Nobel Prize <b>1953</b>."])
N.figure(fig["krebs"], 12.5, "Krebs cycle with reactions (one turn for one acetyl-CoA)")
N.h2("Krebs cycle – reactions in words (Exercise Q4 e)")
N.numbered(["Acetyl-CoA (2C) + oxaloacetic acid (4C) → <b>citric acid (6C)</b> (first product; CoA is released).",
            "Citric acid → isocitric acid (6C) (rearrangement).",
            "Isocitric acid → <b>α-ketoglutaric acid (5C)</b> + CO<sub>2</sub> + NADH<sub>2</sub>.",
            "α-Ketoglutaric acid → <b>succinyl-CoA (4C)</b> + CO<sub>2</sub> + NADH<sub>2</sub>.",
            "Succinyl-CoA → succinic acid (4C) + <b>ATP (GTP)</b>.",
            "Succinic acid → fumaric acid (4C) + <b>FADH<sub>2</sub></b>.",
            "Fumaric acid + H<sub>2</sub>O → malic acid (4C).",
            "Malic acid → oxaloacetic acid (4C) + <b>NADH<sub>2</sub></b>; oxaloacetic acid joins the next acetyl-CoA – the cycle continues."])
N.box("remember", "Why ‘citric acid cycle’ / ‘TCA cycle’?", ["The first product formed is <b>citric acid</b>, which has <b>three carboxylic (–COOH) groups</b> – hence citric acid cycle or tricarboxylic acid (TCA) cycle. Named Krebs cycle after its discoverer Sir Hans Krebs."])

N.h2("Step 3 : Electron transfer chain reaction (inner mitochondrial membrane)")
N.bullets(["NADH<sub>2</sub> and FADH<sub>2</sub> formed in all the above steps take part in the electron transfer chain.",
           "<b>Each NADH<sub>2</sub> gives 3 ATP; each FADH<sub>2</sub> gives 2 ATP.</b> Water molecules are also formed (oxygen is the final acceptor of electrons and H).",
           "This reaction takes place <b>only in mitochondria</b>. Thus glucose is completely oxidised to CO<sub>2</sub> and H<sub>2</sub>O with release of energy."])
N.h2("ATP account of one glucose (Exercise Q1 a – 38 ATP)")
N.table([["Step", "Direct ATP", "NADH₂ (× 3)", "FADH₂ (× 2)", "Total ATP"],
         ["Glycolysis", "2 (net)", "2 → 6", "–", "8"], ["Pyruvic acid → acetyl-CoA", "–", "2 → 6", "–", "6"],
         ["Krebs cycle (2 turns)", "2", "6 → 18", "2 → 4", "24"], ["<b>Total</b>", "4", "30", "4", "<b>38</b>"]], widths=[5.2, 2.6, 3.2, 3.0, 2.6])
N.shade_header()
N.box("remember", "Always remember", ["<b>NAD</b> – Nicotinamide adenine dinucleotide;  <b>FAD</b> – Flavin adenine dinucleotide. Both coenzymes are formed in cells and used in cellular respiration.",
      "<b>FMN</b> – Flavin mononucleotide;  <b>NADP</b> – Nicotinamide adenine dinucleotide phosphate."])

N.h2("ATP – the energy currency of the cell")
N.figure(fig["atp"], 14.0, "ATP → ADP + inorganic phosphate + energy (Fig. 2.3)")
N.bullets(["ATP = <b>Adenosine triphosphate</b>: adenine (nitrogenous base) + ribose (pentose sugar) + <b>three phosphate groups</b>.",
           "Energy is stored in the bonds joining the phosphate groups. When needed, a phosphate bond is broken: ATP → ADP + Pi + energy.",
           "ATP is stored in cells as per need and spent like money – hence <b>‘energy currency’</b> of the cell."])
N.para("<b>When carbohydrates are insufficient</b> (fasting, hunger), lipids and proteins are used: lipids → fatty acids, proteins → amino acids → <b>acetyl-CoA</b> → Krebs cycle → energy.", after=3)
N.figure(fig["energy"], 16.5, "(a) Energy from carbohydrates, fats and proteins – corrected diagram of Exercise Q5;  (b) anaerobic respiration")

N.h1("3. Anaerobic Respiration and Fermentation")
N.bullets(["Some organisms (many bacteria) <b>cannot live in presence of oxygen</b>; they perform anaerobic respiration.",
           "Two steps: <b>glycolysis + fermentation</b>. Glucose is incompletely oxidised; <b>less energy</b> (2 ATP) is obtained.",
           "<b>Fermentation:</b> pyruvic acid is converted into other organic acids or alcohol with the help of enzymes.",
           "Higher plants, animals and aerobic microbes also respire anaerobically when oxygen is depleted:",
           "Seeds germinating in <b>waterlogged soil</b> respire anaerobically;",
           "Our <b>muscle cells during exercise</b> respire anaerobically → less energy, <b>lactic acid accumulates</b> → we feel tired (muscle fatigue / cramps)."])
N.para(E_yeast, align=1, after=2)
N.para(E_lact, align=1, after=4)
N.table([["Aerobic respiration", "Anaerobic respiration"], ["Needs oxygen", "Oxygen not needed"], ["Glucose completely oxidised", "Glucose incompletely oxidised"],
         ["End products CO₂ + H₂O", "Alcohol + CO₂ or lactic acid / organic acids"], ["38 ATP per glucose", "2 ATP per glucose"],
         ["Glycolysis in cytoplasm, rest in mitochondria", "Only in cytoplasm"], ["Most plants and animals", "Yeast, many bacteria; muscle cells, RBCs"]], widths=[8.5, 8.5])
N.shade_header()
N.box("ex", "Can you tell?", ["Complete oxidation of glucose occurs in <b>aerobic</b> respiration.", "The organelle necessary for complete oxidation is the <b>mitochondrion</b>."])

# ---------------- 4 ----------------
N.h1("4. Energy from Different Food Components")
N.h2("Carbohydrates")
N.para("4 kcal/g. Excess carbohydrates are stored in the <b>liver and muscles as glycogen</b>.", after=3)
N.h2("Proteins")
N.bullets(["Proteins are macromolecules formed by bonding together many <b>amino acids</b>. Proteins of animal origin are called <b>‘first class’ proteins</b>.",
           "<b>1 g of protein gives 4 kcal.</b> Digestion gives amino acids, which are absorbed and carried by blood to every cell; cells build the proteins they need."])
N.figure(fig["proteins"], 12.5, "Proteins made from amino acids in different organs (Fig. 2.4)")
N.box("remember", "Always remember", ["Excess amino acids are <b>not stored</b>; they are broken down and the ammonia formed is eliminated. If needed, they are converted to glucose by <b>gluconeogenesis</b>.",
      "Plants make all necessary amino acids from minerals <i>de novo</i>. <b>RUBISCO</b> (enzyme in chloroplasts) is the <b>most abundant protein in nature</b>."])
N.h2("Lipids")
N.bullets(["Lipids are formed by a specific chemical bond (ester bond) between <b>fatty acids and alcohol</b> (glycerol). Digestion converts them back into fatty acids and alcohol.",
           "Uses of fatty acids: <b>phospholipids</b> for the plasma membrane; hormones like <b>progesterone, estrogen, testosterone, aldosterone</b>; the covering (myelin sheath) around axons.",
           "<b>1 g of lipid gives 9 kcal</b> – the highest. Excess lipids are stored in <b>adipose connective tissue</b>."])
N.example("A meal contains 50 g carbohydrate, 10 g fat and 20 g protein. Find the energy obtained.",
          ["Energy = 50 × 4 + 10 × 9 + 20 × 4", "= 200 + 90 + 80 kcal"], "370 kcal")
N.h2("Vitamins")
N.bullets(["Vitamins are a group of heterogeneous compounds, each essential for proper working of body processes. Six main types: A, B, C, D, E, K.",
           "<b>Fat-soluble:</b> A, D, E, K.   <b>Water-soluble:</b> B and C.",
           "<b>Riboflavin (B<sub>2</sub>)</b> is needed to make FADH<sub>2</sub> and <b>nicotinamide (B<sub>3</sub>)</b> to make NADH<sub>2</sub> – hence vitamins are needed for glycolysis and Krebs cycle."])
N.table([["Vitamin", "Deficiency disease / symptom"], ["A (retinol)", "Night blindness – cannot see in dim light"], ["B₁ (thiamine)", "Beriberi; neuritis (inflamed nerves, also B₆)"],
         ["B₂ (riboflavin)", "Mouth ulcers, cracks at corners of lips, sore tongue"], ["B₃ (niacin / nicotinamide)", "Pellagra – dermatitis, diarrhoea, dementia"],
         ["B₁₂, folic acid", "Anaemia (pernicious / megaloblastic)"], ["C (ascorbic acid)", "Scurvy – bleeding gums, slow wound healing"],
         ["D (calciferol)", "Rickets in children – soft, bent bones"], ["K", "Delayed clotting of blood"]], widths=[5.5, 11.5])
N.shade_header()
N.box("ex", "Think – answers", ["Ulcers / inflammation in the mouth (cannot eat hot food) – deficiency of <b>vitamin B<sub>2</sub> (riboflavin)</b> (and other B-complex).",
      "Difficulty in night vision from childhood – deficiency of <b>vitamin A</b> (night blindness)."])
N.h2("Water and fibres")
N.bullets(["Our body has about <b>65–70% water</b>; each cell contains <b>70%</b> water (w/w); blood plasma has <b>90%</b> water. Even a little loss of water disturbs cell functions – water is an essential nutrient.",
           "<b>Fibres</b> cannot be digested but help in digestion of other food and egestion of undigested matter (prevent constipation). Sources: leafy vegetables, fruits, cereals."])
N.box("ex", "Use your brain power – water", ["<b>Dryness of mouth</b> – the body is losing water (dehydration); thirst signals the need for water.",
      "<b>ORS (salt + sugar + water)</b> in loose motions – restores lost water and salts (electrolytes); sugar helps absorption of salt and gives energy.",
      "<b>Sweating</b> in summer and exercise – evaporation of sweat cools the body (temperature regulation); water and salts lost must be replaced."])

# ---------------- 5 ----------------
N.h1("5. Cell Division – An Essential Life Process")
N.box("ex", "Can you tell? – answers", ["Cells of injured tissue divide (by mitosis) and <b>new cells are formed</b> during wound healing.",
      "Plucking flowers injures plants; the wound is healed by division of cells at the site (and secretion of protective substances).",
      "Growth occurs by <b>increase in number of cells</b> by mitosis (and cell enlargement).",
      "New individuals form by reproduction – gametes are produced by <b>meiosis</b>; the zygote grows by mitosis."])
N.bullets(["Because of cell division, a new organism forms from an existing one, a multicellular organism grows, and a worn-out (emaciated) body is restored.",
           "<b>Mitosis</b> occurs in <b>somatic cells and stem cells</b>; <b>meiosis</b> occurs in <b>germ cells</b>.",
           "Before any division, the cell <b>doubles its chromosome material</b> (2n → 4n, i.e. each chromosome now has two sister chromatids)."])
N.figure(fig["chromosome"], 6.5, "Structure of a chromosome (Fig. 2.5)")
N.box("def", "Use your brain power – terms", [
    "<b>Diploid (2n) cell:</b> has two sets of chromosomes – a pair of each type (one from each parent), e.g. somatic cells; human 2n = 46.",
    "<b>Haploid (n) cell:</b> has one set – a single chromosome of each type, e.g. gametes; human n = 23.",
    "<b>Homologous chromosomes:</b> a pair of chromosomes similar in size, shape and gene sequence, one from the mother and one from the father.",
    "<b>Gametes are haploid</b> because they are formed by meiosis; on fertilisation n + n restores 2n in the zygote, keeping chromosome number constant in a species.",
    "Haploid cells are formed by <b>meiosis</b>. Importance: maintain chromosome number across generations and produce genetic variation."])

N.h2("Mitosis")
N.para("Mitosis takes place in two main steps: <b>karyokinesis</b> (division of nucleus) and <b>cytokinesis</b> (division of cytoplasm). Karyokinesis has four phases.", after=3)
N.figure(fig["mitosis"], 17.0, "Stages of mitosis (2n = 4 shown; red = maternal, blue = paternal)")
N.table([["Phase", "Main events"],
         ["A. Prophase", "Thin thread-like chromosomes condense – short and thick; sister chromatids visible. Centrioles duplicate and move to opposite poles. Nuclear membrane and nucleolus start disappearing."],
         ["B. Metaphase", "Nuclear membrane completely disappears. Chromosomes fully condensed, clearly visible. All chromosomes arranged parallel to the <b>equatorial plane</b>. Spindle fibres form between centromere and both centrioles."],
         ["C. Anaphase", "Centromeres split; sister chromatids separate and are pulled to opposite poles by spindle fibres – now called <b>daughter chromosomes</b>. They look like a <b>bunch of bananas</b>."],
         ["D. Telophase", "Chromosomes decondense (thin, invisible). Nuclear membrane forms around each set → two daughter nuclei; nucleolus reappears; spindle fibres disappear."],
         ["Cytokinesis", "Animal cell: a <b>notch</b> at the equator deepens and divides the cell. Plant cell: a <b>cell plate</b> forms along the midline. Two daughter cells (2n) form."]], widths=[3.2, 13.8])
N.shade_header()
N.para("<b>Importance of mitosis:</b> growth of the body, restoration of worn-out body, wound healing, formation of blood cells; daughter cells are genetically identical to the parent.", after=4)
N.activity("Observing mitosis in onion root tip (Try this)", ["Apparatus: conical flask, glass slides, cover slips, forceps, compound microscope, watch glass. Materials: medium-sized onion, iodine solution.",
           "Keep the onion on a conical flask of water so that its base touches water; observe roots after 4–5 days.",
           "Cut tips of some roots, put them in a watch glass and add a few drops of iodine.",
           "Place one root tip on a slide, press with forceps, add 1–2 drops of water and place a cover slip without trapping air.",
           "Observe under the compound microscope and sketch the phase seen. Root tips (meristem) divide actively, so many stages of mitosis are seen."])
N.figure(fig["onion"], 9.5, "Preparing an onion root-tip slide")

N.h2("Meiosis")
N.bullets(["Occurs in germ cells for <b>gamete production and spore formation</b>; completed in two stages – <b>meiosis I and meiosis II</b>.",
           "<b>Meiosis I (reductional):</b> crossing over / recombination occurs between homologous chromosomes; then <b>homologous chromosomes (not sister chromatids)</b> separate → two haploid cells.",
           "<b>Meiosis II</b> is just like mitosis: recombined sister chromatids separate → <b>four haploid (n) daughter cells</b> from one diploid (2n) cell.",
           "Due to crossing over, all four daughter cells are <b>genetically different</b> from the parent cell and from each other."])
N.figure(fig["meiosis"], 16.0, "Meiosis I and II (2n = 4 → four n = 2 cells)")
N.h2("Five stages of prophase-I (Exercise Q5 c)")
N.figure(fig["prophase1"], 17.0, "Sub-stages of prophase-I of meiosis")
N.table([["Sub-stage", "Events"], ["1. Leptotene", "Chromosomes become visible as long, thin threads; condensation begins."],
         ["2. Zygotene", "Homologous chromosomes come together and pair – <b>synapsis</b>."],
         ["3. Pachytene", "Each pair (bivalent) shows 4 chromatids (tetrad). <b>Crossing over</b> – exchange of segments between non-sister chromatids → <b>genetic recombination</b>."],
         ["4. Diplotene", "Homologous chromosomes begin to separate but remain joined at points of crossing over – <b>chiasmata</b>."],
         ["5. Diakinesis", "Chromosomes become most condensed; chiasmata move to ends; nucleolus and nuclear membrane disappear; spindle forms."]], widths=[3.4, 13.6])
N.shade_header()
N.table([["Mitosis", "Meiosis"], ["Somatic cells and stem cells", "Germ cells (reproductive cells)"], ["One division", "Two divisions (meiosis I and II)"],
         ["2 daughter cells", "4 daughter cells"], ["Daughter cells diploid (2n)", "Daughter cells haploid (n)"], ["No crossing over", "Crossing over in prophase-I (pachytene)"],
         ["Daughter cells identical to parent", "Daughter cells genetically different"], ["Growth, repair, wound healing", "Gametes and spores; variation"]], widths=[8.5, 8.5])
N.shade_header()

# ---------------- exercise ----------------
N.h1("Textbook Exercise – Answer Points")
N.h2("Q1. Fill in the blanks and explain")
N.numbered(["After complete oxidation of a glucose molecule, <b>38</b> ATP molecules are formed (see ATP table).",
            "At the end of glycolysis, <b>2 molecules of pyruvic acid</b> are obtained (with 2 ATP, 2 NADH<sub>2</sub>, 2 H<sub>2</sub>O).",
            "Genetic recombination occurs in the <b>pachytene</b> phase of prophase of meiosis-I (crossing over).",
            "All chromosomes are arranged parallel to the equatorial plane in <b>metaphase</b> of mitosis.",
            "For formation of plasma membrane, <b>phospholipid</b> molecules are necessary (made from fatty acids).",
            "Our muscle cells perform <b>anaerobic</b> respiration during exercise (lactic acid forms)."])
N.h2("Q2. Definitions")
N.bullets(["<b>Nutrition:</b> the process of taking in food and using it for energy, growth, repair and maintenance of the body.",
           "<b>Nutrients:</b> substances in food that are used by the body – carbohydrates, proteins, lipids, vitamins, minerals, water and fibres.",
           "<b>Proteins:</b> macromolecules formed by bonding together many amino acids (by peptide bonds); give 4 kcal/g; body-building nutrients.",
           "<b>Cellular respiration:</b> step-by-step oxidation of glucose in cells to release energy as ATP.",
           "<b>Aerobic respiration:</b> complete oxidation of glucose in presence of oxygen to CO<sub>2</sub>, H<sub>2</sub>O and 38 ATP.",
           "<b>Glycolysis:</b> step-by-step oxidation of one glucose molecule into two molecules of pyruvic acid in the cytoplasm, with 2 ATP, 2 NADH<sub>2</sub> and 2 H<sub>2</sub>O."], sym="▪")
N.h2("Q3. Distinguish")
N.table([["Glycolysis", "TCA (Krebs) cycle"], ["Occurs in cytoplasm", "Occurs in mitochondrial matrix"], ["Linear chain of reactions", "Cyclic chain of reactions"],
         ["Glucose → 2 pyruvic acid", "Acetyl-CoA completely oxidised to CO₂"], ["Common to aerobic and anaerobic respiration", "Only in aerobic respiration"],
         ["2 ATP, 2 NADH₂; no CO₂", "Per glucose 2 ATP, 6 NADH₂, 2 FADH₂, 4 CO₂"], ["EMP pathway – Embden, Meyerhof, Parnas", "Discovered by Sir Hans Krebs"]], widths=[8.5, 8.5])
N.shade_header()
N.para("(b) Mitosis vs meiosis and (c) aerobic vs anaerobic – see the tables in Sections 5 and 3.", after=4)
N.h2("Q4. Give scientific reasons")
N.bullets(["<b>(a) Oxygen is necessary for complete oxidation of glucose:</b> in the electron transfer chain O<sub>2</sub> is the final acceptor of electrons and hydrogen from NADH<sub>2</sub>/FADH<sub>2</sub>, forming water. Without O<sub>2</sub> the chain and Krebs cycle stop, glucose is only partly oxidised (to lactic acid/alcohol) and only 2 ATP form.",
           "<b>(b) Fibres are important nutrients:</b> though not digested, they add bulk, help digestion of other food and egestion of undigested matter, preventing constipation.",
           "<b>(c) Cell division is an important property:</b> it forms new organisms from existing ones (reproduction), helps growth of multicellular organisms, and restores worn-out body / heals wounds.",
           "<b>(d) Higher plants and animals sometimes respire anaerobically:</b> when oxygen is depleted – seeds in waterlogged soil, muscle cells during heavy exercise – they get energy by glycolysis + fermentation.",
           "<b>(e) Krebs cycle is also called citric acid cycle:</b> the first product of the cycle is citric acid (a tricarboxylic acid)."], sym="▪")
N.h2("Q5. Answer in detail – points")
N.bullets(["<b>(a) Glycolysis:</b> location, glucose → 2 pyruvic acid + 2 ATP + 2 NADH<sub>2</sub> + 2 H<sub>2</sub>O; pyruvic acid → acetyl-CoA (2 NADH<sub>2</sub>, 2 CO<sub>2</sub>); EMP pathway.",
           "<b>(b) Mitosis:</b> draw Fig. of mitosis; explain prophase, metaphase, anaphase, telophase and cytokinesis (table); importance.",
           "<b>(c) Prophase-I:</b> draw five sub-stages; leptotene, zygotene, pachytene, diplotene, diakinesis.",
           "<b>(d) Life processes and growth:</b> nutrition supplies raw materials; respiration gives ATP; circulation transports food, O<sub>2</sub>, hormones; excretion removes wastes; control and co-ordination regulate everything; cell division (mitosis) increases cell number – together they bring about growth and development.",
           "<b>(e) Krebs cycle with reaction:</b> draw the cycle diagram and write the 8 steps above.",
           "<b>Q5 (diagram):</b> the given diagram is wrong – correct one: Carbohydrates → glycolysis → pyruvic acid → acetyl-CoA; Lipids (fats) → fatty acids → acetyl-CoA; Proteins → amino acids → acetyl-CoA; acetyl-CoA → Krebs cycle → CO<sub>2</sub> + H<sub>2</sub>O + energy (Fig. above)."], sym="▪")
N.box("act", "Project / ICT", ["Prepare slides of various stages of mitosis (onion root tip) and observe them under a compound microscope.",
      "Collect information on symptoms of night blindness, rickets, beriberi, neuritis, pellagra, anaemia and scurvy (vitamin table above).",
      "<b>Coenzymes:</b> non-protein organic molecules (often made from vitamins, e.g. NAD from B<sub>3</sub>, FAD from B<sub>2</sub>) that help enzymes work."])

N.h1("Quick Revision – One-line Answers")
N.table([["Question", "Answer"], ["Energy currency of the cell", "ATP"], ["Site of glycolysis", "Cytoplasm"], ["Site of Krebs cycle", "Mitochondrial matrix"],
         ["ATP from one NADH₂ / FADH₂", "3 / 2"], ["Net ATP in aerobic respiration of 1 glucose", "38"], ["Energy from 1 g lipid", "9 kcal"],
         ["Most abundant protein in nature", "RUBISCO"], ["Storage form of carbohydrate in animals", "Glycogen (liver, muscles)"],
         ["Acid causing muscle fatigue", "Lactic acid"], ["Phase with ‘bunch of bananas’ look", "Anaphase"], ["Stage of crossing over", "Pachytene"],
         ["Cell plate formation", "Cytokinesis in plant cells"]], widths=[10.5, 6.5])
N.shade_header()
N.box("board", "Board exam tips", ["Diagrams asked often: mitochondrion, Krebs cycle, ATP, mitosis stages, prophase-I sub-stages, correction diagram (Q5).",
      "Always write ATP numbers with the step: glycolysis 8, link 6, Krebs 24 → 38.",
      "For ‘distinguish’ questions give at least 4 points in table form."])
N.box("exam", "CET / NEET / JEE corner", [
    "Modern value: NADH → ≈2.5 ATP, FADH<sub>2</sub> → ≈1.5 ATP, so net ≈ 30–32 ATP per glucose (NCERT XI). For SSC write <b>38</b>.",
    "Krebs cycle: 1 acetyl-CoA gives 3 NADH, 1 FADH<sub>2</sub>, 1 GTP/ATP, 2 CO<sub>2</sub>. Pyruvate → acetyl-CoA by pyruvate dehydrogenase (oxidative decarboxylation).",
    "RQ (respiratory quotient) = CO<sub>2</sub> evolved / O<sub>2</sub> used: carbohydrates 1, fats ≈ 0.7, proteins ≈ 0.9.",
    "Mitosis is <b>equational</b>; meiosis I is <b>reductional</b>. Crossing over is catalysed by recombinase; chiasmata appear in diplotene.",
    "Chemistry link (JEE): fermentation of glucose by zymase – C<sub>6</sub>H<sub>12</sub>O<sub>6</sub> → 2C<sub>2</sub>H<sub>5</sub>OH + 2CO<sub>2</sub>."])

N.h1("Practice MCQs (Board + CET / NEET)")
N.n = 0
N.mcqs([("Glycolysis takes place in", ["mitochondria", "cytoplasm", "nucleus", "ribosome"], "b"),
        ("Number of ATP formed from one FADH<sub>2</sub> (as per textbook) is", ["1", "2", "3", "4"], "b"),
        ("The first product of Krebs cycle is", ["oxaloacetic acid", "citric acid", "pyruvic acid", "malic acid"], "b"),
        ("Total ATP formed by complete oxidation of one glucose (textbook) is", ["2", "36", "38", "40"], "c"),
        ("Electron transfer chain occurs in", ["cytoplasm", "outer membrane of mitochondria", "inner membrane of mitochondria", "chloroplast"], "c"),
        ("Accumulation of which substance causes muscle fatigue?", ["Pyruvic acid", "Lactic acid", "Citric acid", "Ethanol"], "b"),
        ("Energy given by 1 g of fat is", ["4 kcal", "9 kcal", "17 kcal", "2 kcal"], "b"),
        ("The most abundant protein in nature is", ["Haemoglobin", "Keratin", "RUBISCO", "Insulin"], "c"),
        ("Which vitamins are fat-soluble?", ["B and C", "A, D, E, K", "A and C", "B and K"], "b"),
        ("Chromosomes are arranged on the equatorial plane in", ["prophase", "metaphase", "anaphase", "telophase"], "b"),
        ("Crossing over occurs in", ["leptotene", "zygotene", "pachytene", "diakinesis"], "c"),
        ("Number of daughter cells formed in meiosis is", ["2", "4", "8", "1"], "b"),
        ("Cell plate is formed during cytokinesis in", ["animal cells", "plant cells", "bacteria", "RBCs"], "b"),
        ("Fermentation by yeast produces", ["lactic acid", "ethanol and CO<sub>2</sub>", "acetic acid only", "CO<sub>2</sub> and water"], "b")])
N.answer_key()
N.coverage(["glycolysis", "pyruvic acid", "Acetyl", "Krebs", "tricarboxylic", "citric acid", "electron transfer chain", "NADH", "FADH", "ATP", "ADP",
    "energy currency", "Adenosine triphosphate", "mitochondria", "cristae", "matrix", "Embden", "Meyerhof", "Parnas", "Hans Krebs", "1953",
    "aerobic", "anaerobic", "fermentation", "lactic acid", "yeast", "oxaloacetic", "α-ketoglutaric", "glycogen", "first class", "gluconeogenesis", "RUBISCO",
    "ammonia", "phospholipid", "progesterone", "adipose", "9 kcal", "4 kcal", "fat-soluble", "water-soluble", "riboflavin", "nicotinamide", "night blindness",
    "rickets", "beriberi", "pellagra", "scurvy", "neuritis", "anaemia", "70%", "90%", "fibres", "ORS", "mitosis", "meiosis", "karyokinesis", "cytokinesis",
    "prophase", "metaphase", "anaphase", "telophase", "bunch of bananas", "cell plate", "centriole", "spindle fibres", "sister chromatids", "centromere",
    "leptotene", "zygotene", "pachytene", "diplotene", "diakinesis", "crossing over", "homologous", "haploid", "diploid", "onion", "iodine",
    "FMN", "NADP", "somatic", "germ cells", "stem cells"])
out = os.path.join(ROOT, "NOTES", "S2_Ch02_Life_Processes_Part1", "S2_Ch02_Life_Processes_Part1_Notes.docx")
print(N.save(out, "Life Processes in Living Organisms Part 1 – Notes"))
