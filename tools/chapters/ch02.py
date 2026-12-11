import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import tempfile, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch
from qbank import Paper, ROOT
import figs
T = tempfile.mkdtemp(); plt.rcParams["font.family"] = ["Liberation Serif", "DejaVu Serif"]

# Figure 1: aerobic respiration flow chart (steps A, B, C to be named)
figs.flow(f"{T}/flow.png", ["Glucose", "Pyruvic acid", "Acetyl-CoA", "NADH₂,\nFADH₂", "ATP + H₂O"],
          ["A", "", "B", "C"], w=8.4, fs=10.5)

# Figure 2: ATP -> ADP (parts A, B, C to be named)
fig, ax = plt.subplots(figsize=(7.4, 2.7), dpi=200); ax.set_xlim(0, 15); ax.set_ylim(0, 5.4); ax.axis("off")
def blk(x, y, w, t, fc, fs=11):
    ax.add_patch(Rectangle((x, y), w, 1.1, fc=fc, ec="#333", lw=1.2)); ax.text(x + w / 2, y + .55, t, ha="center", va="center", fontsize=fs, fontweight="bold")
def mol(y0, nphos, lab):
    ax.text(0.0, y0 + .55, lab, fontsize=12, fontweight="bold", va="center")
    blk(1.6, y0, 2.4, "A", "#F4B183"); blk(4.0, y0, 1.8, "B", "#9DC3E6")
    for i in range(nphos):
        x = 5.8 + i * 1.7; blk(x, y0, 1.5, "C", "#A9D18E")
        if i >= 1: ax.text(x - 0.1, y0 + 1.35, "~", ha="center", fontsize=18, color="#C00000", fontweight="bold")
mol(3.5, 3, "ATP"); mol(0.4, 2, "ADP")
ax.add_patch(FancyArrowPatch((8.3, 3.35), (8.3, 1.65), arrowstyle="-|>", mutation_scale=16, lw=1.5, color="#333"))
ax.text(8.6, 2.5, "Energy released", fontsize=10.5, style="italic", va="center")
ax.text(11.6, 1.0, "+  inorganic phosphate (P)", fontsize=10.5, va="center")
ax.text(14.9, 5.15, "~ = high-energy bond", fontsize=9.5, ha="right", color="#C00000")
fig.savefig(f"{T}/atp.png", bbox_inches="tight", pad_inches=0.05); plt.close(fig)

P = Paper("SCIENCE & TECHNOLOGY – II", "Life Processes in Living Organisms Part 1")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("In the electron transfer chain reaction, ______ molecules of ATP are obtained from each NADH₂ molecule.", ["1", "2", "3", "4"])
P.Q("The process of glycolysis occurs in the ______.", ["mitochondria", "cytoplasm", "nucleus", "ribosome"])
P.Q("The tricarboxylic acid cycle takes place in the ______.", ["cytoplasm", "nucleus", "mitochondria", "Golgi body"])
P.Q("The amount of energy obtained from one gram of lipids is ______.", ["2 Kcal", "4 Kcal", "7 Kcal", "9 Kcal"])
P.Q("Which of the following vitamins are fat-soluble?", ["A, D, E and K", "B and C", "A, B and C", "C, D and E"])
P.Q("During exercise, the muscle cells accumulate ______ due to anaerobic respiration.", ["alcohol", "lactic acid", "acetic acid", "glycogen"])
P.Q("In mitosis, all chromosomes are arranged on the equatorial plane in the ______.", ["prophase", "metaphase", "anaphase", "telophase"])
P.Q("Genetic recombination (crossing over) occurs in the ______ of meiosis.", ["metaphase I", "anaphase II", "prophase I", "telophase II"])

P.section("SECTION B: THEORY (1 MARK)")
P.sub("Find the odd man out:")
P.Q("Glycolysis, Krebs cycle, Electron transfer chain, Fermentation")
P.Q("Vitamin A, Vitamin D, Vitamin C, Vitamin K")
P.Q("Prophase, Metaphase, Anaphase, Cytokinesis")
P.sub("Complete the analogy:")
P.Q("Glycolysis : Cytoplasm :: Krebs cycle : ______")
P.Q("Carbohydrates : 4 Kcal :: Lipids : ______")
P.Q("Mitosis : Somatic cells :: Meiosis : ______")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Glycolysis is also called the Krebs cycle.")
P.Q("ATP is called the energy currency of the cell.")
P.Q("In plant cells, cytokinesis is completed by the formation of a notch at the equatorial plane.")
P.sub("Match the pairs:")
P.Q("Match the items in Column A with those in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Sir Hans Krebs", "a. Glycolysis (EMP pathway)"), ("2. Embden, Meyerhof and Parnas", "b. Tricarboxylic acid cycle"),
         ("3. Riboflavin (Vitamin B<sub>2</sub>)", "c. Necessary for production of FADH<sub>2</sub>"), ("4. RUBISCO", "d. Most abundant protein in nature")])
P.sub("Name the following:")
P.Q("The step-by-step oxidation of glucose in cells to obtain energy in the form of ATP.")
P.Q("The cell organelle in which the electron transfer chain reaction is carried out.")
P.Q("The process in which pyruvic acid is converted into alcohol or organic acids with the help of enzymes.")
P.Q("The form in which excess carbohydrates are stored in the liver and muscles.")
P.sub("Observe the figure and answer:")
P.Q("Observe the following figure of ATP and ADP.", keep=True); P.picture(f"{T}/atp.png", 12.5)
P.parts(["(a) Name the parts A, B and C.", "(b) What is released when ATP is converted into ADP?", "(c) Which bonds of ATP store more energy?"])

P.section("SECTION C: THEORY & NUMERICALS (2 MARKS)")
for q in ["Distinguish between aerobic respiration and anaerobic respiration (any two points).",
          "Distinguish between mitosis and meiosis (any two points).",
          "Define: (a) Nutrients  (b) Cellular respiration.",
          "Give scientific reasons: Oxygen is necessary for complete oxidation of glucose.",
          "Give scientific reasons: Fibres are one of the important nutrients.",
          "Give scientific reasons: Sometimes higher plants and animals also perform anaerobic respiration.",
          "Give scientific reasons: Glycolysis is also called the EMP pathway.",
          "Why is ATP called the ‘energy currency’ of the cell?",
          "Write the places where the excess carbohydrates and the excess lipids are stored in the body.",
          "Arrange the following stages of karyokinesis in the correct sequence: Anaphase, Prophase, Telophase, Metaphase."]: P.Q(q)
P.Q("Complete the following table.", keep=True)
P.table([("Nutrient", "Energy per gram", "Storage in the body"), ("Carbohydrates", "______", "Glycogen in ______ and muscles"),
         ("Lipids", "______", "______ connective tissue"), ("Proteins", "4 Kcal", "Excess amino acids are not stored")], widths=[4.5, 4.5, 8])

P.section("SECTION D: THEORY & NUMERICALS (3 MARKS)")
for q in ["Explain the process of glycolysis.",
          "Explain the tricarboxylic acid (Krebs) cycle in brief.",
          "Explain the electron transfer chain reaction.",
          "Distinguish between glycolysis and the TCA cycle (any three points).",
          "How is energy obtained from lipids and proteins when the carbohydrates in the body are insufficient?",
          "Explain the structure of ATP and how energy is obtained from it.",
          "Explain the importance of mitosis."]: P.Q(q)
P.Q("Observe the following flow chart of aerobic respiration and answer the questions.", keep=True); P.picture(f"{T}/flow.png", 15.0)
P.parts(["(a) Name the steps A, B and C.", "(b) Where does step C take place?", "(c) Which gas is released when pyruvic acid is converted into acetyl-CoA?"])

P.section("SECTION E: LONG ANSWER (4 MARKS)")
for q in ["Explain the stages of karyokinesis in mitosis.",
          "Explain the process of meiosis.",
          "How is energy produced from the oxidation of carbohydrates, fats and proteins?",
          "Explain the importance of proteins and lipids in the body with suitable examples.",
          "Explain anaerobic respiration in microorganisms and in muscle cells."]: P.Q(q)
print(P.save(os.path.join(ROOT, "Ch02_Life_Processes_Part1", "Ch02_Life_Processes_Part1_Question_Bank.docx"), "Life Processes in Living Organisms Part 1 – Question Bank"))
