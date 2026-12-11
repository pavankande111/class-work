from p1 import *
import numpy as np
from matplotlib.patches import Rectangle

# --- Electrolytic reduction cell (aluminium) ---
f, ax, cell = fig("cell", 5.2, 3.6)
ax.add_patch(Rectangle((-2.4, -1.6), 4.8, 2.6, fc="white", ec="#333", lw=2.2))          # tank (graphite lining = cathode)
ax.add_patch(Rectangle((-2.2, -1.4), 4.4, 1.9, fc="#FCE4D6", ec="none"))               # molten mixture
ax.add_patch(Rectangle((-2.2, -1.4), 4.4, 0.35, fc="#BFBFBF", ec="none"))               # molten metal
for x0 in (-0.9, 0.9):
    ax.add_patch(Rectangle((x0 - 0.2, -0.2), 0.4, 2.0, fc="#404040", ec="#222"))        # graphite rods (anode)
ax.plot([-0.9, -0.9, -0.3], [1.8, 2.2, 2.2], color="#333", lw=1.6); ax.plot([0.9, 0.9, 0.3], [1.8, 2.2, 2.2], color="#333", lw=1.6)
ax.plot([-0.3, -0.3], [2.05, 2.35], color="#333", lw=3); ax.plot([0.3, 0.3], [1.9, 2.5], color="#333", lw=1.6)   # battery symbol
ax.plot([0.3, 2.9, 2.9], [2.2, 2.2, -0.3], color="#333", lw=1.6); ax.plot([2.9, 2.4], [-0.3, -0.3], color="#333", lw=1.6)
for (xy, txy, lab) in [((-0.9, 1.0), (-1.9, 1.95), "P"), ((-2.4, -0.2), (-3.2, 0.3), "Q"), ((1.2, -1.2), (1.9, -2.15), "R")]:
    ax.annotate("", xy=xy, xytext=txy, arrowprops=dict(arrowstyle="-", lw=1.1, color="#222"))
    ax.text(*txy, lab, fontsize=14, fontweight="bold", color="#C00000", ha="center", va="center")
ax.text(0.0, -0.72, "Alumina + cryolite + fluorspar\n(molten)", ha="center", fontsize=9)
ax.set_xlim(-3.6, 3.3); ax.set_ylim(-2.5, 2.7); ax.set_aspect("equal"); ax.axis("off")
finish(f, cell)

P = new("Metallurgy")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The most reactive metal among the following is ______.", ["copper", "iron", "sodium", "zinc"])
P.Q("The main ore of aluminium is ______.", ["haematite", "bauxite", "cinnabar", "galena"])
P.Q("Heating a sulphide ore strongly in excess of air is called ______.", ["calcination", "roasting", "smelting", "leaching"])
P.Q("Aluminium is extracted from alumina by ______.", ["reduction with carbon", "electrolytic reduction", "roasting", "froth flotation"])
P.Q("Sulphide ores are concentrated by ______.", ["magnetic separation", "froth floatation", "hydraulic washing", "leaching"])
P.Q("The process of coating iron with a layer of zinc is called ______.", ["tinning", "galvanising", "anodising", "electroplating"])
P.Q("Bronze is an alloy of ______.", ["copper and zinc", "copper and tin", "iron and carbon", "lead and tin"])
P.Q("Which of the following is a poor conductor of electricity?", ["Copper", "Silver", "Sulphur", "Aluminium"])

P.section("SECTION B: THEORY (1 MARK)")
P.sub("Find the odd man out:")
P.Q("Sodium, Calcium, Gold, Magnesium")
P.Q("Bauxite, Haematite, Cinnabar, Graphite")
P.sub("Complete the analogy:")
P.Q("Sulphide ore : Roasting :: Carbonate ore : ______")
P.Q("Zinc coating : Galvanising :: Tin coating : ______")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Ionic compounds conduct electricity in the solid state.")
P.Q("Non-metals are generally brittle and are poor conductors of heat.")
P.Q("Gold is found in the free state in nature.")
P.sub("Match the pairs:")
P.Q("Match the alloys in Column A with their components in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Bronze", "a. Copper and zinc"), ("2. Brass", "b. Copper and tin"), ("3. Stainless steel", "c. Iron, chromium and nickel"), ("4. Amalgam", "d. A metal and mercury")])
P.sub("Name the following:")
P.Q("The impurities present in an ore.")
P.Q("The reaction in which aluminium powder reduces iron oxide to molten iron, used for welding railway tracks.")
P.Q("The greenish layer formed on the surface of copper vessels in moist air.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows the electrolytic reduction of alumina to obtain aluminium.", keep=True); P.picture(cell, 8.5)
P.parts(["(a) What are the electrodes P and Q made of? Which one is the anode?", "(b) Name the molten metal collected at R.", "(c) Why is cryolite added to alumina?"])

P.section("SECTION C: THEORY & NUMERICALS (2 MARKS)")
for q in ["Distinguish between metals and non-metals (any two physical properties).",
          "Write any two physical properties of ionic compounds.",
          "What are roasting and calcination? Write one reaction for each.",
          "What is an alloy? Give one example with its composition.",
          "What is corrosion? Write the conditions necessary for the rusting of iron.",
          "Give scientific reasons: Sodium and potassium are kept immersed in kerosene.",
          "Give scientific reasons: Aluminium utensils are used for cooking.",
          "Give scientific reasons: Ionic compounds in the molten state conduct electricity but in the solid state do not.",
          "Write the balanced chemical equation for the reaction of magnesium with oxygen. What is the nature of the oxide formed?",
          "What happens when zinc granules are added to copper sulphate solution? Write the balanced equation.",
          "Write the names of two methods of concentration of ores and the type of ore for which each is used."]: P.Q(q)
P.Q("Complete the following table about the reactivity series of metals.", keep=True)
P.table([("Metal", "Reaction with dilute HCl / water", "Reactivity (High / Medium / Low)"), ("Potassium", "______", "______"), ("Iron", "______", "______"), ("Copper", "______", "______")], widths=[3.2, 8.0, 5.8])

P.section("SECTION D: THEORY & NUMERICALS (3 MARKS)")
for q in ["Explain how the ionic bond is formed in sodium chloride with the help of electronic configurations.",
          "Describe the method of electrolytic reduction used for the extraction of aluminium, with a labelled diagram.",
          "Explain the steps involved in the extraction of a metal from its ore (concentration, extraction, refining).",
          "Explain the methods of prevention of corrosion: galvanising, tinning and anodising.",
          "Explain the thermit reaction and write its balanced equation. State one use.",
          "Arrange the following metals in decreasing order of reactivity: Cu, Zn, Na, Fe, Au, Mg. Which of them can displace copper from copper sulphate solution?"]: P.Q(q)

P.section("SECTION E: LONG ANSWER (4 MARKS)")
for q in ["Describe the chemical properties of metals: reaction with oxygen, water, acids and salt solutions, with equations.",
          "Explain the process of electrolytic refining of copper with a diagram and the reactions at the electrodes.",
          "Explain the conditions for rusting of iron, the reaction involved and any three ways to prevent it."]: P.Q(q)
done(P, "P1_Ch08_Metallurgy", "Metallurgy")
