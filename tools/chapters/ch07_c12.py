from c12 import *
f, axs = plt.subplots(1, 3, figsize=(7.2, 2.7), dpi=200)
for a in axs: a.set_aspect("equal"); a.axis("off"); a.set_xlim(-2.8, 2.8); a.set_ylim(-2.7, 2.5)
# A: XeF2 linear, 3 lone pairs on Xe in equatorial plane
a = axs[0]; txt(a, (0, 0), "Xe", fs=12, fontweight="bold"); txt(a, (-2.1, 0), "F", fs=12, fontweight="bold"); txt(a, (2.1, 0), "F", fs=12, fontweight="bold")
line(a, (-1.8, 0), (-0.5, 0)); line(a, (0.5, 0), (1.8, 0))
for ang in (90, 210, 330): lonepair(a, (0, 0), ang, r=0.75)
a.text(0, -2.6, "A", fontsize=13, fontweight="bold", color="#C00000", ha="center")
# B: XeF4 square planar (drawn on the diagonals); 2 lone pairs one above and one below the plane
a = axs[1]; txt(a, (0, 0), "Xe", fs=12, fontweight="bold")
for sx, sy in [(1, 1), (1, -1), (-1, 1), (-1, -1)]:
    txt(a, (sx * 1.75, sy * 1.75), "F", fs=12, fontweight="bold"); line(a, (sx * 0.4, sy * 0.4), (sx * 1.35, sy * 1.35))
lonepair(a, (0, 0), 90, r=0.95, d=0.16); lonepair(a, (0, 0), 270, r=0.95, d=0.16)
a.text(0, -2.6, "B", fontsize=13, fontweight="bold", color="#C00000", ha="center")
# C: XeO3 pyramidal
a = axs[2]; txt(a, (0, 0.6), "Xe", fs=12, fontweight="bold"); lonepair(a, (0, 0.6), 90, r=0.75)
for p in [(-1.9, -1.0), (1.9, -1.0), (0, -1.9)]:
    txt(a, p, "O", fs=12, fontweight="bold")
for (x1, y1), (x2, y2) in [((-0.35, 0.4), (-1.55, -0.8)), ((0.35, 0.4), (1.55, -0.8)), ((0, 0.25), (0, -1.55))]:
    dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); nx, ny = -dy / L * 0.07, dx / L * 0.07
    line(a, (x1 + nx, y1 + ny), (x2 + nx, y2 + ny)); line(a, (x1 - nx, y1 - ny), (x2 - nx, y2 - ny))
a.text(0, -2.6, "C", fontsize=13, fontweight="bold", color="#C00000", ha="center")
f.tight_layout(); f1 = save(f, "xe")
P = new("Elements of Groups 16, 17 and 18")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The allotrope of oxygen that protects the earth from ultraviolet radiation is ______.", ["O<sub>2</sub>", "O<sub>3</sub>", "O<sub>4</sub>", "O<sub>8</sub>"])
P.Q("The shape of the SF<sub>6</sub> molecule is ______.", ["tetrahedral", "octahedral", "square planar", "trigonal bipyramidal"])
P.Q("The strongest oxidising agent among the halogens is ______.", ["Cl<sub>2</sub>", "Br<sub>2</sub>", "F<sub>2</sub>", "I<sub>2</sub>"])
P.Q("The catalyst used in the contact process for the manufacture of H<sub>2</sub>SO<sub>4</sub> is ______.", ["Fe", "V<sub>2</sub>O<sub>5</sub>", "Ni", "Pt/Rh gauze"])
P.Q("The oxidation state of Cl in HClO<sub>4</sub> is ______.", ["+3", "+5", "+7", "+1"])
P.Q("The noble gas that forms the maximum number of compounds is ______.", ["He", "Ne", "Ar", "Xe"])
P.Q("The bleaching action of chlorine is due to ______.", ["reduction", "oxidation by nascent oxygen", "acidic nature", "dehydration"])
P.Q("Aqua regia is a mixture of ______ in the ratio 3 : 1.", ["conc. HNO<sub>3</sub> and conc. HCl", "conc. HCl and conc. HNO<sub>3</sub>", "conc. H<sub>2</sub>SO<sub>4</sub> and conc. HCl", "conc. HCl and conc. H<sub>2</sub>SO<sub>4</sub>"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The group 17 elements are called ______.")
P.Q("The noble gas used in the filling of weather balloons and as a coolant for superconducting magnets is ______.")
P.Q("The acid anhydride of sulphuric acid is ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Fluorine has a higher electron gain enthalpy than chlorine.")
P.Q("Sulphur dioxide acts as a reducing agent as well as an oxidising agent.")
P.Q("Helium is the most abundant noble gas in the earth’s atmosphere.")
P.sub("Match the pairs:")
P.Q("Match the compounds in Column A with the shapes in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. XeF<sub>2</sub>", "a. Square planar"), ("2. XeF<sub>4</sub>", "b. Linear"), ("3. XeO<sub>3</sub>", "c. Pyramidal"), ("4. SF<sub>6</sub>", "d. Octahedral")])
P.sub("Name the following:")
P.Q("The process for the manufacture of sulphuric acid on a large scale.")
P.Q("The compound of chlorine used for bleaching wood pulp and cotton.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows the structures of three xenon compounds A, B and C (lone pairs are shown as red dots; in B they lie above and below the plane of the molecule).", keep=True); P.picture(f1, 12.5)
P.parts(["(a) Identify the compounds A, B and C.", "(b) Write the number of lone pairs on the central atom in A and in C.", "(c) Name the shape of B."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Write the electronic configuration of group 16 elements. Why is oxygen a gas while sulphur is a solid?",
          "Why is the bond dissociation enthalpy of F<sub>2</sub> lower than that of Cl<sub>2</sub>?",
          "Write the reactions of Cl<sub>2</sub> with cold dilute NaOH and with hot concentrated NaOH.",
          "Write the preparation of ozone and its use.",
          "Why do noble gases have a very low boiling point?",
          "Write the reaction of conc. H<sub>2</sub>SO<sub>4</sub> with (a) sugar  (b) copper.",
          "What is a bleaching agent? Explain the bleaching action of SO<sub>2</sub>.",
          "Explain the reaction of XeF<sub>2</sub> with water (balanced equation).",
          "What are interhalogen compounds? Give two examples."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Explain the manufacture of sulphuric acid by the contact process with reactions.",
          "Describe the laboratory preparation of chlorine from MnO<sub>2</sub> and HCl. Write any two properties.",
          "Explain the structure of XeF<sub>4</sub> and XeO<sub>3</sub> on the basis of the VSEPR theory.",
          "Compare the oxoacids of chlorine: HOCl, HClO<sub>2</sub>, HClO<sub>3</sub>, HClO<sub>4</sub>, in terms of the oxidation state and acid strength.",
          "Explain the anomalous behaviour of oxygen from the rest of group 16.",
          "Explain the trend in the oxidising power of the halogens with their standard electrode potentials.",
          "Write a note on the uses of noble gases."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Explain the preparation, properties and structure of ozone.",
          "Explain the preparation of XeF<sub>2</sub>, XeF<sub>4</sub> and XeF<sub>6</sub> with reactions.",
          "Explain the physical and chemical properties of halogens with reference to the group trends.",
          "Complete and balance: (a) Cu + conc. HNO<sub>3</sub> →  (b) SO<sub>2</sub> + Cl<sub>2</sub> + H<sub>2</sub>O →  (c) KMnO<sub>4</sub> + HCl →  (d) I<sub>2</sub> + conc. HNO<sub>3</sub> →"]: P.Q(q)
done(P, "C12_Ch07_Elements_of_Groups_16_17_and_18", "Elements of Groups 16, 17 and 18")
