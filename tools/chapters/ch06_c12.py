from c12 import *
f, axs = plt.subplots(1, 2, figsize=(6.8, 2.7), dpi=200)
t = np.linspace(0, 40, 100); k = 0.0693; a = 1.0
axs[0].plot(t, a * np.exp(-k * t), color="#1F4E79", lw=2); axs[0].set_xlabel("Time (min)", fontsize=9); axs[0].set_ylabel("[R] (mol L⁻¹)", fontsize=9); axs[0].set_title("Graph A", fontsize=10, fontweight="bold")
axs[0].set_xticks([0, 10, 20, 30, 40]); axs[0].set_yticks([0, 0.25, 0.5, 0.75, 1.0]); axs[0].tick_params(labelsize=8)
axs[1].plot(t, math.log(a) - k * t, color="#C00000", lw=2); axs[1].set_xlabel("Time (min)", fontsize=9); axs[1].set_ylabel("ln [R]", fontsize=9); axs[1].set_title("Graph B", fontsize=10, fontweight="bold"); axs[1].tick_params(labelsize=8)
axs[1].set_xticks([0, 10, 20, 30, 40]); axs[1].set_yticks([-3, -2, -1, 0])
for a_ in axs: clean(a_)
f.tight_layout(); f1 = save(f, "kin")

P = new("Chemical Kinetics")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The unit of the rate constant of a first-order reaction is ______.", ["mol L<sup>–1</sup> s<sup>–1</sup>", "s<sup>–1</sup>", "L mol<sup>–1</sup> s<sup>–1</sup>", "mol<sup>2</sup> L<sup>–2</sup> s<sup>–1</sup>"])
P.Q("The half-life of a first-order reaction is ______.", ["proportional to the initial concentration", "inversely proportional to the initial concentration", "independent of the initial concentration", "proportional to the square of the concentration"])
P.Q("For the reaction 2A + B → products, rate = k[A][B]<sup>2</sup>. The overall order is ______.", ["1", "2", "3", "4"])
P.Q("According to the Arrhenius equation, the rate constant k = ______.", ["Ae<sup>–E<sub>a</sub>/RT</sup>", "Ae<sup>E<sub>a</sub>/RT</sup>", "A/E<sub>a</sub>RT", "E<sub>a</sub>e<sup>–A/RT</sup>"])
P.Q("A catalyst increases the rate of a reaction by ______.", ["increasing the activation energy", "decreasing the activation energy", "increasing ΔH", "changing the equilibrium constant"])
P.Q("The slope of the plot of ln [R] versus time for a first-order reaction is ______.", ["k", "–k", "k/2.303", "1/k"])
P.Q("The molecularity of a reaction ______.", ["can be zero", "can be fractional", "is always a whole number", "is determined experimentally"])
P.Q("For a zero-order reaction, the rate is ______.", ["proportional to [R]", "independent of the concentration of the reactant", "proportional to [R]<sup>2</sup>", "inversely proportional to [R]"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The minimum extra energy that the reactants must acquire to form the products is called the ______ energy.")
P.Q("The reaction whose rate is independent of the reactant concentration is called a ______ order reaction.")
P.Q("The rate of the reaction usually doubles for every ______ K rise in temperature.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The order of a reaction can be determined only experimentally.")
P.Q("The half-life of a zero-order reaction is independent of the initial concentration.")
P.Q("The rate constant of a reaction depends on temperature.")
P.sub("Match the pairs:")
P.Q("Match the orders of reaction in Column A with their rate laws in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Zero order", "a. rate = k[A]"), ("2. First order", "b. rate = k"), ("3. Second order", "c. rate = k[A]<sup>2</sup>"), ("4. Pseudo first order", "d. rate = k′[A], where k′ = k[B] (B in large excess)")])
P.sub("Name the following:")
P.Q("The number of reacting species taking part in an elementary reaction.")
P.Q("The factor A in the Arrhenius equation.")
P.sub("Observe the figure and answer:")
P.Q("The graphs show the data of a first-order reaction R → P. Graph A is [R] versus time and Graph B is ln[R] versus time.", keep=True); P.picture(f1, 12.0)
P.parts(["(a) Find the half-life of the reaction from graph A.", "(b) What does the slope of the straight line in graph B give?", "(c) Calculate the rate constant of the reaction."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Define: (a) rate of reaction  (b) rate constant.",
          "Distinguish between the order and the molecularity of a reaction (any two points).",
          "Write the integrated rate law of a first-order reaction and the expression for its half-life.",
          "What is a pseudo first-order reaction? Give one example.",
          "State the collision theory of reaction rates in brief.",
          "What is the activation energy? How does a catalyst affect it?",
          "The rate of a reaction doubles when the concentration of A is doubled and becomes four times when the concentration of B is doubled. Write the rate law and the overall order.",
          "A first-order reaction has k = 0.0693 min<sup>–1</sup>. Calculate its half-life.",
          "Write the units of the rate constant for the zero-order and second-order reactions."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Derive the integrated rate equation for a first-order reaction.",
          "A first-order reaction is 75% complete in 20 minutes. Calculate its rate constant. (log 4 = 0.6021)",
          "Explain the effect of temperature on the rate of a reaction with the help of the Arrhenius equation.",
          "Explain the factors affecting the rate of a chemical reaction.",
          "For a first-order reaction, calculate the time required for 99% completion in terms of its half-life.",
          "Explain the difference between an elementary reaction and a complex reaction. What is the rate-determining step?",
          "Explain the graphical determination of the order of a reaction from the initial rate data."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Derive the integrated rate law and the half-life of a zero-order reaction. Give one example.",
          "The rate constant of a reaction at 300 K is 2 × 10<sup>–3</sup> s<sup>–1</sup> and at 310 K it is 4 × 10<sup>–3</sup> s<sup>–1</sup>. Calculate the activation energy. (R = 8.314 J K<sup>–1</sup> mol<sup>–1</sup>, log 2 = 0.301)",
          "Explain the collision theory and the role of the orientation of molecules, with the energy profile diagram.",
          "The initial concentration of a reactant in a first-order reaction is 0.8 mol L<sup>–1</sup> and the rate constant is 0.0462 min<sup>–1</sup>. Calculate the concentration after 30 minutes."]: P.Q(q)
done(P, "C12_Ch06_Chemical_Kinetics", "Chemical Kinetics")
