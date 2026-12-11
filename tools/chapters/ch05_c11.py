from c11 import *
def lonepair(ax, c, ang, r=0.55, d=0.14):
    a = math.radians(ang); cx, cy = c[0] + r * math.cos(a), c[1] + r * math.sin(a); nx, ny = -math.sin(a) * d, math.cos(a) * d
    ax.plot([cx + nx, cx - nx], [cy + ny, cy - ny], "o", ms=3.2, color="#C00000")

f, axs = plt.subplots(1, 3, figsize=(7.2, 2.5), dpi=200)
for a in axs: a.set_aspect("equal"); a.axis("off"); a.set_xlim(-2.6, 2.6); a.set_ylim(-2.4, 2.4)
# A: linear (BeCl2)
a = axs[0]; txt(a, (0, 0), "Be", fs=12, fontweight="bold"); txt(a, (-2.0, 0), "Cl", fs=12, fontweight="bold"); txt(a, (2.0, 0), "Cl", fs=12, fontweight="bold")
line(a, (-1.5, 0), (-0.4, 0)); line(a, (0.4, 0), (1.5, 0)); txt(a, (0, -0.7), "180°", fs=9)
a.text(0, -2.45, "A", fontsize=13, fontweight="bold", color="#C00000", ha="center")
# B: trigonal planar (BF3)
a = axs[1]; txt(a, (0, 0), "B", fs=12, fontweight="bold")
for ang in (90, 210, 330):
    r = math.radians(ang); p = (1.9 * math.cos(r), 1.9 * math.sin(r)); txt(a, p, "F", fs=12, fontweight="bold"); line(a, (0.38 * math.cos(r), 0.38 * math.sin(r)), (1.5 * math.cos(r), 1.5 * math.sin(r)))
txt(a, (0.0, -0.75), "120°", fs=8)
a.text(0, -2.45, "B", fontsize=13, fontweight="bold", color="#C00000", ha="center")
# C: bent (H2O)
a = axs[2]; txt(a, (0, 0.2), "O", fs=12, fontweight="bold")
for ang in (-37.75, 180 + 37.75 + 0):
    pass
for sign in (1, -1):
    r = math.radians(-90 + sign * 52.25); p = (1.9 * math.cos(r), 1.9 * math.sin(r) + 0.2); txt(a, p, "H", fs=12, fontweight="bold")
    line(a, (0.4 * math.cos(r), 0.4 * math.sin(r) + 0.2), (1.45 * math.cos(r), 1.45 * math.sin(r) + 0.2))
lonepair(a, (0, 0.2), 60); lonepair(a, (0, 0.2), 120)
txt(a, (0, -0.55), "104.5°", fs=8)
a.text(0, -2.45, "C", fontsize=13, fontweight="bold", color="#C00000", ha="center")
f1 = save(f, "shapes")

P = new("Chemical Bonding")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The shape of the BF<sub>3</sub> molecule is ______.", ["linear", "trigonal planar", "tetrahedral", "pyramidal"])
P.Q("The hybridisation of carbon in methane is ______.", ["sp", "sp<sup>2</sup>", "sp<sup>3</sup>", "sp<sup>3</sup>d"])
P.Q("The bond order of N<sub>2</sub> is ______.", ["1", "2", "3", "2.5"])
P.Q("Which of the following molecules is paramagnetic?", ["N<sub>2</sub>", "O<sub>2</sub>", "H<sub>2</sub>", "F<sub>2</sub>"])
P.Q("The bond angle in H<sub>2</sub>O is approximately ______.", ["180°", "120°", "109.5°", "104.5°"])
P.Q("The number of σ and π bonds in ethene (C<sub>2</sub>H<sub>4</sub>) is ______.", ["4 σ and 2 π", "5 σ and 1 π", "3 σ and 3 π", "6 σ and 0 π"])
P.Q("The octet rule is NOT obeyed by ______.", ["NH<sub>3</sub>", "H<sub>2</sub>O", "BF<sub>3</sub>", "CH<sub>4</sub>"])
P.Q("The dipole moment of CO<sub>2</sub> is zero because ______.", ["C=O bonds are non-polar", "the molecule is linear and the bond dipoles cancel", "it has lone pairs", "O is less electronegative"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The bond formed by the sideways overlap of two p orbitals is a ______ bond.")
P.Q("The tendency of atoms to attain eight electrons in the valence shell is called the ______ rule.")
P.Q("The hybridisation of the central atom in BeCl<sub>2</sub> is ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("A double bond consists of one σ bond and one π bond.")
P.Q("The bond order of O<sub>2</sub> is 3.")
P.Q("Ionic compounds have high melting points.")
P.sub("Match the pairs:")
P.Q("Match the molecules in Column A with their shapes in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. BeCl<sub>2</sub>", "a. Bent"), ("2. BF<sub>3</sub>", "b. Tetrahedral"), ("3. CH<sub>4</sub>", "c. Linear"), ("4. H<sub>2</sub>O", "d. Trigonal planar")])
P.sub("Name the following:")
P.Q("The theory that predicts the shapes of molecules from the repulsion between electron pairs.")
P.Q("The product of the charge and the distance between the two charges in a polar bond.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows the shapes of three molecules A, B and C (A = BeCl<sub>2</sub>, B = BF<sub>3</sub>, C = H<sub>2</sub>O).", keep=True); P.picture(f1, 12.0)
P.parts(["(a) Write the hybridisation of the central atom in A, B and C.", "(b) Why is the bond angle in C less than 109.5°?"])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["State the octet rule. Give one example of a molecule that does not obey it.",
          "Define: (a) bond length  (b) bond energy.",
          "Draw the Lewis dot structures of H<sub>2</sub>O and NH<sub>3</sub>.",
          "Calculate the formal charge on the nitrogen atom in NH<sub>4</sub><sup>+</sup>. (N has 5 valence electrons)",
          "What is hybridisation? Name the hybridisation in methane, ethene and ethyne.",
          "Write the molecular orbital configuration of N<sub>2</sub> and find its bond order.",
          "Calculate the bond order of O<sub>2</sub> and state whether it is paramagnetic.",
          "What is dipole moment? Why is the dipole moment of BF<sub>3</sub> zero?",
          "What is resonance? Draw the resonance structures of the carbonate ion (CO<sub>3</sub><sup>2–</sup>)."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Explain the shapes of NH<sub>3</sub> and H<sub>2</sub>O molecules using the VSEPR theory.",
          "Explain the formation of the ethene molecule on the basis of sp<sup>2</sup> hybridisation.",
          "Explain the formation of the ethyne molecule on the basis of sp hybridisation.",
          "Explain the formation of the NaCl molecule by the transfer of electrons. Mention three properties of ionic compounds.",
          "Explain the postulates of the molecular orbital theory. Write the MO diagram of H<sub>2</sub>.",
          "Draw and explain the MO energy level diagram of O<sub>2</sub>. Find the bond order and the magnetic nature.",
          "Define electronegativity. How does it determine the nature of a bond? Give an example of a polar and a non-polar covalent molecule."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Explain the valence bond theory. Describe the formation of the H<sub>2</sub> molecule by the overlap of atomic orbitals.",
          "Explain sp<sup>3</sup> hybridisation with the example of methane and sp<sup>3</sup> hybridisation with lone pairs in NH<sub>3</sub> and H<sub>2</sub>O.",
          "Compare the bond order, bond length and magnetic behaviour of N<sub>2</sub>, O<sub>2</sub> and O<sub>2</sub><sup>+</sup>, O<sub>2</sub><sup>–</sup>.",
          "Explain the parameters of a covalent bond (bond length, bond angle, bond enthalpy, bond order) with examples."]: P.Q(q)
done(P, "C11_Ch05_Chemical_Bonding", "Chemical Bonding")
