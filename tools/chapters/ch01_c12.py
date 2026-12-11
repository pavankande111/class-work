from c12 import *
def cube(ax, ox, kind, name):
    S = [(0,0),(1,0),(1,1),(0,1)]; B = [(0.5,0.4),(1.5,0.4),(1.5,1.4),(0.5,1.4)]
    P = lambda p: (p[0]+ox, p[1])
    pts = S + B
    edges = [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7)]
    hidden = {(0,4),(4,5),(4,7)}
    for a, b in edges:
        p, q = P(pts[a]), P(pts[b])
        ax.plot([p[0], q[0]], [p[1], q[1]], color=INK, lw=1.3, ls="--" if (a, b) in hidden else "-")
    extra = []
    if kind == "bcc": extra = [(0.75, 0.7)]
    if kind == "fcc": extra = [(0.5,0.5),(1.0,0.9),(0.25,0.7),(1.25,0.7),(0.75,1.2),(0.75,0.2)]
    for p in pts: ax.plot(*P(p), "o", ms=11, mfc="#9DC3E6", mec=INK)
    for p in extra: ax.plot(*P(p), "o", ms=11, mfc="#F4B183", mec=INK)
    ax.text(ox + 0.75, -0.45, name, fontsize=14, fontweight="bold", color="#C00000", ha="center")
f, ax = plt.subplots(figsize=(7.2, 2.4), dpi=200); ax.axis("off"); ax.set_aspect("equal")
for i, (k, n) in enumerate([("sc", "P"), ("bcc", "Q"), ("fcc", "R")]): cube(ax, i * 2.4, k, n)
ax.set_xlim(-0.3, 7.2); ax.set_ylim(-0.8, 1.7)
f1 = save(f, "cells")

P = new("Solid State")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The number of atoms per unit cell in a body-centred cubic (bcc) lattice is ______.", ["1", "2", "4", "8"])
P.Q("The coordination number in a face-centred cubic (fcc) structure is ______.", ["6", "8", "12", "4"])
P.Q("The packing efficiency of a simple cubic unit cell is ______.", ["74%", "68%", "52.4%", "100%"])
P.Q("A crystalline solid shows ______.", ["isotropy", "anisotropy", "no sharp melting point", "no long-range order"])
P.Q("Schottky defect is found in crystals in which ______.", ["the cation and anion sizes are very different", "the cation and anion sizes are almost equal", "the crystal is covalent", "the crystal is metallic"])
P.Q("The formula of a compound in which atoms of Y occupy the fcc lattice points and atoms of X occupy all the tetrahedral voids is ______.", ["XY", "X<sub>2</sub>Y", "XY<sub>2</sub>", "X<sub>2</sub>Y<sub>3</sub>"])
P.Q("An n-type semiconductor is obtained by doping silicon with ______.", ["boron", "gallium", "phosphorus", "aluminium"])
P.Q("The relation between the edge length (a) and the atomic radius (r) in an fcc unit cell is ______.", ["a = 2r", "a = 4r/√3", "a = 4r/√2", "a = r√2"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The number of tetrahedral voids per atom in a close-packed structure is ______.")
P.Q("Frenkel defect is also called ______ defect.")
P.Q("The solids having a long-range order of particle arrangement are called ______ solids.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Amorphous solids have a sharp melting point.")
P.Q("The hexagonal close packing (hcp) and cubic close packing (ccp) have the same packing efficiency.")
P.Q("Diamagnetic substances are weakly attracted by a magnetic field.")
P.sub("Match the pairs:")
P.Q("Match the solids in Column A with their types in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Sodium chloride", "a. Molecular solid"), ("2. Solid carbon dioxide (dry ice)", "b. Ionic solid"), ("3. Diamond", "c. Metallic solid"), ("4. Copper", "d. Covalent network solid")])
P.sub("Name the following:")
P.Q("The point defect in which an equal number of cations and anions are missing from their lattice sites.")
P.Q("The substances that have a conductivity between that of conductors and insulators.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows three cubic unit cells P, Q and R of a metal (corner atoms are blue, other atoms are orange).", keep=True); P.picture(f1, 13.0)
P.parts(["(a) Name the types of unit cell P, Q and R.", "(b) Write the number of atoms per unit cell in each.", "(c) Which unit cell has the highest packing efficiency?"])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Distinguish between crystalline and amorphous solids (any two points).",
          "What is a unit cell? Name the seven crystal systems.",
          "Calculate the number of atoms in a face-centred cubic unit cell.",
          "What is meant by the coordination number? Give its value for hcp and bcc structures.",
          "Explain Schottky defect with its effect on density.",
          "What is doping? Differentiate between n-type and p-type semiconductors.",
          "Calculate the packing efficiency of a simple cubic lattice.",
          "An element crystallises in a bcc lattice with the edge length 300 pm. Calculate the atomic radius.",
          "What are paramagnetic and ferromagnetic substances? Give one example of each."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Explain the classification of solids on the basis of the nature of the interparticle forces, with one example each.",
          "Explain tetrahedral and octahedral voids. What is the number of each per atom in a close-packed structure?",
          "Copper crystallises in an fcc lattice with the edge length 361 pm. Calculate the density of copper. (Atomic mass of Cu = 63.5 g mol<sup>–1</sup>, N<sub>A</sub> = 6.022 × 10<sup>23</sup> mol<sup>–1</sup>)",
          "Explain Frenkel defect and distinguish it from Schottky defect.",
          "Explain the metal excess defect due to anionic vacancies (F-centres) with an example.",
          "Explain the band theory of conductors, semiconductors and insulators in brief.",
          "Derive the relation between the edge length and the radius of an atom in a face-centred cubic unit cell."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Explain the hexagonal close packing and the cubic close packing of identical spheres, with their packing efficiency.",
          "Derive the expression for the density of a substance in terms of the unit cell parameters. Calculate the density of an element of molar mass 56 g mol<sup>–1</sup> that crystallises in a bcc lattice with the edge length 286 pm. (N<sub>A</sub> = 6.022 × 10<sup>23</sup> mol<sup>–1</sup>)",
          "Explain the magnetic properties of solids: diamagnetism, paramagnetism, ferromagnetism, antiferromagnetism and ferrimagnetism.",
          "Calculate the packing efficiency of a body-centred cubic unit cell."]: P.Q(q)
done(P, "C12_Ch01_Solid_State", "Solid State")
