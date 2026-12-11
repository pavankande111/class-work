from c12 import *
f, axs = plt.subplots(1, 2, figsize=(7.6, 3.6), dpi=200, gridspec_kw={"width_ratios": [1, 1.5]})
a = axs[0]; a.set_aspect("equal"); a.axis("off"); a.set_xlim(-2.0, 2.0); a.set_ylim(-1.3, 5.7)
a.plot([0, 0], [4.35, -0.15], "k-", lw=1.6)
a.text(0, 4.8, "CHO", fontsize=11, ha="center", va="center", fontweight="bold"); a.text(0, -0.55, "CH₂OH", fontsize=11, ha="center", va="center", fontweight="bold")
rows = [(3.6, "H", "OH"), (2.6, "HO", "H"), (1.6, "H", "OH"), (0.6, "H", "OH")]
for y, L, R in rows:
    a.plot([-0.55, 0.55], [y, y], "k-", lw=1.6); a.text(-0.85, y, L, fontsize=11, ha="center", va="center", fontweight="bold"); a.text(0.9, y, R, fontsize=11, ha="center", va="center", fontweight="bold")
for i, y in enumerate([4.35, 3.6, 2.6, 1.6, 0.6]): a.text(-1.7, y if i else 4.8, str(i + 1), fontsize=7, color="#777", ha="center", va="center")
a.text(0, -1.25, "A", fontsize=14, fontweight="bold", color="#C00000", ha="center")
# Haworth
b = axs[1]; b.set_aspect("equal"); b.axis("off"); b.set_xlim(-1.3, 4.0); b.set_ylim(-2.5, 3.0)
C4, C3, C2, C1, O, C5 = (0, 0), (0.7, -0.8), (2.0, -0.8), (2.7, 0), (2.0, 0.65), (0.7, 0.65)
ring = [C4, C3, C2, C1, O, C5]
for i in range(6):
    p, q = ring[i], ring[(i + 1) % 6]; w = 3.2 if {tuple(p), tuple(q)} == {C3, C2} else 1.6
    b.plot([p[0], q[0]], [p[1], q[1]], "k-", lw=w)
b.text(O[0], O[1] + 0.05, "O", fontsize=11, ha="center", va="center", fontweight="bold", bbox=dict(fc="white", ec="none", pad=1))
def sub(pt, dy, t, dx=0.0, c=INK):
    b.plot([pt[0], pt[0] + dx], [pt[1], pt[1] + dy * 0.6], "k-", lw=1.3); b.text(pt[0] + dx, pt[1] + dy, t, fontsize=10, ha="center", va="center", fontweight="bold", color=c)
sub(C1, -1.0, "OH")
sub(C2, -1.0, "OH")
sub(C3, 0.8, "OH", dx=0.0)
sub(C4, -1.0, "OH")
sub(C5, 1.0, "CH₂OH", dx=0.15)
for t, p, o in [("1", C1, (0.38, 0.1)), ("2", C2, (0.3, -0.35)), ("3", C3, (-0.3, -0.38)), ("4", C4, (-0.32, 0.12)), ("5", C5, (-0.35, 0.3))]: b.text(p[0] + o[0], p[1] + o[1], t, fontsize=7, color="#777", ha="center", va="center")
b.text(1.35, -2.4, "B", fontsize=14, fontweight="bold", color="#C00000", ha="center")
f.tight_layout(); f1 = save(f, "gluc")

P = new("Biomolecules")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("Glucose is a ______.", ["ketohexose", "aldohexose", "aldopentose", "ketopentose"])
P.Q("The disaccharide that gives glucose and fructose on hydrolysis is ______.", ["maltose", "lactose", "sucrose", "cellulose"])
P.Q("The linkage between two amino acids in a peptide is ______.", ["glycosidic", "peptide (amide)", "phosphodiester", "ester"])
P.Q("The number of chiral carbon atoms in open-chain glucose is ______.", ["3", "4", "5", "6"])
P.Q("The vitamin whose deficiency causes scurvy is ______.", ["vitamin A", "vitamin B<sub>1</sub>", "vitamin C", "vitamin D"])
P.Q("Which of the following is a fibrous protein?", ["Haemoglobin", "Insulin", "Keratin", "Albumin"])
P.Q("DNA contains the sugar ______.", ["ribose", "2-deoxyribose", "glucose", "fructose"])
P.Q("The base present in RNA but not in DNA is ______.", ["thymine", "uracil", "adenine", "guanine"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The two anomers of glucose differ in the configuration at the ______ carbon atom.")
P.Q("The biological catalysts that are proteins are called ______.")
P.Q("The process in which the native structure of a protein is destroyed by heat or acid is called ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Starch is a polymer of α-D-glucose.")
P.Q("Sucrose is a reducing sugar.")
P.Q("Enzymes are specific in their action.")
P.sub("Match the pairs:")
P.Q("Match the vitamins in Column A with the deficiency diseases in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Vitamin A", "a. Night blindness"), ("2. Vitamin B<sub>1</sub>", "b. Beriberi"), ("3. Vitamin C", "c. Scurvy"), ("4. Vitamin D", "d. Rickets")])
P.sub("Name the following:")
P.Q("The type of bond that holds the two strands of DNA together.")
P.Q("The sugar that is also known as fruit sugar.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows two structures A and B of D-glucose.", keep=True); P.picture(f1, 13.0)
P.parts(["(a) Name the representation A and B.", "(b) How many chiral carbon atoms are present in structure A?", "(c) In structure B, is the –OH at C-1 an α or a β anomer? Give the reason."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Classify carbohydrates with one example each.",
          "What are anomers? Give an example.",
          "Distinguish between reducing and non-reducing sugars with examples.",
          "What are essential and non-essential amino acids? Give one example of each.",
          "What is a zwitterion? Write the zwitterion form of glycine.",
          "What is denaturation of proteins? Give two examples.",
          "Distinguish between DNA and RNA (any two points).",
          "What are the fat-soluble vitamins? Name them.",
          "Define: (a) hormone  (b) enzyme."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Explain the cyclic structure of glucose and the evidence for it.",
          "Explain the primary, secondary and tertiary structures of proteins.",
          "Explain the structure of sucrose and its hydrolysis (inversion).",
          "Explain the structure of a nucleotide and the base pairing in DNA.",
          "Write a note on the mechanism of enzyme action (lock-and-key model).",
          "Explain the structure of starch, cellulose and glycogen.",
          "Write the reactions of glucose with (a) bromine water  (b) HNO<sub>3</sub>  (c) acetic anhydride and state what they show about its structure."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Explain the biological functions of proteins, carbohydrates, lipids and nucleic acids.",
          "Describe the two types of nucleic acids and the role of DNA in protein synthesis.",
          "Explain the classification of vitamins with the sources and deficiency diseases of vitamins A, B<sub>1</sub>, C, D and K.",
          "Explain the classification of hormones with an example of each and their functions."]: P.Q(q)
done(P, "C12_Ch14_Biomolecules", "Biomolecules")
