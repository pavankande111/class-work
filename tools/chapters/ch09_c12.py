from c12 import *
f, axs = plt.subplots(1, 3, figsize=(8.4, 3.2), dpi=200)
for a in axs: a.set_aspect("equal"); a.axis("off"); a.set_xlim(-3.0, 3.0); a.set_ylim(-2.9, 2.6)
def brackets(a, charge, x=2.35, y=1.9):
    for sx in (-1, 1):
        X = sx * 2.35; a.plot([X - sx * 0.22, X, X, X - sx * 0.22], [2.3, 2.3, -2.3, -2.3], "k-", lw=1.2)
    a.text(2.55, 2.3, charge, fontsize=10, fontweight="bold", va="bottom")
# A: octahedral [Co(NH3)6]3+
a = axs[0]; brackets(a, "3+")
mol(a, {"M": (0, 0, "Co"), "t": (0, 1.8, "NH₃"), "b": (0, -1.8, "NH₃"), "l": (-1.7, 0, "NH₃"), "r": (1.7, 0, "NH₃"), "w": (-1.0, -1.1, "NH₃"), "d": (1.0, 1.1, "NH₃")},
    [("M", "t", 1), ("M", "b", 1), ("M", "l", 1), ("M", "r", 1), ("M", "w", "wedge"), ("M", "d", "dash")], fs=10, trim=0.5)
a.text(0, -2.8, "A", fontsize=13, fontweight="bold", color="#C00000", ha="center")
# B: square planar [PtCl4]2-
a = axs[1]; brackets(a, "2–")
mol(a, {"M": (0, 0, "Pt"), "t": (0, 1.7, "Cl"), "b": (0, -1.7, "Cl"), "l": (-1.7, 0, "Cl"), "r": (1.7, 0, "Cl")},
    [("M", "t", 1), ("M", "b", 1), ("M", "l", 1), ("M", "r", 1)], fs=10, trim=0.36)
a.text(0, -2.8, "B", fontsize=13, fontweight="bold", color="#C00000", ha="center")
# C: tetrahedral [NiCl4]2-
a = axs[2]; brackets(a, "2–")
mol(a, {"M": (0, 0, "Ni"), "t": (0, 1.8, "Cl"), "ll": (-1.4, -1.3, "Cl"), "w": (1.5, -1.0, "Cl"), "d": (1.3, 0.8, "Cl")},
    [("M", "t", 1), ("M", "ll", 1), ("M", "w", "wedge"), ("M", "d", "dash")], fs=10, trim=0.38)
a.text(0, -2.8, "C", fontsize=13, fontweight="bold", color="#C00000", ha="center")
f.tight_layout(); f1 = save(f, "coord")

P = new("Coordination Compounds")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The coordination number of the central metal ion in [Co(NH<sub>3</sub>)<sub>6</sub>]<sup>3+</sup> is ______.", ["3", "4", "6", "2"])
P.Q("The oxidation state of Fe in K<sub>4</sub>[Fe(CN)<sub>6</sub>] is ______.", ["+1", "+2", "+3", "+4"])
P.Q("Which of the following is a bidentate ligand?", ["Cl<sup>–</sup>", "NH<sub>3</sub>", "ethylenediamine (en)", "H<sub>2</sub>O"])
P.Q("The IUPAC name of K<sub>3</sub>[Fe(CN)<sub>6</sub>] is ______.", ["potassium hexacyanoferrate(III)", "potassium hexacyanoferrate(II)", "tripotassium hexacyanoferrate", "potassium ferricyanide(III)"])
P.Q("The geometry of [Ni(CN)<sub>4</sub>]<sup>2–</sup> (dsp<sup>2</sup> hybridisation) is ______.", ["tetrahedral", "square planar", "octahedral", "linear"])
P.Q("[Co(NH<sub>3</sub>)<sub>5</sub>Br]SO<sub>4</sub> and [Co(NH<sub>3</sub>)<sub>5</sub>SO<sub>4</sub>]Br are examples of ______ isomerism.", ["geometrical", "ionisation", "optical", "linkage"])
P.Q("The effective atomic number (EAN) of Fe in [Fe(CN)<sub>6</sub>]<sup>4–</sup> is ______. (Z of Fe = 26)", ["30", "34", "36", "38"])
P.Q("Which of the following is an ambidentate ligand?", ["NH<sub>3</sub>", "H<sub>2</sub>O", "NO<sub>2</sub><sup>–</sup>", "Cl<sup>–</sup>"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The number of ligand donor atoms directly bonded to the central metal ion is called its ______.")
P.Q("The ligand that can bind through two different donor atoms is called an ______ ligand.")
P.Q("Chlorophyll is a coordination compound of the metal ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The ligands are Lewis bases.")
P.Q("[Ni(CO)<sub>4</sub>] is a square planar complex.")
P.Q("EDTA is a hexadentate ligand.")
P.sub("Match the pairs:")
P.Q("Match the complexes in Column A with their hybridisation in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. [Co(NH<sub>3</sub>)<sub>6</sub>]<sup>3+</sup> (inner orbital)", "a. d<sup>2</sup>sp<sup>3</sup>"), ("2. [Ni(CN)<sub>4</sub>]<sup>2–</sup>", "b. dsp<sup>2</sup>"), ("3. [NiCl<sub>4</sub>]<sup>2–</sup>", "c. sp<sup>3</sup>"), ("4. [FeF<sub>6</sub>]<sup>3–</sup> (outer orbital)", "d. sp<sup>3</sup>d<sup>2</sup>")])
P.sub("Name the following:")
P.Q("The theory that explains the colour and magnetic properties of complexes by the splitting of the d orbitals.")
P.Q("The type of isomerism shown by [Co(NH<sub>3</sub>)<sub>5</sub>(NO<sub>2</sub>)]Cl<sub>2</sub> and [Co(NH<sub>3</sub>)<sub>5</sub>(ONO)]Cl<sub>2</sub>.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows the geometry of three complex ions A, B and C (dashed bonds go behind the plane of the paper and wedge bonds come out of it).", keep=True); P.picture(f1, 15.0)
P.parts(["(a) Name the geometry of A, B and C.", "(b) Write the coordination number of the central metal in each.", "(c) Write the oxidation state of the central metal ion in B."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Define: (a) ligand  (b) coordination number.",
          "Write the IUPAC names of (a) [Co(NH<sub>3</sub>)<sub>6</sub>]Cl<sub>3</sub>  (b) K<sub>4</sub>[Fe(CN)<sub>6</sub>].",
          "Write the formulae of (a) tetraamminedichloridocobalt(III) chloride  (b) potassium tetrachloridoplatinate(II).",
          "What are homoleptic and heteroleptic complexes? Give one example of each.",
          "Distinguish between a double salt and a complex salt with an example of each.",
          "Calculate the oxidation state of the metal in [Cr(H<sub>2</sub>O)<sub>4</sub>Cl<sub>2</sub>]Cl.",
          "What is a chelate? Give one example of a chelating ligand.",
          "State Werner’s postulates regarding the primary and the secondary valences.",
          "Why are most of the transition metal complexes coloured?"]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Explain the valence bond theory for [Co(NH<sub>3</sub>)<sub>6</sub>]<sup>3+</sup> (diamagnetic) with the hybridisation and geometry. (Z of Co = 27)",
          "Explain the geometrical isomerism in [Pt(NH<sub>3</sub>)<sub>2</sub>Cl<sub>2</sub>] with structures.",
          "Explain the crystal field splitting of d orbitals in an octahedral field. Define Δ<sub>o</sub>.",
          "Explain the linkage and the ionisation isomerism with one example each.",
          "Explain the importance of coordination compounds in biological systems and in the extraction of metals.",
          "Calculate the EAN of the metal in [Fe(CN)<sub>6</sub>]<sup>3–</sup> and in [Ni(CO)<sub>4</sub>]. (Z of Fe = 26, Ni = 28)",
          "Explain why [Ni(CN)<sub>4</sub>]<sup>2–</sup> is diamagnetic and square planar while [NiCl<sub>4</sub>]<sup>2–</sup> is paramagnetic and tetrahedral."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Explain the nomenclature of coordination compounds with the rules and the examples [Pt(NH<sub>3</sub>)<sub>2</sub>Cl<sub>2</sub>], [Cu(NH<sub>3</sub>)<sub>4</sub>]SO<sub>4</sub> and Na<sub>3</sub>[Co(NO<sub>2</sub>)<sub>6</sub>].",
          "Explain the crystal field theory for tetrahedral complexes and compare it with octahedral complexes.",
          "Explain the high-spin and low-spin octahedral complexes of the d<sup>4</sup> configuration with the help of the pairing energy and Δ<sub>o</sub>.",
          "Write a note on the applications of coordination compounds in qualitative analysis, medicine (cisplatin) and electroplating."]: P.Q(q)
done(P, "C12_Ch09_Coordination_Compounds", "Coordination Compounds")
