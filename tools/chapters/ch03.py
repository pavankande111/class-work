import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import tempfile
from qbank import Paper, ROOT
import figs
T = tempfile.mkdtemp()
figs.flow(f"{T}/zygote.png", ["Sperm + Ovum", "Zygote", "Embryo"], ["(a) ________", "(b) ________"], w=7.2)
figs.flow(f"{T}/male.png", ["Seminiferous\ntubules", "Rete testis", "(A) ______", "Epididymis", "(B) ______", "Ejaculatory\nduct"],
          ["", "", "", "", ""], w=9.6, fs=8.5, bw=1.9, gap=0.9)

P = Paper("SCIENCE & TECHNOLOGY – II", "Life Processes in Living Organisms Part 2")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("<i>Paramecium</i> reproduces asexually by ______.", ["simple binary fission", "transverse binary fission", "longitudinal binary fission", "multiple fission"])
P.Q("Asexual reproduction by budding occurs in ______.", ["<i>Spirogyra</i>", "<i>Planaria</i>", "Yeast", "<i>Mucor</i>"])
P.Q("<i>Mucor</i> reproduces asexually by ______.", ["spore formation", "fragmentation", "regeneration", "budding"])
P.Q("In double fertilization, the second male gamete unites with the two polar nuclei to form ______.", ["zygote", "endosperm", "embryo", "ovule"])
P.Q("The sperms produced by a human male are of ______ type(s).", ["(22 + X) only", "(22 + Y) only", "(22 + X) or (22 + Y)", "(44 + XY)"])
P.Q("The release of an oocyte from the ovary (ovulation) occurs under the effect of ______.", ["FSH", "LH", "estrogen", "progesterone"])
P.Q("The corpus luteum secretes ______.", ["FSH", "LH", "progesterone", "testosterone"])
P.Q("Menopause occurs at the age of approximately ______.", ["20 – 25 years", "30 – 35 years", "45 – 50 years", "60 – 65 years"])

P.section("SECTION B: THEORY (1 MARK)")
P.sub("Find the odd man out:")
P.Q("<i>Amoeba</i>, <i>Paramecium</i>, <i>Euglena</i>, <i>Spirogyra</i>")
P.Q("Seminal vesicle, Prostate gland, Cowper’s gland, Ovary")
P.Q("Anther, Filament, Pollen grain, Stigma")
P.sub("Complete the analogy:")
P.Q("<i>Amoeba</i> : Binary fission :: <i>Hydra</i> : ______")
P.Q("Androecium : Stamen :: Gynoecium : ______")
P.Q("Sperms : Testes :: Oocytes : ______")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("In asexual reproduction, the new organism is genetically similar to the parent.")
P.Q("Gametes are formed by mitosis.")
P.Q("Monozygotic twins are genetically different from each other.")
P.sub("Match the pairs:")
P.Q("Match the organisms in Column A with the type of reproduction in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. <i>Planaria</i>", "a. Budding"), ("2. <i>Hydra</i>", "b. Spore formation"), ("3. <i>Bryophyllum</i>", "c. Regeneration"), ("4. <i>Mucor</i>", "d. Vegetative propagation by buds on the leaf margin")])
P.sub("Name the following:")
P.Q("The transfer of pollen grains from the anther to the stigma.")
P.Q("The protective covering formed around <i>Amoeba</i> under adverse conditions.")
P.Q("The stoppage of the functioning of the female reproductive system.")
P.Q("Excessive growth of population within a short duration.")
P.sub("Observe the figure and answer:")
P.Q("Observe the following path of sperms in the human male reproductive system.", keep=True); P.picture(f"{T}/male.png", 16.0)
P.parts(["(a) Name the parts A and B.", "(b) In which organ are sperms produced?", "(c) Name the duct that carries the sperms out of the body after the ejaculatory duct."])

P.section("SECTION C: THEORY & NUMERICALS (2 MARKS)")
for q in ["Distinguish between asexual reproduction and sexual reproduction (any two points).",
          "Distinguish between monozygotic twins and dizygotic twins (any two points).",
          "Distinguish between self-pollination and cross-pollination.",
          "Explain simple binary fission with the example of <i>Amoeba</i>.",
          "What is fragmentation? Give two examples.",
          "What is regeneration? Give one example.",
          "Define: (a) Pollination  (b) Fertilization.",
          "Give scientific reasons: Fructose is present in semen.",
          "Give scientific reasons: The man is responsible for the gender of the child.",
          "Give scientific reasons: Children born from oocytes released near menopause may have abnormalities like Down’s syndrome.",
          "Name any two sexually transmitted diseases and write one symptom of each."]: P.Q(q)
P.Q("Complete the following flow chart by writing the names of the processes (a) and (b).", keep=True); P.picture(f"{T}/zygote.png", 11.5)
P.Q("Complete the following table related to the menstrual cycle.", keep=True)
P.table([("Hormone", "Secreted by", "Function"), ("FSH", "______", "Development of follicle in the ovary"), ("Estrogen", "Developing follicle", "______"),
         ("LH", "Pituitary gland", "______"), ("Progesterone", "______", "Endometrial glands start secreting")], widths=[3.5, 4.5, 9])

P.section("SECTION D: THEORY & NUMERICALS (3 MARKS)")
for q in ["Explain asexual reproduction by budding with the examples of yeast and <i>Hydra</i>.",
          "Explain multiple fission in <i>Amoeba</i>.",
          "Explain double fertilization in angiosperms.",
          "Write the names of the four whorls of a flower and state the function of each.",
          "Explain the concept of IVF and surrogacy.",
          "Explain the concept of a sperm bank.",
          "What is population explosion? Write any two problems caused by it and the solution to it."]: P.Q(q)
P.Q("Observe the following table of sex determination in human beings and answer the questions.", keep=True)
P.table([("Parent", "Gametes produced", "Chromosomes of the zygote", "Child"),
         ("Man (44 + XY)", "Sperms: (22 + X) or (22 + ___)", "(22 + X) sperm + (22 + X) oocyte = ______", "______"),
         ("Woman (44 + XX)", "Oocytes: (22 + ___)", "(22 + Y) sperm + (22 + X) oocyte = ______", "______")], widths=[3.3, 4.6, 5.7, 3.3])
P.parts(["(a) Complete the table.", "(b) Which parent decides the gender of the child? Give a reason.", "(c) Which cell division produces the gametes?"])
P.Q("Observe the following census data of India and answer the questions.", keep=True)
P.table([("Year", "Population", "Year", "Population"), ("1901", "238396327", "1951", "358142161"), ("1911", "252093390", "1961", "439234771"),
         ("1921", "251321213", "1971", "548159652"), ("1931", "278977238", "1981", "683329097"), ("1941", "318660580", "1991", "846421039"), ("", "", "2001", "1028610328"), ("", "", "2011", "1210854977")], widths=[2.5, 5.5, 2.5, 5.5])
P.parts(["(a) In which decade did the population of India decrease?", "(b) What was the population in 1951 and in 2011?", "(c) Which solution is suggested to control the problems caused by this growth?"])

P.section("SECTION E: LONG ANSWER (4 MARKS)")
for q in ["Describe the human male reproductive system.",
          "Describe the human female reproductive system.",
          "What is the menstrual cycle? Describe it in brief.",
          "Explain asexual reproduction in unicellular and multicellular organisms with examples.",
          "Explain sexual reproduction in plants.",
          "Modern techniques like surrogate mother, sperm bank and IVF help human beings. Justify this statement.",
          "Which precautions will you follow to maintain reproductive health?"]: P.Q(q)
print(P.save(os.path.join(ROOT, "Ch03_Life_Processes_Part2", "Ch03_Life_Processes_Part2_Question_Bank.docx"), "Life Processes in Living Organisms Part 2 – Question Bank"))
