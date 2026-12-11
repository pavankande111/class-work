from p1 import *
from matplotlib.patches import Rectangle

# Mini periodic table (periods 2 and 3, main groups) with four hidden elements
f, ax, pt = fig("minipt", 7.2, 2.6)
groups = [1, 2, 13, 14, 15, 16, 17, 18]
p2 = [("Li", 3), ("Be", 4), ("B", 5), ("C", 6), ("N", 7), ("O", 8), ("F", 9), ("Ne", 10)]
p3 = [("Na", 11), ("Mg", 12), ("Al", 13), ("Si", 14), ("P", 15), ("S", 16), ("Cl", 17), ("Ar", 18)]
hidden = {(1, 0): "A", (1, 6): "B", (0, 7): "C", (1, 3): "D"}
for j, g in enumerate(groups):
    ax.text(j + 0.5, 2.25, f"Group {g}", ha="center", va="center", fontsize=7.5, fontweight="bold")
for i, row in enumerate((p2, p3)):
    ax.text(-0.15, 1.5 - i, f"Period {i + 2}", ha="right", va="center", fontsize=7.5, fontweight="bold")
    for j, (s, z) in enumerate(row):
        y = 1 - i
        ax.add_patch(Rectangle((j, y), 1, 1, fc="white" if (i, j) in hidden else "#FFF2CC", ec="#444", lw=1.2))
        if (i, j) in hidden:
            ax.text(j + 0.5, y + 0.5, hidden[(i, j)], ha="center", va="center", fontsize=15, fontweight="bold", color="#C00000")
        else:
            ax.text(j + 0.5, y + 0.62, s, ha="center", va="center", fontsize=13, fontweight="bold")
            ax.text(j + 0.5, y + 0.22, str(z), ha="center", va="center", fontsize=8)
ax.set_xlim(-1.5, 8.1); ax.set_ylim(-0.05, 2.45); ax.set_aspect("equal"); ax.axis("off")
finish(f, pt)

P = new("Periodic Classification of Elements")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("Dobereiner arranged elements having similar properties in groups of three called ______.", ["octaves", "triads", "periods", "families"])
P.Q("Newlands’ law of octaves states that every ______ element, starting from a given one, resembles the first in properties.", ["fifth", "sixth", "seventh", "eighth"])
P.Q("Mendeleev arranged the elements in the increasing order of their ______.", ["atomic numbers", "atomic masses", "number of neutrons", "valencies"])
P.Q("The modern periodic law was given on the basis of the work of ______.", ["Moseley", "Dobereiner", "Newlands", "Mendeleev"])
P.Q("The modern periodic table has ______ groups and ______ periods.", ["8 and 7", "18 and 7", "18 and 8", "7 and 18"])
P.Q("The number of valence electrons in the elements of the halogen family is ______.", ["1", "2", "7", "8"])
P.Q("While going from left to right in a period, the atomic radius ______.", ["increases", "decreases", "remains the same", "first increases then decreases"])
P.Q("Which of the following is an alkali metal?", ["Mg", "Ca", "K", "Al"])

P.section("SECTION B: THEORY (1 MARK)")
P.sub("Find the odd man out:")
P.Q("Li, Na, K, Cl")
P.Q("F, Cl, Br, Ne")
P.Q("Dobereiner, Newlands, Mendeleev, Cavendish")
P.sub("Complete the analogy:")
P.Q("Group 1 : Alkali metals :: Group 17 : ______")
P.Q("Mendeleev : Atomic mass :: Moseley : ______")
P.Q("s-block : Groups 1 and 2 :: p-block : ______")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Noble gases were placed in a separate zero group in Mendeleev’s periodic table.")
P.Q("The number of valence electrons increases from left to right in a period.")
P.Q("Metallic character increases from left to right in a period.")
P.sub("Match the pairs:")
P.Q("Match the elements in Column A with their groups in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Sodium", "a. Halogens"), ("2. Calcium", "b. Noble gases"), ("3. Chlorine", "c. Alkali metals"), ("4. Argon", "d. Alkaline earth metals")])
P.sub("Name the following:")
P.Q("The horizontal rows of the modern periodic table.")
P.Q("The name given by Mendeleev to the undiscovered element placed below aluminium.")
P.Q("The two series of elements placed separately at the bottom of the modern periodic table.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows a part of the modern periodic table. The elements A, B, C and D are not named.", keep=True); P.picture(pt, 12.5)
P.parts(["(a) Identify the elements A and B from their positions.", "(b) Which of the elements A, B, C and D is a noble gas?", "(c) Write the electronic configuration of the element D."])

P.section("SECTION C: THEORY & NUMERICALS (2 MARKS)")
for q in ["State Mendeleev’s periodic law and the modern periodic law.",
          "What is a Dobereiner’s triad? The atomic masses of Li, Na and K are 7, 23 and 39. Show that they form a triad.",
          "Write any two limitations of Newlands’ law of octaves.",
          "Write any two merits of Mendeleev’s periodic table.",
          "Write any two demerits of Mendeleev’s periodic table.",
          "How were the problems of the position of isotopes and of cobalt and nickel resolved in the modern periodic table?",
          "Give scientific reasons: Hydrogen is placed separately at the top of the periodic table in some arrangements.",
          "Give scientific reasons: Elements in the same group have similar chemical properties.",
          "Give scientific reasons: Atomic size decreases on going from left to right in a period.",
          "Write the electronic configuration of Na (Z = 11) and Cl (Z = 17). Write the group and period of each.",
          "Atomic masses of Ca, Sr and Ba are 40, 88 and 137. Check by calculation whether they follow Dobereiner’s law of triads."]: P.Q(q)
P.Q("Complete the following table for the elements of the third period.", keep=True)
P.table([("Element", "Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar"), ("Valence electrons", "1", "______", "3", "______", "5", "______", "7", "8"),
         ("Valency", "1", "2", "______", "4", "______", "2", "______", "0")], widths=[3.4, 1.7, 1.7, 1.7, 1.7, 1.7, 1.7, 1.7, 1.7])

P.section("SECTION D: THEORY & NUMERICALS (3 MARKS)")
for q in ["Explain the structure of the modern periodic table in terms of periods, groups and blocks.",
          "Explain the trend in metallic character and electropositivity (i) down a group and (ii) across a period.",
          "How does the valency of elements change across the second period? Give the valencies of Li, Be, B, C, N, O and F.",
          "Write the names, symbols and electronic configurations of the first three alkali metals. How many valence electrons do they have? What is the trend in their atomic size?",
          "Compare the properties of hydrogen with alkali metals and halogens. Why is its position in the periodic table debated?",
          "Mendeleev left some vacant places in his periodic table. Explain this statement with the example of eka-aluminium and gallium."]: P.Q(q)

P.section("SECTION E: LONG ANSWER (4 MARKS)")
for q in ["Explain the Dobereiner’s triads and Newlands’ law of octaves. Write one limitation of each.",
          "Describe how the modern periodic table removes the defects of Mendeleev’s periodic table.",
          "The atomic numbers of elements X, Y and Z are 11, 12 and 17. Write their electronic configurations, group, period and valency. Which of them is the most electropositive and which is the smallest in size?"]: P.Q(q)
done(P, "P1_Ch02_Periodic_Classification_of_Elements", "Periodic Classification of Elements")
