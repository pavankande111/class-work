import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import tempfile
from qbank import Paper, ROOT
import figs
T = tempfile.mkdtemp()
figs.flow(f"{T}/dolly.png", ["Nucleus of udder cell\nof Finn Dorset sheep", "Enucleated ovum of\nScottish sheep", "(A) ______", "Dolly\n(clone)"],
          ["introduced into", "Embryo placed in uterus\nof Scottish sheep", "born as"], w=9.6, fs=8.8, bw=2.1, gap=1.5)
figs.flow(f"{T}/potato.png", ["Desired gene isolated\nfrom human pathogen", "Virus infects pieces\nof potato leaves", "(A) ______", "Raw potatoes\nconsumed"],
          ["gene transferred\nby virus", "regeneration", "(B) ______"], w=9.6, fs=8.8, bw=2.1, gap=1.5)

P = Paper("SCIENCE & TECHNOLOGY – II", "Cell Biology and Biotechnology")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("In adult human beings, stem cells are present in the ______.", ["red bone marrow", "liver", "lungs", "kidney"])
P.Q("Stem cell samples are preserved in vials kept in ______.", ["deep freezers", "liquid nitrogen", "ice boxes", "liquid oxygen"])
P.Q("The gene of the bacterium <i>Bacillus thuringiensis</i> is introduced in cotton to produce a toxin which is fatal to the ______.", ["bollworm", "earthworm", "honey bee", "silkworm"])
P.Q("Golden rice contains more amount of ______.", ["vitamin C", "beta carotene", "iron", "protein"])
P.Q("The sheep ‘Dolly’ was born by cloning in the year ______.", ["1976", "1986", "1996", "2006"])
P.Q("______ is used as a biofertilizer.", ["<i>Rhizobium</i>", "<i>Deinococcus</i>", "<i>Pseudomonas</i>", "<i>Vibrio</i>"])
P.Q("______ is known for the White revolution in India.", ["Dr Norman Borlaug", "Dr M. S. Swaminathan", "Dr Verghese Kurien", "Dr Anand Mohan Chakravarti"])
P.Q("DNA fingerprinting research is carried out at the Centre for DNA Fingerprinting and Diagnostics at ______.", ["Pune", "Hyderabad", "Bengaluru", "Nagpur"])

P.section("SECTION B: THEORY (1 MARK)")
P.sub("Find the odd man out:")
P.Q("<i>Rhizobium</i>, <i>Azotobacter</i>, <i>Nostoc</i>, <i>Pseudomonas</i> (biofertilizers)")
P.Q("Bt cotton, Bt brinjal, Golden rice, Interferon")
P.Q("Cord blood, Red bone marrow, Adipose connective tissue, Liver (sources of stem cells)")
P.sub("Complete the analogy:")
P.Q("Somatostatin : Dwarfism :: Factor VIII : ______")
P.Q("White revolution : Dairy :: Blue revolution : ______")
P.Q("<i>Pteris vitata</i> : Arsenic :: Indian mustard : ______")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Organs like liver, heart and eyes can be donated after death only.")
P.Q("Non-genetic biotechnology involves mutations in the genes of the cells.")
P.Q("Traditional vaccines were prepared with the help of killed or partially killed pathogens.")
P.sub("Match the pairs:")
P.Q("Match the items in Column A with those in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Dr Norman Borlaug", "a. White revolution"), ("2. Dr Verghese Kurien", "b. Green revolution"), ("3. Dr Anand Mohan Chakravarti", "c. Cloned sheep"), ("4. Dolly", "d. Use of oil-digesting bacteria for oil spills")])
P.sub("Name the following:")
P.Q("The property of stem cells to form all types of cells of the body.")
P.Q("The production of a replica of any cell, organ or entire organism.")
P.Q("The absorption or destruction of toxic chemicals and pollutants with the help of plants and microorganisms.")
P.Q("The technique in which the identity of a person is established with the help of the unique DNA sequence.")
P.sub("Observe the figure and answer:")
P.Q("Observe the following flow chart of the birth of Dolly.", keep=True); P.picture(f"{T}/dolly.png", 16.0)
P.parts(["(a) Name the stage A.", "(b) Whose characters does Dolly show — those of the Finn Dorset sheep or the Scottish sheep?", "(c) Which type of cloning is this?"])

P.section("SECTION C: THEORY & NUMERICALS (2 MARKS)")
for q in ["What are stem cells? Where are they present in the body of an adult human?",
          "Name the two types of stem cells depending on their source.",
          "How are stem cells preserved?",
          "Write any two uses of stem cells in regenerative therapy.",
          "What is organ donation? Which organs can be donated only after death?",
          "Which Act controls organ donation and transplantation in India? Why was it made?",
          "What is Bt cotton? How does it protect the cotton plant?",
          "What is Golden rice? Why is it important?",
          "What are biofertilizers? Name any two of them.",
          "What is bioremediation? Give one example.",
          "What is DNA fingerprinting? Write any two uses of it.",
          "Define cloning. Name its two types.",
          "Give scientific reasons: Insulin is now prepared with the help of bacteria.",
          "Give scientific reasons: Vaccines produced by biotechnology are safer than traditional vaccines.",
          "Give scientific reasons: Herbicide tolerant crop varieties are being developed.",
          "Give scientific reasons: Farmers are opting for organic farming."]: P.Q(q)
P.Q("Complete the following table of proteins produced by biotechnology.", keep=True)
P.table([("Protein", "Used against"), ("Insulin", "______"), ("Somatostatin", "______"), ("______", "Anaemia"), ("Interleukin", "______"), ("Interferon", "______")], widths=[8.5, 8.5])

P.section("SECTION D: THEORY & NUMERICALS (3 MARKS)")
for q in ["Explain embryonic stem cells and adult stem cells.",
          "Explain the uses of stem cells.",
          "Write a short note on organ and body donation.",
          "Write the main areas included in biotechnology.",
          "Write any three benefits of biotechnology in agriculture.",
          "Explain genetically modified crops with two examples.",
          "Explain therapeutic cloning and reproductive cloning.",
          "Explain the Green revolution, White revolution and Blue revolution in brief.",
          "Why are pesticides dangerous? Name any three pesticides and explain bio-magnification.",
          "Explain gene therapy with an example."]: P.Q(q)
P.Q("Observe the following flow chart of the production of an edible vaccine and answer the questions.", keep=True); P.picture(f"{T}/potato.png", 16.0)
P.parts(["(a) What is A?", "(b) What is B?", "(c) Name any one disease against which these potatoes give immunity."])
P.Q("Complete the following table of bioremediation.", keep=True)
P.table([("Agent", "Pollutant removed"), ("<i>Pseudomonas</i>", "______"), ("<i>Pteris vitata</i> (fern)", "______"), ("Sunflower", "______"), ("<i>Deinococcus radiodurans</i> (genetically modified)", "______")], widths=[9, 8])

P.section("SECTION E: LONG ANSWER (4 MARKS)")
for q in ["Explain the commercial applications of biotechnology in crop production and animal husbandry.",
          "Explain the applications of biotechnology in human health (vaccines, treatment, gene therapy and cloning).",
          "Explain the role of biotechnology in environment protection.",
          "Explain the types of fertilizers and the harmful effects of fertilizers and insecticides used in agriculture.",
          "Describe the development of biotechnology in India.",
          "Why are some of the organs in the human body most valuable? Explain the importance of organ donation.",
          "Write short notes on any two: (a) Organic farming  (b) Apiculture  (c) Cultivation of medicinal plants  (d) Fruit processing"]: P.Q(q)
print(P.save(os.path.join(ROOT, "Ch08_Cell_Biology_and_Biotechnology", "Ch08_Cell_Biology_and_Biotechnology_Question_Bank.docx"), "Cell Biology and Biotechnology – Question Bank"))
