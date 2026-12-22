"""Gurukul NOTES – Biology XI, Ch 13 Respiration and Energy Transfer."""
import tempfile
from bn import *
import nb11_13_figs as F
T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
MC = "Choose the correct answer from the options given below:"
N = BNotes("BIOLOGY – XI", "Ch13", class_label="11")
N.title("Chapter 13 : Respiration and Energy Transfer", "Complete notes for NEET  •  Maharashtra Board (Std XI) topics explained inside each topic")
N.box("key", "Chapter at a glance", ["<b>One glucose, four stages:</b> glycolysis → link reaction → Krebs cycle → electron transport.", "<b>Without oxygen:</b> glycolysis → lactic acid or ethanol. Only 2 ATP.", "<b>Learn by counting:</b> carbon atoms, CO_2, NADH, FADH_2 and ATP at each stage.", "<b>NEET weight:</b> usually 1 to 3 questions: site of each stage, complexes of ETS, RQ, ATP count."])

N.h1("1. What is Respiration?")
N.para("Respiration is a <b>catabolic</b> process in which complex organic substances are <b>oxidised</b> to simple components to release biological energy. The compound that is oxidised is the <b>respiratory substrate</b>. The most common one is <b>glucose</b>; fats, proteins and organic acids can also be used.")
N.eqs(r"C_6H_{12}O_6 + 6O_2 \rightarrow 6CO_2 + 6H_2O + \mathrm{energy}\;(686\;\mathrm{kcal})")
N.box("remember", "Always remember", ["Maintenance of life requires a <b>continuous</b> supply of energy. Respiration fulfils this need.", "Breathing is only exchange of gases. Cellular respiration is the release of energy inside cells."])
N.figure(fig["stages"], 15.5, "Stages of respiration and where they occur")
N.box("act", "Use your brain power: do plants breathe like animals?", "Plants exchange O_2 and CO_2 but have no breathing organs or movements. Each part takes care of its own need through <b>stomata</b> and <b>lenticels</b>. Diffusion is enough, because most living cells lie near the surface, tissues have air spaces, and plants need less energy than animals.")

N.h1("2. ATP: the Energy Currency")
N.figure(fig["atp"], 14.5, "Structure of ATP and the ATP cycle")
N.para("When a cell needs energy, ATP is <b>hydrolysed</b> to ADP and Pi and energy is released. The reverse, making ATP, is called <b>phosphorylation</b>. It occurs in three ways:")
N.tbl([["Type", "Meaning", "Site"], ["<b>Photophosphorylation</b>", "Uses light energy", "Thylakoid membrane"], ["<b>Substrate-level phosphorylation</b>", "Phosphate is transferred <b>directly</b> from a substrate to ADP", "Cytoplasm and mitochondrial matrix"], ["<b>Oxidative phosphorylation</b>", "Uses energy released during oxidation of <b>NADH and FADH_2</b>", "<b>Inner mitochondrial membrane</b> only"]], [5.2, 7, 4.8])

N.h1("3. Glycolysis (EMP Pathway)")
N.para("<i>Glycos</i> = sugar, <i>lysis</i> = splitting. One glucose (6C) is broken into <b>two pyruvic acid</b> (3C) molecules. It occurs in the <b>cytoplasm</b> of all living cells and does <b>not</b> need oxygen. It is common to aerobic and anaerobic respiration. It was worked out by Embden, Meyerhof and Parnas, so it is called the <b>EMP pathway</b>.")
N.figure(fig["glyc"], 16, "Ten steps of glycolysis")
N.h2("Preparatory phase (steps 1 to 5)")
N.para("Glucose is phosphorylated twice, at the cost of <b>2 ATP</b> (steps 1 and 3). Fructose-1,6-bisphosphate is split by <b>aldolase</b> into two trioses, which are isomers: glyceraldehyde-3-phosphate (PGAL) and dihydroxyacetone phosphate (DHAP). DHAP changes to PGAL. So <b>two PGAL</b> are ready.")
N.h2("Pay-off phase (steps 6 to 10)")
N.para("PGAL is oxidised and gets a phosphate from <b>inorganic phosphate</b>, not from ATP. NADH is formed. The next steps give <b>4 ATP</b> by substrate-level phosphorylation (steps 7 and 10).")
N.eqs(r"\mathrm{Glucose} + 2ATP + 2Pi + 4ADP + 2NAD^+ \rightarrow 2\,\mathrm{Pyruvate} + 2ADP + 4ATP + 2NADH + 2H^+ + 2H_2O")
N.box("remember", "Balance of glycolysis", "Made 4 ATP – used 2 ATP = <b>net 2 ATP</b>. Also <b>2 NADH</b> and 2 H_2O. <b>No CO_2</b> is released.")
N.tbl([["Point", "Steps"], ["ATP used", "1 (hexokinase), 3 (phosphofructokinase)"], ["ATP made", "7 (phosphoglycerate kinase), 10 (pyruvate kinase)"], ["NADH made", "6 (triose phosphate dehydrogenase)"], ["Water removed", "9 (enolase)"], ["<b>Irreversible</b>", "1, 3 and 10"], ["Pace-maker", "Step 3, phosphofructokinase (PFK-1)"]], [5, 12])
N.h2("Control of glycolysis")
N.para("The rate depends on the need for ATP, regeneration of NAD^+ and the enzymes <b>hexokinase, PFK-1 and pyruvate kinase</b>. The hormones glucagon, epinephrine and insulin also control it.")
N.box("act", "Use your brain power", ["<b>Role of Mg^2+ and Zn^2+:</b> they are <b>cofactors</b>. Mg^2+ holds ATP or ADP in the right position on kinases and enolase. Zn^2+ is needed by triose phosphate dehydrogenase (as the book shows).", "<b>Why are some steps irreversible?</b> Steps 1, 3 and 10 release a large amount of energy, so they cannot go back with the same enzyme. Other steps have a small energy change and can go both ways.", "<b>Why is glycolysis a biochemical proof of evolution?</b> The same ten steps occur in all cells, from bacteria to human. It needs no oxygen and no mitochondria. So it must have come from a common ancestor that lived before oxygen was present in air.", "<b>Why do sprinters have more white fibres?</b> A sprint needs very quick energy for a few seconds. White fibres give it by glycolysis without waiting for oxygen."])
N.box("act", "Do you know?", ["Mature <b>erythrocytes</b> have no mitochondria, so glycolysis is their only source of ATP. Renal medulla and sperm also depend heavily on it. The book adds brain to this list, but brain normally respires <b>aerobically</b> and needs a steady supply of O_2.", "Starch-storing tissues, such as potato tuber, depend mainly on glycolysis."])
N.tbl([["Point", "Red (dark) muscle fibres", "White (pale) muscle fibres"], ["Myoglobin", "More; stores oxygen", "Less"], ["Energy from", "Aerobic oxidation", "Glycolysis (anaerobic)"], ["Work", "Slow, sustained", "Fast, severe, short"], ["Fatigue", "Late", "Soon (lactic acid)"], ["Suited to", "Marathon, long swimming", "Sprint, weight lifting"]], [3, 7, 7])

N.h1("4. Anaerobic Respiration (Fermentation)")
N.para("It does <b>not use atmospheric oxygen</b>. Glycolysis is followed by incomplete breakdown of pyruvic acid.")
N.figure(fig["ferm"], 16, "Two types of fermentation")
N.h2("Lactic acid fermentation")
N.eqs(r"C_6H_{12}O_6 \rightarrow 2CH_3COCOOH \rightarrow 2CH_3CHOHCOOH")
N.para("In muscles during hard exercise, O_2 is not enough. NADH gives its hydrogen to pyruvic acid, which becomes <b>lactic acid</b>. No CO_2 is released. Lactic acid collects and causes <b>muscle fatigue</b>. During rest it is changed back to pyruvic acid and enters aerobic respiration.")
N.h2("Alcoholic fermentation")
N.eqs(r"2CH_3COCOOH \rightarrow 2CO_2\uparrow + 2CH_3CHO \rightarrow 2C_2H_5OH")
N.para("In <b>yeast</b>, pyruvic acid loses CO_2 and forms <b>acetaldehyde</b>, which is reduced by NADH to <b>ethanol</b>. When ethanol collects to about 13 percent, yeast cells die. With oxygen, yeast can respire aerobically.")
N.box("exam", "Why is so little energy released?", "Glucose is only partly broken. Lactic acid and ethanol still hold most of the energy. Less than <b>7 percent</b> of the energy of glucose is released, with a net gain of only <b>2 ATP</b>. The real purpose of fermentation is to give back <b>NAD^+</b>, so that glycolysis can continue.")
N.tbl([["Point", "Anaerobic respiration", "Aerobic respiration"], ["Oxygen", "Not used", "Used"], ["Breakdown", "Incomplete", "Complete"], ["End products", "Lactic acid, or ethanol + CO_2", "CO_2 and H_2O"], ["Site", "Cytoplasm", "Cytoplasm and mitochondria"], ["Net ATP", "2", "38 (36)"], ["Seen in", "Yeast, some bacteria, muscles in hard work", "Most organisms"]], [3, 7, 7])

N.h1("5. Aerobic Respiration: Mitochondrion")
N.figure(fig["oxy"], 15.5, "Mitochondrion and an oxysome")
N.para("Glucose is completely oxidised with molecular oxygen. Glycolysis occurs in the cytoplasm. Later stages occur in the mitochondrion (in prokaryotes, in cytoplasm and on the plasma membrane).")
N.h2("Connecting link reaction: pyruvic acid to acetyl CoA")
N.eqs(r"\mathrm{Pyruvic\;acid\,(3C)} + CoA + NAD^+ \rightarrow \mathrm{Acetyl\;CoA\,(2C)} + CO_2\uparrow + NADH + H^+")
N.para("It is an <b>oxidative decarboxylation</b>, because hydrogen and CO_2 are both removed. The enzyme is the <b>pyruvate dehydrogenase complex (PDH)</b> in the mitochondrial matrix. It joins glycolysis with the Krebs cycle.")
N.box("act", "Do you know? Vitamin B_1", "PDH needs <b>thiamin (vitamin B_1)</b> as a coenzyme. Without it pyruvic acid cannot enter the Krebs cycle. It collects and causes life-threatening <b>pyruvic acidosis and lactic acidosis</b>. So a balanced diet is important.")

N.h1("6. Krebs Cycle (TCA or Citric Acid Cycle)")
N.para("Discovered by Hans Krebs. It occurs in the <b>matrix</b>. It is the common oxidation path for carbohydrates, fats and proteins. The first product, citric acid, has three –COOH groups, so it is also called the <b>tricarboxylic acid cycle</b>.")
N.figure(fig["krebs"], 15.5, "Krebs cycle (DH = dehydrogenase)")
N.numbered(["<b>Condensation:</b> acetyl CoA (2C) + OAA (4C) + H_2O → citrate (6C).", "<b>Dehydration</b> to cis-aconitate.", "<b>Hydration</b> to isocitrate.", "<b>Dehydrogenation</b> to oxalosuccinate: NADH.", "<b>Decarboxylation</b> to α-ketoglutarate (5C): first CO_2.", "<b>Oxidative decarboxylation</b> to succinyl CoA (4C): second CO_2, NADH.", "<b>Substrate-level phosphorylation</b> to succinate: GTP (ATP).", "<b>Dehydrogenation</b> to fumarate: FADH_2.", "<b>Hydration</b> to malate.", "<b>Dehydrogenation</b> to OAA: NADH. The cycle starts again."])
N.tbl([["For", "CO_2", "NADH", "FADH_2", "GTP / ATP"], ["One turn (1 acetyl CoA)", "2", "3", "1", "1"], ["<b>One glucose (2 turns)</b>", "<b>4</b>", "<b>6</b>", "<b>2</b>", "<b>2</b>"]], [6, 2.4, 2.8, 2.8, 3])
N.box("exam", "Points often asked", ["<b>Succinate dehydrogenase</b> is the only Krebs enzyme on the <b>inner membrane</b>. It is also complex II of ETS.", "Only step without oxidation that gives energy: succinyl CoA → succinate.", "Oxygen is not used directly in the Krebs cycle, but the cycle stops without it, because NAD^+ and FAD are not regenerated."])
N.h2("Amphibolic pathway")
N.figure(fig["amph"], 16, "Respiration as an amphibolic pathway")
N.para("Fatty acids (by <b>β-oxidation</b>) and amino acids also enter as acetyl CoA or as Krebs acids. This is breakdown (<b>catabolism</b>). But acetyl CoA, α-ketoglutarate and oxaloacetate are also taken out to build <b>fatty acids, glutamic acid and aspartic acid</b> (<b>anabolism</b>). A path that does both is <b>amphibolic</b>.")

N.h1("7. Electron Transport System (ETS)")
N.para("NADH and FADH_2 from all earlier stages are oxidised by carriers on the <b>inner mitochondrial membrane</b>. The carriers form complexes I to V. (The book prints 'VI' in place of <b>IV</b> in this list.)")
N.figure(fig["ets"], 16.5, "Electron transport and ATP synthesis")
N.tbl([["Complex", "Name", "Work"], ["<b>I</b>", "NADH dehydrogenase", "Takes electrons from NADH, gives to ubiquinone (CoQ)"], ["<b>II</b>", "Succinate dehydrogenase", "Takes electrons from FADH_2, gives to CoQ; pumps no H^+"], ["<b>III</b>", "Cytochrome bc_1 complex", "From ubiquinol (reduced CoQ) to cytochrome c"], ["<b>IV</b>", "Cytochrome c oxidase (cyt a and a_3)", "From cytochrome c to <b>oxygen</b>"], ["<b>V</b>", "ATP synthase (F_0–F_1)", "Makes ATP"]], [2.4, 5.8, 8.8])
N.bullets(["<b>Mobile carriers:</b> ubiquinone (in the membrane) and <b>cytochrome c</b>, a small iron-protein loosely attached to the outer surface of the inner membrane.", "Electrons move forward. Protons are pushed into the <b>outer chamber</b> (intermembrane space).", "<b>Terminal oxidation:</b> oxygen is the <b>final electron acceptor</b>. It joins with protons to form <b>metabolic water</b>."])
N.h2("Oxidative phosphorylation and chemiosmosis")
N.para("Protons collect in the outer chamber. They return to the matrix through <b>F_0</b>, the channel. The flow turns <b>F_1</b>, the head, which joins ADP and Pi to form <b>ATP</b>. ATP synthesis linked to proton flow is called <b>chemiosmosis</b> (<b>Peter Mitchell</b>).")
N.para("One <b>NADH gives 3 ATP</b>; one <b>FADH_2 gives 2 ATP</b>, because its electrons enter later and miss complex I.")
N.box("act", "Internet my friend: carbon monoxide and cytochromes", "CO (and cyanide) bind to cytochrome a_3 of complex IV. Electrons cannot reach oxygen. The whole chain stops, no ATP is made, and cells die even if oxygen is present. CO also binds strongly with haemoglobin.")
N.h2("Significance of ETS")
N.bullets(["Makes most of the energy: <b>34 of 38 ATP</b>.", "Regenerates NAD^+ and FAD for reuse.", "Produces water.", "Releases energy in small steps, so cells are not damaged."])

N.h1("8. Balance Sheet of ATP")
N.tbl([["Stage", "ATP used", "Substrate-level", "NADH × 3", "FADH_2 × 2", "Net ATP"], ["Glycolysis", "2", "4", "2 × 3 = 6", "–", "<b>8</b>"], ["Link reaction", "–", "–", "2 × 3 = 6", "–", "<b>6</b>"], ["Krebs cycle", "–", "2", "6 × 3 = 18", "2 × 2 = 4", "<b>24</b>"], ["<b>Total</b>", "<b>2</b>", "<b>6</b>", "<b>30</b>", "<b>4</b>", "<b>38</b>"]], [3.4, 2.3, 3, 3.2, 2.8, 2.3])
N.box("exam", "38 or 36?", "The 2 NADH of glycolysis are made in the cytoplasm. In prokaryotes, and in liver, heart and kidney cells, each gives 3 ATP: total <b>38</b>. In muscle and nerve cells a shuttle passes their electrons to FAD, so each gives 2 ATP: total <b>36</b>. Modern measurements give about 30 to 32. For the board, use the table: 38.")
N.box("ex", "Solved example", "Energy of glucose is 686 kcal and one ATP stores 7.3 kcal. Efficiency = (38 × 7.3 ÷ 686) × 100 = <b>about 40 percent</b>. The rest is lost as heat, which keeps the body warm.")

N.h1("9. Experiments on Anaerobic Respiration")
N.figure(fig["expt"], 16.5, "Two experiments (the book lists them under aerobic respiration, but both show anaerobic respiration)")
N.bullets(["<b>A. Yeast:</b> yeast in 10 percent glucose is covered with oil, so air cannot enter. Keep at 37 to 38 °C. <b>Lime water turns milky</b>: CO_2 is formed. Lime water does not rise in the tube, so no oxygen is used. After a day or two there is a smell of <b>alcohol</b>.", "<b>B. Germinating seeds:</b> seeds without coats are put in a tube of mercury kept upside down. A gas collects at the top. A pellet of <b>KOH</b> absorbs it and mercury rises again. So the gas is <b>CO_2</b>, made without oxygen.", "<b>To show aerobic respiration of yeast:</b> bubble CO_2-free air through the culture. More CO_2 is formed, yeast multiplies fast and there is no smell of alcohol."])

N.h1("10. Why so many Steps?")
N.numbered(["Energy is released in small parts, so more of it can be stored in ATP.", "Enzymes of different steps can be speeded up or slowed down. This <b>controls</b> the rate according to need.", "<b>Intermediates</b> are available to make other molecules such as amino acids."])
N.box("remember", "Removal of hydrogen is the primary process", "Oxygen does not join directly with food. <b>Dehydrogenases</b> remove hydrogen. It is picked up by acceptors (NAD^+, FAD) and at the very end is given to oxygen, forming water.")

N.h1("11. Respiratory Quotient (RQ)")
N.eqs(r"RQ = \frac{\mathrm{volume\;of\;}CO_2\mathrm{\;released}}{\mathrm{volume\;of\;}O_2\mathrm{\;consumed}}")
N.figure(fig["rq"], 13, "RQ of different respiratory substrates")
N.tbl([["Substrate", "Equation", "RQ"], ["Carbohydrate (glucose)", "C_6H_{12}O_6 + 6O_2 → 6CO_2 + 6H_2O", "6 ÷ 6 = <b>1</b>"], ["Fat (tripalmitin)", "2C_{51}H_{98}O_6 + 145O_2 → 102CO_2 + 98H_2O", "102 ÷ 145 = <b>0.7</b>"], ["Protein", "–", "<b>about 0.9</b>"], ["Malic acid", "C_4H_6O_5 + 3O_2 → 4CO_2 + 3H_2O", "4 ÷ 3 = <b>1.33</b>"], ["Oxalic acid", "2C_2H_2O_4 + O_2 → 4CO_2 + 2H_2O", "4 ÷ 1 = <b>4</b>"], ["Alcoholic fermentation", "CO_2 given out, no O_2 used", "<b>infinity</b>"]], [4.6, 8.4, 4])
N.para("Fats have little oxygen in them, so they need more O_2 from outside: RQ is <b>less than 1</b>. Organic acids are rich in oxygen: RQ is <b>more than 1</b>.")

N.h1("12. Photosynthesis, Respiration and Combustion")
N.tbl([["Point", "Photosynthesis", "Respiration"], ["Type", "Anabolic; reduction of CO_2", "Catabolic; oxidation of glucose"], ["Energy", "Stored", "Released"], ["Cells and time", "Green cells, in light", "All living cells, day and night"], ["Site", "Chloroplast", "Cytoplasm and mitochondria"], ["Uses / gives", "CO_2, H_2O / glucose, O_2", "Glucose, O_2 / CO_2, H_2O"], ["Dry weight", "Increases", "Decreases"]], [3.4, 6.8, 6.8])
N.tbl([["Point", "Respiration", "Combustion"], ["Nature", "Biochemical, controlled by enzymes", "Physico-chemical, not controlled"], ["Steps", "Many small steps", "One quick step"], ["Energy", "Stored in ATP", "Lost as heat and light"], ["Temperature", "Body temperature", "Very high"], ["Site", "Inside cells", "Outside cells"]], [3.4, 6.8, 6.8])
N.tbl([["Point", "Glycolysis", "Krebs cycle"], ["Site", "Cytoplasm", "Mitochondrial matrix"], ["Path", "Linear", "Cyclic"], ["Start → end", "Glucose → 2 pyruvic acid", "Acetyl CoA → 2 CO_2"], ["Oxygen", "Not needed", "Needed indirectly"], ["CO_2", "Not released", "Released"], ["Net gain per glucose", "2 ATP + 2 NADH", "2 ATP + 6 NADH + 2 FADH_2"]], [4, 6.5, 6.5])
N.h2("Significance of respiration")
N.bullets(["Gives energy for synthesis, cell division, growth, repair and movement.", "Krebs intermediates are building blocks for other compounds.", "With photosynthesis it balances CO_2 and O_2 in air.", "<b>Fermentation</b> is used in dairies, bakeries, distilleries, leather and paper industries, and to make alcohol, organic acids, vitamins and antibiotics."])

N.h1("13. Textbook Exercise: Short Answers")
N.qa([
 ("Q1. Choose the correct option.", ["A. <b>(c)</b> mitochondria.", "B. <b>(d)</b> 38, as in the book's table. (36 in cells that use the FAD shuttle; see section 8.)", "C. <b>(b)</b> succinyl CoA → succinate."]),
 ("Q2. Fill in the blanks.", "A. <b>pyruvic acid</b>   B. <b>38</b>   C. <b>cytoplasm</b>   D. <b>ATP</b>   E. <b>two</b>"),
 ("Q3 A. When and where does anaerobic respiration occur in man and yeast?", "Man: in skeletal muscle during vigorous exercise, when O_2 is short (also in RBCs always). Yeast: in the cytoplasm when oxygen is absent."),
 ("Q3 B. Why is less energy produced in anaerobic respiration?", "Glucose is broken only partly; lactic acid and ethanol still hold energy. Krebs cycle and ETS do not work, so only 2 ATP are gained in place of 38."),
 ("Q3 C. Site of ETS?", "Inner mitochondrial membrane (cristae)."),
 ("Q3 D. Terminal electron acceptor?", "Molecular <b>oxygen</b>."),
 ("Q3 E. RQ and its value for fats?", "Ratio of CO_2 released to O_2 used; about <b>0.7</b> for fats."),
 ("Q3 F. Respiratory substrates?", "Organic compounds oxidised in respiration. Most common: <b>glucose</b>."),
 ("Q3 G, K. Notes on glycolysis, fermentation by yeast, ETS.", "Sections 3, 4 and 7."),
 ("Q3 H. How are glycolysis, TCA cycle and ETS linked?", "Pyruvic acid of glycolysis becomes acetyl CoA (link reaction) and enters the TCA cycle. NADH and FADH_2 from all stages go to ETS, where they are oxidised. ETS gives back NAD^+ and FAD, which the earlier stages need."),
 ("Q3 I. Show that yeast respires both ways.", "Experiment A in section 9 for anaerobic; repeat with air bubbling through for aerobic."),
 ("Q3 J. Advantage of stepwise release?", "Section 10."),
 ("Q3 L, M. Respiration (Krebs cycle) is amphibolic. Discuss.", "It breaks acetyl CoA to CO_2 (catabolism) and also supplies α-ketoglutarate, OAA and acetyl CoA for synthesis of amino acids and fatty acids (anabolism). See section 6."),
 ("Q3 N. Step omitted when fatty acids are the substrate?", "<b>(a) Glycolysis.</b> Fatty acids form acetyl CoA directly by β-oxidation."),
 ("Q4, Q5. Compare and differentiate.", "Photosynthesis and respiration, respiration and combustion, glycolysis and Krebs cycle: section 12. Aerobic and anaerobic: section 4."),
 ("Q6. Identify the cycle, correct it and fill the blanks.", ["It is the <b>Krebs cycle</b>.", "<b>Correction:</b> step 3 (cis-aconitate + H_2O → isocitrate) is <b>hydration</b>, not dehydration.", "<b>Blanks in order:</b> OAA, citrate, cis-aconitate, isocitrate, oxalosuccinate, α-ketoglutarate, succinyl CoA, succinate, fumarate, malate. Step 5 oxidative decarboxylation, step 7 substrate-level phosphorylation, step 8 dehydrogenation (FADH_2). The centre box is NADH + H^+."]),
])

N.h1("14. Quick Revision")
N.tbl([["Ask yourself", "Answer"], ["Common to aerobic and anaerobic", "Glycolysis"], ["Net ATP of glycolysis", "2 (substrate level); 8 with its NADH"], ["First irreversible step / pace-maker", "Hexokinase / phosphofructokinase"], ["Link enzyme and its vitamin", "PDH complex; B_1"], ["CO_2 is released at", "Link reaction and Krebs cycle (steps 5, 6)"], ["Common to fats, sugars, proteins", "Acetyl CoA"], ["Krebs enzyme on inner membrane", "Succinate dehydrogenase = complex II"], ["GTP is made at", "Succinyl CoA → succinate"], ["Mobile carriers", "Ubiquinone, cytochrome c"], ["Final electron acceptor", "Oxygen"], ["Protons collect in", "Intermembrane space"], ["ATP is made at", "F_1 head of oxysome, facing matrix"], ["RQ: carbohydrate, protein, fat", "1, 0.9, 0.7"], ["CO poisoning blocks", "Complex IV"]], [7.5, 9.5])

N.pyqs("B11_13", [
 ("2019-154", 2, "Hexokinase adds phosphate from ATP to glucose."),
 ("2023-130", 2, "Both ATP-using steps are correctly named, so R explains A."),
 ("P319", 1, "Two pyruvic acid from each glucose: 206 × 2 = 412."),
 ("2022-110", 2, "4 ATP made – 2 ATP used = 2 ATP."),
 ("2022-126", 3, "Most of the energy stays in lactic acid. Less than 7 percent is released."),
 ("P344", 3, "Pyruvic acid (3C) becomes lactic acid (3C). No carbon is lost."),
 ("P346", 3, "In fermentation an organic compound made inside takes the electrons."),
 ("2023-138", 1, "PDH – oxidative decarboxylation; EMP – glycolysis; ETS – oxidative phosphorylation; citrate synthase – TCA.", dict(q="Match List I with List II.", m=[["List I", "List II"], ["A. Oxidative decarboxylation", "I. Citrate synthase"], ["B. Glycolysis", "II. Pyruvate dehydrogenase"], ["C. Oxidative phosphorylation", "III. Electron transport system"], ["D. Tricarboxylic acid cycle", "IV. EMP pathway"]], w=[7.5, 7.5], after=MC)),
 ("2013-113", 4, "All three form acetyl CoA before the Krebs cycle. (The source paper gives no key; solved here.)"),
 ("P327", 4, "Two CO_2 are released in one turn: isocitrate → α-ketoglutarate → succinyl CoA."),
 ("P326", 3, "Succinyl CoA → succinic acid is substrate-level phosphorylation. No hydrogen is removed."),
 ("2020-85", 2, "Only one: succinyl CoA → succinate."),
 ("P339", 4, "Acetyl CoA joins with oxaloacetic acid, not pyruvic acid."),
 ("P350", 3, "Succinate dehydrogenase lies in the inner membrane."),
 ("P323", 2, "I – NADH dehydrogenase, II – succinate dehydrogenase, III – cytochrome bc_1, IV – cytochrome c oxidase.", dict(q="Match List I with List II.", m=[["List I", "List II"], ["A. ETS Complex I", "I. NADH dehydrogenase"], ["B. ETS Complex II", "II. Cytochrome bc_1"], ["C. ETS Complex III", "III. Cytochrome c oxidase"], ["D. ETS Complex IV", "IV. Succinate dehydrogenase"]], w=[7.5, 7.5], after=MC)),
 ("P345", 1, "Protons are pumped into the intermembrane space."),
 ("2021-143", 4, "It is the reverse: NADH gives 3 ATP and FADH_2 gives 2 ATP."),
 ("2018-170", 4, "It takes place on the <b>inner</b> mitochondrial membrane."),
 ("2019-135", 2, "102 CO_2 ÷ 145 O_2 = 0.7."),
 ("P347", 2, "It takes part in both breakdown and synthesis."),
])
finish(N, "B11_Ch13_Respiration", "Respiration and Energy Transfer", "catabolic;oxidised;phosphorylation;Photophosphorylation;Substrate-level;Oxidative phosphorylation;hydrolysed;Glycolysis;preparatory;pay-off;fructose-1,6-bisphosphate;glyceraldehyde-3-phosphate;dihydroxyacetone;hexokinase;phosphofructokinase;aldolase;enolase;pyruvate kinase;PFK-1;glucagon;epinephrine;insulin;Mg;Zn;evolution;erythrocytes;renal medulla;sperm;potato;myoglobin;Red (dark);White (pale);marathon;Lactic acid;fatigue;Alcoholic fermentation;acetaldehyde;ethanol;yeast;Acetyl CoA;oxidative decarboxylation;pyruvate dehydrogenase;thiamin;acidosis;Krebs;TCA;citrate;cis-aconitate;isocitrate;oxalosuccinate;α-ketoglutarate;succinyl CoA;succinate;fumarate;malate;oxaloacetate;Condensation;Hydration;Dehydration;Dehydrogenation;GTP;β-oxidation;Amphibolic;glutamic;aspartic;Electron Transport;complex;NADH dehydrogenase;ubiquinone;ubiquinol;Succinate dehydrogenase;Cytochrome c;cytochrome bc;oxidase;Terminal oxidation;metabolic water;chemiosmosis;Mitchell;outer chamber;3 ATP;2 ATP;38;34 of;carbon monoxide;stepwise;lime water;KOH;mercury;germinating;stomata;lenticels;dehydrogenases;Respiratory Quotient;0.7;0.9;infinity;dairies;bakeries;distilleries;leather;antibiotics;combustion".split(";"))
