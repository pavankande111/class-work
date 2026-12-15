"""Gurukul NOTES – Std 10 Science & Technology Part 2, Ch 6 Animal Classification."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import n06_s2_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- checks ----------------
NONCH = ["Protozoa", "Porifera", "Cnidaria", "Platyhelminthes", "Aschelminthes", "Annelida", "Arthropoda", "Mollusca", "Echinodermata", "Hemichordata"]
NEW = ["Porifera", "Cnidaria", "Platyhelminthes", "Aschelminthes", "Annelida", "Arthropoda", "Mollusca", "Echinodermata", "Hemichordata", "Chordata"]
CLASSES = ["Cyclostomata", "Pisces", "Amphibia", "Reptilia", "Aves", "Mammalia"]
assert len(NONCH) == 10 and len(NEW) == 10 and len(CLASSES) == 6
assert set(NEW) - set(NONCH) == {"Chordata"} and set(NONCH) - set(NEW) == {"Protozoa"}   # Protozoa moves to Protista in the new system
COEL = {"Porifera": "acoelomate", "Cnidaria": "acoelomate", "Platyhelminthes": "acoelomate", "Aschelminthes": "pseudocoelomate"}
assert all(COEL.get(p, "eucoelomate") == "eucoelomate" for p in NEW[4:])
assert 5 == len(["Monera", "Protista", "Plantae", "Fungi", "Animalia"])

N = Notes("SCIENCE & TECHNOLOGY – II", "Ch6", class_label="10")
N.title("Chapter 6 : Animal Classification", "Complete notes for SSC Board  •  with CET / NEET foundation points")
N.box("key", "Chapter at a glance", ["Need and benefits of animal classification; history (artificial → natural → evolutionary)",
      "Traditional (conventional) system – non-chordates (10 phyla) and chordates", "New system – criteria: grade of organization, symmetry, germ layers, coelom, segmentation",
      "Kingdom Animalia – 10 phyla with characters and examples; sub-phyla of Chordata; 6 classes of Vertebrata"])

N.h1("1. Classification of Living Organisms – Recall")
N.box("remember", "Can you recall?", ["<b>Criteria used for classification:</b> type of cell (prokaryotic / eukaryotic), number of cells (unicellular / multicellular), mode of nutrition (autotrophic / heterotrophic), body organization, presence of cell wall, etc.",
      "<b>Five-kingdom system (Robert Whittaker):</b> Monera, Protista, Plantae, Fungi, Animalia.",
      "<b>Plants</b> were classified into cryptogams (thallophyta, bryophyta, pteridophyta) and phanerogams (gymnosperms, angiosperms – monocots and dicots)."])
N.figure(fig["kingdoms"], 15.5, "Fig. 6.1 Classification of living organisms – completed chart")
N.para("There is huge diversity among animals – small and big, terrestrial and aquatic, crawling, swimming and flying, with scales, feathers or hair. The estimated number of animal species on Earth is about <b>7 million</b>. "
       "It is impossible to study each species, so animals are put into groups and sub-groups based on similarities and differences.", after=2)
N.box("def", "Animal classification", ["Formation of <b>groups and sub-groups</b> of animals depending upon <b>similarities and differences</b> among them is called <b>animal classification</b>."])
N.h2("Benefits of animal classification")
N.numbered(["Study of animals becomes convenient.", "Study of a few animals of a group helps to understand the entire group.", "It gives an idea about animal <b>evolution</b>.",
            "Animals can be easily <b>identified</b> with great accuracy.", "It helps to understand the relationship of animals with other living organisms.",
            "It helps to understand the habitat of each animal and its exact role in nature.", "It helps to understand various <b>adaptations</b> shown by animals."])

N.h1("2. History of Animal Classification (Exercise Q3)")
N.table([["Stage", "Scientists", "Basis"], ["Artificial method", "<b>Aristotle</b> (Greek philosopher – first to classify animals); also Theophrastus, Pliny, John Ray, Linnaeus", "Body size, habits and habitats"],
         ["Natural system", "Later scientists", "Body organization, types of cells, chromosomes, bio-chemical properties, etc."],
         ["Evolutionary (phylogenetic) system", "<b>Dobzhansky and Meyer</b>", "Evolutionary relationships"], ["Recent system", "<b>Carl Woese</b>", "Proposed new classification (molecular basis)"],
         ["Five-kingdom system (used now)", "<b>Robert Whittaker</b>", "All multicellular animals in Kingdom Animalia; criteria: body organization, symmetry, body cavity, germ layers, segmentation"]], widths=[4.0, 7.0, 6.0])
N.shade_header()
N.para("Thus the criteria of classification changed from simple external features to internal structure, cells, chromosomes, biochemistry and evolution as science progressed – these are the <b>progressive changes in animal classification</b>.", after=3)

N.h1("3. Traditional (Conventional) Method of Classification")
N.para("Traditionally, depending upon the <b>presence or absence of notochord</b>, the animal kingdom was divided into two groups – <b>Non-chordates</b> and <b>Chordates</b>.", after=2)
N.table([["Character", "Non-chordates", "Chordates"], ["Notochord", "Body not supported by rod-like notochord", "Body supported by notochord (at least in some stage)"],
         ["Pharyngeal gill slits", "Absent", "Gill slits or lungs present for respiration"], ["Nerve cord", "If present – on <b>ventral</b> side, <b>solid and paired</b>", "On <b>dorsal</b> side, <b>hollow</b> (single)"],
         ["Heart", "If present – on <b>dorsal</b> side", "On <b>ventral</b> side"], ["Groups", "10 phyla", "One phylum Chordata – 3 sub-phyla"]], widths=[3.5, 6.75, 6.75])
N.shade_header()
N.box("def", "Notochord", ["A long, <b>rod-like supporting structure</b> present on the <b>dorsal side</b> of the animal body. It keeps the nerve tissue isolated from the remaining body."])
N.figure(fig["chordate"], 15.0, "Fig. 6.2 Characteristics of chordates")
N.figure(fig["conventional"], 16.0, "Fig. 6.3 Conventional system of animal classification")
N.box("remember", "Do you know?", ["All chordates are in a single phylum – <b>Phylum Chordata</b>, divided into 3 sub-phyla: <b>Urochordata, Cephalochordata and Vertebrata</b>.",
      "Sub-phylum Vertebrata has <b>6 classes</b>: Cyclostomata, Pisces, Amphibia, Reptilia, Aves and Mammalia."])

N.h1("4. New System of Classification – Criteria")
N.para("At present, according to the <b>five-kingdom classification of Robert Whittaker</b>, all multicellular animals are included in <b>Kingdom Animalia</b>. Criteria: body organization, body symmetry, body cavity, germ layers, segmentation, etc. "
       "(Unicellular Protozoa are now placed in Kingdom Protista.)", after=3)
N.h2("A. Grades of organization")
N.table([["Grade", "Meaning", "Example"], ["Protoplasmic grade", "Unicellular – all functions by the same single cell", "Amoeba, Paramecium (Protista)"],
         ["Cellular grade", "Multicellular, but <b>tissues not formed</b>; cells do different jobs", "Porifera (Sycon)"],
         ["Cell–tissue grade", "Cells form <b>tissues</b> which perform all body functions", "Cnidaria (Hydra, jellyfish)"],
         ["Tissue–organ grade", "Tissues form some <b>organs</b>, but complete organ systems are not formed", "Flatworms (Planaria)"],
         ["Organ–system grade", "Organs join to form <b>organ systems</b> for specific functions", "Crab, frog, human, etc."]], widths=[3.8, 8.7, 4.5])
N.shade_header()
N.figure(fig["grades"], 16.5, "Figs. 6.4 – 6.8 Grades of organization")
N.figure(fig["humanfig"], 7.0, "Fig. 6.8 Organ-system grade – human (Observe: label the organs)")
N.box("ex", "Observe – organs / organ systems in the human body", ["Organs: brain, lungs, heart, liver, stomach, intestine, kidneys, etc.",
      "Organ systems: digestive, respiratory, circulatory, excretory, nervous, skeletal, muscular, reproductive, endocrine and integumentary (skin) systems."])
N.h2("B. Body symmetry")
N.para("If the body of an animal is cut through an imaginary axis, it may or may not give two equal halves.", after=2)
N.bullets(["<b>Asymmetrical body:</b> no imaginary axis gives two equal halves. Ex. some sponges (Spongilla), snail.",
           "<b>Radial symmetry:</b> a cut through the central axis in <b>any plane</b> gives two equal halves. Ex. star fish – <b>5 different planes</b> through its central axis give equal halves; Hydra, jellyfish.",
           "<b>Bilateral symmetry:</b> only <b>one</b> imaginary plane gives two equal halves (right and left). Ex. insects, fishes, frog, birds, human."])
N.figure(fig["symmetry"], 16.0, "Fig. 6.9 Types of body symmetry")
N.box("ex", "Activity – human body and Spongilla", ["Human body: only one plane (mid-sagittal, from head to between legs) gives two equal halves → <b>bilateral symmetry</b>.",
      "Spongilla: no plane gives equal halves → <b>asymmetrical</b>."])
N.h2("C. Germ layers – diploblastic and triploblastic")
N.para("In multicellular animals, <b>germ layers</b> are formed during early embryonic development; all tissues of the body develop from them.", after=2)
N.bullets(["<b>Diploblastic:</b> only two germ layers – <b>ectoderm and endoderm</b> (with a non-living layer, mesoglea, between them). Ex. all Cnidarians.",
           "<b>Triploblastic:</b> three germ layers – <b>ectoderm, mesoderm and endoderm</b>. Ex. most of the remaining animals (Platyhelminthes onwards)."])
N.figure(fig["germ"], 13.5, "Fig. 6.10 Diploblastic and triploblastic")
N.h2("D. Body cavity (coelom)")
N.box("def", "Coelom", ["The cavity between the body wall and the internal organs is called the <b>body cavity or coelom</b>. A true coelom forms from the <b>mesoderm</b> during embryonic development."])
N.bullets(["<b>Eucoelomates</b> (true body cavity): Annelida and all phyla after it – Arthropoda, Mollusca, Echinodermata, Hemichordata, Chordata.",
           "<b>Acoelomates</b> (no body cavity): Porifera, Cnidaria and Platyhelminthes.",
           "<b>Pseudocoelomates</b>: Aschelminthes – they have a body cavity, but it is not formed in the above (mesodermal) way; it is not lined by mesoderm on all sides."])
N.figure(fig["coelom"], 16.0, "Fig. 6.11 Animal types as per body cavity")
N.h2("E. Body segmentation")
N.para("If the body is divided into small, similar units, it is a <b>segmented body</b> and each unit is a <b>segment</b>. Ex. earthworm (Annelida) – <b>metameric segmentation</b>; arthropods are also segmented.", after=3)
N.figure(fig["newchart"], 16.5, "New system of classification of Kingdom Animalia (book chart)")

# ---------------- phyla ----------------
N.h1("5. Kingdom Animalia – Non-chordate Phyla")
N.h2("1. Phylum Porifera (sponges)")
N.numbered(["Simplest body plan; called <b>sponges</b>; numerous pores on the body – <b>ostia</b> (inlets) and <b>oscula</b> (outlets).", "Aquatic; most are marine, few fresh-water.",
            "Most have an <b>asymmetrical</b> body; cellular grade; acoelomate.", "Special cells – <b>collar cells</b> (choanocytes).", "Always attached to the substratum – no locomotion – <b>sedentary</b>.",
            "Spongy body supported by <b>spicules</b> (calcium carbonate or silica) or <b>spongin fibres</b>.", "Feed on small organisms taken in with water: water enters through <b>ostia</b> and leaves through <b>oscula</b>.",
            "Reproduce asexually by <b>budding</b> and/or sexually; good power of <b>regeneration</b>."])
N.para("<b>Examples:</b> Sycon, Euspongia (bath sponge), Hyalonema, Euplectella, Spongilla (fresh water).", after=2)
N.figure(fig["porifera"], 13.0, "Fig. 6.5 / 6.12 Sycon and collar cell")
N.box("remember", "Do you know? – Bath sponge", ["Black, somewhat round; body mainly of fibres of the protein <b>spongin</b>, so it has good water-holding capacity.",
      "Used for bathing, making pillows and cushions, and as wetting material for sticking postal stamps and counting currency notes."])
N.h2("2. Phylum Coelenterata / Cnidaria")
N.numbered(["Body cylindrical – <b>polyp</b>, or umbrella-like – <b>medusa</b>.", "Mostly marine; few fresh-water (Hydra).", "Body <b>radially symmetrical</b> and <b>diploblastic</b>; cell–tissue grade; acoelomate.",
            "<b>Cnidoblast</b>-bearing tentacles around the mouth: tentacles capture prey; cnidoblasts <b>inject toxin</b> into prey and are also used for protection."])
N.para("<b>Examples:</b> Hydra, Adamsia (sea anemone), Physalia (Portuguese man-of-war), Aurelia (jellyfish), corals.", after=2)
N.figure(fig["cnidaria"], 14.5, "Fig. 6.6 / 6.13 Hydra and jellyfish")
N.box("act", "Surprising information – Corals", ["Coral reefs in the ocean are colonies of certain cnidarians (coral polyps) which secrete hard skeletons of <b>calcium carbonate</b>. The precious stone <b>‘Coral’ (Povala)</b> and <b>coral powder (Praval bhasma)</b> used in Ayurveda come from these reefs.",
      "Reefs are home to huge biodiversity and protect coasts. In India – Gulf of Mannar, Gulf of Kutch, Lakshadweep, Andaman and Nicobar islands."])
N.h2("3. Phylum Platyhelminthes (flatworms)")
N.numbered(["Body slender and <b>flat like a leaf or strip</b> – hence <b>flatworms</b>.", "Mostly <b>endoparasites</b>; few free-living and aquatic.", "<b>Acoelomate</b> and <b>bilaterally symmetrical</b>; tissue–organ grade.",
            "<b>Triploblastic</b> – ectoderm, mesoderm and endoderm.", "<b>Hermaphrodite</b> – male and female reproductive systems in the same body."])
N.para("<b>Examples:</b> Planaria, liver fluke, tapeworm.", after=2)
N.figure(fig["platy"], 16.0, "Fig. 6.7 / 6.14 Animals of phylum Platyhelminthes")
N.h2("4. Phylum Aschelminthes (round worms)")
N.numbered(["Body long, thread-like or cylindrical – <b>round worms</b>.", "Free-living (aquatic or terrestrial) or endoparasites.", "<b>Triploblastic</b> and <b>pseudocoelomate</b>.",
            "Body <b>non-segmented</b>, covered with tough <b>cuticle</b>.", "<b>Unisexual</b> (sexes separate; male smaller with curved tail)."])
N.para("<b>Examples:</b> Ascaris (intestinal worm), filarial worm (Wuchereria), Loa loa (eye worm).", after=2)
N.figure(fig["aschel"], 15.0, "Fig. 6.15 Ascaris – female and male")
N.table([["Internet is my friend", "How infection occurs", "Prevention / treatment"],
         ["Tapeworm in man", "Eating raw / undercooked pork or beef containing larval cysts", "Eat well-cooked meat, meat inspection, hygiene, sanitary latrines; anti-worm medicine"],
         ["Liver fluke in goat, sheep", "Grazing on wet grass near water having larval cysts (snail is the intermediate host)", "Drain marshy pastures, control snails, avoid grazing near water, regular deworming"],
         ["Ascaris", "Swallowing eggs with contaminated food, water, vegetables or dirty hands (soil with faeces)", "Wash hands and vegetables, safe water, use toilets; treatment with anti-helminthic drugs (e.g. albendazole) on doctor’s advice"],
         ["Filarial worm", "Bite of infected <b>Culex mosquito</b> → elephantiasis (filariasis)", "Mosquito control, nets, repellents; mass drug administration (DEC) by health department"],
         ["Plant nematodes", "Through infested soil, roots, seedlings and irrigation water → root knots, stunting", "Crop rotation, resistant varieties, soil solarisation, neem cake, nematicides"]], widths=[3.4, 6.6, 7.0])
N.shade_header()
N.h2("5. Phylum Annelida")
N.numbered(["Body long, cylindrical and <b>metamerically segmented</b>.", "Mostly free-living (marine, fresh-water or terrestrial); few <b>ectoparasites</b> (leech).",
            "<b>Triploblastic, bilaterally symmetrical and eucoelomate</b> (first eucoelomate phylum).", "Locomotion by <b>setae, parapodia or suckers</b>.", "Body covered with a special <b>cuticle</b>.",
            "<b>Hermaphrodite</b> (earthworm, leech) or <b>unisexual</b> (Nereis)."])
N.para("<b>Examples:</b> Earthworm, leech, Nereis.", after=2)
N.figure(fig["annelida"], 16.0, "Fig. 6.16 Animals of phylum Annelida")
N.box("ex", "Get information", ["<b>1. Why is earthworm called the friend of farmers?</b> It burrows and makes tunnels → <b>loosens and aerates the soil</b> and helps water percolate; it eats organic matter and soil and excretes nutrient-rich <b>castings (vermicompost)</b>; it mixes humus with soil – fertility increases.",
      "<b>2. Leech in Ayurveda:</b> leech therapy (<b>Jalaukavacharana</b>) – leeches are applied to suck impure blood. Their saliva contains <b>hirudin</b>, an anticoagulant, which prevents clotting and improves blood flow; used for skin diseases, boils, varicose veins and in plastic surgery."])
N.h2("6. Phylum Arthropoda")
N.numbered(["<b>Jointed appendages</b> – hence arthropods (arthron = joint, podos = foot).", "Largest phylum – the <b>highest number</b> of animals on Earth; highly successful animals.",
            "Found in all habitats – from the deepest oceans to the highest mountains.", "<b>Triploblastic, eucoelomate, bilaterally symmetrical and segmented</b>.",
            "<b>Chitinous exoskeleton</b> around the body.", "<b>Unisexual</b>."])
N.para("<b>Examples:</b> crab, spider, scorpion, millipede, centipede, cockroach, butterfly, honey bee, prawn.", after=2)
N.figure(fig["arthropoda"], 14.5, "Fig. 6.17 Animals of phylum Arthropoda")
N.box("ex", "Find out / Let’s think", ["<b>What is chitin?</b> A tough, flexible <b>nitrogen-containing polysaccharide</b> (carbohydrate) forming the exoskeleton of arthropods and the cell wall of fungi; it protects and prevents water loss.",
      "<b>1. Benefits and harm:</b> Benefits – honey and wax (honey bee), silk (silkworm), lac (lac insect), pollination, food (prawn, crab, lobster), biological control of pests (ladybird beetle), scavenging. "
      "Harm – crop and stored-grain pests (locust, weevil), disease vectors (mosquito – malaria, dengue, filaria; housefly – cholera, typhoid), termites damage wood, stings of scorpion and bees.",
      "<b>2. Shortest and longest lifespan:</b> adult <b>mayfly</b> lives only for a few hours to about a day; a <b>termite queen</b> can live for many years (decades), and some cicadas live about 17 years (mostly as larvae).",
      "<b>3. Only insects directly compete with humans for food:</b> insects eat the same crops in the field (grains, vegetables, fruits) and stored grain; their numbers are huge and they reproduce very fast, so swarms (e.g. locusts) can destroy whole crops."])
N.h2("7. Phylum Mollusca")
N.numbered(["Body <b>soft and slimy</b> – hence molluscs.", "<b>Second largest</b> phylum.", "Aquatic or terrestrial; most aquatic ones are marine, few fresh-water.",
            "<b>Triploblastic, eucoelomate, non-segmented</b>, soft body; bilaterally symmetrical except animals like snail (asymmetrical). Body has three parts – <b>head, foot and visceral mass</b>.",
            "Visceral mass covered by <b>mantle</b>, which secretes a hard <b>calcareous shell</b> – external, internal or absent.", "<b>Unisexual</b>."])
N.para("<b>Examples:</b> bivalve (Unio, pearl oyster), snail (Pila), Octopus, Sepia.", after=2)
N.figure(fig["mollusca"], 16.0, "Fig. 6.18 Animals of phylum Mollusca")
N.box("act", "Surprising information / Books are my friend", ["<b>Octopus</b> is the most clever non-chordate; it can change its colour and perform three types of locomotion – <b>swimming, creeping and walking</b>.",
      "<b>Pearl formation:</b> when a foreign particle (sand grain, parasite) gets between the mantle and shell of a <b>pearl oyster</b> (Pinctada), the mantle secretes layers of <b>nacre</b> (mother of pearl, calcium carbonate) around it → a pearl forms. In <b>cultured pearls</b> a small bead is inserted artificially and the oyster is reared in water."])
N.h2("8. Phylum Echinodermata")
N.numbered(["<b>Calcareous spines</b> on the body – hence echinoderms (echinos = spiny, derma = skin).", "Found <b>only in the sea</b>.",
            "<b>Triploblastic, eucoelomate</b>; <b>radially symmetrical in adults</b> but <b>bilaterally symmetrical in larvae</b>.",
            "Locomotion by <b>tube-feet</b> (part of the <b>water vascular system</b>); tube feet also capture prey. Some are sedentary.", "Skeleton of calcareous spines and/or <b>ossicles</b> (plates).",
            "Good power of <b>regeneration</b> – a star fish can break off its arms in certain situations and regenerate them.", "Mostly unisexual."])
N.para("<b>Examples:</b> star fish, sea urchin, brittle star, sea cucumber.", after=2)
N.figure(fig["echino"], 15.5, "Fig. 6.19 Animals of phylum Echinodermata")
N.h2("9. Phylum Hemichordata")
N.numbered(["Body divided into three parts – <b>proboscis, collar and trunk</b>.", "<b>Notochord present only in the proboscis</b> region – hence hemichordates (half chordates).",
            "Also called <b>‘acorn worms’</b>.", "Marine; live in <b>burrows in sand</b>.", "One to many <b>pharyngeal gill slits</b>.", "Unisexual or some hermaphrodite."])
N.para("<b>Examples:</b> Balanoglossus, Saccoglossus.", after=2)
N.figure(fig["hemi"], 15.5, "Fig. 6.20 Balanoglossus")
N.box("key", "Connecting link", ["<b>Balanoglossus</b> is the <b>connecting link between non-chordates and chordates</b>: like non-chordates it has a ventral nerve cord, dorsal heart and worm-like body; like chordates it has <b>pharyngeal gill slits</b>, a notochord-like rod (in proboscis) and a dorsal nerve cord in the collar."])

N.h1("6. Phylum Chordata")
N.numbered(["<b>Notochord</b> present at least in some developmental stage.", "<b>Pharyngeal gill slits</b> present at least in some developmental stage.",
            "Single, tubular (hollow) <b>dorsal</b> nerve cord (spinal cord).", "Heart on the <b>ventral</b> side."])
N.h2("A. Sub-phylum Urochordata")
N.bullets(["Marine; body covered by a skin-like <b>test or tunic</b>.", "Larvae free-swimming; <b>notochord only in the tail of the larva</b> – hence Urochordata (uro = tail).",
           "Larvae undergo metamorphosis into adults after settling at the sea bottom (adult is sedentary).", "Generally hermaphrodite.", "<b>Examples:</b> Herdmania, Doliolum, Oikopleura."])
N.h2("B. Sub-phylum Cephalochordata")
N.bullets(["Small, fish-like, marine.", "<b>Notochord throughout the body length</b> (from head to tail).", "Pharynx very large with gill slits.", "Unisexual.", "<b>Example:</b> Amphioxus (Branchiostoma)."])
N.figure(fig["protochord"], 16.0, "Fig. 6.21 Herdmania and Amphioxus")
N.h2("C. Sub-phylum Vertebrata / Craniata")
N.bullets(["Notochord is <b>replaced by vertebral column</b>.", "Head well developed; brain protected by <b>cranium</b> (skull).", "Endoskeleton cartilaginous or bony.",
           "Some are <b>jawless (Agnatha)</b>, others have jaws (<b>Gnathostomata</b>)."])

N.h1("7. Six Classes of Vertebrata")
N.h2("a. Class Cyclostomata")
N.bullets(["<b>Jawless</b> mouth provided with a <b>sucker</b>.", "Skin soft, <b>without scales</b>.", "<b>Paired appendages absent</b>.", "Endoskeleton <b>cartilaginous</b>.", "Mostly ectoparasites.", "<b>Examples:</b> Petromyzon (lamprey), Myxine (hag fish)."])
N.h2("b. Class Pisces (fishes)")
N.bullets(["<b>Cold-blooded (poikilotherms)</b> aquatic animals of marine and fresh water.", "Body <b>spindle-shaped</b> (streamlined) to minimise water resistance.",
           "Paired and unpaired <b>fins</b> for swimming; <b>tail fin</b> acts as a steering organ.", "Exoskeleton of <b>scales</b>; endoskeleton cartilaginous (shark) or bony (rohu).", "Respiration by <b>gills</b>.",
           "<b>Examples:</b> Rohu, pomfret, sea horse, shark (Scoliodon – dog fish), electric ray, sting ray."])
N.figure(fig["fishes"], 16.0, "Fig. 6.23 / 6.24 Petromyzon and Scoliodon")
N.h2("c. Class Amphibia")
N.bullets(["Strictly aquatic during <b>larval</b> life (aquatic respiration by gills); adults live in water and on land with aquatic and aerial respiration (lungs, moist skin) – <b>double life</b>.",
           "Two pairs of appendages; <b>digits without claws</b>.", "<b>Exoskeleton absent</b>; skin without derivatives, usually kept <b>moist</b> for respiration.", "<b>External ear absent</b>, but <b>tympanum</b> present.",
           "<b>Neck absent</b>; eyes prominent with eyelids.", "<b>Examples:</b> frog, toad, salamander."])
N.h2("d. Class Reptilia")
N.bullets(["<b>First true terrestrial animals</b> (in the course of evolution) with <b>creeping</b> movement – body cannot be lifted up.", "<b>Cold-blooded (poikilotherms)</b>.",
           "Skin <b>dry and scaly</b>.", "<b>Neck present</b> between head and trunk.", "<b>External ear absent</b>.", "<b>Digits with claws</b>.", "<b>Examples:</b> tortoise, lizard, snake, crocodile."])
N.figure(fig["frog_lizard"], 14.5, "Fig. 6.25 / 6.26 Frog and wall lizard")
N.h2("e. Class Aves (birds)")
N.bullets(["Completely adapted for <b>aerial life</b>.", "<b>Warm-blooded (homeotherms)</b> – constant body temperature.", "Body <b>spindle-shaped</b> to reduce air resistance during flight.",
           "<b>Forelimbs modified into wings</b>; digits covered with scales and bear claws.", "Exoskeleton of <b>feathers</b>.", "<b>Neck present</b>.", "<b>Jaws modified into beak</b>.",
           "<b>Examples:</b> peacock, parrot, pigeon, duck, penguin."])
N.h2("f. Class Mammalia")
N.bullets(["<b>Mammary glands</b> – the typical character.", "<b>Warm-blooded</b>.", "Body divided into <b>head, neck, trunk and tail</b>.", "Digits with <b>nails, claws or hooves</b>.",
           "Exoskeleton of <b>hair or fur</b>.", "<b>Examples:</b> elephant, human, kangaroo, dolphin, bat, whale."])
N.figure(fig["bird_bat"], 15.5, "Fig. 6.27 / 6.28 Pigeon and bat")
N.table([["Class", "Skin / exoskeleton", "Respiration", "Body temp.", "Special feature"],
         ["Cyclostomata", "Soft, no scales", "Gills", "Cold", "Jawless sucker mouth; no paired fins"], ["Pisces", "Scales", "Gills", "Cold", "Fins; spindle body"],
         ["Amphibia", "Moist, no scales", "Gills (larva), lungs + skin (adult)", "Cold", "Tympanum; no neck; double life"], ["Reptilia", "Dry, scaly", "Lungs", "Cold", "Creeping; claws; neck"],
         ["Aves", "Feathers", "Lungs", "Warm", "Wings; beak"], ["Mammalia", "Hair / fur", "Lungs", "Warm", "Mammary glands"]], widths=[2.8, 3.2, 4.2, 2.0, 4.8])
N.shade_header()
N.box("ex", "Use your brain power", ["<b>1. Gharial and crocodile</b> live in water and on land, but they are <b>reptiles</b>, not amphibians: they have <b>dry, scaly skin</b>, breathe only by <b>lungs</b>, have <b>claws</b> on digits, a neck, and lay <b>shelled eggs on land</b>; there is no aquatic larval stage.",
      "<b>2. Whale and walrus</b> live in the ocean, but they are <b>mammals</b>, not fishes: they have <b>mammary glands</b> and feed milk to young, breathe by <b>lungs</b>, are warm-blooded, have hair (few) and give birth to young ones."])
N.box("remember", "Always remember", ["Varieties of animals are found in our surroundings. We should be careful <b>not to harm animals</b> while studying and observing them."])

# ---------------- exercise ----------------
N.h1("Textbook Exercise – Answer Points")
N.h2("Q1. Identify me")
N.bullets(["(a) Diploblastic and acoelomate → <b>Phylum Cnidaria</b> (Coelenterata).", "(b) Radially symmetrical, water vascular system, called ‘fish’ though not a fish → <b>Star fish</b> (Echinodermata).",
           "(c) Lives in small intestine, pseudocoelom, thread-like body → <b>Ascaris</b>, <b>Phylum Aschelminthes</b>.", "(d) Multicellular but no tissues → <b>Phylum Porifera</b>."], sym="▪")
N.h2("Q2. Characters with the help of classification chart")
N.table([["Animal", "Phylum / Class", "Main characters"],
         ["Bath sponge", "Porifera", "Cellular grade, asymmetrical, pores (ostia, osculum), spongin fibres, sedentary, marine"],
         ["Grasshopper", "Arthropoda (insect)", "Jointed legs, chitinous exoskeleton, segmented, bilateral, triploblastic, eucoelomate, unisexual"],
         ["Rohu", "Chordata – Vertebrata – Pisces", "Cold-blooded, scales, fins, gills, spindle-shaped body, bony skeleton"],
         ["Penguin", "Chordata – Vertebrata – Aves", "Warm-blooded, feathers, wings (used as flippers), beak, lays eggs"],
         ["Frog", "Chordata – Vertebrata – Amphibia", "Moist skin, no scales, tympanum, no neck, double life, cold-blooded"],
         ["Lizard", "Chordata – Vertebrata – Reptilia", "Dry scaly skin, claws, neck, creeping, cold-blooded, lungs"],
         ["Elephant", "Chordata – Vertebrata – Mammalia", "Mammary glands, hair, warm-blooded, external ears (pinna)"],
         ["Jellyfish", "Cnidaria", "Medusa form, radial symmetry, diploblastic, cnidoblasts on tentacles, marine"]], widths=[2.8, 5.0, 9.2])
N.shade_header()
N.h2("Q3–Q4")
N.bullets(["<b>Q3. Progressive changes:</b> Aristotle’s artificial method (size, habits, habitat) → natural system (body organization, cells, chromosomes, biochemistry) → evolutionary system (Dobzhansky and Meyer) → Carl Woese → five-kingdom system of Whittaker with criteria of grade, symmetry, germ layers, coelom and segmentation.",
           "<b>Q4. Grades of organization vs symmetry:</b> grade of organization tells <b>how the body is built</b> – cells only (Sycon), tissues (Hydra), organs (Planaria) or organ systems (frog, human). "
           "Symmetry tells <b>how the body can be divided into equal halves</b> by imaginary planes – asymmetrical (sponge), radial (star fish), bilateral (human). Grade is about internal level of complexity; symmetry is about the shape/arrangement of body parts."], sym="▪")
N.h2("Q5. Answer in brief")
N.bullets(["<b>(a) Scientific classification of shark:</b> Kingdom – Animalia; Phylum – Chordata; Sub-phylum – Vertebrata (Gnathostomata – with jaws); Class – Pisces.",
           "<b>(b) Echinodermata (4 characters):</b> calcareous spines on skin; only marine; radially symmetrical adults with bilateral larvae; locomotion by tube feet (water vascular system); good regeneration.",
           "<b>(d) Cockroach – Phylum Arthropoda</b>, because it has jointed appendages (3 pairs of jointed legs), chitinous exoskeleton, segmented body (head, thorax, abdomen), and is triploblastic, eucoelomate, bilaterally symmetrical and unisexual."], sym="▪")
N.table([["Q5 (c) Butterfly", "Bat"], ["Phylum Arthropoda (insect) – non-chordate", "Phylum Chordata – class Mammalia"], ["Chitinous exoskeleton; no backbone", "Endoskeleton with vertebral column; body covered with fur"],
         ["Wings are outgrowths of body wall with scales", "Wings are skin (patagium) stretched over elongated fingers of forelimb"], ["Cold-blooded; 3 pairs of jointed legs", "Warm-blooded; 2 pairs of limbs"],
         ["Lays eggs; larva (caterpillar) undergoes metamorphosis", "Gives birth to young ones and feeds milk (mammary glands)"]], widths=[8.5, 8.5])
N.shade_header()
N.h2("Q6. Give scientific reasons")
N.bullets(["<b>(a) Tortoise is not an amphibian:</b> though it lives on land and in water, it has a hard shell of scales, dry skin, breathes only by lungs, has claws and lays shelled eggs on land; it has no aquatic larval stage. Hence it is a <b>reptile</b>.",
           "<b>(b) Jellyfish irritates our body:</b> its tentacles have <b>cnidoblasts</b> which inject <b>toxin</b> on contact for protection and prey capture; this toxin causes itching, burning and irritation.",
           "<b>(c) All vertebrates are chordates but not vice versa:</b> vertebrates have a notochord in the embryo (later replaced by vertebral column), so they are chordates. But chordates also include Urochordata and Cephalochordata which have notochord but <b>no vertebral column</b>; so they are not vertebrates.",
           "<b>(d) Balanoglossus is a connecting link:</b> it shows characters of both groups – non-chordate (worm-like body, ventral nerve cord, dorsal heart) and chordate (pharyngeal gill slits, notochord in proboscis, dorsal nerve cord in collar).",
           "<b>(e) Body temperature of reptiles is not constant:</b> reptiles are <b>poikilotherms (cold-blooded)</b>; they cannot regulate body temperature, which changes with the temperature of the surroundings."], sym="▪")
N.h2("Q7. Correct option")
N.para("(a) Collar cells   (b) Earthworm   (c) Star fish   (d) Mammalia", bold=True, after=3)
N.h2("Q8 and Q9. Complete the charts")
N.table([["Body cavity", "Germ layer", "Phylum"], ["Absent", "Diploblastic (simple; no true tissues)", "Porifera"], ["Absent", "Triploblastic", "<b>Platyhelminthes</b>"],
         ["Pseudocoelom", "<b>Triploblastic</b>", "Aschelminthes"], ["Present", "<b>Triploblastic</b>", "Arthropoda"]], widths=[4.5, 7.0, 5.5])
N.shade_header()
N.table([["Type", "Character", "Example"], ["Cyclostomata", "<b>Jawless mouth with sucker; no scales</b>", "<b>Petromyzon</b>"], ["<b>Pisces</b>", "Gill respiration", "<b>Rohu / shark</b>"],
         ["Amphibia", "<b>Larva aquatic, adult on land and water; moist skin</b>", "<b>Frog</b>"], ["<b>Mammalia</b>", "<b>Mammary glands, lungs, warm-blooded</b>", "Whale"],
         ["<b>Reptilia</b>", "Poikilotherms (cold-blooded), dry scaly skin", "<b>Lizard</b>"]], widths=[4.0, 8.5, 4.5])
N.shade_header()
N.h2("Q10. Sketch, label and classify")
N.table([["Animal", "Classification", "Figure"], ["Hydra", "Cnidaria (polyp)", "Fig. 6.13"], ["Jellyfish", "Cnidaria (medusa)", "Fig. 6.13"], ["Planaria", "Platyhelminthes", "Fig. 6.14"],
         ["Round worm", "Aschelminthes", "Fig. 6.15"], ["Butterfly", "Arthropoda – insect", "Fig. 6.9"], ["Earthworm", "Annelida", "Fig. 6.16"], ["Octopus", "Mollusca", "Fig. 6.18"],
         ["Star fish", "Echinodermata", "Fig. 6.19"], ["Shark", "Chordata – Vertebrata – Pisces", "Fig. 6.24"], ["Frog", "Chordata – Vertebrata – Amphibia", "Fig. 6.25"],
         ["Wall lizard", "Chordata – Vertebrata – Reptilia", "Fig. 6.26"], ["Pigeon", "Chordata – Vertebrata – Aves", "Fig. 6.27"]], widths=[4.0, 8.5, 4.5])
N.shade_header()
N.para("<b>Q11. Label the figures</b> – practise labels on all the diagrams given above.  <b>Project:</b> observe animals around school and home weekly for six months, record date-wise, analyse season-wise and classify them.", after=3)

N.h1("Quick Revision – One-line Answers")
N.table([["Question", "Answer"], ["First to classify animals", "Aristotle (artificial method)"], ["Five-kingdom system", "Robert Whittaker"], ["Estimated animal species", "About 7 million"],
         ["Largest phylum", "Arthropoda"], ["Second largest phylum", "Mollusca"], ["Collar cells are found in", "Porifera"], ["Stinging cells (cnidoblasts)", "Cnidaria"],
         ["First eucoelomate phylum", "Annelida"], ["Pseudocoelomate phylum", "Aschelminthes"], ["Water vascular system / tube feet", "Echinodermata"], ["Connecting link non-chordates–chordates", "Balanoglossus"],
         ["Notochord only in larval tail", "Urochordata (Herdmania)"], ["Notochord throughout life and length", "Cephalochordata (Amphioxus)"], ["Jawless vertebrates", "Cyclostomata (Petromyzon)"],
         ["First true terrestrial vertebrates", "Reptilia"], ["Typical character of mammals", "Mammary glands"], ["Flying mammal", "Bat"]], widths=[8.5, 8.5])
N.shade_header()
N.box("board", "Board exam tips", ["Learn each phylum as: body form → habitat → symmetry / germ layers / coelom → special feature → examples (3).", "‘Identify me’ and ‘give scientific reasons’ come every year – practise Q1 and Q6.",
      "Remember order: Porifera, Cnidaria, Platyhelminthes, Aschelminthes, Annelida, Arthropoda, Mollusca, Echinodermata, Hemichordata, Chordata.", "Diagrams: Hydra, Planaria, earthworm, cockroach, star fish, frog, fish – with 4–5 labels."])
N.box("exam", "NEET / CET corner", ["NCERT adds Phylum <b>Ctenophora</b> (comb jellies – Pleurobrachia) and treats Hemichordata as a separate phylum; Protozoa belong to Kingdom Protista.",
      "Arthropods have <b>open circulatory system</b> and Malpighian tubules (insects); molluscs have radula; echinoderms – water vascular system, no excretory system.",
      "Cartilaginous fishes (Chondrichthyes – shark, Scoliodon): ventral mouth, placoid scales, no air bladder; bony fishes (Osteichthyes – rohu): operculum, air bladder.",
      "Homeotherms: only Aves and Mammalia; 4-chambered heart in birds, mammals (and crocodile among reptiles)."])

N.h1("Practice MCQs (Board + CET / NEET)")
N.n = 0
N.mcqs([("The first scientist to classify animals was", ["Linnaeus", "Aristotle", "Whittaker", "Carl Woese"], "b"),
        ("In non-chordates the nerve cord, if present, is", ["dorsal and hollow", "ventral, solid and paired", "dorsal and solid", "absent always"], "b"),
        ("Cellular grade of organization is seen in", ["Hydra", "Planaria", "Sycon", "Amoeba"], "c"),
        ("Diploblastic animals belong to phylum", ["Porifera", "Cnidaria", "Annelida", "Mollusca"], "b"),
        ("Pseudocoelom is found in", ["earthworm", "Ascaris", "Planaria", "star fish"], "b"),
        ("Hermaphrodite flatworm among these is", ["tapeworm", "Ascaris", "Nereis", "filarial worm"], "a"),
        ("Parapodia are locomotory organs of", ["leech", "earthworm", "Nereis", "Ascaris"], "c"),
        ("Exoskeleton of arthropods is made of", ["calcium carbonate", "spongin", "chitin", "keratin"], "c"),
        ("The mantle secretes the shell in", ["Arthropoda", "Mollusca", "Echinodermata", "Annelida"], "b"),
        ("Tube feet are present in", ["sea urchin", "octopus", "jellyfish", "sponge"], "a"),
        ("Notochord is present only in the proboscis of", ["Amphioxus", "Herdmania", "Balanoglossus", "Petromyzon"], "c"),
        ("Jawless vertebrates belong to class", ["Pisces", "Cyclostomata", "Amphibia", "Reptilia"], "b"),
        ("Tympanum present but neck absent is a feature of", ["Reptilia", "Aves", "Amphibia", "Mammalia"], "c"),
        ("Whale is placed in class Mammalia because it has", ["fins", "mammary glands", "gills", "scales"], "b")])
N.answer_key()
N.coverage(["7 million", "Aristotle", "Artificial method", "Theophrastus", "Pliny", "John Ray", "Linnaeus", "Natural system", "Dobzhansky", "Meyer", "Carl Woese", "Robert Whittaker",
    "notochord", "Non-chordates", "Chordates", "gill slits", "ventral", "dorsal", "hollow", "Protista", "Protoplasmic grade", "Cellular grade", "Cell–tissue grade", "Tissue–organ grade",
    "Organ–system grade", "Asymmetrical", "Radial symmetry", "Bilateral symmetry", "Spongilla", "Diploblastic", "Triploblastic", "ectoderm", "mesoderm", "endoderm", "coelom",
    "Eucoelomate", "Acoelomate", "Pseudocoelomate", "segment", "Ostia", "oscula", "collar cells", "sedentary", "spicules", "spongin", "Sycon", "Euspongia", "Hyalonema", "Euplectella",
    "Polyp", "Medusa", "cnidoblast", "Adamsia", "Physalia", "Aurelia", "Corals", "flatworms", "endoparasites", "hermaphrodite", "Planaria", "Liver fluke", "tapeworm",
    "round worms", "cuticle", "Ascaris", "Filarial", "Loa loa", "metamerically", "setae", "parapodia", "Leech", "Nereis", "friend of farmers", "jointed appendages", "largest phylum",
    "Chitinous exoskeleton", "chitin", "mantle", "calcareous shell", "second largest", "Octopus", "pearl", "tube-feet", "ossicles", "regeneration", "proboscis", "collar", "trunk",
    "acorn worms", "Balanoglossus", "Saccoglossus", "connecting link", "Urochordata", "tunic", "Herdmania", "Doliolum", "Oikopleura", "Cephalochordata", "Amphioxus", "Vertebrata",
    "cranium", "Agnatha", "Gnathostomata", "Cyclostomata", "Petromyzon", "Myxine", "Pisces", "poikilotherms", "Rohu", "Pomfret", "Sea horse", "Electric ray", "Sting ray",
    "Amphibia", "tympanum", "salamander", "Reptilia", "first true terrestrial", "Aves", "homeotherms", "beak", "Mammalia", "mammary glands", "Kangaroo", "Dolphin", "Bat",
    "Gharial", "Whale", "walrus", "Bath sponge"])
out = os.path.join(ROOT, "NOTES", "S2_Ch06_Animal_Classification", "S2_Ch06_Animal_Classification_Notes.docx")
print(N.save(out, "Animal Classification – Notes"))
