from c12 import *
f, ax = plt.subplots(figsize=(7.2, 2.6), dpi=200)
ax.set_xscale("log"); ax.set_xlim(0.05, 3e5); ax.set_ylim(0, 3); ax.set_yticks([])
for s in ("left", "top", "right"): ax.spines[s].set_visible(False)
ax.axvspan(1, 100, color="#FFE699", alpha=0.7); ax.text(10, 2.7, "nano range (1–100 nm)", ha="center", fontsize=9)
items = [(0.1, "A"), (2, "B"), (80, "C"), (7000, "D"), (80000, "E")]
names = {"A": "hydrogen atom", "B": "DNA double helix", "C": "typical virus", "D": "red blood cell", "E": "human hair"}
sizes = {"A": "~0.1 nm", "B": "~2 nm (width)", "C": "~80 nm", "D": "~7 µm", "E": "~80 µm"}
for i, (x, k) in enumerate(items):
    y = 0.6 + (i % 2) * 0.9
    ax.plot([x, x], [0, y], color="#1F4E79", lw=1.2); ax.plot(x, y, "o", color="#C00000", ms=6)
    ax.text(x, y + 0.2, f"{k}: {names[k]}\n{sizes[k]}", ha="center", va="bottom", fontsize=7.5)
ax.set_xlabel("Size (nm, logarithmic scale)", fontsize=9); ax.tick_params(labelsize=8)
f1 = save(f, "scale")
P = new("Green Chemistry and Nanochemistry")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The size range of nanoparticles is ______.", ["1–100 nm", "100–1000 nm", "0.01–0.1 nm", "1–100 µm"])
P.Q("One nanometre is equal to ______ metre.", ["10<sup>–6</sup>", "10<sup>–9</sup>", "10<sup>–10</sup>", "10<sup>–12</sup>"])
P.Q("Which of the following is a principle of green chemistry?", ["Prevention of waste", "Use of hazardous solvents", "Maximum use of non-renewable feedstock", "Production of by-products"])
P.Q("Atom economy is calculated as ______.", ["(mass of desired product / total mass of reactants) × 100", "(total mass of reactants / mass of desired product) × 100", "mass of by-products × 100", "yield × 100"])
P.Q("The allotrope of carbon that is a hollow sphere (C<sub>60</sub>) is called ______.", ["graphite", "fullerene", "graphene", "diamond"])
P.Q("The bottom-up approach for the synthesis of nanomaterials is ______.", ["ball milling", "sol–gel process", "lithography", "grinding"])
P.Q("The solvent regarded as green is ______.", ["benzene", "carbon tetrachloride", "supercritical CO<sub>2</sub>", "chloroform"])
P.Q("Carbon nanotubes are cylindrical forms of ______.", ["graphene sheets", "diamond", "silicon", "fullerene C<sub>60</sub> only"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The branch of chemistry that deals with the design of chemical products and processes that reduce or eliminate hazardous substances is called ______ chemistry.")
P.Q("The size of a nanoparticle is measured in ______.")
P.Q("The two-dimensional single sheet of carbon atoms arranged in a hexagonal lattice is called ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The properties of nanomaterials differ from those of the bulk material.")
P.Q("A reaction with 100% atom economy produces no by-products.")
P.Q("Green chemistry encourages the use of renewable raw materials.")
P.sub("Match the pairs:")
P.Q("Match the nanomaterials in Column A with their use in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Silver nanoparticles", "a. Antibacterial coatings"), ("2. Carbon nanotubes", "b. Strong light-weight composites"), ("3. Titanium dioxide nanoparticles", "c. Sunscreens and self-cleaning glass"), ("4. Gold nanoparticles", "d. Drug delivery and diagnostics")])
P.sub("Name the following:")
P.Q("The first principle of green chemistry.")
P.Q("The phenomenon in which the colour of a nanoparticle depends on its size.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows the sizes of some objects on a logarithmic scale. The nano range is shaded.", keep=True); P.picture(f1, 14.0)
P.parts(["(a) Which of the objects A to E lie in the nano range?", "(b) How many times larger is the width of the human hair (E) than the virus (C)?"])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["What is green chemistry? State any two of its goals.",
          "Define atom economy. Why is it important?",
          "What are nanomaterials? Give two examples.",
          "Write the 12 principles of green chemistry (any four).",
          "Distinguish between the top-down and the bottom-up approaches of nanomaterial synthesis.",
          "Why do the properties of nanoparticles differ from those of the bulk material?",
          "What are fullerenes? Give the structure of C<sub>60</sub> in brief.",
          "Give two examples of the use of green solvents in place of hazardous organic solvents.",
          "Calculate the atom economy of the reaction CH<sub>2</sub>=CH<sub>2</sub> + H<sub>2</sub> → CH<sub>3</sub>CH<sub>3</sub>."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Explain the principles of green chemistry: prevention of waste, atom economy and less hazardous chemical synthesis.",
          "Explain the green synthesis of adipic acid / ibuprofen and the improvement in atom economy.",
          "Explain the carbon nanotubes: structure, types and uses.",
          "Explain the sol–gel method for the synthesis of nanoparticles.",
          "Explain the applications of nanochemistry in medicine, electronics and environment.",
          "Calculate the atom economy of the reaction: C<sub>2</sub>H<sub>5</sub>OH + CH<sub>3</sub>COOH → CH<sub>3</sub>COOC<sub>2</sub>H<sub>5</sub> + H<sub>2</sub>O. (C = 12, H = 1, O = 16)",
          "Explain the unique properties of nanomaterials: optical, electrical, magnetic and catalytic."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Explain how the use of microwave and ultrasound in synthesis is a green chemistry approach.",
          "Explain the preparation and applications of graphene and fullerenes.",
          "Write a note on the risks and the toxicity associated with nanomaterials.",
          "Discuss the importance of green chemistry in industry and daily life with four examples."]: P.Q(q)
done(P, "C12_Ch16_Green_Chemistry_and_Nanochemistry", "Green Chemistry and Nanochemistry")
