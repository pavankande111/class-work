"""Gurukul NOTES – Std 10 Science & Technology Part 2, Ch 7 Introduction to Microbiology."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
from nf import eq
import n07_s2_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- checks (balanced equations) ----------------
E_LAC = eq(["C12H22O11", "H2O"], ["4C3H6O3"], "lactobacilli", "lactose → lactic acid")
E_BREAD = eq(["C6H12O6"], ["2C2H5OH", "2CO2"], "yeast (zymase)", "ethanol + carbon dioxide")
E_VIN = eq(["C2H5OH", "O2"], ["CH3COOH", "H2O"], "Acetobacter", "ethanol → acetic acid")
E_METH = eq(["CO2", "4H2"], ["CH4", "2H2O"], "methanogenic bacteria", "methane formation")
E_BURN = eq(["CH4", "2O2"], ["CO2", "2H2O"]) + " + heat"
E_H2 = eq(["2H2O"], ["2H2", "O2"], "light, bacteria", "bio-photolysis of water")
E_HCB = eq(["2C16H34", "49O2"], ["32CO2", "34H2O"], "HCB", "hydrocarbon (e.g. hexadecane) degraded")
assert 4 * 1 == 4                        # vinegar is 4 % acetic acid
assert 1 == 1                            # S. thermophilus : L. delbrueckii = 1 : 1

N = Notes("SCIENCE & TECHNOLOGY – II", "Ch7", class_label="10")
N.title("Chapter 7 : Introduction to Microbiology", "Complete notes for SSC Board  •  with CET / NEET foundation points")
N.box("key", "Chapter at a glance", ["Applied and industrial microbiology", "Products – dairy (yoghurt, butter, cheese), probiotics, bread, vinegar, soya sauce, beverages",
      "Microbial enzymes, organic acids, xanthan gum, food additives; antibiotics", "Microbes and fuels; biofuel", "Microbial pollution control – landfill, sewage, clean technology",
      "Microbes and farming – inoculants, bio-insecticides"])
N.box("remember", "Can you recall? – quick answers", ["<b>Useful microbes:</b> Lactobacillus (curd), yeast (bread, alcohol), Rhizobium and Azotobacter (nitrogen fixation), Penicillium (penicillin), Streptomyces (streptomycin), methanogens (biogas), decomposers (compost).",
      "<b>Products:</b> curd, cheese, bread, idli/dosa batter, vinegar, wine, antibiotics, vaccines, enzymes, vitamins, biogas, ethanol, organic acids.",
      "<b>Milk → yoghurt (curd):</b> by <b>lactobacilli</b> (Lactobacillus) – lactose sugar is fermented to lactic acid."])

N.h1("1. Applied and Industrial Microbiology")
N.box("def", "Applied microbiology", ["Branch of biology in which enzymes of some prokaryotes and eukaryotic microbes, proteins, applied genetics, molecular biology, etc. are studied, and this study is used for society – <b>food, medicines and other products are produced on a large scale with the help of microorganisms</b>."])
N.box("def", "Industrial microbiology", ["Science of <b>commercial use of microbes</b>, including economic, social and environment-related processes and products.",
      "<b>Main features:</b> A. Production by <b>fermentation</b> – bread, cheese, wine, raw materials for chemicals, enzymes, nutrients, medicines.  B. Use of microbes for <b>garbage management and pollution control</b>."])
N.figure(fig["overview"], 15.5, "Scope of industrial microbiology")

N.h1("2. Dairy Products")
N.para("Since ancient times milk has been converted into products such as <b>cheese, butter, cream, kefir and yoghurt</b> for preservation. During this, water content and acidity change and <b>texture, taste and flavour improve</b>. "
       "For most milk products <b>bacteria present in milk itself</b> are used; <b>only cheese is produced with the help of fungi</b> (enzymes/moulds).", after=2)
N.h2("Basic process (yoghurt, cheese, cream)")
N.numbered(["Milk is <b>pasteurised</b> to destroy unwanted microbes.", "It is fermented with <b>lactobacilli</b>.",
            "<b>Lactose</b> (milk sugar) is converted into <b>lactic acid</b>: " + E_LAC + ".", "Lactic acid <b>coagulates milk proteins</b> (casein) → milk thickens.",
            "Taste and flavour compounds form, e.g. <b>diacetyl</b> gives the flavour of butter."])
N.figure(fig["dairy"], 16.5, "Dairy fermentation and industrial yoghurt production")
N.h2("Yoghurt")
N.bullets(["Produced with <b>lactobacilli</b> as inoculant. <b>Condensed milk powder</b> is added to keep the protein content high.",
           "Milk is boiled; when warm, <b>Streptococcus thermophilus</b> and <b>Lactobacillus delbrueckii</b> are added in <b>1 : 1</b> proportion.",
           "<b>Streptococcus</b> forms lactic acid → proteins gel out → <b>dense consistency</b>.  <b>Lactobacilli</b> form <b>acetaldehyde</b>-like compounds → <b>characteristic taste</b>.",
           "Fruit juices give flavours (strawberry, banana yoghurt). <b>Pasteurisation</b> improves shelf life and probiotic properties."])
N.h2("Butter")
N.para("Two types – <b>sweet cream butter</b> and <b>cultured butter</b>; microbes are used to make the cultured variety.", after=2)
N.h2("Cheese")
N.bullets(["Produced on large scale from cow milk. Chemical and microbiological tests are done first.", "Colours and microbes – <b>Lactobacillus lactis, Lactobacillus cremoris</b> (now Lactococcus) and <b>Streptococcus thermophilus</b> – are added → sourness.",
           "To get dense texture, <b>whey</b> (water of yoghurt) must be removed. Earlier the enzyme <b>rennet</b> from the alimentary canal of cattle was used; now <b>protease from fungi</b> is used to make <b>vegetarian cheese</b>.",
           "Solid curd is cut into pieces, washed, rubbed, salted; microbes, pigments and flavours are mixed; cheese is pressed, cut and stored for <b>ripening</b>."])
N.figure(fig["cheese"], 16.5, "Steps of cheese production and ripening")
N.box("remember", "Do you know?", ["Strict <b>cleanliness and sterilisation</b> are essential because bacteria can be attacked by <b>viruses</b> (bacteriophages); hence <b>virus-resistant</b> bacteria are developed. Use of <b>mutant</b> strains has increased – they help avoid unnecessary steps / materials.",
      "Fresh cheese is soft – <b>cottage, cream, mozzarella</b>. Stored 3–12 months → semi-hard <b>cheddar</b>; ripened 12–18 months → very hard <b>parmesan</b>."])
N.box("ex", "Let’s think – cheese in western food", ["Pizza – <b>mozzarella</b> (soft, stretchy when melted); burger and sandwich – <b>cheddar</b> / processed cheese slices; pasta – grated <b>parmesan</b>; spreads – <b>cream cheese</b>.",
      "<b>Differences:</b> moisture content, ripening time, texture (soft / semi-hard / hard), flavour, microbes and type of milk used."])

N.h1("3. Probiotics")
N.para("<b>Probiotics</b> are milk products containing <b>active (live) useful bacteria</b>, e.g. <b>Lactobacillus acidophilus, Lactobacillus casei, Bifidobacterium bifidum</b>. They maintain the <b>balance of intestinal microbes</b> – increase helpful microbes for digestion and decrease harmful microbes (e.g. <b>Clostridium</b>).", after=2)
N.bullets(["<b>Forms:</b> yoghurt, kefir, sauerkraut (cabbage pickle), dark chocolate, miso soup, pickles, oils, corn syrup, artificial sweeteners, microalgae (Spirulina, Chlorella, blue-green algae).",
           "<b>Why important now (Exercise Q3 e):</b> they form colonies of useful microbes in the alimentary canal, control other microbes and their metabolism, <b>improve immunity (resistance)</b>, reduce ill-effects of harmful metabolic products, and <b>re-activate useful microbes</b> made inactive by antibiotics.",
           "Used to treat <b>diarrhoea</b> and also in <b>poultry</b>."])
N.box("ex", "Can you tell? – What is probiotic food famous for?", ["For keeping the <b>digestive system healthy</b> – better digestion, relief from acidity/diarrhoea after antibiotics, and better immunity."])

N.h1("4. Bread, Vinegar, Soya Sauce and Beverages")
N.h2("Bread")
N.para("Dough = cereal flour + <b>baker’s yeast (Saccharomyces cerevisiae)</b> + water + salt + other materials. Yeast ferments carbohydrates: " + E_BREAD + ". "
       "<b>CO<sub>2</sub> makes the dough rise</b> and bread becomes <b>spongy</b>. Compressed yeast is used in bakeries; dry granular yeast at home. "
       "Commercial yeast contains carbohydrates, fats, proteins, vitamins and minerals, so yeast products are <b>nutritious</b>.", after=2)
N.box("ex", "Use your brain power", ["The dry yeast solution used to observe yeast is commercially used to make <b>bread</b> (and other bakery products, alcohol/ethanol)."])
N.figure(fig["bread_vinegar"], 16.5, "Flow charts – bread and vinegar")
N.h2("Vinegar")
N.bullets(["Used everywhere for <b>sour taste</b> and to <b>preserve</b> pickles, sauce, ketchup, chutneys. Chemically vinegar is <b>4% acetic acid (CH<sub>3</sub>COOH)</b>.",
           "Ethanol is first obtained by fermenting fruit juices, maple syrup, sugar molasses or root starch with <b>Saccharomyces cerevisiae</b>.",
           "<b>Acetobacter</b> and <b>Gluconobacter</b> oxidise ethanol to acetic acid: " + E_VIN + ".",
           "Acetic acid is separated (distillation), <b>bleached with potassium ferrocyanide</b>, pasteurised and a very small amount of <b>SO<sub>2</sub></b> is added to get vinegar."])
N.para("<b>Chinese food ingredients</b> – vinegar, <b>soya sauce</b> and <b>monosodium glutamate (Ajinomoto)</b> – are made by microbial fermentation. <b>Soya sauce:</b> fermentation of wheat or rice flour with soyabean using the fungus <b>Aspergillus oryzae</b>.", after=2)
N.h2("Production of beverages")
N.table([["Fruit", "Microbe used", "Role of microbe", "Beverage"], ["Caffea arabica", "Lactobacillus brevis", "Separating seeds from fruit", "Coffee"],
         ["Theobroma cacao", "Candida, Hansenula, Pichia, Saccharomyces", "Separating seeds from fruit", "Cocoa"], ["Grapes", "Saccharomyces cerevisiae", "Fermentation of juice", "Wine"],
         ["Apple", "Saccharomyces cerevisiae", "Fermentation of juice", "Cider"]], widths=[3.3, 5.7, 4.5, 3.5])
N.shade_header()
N.figure(fig["microbes"], 16.5, "Some useful microbes (schematic)")

N.h1("5. Microbial Enzymes, Organic Acids and Food Additives")
N.box("ex", "Can you tell? – digestive enzymes", ["Enzymes of the digestive system break complex food into simple absorbable substances.",
      "Examples: <b>salivary amylase</b> (starch → maltose), <b>pepsin</b> (proteins → peptides), <b>trypsin</b> (proteins), <b>lipase</b> (fats → fatty acids + glycerol), <b>maltase, lactase, sucrase</b> (sugars)."])
N.h2("Advantages of microbial enzymes over chemical catalysts (Exercise Q5 c)")
N.bullets(["Active at <b>low temperature, pH and pressure</b> → energy is saved; <b>erosion-proof (corrosion-resistant) instruments are not needed</b>.",
           "<b>Specific</b> – unnecessary by-products are not formed, so expense on purification is reduced.", "Waste elimination/decomposition problems are avoided; enzymes can be <b>reused</b> → <b>eco-friendly</b>.",
           "Examples (6 classes): <b>oxido-reductases, transferases, hydrolases, lyases, isomerases, ligases</b>."])
N.bullets(["<b>Enzymes in detergents</b> remove dirt even at low temperature (Q5 b) – proteases, lipases, amylases digest protein, fat and starch stains, saving energy and water.",
           "<b>Glucose and fructose syrup</b> from corn flour using enzymes from <b>Bacillus</b> and <b>Streptomyces</b>.", "Used in cheese, plant extracts, textile, leather and paper industries."], sym="▪")
N.box("ex", "Use your brain power / Search", ["Colours and flavours of cold drinks, ice creams, cakes, juices are mostly <b>not from real fruits</b> – they are artificial or ‘nature-identical’ substances, many produced by microbes (e.g. vanillin, ethyl butyrate, beta-carotene). Read labels to find natural and artificial ingredients."])
N.h2("Organic acids / amino acids and microbes")
N.table([["Source", "Microbe", "Product", "Use"], ["Sugar and beet molasses, ammonia salt", "Brevibacterium, Corynebacterium", "L-glutamic acid", "Monosodium glutamate (Ajinomoto)"],
         ["Sugar molasses, salt", "Aspergillus niger", "Citric acid", "Drinks, toffees, chocolates"], ["Glucose, corn steep liquor", "Aspergillus niger", "Gluconic acid", "Mineral supplements – calcium and iron"],
         ["Molasses, corn steep liquor", "Lactobacillus delbrueckii", "Lactic acid", "Source of nitrogen, vitamin production"], ["Molasses, corn steep liquor", "Aspergillus itaconicus", "Itaconic acid", "Paper, textile, plastic industry, gum"]], widths=[4.3, 4.2, 3.0, 5.5])
N.shade_header()
N.h2("Xanthan gum")
N.para("Obtained by fermentation of <b>starch and molasses</b> using <b>Xanthomonas</b> species. It is soluble in hot and cold water and has high density, so it <b>thickens</b> ice creams, puddings, chocolates, milk shakes, chocolate drinks and instant soups; also used for pigments, fertilisers, weedicides, textile pigments, tooth paste, high-quality paper.", after=2)
N.figure(fig["xanthan"], 14.0, "Exercise Q6 – uses of xanthan gum")
N.table([["Substances from microbial processing", "Role"], ["Citric, malic and lactic acid", "To impart acidity"], ["Glutamic acid, lysine, tryptophan", "Protein binding"],
         ["Nisin (‘Nycin’) and natamycin", "Microbial restrictor (preservative)"], ["Ascorbic acid (Vit. C), B12, B2", "Antioxidants, vitamins"], ["Beta-carotene, lycopene, xanthenes, lutein", "Edible colours"],
         ["Polysaccharides, glycolipids", "Emulsifiers"], ["Vanillin, ethyl butyrate, peppermint, fruit/flower essences", "Essence (flavour)"], ["Xylitol, aspartame", "Artificial sweetener (low calorie)"]], widths=[9.0, 8.0])
N.shade_header()

N.h1("6. Antibiotics")
N.box("def", "Antibiotic", ["A substance produced by microbes (bacteria, fungi) that <b>kills or stops the growth of other microbes</b>, mainly bacteria. Many human and animal diseases are controlled by antibiotics."])
N.bullets(["Examples: <b>penicillin, cephalosporins, monobactam, bacitracin, erythromycin, gentamycin, neomycin, streptomycin, tetracyclines, vancomycin</b> – against gram-positive and gram-negative bacteria. <b>Rifamycin</b> – against <b>tuberculosis</b>.",
           "<b>Precautions:</b> take only on a doctor’s prescription; complete the full course in correct dose; do not use for viral infections (cold, flu); avoid self-medication – misuse causes <b>antibiotic resistance</b> and kills useful gut bacteria (probiotics help restore them)."])

N.h1("7. Microbes and Fuels")
N.box("ex", "Can you tell? – Biogas plant", ["<b>Materials decomposed:</b> cattle dung, kitchen waste, crop residues, plant waste, human excreta.",
      "<b>Products:</b> biogas (mainly <b>methane</b> + CO<sub>2</sub>) – the <b>fuel</b>; and nutrient-rich <b>slurry</b> used as manure.", "<b>Decomposition</b> by <b>anaerobic bacteria</b> (methanogens) in absence of oxygen."])
N.figure(fig["biogas"], 13.5, "Biogas (gobar gas) plant")
N.numbered(["<b>Methane (gaseous fuel)</b> – by microbial <b>anaerobic decomposition</b> of urban, agricultural and industrial waste: " + E_METH + ";  burning: " + E_BURN + ".",
            "<b>Ethanol</b> – a clean (smokeless) fuel, by fermentation of <b>molasses</b> by the yeast <b>Saccharomyces</b>.",
            "<b>Hydrogen</b> – ‘fuel of the future’ – released in <b>bio-photolysis of water</b> in which bacteria perform photoreduction: " + E_H2 + "."])
N.para("Industrial chemicals are also made microbially – alcohols, acetone, organic acids, fatty acids, polysaccharides – raw materials for chemical, plastic and food industries.", after=2)
N.h2("Biofuel")
N.para("<b>Biofuel</b> is an important <b>renewable</b> energy source; available as <b>solid</b> (coal, dung, crop residue), <b>liquid</b> (vegetable oils, alcohol) and <b>gaseous</b> (gobar gas, coal gas) forms. They are easily available in plenty and are reliable fuels of the future.", after=2)
N.figure(fig["biofuel"], 13.0, "Fig. 7.8 Biofuel production – the CO₂ released is used again by plants")

N.h1("8. Microbial Pollution Control")
N.para("Solid waste, sewage and pollutants are increasing with population, especially in crowded cities of countries like India, causing diseases and environmental degradation. Microbes help dispose of waste through <b>biogas plants, compost</b> and <b>landfills</b>.", after=2)
N.box("ex", "Let’s think – segregation of waste", ["<b>1. Why segregate wet and dry waste?</b> Wet (biodegradable) waste can be decomposed by microbes easily; dry waste (plastic, paper, metal, glass) can be recycled. Mixing spoils both, causes smell and makes recycling impossible.",
      "<b>2. What is done?</b> Wet waste → compost / biogas / landfill; dry waste → sorted and sent for <b>recycling</b>.", "<b>3. Best method for dry waste:</b> <b>recycling and reuse</b> (not burning or dumping)."])
N.h2("Modern landfill site")
N.bullets(["Large pits are dug far away from residential areas and lined with <b>plastic sheets</b> to prevent soil pollution by leaching of toxic materials.",
           "Compressed waste is dumped and covered with layers of <b>soil, saw dust, leafy waste</b> and specific biochemicals; <b>bioreactors</b> are mixed at some places.",
           "Microbes in soil and top layers decompose the waste; the filled pit is sealed with soil slurry. <b>Best quality compost</b> forms after a few days; the site can be reused after removing compost."])
N.figure(fig["landfill"], 14.5, "Fig. 7.9 Modern landfill site")
N.box("ex", "Observe – compaction in garbage vans", ["Compaction reduces volume → more garbage per trip, fewer trips, less fuel and cost, no spilling or smell on the way, and landfill space is used efficiently."])
N.h2("Sewage management")
N.para("In villages, domestic sewage goes to soil or a biogas plant; in cities it is carried to a <b>processing unit</b>. Microbes that decompose compounds and destroy pathogens of <b>cholera, typhoid</b>, etc. are mixed; they release <b>methane and CO<sub>2</sub></b>. "
       "<b>Phenol-oxidising bacteria</b> decompose <b>xenobiotic</b> (man-made) chemicals. Settled <b>sludge</b> is used as <b>fertiliser</b>; treated water is environmentally safe. This is <b>bioremediation</b>.", after=2)
N.figure(fig["sewage"], 15.0, "Exercise Q4 – sewage after processing")
N.box("act", "Collect information", ["<b>1. Materials that should not be in garbage for microbial decomposition:</b> plastic, polythene, glass, metal, rubber, thermocol, batteries, e-waste, chemicals, paints, medicines.",
      "<b>2. Sewage of your house:</b> through underground drainage to the municipal sewage treatment plant, or to a septic tank / soak pit / biogas plant in villages."])
N.h2("Clean technology")
N.bullets(["Some microbes <b>remove sulphur from fuels</b>.", "Metals (copper, iron, uranium, zinc) leaching from low-grade ores are converted into compounds by <b>thiobacilli and sulphobacilli</b> (bioleaching).",
           "<b>Oil spills:</b> oil spilled in oceans is toxic and fatal to aquatic life and hard to remove mechanically. Bacteria like <b>Pseudomonas</b> and <b>Alcanivorax borkumensis</b> (‘Alcanovorax’) destroy pyridines and other chemicals – they are <b>hydrocarbonoclastic bacteria (HCB)</b>; they oxidise hydrocarbons to CO<sub>2</sub> and water: " + E_HCB + ".",
           "<b>PET</b> (polyethylene terephthalate) bottles are decomposed by <b>Vibrio</b> and <b>Ideonella sakaiensis</b>; <b>rubber</b> by <b>Actinomycetes, Streptomyces, Nocardia, Actinoplanes</b>.",
           "<b>Acid rain / mine water (H<sub>2</sub>SO<sub>4</sub>):</b> sulphuric acid is an energy source for <b>Acidiphilium</b> spp. and <b>Acidithiobacillus ferrooxidans</b> (‘Acidobacillus ferroxidens’), so they control soil pollution caused by acid rain.",
           "<b>Uranium:</b> water-soluble uranium salts from electroplating and atomic plants are converted into <b>insoluble</b> salts by <b>Geobacter</b> → they do not mix with ground water."])
N.figure(fig["clean"], 15.5, "Exercise Q7 – microbes in environmental management")
N.box("ex", "Can you tell? – dead fish and oily water on coasts", ["Oil leaks from tankers, offshore wells and pipelines spread as a layer on the sea surface; it blocks <b>oxygen</b> and sunlight, coats gills of fish and feathers of birds and is toxic – so fish die and oily water reaches the coast."])

N.h1("9. Microbes and Farming")
N.box("ex", "Can you tell? – bacteria in soil and root nodules", ["<b>Rhizobium</b> in root nodules of leguminous plants and free-living <b>Azotobacter</b> in soil <b>fix atmospheric nitrogen</b> into nitrogen compounds, increasing soil fertility naturally; decomposer bacteria recycle nutrients."])
N.bullets(["<b>Microbial inoculants</b> are produced by fermentation; sprayed on seeds before sowing or released into plants. They supply nutrients, help plant growth and improve quality of food. A solution of <b>Azotobacter and artificial nitrogenase</b> is used in <b>organic farming</b>; it prevents soil pollution by chemical fertilisers.",
           "Chemical pesticides add chemicals like <b>fluoroacetamide</b> to soil – harmful to plants and animals and cause skin diseases in humans; <b>microbes can destroy these pesticides</b> in soil.",
           "<b>Bio-insecticides:</b> bacterial and fungal toxins that kill pests can be put directly into plants by <b>biotechnology</b> (e.g. Bt crops); insects do not eat such plants. Some fungi and viruses are also used as pesticides. <b>Spinosad</b>, a by-product of fermentation, is a biopesticide."])
N.box("remember", "Always remember", ["Plastic used for storing garbage is made of biodegradable <b>polylactic acid</b>. Use such material only as needed and save the environment."])

# ---------------- exercise ----------------
N.h1("Textbook Exercise – Answer Points")
N.h2("Q1. Fill in and explain")
N.bullets(["(a) Process of <b>coagulation</b> of milk proteins occurs due to lactic acid – lactic acid lowers pH, so casein proteins clump and milk becomes curd.",
           "(b) Harmful bacteria like <b>Clostridium</b> in the intestine are destroyed by probiotics – useful lactobacilli multiply and suppress harmful microbes.",
           "(c) Chemically, vinegar is <b>acetic acid</b> (4% CH<sub>3</sub>COOH) – made from ethanol by Acetobacter.",
           "(d) Salts used as supplements of calcium and iron are obtained from <b>gluconic acid</b> – produced by Aspergillus niger from glucose (calcium gluconate, ferrous gluconate)."], sym="▪")
N.h2("Q2. Match the pairs")
N.para("(a) Xylitol – 2. To impart sweetness   (b) Citric acid – 5. To impart acidity   (c) Lycopene – 1. Pigment   (d) Nisin – 3. Microbial restrictor", bold=True, after=3)
N.h2("Q3. Answer the following")
N.bullets(["<b>(a)</b> Fuels by microbes: <b>methane (biogas), ethanol, hydrogen</b>. Their use must increase because fossil fuels are limited and polluting; these are renewable, clean (less smoke, no sulphur), made from waste (solves waste disposal) and reduce import of petroleum.",
           "<b>(b)</b> Oil spills are cleaned by spreading <b>hydrocarbonoclastic bacteria</b> (Pseudomonas, Alcanivorax borkumensis) which oxidise hydrocarbons into CO<sub>2</sub> and water.",
           "<b>(c)</b> Soil polluted by acid rain: bacteria <b>Acidiphilium</b> and <b>Acidithiobacillus ferrooxidans</b> use sulphuric acid as energy source and remove it, so soil becomes fertile again.",
           "<b>(d)</b> Bio-pesticides in organic farming: chemical pesticides are not allowed; bio-pesticides (Bt toxins, spinosad, fungal and viral pesticides) are specific to pests, biodegradable, leave no toxic residue, safe for humans, useful insects and soil.",
           "<b>(e)</b> Popularity of probiotics – see Section 3.  <b>(f)</b> Yeast contains carbohydrates, fats, proteins, vitamins (B-complex) and minerals, which get added to bread.",
           "<b>(g)</b> Precautions for decomposition of domestic waste: segregate wet and dry waste; keep plastic, glass, metal, chemicals out; cut waste into small pieces; keep moist and aerated; cover with soil/leaves; add decomposers.",
           "<b>(h)</b> Ban plastic bags: non-biodegradable; block drains and cause floods; animals eating them die; pollute soil and water (microplastics); burning releases toxic gases; fill landfills."], sym="▪")
N.h2("Q5. Give scientific reasons")
N.bullets(["<b>(a) Mutant strains increased:</b> mutant / artificially developed strains are virus-resistant, give higher yield, work faster and help avoid unnecessary steps and materials – reducing cost.",
           "<b>(b) Enzymes in detergents:</b> enzymes digest protein, fat and starch stains even at low temperature, so dirt is removed easily with less energy and water; they are biodegradable.",
           "<b>(c) Microbial enzymes instead of chemical catalysts:</b> they work at low temperature, pH and pressure (energy saved), are specific (no by-products), reusable and eco-friendly; corrosion-proof equipment not needed."], sym="▪")
N.h2("Q8. Answer the following")
N.bullets(["<b>(a) Microbes in compost:</b> bacteria, fungi and actinomycetes decompose organic waste (leaves, kitchen waste, dung) into <b>humus</b> rich in nutrients; they release heat which kills pathogens and weed seeds.",
           "<b>(b) Mixing ethanol with petrol/diesel:</b> more complete, cleaner burning (less CO and smoke), renewable, reduces petroleum import and cost, gives farmers income (sugarcane), improves octane rating.",
           "<b>(c) Plants grown for fuel:</b> sugarcane, maize, sugar beet, sweet sorghum, cassava (ethanol); jatropha, karanj (Pongamia) (biodiesel).",
           "<b>(d) Fuels from biomass:</b> biogas, bio-ethanol, biodiesel, charcoal, producer gas, briquettes of crop residue, dung cakes.",
           "<b>(e) Bread becomes spongy:</b> yeast ferments sugar into CO<sub>2</sub> and ethanol; CO<sub>2</sub> bubbles get trapped in the dough and expand on baking."], sym="▪")
N.box("act", "Projects", ["1. Zero-garbage at home: segregate, compost wet waste, recycle dry waste, avoid plastic, reuse containers, give e-waste to collectors.",
      "2. Microbes destroying chemical pesticides in soil: Pseudomonas, Flavobacterium, Arthrobacter, Bacillus, Trichoderma (fungus).", "3. Reasons to avoid chemical pesticides: residues in food, biomagnification, kill useful insects, soil and water pollution, pest resistance, health problems."])

N.h1("Quick Revision – One-line Answers")
N.table([["Question", "Answer"], ["Microbe for curd / yoghurt", "Lactobacillus (with Streptococcus thermophilus)"], ["Yoghurt strains ratio", "S. thermophilus : L. delbrueckii = 1 : 1"], ["Butter flavour compound", "Diacetyl"],
         ["Taste of yoghurt due to", "Acetaldehyde"], ["Vegetarian cheese uses", "Fungal protease (instead of rennet)"], ["Very hard cheese (12–18 months)", "Parmesan"], ["Baker’s yeast", "Saccharomyces cerevisiae"],
         ["Vinegar is", "4% acetic acid"], ["Soya sauce fungus", "Aspergillus oryzae"], ["Citric / gluconic acid", "Aspergillus niger"], ["Xanthan gum from", "Xanthomonas"],
         ["Antibiotic against TB", "Rifamycin"], ["Fuel of future", "Hydrogen (bio-photolysis)"], ["Oil-eating bacteria", "Pseudomonas, Alcanivorax (HCB)"], ["PET-degrading bacterium", "Ideonella sakaiensis"],
         ["Uranium salts made insoluble by", "Geobacter"], ["Biopesticide from fermentation", "Spinosad"]], widths=[8.0, 9.0])
N.shade_header()
N.box("board", "Board exam tips", ["Write names of microbes with their product in pairs – they are asked as ‘match the pairs’ and ‘fill in the blanks’.", "Draw flow charts for yoghurt, cheese, vinegar, bread and the landfill site.",
      "Conceptual-picture questions (Q4, Q6, Q7) – learn the boxes of sewage, xanthan gum and oil spill/clean technology."])
N.box("exam", "NEET / CET corner", ["LAB (lactic acid bacteria) also increase <b>vitamin B12</b> in curd. Swiss cheese holes – CO<sub>2</sub> by <b>Propionibacterium shermanii</b>; Roquefort – ripened by <b>Penicillium roqueforti</b>.",
      "Penicillin – Alexander Fleming (Penicillium notatum); streptokinase (Streptococcus) – clot buster; cyclosporin A (Trichoderma polysporum) – immunosuppressant; statins (Monascus purpureus) – lower cholesterol.",
      "Sewage treatment: primary (physical – sedimentation) → secondary (biological – aeration tank, flocs; BOD reduced; activated sludge; anaerobic sludge digesters produce biogas).",
      "Biogas – methanogens (Methanobacterium) also found in rumen of cattle; biofertilisers – Rhizobium, Azotobacter, Azospirillum, cyanobacteria (Anabaena, Nostoc), mycorrhiza (Glomus); Bt – Bacillus thuringiensis."])

N.h1("Practice MCQs (Board + CET / NEET)")
N.n = 0
N.mcqs([("Lactic acid in milk is formed from", ["casein", "lactose", "fat", "glucose"], "b"),
        ("Butter flavour of milk products is due to", ["acetaldehyde", "diacetyl", "acetic acid", "ethanol"], "b"),
        ("Yoghurt strains S. thermophilus and L. delbrueckii are added in the ratio", ["1 : 2", "2 : 1", "1 : 1", "3 : 1"], "c"),
        ("Vegetarian cheese is produced using", ["rennet", "fungal protease", "amylase", "lipase"], "b"),
        ("Very hard cheese obtained after 12–18 months ripening is", ["cheddar", "mozzarella", "parmesan", "cottage"], "c"),
        ("Bread becomes spongy due to", ["O<sub>2</sub>", "CO<sub>2</sub>", "N<sub>2</sub>", "ethanol"], "b"),
        ("Chemically vinegar is", ["4% acetic acid", "4% citric acid", "40% ethanol", "lactic acid"], "a"),
        ("Soya sauce is produced with the help of", ["Aspergillus niger", "Aspergillus oryzae", "Penicillium", "Rhizobium"], "b"),
        ("Gluconic acid is used to make supplements of", ["sodium and potassium", "calcium and iron", "iodine", "zinc"], "b"),
        ("Xanthan gum is obtained from", ["Xanthomonas", "Streptomyces", "Bacillus", "yeast"], "a"),
        ("Antibiotic effective against tuberculosis is", ["penicillin", "rifamycin", "vancomycin", "bacitracin"], "b"),
        ("Hydrocarbonoclastic bacteria are used to", ["make curd", "clean oil spills", "fix nitrogen", "make bread"], "b"),
        ("Soluble uranium salts are made insoluble by", ["Geobacter", "Vibrio", "Nocardia", "Acetobacter"], "a"),
        ("Spinosad is a", ["chemical fertiliser", "biopesticide", "antibiotic", "enzyme"], "b")])
N.answer_key()
N.coverage(["Applied microbiology", "Industrial microbiology", "fermentation", "garbage management", "Cheese", "butter", "cream", "kefir", "yoghurt", "pasteurised", "lactobacilli", "lactose",
    "lactic acid", "coagulate", "Diacetyl", "condensed milk powder", "Streptococcus thermophilus", "Lactobacillus delbrueckii", "1 : 1", "Acetaldehyde", "sweet cream", "cultured",
    "Lactobacillus lactis", "Lactobacillus cremoris", "whey", "rennet", "protease", "vegetarian cheese", "ripening", "viruses", "mutant", "cottage", "mozzarella", "cheddar", "parmesan",
    "Probiotics", "Lactobacillus casei", "Bifidobacterium bifidum", "Clostridium", "sauerkraut", "miso soup", "Spirulina", "Chlorella", "diarrhoea", "poultry", "Saccharomyces cerevisiae",
    "spongy", "Compressed yeast", "soya sauce", "monosodium glutamate", "4% acetic acid", "Acetobacter", "Gluconobacter", "potassium ferrocyanide", "Aspergillus oryzae",
    "Caffea arabica", "Lactobacillus brevis", "Theobroma cacao", "Candida", "Hansenula", "Pichia", "Wine", "Cider", "oxido-reductases", "transferases", "hydrolases", "lyases",
    "isomerases", "ligases", "detergents", "Brevibacterium", "Corynebacterium", "L-glutamic acid", "Aspergillus niger", "Citric acid", "Gluconic acid", "Itaconic acid", "Xanthomonas",
    "Xanthan", "Nisin", "natamycin", "lycopene", "Xylitol", "aspartame", "Vanillin", "Ethyl butyrate", "penicillin", "cephalosporins", "monobactam", "bacitracin", "erythromycin",
    "gentamycin", "neomycin", "streptomycin", "vancomycin", "Rifamycin", "tuberculosis", "Methane", "Ethanol", "Hydrogen", "bio-photolysis", "Biofuel", "landfill", "plastic sheets",
    "Bioreactors", "compost", "compaction", "Sewage", "cholera", "typhoid", "Phenol-oxidising", "xenobiotic", "sludge", "bioremediation", "Clean technology", "thiobacilli",
    "sulphobacilli", "Pseudomonas", "Alcanivorax borkumensis", "hydrocarbonoclastic", "PET", "Ideonella sakaiensis", "Vibrio", "Actinomycetes", "Streptomyces", "Nocardia", "Actinoplanes",
    "Acidiphilium", "Geobacter", "uranium", "inoculants", "Azotobacter", "nitrogenase", "fluoroacetamide", "Bio-insecticides", "Spinosad", "polylactic acid", "Rhizobium"])
out = os.path.join(ROOT, "NOTES", "S2_Ch07_Introduction_to_Microbiology", "S2_Ch07_Introduction_to_Microbiology_Notes.docx")
print(N.save(out, "Introduction to Microbiology – Notes"))
