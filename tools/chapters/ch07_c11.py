from c11 import *
# F1: block structure of the periodic table with four regions marked A, B, C, D
f, ax = canvas(6.4, 3.4)
col = {"s": "#FFE699", "p": "#C5E0B4", "d": "#BDD7EE", "f": "#F8CBAD"}
def cell(c, r, k): ax.add_patch(Rectangle((c, 7 - r), 1, 1, fc=col[k], ec=INK, lw=0.6))
for r in range(1, 8):
    for c in range(1, 19):
        if r == 1 and not (c == 1 or c == 18): continue
        if r in (2, 3) and 2 < c < 13: continue
        k = "s" if c <= 2 else ("d" if c <= 12 else "p")
        if c == 1 and r == 1: k = "s"
        if r <= 3 and c > 2 and c < 13: continue
        if r >= 4 and 3 <= c <= 12: k = "d"
        cell(c, r, k)
for c in range(3, 17): ax.add_patch(Rectangle((c, -0.8), 1, 1, fc=col["f"], ec=INK, lw=0.6)); ax.add_patch(Rectangle((c, -1.9), 1, 1, fc=col["f"], ec=INK, lw=0.6))
label(ax, (1.5, 4.0), "A", fs=13, c=INK); label(ax, (7.5, 3.8), "B", fs=13, c=INK); label(ax, (15.5, 5.5), "C", fs=13, c=INK); label(ax, (9.5, -0.3), "D", fs=13, c=INK)
for c in (1, 2, 12, 13, 18): txt(ax, (c + 0.5, 8.5), str(c), fs=7)
ax.set_xlim(0.5, 19.5); ax.set_ylim(-2.2, 9.0)
f1 = save(f, "blocks")

P = new("Modern Periodic Table")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The modern periodic law states that the properties of elements are a periodic function of their ______.", ["atomic masses", "atomic numbers", "mass numbers", "number of neutrons"])
P.Q("The number of elements in the second period is ______.", ["2", "8", "18", "32"])
P.Q("The element with the highest electronegativity is ______.", ["Cl", "F", "O", "N"])
P.Q("Across a period from left to right, the atomic radius ______.", ["increases", "decreases", "remains constant", "first increases then decreases"])
P.Q("The first ionisation enthalpy is the lowest for ______.", ["Li", "Na", "K", "Cs"])
P.Q("The elements of group 17 are called ______.", ["alkali metals", "alkaline earth metals", "halogens", "noble gases"])
P.Q("An element with the electronic configuration [Ne] 3s<sup>2</sup> 3p<sup>5</sup> belongs to ______.", ["period 3, group 17", "period 2, group 15", "period 3, group 15", "period 4, group 17"])
P.Q("Among the isoelectronic species Na<sup>+</sup>, Mg<sup>2+</sup> and F<sup>–</sup>, the largest radius belongs to ______.", ["Na<sup>+</sup>", "Mg<sup>2+</sup>", "F<sup>–</sup>", "all are equal"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The elements of the f-block are called the ______ elements.")
P.Q("The energy required to remove an electron from an isolated gaseous atom is called its ______ enthalpy.")
P.Q("The temporary IUPAC name of the element with atomic number 101 is ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The p-block consists of groups 13 to 18.")
P.Q("Electron gain enthalpy of chlorine is more negative than that of fluorine.")
P.Q("Metallic character increases from top to bottom in a group.")
P.sub("Match the pairs:")
P.Q("Match the blocks in Column A with the groups in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. s-block", "a. Groups 13 to 18"), ("2. p-block", "b. Groups 1 and 2"), ("3. d-block", "c. Lanthanides and actinides"), ("4. f-block", "d. Groups 3 to 12")])
P.sub("Name the following:")
P.Q("The scientist who arranged the elements in the order of atomic numbers using X-ray spectra.")
P.Q("The relationship between Li and Mg, Be and Al, B and Si.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows the long form of the periodic table divided into four regions A, B, C and D.", keep=True); P.picture(f1, 11.0)
P.parts(["(a) Name the blocks A, B, C and D.", "(b) Write the general valence-shell configuration of block A."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["State the modern periodic law. Who gave it?",
          "What are the main features of the long form of the periodic table (periods and groups)?",
          "Define ionisation enthalpy. How does it vary across a period?",
          "Define electronegativity. How does it vary down a group?",
          "Write the electronic configuration of the element with atomic number 17 and state its group and period.",
          "What is a diagonal relationship? Give one example.",
          "Arrange in the increasing order of radius: Na, Mg, Al, Si.",
          "Why is the radius of a cation smaller than its parent atom?",
          "Write the IUPAC names of the elements with atomic numbers 104 and 105 using the IUPAC numerical roots (nil = 0, un = 1, quad = 4, pent = 5)."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Explain the periodic trends in the atomic radius down a group and across a period.",
          "Explain the factors that influence the ionisation enthalpy.",
          "Explain the trend of the electron gain enthalpy of halogens. Why is it more negative for Cl than F?",
          "Explain the blockwise characteristics of the elements (s, p, d and f blocks).",
          "Arrange the isoelectronic ions O<sup>2–</sup>, F<sup>–</sup>, Na<sup>+</sup>, Mg<sup>2+</sup> in the decreasing order of ionic radius and justify.",
          "Write a note on the screening effect and effective nuclear charge.",
          "How does the metallic character vary in the second period and in group 1? Give reasons."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Describe the classification of elements as metals, non-metals and metalloids with the position of each in the periodic table.",
          "Explain the periodic trends in valence (oxidation state) of the elements across the third period with examples of their oxides and hydrides.",
          "An element X belongs to period 4 and group 2. Write its electronic configuration, atomic number, block and the formula of its oxide and chloride.",
          "Compare the first ionisation enthalpies of Li, Be, B and C and justify the anomalies observed."]: P.Q(q)
done(P, "C11_Ch07_Modern_Periodic_Table", "Modern Periodic Table")
