"""Gurukul NOTES – Std 10 Science & Technology Part 2, Ch 4 Environmental Management."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import n04_s2_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- checks ----------------
assert abs(15.7 * (1 - 0.86) - 2.3) < 0.15          # 15.7% of Earth, 86% destroyed -> about 2.2-2.3% left (book: 2.3%)
E = [10000]; [E.append(E[-1] // 10) for _ in range(3)]; assert E == [10000, 1000, 100, 10]   # 10% law
assert 1963 + 16 == 1979                             # Molai: born 1963, forest worker from age 16 -> 1979 project
assert round(1360 * 0.4047) == 550                   # 1360 acres ~ 550 hectares
assert 2005 - 1975 == 30                             # book says "35 years (1975-2005)" – the span is actually 30 years

N = Notes("SCIENCE & TECHNOLOGY – II", "Ch4", class_label="10")
N.title("Chapter 4 : Environmental Management", "Complete notes for SSC Board  •  with CET / NEET foundation points")
N.box("key", "Chapter at a glance", ["Ecosystem – a review; food chain, food web, energy pyramid",
      "Environment and ecosystem; natural cycles and environmental balance", "Environmental conservation – pollution, laws, social responsibility",
      "Biodiversity – levels, conservation, sacred groves, organisations, hotspots; threatened species"])
N.box("remember", "Can you recall? – quick answers", [
    "<b>Ecosystem:</b> biotic and abiotic factors of an area and their interactions. Components: abiotic (physical factors, inorganic and organic substances) and biotic (producers, consumers, decomposers).",
    "<b>Consumers</b> are classified by what they eat: primary (herbivores), secondary and tertiary (carnivores), omnivores.",
    "A bird feeding on fish of a pond is linked to the pond ecosystem by its food; one organism can belong to more than one ecosystem.",
    "<b>Food chain</b> – a single linear path of eating; <b>food web</b> – many interlinked food chains (more stable).",
    "<b>Trophic levels:</b> producers (T1), primary consumers (T2), secondary consumers (T3), tertiary consumers (T4). <b>Energy pyramid:</b> energy at each level drawn as a pyramid – always upright."])

# ---------------- 1 ----------------
N.h1("1. Ecosystem – A Review")
N.para("Ecosystem is formed by biotic and abiotic factors and their interactions. Every factor is important: producers (plants), herbivores (deer, goat, sheep, cattle, horse, camel), "
       "predators (lion, tiger) which prevent overpopulation of herbivores, and even caterpillars, organisms in filthy places, termites and dung insects – they <b>clean the environment</b>. Our existence depends on all of them.", after=3)
N.figure(fig["foodchain"], 16.5, "Paddy-field food chain and food web (Fig. 4.1 and Exercise Q1)")
N.box("ex", "Think and answer", ["Components of a food chain picture: grass/paddy – producer; grasshopper – primary consumer; frog – secondary; snake – tertiary; eagle – top consumer.",
      "To convert a food chain into a <b>food web</b>, add more organisms and show <b>interlinks</b> (one organism eaten by many, eating many) – because in nature feeding relations are interconnected.",
      "<b>Think:</b> if fallen leaves, dead trees and carcasses were never decomposed, dead matter would pile up, nutrients would not return to soil, plants would not grow and diseases would spread.",
      "<b>‘Jivo Jivasya Jivanam’</b> – ‘life lives on life’: every organism depends on other organisms for food; all are interdependent."])
N.figure(fig["pyramid"], 10.0, "Energy pyramid – 10% law")
N.figure(fig["ecosystem"], 16.0, "Completed chart – components of an ecosystem")
N.box("ex", "Let’s think – frogs in a paddy field suddenly decline", ["<b>Effect on paddy:</b> grasshoppers increase (no frogs to eat them) and destroy the paddy crop → lower yield.",
      "<b>Consumers:</b> grasshoppers (primary consumers) increase; snakes (which eat frogs) decline; eagles may also decline.",
      "<b>Overall:</b> the food chain is broken and the ecological balance of the ecosystem is disturbed."])

# ---------------- 2 ----------------
N.h1("2. Relationship between Environment and Ecosystem")
N.box("def", "Definitions", ["<b>Environment:</b> all physical, chemical and biological factors affecting living organisms in any way – the conditions in the surroundings. It includes biotic, abiotic, natural and artificial factors.",
      "<b>Ecology:</b> the science that studies interactions between biotic and abiotic factors of the environment.",
      "<b>Ecosystem:</b> the basic functional unit of ecology – biotic and abiotic factors occupying a definite area and their interactions. A small pond is an ecosystem; the <b>Earth is the largest ecosystem</b>."])
N.bullets(["Two types of environment: <b>natural</b> (air, atmosphere, water, land, living organisms) and <b>artificial</b> (man-made); the artificial environment affects the natural one directly or indirectly.",
           "Environmental balance is maintained by natural cycles – <b>water cycle, carbon cycle, nitrogen cycle, oxygen cycle</b> – and by the food chains of ecosystems.",
           "Human existence is impossible without nature; so it is our responsibility to preserve it."])
N.box("board", "Exercise Q2 – ‘We have got this Earth on lease from our future generations, not as ancestral property from our ancestors.’", [
    "Property received from ancestors can be used as we like, but a thing taken on <b>lease</b> must be returned in good condition.",
    "The Earth’s resources – air, water, soil, forests, wildlife – also belong to future generations. If we exhaust or pollute them, our children will not get them.",
    "So we must use resources wisely (sustainable use), avoid pollution and conserve nature for ourselves and for future generations."])

# ---------------- 3 ----------------
N.h1("3. Environmental Conservation")
N.box("ex", "Can you tell? – answers", ["Factors affecting environment: natural (earthquakes, floods) and man-made (deforestation, pollution). They disturb the balance between environmental factors.",
      "If consumers go on increasing, producers will be over-used, food will fall short, the food chain and energy flow will be disturbed and the ecosystem will collapse.",
      "An industry on a river bank releases effluents and hot water → water pollution, less dissolved oxygen, death of fish and aquatic plants, harm to people using the water."])
N.figure(fig["factors"], 14.0, "Completed flow chart – factors affecting the environment")
N.para("<i>“The Earth is sufficient to satisfy everyone’s need but not the greed.” – Mahatma Gandhi</i>", align=1, after=4)
N.box("def", "Environmental pollution", "Unnecessary and unacceptable change in the surroundings due to natural events or human activities – i.e. direct or indirect changes in physical, chemical and biological properties of air, water and soil that are harmful to humans and other living beings. Causes: population explosion, fast industrialisation, indiscriminate use of natural resources, deforestation, unplanned urbanisation.")
N.para("Types: air, water, sound (noise), soil, thermal, light and radioactive pollution. <b>Natural pollution</b> – from natural sources (volcanic ash, pollen, forest fires); <b>artificial pollution</b> – from human activities (vehicles, industries, plastics).", after=3)
N.h2("Completed chart – air, water and soil pollution")
N.table([["", "Air pollution", "Water pollution", "Soil pollution"],
         ["Components", "Gases: CO₂, CO, hydrocarbons, sulphur oxides, NOₓ, H₂S. Solids: dust, ash, carbon, lead, asbestos", "Sewage, detergents, chemicals, heavy metals (Hg, Pb), pesticides, fertilisers, oil, hot water", "Plastics, chemical fertilisers, pesticides, industrial and solid waste, salts"],
         ["Sources", "Vehicles, factories, thermal power plants, burning of fuel and garbage, forest fires, volcanoes", "Industrial wastes, domestic waste, sewage, chemicals from industries, pesticides used in agriculture", "Excess fertilisers and pesticides, garbage dumping, mining, industrial waste, deforestation"],
         ["Effects", "Respiratory diseases (asthma, bronchitis), acid rain, smog, global warming, damage to monuments (Taj Mahal)", "Water-borne diseases, death of fish, eutrophication, biomagnification", "Soil erosion, retarded growth of plants/crops, nutritional deficiency, loss of fertility"],
         ["Control measures", "CNG / electric vehicles, filters and scrubbers on chimneys, afforestation, public transport", "Treatment of sewage and effluents before release, organic farming, no washing/immersion in rivers", "Organic manures, biopesticides, recycling, proper waste disposal, afforestation"]],
        widths=[2.6, 4.8, 4.8, 4.8])
N.shade_header()
N.box("remember", "Do you know? – Radioactive pollution", ["Natural radiations: UV and IR; artificial: X-rays and radiations from atomic energy plants.",
      "Major mishaps: <b>Chernobyl, Windscale and Three Mile Island</b>.", "Effects: cancerous ulceration (excess X-rays), destruction of tissues, genetic changes, adverse effect on vision."])
N.box("ex", "Use your brain power – why is pollution control important? (Exercise Q4)", [
    "Pollution affects all living organisms – it causes diseases, kills plants and animals, and destroys habitats and biodiversity.",
    "It disturbs natural cycles and food chains, causes climate change, acid rain and ozone depletion.",
    "If pollution is controlled, air, water and soil stay clean, resources last longer and ecological balance is maintained – hence <b>overcoming pollution is a powerful way of environmental management</b>."])
N.h2("Need of environmental conservation")
N.bullets(["People are not aware of the rules; conservation must become a <b>public movement</b> with large participation.",
           "Positive attitude, affection and knowledge about the environment should be inculcated in children through education.",
           "All developed, developing and underdeveloped countries have accepted responsibility, planned for the future and made laws.",
           "<b>A peek into history:</b> <b>UNEP</b> was established in <b>1972</b> at the conference on human and environment. In India, the Ministry of Environment and Forests has run programmes for planning and awareness since <b>1985</b>.",
           "Need (completed chart): to maintain balance in nature; to solve natural and artificial problems; to conserve resources for future generations; to protect biodiversity and human health."])
N.h2("Environmental conservation – our social responsibility")
N.para("Using intelligence, memory and imagination, humans dominated nature and over-used resources, causing problems. Since humans disturbed the balance, only humans can conserve and improve nature. Often people harm the environment unknowingly – awareness is the key.", after=3)
N.box("ex", "Search – butterflies and environmental balance", ["Butterflies are <b>pollinators</b>; they help plants reproduce. They are food for birds, lizards and spiders (food chain), and they are <b>indicators</b> of a healthy environment."])
N.h2("Laws for environmental conservation")
N.table([["Law", "Key points"], ["Wildlife Protection Act, 1972", "Clause 49 A – trade of rare animals banned; 49 B – use of articles made from skin or organs of wild animals banned; 49 C – disclosure of stock of artefacts from rare wild animals compulsory"],
         ["Forest (Conservation) Act, 1980", "Forest land cannot be used for other purposes (e.g. mining needs central government permission); punishment – imprisonment for 15 days"],
         ["Environment (Protection) Act, 1986", "Controls pollution; no person/factory may release pollutants beyond permissible limit; punishment – 5 years imprisonment or fine up to ₹1 lakh"],
         ["National Green Tribunal, 2010", "Established for effective implementation of environment-related laws"],
         ["Other rules", "Biomedical Waste (Management and Handling) Rules, 1998; Noise Pollution (Regulation and Control) Rules, 2000; E-waste (Management and Handling) Rules, 2011"]], widths=[5.0, 12.0])
N.shade_header()
N.box("exam", "Chipko Movement of Bishnoi (Exercise Q3 b)", ["The <b>Bishnoi</b> community of Rajasthan follows principles of protecting trees (especially <b>khejri</b>) and wild animals (blackbuck, chinkara).",
      "When the ruler’s men came to cut khejri trees at Khejarli, <b>Amrita Devi Bishnoi</b> and many villagers <b>hugged the trees</b> and sacrificed their lives to save them.",
      "This inspired the <b>Chipko Movement</b> (‘chipko’ = to hug) in the Himalayan region (Uttarakhand), where villagers led by Sunderlal Bahuguna and Chandi Prasad Bhatt hugged trees to stop felling.",
      "Importance today: shows people’s participation, non-violent protest and that forests are essential for soil, water and livelihood."])
N.box("act", "The big story of a small man – Jadav Molai Payeng (Exercise Q6 e)", [
    "Born in <b>1963</b> in Assam; forest worker from the age of 16. After many snakes died in a Brahmaputra flood, he planted 20 bamboo plantlets.",
    "In <b>1979</b> the Social Forestry Department started afforestation on 200 hectares; Molai looked after it and continued planting even after the project ended.",
    "Result of 30 years of work: forest cover over <b>1360 acres</b> at Kokilamukh (Jorhat) – the <b>‘Molai Jungle’</b>. He received the <b>Padmashree</b>.",
    "<b>Lesson:</b> one determined person can create a whole forest; individual effort, patience and dedication can make a big change."])

# ---------------- 4 ----------------
N.h1("4. Environmental Conservation and Biodiversity")
N.box("def", "Biodiversity", "The richness of living organisms in nature due to variety of organisms, ecosystems and genetic variations within a species. It occurs at three levels.")
N.figure(fig["biodiversity"], 15.0, "Levels of biodiversity (Exercise Q6 c)")
N.bullets(["<b>Genetic diversity:</b> diversity among organisms of the same species, e.g. every human is different. If diversity within a sexually reproducing species decreases, the species may be wiped out.",
           "<b>Species diversity:</b> the innumerable species of plants, animals and microbes in nature.",
           "<b>Ecosystem diversity:</b> many ecosystems in each region, each with its own plants, animals, microbes and abiotic factors; natural and artificial ecosystems."])
N.h2("Sacred groves")
N.para("Forests conserved in the name of God and considered sacred – <b>sanctuaries conserved by society</b>, not by the forest department. More than <b>13,000</b> sacred groves are reported in India (Western Ghats and all over the country). In Maharashtra they are called <b>devrai</b> (e.g. in Pune, Ratnagiri, Sindhudurg, Kolhapur districts).", after=3)
N.h2("How can biodiversity be conserved? (Exercise Q6 d)")
N.numbered(["Protecting rare species.", "Establishing national parks and sanctuaries.", "Declaring some regions as <b>bioreserves</b> (biosphere reserves).",
            "Projects for special species (e.g. Project Tiger).", "Conserving all plants and animals.", "Observing the rules.", "Maintaining records of traditional knowledge."])
N.table([["Voluntary organisations (India)", "International organisations"],
         ["Bombay Natural History Society, Mumbai", "IUCN – International Union for Conservation of Nature, Gland, Switzerland"],
         ["CPR Environment Group, Chennai", "IPCC – Intergovernmental Panel on Climate Change, Geneva"],
         ["Gandhi Peace Foundation Environment Cell, Delhi", "UNEP – United Nations Environment Programme"],
         ["Chipko Centre, Tehri Garhwal", "WWF – World Wildlife Fund"], ["Centre for Environment Education, Ahmedabad", "Bird Life International, Cambridge"],
         ["Kerala Science Literature Council, Thiruvananthapuram", "Green Climate Fund, Songdo, South Korea"],
         ["Indian Agro Industries Foundation, Pune; Vikram Sarabhai Community Science Centre, Ahmedabad", "Greenpeace – world’s largest; 25 lakh+ members from 26 countries"]], widths=[8.5, 8.5])
N.shade_header()
N.figure(fig["role"], 13.0, "My role in environmental conservation")

N.h2("Hotspots of biodiversity")
N.figure(fig["hotspots"], 12.0, "Biodiversity hotspots – shrinking area (textbook data)")
N.bullets(["<b>34</b> highly sensitive biodiversity spots in the world once covered <b>15.7%</b> of Earth; <b>86%</b> of them is destroyed; only <b>2.3%</b> of Earth’s area remains – yet it holds <b>1,50,000 plant species (50% of the world)</b>; 50,000 plant species are endemic.",
           "In India: out of 135 animal species, 85 are found in the jungles of the eastern region; about <b>1,500 endemic plant species</b> are in the <b>Western Ghats</b>.",
           "Hotspots in/around India (Exercise Q6 f): <b>Western Ghats and Sri Lanka, Himalaya, Indo-Burma (North-East), Sundaland (Nicobar Islands)</b>."])
N.table([["Endangered heritage place", "Threat", "Animals under threat"], ["Western Ghats (Gujarat, Maharashtra, Goa, Karnataka, Tamil Nadu, Kerala)", "Mining, search for natural gas", "Lion, wild bison (gaur)"],
         ["Manas National Park, Assam", "Dams, indiscriminate use of water", "Tiger, rhino"], ["Sunderban National Park, West Bengal", "Dams, deforestation, excessive fishing, trenches", "Tiger"]], widths=[7.0, 5.5, 4.5])
N.shade_header()

N.h2("Classification of threatened species")
N.figure(fig["threatened"], 16.0, "Threatened species (Figs 4.4, 4.5)")
N.bullets(["<b>Endangered:</b> numbers or habitat reduced so much that they may become extinct in the near future without conservation – lion-tailed monkey, lesser florican.",
           "<b>Rare:</b> numbers considerably declined; being endemic they may become extinct fast – red panda, musk deer.",
           "<b>Vulnerable:</b> numbers extremely low and continue to decline – tiger, lion.",
           "<b>Indeterminate:</b> appear endangered but, due to behaviour like shyness, no definite information – giant squirrel (Shekru)."])
N.box("remember", "Do you know? – IUCN Red List", ["IUCN prepares the <b>Red List</b> (Red Data Book) of endangered species. <b>Pink pages</b> – endangered species; <b>green pages</b> – species earlier endangered but now safe.",
      "<b>22 May – World Biodiversity Day.</b>",
      "WWF survey (2008): about 30% of animal species became extinct between 1975 and 2005 (the book prints ‘35 years’; 1975 to 2005 is actually 30 years). If this continues, many more species and food chains will be lost and human survival will be threatened."])
N.box("ex", "Reasons for endangering species and how to save them (Exercise Q6 g)", [
    "<b>Reasons:</b> habitat destruction (deforestation, urbanisation, dams, mining), pollution, poaching and illegal trade, over-exploitation, introduction of alien species, climate change.",
    "<b>Saving them:</b> protected areas (national parks, sanctuaries, biosphere reserves), strict laws (Wildlife Protection Act), captive breeding, species projects, sacred groves, awareness, sustainable use."])

# ---------------- exercise ----------------
N.h1("Textbook Exercise – Answer Points")
N.h2("Q1. Reorganise the food chain")
N.para("<b>Paddy field (producer: paddy) → Grasshopper → Frog → Snake → Eagle.</b> It belongs to the <b>paddy-field (agricultural / grassland-type terrestrial) ecosystem</b>: paddy is the producer, grasshopper the primary consumer, frog the secondary, snake the tertiary and eagle the top consumer; decomposers recycle nutrients. Energy decreases at each level (10% law).", after=4)
N.h2("Q3. Short notes")
N.bullets(["<b>Environmental conservation:</b> protection and wise use of natural resources and the environment to maintain ecological balance – through laws, awareness, afforestation, pollution control, public participation.",
           "<b>Chipko movement of Bishnoi:</b> see box in Section 3.  <b>Biodiversity:</b> definition and 3 levels (Section 4).  <b>Sacred groves:</b> Section 4.",
           "<b>Disaster and its management:</b> a <b>disaster</b> is a sudden event (natural – earthquake, flood, cyclone, landslide, drought; man-made – fire, industrial accident, nuclear leak) causing great loss of life and property. <b>Management</b> has stages: <b>preparedness</b> (plans, drills, warning systems), <b>response</b> (rescue, first aid, relief), <b>recovery</b> (rehabilitation, rebuilding) and <b>mitigation</b> (reducing future risk – earthquake-resistant buildings, afforestation, flood control)."], sym="▪")
N.h2("Q5. Projects for environmental conservation")
N.bullets(["Tree plantation and care drive in school and locality; ‘one student – one tree’.", "Plastic-free campus; collection and recycling of paper, plastic and e-waste.",
           "Rain-water harvesting and water-saving campaign; composting of kitchen and garden waste.", "Awareness rallies, posters, street plays on pollution and biodiversity; bird and butterfly survey; cleaning local river/lake."], sym="▪")
N.h2("Q6. Answer the following")
N.bullets(["<b>(a) Factors affecting environment:</b> natural – earthquakes, floods, droughts, cyclones, volcanoes; man-made – deforestation, pollution, industrialisation, urbanisation, population explosion, over-use of resources.",
           "<b>(b) Why do human beings have an important place?</b> Humans are the most intelligent and have dominated nature; their activities affect the environment the most. Since humans have disturbed the balance, only they can restore it through conservation, laws, technology and awareness.",
           "<b>(c)</b> Types of biodiversity – genetic, species, ecosystem (Section 4).  <b>(d)</b> 7 ways of conservation.  <b>(e)</b> Molai’s story.  <b>(f)</b> Hotspots.  <b>(g)</b> Reasons for endangering and saving species."], sym="▪")
N.h2("Q7. Meaning of symbols (common ones)")
N.table([["Symbol", "Meaning", "My role"], ["Three chasing arrows (♻)", "Recycle / reduce–reuse–recycle", "Segregate waste, recycle paper and plastic"],
         ["Panda (WWF logo)", "Wildlife conservation", "Protect wild animals, avoid wildlife products"], ["Earthen pot / Ecomark", "Eco-friendly product", "Buy eco-friendly goods"],
         ["Crossed plastic bag", "Say no to plastic", "Use cloth / jute bags"], ["Tap with drop", "Save water", "Close taps, harvest rain-water"]], widths=[4.5, 5.5, 7.0])
N.shade_header()
N.box("act", "Project", ["Presentation on pollution of the Ganga and Yamuna (sewage, industrial waste, idol immersion; Namami Gange) and effect of air pollution on the Taj Mahal (SO<sub>2</sub> → acid rain → yellowing/corrosion of marble – ‘marble cancer’; Mathura refinery)."])

N.h1("Quick Revision – One-line Answers")
N.table([["Question", "Answer"], ["Largest ecosystem", "The Earth"], ["Basic functional unit of ecology", "Ecosystem"], ["Energy transferred to next trophic level", "About 10%"],
         ["UNEP established in", "1972"], ["Environment (Protection) Act", "1986"], ["National Green Tribunal established", "2010"], ["Number of biodiversity hotspots (world)", "34"],
         ["Endemic plant species in Western Ghats", "About 1,500"], ["Example of endangered species", "Lion-tailed monkey, lesser florican"], ["Example of indeterminate species", "Giant squirrel (Shekru)"],
         ["Pink pages of Red Data Book", "Endangered species"], ["World Biodiversity Day", "22 May"], ["‘Molai Jungle’ is in", "Kokilamukh, Jorhat (Assam)"]], widths=[10.5, 6.5])
N.shade_header()
N.box("board", "Board exam tips", ["Learn years of laws (1972, 1980, 1986, 2010) and the 4 classes of threatened species with examples.",
      "For ‘explain the statement’ questions give meaning + examples + conclusion.", "Practise the completed charts – ecosystem components, factors affecting environment, pollution table."])
N.box("exam", "NEET / CET corner", ["10% law – Lindeman. Pyramid of energy is always upright; pyramid of numbers may be inverted (tree ecosystem); pyramid of biomass is inverted in a pond.",
      "In-situ conservation: national parks, sanctuaries, biosphere reserves, sacred groves. Ex-situ: zoos, botanical gardens, seed/gene banks, cryopreservation.",
      "‘The Evil Quartet’ causes of biodiversity loss: habitat loss and fragmentation, over-exploitation, alien species invasion, co-extinctions.",
      "Biomagnification: concentration of non-biodegradable pollutants (DDT, mercury) increases at higher trophic levels."])

N.h1("Practice MCQs (Board + CET / NEET)")
N.n = 0
N.mcqs([("The largest ecosystem is", ["ocean", "forest", "the Earth", "desert"], "c"),
        ("In the food chain paddy → grasshopper → frog → snake → eagle, the frog is a", ["producer", "primary consumer", "secondary consumer", "tertiary consumer"], "c"),
        ("If frogs decline in a paddy field, the population of ____ increases", ["snakes", "grasshoppers", "eagles", "paddy"], "b"),
        ("UNEP was established in", ["1972", "1980", "1986", "2010"], "a"),
        ("The Environment (Protection) Act was enacted in", ["1972", "1980", "1986", "1998"], "c"),
        ("Clause 49 B of the Wildlife Protection Act bans", ["trade of rare animals", "use of articles made from skin or organs of wild animals", "mining", "noise"], "b"),
        ("Red panda is an example of", ["rare species", "vulnerable species", "indeterminate species", "extinct species"], "a"),
        ("Tiger and lion are listed as", ["endangered", "rare", "vulnerable", "indeterminate"], "c"),
        ("Giant squirrel (Shekru) is", ["indeterminate", "rare", "extinct", "vulnerable"], "a"),
        ("Variation among members of the same species is", ["species diversity", "genetic diversity", "ecosystem diversity", "none"], "b"),
        ("Sacred groves are conserved by", ["forest department", "society in the name of God", "UNEP", "IUCN"], "b"),
        ("Number of biodiversity hotspots in the world (textbook)", ["25", "34", "36", "13"], "b"),
        ("The ‘Red List’ is prepared by", ["WWF", "IUCN", "UNEP", "IPCC"], "b"),
        ("Jadav Molai Payeng is known for", ["Chipko movement", "creating a forest in Assam", "saving tigers", "Silent Valley"], "b")])
N.answer_key()
N.coverage(["Ecosystem", "food chain", "food web", "trophic", "energy pyramid", "producer", "decomposer", "Jivo Jivasya Jivanam", "Environment", "Ecology", "abiotic", "biotic",
    "natural", "artificial", "water cycle", "carbon cycle", "nitrogen cycle", "lease", "pollution", "Radioactive", "Chernobyl", "Three Mile Island", "Windscale", "UNEP", "1972", "1985",
    "Forest (Conservation) Act", "1980", "Environment (Protection) Act", "1986", "National Green Tribunal", "2010", "49 A", "49 B", "49 C", "Biomedical Waste", "E-waste",
    "Chipko", "Bishnoi", "Molai", "Padmashree", "1360 acres", "Biodiversity", "Genetic diversity", "Species diversity", "Ecosystem diversity", "Sacred grove", "13,000",
    "bioreserve", "Bombay Natural History Society", "IUCN", "IPCC", "WWF", "Greenpeace", "hotspot", "15.7%", "2.3%", "Western Ghats", "Manas", "Sunderban", "Endangered",
    "Rare", "Vulnerable", "Indeterminate", "Lion-tailed monkey", "lesser florican", "Red panda", "Musk deer", "Shekru", "Red List", "Pink pages", "22 May", "Disaster",
    "Mahatma Gandhi", "butterflies", "Taj Mahal"])
out = os.path.join(ROOT, "NOTES", "S2_Ch04_Environmental_Management", "S2_Ch04_Environmental_Management_Notes.docx")
print(N.save(out, "Environmental Management – Notes"))
