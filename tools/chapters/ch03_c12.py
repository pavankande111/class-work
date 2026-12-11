from c12 import *
# strong acid / strong base titration: 25 mL 0.1 M HCl vs 0.1 M NaOH
V = np.linspace(0, 50, 1000); pH = []
for v in V:
    nH = 25 * 0.1 - v * 0.1; vt = 25 + v
    if abs(nH) < 1e-9: pH.append(7.0)
    elif nH > 0: pH.append(-math.log10(nH / vt))
    else: pH.append(14 + math.log10(-nH / vt))
f, ax = plt.subplots(figsize=(3.9, 2.9), dpi=200)
ax.plot(V, pH, color="#1F4E79", lw=2); ax.axhline(7, color="#999", lw=0.8, ls=":"); ax.axvline(25, color="#999", lw=0.8, ls=":")
ax.set_xlabel("Volume of NaOH added (mL)", fontsize=9); ax.set_ylabel("pH", fontsize=9); ax.set_xticks([0, 10, 20, 25, 30, 40, 50]); ax.set_yticks(range(0, 15, 2)); ax.tick_params(labelsize=8); ax.set_ylim(0, 14); clean(ax)
f1 = save(f, "titr")

P = new("Ionic Equilibria")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("According to the Arrhenius theory, an acid is a substance that gives ______ ions in water.", ["OH<sup>–</sup>", "H<sup>+</sup>", "Na<sup>+</sup>", "Cl<sup>–</sup>"])
P.Q("The conjugate base of H<sub>2</sub>SO<sub>4</sub> is ______.", ["SO<sub>4</sub><sup>2–</sup>", "HSO<sub>4</sub><sup>–</sup>", "H<sub>3</sub>SO<sub>4</sub><sup>+</sup>", "OH<sup>–</sup>"])
P.Q("The pH of a 0.001 M HCl solution is ______.", ["1", "2", "3", "11"])
P.Q("The ionic product of water (K<sub>w</sub>) at 298 K is ______.", ["10<sup>–7</sup>", "10<sup>–14</sup>", "10<sup>–1</sup>", "10<sup>7</sup>"])
P.Q("The pH of an aqueous solution of CH<sub>3</sub>COONa is ______.", ["less than 7", "equal to 7", "greater than 7", "equal to zero"])
P.Q("The common ion effect ______ the dissociation of a weak electrolyte.", ["increases", "decreases", "does not alter", "doubles"])
P.Q("The solubility product of a sparingly soluble salt AB is 4 × 10<sup>–10</sup>. Its solubility is ______.", ["2 × 10<sup>–5</sup> M", "4 × 10<sup>–5</sup> M", "2 × 10<sup>–10</sup> M", "4 × 10<sup>–10</sup> M"])
P.Q("An acidic buffer is a mixture of ______.", ["a weak acid and its salt with a strong base", "a strong acid and its salt", "a weak base and its salt", "a strong acid and a strong base"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The pH of pure water at 298 K is ______.")
P.Q("According to the Lewis theory, a base is an electron-pair ______.")
P.Q("The salt of a strong acid and a weak base gives an ______ solution on hydrolysis.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("A strong electrolyte is completely ionised in aqueous solution.")
P.Q("The pH of a solution increases when its H<sup>+</sup> ion concentration increases.")
P.Q("Ammonium chloride solution is basic in nature.")
P.sub("Match the pairs:")
P.Q("Match the salts in Column A with the nature of their aqueous solutions in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. NaCl", "a. Acidic"), ("2. NH<sub>4</sub>Cl", "b. Basic"), ("3. CH<sub>3</sub>COONa", "c. Neutral"), ("4. Na<sub>2</sub>CO<sub>3</sub>", "d. Basic (hydrolysis of the anion)")])
P.sub("Name the following:")
P.Q("A solution that resists a change in its pH on the addition of a small amount of acid or base.")
P.Q("The equilibrium constant for the dissolution of a sparingly soluble ionic compound.")
P.sub("Observe the figure and answer:")
P.Q("The graph shows the titration curve when 25 mL of 0.1 M HCl is titrated against 0.1 M NaOH.", keep=True); P.picture(f1, 7.0)
P.parts(["(a) What is the pH at the equivalence point and what volume of NaOH is needed?", "(b) Suggest a suitable indicator for this titration."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Define pH and pOH. Write the relation between them at 298 K.",
          "Distinguish between strong and weak electrolytes with one example each.",
          "State Ostwald’s dilution law.",
          "What is the common ion effect? Give one example.",
          "Define a buffer solution. Give one example of an acidic buffer and one of a basic buffer.",
          "Calculate the pH of 0.01 M HCl and of 0.01 M NaOH.",
          "Write the expression for the solubility product of Ca<sub>3</sub>(PO<sub>4</sub>)<sub>2</sub> in terms of its solubility s.",
          "What are conjugate acid–base pairs? Identify them in NH<sub>3</sub> + H<sub>2</sub>O ⇌ NH<sub>4</sub><sup>+</sup> + OH<sup>–</sup>.",
          "Why does the aqueous solution of Na<sub>2</sub>CO<sub>3</sub> turn red litmus blue?"]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Explain the Bronsted–Lowry concept of acids and bases with examples.",
          "Calculate the pH of a 0.1 M acetic acid solution. (K<sub>a</sub> = 1.8 × 10<sup>–5</sup>)",
          "Calculate the solubility of AgCl in water. (K<sub>sp</sub> = 1.8 × 10<sup>–10</sup>)",
          "Explain the hydrolysis of the salt of a weak acid and a strong base with the example of CH<sub>3</sub>COONa.",
          "Explain the action of an acidic buffer (CH<sub>3</sub>COOH / CH<sub>3</sub>COONa) on the addition of a small amount of a strong acid and a strong base.",
          "Will a precipitate of AgCl form if 10 mL of 10<sup>–4</sup> M AgNO<sub>3</sub> is mixed with 10 mL of 10<sup>–4</sup> M NaCl? (K<sub>sp</sub> of AgCl = 1.8 × 10<sup>–10</sup>)",
          "Explain the self-ionisation of water and derive the relation pH + pOH = 14 at 298 K."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Explain the Henderson–Hasselbalch equation for an acidic buffer. Calculate the pH of a buffer containing 0.1 M CH<sub>3</sub>COOH and 0.1 M CH<sub>3</sub>COONa. (pK<sub>a</sub> = 4.74)",
          "Explain the Lewis concept of acids and bases. Classify BF<sub>3</sub>, NH<sub>3</sub>, H<sup>+</sup> and OH<sup>–</sup> as Lewis acids or bases.",
          "Explain the application of the solubility product in the precipitation of group II and group III cations in qualitative analysis.",
          "Explain the pH changes during the titration of a strong acid with a strong base and name the types of indicators used."]: P.Q(q)
done(P, "C12_Ch03_Ionic_Equilibria", "Ionic Equilibria")
