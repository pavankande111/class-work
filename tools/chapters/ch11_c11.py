from c11 import *
# F1: Freundlich isotherm
f, ax = plt.subplots(figsize=(3.6, 2.7), dpi=200)
Pp = np.linspace(0.02, 5, 100); ax.plot(Pp, 2.2 * Pp ** 0.5 / (1 + 0.4 * Pp ** 0.5) , color="#1F4E79", lw=2)
ax.set_xlabel("Pressure (P)", fontsize=9); ax.set_ylabel("x / m", fontsize=9); ax.set_xticks([]); ax.set_yticks([])
for s in ("top", "right"): ax.spines[s].set_visible(False)
f1 = save(f, "iso")
# F2: Tyndall effect
f, ax = canvas(5.2, 2.2)
for x0, lab, beam in [(0.0, "A", False), (3.6, "B", True)]:
    ax.add_patch(Rectangle((x0, 0), 1.8, 1.6, fc="#F2F2F2" if not beam else "#E7E6E6", ec=INK, lw=1.6))
    label(ax, (x0 + 0.9, -0.4), lab, fs=13)
for x in (4.2, 4.5, 4.9, 4.4, 5.0): ax.plot(x, np.random.RandomState(int(x * 10)).uniform(0.3, 1.3), "o", ms=2.2, color="#555")
ax.add_patch(Polygon([(-1.6, 0.75), (0.0, 0.8), (0.0, 0.8), (-1.6, 0.85)], fc="#FFD966", ec="#E6A800")); ax.add_patch(Polygon([(2.0, 0.78), (3.6, 0.78), (3.6, 0.82)], fc="none"))
ax.add_patch(Polygon([(-1.6, 0.8), (3.6, 0.8), (5.4, 0.8)], fc="none", ec="none"))
ax.annotate("", xy=(0.0, 0.8), xytext=(-1.6, 0.8), arrowprops=dict(arrowstyle="-|>", lw=2, color="#E6A800"))
ax.annotate("", xy=(3.6, 0.8), xytext=(1.8, 0.8), arrowprops=dict(arrowstyle="-|>", lw=1.4, color="#E6A800", ls=":"))
ax.plot([3.6, 5.4], [0.8, 0.8], color="#E6A800", lw=4, alpha=0.8, solid_capstyle="butt")
txt(ax, (-0.9, 1.15), "light", fs=8); ax.set_xlim(-2.0, 5.8); ax.set_ylim(-0.9, 2.0)
f2 = save(f, "tyndall")

P = new("Adsorption and Colloids")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The accumulation of molecules of a substance on the surface of a solid is called ______.", ["absorption", "adsorption", "desorption", "sorption only"])
P.Q("Physical adsorption is also known as ______.", ["chemisorption", "physisorption", "ionisation", "occlusion"])
P.Q("Chemisorption is ______.", ["reversible and non-specific", "irreversible and specific", "weak, with low enthalpy", "multilayered"])
P.Q("The size of particles in a colloidal solution is ______.", ["< 1 nm", "1 nm to 1000 nm", "> 1000 nm", "exactly 1 nm"])
P.Q("The scattering of light by colloidal particles is called the ______ effect.", ["Tyndall", "Brownian", "Faraday", "Hardy"])
P.Q("An example of an emulsion is ______.", ["smoke", "milk", "fog", "foam"])
P.Q("The Freundlich adsorption isotherm is x/m = ______.", ["kP<sup>1/n</sup>", "kP<sup>n</sup>", "k/P", "k + P"])
P.Q("The coagulation of a colloid by an electrolyte follows the ______ rule.", ["Hardy–Schulze", "Markovnikov", "Hund", "Le Chatelier"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The substance on whose surface adsorption occurs is called the ______.")
P.Q("The random zig-zag motion of colloidal particles is called ______ motion.")
P.Q("The process of changing a precipitate into a colloidal sol by adding a small amount of electrolyte is called ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Adsorption is an exothermic process.")
P.Q("The extent of adsorption of a gas decreases with an increase in temperature in physisorption.")
P.Q("Lyophobic sols are more stable than lyophilic sols.")
P.sub("Match the pairs:")
P.Q("Match the colloids in Column A with the dispersed phase / dispersion medium in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Smoke", "a. Liquid in gas"), ("2. Fog", "b. Solid in gas"), ("3. Milk", "c. Liquid in liquid"), ("4. Gold sol", "d. Solid in liquid")])
P.sub("Name the following:")
P.Q("The movement of colloidal particles under an electric field.")
P.Q("The substance that increases the rate of a reaction without being consumed.")
P.sub("Observe the figure and answer:")
P.Q("The graph shows the adsorption isotherm of a gas on a solid at a fixed temperature.", keep=True); P.picture(f1, 6.0)
P.parts(["(a) Name the isotherm.", "(b) What happens to x/m at high pressure?"])
P.Q("A beam of light is passed through two vessels A and B. The path of the beam is visible only in B.", keep=True); P.picture(f2, 8.5)
P.parts(["(a) Which vessel contains a colloidal solution?", "(b) Name the phenomenon observed."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Distinguish between adsorption and absorption.",
          "Distinguish between physisorption and chemisorption (any two points).",
          "Write any two applications of adsorption.",
          "What is catalysis? Distinguish between homogeneous and heterogeneous catalysis.",
          "What are lyophilic and lyophobic sols? Give one example of each.",
          "What is the Tyndall effect? Why is it seen only in colloids?",
          "State the Hardy–Schulze rule.",
          "What are emulsions? Give an example of each type (O/W and W/O).",
          "Write the Freundlich equation and state the meaning of each symbol."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Explain the factors affecting the adsorption of gases on solids.",
          "Explain the Freundlich adsorption isotherm with the help of a graph.",
          "Explain the adsorption theory of heterogeneous catalysis.",
          "Explain the preparation of colloids by the dispersion and the condensation methods (one method each).",
          "Explain the Brownian movement and its importance for the stability of colloids.",
          "Describe the electrophoresis and electro-osmosis of colloidal particles.",
          "Write a note on the classification of colloids based on the physical states of the dispersed phase and the dispersion medium."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["What are enzymes? Explain the characteristics of enzyme catalysis with two examples.",
          "Explain the purification of colloidal solutions by dialysis with a diagram.",
          "Explain the cleansing action of soaps and detergents on the basis of micelle formation.",
          "Write the differences between true solutions, colloidal solutions and suspensions on the basis of particle size, filterability and Tyndall effect."]: P.Q(q)
done(P, "C11_Ch11_Adsorption_and_Colloids", "Adsorption and Colloids")
