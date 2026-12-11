import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import tempfile, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch
from qbank import Paper, ROOT
import figs
T = tempfile.mkdtemp(); plt.rcParams["font.family"] = ["Liberation Serif", "DejaVu Serif"]

# --- figures ---
figs.flow(f"{T}/flow.png", ["DNA", "mRNA", "Protein"], ["(a) ________", "(b) ________"], w=7.2)
fig, ax = plt.subplots(figsize=(6.2, 2.6), dpi=200); ax.set_xlim(0, 11.2); ax.set_ylim(0, 4.6); ax.axis("off")
col = {"A": "#F4B183", "T": "#FFD966", "G": "#A9D18E", "C": "#9DC3E6"}
def strip(y, seq, label):
    ax.text(0.0, y + 0.45, label, fontsize=11, fontweight="bold", va="center")
    for i, b in enumerate(seq):
        x = 2.6 + i * 0.95; ax.add_patch(Rectangle((x, y), 0.8, 0.9, fc=col[b], ec="#333", lw=1.1))
        ax.text(x + 0.4, y + 0.45, b, ha="center", va="center", fontsize=13, fontweight="bold")
        if y > 2: ax.text(x + 0.4, y + 1.08, str(i + 1), ha="center", fontsize=8.5, color="#555")
    ax.add_patch(Rectangle((2.6, y - 0.14), len(seq) * 0.95 - 0.15, 0.12, fc="#5B9BD5", ec="none"))
strip(3.0, "ATGCCATGA", "Original gene"); strip(0.5, "ATGCGATGA", "Changed gene")
ax.add_patch(FancyArrowPatch((7.0, 2.85), (7.0, 1.65), arrowstyle="-|>", mutation_scale=18, lw=1.6, color="#333"))
fig.savefig(f"{T}/mut.png", bbox_inches="tight", pad_inches=0.05); plt.close(fig)
fig, ax = plt.subplots(figsize=(6.4, 3.6), dpi=200); ax.set_xlim(0, 10); ax.set_ylim(0, 6.2); ax.axis("off")
for name, c, y in [("Invertebrates", "#8C8C99", 0.3), ("Amphibia, Pisces", "#9C8F7A", 1.7), ("Reptiles", "#A0825A", 3.1), ("Aves, Mammals", "#B79A6E", 4.5)]:
    ax.add_patch(Rectangle((2.6, y), 4.2, 1.3, fc=c, ec="#333", lw=1.2))
    ax.text(4.7, y + 0.65, name, ha="center", va="center", fontsize=12, fontweight="bold", color="white" if name in ("Invertebrates", "Amphibia, Pisces") else "black")
for y0, y1, lab in [(4.5, 5.8, "A"), (3.1, 4.4, "B"), (0.3, 3.0, "C")]:
    ax.plot([7.1, 7.3, 7.3, 7.1], [y0, y0, y1, y1], color="#222", lw=1.5); ax.text(7.55, (y0 + y1) / 2, lab, fontsize=13, fontweight="bold", va="center")
ax.text(4.7, 6.0, "Sedimentary rock layers (oldest at the bottom)", ha="center", fontsize=11, style="italic")
fig.savefig(f"{T}/strata.png", bbox_inches="tight", pad_inches=0.05); plt.close(fig)

# --- paper ---
P = Paper("SCIENCE & TECHNOLOGY – II", "Heredity and Evolution")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The transfer of information from DNA to mRNA is called ______.", ["translation", "transcription", "translocation", "mutation"])
P.Q("Which of the following nitrogenous bases is <b>not</b> present in mRNA?", ["Adenine", "Guanine", "Thymine", "Uracil"])
P.Q("Which of the following is a vestigial organ of the human body?", ["Heart", "Coccyx", "Kidney", "Spleen"])
P.Q("Charles Darwin published his theory of natural selection in the book titled ______.", ["Origin of Life", "Origin of Species", "Radio Carbon", "Central Dogma"])
P.Q("The method developed by Willard Libby for determining the age of fossils is called ______.", ["chromatography", "carbon dating", "DNA fingerprinting", "karyotyping"])
P.Q("<i>Peripatus</i> is a connecting link between ______.", ["Pisces and Amphibia", "Reptiles and Mammals", "Annelida and Arthropoda", "Reptiles and Birds"])
P.Q("The code for each amino acid consists of ______ nucleotides.", ["one", "two", "three", "four"])
P.Q("The movement of the ribosome along mRNA by the distance of one triplet codon is called ______.", ["transcription", "translation", "mutation", "translocation"])
P.section("SECTION B: THEORY (1 MARK)")
P.sub("Find the odd man out:")
P.Q("Appendix, Wisdom teeth, Coccyx, Heart"); P.Q("<i>Peripatus</i>, Duck-billed platypus, Lungfish, Giraffe"); P.Q("Adenine, Thymine, Uracil, Guanine (nitrogenous bases of DNA)")
P.sub("Complete the analogy:")
P.Q("<i>Origin of Species</i> : Darwin :: Use and disuse of organs : ______"); P.Q("DNA : Transcription :: mRNA : ______"); P.Q("Carbon dating : Willard Libby :: Mutational theory : ______")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Thymine is present in RNA in place of uracil."); P.Q("According to Lamarck, the characters acquired by an organism are transferred to the next generation.")
P.Q("Duck-billed platypus lays eggs like reptiles, but it also has mammary glands and hair.")
P.sub("Match the pairs:")
P.Q("Match the scientists in Column A with their work in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Hugo de Vries", "a. Triplet codons for amino acids"), ("2. Willard Libby", "b. Principle of use and disuse of organs"),
         ("3. Har Gobind Khorana", "c. Mutational theory"), ("4. Jean-Baptiste Lamarck", "d. Carbon dating")])
P.sub("Name the following:")
P.Q("The process in which the message on mRNA is converted into a chain of amino acids with the help of tRNA."); P.Q("Degenerated or underdeveloped, useless organs of an organism.")
P.Q("A sudden change in the nucleotide sequence of a gene."); P.Q("Organisms that show the characters of two different groups of animals.")
P.sub("Observe the figure and answer:")
P.Q("Observe the following figure of a gene.", keep=True); P.picture(f"{T}/mut.png", 9.5)
P.parts(["(a) Which change has occurred in the gene?", "(b) At which position (number) has the nucleotide changed, and what is the change?", "(c) Name one genetic disorder caused by such a change."])
P.section("SECTION C: THEORY & NUMERICALS (2 MARKS)")
for q in ["Distinguish between transcription and translation.", "Define vestigial organs. Write the names of any two vestigial organs in the human body.",
          "What is speciation? Name any two factors which lead to speciation.", "Write any two objections raised against Darwin’s theory of natural selection.",
          "Give scientific reasons: <i>Peripatus</i> is called a connecting link.", "Give scientific reasons: The appendix is a vestigial organ in humans but it is functional in ruminants.",
          "Give scientific reasons: Lamarck’s theory of inheritance of acquired characters was rejected.", "Who is Dr Har Gobind Khorana? Write his contribution to the study of heredity.",
          "Write a short note on mutation."]: P.Q(q)
P.Q("Complete the following flow chart by writing the names of the processes (a) and (b).", keep=True); P.picture(f"{T}/flow.png", 11.5)
P.section("SECTION D: THEORY & NUMERICALS (3 MARKS)")
for q in ["Explain the process of transcription.", "What is translation? Explain how translation leads to the formation of proteins. What is translocation?",
          "Define fossils. Explain the importance of fossils as a proof of evolution.", "Explain Lamarck’s principle of use and disuse of organs with two suitable examples.",
          "Explain Darwin’s theory of natural selection in brief.", "Explain embryological evidence of evolution with the help of suitable examples."]: P.Q(q)
P.Q("Observe the following figure of rock layers and fossils and answer the questions.", keep=True); P.picture(f"{T}/strata.png", 9.0)
P.parts(["(a) Name the eras A, B and C.", "(b) Which group of organisms is found in the oldest layer?", "(c) What does the arrangement of fossils in the layers indicate about the origin of vertebrates?"])
P.section("SECTION E: LONG ANSWER (4 MARKS)")
for q in ["Explain any four evidences of evolution with one example of each.", "Define heredity. Explain the mechanism of hereditary changes.", "Write the evolutionary history of modern man.",
          "Write short notes on any two: (a) Lamarckism  (b) Darwin’s theory of natural selection  (c) Connecting links  (d) Carbon dating"]: P.Q(q)
print(P.save(os.path.join(ROOT, "Ch01_Heredity_and_Evolution", "Ch01_Heredity_and_Evolution_Question_Bank.docx"), "Heredity and Evolution – Question Bank"))
