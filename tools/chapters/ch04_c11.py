from c11 import *
# F1: hydrogen energy levels with three transitions
f, ax = plt.subplots(figsize=(3.8, 3.2), dpi=200)
En = {1: -13.6, 2: -3.4, 3: -1.51, 4: -0.85}
for n, e in En.items():
    ax.plot([0.2, 2.6], [e, e], color=INK, lw=2); ax.text(2.75, e, f"n = {n}", fontsize=9, va="center"); ax.text(-0.05, e, f"{e} eV", fontsize=8, va="center", ha="right")
for x, (a, b, lab) in zip((0.6, 1.4, 2.1), [(2, 1, "A"), (3, 2, "B"), (4, 2, "C")]):
    ax.annotate("", xy=(x, En[b]), xytext=(x, En[a]), arrowprops=dict(arrowstyle="-|>", lw=1.6, color="#C00000"))
    ax.text(x + 0.12, (En[a] + En[b]) / 2 + (0.5 if lab == "A" else 0.0), lab, fontsize=12, fontweight="bold", color="#C00000")
ax.set_xlim(-1.7, 3.6); ax.set_ylim(-14.6, 0.8); ax.axis("off")
f1 = save(f, "levels")
# F2: shapes of s and p orbitals
f, axs = plt.subplots(1, 4, figsize=(6.4, 1.8), dpi=200)
for a in axs: a.set_aspect("equal"); a.axis("off"); a.set_xlim(-1.5, 1.5); a.set_ylim(-1.5, 1.5)
axs[0].add_patch(Circle((0, 0), 1.0, fc="#BDD7EE", ec=INK, lw=1.4))
for a, (dx, dy) in zip(axs[1:], [(1, 0), (0, 1), (0, 0)]):
    pass
axs[1].add_patch(Ellipse((0.55, 0), 1.1, 0.8, fc="#FFE699", ec=INK, lw=1.3)); axs[1].add_patch(Ellipse((-0.55, 0), 1.1, 0.8, fc="#F8CBAD", ec=INK, lw=1.3))
axs[2].add_patch(Ellipse((0, 0.55), 0.8, 1.1, fc="#FFE699", ec=INK, lw=1.3)); axs[2].add_patch(Ellipse((0, -0.55), 0.8, 1.1, fc="#F8CBAD", ec=INK, lw=1.3))
axs[3].add_patch(Ellipse((0.35, -0.35), 1.1, 0.7, angle=45, fc="#FFE699", ec=INK, lw=1.3)); axs[3].add_patch(Ellipse((-0.35, 0.35), 1.1, 0.7, angle=45, fc="#F8CBAD", ec=INK, lw=1.3))
for a, l in zip(axs, ["P", "Q", "R", "S"]): a.text(0, -1.45, l, fontsize=13, fontweight="bold", color="#C00000", ha="center", va="top")
f2 = save(f, "orbitals")

P = new("Structure of Atom")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The charge-to-mass ratio of the electron was determined by ______.", ["Millikan", "J. J. Thomson", "Rutherford", "Chadwick"])
P.Q("The number of neutrons in <sup>14</sup><sub>6</sub>C is ______.", ["6", "8", "14", "20"])
P.Q("The energy of an electron in the n<sup>th</sup> orbit of the hydrogen atom is ______.", ["–2.18 × 10<sup>–18</sup> / n<sup>2</sup> J", "–2.18 × 10<sup>–18</sup> × n J", "2.18 × 10<sup>–18</sup> n<sup>2</sup> J", "–13.6 n eV"])
P.Q("The maximum number of electrons in the M shell (n = 3) is ______.", ["8", "18", "32", "2"])
P.Q("The shape of a p orbital is ______.", ["spherical", "dumbbell", "double dumbbell", "cloverleaf only"])
P.Q("The number of orbitals in the subshell with l = 2 is ______.", ["1", "3", "5", "7"])
P.Q("The electronic configuration of Cr (Z = 24) is ______.", ["[Ar] 3d<sup>4</sup> 4s<sup>2</sup>", "[Ar] 3d<sup>5</sup> 4s<sup>1</sup>", "[Ar] 3d<sup>6</sup>", "[Ar] 4s<sup>2</sup> 4p<sup>4</sup>"])
P.Q("According to Pauli’s exclusion principle, no two electrons in an atom can have the same ______.", ["energy", "set of four quantum numbers", "spin", "principal quantum number"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("Atoms having the same mass number but different atomic numbers are called ______.")
P.Q("The shape of an s orbital is ______.")
P.Q("The principle that electrons occupy orbitals of lower energy first is the ______ principle.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Isotopes have the same number of neutrons.")
P.Q("The energy of an electron in a Bohr orbit is negative.")
P.Q("The magnetic quantum number m<sub>l</sub> can take values from –l to +l.")
P.sub("Match the pairs:")
P.Q("Match the quantum numbers in Column A with the information they give in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. n", "a. orientation of the orbital"), ("2. l", "b. size and energy of the shell"), ("3. m<sub>l</sub>", "c. shape of the orbital"), ("4. m<sub>s</sub>", "d. spin of the electron")])
P.sub("Name the following:")
P.Q("The rule which states that pairing of electrons in degenerate orbitals starts only after each orbital has one electron.")
P.Q("The scientist who discovered the nucleus of the atom.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows the energy levels of the hydrogen atom and three transitions A, B and C.", keep=True); P.picture(f1, 6.0)
P.parts(["(a) Which transition (A, B or C) emits the photon of the highest energy?", "(b) Which transitions belong to the Balmer series?"])
P.Q("The figure shows the shapes of four orbitals P, Q, R and S.", keep=True); P.picture(f2, 11.0)
P.parts(["(a) Identify the s orbital.", "(b) Q, R and S are three p orbitals. How many p orbitals are there in a p subshell and how are they oriented with respect to each other?"])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["State Heisenberg’s uncertainty principle.",
          "State Hund’s rule of maximum multiplicity with an example.",
          "Write the four quantum numbers and their allowed values.",
          "Define isotopes, isobars and isotones with one example of each.",
          "Write the electronic configuration of Cu (Z = 29) and explain why it is exceptional.",
          "Calculate the energy of a photon of wavelength 500 nm. (h = 6.626 × 10<sup>–34</sup> J s, c = 3 × 10<sup>8</sup> m/s)",
          "Calculate the number of orbitals and the maximum number of electrons in the shell n = 3.",
          "Calculate the wavelength of an electron moving with a velocity of 1 × 10<sup>6</sup> m/s. (m = 9.1 × 10<sup>–31</sup> kg, h = 6.626 × 10<sup>–34</sup> J s)",
          "Write two drawbacks of Rutherford’s atomic model."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["State the postulates of Bohr’s model of the hydrogen atom.",
          "Explain the Aufbau principle and the (n + l) rule. Arrange 3d, 4s, 4p and 3p in the increasing order of energy.",
          "Calculate the energy of an electron in the first and second orbits of a hydrogen atom and the energy of the radiation emitted in the transition n = 2 to n = 1. (E<sub>n</sub> = –2.18 × 10<sup>–18</sup>/n<sup>2</sup> J)",
          "Explain the shapes of s and p orbitals with diagrams.",
          "Calculate the frequency and the wave number of the radiation of wavelength 400 nm. (c = 3 × 10<sup>8</sup> m/s)",
          "Write the electronic configuration of Fe (Z = 26) and Fe<sup>3+</sup>. How many unpaired electrons does Fe<sup>3+</sup> have?",
          "Write a note on the limitations of Bohr’s model of the atom."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Explain the dual nature of matter and the de Broglie equation. Calculate the de Broglie wavelength of a ball of mass 0.1 kg moving at 10 m/s. (h = 6.626 × 10<sup>–34</sup> J s)",
          "Explain the quantum mechanical model of the atom and the meaning of the wave function and orbital.",
          "Write the number of protons, neutrons and electrons in: (i) <sup>23</sup><sub>11</sub>Na (ii) <sup>35</sup><sub>17</sub>Cl<sup>–</sup> (iii) <sup>27</sup><sub>13</sub>Al<sup>3+</sup> (iv) <sup>16</sup><sub>8</sub>O<sup>2–</sup>.",
          "Explain the hydrogen spectrum: Lyman, Balmer and Paschen series, with the transitions involved."]: P.Q(q)
done(P, "C11_Ch04_Structure_of_Atom", "Structure of Atom")
