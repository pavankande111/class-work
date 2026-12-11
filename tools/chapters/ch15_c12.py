from c12 import *
f, ax = plt.subplots(figsize=(7.4, 1.9), dpi=200); ax.axis("off"); ax.set_xlim(0, 12); ax.set_ylim(-0.3, 2.3)
ax.text(2.0, 1.7, "n H₂N–(CH₂)₆–NH₂", fontsize=11, ha="center", fontweight="bold"); ax.text(2.0, 1.25, "Monomer P", fontsize=8.5, ha="center", color="#C00000")
ax.text(2.0, 0.95, "+", fontsize=13, ha="center", fontweight="bold")
ax.text(2.0, 0.5, "n HOOC–(CH₂)₄–COOH", fontsize=11, ha="center", fontweight="bold"); ax.text(2.0, 0.05, "Monomer Q", fontsize=8.5, ha="center", color="#C00000")
arrow(ax, (4.2, 1.0), (5.5, 1.0)); ax.text(4.85, 1.15, "553 K, high\npressure", fontsize=7.5, ha="center", va="bottom")
ax.text(5.8, 1.35, "–[ NH–(CH₂)₆–NH–CO–(CH₂)₄–CO ]ₙ–", fontsize=11, ha="left", va="center", fontweight="bold")
ax.text(5.8, 0.75, "+ (2n – 1) H₂O", fontsize=11, ha="left", va="center", fontweight="bold"); ax.text(5.8, 0.25, "Polymer R", fontsize=8.5, ha="left", color="#C00000")
f1 = save(f, "nylon")
P = new("Introduction to Polymer Chemistry")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The monomer of polythene is ______.", ["ethene", "propene", "vinyl chloride", "styrene"])
P.Q("Nylon-6,6 is a ______.", ["condensation polymer", "addition polymer", "natural polymer", "thermosetting polymer"])
P.Q("The monomer of natural rubber is ______.", ["isoprene (2-methylbuta-1,3-diene)", "chloroprene", "butadiene", "styrene"])
P.Q("Bakelite is a ______ polymer.", ["thermoplastic", "thermosetting", "elastomer", "fibre"])
P.Q("The polymerisation of ethene is initiated by ______.", ["a free radical initiator such as benzoyl peroxide", "an acid chloride", "a base", "water"])
P.Q("Teflon is the polymer of ______.", ["tetrafluoroethene", "vinyl chloride", "acrylonitrile", "chloroprene"])
P.Q("The vulcanisation of rubber is carried out by heating it with ______.", ["sulphur", "carbon", "oxygen", "chlorine"])
P.Q("The polymer PVC is obtained from ______.", ["CH<sub>2</sub>=CHCl", "CH<sub>2</sub>=CHCN", "CF<sub>2</sub>=CF<sub>2</sub>", "CH<sub>2</sub>=CH<sub>2</sub>"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The small repeating units from which polymers are formed are called ______.")
P.Q("The polymer obtained from ethylene glycol and terephthalic acid is ______ (Terylene).")
P.Q("The initiator commonly used in the free-radical polymerisation is ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Thermosetting polymers can be remoulded again and again on heating.")
P.Q("Polystyrene is an addition polymer.")
P.Q("Natural rubber is a polymer of isoprene.")
P.sub("Match the pairs:")
P.Q("Match the polymers in Column A with their monomers in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Polythene", "a. CH<sub>2</sub>=CH<sub>2</sub>"), ("2. PVC", "b. CH<sub>2</sub>=CHCl"), ("3. Teflon", "c. CF<sub>2</sub>=CF<sub>2</sub>"), ("4. Orlon (polyacrylonitrile)", "d. CH<sub>2</sub>=CHCN")])
P.sub("Name the following:")
P.Q("The process of heating natural rubber with sulphur to improve its elasticity.")
P.Q("The polymer used for making non-stick cookware.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows the formation of a polymer R from two monomers P and Q.", keep=True); P.picture(f1, 14.0)
P.parts(["(a) Name the polymer R.", "(b) Name the type of polymerisation and the type of linkage formed in R.", "(c) Name the small molecule eliminated."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Define: (a) polymer  (b) monomer.",
          "Distinguish between addition and condensation polymerisation.",
          "Distinguish between thermoplastic and thermosetting polymers with an example of each.",
          "Write the structure of the monomer and the polymer of PVC.",
          "What is vulcanisation of rubber? Why is it done?",
          "Write the monomers of nylon-6,6.",
          "What are biodegradable polymers? Give an example.",
          "Write the uses of polythene (LDPE and HDPE).",
          "What is a copolymer? Give one example."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Explain the free-radical addition polymerisation of ethene with the initiation, propagation and termination steps.",
          "Explain the preparation of Bakelite from phenol and formaldehyde.",
          "Explain the classification of polymers on the basis of the source, the structure and the molecular forces.",
          "Explain the structure and properties of natural rubber and synthetic rubber (neoprene).",
          "Write the preparation and uses of Terylene (Dacron).",
          "Explain the degree of polymerisation and the molecular mass of polymers.",
          "Write the preparation, structure and uses of Teflon and polystyrene."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Explain the preparation of nylon-6,6 and nylon-6 with the reactions and uses.",
          "Explain the polymerisation of buta-1,3-diene and the copolymerisation of buta-1,3-diene with styrene (Buna-S).",
          "Explain the environmental problems caused by plastics and the methods of their disposal and recycling.",
          "Explain the types of polymerisation reactions and the Ziegler–Natta catalyst."]: P.Q(q)
done(P, "C12_Ch15_Introduction_to_Polymer_Chemistry", "Introduction to Polymer Chemistry")
