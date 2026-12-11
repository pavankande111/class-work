import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import tempfile
from qbank import Paper, ROOT
import figs
T = tempfile.mkdtemp()
figs.flow(f"{T}/biofuel.png", ["Biomass", "Cellulose", "(A) ______", "Biofuel"], ["Harvesting,\nthreshing", "Conversion\nto glucose", "(B) ______"], w=8.6, fs=10, bw=1.9, gap=1.7)
figs.flow(f"{T}/dairy.png", ["Milk", "Milk free of\nunwanted microbes", "Lactic acid +\nflavour compounds", "Yoghurt / Cheese /\nCream"],
          ["(A) ______", "Fermentation by\n(B) ______", "Coagulation of\nmilk proteins"], w=9.2, fs=9, bw=2.0, gap=1.5)

P = Paper("SCIENCE & TECHNOLOGY – II", "Introduction to Microbiology")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("During the fermentation of milk by lactobacilli, the lactose sugar of the milk is converted into ______.", ["acetic acid", "lactic acid", "citric acid", "alcohol"])
P.Q("The dough rises during the preparation of bread due to the ______ released by yeast.", ["oxygen", "carbon dioxide", "nitrogen", "hydrogen"])
P.Q("Chemically, vinegar is 4% ______.", ["lactic acid", "citric acid", "acetic acid", "gluconic acid"])
P.Q("Soya sauce is produced by the fermentation of soyabean and flour with the help of the fungus ______.", ["<i>Aspergillus oryzae</i>", "<i>Aspergillus niger</i>", "<i>Acetobacter</i>", "<i>Streptomyces</i>"])
P.Q("Citric acid is produced commercially with the help of ______.", ["<i>Aspergillus niger</i>", "<i>Lactobacillus delbrueckii</i>", "<i>Xanthomonas</i>", "<i>Geobacter</i>"])
P.Q("______ gas is considered to be the fuel of the future.", ["Methane", "Hydrogen", "Ethanol", "Acetylene"])
P.Q("Hydrocarbonoclastic bacteria are used for cleaning ______.", ["sewage", "oil spills", "acid rain", "plastic waste"])
P.Q("<i>Geobacter</i> converts the water-soluble salts of ______ into insoluble salts.", ["sulphur", "uranium", "iron", "copper"])

P.section("SECTION B: THEORY (1 MARK)")
P.sub("Find the odd man out:")
P.Q("Yoghurt, Butter, Cheese, Vinegar")
P.Q("<i>Saccharomyces cerevisiae</i>, <i>Aspergillus oryzae</i>, <i>Acetobacter</i>, <i>Aspergillus niger</i>")
P.Q("Methane, Ethanol, Hydrogen, Penicillin")
P.sub("Complete the analogy:")
P.Q("Soya sauce : <i>Aspergillus oryzae</i> :: Bread : ______")
P.Q("Ethanol : <i>Saccharomyces</i> :: Citric acid : ______")
P.Q("Probiotics : <i>Lactobacillus</i> :: Hydrocarbonoclastic bacteria : ______")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Milk is pasteurized at the beginning to destroy the unwanted microbes in the production of yoghurt, cheese and cream.")
P.Q("Microbial enzymes are active only at high temperature and high pressure.")
P.Q("Rifamycin is effective against tuberculosis.")
P.sub("Match the pairs:")
P.Q("Match the substances in Column A with their roles in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Xylitol", "a. Microbial restrictor"), ("2. Citric acid", "b. To impart acidity"), ("3. Lycopene", "c. Artificial sweetener"), ("4. Nycin", "d. Edible colour (pigment)")])
P.sub("Name the following:")
P.Q("The branch of science related to the commercial use of microbes, including economic, social and environmental processes and products.")
P.Q("The milk products which contain active bacteria that maintain the balance of intestinal microorganisms.")
P.Q("The enzyme obtained from the alimentary canal of cattle that was traditionally used in cheese production.")
P.Q("The bacteria which decompose hydrocarbons in oil spills.")
P.sub("Observe the figure and answer:")
P.Q("Observe the following flow chart of biofuel production.", keep=True); P.picture(f"{T}/biofuel.png", 15.0)
P.parts(["(a) Name the substance A.", "(b) Name the process B.", "(c) Name one liquid biofuel."])

P.section("SECTION C: THEORY & NUMERICALS (2 MARKS)")
for q in ["What is applied microbiology?",
          "What is industrial microbiology? Write any two of its main features.",
          "What are probiotics? Give any two examples of probiotic products.",
          "Name any two microbes used for the production of yoghurt and state the role of each.",
          "Write the names of the enzymes used traditionally and at present for the production of cheese.",
          "Give scientific reasons: Use of mutant strains of bacteria has increased in industrial microbiology.",
          "Give scientific reasons: Enzymes obtained by microbial processes are mixed with detergents.",
          "Give scientific reasons: Microbial enzymes are used instead of chemical catalysts in the chemical industry.",
          "Give scientific reasons: Bread becomes spongy.",
          "Give scientific reasons: Strict cleanliness and sterilization are essential in the industrial production of milk products.",
          "Name any two fuels that can be obtained by microbial processes.",
          "Why is it necessary to ban the use of plastic bags?"]: P.Q(q)
P.Q("Complete the following table.", keep=True)
P.table([("Microbe", "Product / role"), ("<i>Saccharomyces cerevisiae</i>", "______"), ("<i>Acetobacter</i>", "______"), ("______", "Citric acid"), ("<i>Azotobacter</i>", "______")], widths=[8, 9])
P.Q("Complete the following table of beverages.", keep=True)
P.table([("Fruit", "Microbe used", "Role of microbe", "Beverage"), ("<i>Coffea arabica</i>", "<i>Lactobacillus brevis</i>", "Separating seeds from fruit", "______"),
         ("Grapes", "______", "Fermentation of juice", "Wine"), ("Apple", "<i>Saccharomyces cerevisiae</i>", "______", "______")], widths=[3.5, 5, 5, 3.5])

P.section("SECTION D: THEORY & NUMERICALS (3 MARKS)")
for q in ["Explain the production of yoghurt.",
          "Explain the industrial production of cheese.",
          "Explain the process of vinegar production.",
          "Explain how bread is produced with the help of baker’s yeast. Why are such products nutritive?",
          "Explain any three advantages of microbial enzymes.",
          "Explain the role of microbes in sewage management.",
          "Explain how microbes are used to clean oil spills in rivers and oceans.",
          "Explain the importance of bio-pesticides in organic farming.",
          "How can soil polluted by acid rain be made fertile again with the help of microbes?",
          "What are the reasons for the increasing popularity of probiotic products?"]: P.Q(q)
P.Q("Observe the following flow chart of the production of yoghurt/cheese and answer the questions.", keep=True); P.picture(f"{T}/dairy.png", 16.0)
P.parts(["(a) What is A?", "(b) Name the microbes B used for fermentation.", "(c) What is the role of lactic acid?"])
P.Q("Complete the following table of substances obtained by microbial processing.", keep=True)
P.table([("Substance", "Role"), ("Citric, malic and lactic acid", "______"), ("Glutamic acid, lysine, tryptophan", "______"), ("Vanillin, ethyl butyrate", "______"),
         ("Xylitol, aspartame", "______"), ("Beta carotene, lycopene", "______"), ("Polysaccharides, glycolipids", "______")], widths=[8.5, 8.5])

P.section("SECTION E: LONG ANSWER (4 MARKS)")
for q in ["Describe the modern landfill method of disposing of degradable waste with the help of microbes.",
          "Explain the role of microbes in clean technology with any four examples.",
          "Explain the role of microbes in farming (microbial inoculants and bio-insecticides).",
          "Why have probiotics gained importance in recent days? Explain.",
          "Which precautions are necessary for the proper decomposition of domestic waste? Write the role of microbes in compost production.",
          "What are the benefits of using ethanol and other microbial fuels? Explain the fuels obtained by microbial processes."]: P.Q(q)
print(P.save(os.path.join(ROOT, "Ch07_Introduction_to_Microbiology", "Ch07_Introduction_to_Microbiology_Question_Bank.docx"), "Introduction to Microbiology – Question Bank"))
