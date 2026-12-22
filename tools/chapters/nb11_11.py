"""Gurukul NOTES – Biology XI, Ch 11 Study of Animal Type: Cockroach."""
import tempfile
from bn import *
import nb11_11_figs as F
T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
MC = "Choose the correct answer from the options given below:"
N = BNotes("BIOLOGY – XI", "Ch11", class_label="11")
N.title("Chapter 11 : Study of Animal Type – Cockroach", "Complete notes for NEET  •  Maharashtra Board (Std XI) topics explained inside each topic")
N.box("key", "Chapter at a glance", ["<b>Order of study:</b> external features → body cavity → digestion → circulation → respiration → excretion → nervous system → reproduction → life cycle.", "<b>Numbers matter.</b> NEET asks segment numbers and counts: 10 pairs of spiracles, 13 heart chambers, 8 ovarioles, 14 to 16 eggs.", "<b>Frog</b> is also in the NEET syllabus (not in the board book). It is given in section 14.", "<b>NEET weight:</b> usually about 1 question, from cockroach or frog."])

N.h1("1. Habit, Habitat and Classification")
N.para("Cockroaches are found all over the world (<b>omnipresent</b>). They prefer damp, warm, dark places such as cracks, kitchens and sewers.")
N.bullets(["<b>Nocturnal:</b> active at night.", "<b>Omnivorous:</b> eats plant and animal material.", "<b>Cursorial:</b> a swift runner.", "<b>Species in India:</b> <i>Periplaneta americana</i>, <i>Blatta orientalis</i> and <i>Blattella germanica</i> (written Blatta germanica in the book)."])
N.tbl([["Rank", "Name", "Reason"], ["Kingdom", "<b>Animalia</b>", "No cell wall; heterotrophic"], ["Phylum", "<b>Arthropoda</b>", "Jointed legs, segmented body, chitinous exoskeleton"], ["Class", "<b>Insecta</b>", "Two pairs of wings, three pairs of walking legs"], ["Genus", "<b>Periplaneta</b>", "Nocturnal, straight wings"], ["Species", "<b>americana</b>", "Origin in the continent of America"]], [3, 4.5, 9.5])
N.h2("Exoskeleton")
N.para("The body is covered by a hard, waxy, <b>non-living</b> layer made of <b>chitin</b>, a nitrogen-containing <b>polysaccharide</b> (polymer of N-acetylglucosamine). It gives strength and shape, prevents water loss and gives a surface for muscle attachment.")
N.para("In each segment it forms hard plates called <b>sclerites</b>: one dorsal <b>tergum</b>, one ventral <b>sternum</b> and two lateral <b>pleurons</b> (pleura). Sclerites are joined by a thin, flexible <b>arthrodial membrane</b>, so the body can bend.")
N.box("act", "Curiosity box: why do insects need moulting?", "The exoskeleton is non-living and hard. It cannot grow with the body. So the insect sheds it from time to time and makes a new, larger one. This is <b>moulting</b> (ecdysis).")

N.h1("2. External Morphology")
N.para("The body is long, <b>bilaterally symmetrical</b> and <b>flattened dorso-ventrally</b>. It is shining red-brown. The adult is about 34 to 53 mm long. Cockroach is <b>triploblastic, eucoelomate</b> and truly segmented. The body has three regions: <b>head, thorax, abdomen</b>.")
N.figure(fig["views"], 15.5, "External features of cockroach")
N.h2("Head")
N.para("The head is triangular (ovate) and is formed by the <b>fusion of six segments</b>. It is attached at a right angle to the thorax by a thin, flexible neck (<b>cervix</b>), so it moves freely in all directions.")
N.figure(fig["headm"], 16.5, "Head and mouth parts")
N.bullets(["<b>Antennae (feelers):</b> a pair of long, filamentous structures in membranous <b>antennal sockets</b>. They detect <b>touch and smell</b>.", "<b>Fenestrae (ocellar spots):</b> white spots at the base of each antenna.", "<b>Compound eyes:</b> a pair of dark, kidney-shaped eyes made of many <b>ommatidia</b>."])
N.h2("Mouth parts: chewing and biting type")
N.para("They surround the <b>pre-oral cavity</b>, where food is received.")
N.tbl([["Part", "Structure", "Work"], ["<b>Labrum</b> (upper lip)", "Single flap", "Covers the mouth from above; holds food"], ["<b>Mandibles</b> (true jaws), 1 pair", "Dark, hard, toothed inner edge", "Move <b>sideways</b>; cut and crush food (adductor and abductor muscles)"], ["<b>Maxillae</b> (first maxillae), 1 pair", "Cardo, stipes, galea, lacinia, <b>maxillary palp</b>", "Hold food, help chewing; clean antennae and front legs; palps feel"], ["<b>Labium</b> (second maxillae; lower lip)", "Fused; 3-jointed <b>labial palps</b>", "Closes the cavity from below; prevents loss of food; pushes it in"], ["<b>Hypopharynx</b> (lingua, tongue)", "Single, cylindrical; plates called super-lingua", "Salivary duct opens at its base; mixes saliva with food"]], [4.6, 5.6, 6.8])
N.box("act", "Mouth parts of different insects", ["The mouth parts of an insect match its food:"])
N.figure(fig["mouths"], 16, "Mouth parts of common insects")
N.h2("Thorax")
N.para("It has three segments: <b>prothorax, mesothorax, metathorax</b>. Each has a pair of legs. The dorsal plate of the prothorax is the <b>pronotum</b>.")
N.figure(fig["legf"], 13.5, "Leg of cockroach")
N.para("Each leg has five parts (<b>podomeres</b>): <b>coxa, trochanter, femur, tibia, tarsus</b>. The tarsus has five <b>tarsomeres</b>. The last one has two <b>claws</b> and a soft pad, the <b>arolium</b>, which helps in clinging to smooth walls.")
N.tbl([["Point", "Forewings", "Hindwings"], ["Attached to", "<b>Mesothorax</b>", "<b>Metathorax</b>"], ["Look", "Dark, opaque, thick, leathery", "Thin, broad, membranous, transparent"], ["Name", "<b>Tegmina</b>", "True wings"], ["Work", "Cover and protect the hindwings", "<b>Flight</b>"]], [3.4, 6.8, 6.8])
N.h2("Abdomen")
N.para("The abdomen has <b>10 segments</b>. The posterior segments are telescoped, so the 8th and 9th terga lie hidden under the 7th. The 10th tergum is notched and carries a pair of many-jointed <b>anal cerci</b> in <b>both sexes</b>. They sense vibrations.")
N.para("<b>Spiracles:</b> 10 pairs of slit-like openings on the sides: <b>2 thoracic + 8 abdominal</b>.")
N.h2("How to tell male from female")
N.tbl([["Point", "Male", "Female"], ["<b>Anal styles</b>", "<b>Present</b>: a pair, short, unjointed, on the <b>9th sternum</b>", "<b>Absent</b>"], ["Anal cerci", "Present", "Present"], ["Abdomen", "Narrow, tapering", "Broad"], ["7th sternum", "Normal", "<b>Boat-shaped</b>; with the 8th and 9th sterna it forms the <b>genital (brood) pouch</b>"], ["Wings", "Extend beyond the tip of the abdomen", "Shorter"]], [3.4, 6.8, 6.8])
N.box("exam", "Anal cerci or anal styles?", "<b>Cerci</b>: 10th segment, jointed, <b>both sexes</b>. <b>Styles</b>: 9th sternum, unjointed, <b>only male</b>. NEET likes to mix these two.")

N.h1("3. Body Cavity")
N.para("The space around the organs is filled with blood (<b>haemolymph</b>), so it is called a <b>haemocoel</b>. It contains whitish <b>fat bodies</b> made of large polygonal cells. They store fat, protein and glycogen, and also help in excretion.")
N.box("act", "Use your brain power: why is the body cavity called haemocoel?", "Circulation is open. Blood does not stay in closed vessels; it flows into the body cavity and bathes the organs. <i>Haema</i> = blood, <i>coel</i> = cavity. (The true coelom is very small in adult arthropods.)")

N.h1("4. Digestive System")
N.para("It has the mouth parts, the <b>alimentary canal</b> (6 to 7 cm) and a pair of <b>salivary glands</b>. The canal has three regions.")
N.figure(fig["digest"], 16.5, "Digestive system, gizzard and salivary glands")
N.tbl([["Region", "Parts", "Work"], ["<b>Foregut</b> (stomodaeum); lined by cuticle", "<b>Pharynx</b>: short, muscular, with taste sensillae. <b>Oesophagus</b>: narrow tube. <b>Crop</b>: large, pear-shaped sac. <b>Gizzard</b> (proventriculus): six chitinous teeth, bristles", "Crop <b>stores</b> food. Gizzard <b>grinds</b> it; bristles <b>filter</b> it"], ["<b>Midgut</b> (mesenteron); no cuticle", "<b>Stomach</b> (ventriculus) with glandular lining; <b>6 to 8 hepatic (gastric) caeca</b>, blind tubes at the <b>junction of foregut and midgut</b>", "Secretes enzymes; <b>digestion and absorption</b>"], ["<b>Hindgut</b> (proctodaeum); lined by cuticle", "<b>Ileum</b>: short, with a sphincter; Malpighian tubules open at its start. <b>Colon</b>: longer and wider. <b>Rectum</b>: six rectal pads. <b>Anus</b> on 10th segment", "Carries waste; <b>reabsorbs water</b>"]], [4, 8.2, 4.8])
N.h2("Path of food")
N.para("Mouth → pharynx → oesophagus → <b>crop → gizzard</b> → stomach → ileum → colon → rectum → anus.")
N.h2("Salivary glands")
N.para("Each gland has two <b>glandular lobes</b> (white lobules that make saliva) and a sac-like <b>reservoir</b> (receptacle). The common salivary duct and common reservoir duct join to form the <b>efferent salivary duct</b>. It opens at the base of the hypopharynx.")
N.box("act", "Do you know? Cannibalism", "Cockroaches eat young cockroaches. Eating one's own kind is called <b>cannibalism</b>.")

N.h1("5. Circulatory System")
N.para("It is of the <b>open type</b>. It consists of haemolymph, a dorsal blood vessel and the haemocoel.")
N.bullets(["<b>Haemolymph</b> is <b>colourless</b>, because it has no pigment. It has plasma and seven types of cells (<b>haemocytes</b>). It carries food and uric acid, but <b>not oxygen</b>.", "<b>Two diaphragms</b> (dorsal and ventral) divide the haemocoel into <b>three sinuses</b>. The sinuses are connected by pores called <b>fenestrae</b>."])
N.figure(fig["circ_"], 16.5, "Dorsal vessel and body sinuses")
N.tbl([["Sinus", "Position", "Contains"], ["<b>Pericardial</b>", "Dorsal, very small", "Heart (dorsal vessel)"], ["<b>Perivisceral</b>", "Middle, <b>largest</b>", "Gut, fat bodies, reproductive organs"], ["<b>Perineural</b>", "Ventral, small; continues into legs", "Ventral nerve cord"]], [4, 6, 7])
N.para("<b>Heart:</b> a muscular tube about 2.5 cm long with <b>13 chambers</b> (3 thoracic + 10 abdominal). It is closed behind and open in front, where it continues as the <b>anterior aorta</b> into the head. The first 12 chambers have a pair of slits called <b>ostia</b>. Their valves let blood enter the heart only. <b>12 pairs of alary muscles</b> are attached to the dorsal diaphragm.")
N.h2("How the blood circulates")
N.tbl([["Phase", "Heart", "Alary muscles and diaphragm", "Blood flow"], ["<b>Diastole</b>", "Relaxes, expands", "Muscles <b>contract</b>; dorsal diaphragm becomes flat", "Perivisceral → pericardial sinus → through <b>ostia</b> → heart"], ["<b>Diastasis</b>", "Stays expanded", "–", "Short rest"], ["<b>Systole</b>", "Contracts from <b>back to front</b>; ostia closed", "Muscles relax; diaphragm becomes convex", "Heart → aorta → head → perivisceral and perineural sinuses"]], [2.6, 4.2, 5, 5.2])

N.h1("6. Respiratory (Tracheal) System")
N.para("A network of air tubes carries air <b>directly to every tissue</b>. Blood has no role in carrying oxygen.")
N.figure(fig["trach"], 15.5, "Tracheal system")
N.para("<b>Path of air:</b> spiracle → air sac → trachea → tracheole → tissue cell.")
N.bullets(["<b>Spiracles:</b> 10 pairs, opened and closed by <b>sphincters</b>.", "<b>Tracheae:</b> about 1 mm thick, with spiral or ring-like thickening of <b>chitin</b> that prevents collapse.", "<b>Tracheoles:</b> fine, blind, <b>without chitin</b>. The tip has a watery fluid. Gases dissolve in it and pass by <b>diffusion</b>.", "During great activity some fluid is drawn into the tissue. Air then comes closer to the cells, so more oxygen enters.", "Movements of thoracic and abdominal muscles renew the air."])
N.box("act", "Why does soap water kill a cockroach?", "Water alone does not enter the waxy spiracles. Soap lowers the surface tension of water. Soap water enters the spiracles and fills the tracheae. Air cannot reach the tissues, so the cockroach dies of suffocation. Soap is not a poison.")

N.h1("7. Excretory System")
N.para("The main organs are <b>Malpighian tubules</b>: about <b>100 to 150</b> thin, <b>yellow</b>, thread-like tubes at the <b>junction of midgut and hindgut</b>. They hang freely in the haemocoel.")
N.figure(fig["malp"], 14.5, "Working of a Malpighian tubule")
N.para("The tubule is lined by glandular cells with microvilli. The <b>distal</b> part secretes: it takes water and nitrogenous waste from haemolymph and forms <b>uric acid</b>. The <b>proximal</b> part reabsorbs. Uric acid passes to the ileum and goes out with faeces.")
N.para("Cockroach is <b>uricotelic</b>. Uric acid is almost insoluble, so very little water is lost. This suits a land insect.")
N.para("<b>Helping structures:</b> fat body, <b>nephrocytes</b> (urate cells), <b>uricose glands</b> (only in male) and cuticle (waste is thrown away at moulting).")

N.h1("8. Nervous System")
N.para("It is <b>ventral, solid and ganglionated</b>. A <b>ganglion</b> is a mass of nerve cell bodies.")
N.figure(fig["nerve"], 14, "Central nervous system")
N.h2("Central nervous system")
N.bullets(["<b>Brain (supra-oesophageal or cerebral ganglia):</b> above the oesophagus. Each is a fusion of <b>protocerebrum, deutocerebrum, tritocerebrum</b>.", "<b>Sub-oesophageal ganglion:</b> below the oesophagus; fusion of 3 pairs of ganglia.", "<b>Circum-oesophageal connectives</b> join them. Together they form the <b>nerve ring</b>.", "<b>Ventral nerve cord:</b> double, solid, with <b>9 ganglia: 3 thoracic + 6 abdominal</b>. The 6th abdominal ganglion is the largest and lies in the 7th segment."])
N.h2("Peripheral and autonomous nervous system")
N.bullets(["<b>PNS:</b> nerves from the brain go to eyes, antennae and labrum; from the sub-oesophageal ganglion to mandibles, maxillae and labium; from thoracic ganglia to legs and wings; from abdominal ganglia to abdominal organs.", "<b>ANS:</b> four ganglia and a retrocerebral complex. <b>Frontal</b> (above pharynx), <b>hypocerebral</b> (on oesophagus), <b>ingluvial or visceral</b> (on crop), <b>ventricular</b> (on gizzard)."])
N.box("exam", "A cockroach lives for days without its head. Why?", "The head has only a small part of the nervous system. The rest lies along the ventral side of the body. Breathing is through spiracles, not through the head. So it can live for a few days (up to a week).")

N.h1("9. Sense Organs and Vision")
N.tbl([["Sense organ", "Location", "Function"], ["Antennae", "Head, in antennal sockets", "Touch and smell"], ["Compound eyes", "Sides of the head", "Vision, detect movement"], ["Maxillary palps", "On maxillae", "Touch, taste of food"], ["Labial palps", "On labium", "Touch, taste"], ["Anal cerci", "10th segment", "Vibrations of air and ground"]], [4.4, 6, 6.6])
N.figure(fig["eye"], 15, "Compound eye and mosaic vision")
N.para("Each eye has about <b>2000 hexagonal ommatidia</b>. Each ommatidium forms an image of a very small part of the object. All together give a <b>mosaic image</b>: <b>more sensitivity, less resolution</b>. The insect cannot see detail but detects the slightest movement. It is common at night, so it is called <b>nocturnal vision</b>.")
N.tbl([["Point", "Simple eye (human)", "Compound eye"], ["Lenses", "One lens", "Many ommatidia"], ["Image", "One clear, inverted image", "Mosaic, hazy image"], ["Focus", "Can focus near and far", "Cannot change focus"], ["Best at", "Detail and colour", "Movement, wide view"]], [3, 7, 7])

N.h1("10. Reproductive System")
N.para("Cockroach is <b>dioecious</b>: sexes are separate.")
N.figure(fig["male"], 16.5, "Reproductive organs of cockroach")
N.tbl([["Organ", "Male"], ["<b>Testes</b>", "One pair, on the sides of the <b>4th to 6th</b> abdominal segments; make sperms"], ["<b>Vas deferens</b>", "From each testis; opens into the ejaculatory duct through the seminal vesicle"], ["<b>Seminal vesicles</b>", "Store sperms; glue them into bundles called <b>spermatophores</b>"], ["<b>Mushroom gland</b> (utricular)", "Accessory gland in the <b>6th to 7th</b> segments"], ["<b>Ejaculatory duct</b>", "Opens at the male <b>gonopore</b>, ventral to the anus"], ["<b>Phallomeres</b> (gonapophyses)", "Three asymmetrical chitinous external genitalia"]], [5, 12])
N.tbl([["Organ", "Female"], ["<b>Ovaries</b>", "One pair, in the <b>2nd to 6th</b> abdominal segments; each has <b>8 ovarioles</b> with a chain of developing ova"], ["<b>Oviducts</b>", "Two lateral oviducts join to form the common oviduct (<b>vagina</b>), which opens into the genital chamber"], ["<b>Spermatheca</b>", "In the <b>6th</b> segment; <b>stores sperms</b>"], ["<b>Collaterial glands</b>", "One pair; secrete the wall of the <b>ootheca</b>"], ["<b>Gonapophyses</b>", "Six chitinous plates around the genital pore"]], [5, 12])

N.h1("11. Fertilisation and Development")
N.numbered(["Male and female join by their posterior ends. <b>Spermatophores</b> are placed in the genital chamber.", "Sperms move to the <b>spermatheca</b>.", "Eggs from both ovaries come alternately into the genital chamber. Sperms fertilise them there. Fertilisation is <b>internal</b>.", "Secretion of collaterial glands hardens around the eggs to form the <b>ootheca</b>."])
N.para("<b>Ootheca:</b> dark reddish to blackish brown capsule, about <b>8 mm</b> long, with <b>14 to 16 fertilised eggs</b> in two rows. It is dropped or glued in a humid crack near food. A female makes <b>9 to 10</b> oothecae.")
N.figure(fig["life"], 16, "Life cycle: gradual metamorphosis")
N.bullets(["Development is <b>paurometabolous</b> (gradual): egg → <b>nymph</b> → adult. There is no larva or pupa.", "Embryonic period: about 58 days at 24 °C and 32 days at 30 °C.", "The nymph looks like the adult but is small, wingless and sexually immature. It moults about <b>13 times</b>. The stage between two moults is an <b>instar</b>.", "The last nymphal stage has <b>wing pads</b>. Only adults have <b>wings</b>."])

N.h1("12. Cockroach and Man")
N.bullets(["<b>Harmful:</b> damages clothes, shoes, paper; contaminates food with a bad smell; carries germs of <b>cholera, diarrhoea, tuberculosis, typhoid</b> from sewers.", "<b>Useful:</b> food of amphibians, birds, lizards and rodents; eaten by some people in South America, China and Myanmar; used in laboratories for research.", "<b>Bio-indicator:</b> its presence shows unhygienic conditions."])
N.h2("Control")
N.bullets(["<b>Good sanitation:</b> clean dark, humid places; fill cracks; do not let garbage collect; keep drain traps filled with water.", "<b>Chemicals:</b> organophosphates, carbamates, pyrethroids, boric acid."])

N.h1("13. Numbers to Remember")
N.tbl([["Item", "Number", "Item", "Number"], ["Head segments", "6", "Spiracles", "10 pairs (2 + 8)"], ["Thoracic segments", "3", "Heart chambers", "13 (3 + 10)"], ["Abdominal segments", "10", "Alary muscles", "12 pairs"], ["Leg parts", "5", "Ganglia in nerve cord", "9 (3 + 6)"], ["Gizzard teeth", "6", "Ommatidia per eye", "about 2000"], ["Hepatic caeca", "6 to 8", "Ovarioles per ovary", "8"], ["Malpighian tubules", "100 to 150", "Eggs in an ootheca", "14 to 16"], ["Rectal pads", "6", "Moults", "about 13"]], [4.5, 3.6, 4.8, 4.1])

N.h1("14. NEET Extra: Frog (Rana tigrina)")
N.para("The frog is a <b>cold-blooded (poikilothermic)</b> amphibian. It changes colour for hiding (<b>mimicry / camouflage</b>). It sleeps through summer (<b>aestivation</b>) and winter (<b>hibernation</b>).")
N.tbl([["System", "Points asked in NEET"], ["<b>External</b>", "Skin moist and smooth; it never drinks but absorbs water by skin. Body = head + trunk; <b>no neck, no tail</b>. Eyes have a <b>nictitating membrane</b>; <b>tympanum</b> is the ear. Forelimb 4 digits, hindlimb <b>5 digits</b> with web"], ["<b>Male</b>", "<b>Vocal sacs</b> and a <b>copulatory pad on the first digit of the forelimb</b>"], ["<b>Digestive</b>", "Short canal (carnivore). Bilobed tongue catches prey. Bile and pancreatic juice come by a common duct"], ["<b>Respiration</b>", "In water: <b>skin</b> (cutaneous). On land: skin, buccal cavity and lungs. During sleep: skin"], ["<b>Heart</b>", "<b>Three chambers:</b> two atria, one ventricle. <b>Sinus venosus</b> receives blood from the venae cavae and joins the <b>right atrium</b>. Conus arteriosus leaves the ventricle"], ["<b>Portal systems</b>", "<b>Hepatic:</b> intestine to liver. <b>Renal:</b> lower part of the body to kidney"], ["<b>Blood</b>", "RBCs are <b>nucleated</b> and have haemoglobin"], ["<b>Excretion</b>", "Kidneys (mesonephric); adult is <b>ureotelic</b>"], ["<b>Nervous</b>", "<b>10 pairs</b> of cranial nerves. Forebrain: olfactory lobes, cerebral hemispheres, diencephalon. Midbrain: optic lobes. Hindbrain: cerebellum, medulla oblongata"], ["<b>Male ducts</b>", "Testis → <b>vasa efferentia (10 to 12)</b> → kidney → <b>Bidder's canal</b> → urinogenital duct → cloaca"], ["<b>Female</b>", "Ovaries are not joined to kidneys. Oviduct and ureter open <b>separately</b> in the cloaca. Lays 2500 to 3000 eggs; <b>external</b> fertilisation; <b>tadpole</b> larva"]], [3.2, 13.8])
N.figure(fig["frog"], 15, "Urinogenital organs of frog")

N.h1("15. Textbook Exercise: Short Answers")
N.qa([
 ("Q1. Choose the correct option.", ["A. Chitin is a <b>(b) carbohydrate</b>.", "B. Mouth parts: <b>(b) chewing and biting</b>.", "C. Spiracle is a part of the <b>(b) respiratory</b> system.", "D. Part of the digestive system: <b>(b) hypopharynx</b>.", "E. Brain of cockroach: <b>(a) supra-oesophageal ganglion</b>."]),
 ("Q2 A, G. Describe the circulatory system.", "Section 5: open type, haemolymph, sinuses, heart, ostia, alary muscles, three phases, figure."),
 ("Q2 B. Tracheal system.  C. Nervous system.", "Section 6 and section 8, with figures."),
 ("Q2 D. Female reproductive system.  E. Digestive system.", "Sections 10 and 4, with figures."),
 ("Q2 F. Cockroaches are killed by putting them in soap water. How?", "Soap water enters the spiracles and blocks the tracheae. Oxygen cannot reach the tissues, so the insect dies of suffocation (box in section 6)."),
 ("Q3 A. How will you identify male and female cockroach?", "Male: anal styles present, narrow abdomen. Female: no anal styles, broad abdomen, boat-shaped 7th sternum with brood pouch."),
 ("Q3 B. Note on gizzard.", "Small, round, muscular last part of the foregut. Thick circular muscles, <b>six chitinous teeth</b> crush the food, bristles filter it. Only fine food passes to the midgut."),
 ("Q3 C. Systematic position.", "See the table in section 1."),
 ("Q3 D. What if the cockroach had no gizzard?", "Food would not be ground finely or filtered. Enzymes would act slowly on large pieces, so digestion and absorption would be incomplete, and hard pieces might injure the soft midgut."),
 ("Q3 E. Eyes of cockroach and human: functional difference?", "Cockroach: compound eyes, mosaic hazy image, very sensitive to movement. Human: simple eye, one sharp image, can focus at different distances."),
 ("Q3 F. Respiratory systems of cockroach and human: functional difference?", "Cockroach: air goes directly to tissues through tracheae; blood does not carry oxygen. Human: gases are exchanged in lungs and carried by haemoglobin of blood."),
 ("Q4. Explain in short.", ["A. <b>Anal cerci:</b> pair of jointed sensory structures on the 10th segment in both sexes.", "B. <b>Ganglion:</b> a swelling made of nerve cell bodies.", "C. <b>Hypopharynx:</b> tongue; carries the salivary opening and mixes saliva with food.", "D. <b>Mesenteron:</b> midgut, the region of digestion and absorption.", "E. <b>Tergum:</b> dorsal plate of each segment.", "F. <b>Ootheca:</b> egg case with 14 to 16 fertilised eggs.", "G. Heart has <b>13</b> chambers."]),
])

N.h1("16. Quick Revision")
N.tbl([["Ask yourself", "Answer"], ["Tegmina arise from", "Mesothorax"], ["Joins sclerites", "Arthrodial membrane"], ["Only in male", "Anal styles, mushroom gland, phallic gland, uricose gland"], ["Only in female", "Spermatheca, collaterial glands, brood pouch"], ["Stores food / grinds food", "Crop / gizzard"], ["Caeca / Malpighian tubules are at", "Foregut–midgut junction / midgut–hindgut junction"], ["Excretory product", "Uric acid (uricotelic)"], ["Blood", "Colourless haemolymph; no role in O_2 transport"], ["Largest sinus", "Perivisceral"], ["Brain", "Supra-oesophageal ganglion"], ["Vision", "Mosaic: more sensitive, less resolution"], ["Development", "Paurometabolous: egg, nymph, adult"], ["Change after last moult", "Both pairs of wings develop"]], [7.5, 9.5])

N.pyqs("B11_11", [
 ("2022-172", 1, "Forewings (tegmina) are attached to the mesothorax."),
 ("P95", 4, "Forewings are opaque, leathery and mesothoracic. Hindwings are transparent and metathoracic. Both statements are wrong."),
 ("P116", 4, "A thin, flexible arthrodial membrane joins the sclerites."),
 ("P90", 2, "Anal cerci are on the 10th segment in both sexes."),
 ("2018-149", 2, "Anal (caudal) styles are found only in the male."),
 ("P129", 1, "10 pairs of spiracles: 2 thoracic, 8 abdominal. Frog has no neck; in rat the right kidney is a little higher."),
 ("2019-171", 1, "Food is first stored in the crop and then ground in the gizzard."),
 ("P91", 1, "Crop stores; caeca at foregut–midgut; Malpighian tubules at midgut–hindgut; gizzard grinds.", dict(q="Match List I with List II (digestive system of cockroach).", m=[["List I", "List II"], ["A. Structure used for storing food", "I. Gizzard"], ["B. Ring of 6–8 blind tubules at junction of foregut and midgut", "II. Gastric caeca"], ["C. Ring of 100–150 yellow thin filaments at junction of midgut and hindgut", "III. Malpighian tubules"], ["D. Structure used for grinding food", "IV. Crop"]], w=[11, 5], after=MC)),
 ("2021-182", 3, "Gastric caeca are at the junction of <b>foregut and midgut</b>, so (3) is incorrect."),
 ("P1412", 2, "Periplaneta is an arthropod with open circulation. Octopus (cephalopod) and annelids have closed circulation."),
 ("P442", 3, "Insects have tracheae. Body fluid does not carry oxygen."),
 ("2023-200", 4, "Uricose gland, nephrocytes and fat body help in excretion. Phallic and collaterial glands are reproductive."),
 ("P93", 2, "It excretes uric acid."),
 ("2020-25", 3, "Most of the nervous system lies along the ventral side of the body."),
 ("P87", 4, "Collaterial gland and spermatheca are female organs. The other three are found in the male."),
 ("P113", 3, "Anal cerci are sensory structures on the 10th tergum. They do not open into the chamber."),
 ("2013-141", 3, "Nymphs have only wing pads. Wings appear after the last moult. (The source paper gives no key; solved here.)"),
 ("P112", 4, "Earthworm has direct development and cockroach develops gradually through nymphs. So row (4) is incorrect."),
 ("P81", 4, "Only male frogs have vocal sacs and a copulatory pad."),
 ("P83", 2, "The renal portal system joins the lower part of the body to the kidney."),
])
finish(N, "B11_Ch11_Cockroach", "Study of Animal Type – Cockroach", "omnipresent;Nocturnal;Omnivorous;Cursorial;Periplaneta;orientalis;germanica;Arthropoda;Insecta;chitin;sclerites;tergum;sternum;pleuron;moulting;bilaterally symmetrical;triploblastic;eucoelomate;haemocoel;haemolymph;six segments;cervix;Antennae;antennal socket;Fenestrae;ocellar;ommatidia;mosaic;pre-oral;Labrum;Mandibles;Maxillae;cardo;stipes;galea;lacinia;Labium;Hypopharynx;lingua;prothorax;mesothorax;metathorax;podomeres;coxa;trochanter;femur;tibia;tarsus;tarsomeres;arolium;Tegmina;Hindwings;Spiracles;anal cerci;anal style;fat bodies;Foregut;stomodaeum;Midgut;mesenteron;Hindgut;proctodaeum;Pharynx;sensillae;Oesophagus;Crop;Gizzard;proventriculus;ventriculus;caeca;Ileum;Colon;Rectum;rectal pads;Salivary;reservoir;efferent salivary duct;cannibalism;haemocytes;diaphragm;alary;pericardial;perivisceral;perineural;13 chambers;ostia;aorta;Systole;Diastole;Diastasis;trachea;tracheole;Malpighian;uricotelic;nephrocytes;uricose;ganglion;supra-oesophageal;Sub-oesophageal;Circum-oesophageal;protocerebrum;deutocerebrum;tritocerebrum;Ventral nerve cord;Frontal;hypocerebral;ingluvial;ventricular;dioecious;Testes;Vas deferens;Seminal vesicle;Mushroom gland;utricular;Phallomere;spermatophore;ovarioles;vagina;genital chamber;Spermatheca;Collaterial;Gonapophyses;Ootheca;paurometabolous;nymph;instar;wing pad;cholera;tuberculosis;Bio-indicator;Organophosphates;carbamates;pyrethroids;boric acid".split(";"))
