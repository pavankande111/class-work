"""Gurukul NOTES – Biology XI, Ch 12 Photosynthesis."""
import tempfile
from bn import *
import nb11_12_figs as F
T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
MC = "Choose the correct answer from the options given below:"
N = BNotes("BIOLOGY – XI", "Ch12", class_label="11")
N.title("Chapter 12 : Photosynthesis", "Complete notes for NEET  •  Maharashtra Board (Std XI) topics explained inside each topic")
N.box("key", "Chapter at a glance", ["<b>The whole story:</b> light energy → electrons → ATP + NADPH (light reaction) → sugar from CO_2 (dark reaction).", "<b>Three ways to fix CO_2:</b> C_3 (Calvin), C_4 (Hatch–Slack), CAM.", "<b>One waste:</b> photorespiration, when RuBisCO takes O_2 in place of CO_2.", "<b>NEET weight:</b> usually 2 to 4 questions. ATP and NADPH counts, C_4 cells, PS I and PS II, chemiosmosis."])

N.h1("1. What is Photosynthesis?")
N.para("Photosynthesis is the synthesis of carbohydrates (glucose) from CO_2 and H_2O, using solar energy trapped by <b>chlorophyll</b>. Oxygen is given out.")
N.eqs(r"6CO_2 + 12H_2O \;\overset{\mathrm{light,\;chlorophyll}}{\longrightarrow}\; C_6H_{12}O_6 + 6O_2 + 6H_2O")
N.para("Twelve water molecules are written, because all six O_2 molecules come <b>from water</b>. The six H_2O on the right are newly formed. It is an <b>oxidation–reduction</b> process: water is oxidised to O_2 and CO_2 is reduced to sugar. It is also <b>anabolic</b> and endergonic.")
N.bullets(["Air has only about <b>0.03 percent</b> CO_2 by volume (now about 0.04). The oceans hold over 50 times more, as dissolved gas and carbonates.", "Green plants fix about 70 billion tons of carbon every year."])
N.box("act", "Use your brain power: all life on earth is 'bottled solar energy'", "Plants trap sunlight and store it as chemical energy in food. Herbivores eat plants and carnivores eat herbivores. Wood, coal and petroleum are also old photosynthetic products. So the energy in every living body came first from the sun.")
N.h2("Experiments that built the idea (NEET)")
N.tbl([["Scientist", "What was shown"], ["Joseph Priestley (1770)", "Plants restore to air what burning candles and breathing animals remove"], ["Jan Ingenhousz", "Only green parts in <b>sunlight</b> release oxygen"], ["Julius von Sachs (1854)", "Glucose is made in green parts and stored as starch"], ["T. W. Engelmann", "Used prism, <i>Cladophora</i> and aerobic bacteria; bacteria collected in <b>blue and red</b> light: first action spectrum"], ["C. B. Van Niel (1931)", "Purple and green sulphur bacteria use H_2S; so in plants O_2 comes from H_2O"], ["Robert Hill (1937)", "Isolated chloroplasts release O_2 in light without CO_2"], ["Ruben and Kamen (1941)", "Used ^18O; proved that O_2 comes from water"], ["Melvin Calvin", "Used ^14C and <i>Chlorella</i>; found the path of carbon (Nobel Prize 1961)"]], [5, 12])

N.h1("2. Chloroplast: the Site")
N.para("Chloroplasts lie mainly in the <b>mesophyll</b> cells. CO_2 enters by stomata; water comes by veins. They are <b>discoid or lens-shaped</b>.")
N.figure(fig["chloro"], 16.5, "Ultrastructure of chloroplast and granum")
N.bullets(["<b>Double membrane</b> outside; inside is the ground substance, the <b>stroma</b>.", "<b>Thylakoids</b> are flat membrane sacs (lamellae). They are stacked like coins to form <b>grana</b>. Stroma lamellae connect grana.", "All pigments lie in the <b>thylakoid membrane</b>. They are fat-soluble. Here light energy is changed to <b>ATP and NADPH</b>.", "Enzymes of the <b>stroma</b> use ATP and NADPH to make carbohydrate."])
N.box("exam", "Where are PS I and PS II?", "<b>Grana lamellae:</b> both PS I and PS II. <b>Stroma lamellae:</b> only PS I; no PS II and no NADP reductase. So only cyclic flow is possible there.")

N.h1("3. Photosynthetic Pigments")
N.figure(fig["chlmol"], 13.5, "Structure of a chlorophyll molecule")
N.para("A chlorophyll molecule has a <b>head</b>, the <b>porphyrin</b> ring (tetrapyrrole with Mg in the centre), and a long hydrocarbon <b>tail</b>, the <b>phytol</b>.")
N.tbl([["Pigment", "Colour in chromatogram", "Special point"], ["<b>Chlorophyll a</b>", "Bright or blue-green", "Has –CH_3 (methyl) group; <b>chief pigment</b>; forms reaction centres"], ["<b>Chlorophyll b</b>", "Yellow-green", "Has –CHO (aldehyde) group"], ["<b>Xanthophylls</b>", "Yellow", "Carotenoids that contain oxygen"], ["<b>Carotenes</b> (C_40H_56)", "Yellow to orange-red", "Pure hydrocarbon carotenoids"]], [4, 5, 8])
N.para("Chlorophyll b and carotenoids are <b>accessory pigments</b>. They do two jobs: (1) absorb other wavelengths and pass the energy to chlorophyll a; (2) carotenoids protect chlorophyll from <b>photo-oxidation</b>.")
N.box("act", "Activity 1: red glow of a green solution", ["Grind spinach in acetone and filter. In a dark room, put torch light on the green filtrate. By <b>reflected</b> light it looks <b>red</b>; by transmitted light it looks green.", "<b>Why?</b> Isolated chlorophyll gets excited but has no acceptor to take the electron. The electron falls back and gives out red light. This is <b>fluorescence</b>."])
N.box("act", "Activity 2: paper chromatography", "Put a drop of concentrated extract 2 cm from the edge of a paper strip. Hang it in petroleum ether and acetone (<b>9 : 1</b>) in a closed jar for an hour. The pigments move at different speeds and separate into green (chlorophyll) and yellow (carotenoid) bands.")
N.box("act", "Can you tell? Tomato, carrot, chilli", "Their red and orange colour is due to <b>carotenoids</b>: lycopene in tomato, carotene in carrot, capsanthin in red chilli.")

N.h1("4. Light, Absorption and Action Spectrum")
N.para("Light is electromagnetic radiation. It travels as waves and also as tiny particles called <b>photons</b>. The energy of one photon is a <b>quantum</b>. <b>Visible light</b> is from <b>390 nm to 730 nm</b>, between ultraviolet and infra-red. Plants use <b>400 to 700 nm</b>: photosynthetically active radiation (<b>PAR</b>).")
N.figure(fig["spectra"], 16.5, "Absorption spectrum and action spectrum (simplified)")
N.tbl([["Point", "Absorption spectrum", "Action spectrum"], ["Graph of", "Light <b>absorbed</b> by a pigment at each wavelength", "<b>Rate of photosynthesis</b> at each wavelength"], ["Tells", "Which colours a pigment takes", "Which colours do the work"], ["Peaks", "Blue-violet and red", "Blue and red"]], [2.9, 7.05, 7.05])
N.para("The two graphs match closely. This proves that <b>chlorophyll</b> is the main pigment of photosynthesis. The match is not perfect: some photosynthesis occurs in other colours because accessory pigments help.")
N.box("remember", "Red drop and Emerson effect (NEET)", ["<b>Red drop:</b> the rate falls sharply in light above 680 nm alone.", "<b>Emerson enhancement:</b> far-red and shorter red light given together give a rate higher than the sum of the two.", "<b>Conclusion:</b> <b>two photosystems</b> work together."])

N.h1("5. Where does the Oxygen come from?")
N.h2("Van Niel (1931)")
N.para("Sulphur bacteria use H_2S in place of water, and sulphur is given out in place of oxygen:")
N.eqs(r"6CO_2 + 12H_2S \rightarrow C_6H_{12}O_6 + 6H_2O + 12S\downarrow")
N.para("So Van Niel said that in green plants water is used in place of H_2S, and O_2 is set free from <b>water</b>.")
N.h2("Hill reaction (1937)")
N.para("Hill kept isolated chloroplasts in water without CO_2 and added a <b>ferric</b> compound. In light, the ferric compound was reduced and changed colour, and O_2 was released. When haemoglobin was added, it became red oxyhaemoglobin, which showed oxygen.")
N.box("def", "Hill reaction proves", ["Oxygen in photosynthesis is released from <b>water</b>, not from CO_2.", "Electrons for reduction of CO_2 come from water.", "Light reaction can work without CO_2 fixation."])
N.h2("Ruben and Kamen (1941)")
N.para("Water with heavy oxygen was given to <i>Chlorella</i>. The oxygen released also had ^18O.")
N.eqs(r"6CO_2 + 12H_2^{18}O \rightarrow C_6H_{12}O_6 + 6H_2O + 6\,^{18}O_2")
N.box("act", "Think about it", ["<b>Gas bubbles in a pond by day:</b> water plants photosynthesise and release O_2, which rises as bubbles.", "<b>Moonlight?</b> No. Moonlight is far too weak. The plant gives out more CO_2 by respiration than it can fix."])

N.h1("6. Two Stages of Photosynthesis")
N.figure(fig["link"], 13.5, "How light and dark reactions are linked")
N.tbl([["Point", "Light reaction", "Dark reaction"], ["Site", "Thylakoid membrane (grana)", "Stroma"], ["Light", "Needed directly", "Not needed directly, but products of light reaction are needed"], ["Type", "Photochemical", "Biochemical (enzymes)"], ["Uses", "Light, H_2O, ADP, NADP^+", "CO_2, ATP, NADPH"], ["Gives", "ATP, NADPH, O_2", "Glucose, ADP, NADP^+"]], [2.9, 6.6, 7.5])
N.box("exam", "'Dark' does not mean 'at night'", "The dark reaction is only <b>independent of light</b>. It normally goes on in daytime along with the light reaction. In the dark, ATP and NADPH are soon used up and it stops.")

N.h1("7. Light Reaction")
N.h2("Excitation of chlorophyll")
N.figure(fig["excite"], 13.5, "Photo-excitation of chlorophyll a")
N.para("A photon raises an electron of chlorophyll to a higher energy level. The molecule is now in the <b>excited state</b>. If the electron falls back, it returns to the <b>ground state</b> and the energy is lost as heat or fluorescence. In a chloroplast, an acceptor takes the electron, so chlorophyll becomes <b>ionised</b> (oxidised).")
N.h2("Photosystems")
N.figure(fig["antenna"], 13, "A photosystem: antenna and reaction centre")
N.para("Pigments are arranged in clusters. Most are <b>antenna</b> (light harvesting) molecules. They pass energy to one special chlorophyll a, the <b>reaction centre</b>. P stands for pigment and the number is the wavelength of highest absorption.")
N.tbl([["Point", "Photosystem I", "Photosystem II"], ["Reaction centre", "<b>P700</b>", "<b>P680</b>"], ["Location", "Grana and stroma lamellae", "Grana lamellae only"], ["Takes part in", "Cyclic and non-cyclic", "Only non-cyclic"], ["Splits water?", "No", "<b>Yes</b> (releases O_2)"], ["First acceptor", "Iron-sulphur (FeS) protein", "Quinone (through pheophytin)"], ["Main product", "NADPH", "O_2, H^+, electrons"]], [3.6, 6.7, 6.7])
N.box("act", "Why more than one pigment molecule at a photocentre?", "One chlorophyll molecule would get photons only now and then. Hundreds of antenna molecules collect photons of many wavelengths and feed one centre. So it works fast even in dim light.")
N.h2("Photolysis of water")
N.para("PS II loses electrons. It gets them back from water. The <b>oxygen evolving complex</b> is on the inner side of the thylakoid membrane and needs <b>Mn^2+</b> and Cl^-.")
N.eqs(r"4H_2O \rightarrow 4H^+ + 4OH^-", r"4OH^- \rightarrow 4(OH) + 4e^-", r"4(OH) \rightarrow 2H_2O + O_2\uparrow", r"\mathrm{Net:}\;\; 2H_2O \rightarrow 4H^+ + 4e^- + O_2\uparrow")

N.h1("8. Photophosphorylation")
N.para("The making of ATP from ADP and Pi in chloroplasts in the presence of light is called <b>photophosphorylation</b> (Arnon).")
N.h2("Non-cyclic photophosphorylation (Z scheme)")
N.figure(fig["zs"], 16.5, "Non-cyclic electron flow: the Z scheme")
N.numbered(["PS II absorbs light. P680 loses electrons to the primary acceptor.", "Electrons go down: plastoquinone → cytochrome b_6f → plastocyanin. Energy is used to make <b>ATP</b>.", "Water splits and fills the electron gap in PS II. O_2 is released.", "PS I absorbs light. P700 loses electrons to the FeS acceptor. Its gap is filled by the electrons from PS II.", "Electrons pass through ferredoxin to <b>NADP reductase</b>: NADP^+ becomes <b>NADPH</b>."])
N.para("The electron does not return to PS II, so it is <b>non-cyclic</b>. <b>ATP, NADPH and O_2</b> are formed. ATP and NADPH together are called the <b>assimilatory power</b>.")
N.h2("Cyclic photophosphorylation")
N.figure(fig["cyc"], 11, "Cyclic electron flow around PS I")
N.para("Only PS I works. The electron leaves P700 and comes back to it. Only <b>ATP</b> is formed. It occurs in stroma lamellae, or when only light beyond 680 nm is available.")
N.tbl([["Point", "Cyclic", "Non-cyclic"], ["Photosystem", "Only PS I", "PS I and PS II"], ["Electron", "Returns to PS I", "Does not return; goes to NADP^+"], ["Photolysis, O_2", "No", "Yes"], ["Products", "Only ATP", "ATP, NADPH, O_2"], ["First electron donor", "P700", "Water"]], [4, 6.5, 6.5])

N.h1("9. Chemiosmosis: how ATP is made")
N.figure(fig["chemi"], 16.5, "Proton gradient across the thylakoid membrane")
N.para("Protons collect in the <b>lumen</b>. The stroma has few. This difference is the <b>proton gradient</b>. There are three causes:")
N.numbered(["Water is split on the <b>lumen</b> side, so H^+ stay in the lumen.", "Electron carriers (plastoquinone, cytochrome) carry H^+ from the stroma to the lumen.", "NADP reductase is on the <b>stroma</b> side. It uses up H^+ of the stroma to make NADPH."])
N.para("Protons flow back to the stroma through <b>ATP synthase</b>: CF_0 is the channel in the membrane; CF_1 is the head in the stroma, where ATP is formed. The <b>breakdown of the proton gradient</b> gives the energy.")
N.box("remember", "Chemiosmosis needs four things", "A <b>membrane</b>, a <b>proton pump</b>, a <b>proton gradient</b> and <b>ATP synthase</b>.")

N.h1("10. Dark Reaction: Calvin Cycle (C_3 Pathway)")
N.para("Calvin, Benson and co-workers gave radioactive ^14CO_2 to <i>Chlorella</i> and traced the products. The first stable product was a 3-carbon acid, <b>3-phosphoglyceric acid (PGA)</b>. So it is the <b>C_3 pathway</b>.")
N.figure(fig["calvin"], 15, "Calvin cycle for one glucose")
N.h2("Step 1. Carboxylation")
N.para("<b>RuBP</b> (ribulose-1,5-bisphosphate, 5C) takes CO_2. The enzyme is <b>RuBisCO</b> (RuBP carboxylase-oxygenase). An unstable 6C compound forms and splits at once into <b>two PGA</b>. RuBisCO is the most abundant enzyme on earth; the book gives 16 percent of chloroplast protein.")
N.h2("Step 2. Glycolytic reversal (reduction)")
N.para("PGA + ATP → 1,3-diphosphoglyceric acid. This is reduced by NADPH to <b>glyceraldehyde-3-phosphate (PGAL)</b>. It is the reverse of a part of glycolysis.")
N.para("For six CO_2, 12 PGAL are formed. <b>Two</b> make one glucose (through DHAP, fructose-1,6-diphosphate, fructose-6-phosphate and glucose-6-phosphate). <b>Ten</b> go to regeneration.")
N.h2("Step 3. Regeneration of RuBP")
N.para("Ten PGAL (10 × 3C = 30C) are rearranged into six RuBP (6 × 5C = 30C). Intermediates are erythrose-4-phosphate (4C), sedoheptulose-7-phosphate (7C), xylulose-5-phosphate and ribose-5-phosphate (5C). Six ATP are used.")
N.h2("Energy account")
N.tbl([["For", "ATP", "NADPH"], ["1 CO_2 (one turn): reduction", "2", "2"], ["1 CO_2: regeneration", "1", "0"], ["<b>1 CO_2, total</b>", "<b>3</b>", "<b>2</b>"], ["<b>1 glucose (6 turns)</b>", "<b>18</b>", "<b>12</b>"]], [9, 4, 4])
N.eqs(r"6CO_2 + 18ATP + 12NADPH \rightarrow C_6H_{12}O_6 + 6H_2O + 18ADP + 18Pi + 12NADP^+")
N.box("ex", "Solved example", "How many turns, ATP and NADPH for three glucose molecules? Turns = 3 × 6 = <b>18</b>. ATP = 3 × 18 = <b>54</b>. NADPH = 3 × 12 = <b>36</b>.")
N.box("act", "Use your brain power: lamellae alone in a nutrient medium with CO_2 and light", "They will <b>not</b> make sugar. Lamellae can do the light reaction and make ATP, NADPH and O_2. But the enzymes of CO_2 fixation are in the <b>stroma</b>, which is missing.")

N.h1("11. Photorespiration (C_2 or PCO Cycle)")
N.para("It occurs in <b>high temperature, bright light, high O_2 and low CO_2</b>. Then RuBisCO acts as an <b>oxygenase</b>: RuBP takes O_2 in place of CO_2.")
N.figure(fig["photor"], 16.5, "Photorespiration in three organelles")
N.numbered(["<b>Chloroplast:</b> RuBP + O_2 → one PGA (3C) + one <b>phosphoglycolate</b> (2C). It becomes glycolate.", "<b>Peroxisome:</b> glycolate oxidase changes glycolate to glyoxylate (O_2 used, H_2O_2 formed). Transamination gives <b>glycine</b>.", "<b>Mitochondrion:</b> two glycine (2C) → one <b>serine</b> (3C) + <b>CO_2</b> + NH_3.", "<b>Peroxisome:</b> serine → glycerate. <b>Chloroplast:</b> glycerate + ATP → PGA, which enters the C_3 cycle."])
N.para("It is <b>wasteful</b>: about 25 percent of fixed carbon is lost, no sugar, no ATP and no NADPH are made, and ATP is used.")
N.tbl([["Point", "Respiration", "Photorespiration"], ["Time", "Day and night", "Only in light"], ["Cells", "All living cells", "Green cells of C_3 plants"], ["Site", "Cytoplasm, mitochondria", "Chloroplast, peroxisome, mitochondria"], ["Substrate", "Glucose", "Phosphoglycolate"], ["ATP", "Formed (useful)", "Not formed; used (wasteful)"]], [2.9, 6.5, 7.6])

N.h1("12. C_4 Pathway (Hatch–Slack)")
N.para("Hatch and Slack worked on sugarcane. The first stable product was a <b>4-carbon</b> acid, <b>oxaloacetic acid (OAA)</b>. C_4 plants: <b>sugarcane, maize, sorghum</b> and many tropical grasses; also some dicots.")
N.h2("Kranz anatomy")
N.figure(fig["kranz"], 16.5, "Leaf section of a C₃ and a C₄ plant")
N.tbl([["Point", "Mesophyll cell of C_4 plant", "Bundle sheath cell of C_4 plant"], ["Chloroplasts", "Small, with well-developed <b>grana</b>", "Large, many, grana <b>absent or few</b>"], ["Wall", "Thin", "Thick; no intercellular spaces"], ["Enzyme", "<b>PEPcase</b>; no RuBisCO", "<b>RuBisCO</b>; no PEPcase"], ["Work", "First fixation of CO_2", "Calvin cycle"]], [3, 7, 7])
N.para("<b>Kranz</b> means wreath. The bundle sheath cells form a ring around the vascular bundle, with mesophyll outside.")
N.h2("Steps")
N.figure(fig["c4"], 16.5, "C₄ pathway in two types of cells")
N.numbered(["<b>Mesophyll:</b> PEP (3C) + CO_2 → OAA (4C). Enzyme: <b>PEP carboxylase</b> (PEPCO). It has no affinity for O_2.", "OAA is reduced to <b>malic acid</b> (4C) (aspartic acid in some plants) and moves to the bundle sheath.", "<b>Bundle sheath:</b> malic acid → pyruvic acid (3C) + <b>CO_2</b>.", "CO_2 becomes concentrated, so RuBisCO works only as carboxylase and runs the Calvin cycle.", "Pyruvic acid returns to the mesophyll. ATP is changed to AMP to make PEP again. This costs <b>2 ATP</b> per CO_2."])
N.box("remember", "ATP cost for one glucose", "C_3: <b>18</b> ATP. C_4: 18 + (6 × 2) = <b>30</b> ATP. Extra ATP in C_4 = <b>12</b>.")
N.box("def", "A small correction", "The book places PEP carboxylase in the chloroplast of the mesophyll cell and release of CO_2 in the cytoplasm. In fact PEP carboxylase works in the <b>cytosol</b> of mesophyll cells, and malic acid releases CO_2 inside the bundle sheath <b>chloroplast</b> (in maize and sugarcane).")

N.h1("13. CAM Pathway")
N.para("<b>Crassulacean Acid Metabolism</b> was first seen in the family Crassulaceae. It is found in desert succulents: <b>Kalanchoe, Opuntia, Aloe</b>. Their stomata open at <b>night</b> (<b>scotoactive</b>). This saves water.")
N.figure(fig["cam"], 16.5, "CAM: two steps separated by time")
N.bullets(["<b>Night, phase I (acidification):</b> CO_2 + PEP → OAA → malic acid, stored in the vacuole. The cell sap becomes acidic.", "<b>Day, phase II (deacidification):</b> stomata closed. Malic acid gives CO_2 in the same cell, and the Calvin cycle uses it with ATP and NADPH.", "Both enzymes are in the same mesophyll cell. There is <b>no Kranz anatomy</b>."])
N.tbl([["Point", "C_3", "C_4", "CAM"], ["First acceptor", "RuBP (5C)", "PEP (3C)", "PEP at night"], ["First product", "PGA (3C)", "OAA (4C)", "OAA (4C)"], ["Enzyme", "RuBisCO", "PEPcase, then RuBisCO", "PEPcase (night), RuBisCO (day)"], ["Cells", "Mesophyll", "Mesophyll and bundle sheath", "Mesophyll"], ["Separated by", "–", "<b>Space</b>", "<b>Time</b>"], ["Kranz anatomy", "No", "Yes", "No"], ["Photorespiration", "High", "Negligible", "Very low"], ["ATP per glucose", "18", "30", "30 or more"], ["Best temperature", "20 to 25 °C", "30 to 40 °C", "High, dry"], ["Examples", "Wheat, rice, potato", "Maize, sugarcane, sorghum", "Opuntia, Aloe"]], [3.6, 3.8, 4.8, 4.8])

N.h1("14. Factors Affecting Photosynthesis")
N.box("def", "Blackman's law of limiting factors (1905)", "When a process depends on a number of separate factors, its rate is controlled by the <b>slowest factor</b>: the one present in the least amount in relation to need.")
N.figure(fig["lims"], 16.5, "Effect of light, CO₂ and temperature")
N.para("<b>Example:</b> Suppose light is enough to use only 10 mg CO_2 per hour. If CO_2 is raised up to this amount, the rate rises. Beyond this it does not. Light is now limiting. When light is increased, the rate rises again until another factor limits it. So the graph breaks sharply into a <b>plateau</b>.")
N.h2("External factors")
N.bullets(["<b>Light:</b> highest rate in red, then blue. Under a forest canopy the rate is low. Bright diffused light is best. Very strong light destroys chlorophyll. In nature, light is saturating at about 10 percent of full sunlight.", "<b>CO_2:</b> the major limiting factor, because air has so little. Increase up to about 0.05 percent helps for long; higher amounts can be harmful over time. The book gives 1 percent as generally useful for most plants. (It prints '0.3 percent' for air on page 147; the correct value is 0.03.)", "<b>Greenhouse crops</b> such as tomato and bell pepper are given extra CO_2 for higher yield.", "<b>Temperature:</b> the dark reaction depends on enzymes. The optimum is <b>25 to 30 °C</b>; Opuntia can work at 55 °C. Above optimum the rate falls.", "<b>Water:</b> its effect is mostly <b>indirect</b>. Water stress closes stomata and reduces turgidity and leaf surface."])
N.h2("Internal factors")
N.bullets(["<b>Chlorophyll:</b> essential, but the rate is not strictly proportional to its amount, as it works like a biocatalyst. A small quantity is enough.", "<b>Accumulation of sugar</b> slows the process.", "Thickness of cuticle and epidermis, number and distribution of stomata, intercellular spaces, chlorenchyma and age of leaf also matter."])
N.h2("Significance")
N.bullets(["Makes food for all life, directly or indirectly.", "Changes solar energy into chemical energy.", "Releases O_2 for respiration and for the ozone layer; removes CO_2.", "Gave us fossil fuels: coal, petroleum, natural gas."])

N.h1("15. Textbook Exercise: Short Answers")
N.qa([
 ("Q1. Choose the correct option.", ["A. <b>(b)</b> liberate oxygen.   B. <b>(c)</b> ATP.   C. <b>(c)</b> 'characteristic of C_4 plants' is wrong.", "D. <b>(d)</b> both b and c.   E. <b>(b)</b> 18 ATP and 12 NADPH_2.", "F. <b>(c)</b> OAA and 3PGA. (OAA of maize really forms in mesophyll cells, not in the bundle sheath as the question says.)", "G. <b>(c)</b> porphyrin and phytol.   H. <b>(c)</b> proton, electron and oxygen.", "I. <b>(b)</b> 3 ATP + 2 NADPH_2.   J. <b>(d)</b> PGA and phosphoglycolate.   K. <b>(c)</b> PQ, cytochrome, PC and FeS."]),
 ("Q2 A. Light-dependent steps and their link with dark reactions.", "Excitation → photolysis → electron transport → photophosphorylation → NADPH. ATP and NADPH enter the stroma and drive the Calvin cycle; ADP and NADP^+ come back."),
 ("Q2 B. Distinguish between.", "See the tables: respiration and photorespiration (section 11), absorption and action spectrum (section 4), cyclic and non-cyclic (section 8)."),
 ("Q2 C. Steps common to C_3 and C_4 photosynthesis.", "Light reaction and the complete Calvin cycle: carboxylation by RuBisCO, reduction and regeneration."),
 ("Q2 D. Are dark reaction enzymes inside or outside the thylakoids?", "<b>Outside</b>, in the stroma. ATP and NADPH are also released on the stroma side."),
 ("Q2 E. Three phases of the Calvin cycle and significance.", "Carboxylation: fixes CO_2. Reduction: makes sugar and stores energy. Regeneration: makes RuBP again so that the cycle can continue."),
 ("Q2 F. Why are plants using more than 18 ATP favoured in the tropics?", "C_4 plants use 30 ATP, but the tropics have plenty of light to make ATP. In return they avoid photorespiration, work at high temperature and use less water."),
 ("Q2 G. Advantage of many pigment molecules in a photocentre?", "Wider range of light and faster supply of energy to the reaction centre (section 7)."),
 ("Q2 H. Why is chlorophyll green in reflected light and red in transmitted light?", "A leaf looks green because green light is absorbed least and is reflected and transmitted. A chlorophyll <b>extract</b> looks red by reflected light, because of fluorescence, and green by transmitted light. The question has these two the other way round; page 139 of the book states it correctly. Significance: absorbed red and blue light do the work, and in a living leaf the energy is used and not lost as fluorescence."),
 ("Q2 I. Why is photosynthesis the most important process in the biosphere?", "It is the only process that traps solar energy for life, makes food and gives oxygen."),
 ("Q2 J. Why does photolysis go with non-cyclic photophosphorylation?", "PS II electrons go to NADP^+ and do not return. Water must split to replace them. In cyclic flow the electron returns, so water is not needed."),
 ("Q2 K. Why is the C_3 pathway only in bundle sheath cells of C_4 plants?", "RuBisCO is present only there, and CO_2 is concentrated there."),
 ("Q2 L, Q. What if C_4 plants had no Kranz anatomy? Its significance?", "The two carboxylations could not be separated. CO_2 would not concentrate, RuBisCO would bind O_2 and photorespiration would occur. Kranz anatomy acts as a CO_2 pump and sends sugar quickly to the phloem."),
 ("Q2 M. Why does RuBisCO prefer carboxylation in C_4 plants?", "Malic acid gives CO_2 in the bundle sheath, so the CO_2 : O_2 ratio is high at the enzyme."),
 ("Q2 N. What if there were no accessory pigments?", "Less light (only narrow blue and red) would be absorbed, the rate would fall and chlorophyll would be destroyed by photo-oxidation."),
 ("Q2 O. How to identify a C_3 or C_4 plant?", "Cut a T.S. of leaf. Ring of large bundle sheath cells with many chloroplasts (Kranz) = C_4. Or use ^14CO_2: first product PGA = C_3, OAA = C_4."),
 ("Q2 P. Few bundle sheath cells, yet C_4 plants are highly productive. Explain.", "Each cell has many chloroplasts, gets concentrated CO_2, has no photorespiration and is next to phloem, so sugar is removed quickly."),
 ("Q3. Correct the pathway and name it.", "It is the <b>C_4 (Hatch–Slack) pathway</b>. Correct order: CO_2 enters the <b>mesophyll</b> cell → PEP + CO_2 → OAA → malic acid (all in mesophyll) → malic acid goes to bundle sheath → CO_2 released → C_3 pathway; pyruvic acid returns and forms PEP. See the C_4 figure."),
 ("Q4. Is something wrong in the scheme? Correct it.", "Yes. PS I and PS II are interchanged. Correct order: water → <b>PS II</b> → acceptor → cytochrome complex (ATP) → <b>PS I</b> → acceptor → NADP reductase → NADPH. Electrons of water go to PS II. See the Z scheme."),
 ("Can you tell? Xerophytes survive in high temperature. How?", "CAM plants open stomata at night, close them by day, store CO_2 as malic acid, and have thick cuticle and water-storing tissue."),
])

N.h1("16. Quick Revision")
N.tbl([["Ask yourself", "Answer"], ["O_2 comes from", "Water (Hill; Ruben and Kamen)"], ["Site of light / dark reaction", "Thylakoid membrane / stroma"], ["Reaction centre of PS I / PS II", "P700 / P680"], ["Only in stroma lamellae", "PS I alone; cyclic flow"], ["Mineral for photolysis", "Manganese (and chlorine)"], ["Highest H^+ concentration", "Lumen of thylakoid"], ["Primary CO_2 acceptor", "C_3: RuBP; C_4 and CAM: PEP"], ["First stable product", "C_3: PGA; C_4: OAA"], ["1 CO_2 / 1 glucose in C_3", "3 ATP + 2 NADPH / 18 ATP + 12 NADPH"], ["Organelles in photorespiration", "Chloroplast, peroxisome, mitochondrion"], ["O_2 is used in photorespiration in", "Chloroplast and peroxisome; CO_2 released in mitochondrion"], ["C_4 separates by / CAM by", "Space / time"], ["CO_2 saturation", "C_4 at 360 µL/L; C_3 beyond 450 µL/L"], ["Two photosystems shown by", "Red drop and Emerson effect"]], [7.5, 9.5])

N.pyqs("B11_12", [
 ("P265", 3, "Priestley (air), Ingenhousz (oxygen), Sachs (glucose), then absorption spectra."),
 ("P276", 1, "Chl a blue-green, chl b yellow-green, xanthophyll yellow, carotenoid yellow to yellow-orange.", dict(q="Match List I with List II.", m=[["List I", "List II"], ["A. Chlorophyll a", "I. Yellow to yellow-orange"], ["B. Chlorophyll b", "II. Yellow-green"], ["C. Xanthophyll", "III. Blue-green"], ["D. Carotenoid", "IV. Yellow"]], w=[7, 7], after=MC)),
 ("2018-91", 3, "Green sulphur bacteria use H_2S, so no oxygen is formed."),
 ("P293", 2, "Red drop and enhancement showed that two photosystems work together."),
 ("2023-106", 2, "PS II is P680."),
 ("2018-120", 2, "The light reaction gives NADPH, not NADH."),
 ("2020-65", 1, "Plastoquinone lies between PS II and cytochrome b_6f."),
 ("2021-146", 2, "Cyclic flow involves only PS I."),
 ("2023-101", 2, "Manganese is needed by the oxygen evolving complex."),
 ("P294", 2, "Protons collect in the thylakoid lumen."),
 ("2023-149", 2, "Membrane, proton pump, proton gradient and ATP synthase."),
 ("2022-129", 1, "ATP synthesis uses the breakdown of the <b>proton</b> gradient, not an electron gradient."),
 ("2023-135", 3, "6 × 3 = 18 ATP and 6 × 2 = 12 NADPH."),
 ("P261", 1, "Six turns per glucose; 3 × 6 = 18."),
 ("2020-42", 2, "RuBP + O_2 gives one PGA (3C) and one phosphoglycolate (2C). Only one 3-C molecule."),
 ("P313", 2, "RuBP oxygenation in the stroma and glycolate oxidation in the peroxisome use O_2."),
 ("2021-119", 4, "Sorghum is a C_4 plant: OAA."),
 ("2022-105", 4, "PEP is the acceptor in mesophyll cells, which lack RuBisCO. Both are correct."),
 ("2022-150", 1, "Many chloroplasts in bundle sheath cells run the Calvin cycle."),
 ("P315", 4, "2 extra ATP per CO_2 × 6 = 12."),
])
finish(N, "B11_Ch12_Photosynthesis", "Photosynthesis", "chlorophyll;mesophyll;discoid;stroma;grana;Thylakoid;lamellae;pigment;porphyrin;phytol;methyl;aldehyde;Carotene;Xanthophyll;accessory;photo-oxidation;photon;quantum;390 nm;Absorption spectrum;Action spectrum;chromatography;petroleum ether;acetone;fluorescence;Van Niel;Hill;Ruben;Kamen;ferric;haemoglobin;Chlorella;photolysis;Arnon;photophosphorylation;Light reaction;Dark reaction;excited state;ground state;reaction centre;P680;P700;Antenna;light harvesting;Photosystem I;Photosystem II;ferredoxin;plastocyanin;cytochrome;plastoquinone;NADP reductase;Cyclic;Non-cyclic;assimilatory power;Chemiosmosis;proton gradient;ATP synthase;Calvin;Benson;Nobel;Carboxylation;RuBP;RuBisCO;phosphoglyceric acid;Glycolytic reversal;1,3-diphosphoglyceric;PGAL;Regeneration;erythrose;sedoheptulose;xylulose;ribose;18 ATP;Photorespiration;PCO;oxygenase;phosphoglycolate;glycolate oxidase;glyoxylate;glycine;serine;peroxisome;25 percent;Hatch;sugarcane;maize;sorghum;oxaloacetic;Kranz;PEP;malic acid;pyruvic acid;AMP;30 ATP;Crassulacean;scotoactive;acidification;deacidification;Kalanchoe;Opuntia;Aloe;vacuole;Blackman;limiting;optimum;25 to 30;55 °C;turgidity;canopy;cuticle;chlorenchyma;ozone;fossil fuels;Moonlight;bubbles".split(";"))
