from p1 import *
import numpy as np

# Heating curve of ice -> water -> steam with unlabelled regions
f, ax, hc = fig("heating", 5.6, 3.2)
xs = [0, 1.0, 2.5, 5.0, 8.0, 9.0]  # simple piecewise graph
x = [0, 1, 2.5, 4.5, 7.0, 8.0]; y = [-10, 0, 0, 100, 100, 120]
ax.plot(x, y, color="#1F4E79", lw=2.2)
ax.axhline(0, color="#999", lw=0.6, ls=":"); ax.axhline(100, color="#999", lw=0.6, ls=":")
for (xx, yy, lab) in [(0.45, -9, "P"), (1.75, 12, "Q"), (3.7, 55, "R"), (5.8, 108, "S")]:
    ax.text(xx, yy, lab, fontsize=13, fontweight="bold", color="#C00000", ha="center")
ax.set_xlabel("Heat supplied (time)", fontsize=10); ax.set_ylabel("Temperature (°C)", fontsize=10)
ax.set_yticks([-10, 0, 50, 100, 120]); ax.set_xticks([])
for s in ("top", "right"): ax.spines[s].set_visible(False)
finish(f, hc)

P = new("Heat")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The heat required to change 1 kg of a solid into liquid at its melting point is called the specific ______.", ["heat capacity", "latent heat of fusion", "latent heat of vaporisation", "heat of combustion"])
P.Q("Water has its maximum density at ______.", ["0 °C", "4 °C", "10 °C", "100 °C"])
P.Q("The specific latent heat of fusion of ice is ______.", ["80 cal/g", "540 cal/g", "100 cal/g", "1 cal/g"])
P.Q("The relative humidity of air at its dew point is ______.", ["0 %", "50 %", "100 %", "more than 100 %"])
P.Q("The SI unit of specific heat capacity is ______.", ["J / kg", "J / kg °C", "J °C", "cal / g"])
P.Q("1 calorie is equal to ______.", ["4.18 J", "41.8 J", "0.418 J", "418 J"])
P.Q("The phenomenon in which ice melts under pressure and refreezes when the pressure is removed is called ______.", ["sublimation", "regelation", "condensation", "evaporation"])
P.Q("While water is changing into steam at 100 °C, its temperature ______.", ["increases", "decreases", "remains constant", "first increases then decreases"])

P.section("SECTION B: THEORY (1 MARK)")
P.sub("Find the odd man out:")
P.Q("Melting, Vaporisation, Fusion, Regelation")
P.Q("Calorie, Joule, Kilocalorie, Kelvin")
P.sub("Complete the analogy:")
P.Q("Latent heat of fusion : Ice to water :: Latent heat of vaporisation : ______")
P.Q("Specific heat capacity : J/kg °C :: Absolute humidity : ______")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The latent heat of ice is the heat absorbed by ice at 0 °C without any rise in temperature.")
P.Q("The volume of water decreases when it is heated from 0 °C to 4 °C.")
P.Q("If the specific heat capacity of a substance is high, it heats up quickly.")
P.sub("Match the pairs:")
P.Q("Match the terms in Column A with their meanings in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Dew point", "a. Ratio of vapour present to vapour needed for saturation"), ("2. Relative humidity", "b. Heat required to raise the temperature of 1 kg of a substance by 1 °C"), ("3. Specific heat", "c. Temperature at which air becomes saturated with vapour"), ("4. Regelation", "d. Melting under pressure and refreezing on removal of pressure")], widths=[4.5, 12.5])
P.sub("Name the following:")
P.Q("The heat absorbed or released by a substance during a change of state at constant temperature.")
P.Q("The mass of water vapour present in unit volume of air.")
P.Q("The instrument used in the mixing method to measure heat exchange.")
P.sub("Observe the figure and answer:")
P.Q("A block of ice at –10 °C is heated at a constant rate. The graph of temperature against heat supplied is shown. Portions of the graph are marked P, Q, R and S.", keep=True); P.picture(hc, 9.0)
P.parts(["(a) In which portions (P, Q, R or S) does the temperature remain constant?", "(b) What is happening to the substance in portion Q?", "(c) What is the name of the heat absorbed in portion S?"])

P.section("SECTION C: THEORY & NUMERICALS (2 MARKS)")
for q in ["Define latent heat. Write the values of the specific latent heat of fusion and of vaporisation of water in cal/g.",
          "Distinguish between absolute humidity and relative humidity.",
          "What is regelation? Explain with an example.",
          "State the principle of heat exchange (calorimetry).",
          "Give scientific reasons: Aquatic animals survive in the lakes of cold regions even when the surface water freezes.",
          "Give scientific reasons: A burn caused by steam is more severe than a burn caused by boiling water.",
          "Give scientific reasons: Water is used as a coolant in car radiators.",
          "Calculate the heat required to melt 50 g of ice at 0 °C. (Specific latent heat of fusion of ice = 80 cal/g)",
          "Calculate the heat needed to convert 10 g of water at 100 °C into steam at 100 °C. (Specific latent heat of vaporisation of water = 540 cal/g)",
          "How much heat is needed to raise the temperature of 5 kg of water from 20 °C to 100 °C? (Specific heat of water = 1 kcal/kg °C)",
          "Calculate the relative humidity if 12 g of water vapour is present per cubic metre of air, whereas 20 g of vapour per cubic metre would saturate the air at the same temperature."]: P.Q(q)

P.section("SECTION D: THEORY & NUMERICALS (3 MARKS)")
for q in ["Explain the anomalous behaviour of water between 0 °C and 4 °C.",
          "What is dew point? Explain the formation of dew and fog in terms of dew point and relative humidity.",
          "Explain how the specific heat capacity of a solid can be measured using the mixing method.",
          "A copper ball of mass 250 g at 100 °C is dropped into 100 g of water at 20 °C kept in a calorimeter whose heat capacity may be neglected. Find the final temperature of the mixture. (Specific heat of copper = 0.1 cal/g °C, of water = 1 cal/g °C)",
          "200 g of water at 20 °C is mixed with 100 g of water at 50 °C. Find the final temperature of the mixture.",
          "Calculate the total heat required to convert 20 g of ice at 0 °C into water at 100 °C. (L<sub>fusion</sub> = 80 cal/g, specific heat of water = 1 cal/g °C)"]: P.Q(q)

P.section("SECTION E: LONG ANSWER (4 MARKS)")
for q in ["Describe an activity to show the phenomenon of regelation and explain it in terms of pressure and melting point.",
          "Explain with a neat graph the change of temperature when ice at a temperature below 0 °C is heated continuously until it turns into steam. Name the heat absorbed at each constant-temperature stage.",
          "Calculate the total heat required to convert 10 g of ice at 0 °C into steam at 100 °C. (L<sub>fusion</sub> = 80 cal/g, L<sub>vaporisation</sub> = 540 cal/g, specific heat of water = 1 cal/g °C)"]: P.Q(q)
done(P, "P1_Ch05_Heat", "Heat")
