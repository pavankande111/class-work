import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import tempfile
from qbank import Paper, ROOT
import figs
T = tempfile.mkdtemp()
figs.flow(f"{T}/chain.png", ["Paddy", "Grasshopper", "(A) ______", "(B) ______", "Eagle"], ["", "", "", ""], w=8.6, fs=10.5, bw=1.9, gap=1.0)

P = Paper("SCIENCE & TECHNOLOGY – II", "Environmental Management")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The basic functional unit used to study ecology is the ______.", ["population", "ecosystem", "community", "species"])
P.Q("The science that deals with the study of interactions between biotic and abiotic factors of the environment is called ______.", ["ecology", "anatomy", "taxonomy", "genetics"])
P.Q("The United Nations Environment Programme (UNEP) was established in the year ______.", ["1962", "1972", "1982", "1992"])
P.Q("______ is the world’s largest organization engaged in environmental activities.", ["WWF", "IUCN", "Greenpeace", "IPCC"])
P.Q("Tiger and lion are categorised as ______ species.", ["endangered", "rare", "vulnerable", "indeterminate"])
P.Q("The ‘Red List’ of endangered species is prepared by the ______.", ["WWF", "IUCN", "UNEP", "IPCC"])
P.Q("The Environmental (Protection) Act was enacted in the year ______.", ["1972", "1980", "1986", "2010"])
P.Q("World Biodiversity Day is observed on ______.", ["5 June", "22 April", "22 May", "16 September"])

P.section("SECTION B: THEORY (1 MARK)")
P.sub("Find the odd man out:")
P.Q("Genetic diversity, Species diversity, Ecosystem diversity, Radioactive pollution")
P.Q("Forest (Conservation) Act, Environmental (Protection) Act, Wildlife Protection Act, World Biodiversity Day")
P.Q("UNEP, IUCN, WWF, Bombay Natural History Society")
P.sub("Complete the analogy:")
P.Q("Natural factor : Earthquake :: Man-made factor : ______")
P.Q("Endangered species : Lion-tailed monkey :: Vulnerable species : ______")
P.Q("Forest (Conservation) Act : 1980 :: Wildlife Protection Act : ______")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("A small pond is an ecosystem.")
P.Q("Sacred groves are conserved by the forest department of the government.")
P.Q("The pink pages of the Red List contain the names of species which were earlier endangered but are now safe.")
P.sub("Match the pairs:")
P.Q("Match the items in Column A with those in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Jadav Molai Payeng", "a. Established in 2010"), ("2. 22 May", "b. Indeterminate species"),
         ("3. Giant squirrel (Shekru)", "c. Molai Jungle"), ("4. National Green Tribunal", "d. World Biodiversity Day")])
P.sub("Name the following:")
P.Q("The richness of living organisms due to the variety of organisms, ecosystems and genetic variations within a species.")
P.Q("The forest conserved in the name of God and considered to be sacred.")
P.Q("The organisms which appear to be endangered, but about which there is no definite information because of their behavioural habits like shyness.")
P.Q("The factors affecting living organisms in any possible way, collectively.")
P.sub("Observe the figure and answer:")
P.Q("Observe the following food chain of a paddy field.", keep=True); P.picture(f"{T}/chain.png", 15.0)
P.parts(["(a) Name the organisms A and B.", "(b) Which organism in this chain is the producer?", "(c) What will happen to the grasshopper population if the frogs decline suddenly?"])

P.section("SECTION C: THEORY & NUMERICALS (2 MARKS)")
for q in ["What is environment? Write its two main types.",
          "What is ecology? Which is the basic functional unit used to study it?",
          "Define environmental pollution.",
          "Write the three levels of biodiversity.",
          "What are sacred groves? Why are they well protected?",
          "Write any two ways of conserving biodiversity.",
          "Write any two provisions of the Wildlife Protection Act, 1972.",
          "What is the purpose of the Environmental (Protection) Act, 1986?",
          "Give scientific reasons: Awareness through education is necessary for environmental conservation.",
          "Give scientific reasons: Decomposers are important for the environment.",
          "Write any two effects of radioactive pollution.",
          "Who is Jadav Molai Payeng? What is ‘Molai Jungle’?"]: P.Q(q)
P.Q("Complete the following table of threatened species.", keep=True)
P.table([("Category", "Meaning", "Example"),
         ("Endangered species", "Number declined or habitat shrunk so much that they may become extinct in the near future", "______"),
         ("Rare species", "______", "Red panda, Musk deer"),
         ("Vulnerable species", "Number extremely less and continues to decline", "______"),
         ("Indeterminate species", "______", "Giant squirrel (Shekru)")], widths=[4.0, 8.5, 4.5])

P.section("SECTION D: THEORY & NUMERICALS (3 MARKS)")
for q in ["Explain the statement: ‘We have got this Earth planet on lease from our future generations and not as an ancestral property from our ancestors.’",
          "Explain the types of biodiversity with examples.",
          "Write the classification of threatened species with one example of each.",
          "What is the Red List? Who prepares it? What do its pink pages and green pages contain?",
          "How can biodiversity be conserved? (any three points)",
          "Write the names of the three endangered heritage places of the country and one reason for the threat to each.",
          "Reorganize the following food chain and describe the ecosystem to which it belongs: Grasshopper – Snake – Paddy field – Eagle – Frog."]: P.Q(q)
P.Q("Complete the following table of laws related to environmental conservation.", keep=True)
P.table([("Law", "Provision / purpose"), ("Forest (Conservation) Act, 1980", "______"), ("Environmental (Protection) Act, 1986", "______"),
         ("Wildlife Protection Act, 1972 (clause 49 A, 49 B, 49 C)", "______")], widths=[7.5, 9.5])

P.section("SECTION E: LONG ANSWER (4 MARKS)")
for q in ["How will you justify that overcoming pollution is a powerful way of environmental management?",
          "Explain the factors affecting the environment.",
          "Which are the reasons for endangering many species of plants and animals? How can we save them?",
          "What do we learn from the story of Jadav Molai Payeng? Explain.",
          "Why do human beings have an important place in the environment? Explain environmental conservation as a social responsibility.",
          "Write short notes on any two: (a) Environmental conservation  (b) Chipko movement  (c) Sacred groves  (d) Biodiversity hotspots"]: P.Q(q)
print(P.save(os.path.join(ROOT, "Ch04_Environmental_Management", "Ch04_Environmental_Management_Question_Bank.docx"), "Environmental Management – Question Bank"))
