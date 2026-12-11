from c11 import *
# F1: diborane
f, ax = canvas(3.8, 2.6)
B1, B2 = (-0.9, 0.0), (0.9, 0.0)
txt(ax, B1, "B", fs=14, fontweight="bold"); txt(ax, B2, "B", fs=14, fontweight="bold")
for (hx, hy) in [(-2.1, 1.0), (-2.1, -1.0)]: txt(ax, (hx, hy), "H", fs=12, fontweight="bold"); line(ax, (-1.2, hy * 0.3), (hx + 0.3, hy - 0.1 * np.sign(hy)))
for (hx, hy) in [(2.1, 1.0), (2.1, -1.0)]: txt(ax, (hx, hy), "H", fs=12, fontweight="bold"); line(ax, (1.2, hy * 0.3), (hx - 0.3, hy - 0.1 * np.sign(hy)))
for hy in (0.95, -0.95):
    txt(ax, (0, hy), "H", fs=12, fontweight="bold")
    for bx in (B1, B2): line(ax, (bx[0] + (0.25 if bx is B1 else -0.25), bx[1] + 0.2 * np.sign(hy)), (0.0 + (-0.2 if bx is B1 else 0.2), hy - 0.22 * np.sign(hy)), ls="--", lw=1.3)
label(ax, (-2.9, 1.0), "P", fs=13); label(ax, (0.55, 1.55), "Q", fs=13)
ax.set_xlim(-3.4, 2.9); ax.set_ylim(-1.8, 2.0)
f1 = save(f, "b2h6")

P = new("Elements of Group 13, 14 and 15")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The general outer electronic configuration of group 13 elements is ______.", ["ns<sup>2</sup> np<sup>1</sup>", "ns<sup>2</sup> np<sup>2</sup>", "ns<sup>2</sup> np<sup>3</sup>", "ns<sup>1</sup>"])
P.Q("The hardest allotrope of carbon is ______.", ["graphite", "diamond", "fullerene", "coke"])
P.Q("Borax has the formula ______.", ["Na<sub>2</sub>B<sub>4</sub>O<sub>7</sub>·10H<sub>2</sub>O", "H<sub>3</sub>BO<sub>3</sub>", "B<sub>2</sub>H<sub>6</sub>", "BCl<sub>3</sub>"])
P.Q("Silicones are polymers containing the repeating unit ______.", ["–Si–O–Si–", "–C–C–", "–C–O–", "–Si–Si–"])
P.Q("The number of bridging hydrogen atoms in diborane is ______.", ["0", "2", "4", "6"])
P.Q("The shape of the NH<sub>3</sub> molecule is ______.", ["linear", "trigonal planar", "pyramidal", "tetrahedral"])
P.Q("Which allotrope of phosphorus is the most reactive?", ["red", "white", "black", "violet"])
P.Q("The hybridisation of nitrogen in HNO<sub>3</sub> is ______.", ["sp", "sp<sup>2</sup>", "sp<sup>3</sup>", "sp<sup>3</sup>d"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The property of self-linking of atoms to form long chains is called ______.")
P.Q("The phenomenon of an element existing in more than one form in the same physical state is called ______.")
P.Q("The compound B<sub>2</sub>H<sub>6</sub> is called ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Graphite is a good conductor of electricity.")
P.Q("Boron trichloride is an electron-deficient compound.")
P.Q("Nitrogen shows catenation to a greater extent than carbon.")
P.sub("Match the pairs:")
P.Q("Match the elements in Column A with their allotropes in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Carbon", "a. White, red and black forms"), ("2. Phosphorus", "b. Diamond, graphite and fullerene"), ("3. Boron", "c. Crystalline and amorphous forms")], widths=[6.0, 11.0])
P.sub("Name the following:")
P.Q("The polymer of organosilicon compounds with the formula (R<sub>2</sub>SiO)<sub>n</sub>.")
P.Q("The naturally occurring mineral form of borax.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows the structure of diborane (B<sub>2</sub>H<sub>6</sub>).", keep=True); P.picture(f1, 7.0)
P.parts(["(a) Name the types of hydrogen atoms P and Q.", "(b) Why is diborane called an electron-deficient compound?"])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Write the electronic configuration of boron, aluminium, carbon and nitrogen.",
          "What is catenation? Why is it maximum in carbon?",
          "What is allotropy? Name the allotropes of carbon.",
          "Compare the structures of diamond and graphite (any two points).",
          "Write two uses of boric acid.",
          "Write the Lewis structure of BCl<sub>3</sub> and state whether it obeys the octet rule.",
          "What are silicones? Write any two uses.",
          "Write the shapes of NH<sub>3</sub> and PCl<sub>3</sub> molecules.",
          "Draw the structure of orthophosphoric acid (H<sub>3</sub>PO<sub>4</sub>)."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Explain the trends in the oxidation states of the elements of group 13, 14 and 15 with the inert pair effect.",
          "Explain the structure of diborane with a diagram.",
          "Write the preparation, properties and uses of borax. What is a borax bead test?",
          "Explain the allotropes of phosphorus (white, red, black).",
          "Write the preparation (Ostwald process) and uses of nitric acid.",
          "Explain the structure of boric acid H<sub>3</sub>BO<sub>3</sub> and its acidic nature.",
          "Describe the structure of graphite and fullerene (C<sub>60</sub>)."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Compare the chemical properties of group 13 elements: reactivity towards air, acids and alkalis.",
          "Explain the molecular structures of BCl<sub>3</sub>, AlCl<sub>3</sub> (dimer) and SiO<sub>2</sub>.",
          "Explain the chemistry of silicones: preparation, properties and applications.",
          "Write a note on the oxides of nitrogen (N<sub>2</sub>O, NO, N<sub>2</sub>O<sub>3</sub>, NO<sub>2</sub>, N<sub>2</sub>O<sub>5</sub>) with the oxidation state of N in each."]: P.Q(q)
done(P, "C11_Ch09_Elements_of_Group_13_14_and_15", "Elements of Group 13, 14 and 15")
