from c11 import *
f, axs = plt.subplots(1, 3, figsize=(6.6, 2.2), dpi=200)
ang = np.deg2rad(np.arange(90, 450, 60))
for k, a in enumerate(axs):
    xs, ys = np.cos(ang), np.sin(ang)
    a.set_aspect("equal"); a.axis("off"); a.set_xlim(-1.5, 1.5); a.set_ylim(-1.4, 1.4)
    for i in range(6):
        j = (i + 1) % 6
        a.plot([xs[i], xs[j]], [ys[i], ys[j]], "k-", lw=1.6)
    if k < 2:
        for i in range(k, 6, 2):
            j = (i + 1) % 6; mx, my = (xs[i] + xs[j]) / 2, (ys[i] + ys[j]) / 2
            dx, dy = xs[j] - xs[i], ys[j] - ys[i]
            nx, ny = -dy, dx; n = np.hypot(nx, ny); nx, ny = nx / n, ny / n
            if nx * mx + ny * my > 0: nx, ny = -nx, -ny
            a.plot([xs[i] + nx * 0.15 + dx * 0.1, xs[j] + nx * 0.15 - dx * 0.1], [ys[i] + ny * 0.15 + dy * 0.1, ys[j] + ny * 0.15 - dy * 0.1], "k-", lw=1.6)
    else:
        a.add_patch(plt.Circle((0, 0), 0.6, fill=False, ec="k", lw=1.6))
    a.text(0, -1.38, "PQR"[k], ha="center", fontsize=12, fontweight="bold", color="#C00000")
f.tight_layout(); f1 = f"{T}/benz.png"; f.savefig(f1, bbox_inches="tight", pad_inches=0.05); plt.close(f)

P = new("Hydrocarbons")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The general formula of alkenes is ______.", ["C<sub>n</sub>H<sub>2n+2</sub>", "C<sub>n</sub>H<sub>2n</sub>", "C<sub>n</sub>H<sub>2n–2</sub>", "C<sub>n</sub>H<sub>n</sub>"])
P.Q("The reaction of an alkyl halide with sodium metal in dry ether is called the ______ reaction.", ["Wurtz", "Kolbe", "Friedel–Crafts", "Sandmeyer"])
P.Q("The addition of HBr to propene in the absence of peroxide follows ______ rule.", ["Markovnikov’s", "anti-Markovnikov’s", "Saytzeff’s", "Hund’s"])
P.Q("The C–C bond length in benzene is ______.", ["154 pm", "134 pm", "139 pm", "120 pm"])
P.Q("Ethyne on passing through a red-hot iron tube at 873 K gives ______.", ["ethane", "benzene", "ethene", "toluene"])
P.Q("The hybridisation of carbon in benzene is ______.", ["sp", "sp<sup>2</sup>", "sp<sup>3</sup>", "sp<sup>3</sup>d"])
P.Q("The catalyst used in the Friedel–Crafts reaction is ______.", ["anhydrous AlCl<sub>3</sub>", "Ni", "Pd/BaSO<sub>4</sub>", "Pt"])
P.Q("Which of the following shows geometrical isomerism?", ["but-1-ene", "but-2-ene", "propene", "ethene"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The hydrogenation of alkenes in the presence of Ni at 573 K is called the ______ reaction.")
P.Q("Alkynes are hydrocarbons containing a carbon–carbon ______ bond.")
P.Q("The molecular formula of benzene is ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Alkanes undergo addition reactions.")
P.Q("Benzene undergoes electrophilic substitution reactions.")
P.Q("Terminal alkynes are acidic in nature.")
P.sub("Match the pairs:")
P.Q("Match the reactions in Column A with the reagents in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Nitration of benzene", "a. Conc. HNO<sub>3</sub> + conc. H<sub>2</sub>SO<sub>4</sub>"), ("2. Sulphonation of benzene", "b. Fuming H<sub>2</sub>SO<sub>4</sub>"), ("3. Halogenation of benzene", "c. Cl<sub>2</sub> / anhydrous FeCl<sub>3</sub>"), ("4. Friedel–Crafts alkylation", "d. CH<sub>3</sub>Cl / anhydrous AlCl<sub>3</sub>")])
P.sub("Name the following:")
P.Q("The reaction used to prepare alkanes by heating a sodium salt of a carboxylic acid with soda lime.")
P.Q("The hydrocarbon with the molecular formula C<sub>6</sub>H<sub>6</sub> that has a delocalised π electron cloud.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows three ways, P, Q and R, of representing the benzene molecule.", keep=True); P.picture(f1, 11.0)
P.parts(["(a) Which two structures are the Kekulé structures?", "(b) Which structure shows the delocalisation of electrons?", "(c) What is the name given to structures P and Q with respect to each other?"])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["State Markovnikov’s rule with an example.",
          "Write the equation of the Wurtz reaction for the preparation of ethane.",
          "How will you convert ethene into ethane? Write the equation and the conditions.",
          "Write the IUPAC names of (a) CH<sub>3</sub>–C≡C–CH<sub>3</sub>  (b) CH<sub>2</sub>=CH–CH<sub>2</sub>–CH<sub>3</sub>.",
          "What is the Huckel rule? Apply it to benzene.",
          "Write the conformations of ethane. Which is more stable?",
          "What is the product when ethyne is treated with water in the presence of HgSO<sub>4</sub> and dilute H<sub>2</sub>SO<sub>4</sub>?",
          "Why is benzene more stable than the hypothetical cyclohexatriene?",
          "Write the structures of the products of the complete combustion of methane."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Explain the preparation of alkanes by the Wurtz reaction and by the decarboxylation of a carboxylic acid salt.",
          "Explain the geometrical isomerism in but-2-ene with structures.",
          "Explain the addition of HBr to propene in the presence and in the absence of peroxide.",
          "Explain the acidic character of terminal alkynes with a reaction.",
          "Explain the nitration, halogenation and sulphonation of benzene with equations.",
          "Explain the free radical mechanism of the chlorination of methane.",
          "Write a note on the aromaticity of benzene, naphthalene and pyridine according to the Huckel rule."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Explain the structure of benzene on the basis of resonance and the molecular orbital picture.",
          "Explain the mechanism of the electrophilic substitution of benzene (nitration).",
          "Explain the following reactions of alkenes: ozonolysis, hydroboration–oxidation, and oxidation by cold dilute KMnO<sub>4</sub>.",
          "Write the preparation of alkynes from calcium carbide and from vicinal dihalides."]: P.Q(q)
done(P, "C11_Ch15_Hydrocarbons", "Hydrocarbons")
