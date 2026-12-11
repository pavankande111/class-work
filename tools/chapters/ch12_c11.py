from c11 import *
# F1: concentration vs time for N2O4 <=> 2NO2-type approach to equilibrium
f, ax = plt.subplots(figsize=(3.9, 2.8), dpi=200)
t = np.linspace(0, 10, 200); A = 0.4 + 0.6 * np.exp(-0.6 * t); B = 0.8 * (1 - np.exp(-0.6 * t)) * 0.75 + 0.0
B = 1.0 - A
ax.plot(t, A, color="#1F4E79", lw=2); ax.plot(t, 1 - A, color="#C00000", lw=2)
ax.axvline(6.5, color="#777", lw=1, ls="--"); ax.text(6.6, 0.95, "t", fontsize=9)
ax.text(1.0, 0.82, "A", color="#1F4E79", fontsize=12, fontweight="bold"); ax.text(1.0, 0.25, "B", color="#C00000", fontsize=12, fontweight="bold")
ax.set_xlabel("Time", fontsize=9); ax.set_ylabel("Concentration", fontsize=9); ax.set_xticks([]); ax.set_yticks([]); ax.set_ylim(0, 1.05)
for s in ("top", "right"): ax.spines[s].set_visible(False)
f1 = save(f, "eq")

P = new("Chemical Equilibrium")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("At equilibrium, the rate of the forward reaction is ______ the rate of the backward reaction.", ["greater than", "less than", "equal to", "double"])
P.Q("The equilibrium constant K<sub>c</sub> for N<sub>2</sub> + 3H<sub>2</sub> ⇌ 2NH<sub>3</sub> is ______.", ["[NH<sub>3</sub>]<sup>2</sup> / ([N<sub>2</sub>][H<sub>2</sub>]<sup>3</sup>)", "[N<sub>2</sub>][H<sub>2</sub>]<sup>3</sup> / [NH<sub>3</sub>]<sup>2</sup>", "[NH<sub>3</sub>] / ([N<sub>2</sub>][H<sub>2</sub>])", "[NH<sub>3</sub>]<sup>2</sup> / [N<sub>2</sub>][H<sub>2</sub>]"])
P.Q("The relation between K<sub>p</sub> and K<sub>c</sub> is ______.", ["K<sub>p</sub> = K<sub>c</sub>(RT)<sup>Δn</sup>", "K<sub>p</sub> = K<sub>c</sub>/(RT)<sup>Δn</sup>", "K<sub>p</sub> = K<sub>c</sub> + RT", "K<sub>p</sub> = K<sub>c</sub> × Δn"])
P.Q("For which reaction is K<sub>p</sub> = K<sub>c</sub>?", ["N<sub>2</sub> + 3H<sub>2</sub> ⇌ 2NH<sub>3</sub>", "H<sub>2</sub> + I<sub>2</sub> ⇌ 2HI", "PCl<sub>5</sub> ⇌ PCl<sub>3</sub> + Cl<sub>2</sub>", "2SO<sub>2</sub> + O<sub>2</sub> ⇌ 2SO<sub>3</sub>"])
P.Q("A catalyst ______ the equilibrium constant.", ["increases", "decreases", "does not change", "doubles"])
P.Q("If Q<sub>c</sub> < K<sub>c</sub>, the reaction proceeds ______.", ["in the forward direction", "in the backward direction", "no change", "stops"])
P.Q("Increasing the pressure on N<sub>2</sub> + 3H<sub>2</sub> ⇌ 2NH<sub>3</sub> shifts the equilibrium ______.", ["towards the products", "towards the reactants", "does not shift", "randomly"])
P.Q("Which of the following is a heterogeneous equilibrium?", ["N<sub>2</sub> + 3H<sub>2</sub> ⇌ 2NH<sub>3</sub>", "CaCO<sub>3</sub>(s) ⇌ CaO(s) + CO<sub>2</sub>(g)", "H<sub>2</sub> + I<sub>2</sub> ⇌ 2HI", "2NO ⇌ N<sub>2</sub> + O<sub>2</sub>"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The law that relates the rate of a reaction to the active masses of the reactants is the law of ______.")
P.Q("The principle used to predict the effect of changes on an equilibrium is ______ principle.")
P.Q("For the reaction A + B ⇌ C + D, K<sub>c</sub> = ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("A chemical equilibrium is dynamic in nature.")
P.Q("The value of K<sub>c</sub> depends on the initial concentrations of the reactants.")
P.Q("Pure solids and liquids do not appear in the expression of the equilibrium constant.")
P.sub("Match the pairs:")
P.Q("Match the changes in Column A with their effect in Column B for the exothermic reaction N<sub>2</sub> + 3H<sub>2</sub> ⇌ 2NH<sub>3</sub>.", keep=True)
P.table([("Column A", "Column B"), ("1. Increase in temperature", "a. Yield of NH<sub>3</sub> increases (fewer gas moles on the product side)"), ("2. Increase in pressure", "b. Yield of NH<sub>3</sub> decreases (reaction is exothermic)"), ("3. Addition of N<sub>2</sub>", "c. Added N<sub>2</sub> is partly consumed by the forward reaction"), ("4. Addition of catalyst", "d. No shift; the equilibrium is attained faster")])
P.sub("Name the following:")
P.Q("The industrial process for the manufacture of ammonia from N<sub>2</sub> and H<sub>2</sub>.")
P.Q("The quotient obtained by using non-equilibrium concentrations in the equilibrium expression.")
P.sub("Observe the figure and answer:")
P.Q("The graph shows the change of concentration with time for a reversible reaction in a closed vessel. A and B are a reactant and a product.", keep=True); P.picture(f1, 7.0)
P.parts(["(a) What happens to the concentrations after time t?", "(b) Is the reaction at rest after time t? Explain."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["State the law of mass action.",
          "Write the expressions for K<sub>c</sub> and K<sub>p</sub> for 2SO<sub>2</sub> + O<sub>2</sub> ⇌ 2SO<sub>3</sub>.",
          "State Le Chatelier’s principle.",
          "Distinguish between homogeneous and heterogeneous equilibria with an example of each.",
          "At equilibrium the concentrations in N<sub>2</sub> + 3H<sub>2</sub> ⇌ 2NH<sub>3</sub> are [N<sub>2</sub>] = 0.5 M, [H<sub>2</sub>] = 1.0 M and [NH<sub>3</sub>] = 2.0 M. Calculate K<sub>c</sub>.",
          "Find Δn for the reaction 2NH<sub>3</sub> ⇌ N<sub>2</sub> + 3H<sub>2</sub> and the relation between K<sub>p</sub> and K<sub>c</sub>.",
          "Write the characteristics of the equilibrium constant (any two).",
          "What is the effect of a catalyst on the equilibrium? Give a reason.",
          "Write the K<sub>c</sub> expression for CaCO<sub>3</sub>(s) ⇌ CaO(s) + CO<sub>2</sub>(g)."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Explain the characteristics of chemical equilibrium.",
          "For H<sub>2</sub> + I<sub>2</sub> ⇌ 2HI, K<sub>c</sub> = 50 at a given temperature. If [H<sub>2</sub>] = [I<sub>2</sub>] = 0.1 M at equilibrium, find [HI].",
          "Explain the effect of concentration, pressure and temperature on the equilibrium N<sub>2</sub> + 3H<sub>2</sub> ⇌ 2NH<sub>3</sub> (ΔH = –92 kJ).",
          "The equilibrium constant K<sub>c</sub> of a reaction is 4 and the reaction quotient Q<sub>c</sub> is 1. In which direction will the reaction proceed? Explain.",
          "Calculate K<sub>p</sub> for N<sub>2</sub> + 3H<sub>2</sub> ⇌ 2NH<sub>3</sub> at 500 K if K<sub>c</sub> = 0.5. (R = 0.0821 L atm K<sup>–1</sup> mol<sup>–1</sup>)",
          "Explain the equilibrium in physical processes: solid–liquid and liquid–vapour with examples.",
          "Explain the application of equilibrium constant in predicting the extent of a reaction."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Explain the conditions for the maximum yield of ammonia in the Haber process on the basis of Le Chatelier’s principle.",
          "Explain the conditions for the maximum yield of SO<sub>3</sub> in the contact process.",
          "In the reaction PCl<sub>5</sub> ⇌ PCl<sub>3</sub> + Cl<sub>2</sub>, 1 mol of PCl<sub>5</sub> is heated in a 1 L vessel and at equilibrium 0.4 mol of PCl<sub>5</sub> remains. Find the concentrations of PCl<sub>3</sub> and Cl<sub>2</sub> and K<sub>c</sub>.",
          "Derive the expression for K<sub>c</sub> for a general reaction aA + bB ⇌ cC + dD using the law of mass action."]: P.Q(q)
done(P, "C11_Ch12_Chemical_Equilibrium", "Chemical Equilibrium")
