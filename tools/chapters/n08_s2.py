"""Gurukul NOTES – Std 10 Science & Technology Part 2, Ch 8 Cell Biology and Biotechnology."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import n08_s2_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- checks (book data) ----------------
assert 1986 - 1982 == 4                 # National Biotechnology Board (1982) → Department of Biotechnology (1986)
assert -190 < -135 < 0                  # stem-cell vials in liquid nitrogen, −135 °C to −190 °C
assert 5 <= 7 < 14                      # embryonic stem cells collected on 5th–7th day, before differentiation on 14th day
PROT = {"Insulin": "Diabetes", "Somatostatin": "Dwarfism", "Erythropoietin": "Anaemia", "Factor VIII": "Haemophilia", "Interleukin": "Cancer", "Interferon": "Viral infection"}
assert len(PROT) == 6

N = Notes("SCIENCE & TECHNOLOGY – II", "Ch8", class_label="10")
N.title("Chapter 8 : Cell Biology and Biotechnology", "Complete notes for SSC Board  •  with CET / NEET foundation points")
N.box("key", "Chapter at a glance", ["Cell biology (cytology); research institutes – NCCS Pune, inStem Bengaluru", "Stem cells – sources, preservation, embryonic and adult stem cells, uses; organ and body donation",
      "Biotechnology – areas, benefits, development in India; commercial applications – crops, animal husbandry, human health, industry, environment, food, DNA fingerprinting",
      "Important stages in agricultural development – green, white and blue revolutions; fertilisers, insecticides, organic farming, apiculture, medicinal plants, fruit processing"])
N.box("remember", "Can you recall? – quick answers", [
    "<b>1. Cell:</b> the structural and functional unit of life.  <b>2. Tissue:</b> a group of similar cells performing a particular function; tissues give support, protection, movement, conduction, transport, storage, etc.",
    "<b>3. Technique studied:</b> <b>tissue culture</b> – growing new plants from a small piece of tissue on a nutrient medium in sterile conditions.",
    "<b>4. Processes in tissue culture:</b> selection of explant → sterilisation → culture on nutrient medium (agar + nutrients + hormones) → callus → differentiation into shoots and roots (plantlets) → hardening → transfer to field."])
N.figure(fig["tissueculture"], 16.5, "Stages of plant tissue culture (Observe – blanks completed) (textbook fig. 8.1)")

N.h1("1. Cell Biology (Cytology)")
N.para("The study of the structure, types and organelles of the cell, cell division and many other aspects of the cell is called <b>cell biology or cytology</b>. It has brought <b>revolutionary changes in human health</b>. "
       "Research institutes dedicated to cell research: <b>National Centre for Cell Science (NCCS), Pune</b> and <b>‘inStem’ (Institute for Stem Cell Science and Regenerative Medicine), Bengaluru</b>.", after=3)

N.h1("2. Stem Cells")
N.box("def", "Stem cells", ["Special cells in the body of multicellular organisms which <b>give rise to all other types of cells</b> in the body; they also play an important role in <b>wound healing</b>."])
N.bullets(["The zygote (from union of male and female gametes) first forms a <b>mass of almost alike cells</b> – these are <b>stem cells</b>.",
           "During development they form any type of cell, tissues and perform different functions – this is <b>differentiation</b> of stem cells.",
           "Once tissues are formed, their cells can at the most form the <b>same type of cells only</b>. But stem cells remain for a longer time in some parts of the body.",
           "<b>Present in:</b> <b>umbilical cord</b> (joins foetus to mother’s uterus), <b>blastocyst</b> stage of embryo, and in adults – <b>red bone marrow</b> and <b>adipose connective tissue</b>.",
           "With them it is possible to produce different tissues and replace <b>degenerated parts of organs</b>."])
N.box("remember", "Stem cell preservation", ["Samples from <b>cord blood, red bone marrow or embryo (blastocyst)</b> are collected in small sterile vials and stored in <b>liquid nitrogen at −135 °C to −190 °C</b> (stem cell banking)."])
N.box("ex", "Use your brain power – is organ transplantation possible in humans like grafting in plants?", ["Yes. Organs such as <b>kidney, liver, heart, lungs, cornea, skin, bone marrow</b> can be transplanted from a donor, provided blood group and tissue match, and the recipient takes medicines (immunosuppressants) to prevent rejection."])
N.h2("Types of stem cells (by source)")
N.figure(fig["stemsources"], 16.0, "Embryonic and adult stem cells")
N.table([["Embryonic stem cells", "Adult stem cells"], ["From the embryo (blastocyst) before differentiation", "From the body of an adult person"],
         ["Zygote divides repeatedly (mitosis); <b>differentiation starts on the 14th day</b> of conception; collected on <b>5th–7th day</b>", "Sources: <b>red bone marrow, adipose connective tissue, blood</b>; also <b>cord blood</b> just after birth"],
         ["Give rise to all <b>220 types</b> of human cells (osteocytes, hepatocytes, neurons…) – <b>pluripotency</b>", "Form limited types of cells (mostly of their own tissue)"],
         ["Undifferentiated, self-multiplying parent cells; with biochemical stimulus in lab → desired cells → tissues → organs", "Easier to get; fewer ethical issues"]], widths=[8.5, 8.5])
N.shade_header()
N.box("def", "Pluripotency", ["The property of stem cells of being <b>primary undifferentiated cells with self-multiplying ability</b> and being the <b>parent cells of all types of human cells</b>."])
N.h2("Uses of stem cells (Exercise Q7)")
N.numbered(["<b>Regenerative therapy – (A) Cell therapy:</b> to replace dead cells in <b>diabetes, myocardial infarction (heart attack), Alzheimer’s disease, Parkinson’s disease</b>.  <b>(B)</b> To produce <b>blood cells</b> in anaemia, thalassemia, leukemia.",
            "<b>Organ transplantation:</b> kidney and liver can be produced with stem cells and transplanted in case of organ failure.", "Wound healing; research on diseases and testing of new medicines."])
N.figure(fig["stempotential"], 14.0, "Stem cells – self-renewal and differentiation (textbook fig. 8.2 / 8.3)")

N.h1("3. Organ Transplantation, Organ and Body Donation")
N.bullets(["Organs become less efficient or functionless due to <b>aging, accidents, infections, disorders</b>; a person’s life can be saved if the needed organ is received.",
           "<b>Availability of a donor</b> is essential. Each person has a pair of kidneys – one can be donated as excretion is possible with one kidney; skin from certain parts can also be donated.",
           "Factors to check: <b>blood group, diseases, disorders, age</b> of donor and recipient.", "Other organs (<b>liver, heart, eyes</b>) can be donated only <b>after death</b> – concept of <b>posthumous donation</b> of body and organs.",
           "<b>Organ and body donation:</b> many organs remain functional for some time after death; donation can give vision to the blind and comfortable life to others (liver, kidneys, heart, heart valves, skin); donated bodies are used for <b>medical studies and research</b>.",
           "<b>Brain dead:</b> a person whose brain has stopped functioning permanently while the heart may beat with ventilator support – organs of such a person can be donated with family consent."])
N.figure(fig["donation"], 9.5, "Organs that can be donated (textbook fig. 8.4)")
N.box("remember", "Always remember", ["Organ donation and transplantation are controlled by the <b>‘Transplantation of Human Organs Act, 1994’</b> and its amendments of <b>2009, 2011 and 2014</b> so that the process is transparent and nobody is cheated."])

N.h1("4. Biotechnology")
N.box("remember", "Recall a little", ["<b>Biotechnology:</b> bringing about artificial genetic changes and hybridisation in organisms for human welfare, using cytology, biochemistry, molecular biology and genetic engineering.",
      "<b>Fields:</b> agriculture, medicine/pharmacy, industry, environment, food, forensic science.", "<b>Impact on agriculture:</b> high-yielding, disease- and pest-resistant, stress-tolerant crops; tissue-culture plants; biofertilisers; biopesticides; hybrid animals."])
N.para("Mainly in <b>agriculture and pharmacy</b>: production of antibodies, vitamins and hormones like <b>insulin</b>; high-class crop varieties through <b>tissue culture</b>.", after=2)
N.h2("Main areas of biotechnology")
N.numbered(["Using abilities of <b>microbes</b> – yoghurt from milk, alcohol from molasses.", "Using <b>productivity of cells</b> – antibiotics, vaccines from specific cells.", "Using <b>bio-molecules</b> like DNA and proteins for human welfare.",
            "<b>Gene manipulation</b> – plants, animals and products of desired quality; e.g. human growth hormone by genetically modified bacteria.",
            "<b>Genetic and non-genetic techniques</b> – non-genetic biotechnology uses cells or tissues (tissue culture, hybrid seeds); genetic technique changes the genes."])
N.h2("Benefits of biotechnology (Exercise Q6)")
N.numbered(["Per-hectare <b>yield increased</b> irrespective of limited crop land.", "Expenses on <b>disease control reduced</b> due to resistant varieties.", "<b>Fast fruit-setting</b> varieties increase yield per year.",
            "<b>Stress-resistant</b> varieties withstand variable temperature, water stress and changing soil fertility."])
N.h2("Development of biotechnology in India")
N.para("Government of India established the <b>National Biotechnology Board in 1982</b>; it became the <b>Department of Biotechnology (DBT)</b> under the Ministry of Science and Technology in <b>1986</b>. Institutes under DBT: <b>National Institute of Immunology, National Facility for Animal Tissue and Cell Culture, National Centre for Cell Science, National Brain Research Centre, Central Institute of Medicinal and Aromatic Plants</b>.", after=3)

N.h1("5. Commercial Applications of Biotechnology")
N.h2("1. Crop biotechnology")
N.bullets(["<b>(a) Hybrid seeds:</b> genes of two different crops are recombined to form hybrids – especially useful for fruits.",
           "<b>(b) Genetically modified (GM) crops:</b> crops with desired characters made by integrating a <b>foreign gene</b> into their genome – high yield, resistance to diseases, alkalinity, weeds, cold and drought.",
           "<b>Bt cotton:</b> a gene from the bacterium <b>Bacillus thuringiensis</b> integrated into cotton – toxin fatal to <b>bollworm</b> is made in leaves and bolls; when bollworm eats, the toxin destroys its alimentary canal and it dies.",
           "<b>Bt brinjal:</b> developed using a Bt gene; kills the pest in the same way.", "<b>Golden rice:</b> gene for <b>vitamin A (beta-carotene)</b> introduced; developed in <b>2005</b>; has <b>23 times</b> more beta-carotene than normal rice.",
           "<b>Herbicide-tolerant plants:</b> herbicides kill weeds without harming the crop – weeds can be destroyed selectively.",
           "<b>(c) Biofertilisers:</b> improve nitrogen fixation and phosphate solubilisation – bacteria <b>Rhizobium, Azotobacter, Nostoc, Anabaena</b> and the plant (fern) <b>Azolla</b>.",
           "Tissue culture allows genetic improvement of plants, and these characters are inherited by the next generation."])
N.figure(fig["btcotton"], 16.5, "How Bt cotton protects itself from bollworm")
N.table([["Make a list – tissue-culture plants", "Examples", "Benefits"], ["Fruiting plants", "Banana, pineapple, papaya, strawberry, pomegranate (also sugarcane, potato)", "Disease-free, uniform, high-yielding plants in large numbers quickly"],
         ["Flowering plants", "Orchids, gerbera, carnation, chrysanthemum, rose, lily", "Year-round production of many identical plants; rare plants conserved"]], widths=[4.5, 7.0, 5.5])
N.shade_header()
N.h2("2. Animal husbandry")
N.para("Two main methods – <b>artificial insemination</b> and <b>embryo transfer</b> – improve quantity and quality of animal products (milk, meat, wool); stronger animals developed for hard work. Hybrid breeds: HF and Jersey crosses (more milk), improved poultry (broilers, layers), merino sheep (wool).", after=2)
N.h2("3. Human health")
N.bullets(["<b>Diagnosis:</b> role of genes in disease identified; diabetes and heart disease can be predicted before symptoms; AIDS and dengue diagnosed within minutes.",
           "<b>Insulin:</b> earlier obtained from the pancreas of animals (book: horses); now the <b>human insulin gene is inserted into bacteria</b>, which produce human insulin. Vaccines and antibiotics are produced in the same way."])
N.figure(fig["insulin"], 16.5, "Production of human insulin by recombinant DNA technology")
N.box("def", "(a) Vaccines and vaccination (Exercise Q5 e)", ["<b>Vaccine</b> is an <b>antigen</b>-containing material given to get <b>permanent or temporary immunity</b> against a specific pathogen or disease.",
      "Traditional vaccines used completely or partially killed pathogens – some persons could contract the disease. Now the <b>antigen protein</b> is produced in the laboratory using a gene isolated from the pathogen and injected in <b>pure form</b> – safest way; keeps the immune system active.",
      "Biotech vaccines are more <b>thermo-stable</b> and remain active longer. Ex. vaccines of <b>polio, hepatitis</b>.",
      "<b>Vaccination</b> means giving a vaccine so that the body forms antibodies and memory cells; when the real pathogen attacks, the body fights it quickly and the disease does not occur."])
N.h2("Edible vaccines – transgenic potato")
N.para("Potatoes made by biotechnology (<b>transgenic potatoes</b>) act against <b>Vibrio cholerae</b> and <b>Escherichia coli</b>; eating <b>raw</b> potatoes gives immunity against cholera and E. coli diseases. "
       "<b>If cooked</b>, heat denatures (destroys) the antigen protein, so the potato will not work as a vaccine.", after=2)
N.figure(fig["potato"], 16.5, "Transgenic potatoes (edible vaccine) (textbook fig. 8.7)")
N.bullets(["<b>(b) Treatment:</b> hormones like <b>insulin, somatotropin</b> (growth hormone) and <b>blood clotting factors</b> are produced.",
           "<b>(c) Interferon:</b> small protein molecules used to treat <b>viral diseases</b>; normally produced in blood; now made by <b>transgenic E. coli</b>.",
           "<b>(d) Gene therapy:</b> treatment of genetic disorders in <b>somatic cells</b>; e.g. <b>phenylketonuria (PKU)</b> due to genetic change in hepatocytes – <b>somatic cell gene therapy</b>. (All cells except sperms and ova are somatic cells.)",
           "<b>(e) Cloning:</b> production of a replica of a cell, organ or entire organism. <b>(i) Reproductive cloning</b> – nucleus of a somatic cell fused with an enucleated ovum; no sperm needed. <b>(ii) Therapeutic cloning</b> – stem cells from such a lab-made cell used to treat diseases. Genes can also be cloned (millions of copies) for gene therapy. There is worldwide opposition to <b>human cloning</b>."])
N.box("remember", "Do you know?", ["<b>Indian Institute of Science</b> developed a <b>transgenic tobacco</b>; cattle feeding on its leaves do not get the viral disease <b>rinderpest</b>."])
N.table([["Protein produced by biotechnology", "Used against"]] + [[k, v] for k, v in PROT.items()], widths=[8.5, 8.5])
N.shade_header()
N.para("<i>Note:</i> the textbook lists somatostatin for dwarfism; scientifically, dwarfism is treated with <b>somatotropin (growth hormone)</b> – write the textbook answer in the exam.", after=2)
N.figure(fig["cloning"], 16.5, "Peeking into history – cloning of ‘Dolly’ the sheep (Scotland, 5th July 1996)")
N.para("<b>Dolly:</b> the nucleus of an <b>udder cell</b> of a <b>Finn Dorset</b> sheep was put into an <b>enucleated ovum</b> of a <b>Scottish sheep</b>; the ovum developed in the uterus of a Scottish sheep. Dolly showed characters as per the chromosomes of the nucleus (Finn Dorset); no character of the Scottish sheep was visible.", after=2)
N.box("act", "Internet is my friend – Human Genome Project", ["An international project to find the complete sequence of human DNA (about 3 billion base pairs) and identify all human genes (about 20,000–25,000). It helps in understanding genetic diseases, diagnosis, gene therapy and new medicines."])
N.h2("4. Industrial products / white biotechnology")
N.para("Industrial chemicals made by less expensive processes, e.g. <b>alcohol from sugar molasses using transgenic yeast</b>.", after=2)
N.h2("5. Environment and biotechnology")
N.bullets(["Sewage is rich in organic matter; if released into rivers it is oxidised using <b>dissolved oxygen</b> – oxygen level falls and aquatic life suffers. So sewage must be released only after <b>microbial oxidation</b>.",
           "Microbes make <b>compost</b> from solid organic waste. New concepts: <b>bioremediation, biopesticides, biofertilisers, biosensors</b>.",
           "<b>Bioremediation:</b> absorption or destruction of toxic chemicals and pollutants with the help of plants and microorganisms; using plants = <b>phyto-remediation</b>."])
N.figure(fig["bioremed"], 15.0, "Examples of bioremediation")
N.bullets(["<b>Pseudomonas</b> bacteria – destroy hydrocarbons and toxic chemicals (oil spills).", "<b>Pteris vittata</b> (fern) – absorbs <b>arsenic</b> from soil.",
           "Genetically modified <b>Indian mustard</b> – absorbs <b>selenium</b>.", "<b>Sunflower</b> – absorbs radioactive <b>uranium</b> and arsenic.",
           "<b>Deinococcus radiodurans</b> – bacterium that absorbs radioactive elements and mercury.", "<b>Alfalfa, clover, rye</b> – absorb heavy metals and toxic substances (phyto-remediation)."])
N.bullets(["<b>Food biotechnology:</b> bread, cheese, wine, beer, yoghurt, vinegar – probably the oldest biotechnology products.",
           "<b>DNA fingerprinting:</b> each person’s DNA sequence is unique like fingerprints, so identity can be established from any available DNA – used in <b>forensic science</b> (identifying criminals from body parts at the crime site) and to find the <b>father of a child</b>. Research centre: <b>Centre for DNA Fingerprinting and Diagnostics (CDFD), Hyderabad</b>.",
           "<b>Cleaning oil spills:</b> oil-digesting, fast-multiplying bacteria clean the ocean cheaply without harm. India-born American scientist <b>Dr. Anand Mohan Chakravarti</b> first suggested such microbes."])
N.figure(fig["fingerprint"], 13.0, "DNA fingerprinting – band pattern comparison (schematic)")

N.h1("6. Important Stages in Agricultural Development")
N.figure(fig["revolutions"], 16.5, "Green, white and blue revolutions")
N.bullets(["<b>Green revolution:</b> methods to harvest maximum yield from minimum land – improved <b>dwarf varieties of wheat and rice</b>, proper use of fertilisers and pesticides, water management; saved large populations from hunger. <b>Dr. Norman Borlaug (USA)</b> and <b>Dr. M. S. Swaminathan (India)</b>.",
           "Research institutes: <b>IARI New Delhi, National Citrus Research Institute Nagpur, Indian Institute of Science, National Pomegranate Research Institute Solapur</b>.",
           "<b>White revolution:</b> <b>Dr. Verghese Kurien</b> proved through the <b>cooperative movement</b> and biotechnology that dairy is a mainstream business – Anand cooperative dairy (Gujarat). Quality control, new dairy products and preservation were developed.",
           "<b>Blue revolution:</b> production of useful aquatic organisms – fish, shrimps, aquatic plants and animals. Government launched <b>‘Nil-Kranti Mission-2016’ (NKM-16)</b> with <b>50% to 100% subsidies</b> for pisciculture. Fresh-water fishes <b>rohu, catla</b>, shrimps and lobsters are cultured on a large scale."])
N.box("ex", "Collect information / Let’s think", ["<b>New rice varieties in India:</b> Pusa Basmati 1121, Swarna (MTU 7029), Jaya, Sahbhagi Dhan (drought-tolerant), DRR Dhan 45 (zinc-rich), CR Dhan 310 (high protein), Indrayani (Maharashtra).",
      "<b>Why people again prefer local (indigenous) varieties?</b> Local breeds and crops (e.g. Gir, Sahiwal cows) are adapted to local climate, resistant to diseases, need less feed, fertiliser and water, give nutritious milk/grain with better taste, and suit organic farming."])
N.h2("Fertilisers")
N.para("<b>Organic manure</b> improves water-holding capacity and conserves soil; humus forms the fertile upper layer; earthworms and fungi make N, P, K available. <b>Chemical fertilisers</b> (liquid ones in soil-less farming – <b>hydroponics</b>) used liberally <b>decrease soil fertility</b>.", after=2)
N.h2("Insecticides")
N.para("Plants have natural immunity and farmers have natural friends (frogs, insectivorous birds), yet pesticides are used heavily. Pesticides are poisons; they enter the food web through water and food and undergo <b>bio-magnification</b>. <b>DDT, malathion, chlorpyriphos</b> are proved dangerous.", after=2)
N.box("ex", "Exercise Q5 b – precautions while spraying pesticides", ["Wear mask, gloves, goggles and full clothes; read label and use correct dose; spray in the direction of wind, not on windy/rainy days; do not eat, drink or smoke while spraying; keep children, animals and water sources away; wash hands, body and clothes afterwards; dispose of empty containers safely; do not harvest before the safe waiting period."])
N.h2("Organic farming")
N.para("Chemicals reached the human body through food and water and harmed humans and environment; soil fertility and pest problems became serious. <b>Organic farming</b> = complete ban on chemical fertilisers and pesticides, use of local sturdy varieties, <b>oil cake, vermiculture (vermicompost)</b>, biofertilisers and biopesticides – maintaining natural balance.", after=2)
N.h2("Apiculture (bee keeping)")
N.para("The worst method of collecting honey is smoking out bees with a burning torch and cutting the hive – the hive is destroyed and many bees die. Using <b>artificial bee boxes</b>, honey is collected easily <b>without destroying the hive and bees</b>.", after=2)
N.figure(fig["beebox"], 12.0, "Artificial bee box used in apiculture")
N.h2("Cultivation of medicinal plants")
N.para("India has great biodiversity and the tradition of <b>Ayurveda</b>. Earlier medicinal plants were collected from forests; due to deforestation they are becoming rare, so they are now <b>cultivated</b>.", after=2)
N.table([["Local name of plant", "Active ingredient", "Uses"], ["Adulsa (Adhatoda vasica)", "Vasicine (leaves)", "Cough"], ["Neem (Azadirachta indica)", "Azadirachtin, nimbin", "Antiseptic, skin diseases, insect repellent"],
         ["Tulsi", "Eugenol", "Cold, cough, fever"], ["Haldi (turmeric)", "Curcumin", "Antiseptic, wound healing"], ["Sarpagandha", "Reserpine", "High blood pressure"],
         ["Cinchona", "Quinine", "Malaria"], ["Jeshthamadh (liquorice)", "Glycyrrhizin", "Sore throat, cough"], ["Korphad (aloe vera)", "Aloin", "Burns, skin care"]], widths=[5.5, 5.0, 6.5])
N.shade_header()
N.h2("Fruit processing")
N.para("Fruits are <b>perishable</b>; processing makes them available all year – cold storage, drying, salting, air-tight packing, <b>murabba</b>, evaporation; products: chocolates, juices, jams, jellies, pickles (e.g. mango processing units). "
       "<b>Importance (Q5 d):</b> reduces wastage, gives better price and income to farmers, provides employment, supplies nutritious food off-season, helps export.", after=3)

# ---------------- exercise ----------------
N.h1("Textbook Exercise – Answer Points")
N.h2("Q1. Fill in the blanks")
N.bullets(["(a) Artificial insemination and embryo transplant are mainly used for <b>animal husbandry</b>.", "(b) <b>Stem cell research</b> is the revolutionary event in biotechnology after cloning.",
           "(c) The disease related with the synthesis of insulin is <b>diabetes (diabetes mellitus)</b>.", "(d) Government of India has encouraged <b>blue revolution / pisciculture (fish farming)</b> by launching NKM-16."], sym="▪")
N.h2("Q2. Match the pairs")
N.para("(a) Interferon – 3. Viral infection   (b) Factor (VIII) – 5. Haemophilia   (c) Somatostatin – 2. Dwarfness   (d) Interleukin – 4. Cancer", bold=True, after=2)
N.h2("Q3. Correct the statements")
N.bullets(["(a) Changes in genes of the cells are brought about in <b>genetic technique</b> (non-genetic technique uses cells or tissues, e.g. tissue culture).",
           "(b) Gene from Bacillus thuringiensis is introduced into <b>cotton</b> (Bt cotton) and brinjal."], sym="▪")
N.h2("Q4. Short notes")
N.bullets(["<b>(a) Biotechnology – professional uses:</b> crop improvement (hybrid seeds, GM crops, tissue-culture nurseries, biofertilisers); animal husbandry (artificial insemination, embryo transfer); medicine (insulin, vaccines, interferon, gene therapy, diagnosis); industry (alcohol, enzymes); environment (sewage treatment, bioremediation); food; forensic DNA fingerprinting – each is a career field.",
           "<b>(b) Importance of medicinal plants:</b> source of Ayurvedic and modern medicines (vasicine, quinine, reserpine), cheap and fewer side effects, part of tradition, income to farmers through cultivation, conservation of biodiversity; they must be cultivated as forest sources are depleting."], sym="▪")
N.h2("Q5. Answer in your own words")
N.bullets(["<b>(a) Biotech products used daily:</b> curd, cheese, bread, idli, vinegar, vitamins, antibiotics, vaccines, insulin (for diabetics), enzyme detergents, cotton clothes from Bt cotton, biofertiliser-grown food.",
           "<b>(b)</b> Pesticide precautions – see box above.  <b>(d)</b> Fruit processing – see above.  <b>(e)</b> Vaccination – see box in Section 5.",
           "<b>(c) Why some organs are most valuable:</b> vital organs like <b>brain, heart, lungs, liver, kidneys</b> carry out life-sustaining functions and cannot regenerate once damaged; most cannot be donated during lifetime, donors are few, so one organ can save a life."], sym="▪")
N.h2("Q6–Q8")
N.bullets(["<b>Q6. Merits of biotechnology:</b> higher yield per hectare; resistant varieties (less cost of disease control); fast fruit-setting varieties; stress-resistant varieties; cheaper medicines (insulin, vaccines); clean environment (bioremediation).",
           "<b>Q7. Uses of stem cells:</b> cell therapy (diabetes, heart attack, Alzheimer’s, Parkinson’s); blood cells for anaemia, thalassemia, leukemia; organ production and transplantation (kidney, liver); wound healing.",
           "<b>Q8.</b> (a) Insulin : Diabetes :: Interleukin : <b>Cancer</b>   (b) Interferon : <b>Viral infection</b> :: Erythropoietin : Anaemia   (c) <b>Somatostatin</b> : Dwarfness :: Factor VIII : Haemophilia   (d) White revolution : Dairy :: Blue revolution : <b>Fish production (pisciculture)</b>"], sym="▪")
N.h2("Q9. Usefulness and harmfulness of biotechnology")
N.table([["Usefulness", "Harmfulness / concerns"], ["More food – high-yielding, pest- and stress-resistant crops", "GM crops may reduce biodiversity; genes may spread to weeds (‘super-weeds’)"],
         ["Cheap, safe medicines and vaccines; early diagnosis; gene therapy", "Possible allergies / unknown long-term health effects of GM food"], ["Less pesticide use (Bt crops); biofertilisers", "Pests may become resistant to Bt toxin"],
         ["Pollution control – bioremediation, sewage treatment", "Misuse – biological weapons; ethical issues of human cloning"], ["DNA fingerprinting for justice", "Privacy of genetic information; costly seeds, dependence on companies"]], widths=[8.5, 8.5])
N.shade_header()
N.box("act", "Projects", ["1. Visit an organic manure / vermicompost project and note its process.", "2. Spread awareness about organ donation – posters, rallies, pledge forms, talks by doctors, social media.",
      "3. <b>Green corridor:</b> a signal-free, traffic-cleared route created by police so that an ambulance carrying a harvested organ (heart, liver) reaches the recipient’s hospital in the shortest time."])

N.h1("Quick Revision – One-line Answers")
N.table([["Question", "Answer"], ["Cell research institutes", "NCCS Pune, inStem Bengaluru"], ["Stem cell storage", "Liquid nitrogen, −135 °C to −190 °C"], ["Differentiation of embryo cells starts", "14th day of conception"],
         ["Types of cells in human body", "220"], ["Property of embryonic stem cells", "Pluripotency"], ["Organ transplantation law", "Transplantation of Human Organs Act, 1994"], ["DBT formed", "1986 (Board in 1982)"],
         ["Bt gene source", "Bacillus thuringiensis"], ["Golden rice", "Beta-carotene (vitamin A), 23 times more"], ["Fern used as biofertiliser", "Azolla"], ["Edible vaccine", "Transgenic potato"],
         ["Interferon produced by", "Transgenic E. coli"], ["First cloned mammal", "Dolly sheep, 5th July 1996"], ["DNA fingerprinting centre", "CDFD, Hyderabad"], ["Arsenic-absorbing fern", "Pteris vittata"],
         ["Father of white revolution", "Dr. Verghese Kurien"], ["Green revolution in India", "Dr. M. S. Swaminathan"], ["Blue revolution mission", "Nil-Kranti Mission-2016"]], widths=[8.5, 8.5])
N.shade_header()
N.box("board", "Board exam tips", ["Learn the protein–disease table (6 pairs) – asked as match the pairs and correlations.", "Write differences: embryonic vs adult stem cells; reproductive vs therapeutic cloning; genetic vs non-genetic technique.",
      "Draw flow charts: tissue culture, Bt cotton, transgenic potato, Dolly cloning."])
N.box("exam", "NEET / CET corner", ["rDNA tools: restriction endonucleases (molecular scissors, e.g. EcoRI), DNA ligase (molecular glue), vectors (plasmid pBR322, Ti plasmid of Agrobacterium), host E. coli; PCR amplifies genes.",
      "Bt toxin is a protoxin (cry proteins – cryIAc, cryIIAb for cotton bollworm; cryIAb for corn borer) activated by alkaline pH of insect gut.",
      "First recombinant insulin – Eli Lilly (Humulin) – A and B chains made separately and joined by disulphide bonds. First gene therapy – ADA deficiency (SCID).",
      "DNA fingerprinting uses VNTRs (satellite DNA); developed by Alec Jeffreys; RNAi used to make nematode-resistant tobacco (Meloidogyne incognita)."])

N.h1("Practice MCQs (Board + CET / NEET)")
N.n = 0
N.mcqs([("Stem cells are stored in liquid nitrogen at", ["0 °C to −20 °C", "−135 °C to −190 °C", "−50 °C", "−273 °C"], "b"),
        ("Differentiation of embryonic cells begins on", ["5th day", "7th day", "14th day", "28th day"], "c"),
        ("The ability of embryonic stem cells to form all types of cells is", ["totipotency only", "pluripotency", "differentiation", "regeneration"], "b"),
        ("Adult stem cells are NOT obtained from", ["red bone marrow", "adipose tissue", "blood", "nerve cells"], "d"),
        ("Transplantation of Human Organs Act was passed in", ["1982", "1986", "1994", "2014"], "c"),
        ("Department of Biotechnology was established in", ["1982", "1986", "1996", "2005"], "b"),
        ("Bt cotton is resistant to", ["aphids", "bollworm", "locust", "rust"], "b"),
        ("Golden rice is rich in", ["vitamin C", "iron", "beta-carotene", "protein"], "c"),
        ("Interferon is used against", ["diabetes", "viral infection", "haemophilia", "anaemia"], "b"),
        ("Factor VIII is used to treat", ["anaemia", "cancer", "haemophilia", "dwarfism"], "c"),
        ("Dolly was cloned using the nucleus of", ["a sperm", "an udder cell", "an ovum", "a blood cell"], "b"),
        ("Pteris vittata is used to absorb", ["selenium", "arsenic", "uranium", "oil"], "b"),
        ("DNA fingerprinting research centre is in", ["Pune", "Bengaluru", "Hyderabad", "Anand"], "c"),
        ("‘Nil-Kranti Mission-2016’ is related to", ["milk", "fish", "food grains", "oilseeds"], "b")])
N.answer_key()
N.coverage(["cytology", "National Centre for Cell Science", "inStem", "Stem cells", "wound healing", "differentiation", "umbilical cord", "blastocyst", "red bone marrow", "adipose",
    "liquid nitrogen", "−135 °C", "−190 °C", "Embryonic stem cells", "Adult stem cells", "14th day", "5th–7th day", "osteocytes", "hepatocytes", "neurons", "220", "pluripotency",
    "cord blood", "Regenerative therapy", "Cell therapy", "diabetes", "myocardial infarction", "Alzheimer", "Parkinson", "anaemia", "thalassemia", "leukemia", "Organ transplantation",
    "kidney", "posthumous", "body donation", "brain dead", "Transplantation of Human Organs Act", "1994", "2009", "2011", "2014", "Biotechnology", "genetic engineering", "insulin",
    "non-genetic", "hybrid seeds", "National Biotechnology Board", "1982", "1986", "National Institute of Immunology", "National Facility for Animal Tissue and Cell Culture",
    "National Brain Research Centre", "Central Institute of Medicinal and Aromatic Plants", "Genetically modified", "Bt cotton", "Bacillus thuringiensis", "bollworm", "Bt brinjal",
    "Golden rice", "23 times", "Herbicide", "Biofertilisers", "Rhizobium", "Azotobacter", "Nostoc", "Anabaena", "Azolla", "artificial insemination", "embryo transfer", "AIDS", "dengue",
    "Vaccine", "antigen", "thermo-stable", "polio", "hepatitis", "Edible vaccines", "transgenic potatoes", "Vibrio cholerae", "Escherichia coli", "somatotropin", "clotting factors",
    "Interferon", "Gene therapy", "phenylketonuria", "somatic cell", "Cloning", "Reproductive cloning", "Therapeutic cloning", "enucleated", "rinderpest", "Somatostatin",
    "Erythropoietin", "Factor VIII", "Interleukin", "Dolly", "Finn Dorset", "5th July 1996", "Human Genome Project", "white biotechnology", "dissolved oxygen", "Bioremediation",
    "phyto-remediation", "Pseudomonas", "Pteris vittata", "Indian mustard", "selenium", "Sunflower", "Deinococcus radiodurans", "alfalfa", "clover", "rye", "DNA fingerprinting",
    "forensic", "Hyderabad", "Anand Mohan Chakravarti", "Green revolution", "Norman Borlaug", "Swaminathan", "IARI", "National Citrus Research Institute", "National Pomegranate Research Institute",
    "White revolution", "Verghese Kurien", "Anand", "Blue revolution", "Nil-Kranti Mission-2016", "rohu", "catla", "hydroponics", "bio-magnification", "DDT", "malathion",
    "chlorpyriphos", "Organic farming", "vermiculture", "Apiculture", "medicinal plants", "Adulsa", "Vasicine", "murabba", "Fruit processing", "green corridor"])
out = os.path.join(ROOT, "NOTES", "S2_Ch08_Cell_Biology_and_Biotechnology", "S2_Ch08_Cell_Biology_and_Biotechnology_Notes.docx")
print(N.save(out, "Cell Biology and Biotechnology – Notes"))
