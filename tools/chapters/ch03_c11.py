from c11 import *
# F1: TLC plate
f, ax = canvas(3.2, 3.2)
ax.add_patch(Rectangle((0, 0), 4, 10, fc="#FAFAFA", ec=INK, lw=1.6))
line(ax, (0, 1), (4, 1), lw=1.2, ls="--"); line(ax, (0, 9), (4, 9), lw=1.2, ls="--")
txt(ax, (4.1, 9), "solvent front", fs=8, ha="left"); txt(ax, (4.1, 1), "baseline", fs=8, ha="left")
for x, d, lab in [(1.3, 2.4, "A"), (2.7, 4.8, "B")]:
    ax.add_patch(Ellipse((x, 1 + d), 0.7, 0.55, fc="#C55A11", ec=INK, lw=1)); label(ax, (x, 1 + d), "", fs=10)
    txt(ax, (x, 1 + d + 0.75), lab, fs=11, fontweight="bold", color="#C00000")
    ax.add_patch(Ellipse((x, 1), 0.3, 0.25, fc="#222", ec="none"))
arrow(ax, (-0.5, 1), (-0.5, 9), style="<|-|>"); txt(ax, (-1.35, 5), "8.0 cm", fs=8)
ax.set_xlim(-2.4, 6.3); ax.set_ylim(-0.6, 10.6)
f1 = save(f, "tlc")

P = new("Some Analytical Techniques")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("Sublimation is used to purify ______.", ["sugar", "camphor", "salt", "sand"])
P.Q("Fractional distillation is used to separate liquids whose boiling points ______.", ["are very different", "are close to each other", "are above 200 °C", "are the same"])
P.Q("Steam distillation is used for liquids that are ______.", ["miscible with water", "immiscible with water and volatile in steam", "non-volatile", "soluble in all solvents"])
P.Q("In paper chromatography, the stationary phase is ______.", ["the solvent", "water held in the paper", "the sample", "air"])
P.Q("The R<sub>f</sub> value is always ______.", ["greater than 1", "equal to 1", "less than 1", "negative"])
P.Q("The technique used to separate a mixture of coloured plant pigments is ______.", ["filtration", "chromatography", "sublimation", "crystallisation"])
P.Q("Aniline (b.p. 457 K) is purified from impurities by ______.", ["simple distillation", "steam distillation", "sublimation", "crystallisation"])
P.Q("Differential extraction uses the ______ of the compound in two immiscible solvents.", ["density", "solubility", "melting point", "colour"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The funnel used for filtration under reduced pressure is called a ______ funnel.")
P.Q("The solid obtained on cooling a hot saturated solution is called ______.")
P.Q("In thin layer chromatography, the stationary phase is a thin layer of ______ or alumina.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("A mixture of ammonium chloride and sodium chloride can be separated by sublimation.")
P.Q("The R<sub>f</sub> value is the ratio of the distance moved by the solvent to the distance moved by the solute.")
P.Q("Simple distillation is used to separate liquids with a large difference in boiling points.")
P.sub("Match the pairs:")
P.Q("Match the mixtures in Column A with the separation techniques in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Camphor and sand", "a. Fractional distillation"), ("2. Plant pigments", "b. Sublimation"), ("3. Benzene and toluene (close boiling points)", "c. Steam distillation"), ("4. Aniline and water", "d. Chromatography")], widths=[7.0, 10.0])
P.sub("Name the following:")
P.Q("The technique based on the separation of components between a stationary phase and a mobile phase.")
P.Q("The process of converting a solid directly into vapour on heating.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows a TLC plate after development. The solvent front moved 8.0 cm from the baseline. Spot A moved 2.4 cm and spot B moved 4.8 cm.", keep=True); P.picture(f1, 6.0)
P.parts(["(a) Which component is more strongly adsorbed on the plate, A or B?", "(b) Calculate the R<sub>f</sub> values of A and B."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["What is crystallisation? Write the steps involved.",
          "What is sublimation? Name two substances that can be purified by it.",
          "Define R<sub>f</sub> value. Write its formula.",
          "Distinguish between simple distillation and fractional distillation.",
          "What is the principle of steam distillation? Give one example.",
          "State the principle of paper chromatography.",
          "Why is a Buchner funnel used in filtration?",
          "Why is anhydrous sodium sulphate added after solvent extraction?",
          "A compound moved 3 cm while the solvent moved 6 cm on a chromatography paper. Find its R<sub>f</sub> value."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Describe the process of purification of a solid by crystallisation with the filtration steps.",
          "Explain the principle and the process of simple distillation with a diagram.",
          "Explain the principle of differential (solvent) extraction using a separating funnel.",
          "Describe the process of column chromatography.",
          "Explain the technique of thin layer chromatography (TLC) and the calculation of R<sub>f</sub>.",
          "How can a mixture of benzoic acid and sodium chloride be separated? Explain.",
          "Write a note on fractional distillation of a mixture of two miscible liquids."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Explain the principles and applications of chromatographic techniques. Describe paper chromatography with a diagram.",
          "A mixture contains naphthalene, sodium chloride and sand. Describe how you will separate the three components.",
          "Explain the theory of distillation under reduced pressure and give one example where it is used.",
          "In a TLC experiment, three spots appear at 1.5 cm, 3.0 cm and 4.5 cm from the baseline when the solvent front is at 6.0 cm. Calculate the R<sub>f</sub> value of each and state which component moves fastest."]: P.Q(q)
done(P, "C11_Ch03_Some_Analytical_Techniques", "Some Analytical Techniques")
