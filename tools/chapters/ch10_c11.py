from c11 import *
f, axs = plt.subplots(1, 2, figsize=(6.6, 2.6), dpi=200)
V = np.linspace(0.6, 4.0, 100)
axs[0].plot(V, 2.0 / V, color="#1F4E79", lw=1.8); axs[0].plot(V, 3.5 / V, color="#C00000", lw=1.8)
axs[0].text(3.3, 0.78, "T₁", color="#1F4E79", fontsize=10, fontweight="bold"); axs[0].text(3.3, 1.32, "T₂", color="#C00000", fontsize=10, fontweight="bold")
axs[0].set_xlabel("Volume (V)", fontsize=9); axs[0].set_ylabel("Pressure (P)", fontsize=9); axs[0].set_title("Graph A", fontsize=10, fontweight="bold"); axs[0].set_xticks([]); axs[0].set_yticks([])
Tt = np.linspace(-273.15, 150, 50)
axs[1].plot(Tt, (Tt + 273.15) * 0.01, color="#1F4E79", lw=1.8); axs[1].plot(Tt, (Tt + 273.15) * 0.018, color="#C00000", lw=1.8)
axs[1].axvline(-273.15, color="#999", lw=0.8, ls=":"); axs[1].set_xlabel("Temperature (°C)", fontsize=9); axs[1].set_ylabel("Volume (V)", fontsize=9); axs[1].set_title("Graph B", fontsize=10, fontweight="bold")
axs[1].set_xticks([-273.15, 0]); axs[1].set_xticklabels(["–273.15", "0"], fontsize=8); axs[1].set_yticks([])
for a in axs:
    for s in ("top", "right"): a.spines[s].set_visible(False)
f.tight_layout(); f1 = f"{T}/gas.png"; f.savefig(f1, bbox_inches="tight", pad_inches=0.05); plt.close(f)

P = new("States of Matter")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("Boyle’s law states that at constant temperature, the volume of a gas is ______ to its pressure.", ["directly proportional", "inversely proportional", "equal", "independent"])
P.Q("The value of the gas constant R is ______.", ["0.0821 L atm K<sup>–1</sup> mol<sup>–1</sup>", "8.314 L atm K<sup>–1</sup> mol<sup>–1</sup>", "1.987 J K<sup>–1</sup> mol<sup>–1</sup>", "0.0821 J K<sup>–1</sup> mol<sup>–1</sup>"])
P.Q("The ideal gas equation is ______.", ["PV = nRT", "PV = RT/n", "P = nRTV", "PT = nRV"])
P.Q("At absolute zero, the volume of an ideal gas becomes ______.", ["infinite", "zero", "one litre", "constant"])
P.Q("According to Graham’s law, the rate of diffusion of a gas is ______ to the square root of its molar mass.", ["directly proportional", "inversely proportional", "equal", "independent"])
P.Q("Real gases behave ideally at ______.", ["high pressure and low temperature", "low pressure and high temperature", "high pressure and high temperature", "low pressure and low temperature"])
P.Q("The critical temperature is the temperature ______ which a gas cannot be liquefied by pressure alone.", ["below", "above", "at", "equal to 0 °C"])
P.Q("The SI unit of viscosity (coefficient of viscosity) is ______.", ["N m<sup>–1</sup>", "kg m<sup>–1</sup> s<sup>–1</sup>", "N m", "Pa m"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("At STP, the volume of one mole of an ideal gas is ______ L.")
P.Q("The total pressure of a mixture of non-reacting gases is the sum of their ______ pressures (Dalton’s law).")
P.Q("The temperature at which a liquid’s vapour pressure equals the external pressure is called its ______ point.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The kinetic energy of gas molecules is directly proportional to the absolute temperature.")
P.Q("Surface tension of a liquid increases with an increase in temperature.")
P.Q("An ideal gas can be liquefied at any temperature.")
P.sub("Match the pairs:")
P.Q("Match the laws in Column A with the relations in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Boyle’s law", "a. V/T = constant (P constant)"), ("2. Charles’ law", "b. PV = constant (T constant)"), ("3. Gay-Lussac’s law", "c. P/T = constant (V constant)"), ("4. Avogadro’s law", "d. V/n = constant (P, T constant)")])
P.sub("Name the following:")
P.Q("The property of a liquid due to which it resists flow.")
P.Q("The temperature −273.15 °C.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows two graphs, A and B, for a fixed amount of an ideal gas.", keep=True); P.picture(f1, 12.0)
P.parts(["(a) Name the law represented by each graph.", "(b) In Graph A, which temperature is higher, T<sub>1</sub> or T<sub>2</sub>? Give a reason."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["State Boyle’s law and write its mathematical expression.",
          "State Charles’ law. What is the absolute zero?",
          "State Dalton’s law of partial pressures.",
          "State Graham’s law of diffusion.",
          "A gas occupies 2 L at 1 atm. What volume will it occupy at 0.5 atm at constant temperature?",
          "A gas occupies 300 mL at 27 °C. Find its volume at 127 °C at constant pressure.",
          "Calculate the volume occupied by 2 mol of an ideal gas at 300 K and 1 atm. (R = 0.0821 L atm K<sup>–1</sup> mol<sup>–1</sup>)",
          "Define: (a) vapour pressure  (b) surface tension.",
          "The density of a gas at STP is 1.43 g/L. Find its molar mass. (Molar volume = 22.4 L)"]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Derive the ideal gas equation PV = nRT from Boyle’s, Charles’ and Avogadro’s laws.",
          "State the postulates of the kinetic molecular theory of gases.",
          "Explain the deviations of real gases from ideal behaviour. Write the van der Waals equation.",
          "A mixture contains 2 mol of N<sub>2</sub> and 3 mol of O<sub>2</sub> at a total pressure of 5 atm. Find the partial pressure of each gas.",
          "Compare the rates of diffusion of H<sub>2</sub> and O<sub>2</sub> under the same conditions. (H = 1, O = 16)",
          "Explain the effect of temperature on the viscosity and the surface tension of liquids.",
          "Calculate the pressure exerted by 0.5 mol of an ideal gas in a vessel of 10 L at 27 °C. (R = 0.0821 L atm K<sup>–1</sup> mol<sup>–1</sup>)"]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Explain Boyle’s law with the graphs P vs V, P vs 1/V and PV vs P.",
          "Explain the liquefaction of gases and the terms critical temperature, critical pressure and critical volume.",
          "Explain the properties of liquids: vapour pressure, surface tension and viscosity, with the factors that affect them.",
          "A sample of a gas occupies 5 L at 27 °C and 2 atm. Find its volume at 127 °C and 1 atm using the combined gas law."]: P.Q(q)
done(P, "C11_Ch10_States_of_Matter", "States of Matter")
