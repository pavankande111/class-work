from p1 import *
import numpy as np

# Fleming left hand rule: three mutually perpendicular directions with unknown labels
f, ax, fl = fig("fleming", 3.4, 2.8)
for (dx, dy, lab, lx, ly) in [(0, 1.5, "A", 0, 1.68), (1.4, 0, "B", 1.6, -0.1), (-0.95, -0.95, "C", -1.2, -1.15)]:
    ax.annotate("", xy=(dx, dy), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", lw=2.2, color="#333"))
    ax.text(lx, ly, lab, fontsize=15, fontweight="bold", ha="center", va="center", color="#C00000")
ax.set_xlim(-1.6, 2.0); ax.set_ylim(-1.5, 2.0); ax.set_aspect("equal"); ax.axis("off")
finish(f, fl)

# AC vs DC graphs
f, axs = plt.subplots(1, 2, figsize=(6.4, 2.2), dpi=200)
t = np.linspace(0, 2, 400)
axs[0].plot(t, np.sin(2*np.pi*t), color="#1F4E79", lw=1.8); axs[0].axhline(0, color="#333", lw=1)
axs[1].plot(t, np.ones_like(t)*0.8, color="#C00000", lw=1.8); axs[1].axhline(0, color="#333", lw=1)
for a, lab in zip(axs, ("Graph P", "Graph Q")):
    a.set_xlabel("Time", fontsize=9); a.set_ylabel("Current", fontsize=9); a.set_title(lab, fontsize=10, fontweight="bold")
    a.set_xticks([]); a.set_yticks([]); a.set_ylim(-1.3, 1.3)
    for s in ("top", "right"): a.spines[s].set_visible(False)
f.tight_layout(); acdc = f"{T}/acdc.png"; f.savefig(acdc, bbox_inches="tight", pad_inches=0.05); plt.close(f)

P = new("Effects of Electric Current")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The heat produced in a conductor is H = ______.", ["I R t", "I<sup>2</sup> R t", "I R<sup>2</sup> t", "V I<sup>2</sup>"])
P.Q("The SI unit of electrical power is ______.", ["joule", "watt", "ampere", "volt"])
P.Q("1 kWh is equal to ______.", ["3.6 × 10<sup>6</sup> J", "3.6 × 10<sup>3</sup> J", "1000 J", "100 W"])
P.Q("The magnetic effect of electric current was discovered by ______.", ["Faraday", "Oersted", "Joule", "Fleming"])
P.Q("Fleming’s left hand rule is used to find ______.", ["the direction of induced current", "the direction of the force on a current-carrying conductor in a magnetic field", "the direction of the magnetic field of a straight wire", "the resistance of a wire"])
P.Q("An electric motor converts ______.", ["mechanical energy into electrical energy", "electrical energy into mechanical energy", "heat energy into electrical energy", "chemical energy into electrical energy"])
P.Q("The frequency of the alternating current supplied to our homes in India is ______.", ["25 Hz", "50 Hz", "60 Hz", "100 Hz"])
P.Q("An electric generator works on the principle of ______.", ["heating effect of current", "chemical effect of current", "electromagnetic induction", "Ohm’s law"])

P.section("SECTION B: THEORY (1 MARK)")
P.sub("Find the odd man out:")
P.Q("Electric heater, Electric iron, Electric motor, Geyser")
P.Q("Ampere, Watt, Kilowatt-hour, Joule")
P.sub("Complete the analogy:")
P.Q("Fleming’s left hand rule : Electric motor :: Fleming’s right hand rule : ______")
P.Q("Power : Watt :: Energy : ______")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The fuse wire is connected in parallel with the appliance.")
P.Q("The magnetic field around a straight current-carrying wire is in the form of concentric circles.")
P.Q("Direct current changes its direction periodically.")
P.sub("Match the pairs:")
P.Q("Match the devices in Column A with the principle or effect in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Electric heater", "a. Electromagnetic induction"), ("2. Electric motor", "b. Heating effect of current"), ("3. Electric generator", "c. Force on a current-carrying conductor in a magnetic field")])
P.sub("Name the following:")
P.Q("The rule used to find the direction of the magnetic field around a straight current-carrying conductor.")
P.Q("The device that converts mechanical energy into electrical energy.")
P.Q("The phenomenon of producing an induced current in a coil when the magnetic field around it changes.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows three mutually perpendicular directions related to Fleming’s left hand rule.", keep=True); P.picture(fl, 4.8)
P.parts(["(a) A is the direction of the magnetic field and C is the direction of the current. What does B represent?", "(b) Which finger of the left hand shows the direction of the current?"])
P.Q("Observe the two graphs showing the variation of current with time.", keep=True); P.picture(acdc, 11.0)
P.parts(["(a) Which graph represents AC and which represents DC?", "(b) Why is AC preferred for transmission of power over long distances?"])

P.section("SECTION C: THEORY & NUMERICALS (2 MARKS)")
for q in ["State Joule’s law of heating.",
          "State Fleming’s left hand rule.",
          "State Faraday’s law of electromagnetic induction.",
          "Distinguish between alternating current (AC) and direct current (DC) (any two points).",
          "What is the function of a fuse wire? Why is it made of a material of low melting point?",
          "Give scientific reasons: The filament of an electric bulb is made of tungsten.",
          "Give scientific reasons: Overloading of an electric circuit should be avoided.",
          "Calculate the heat produced when a current of 2 A flows for 5 minutes through a resistor of 10 Ω.",
          "An electric heater has a rating of 2000 W at 220 V. Calculate the current drawn by it.",
          "A 100 W bulb is used for 5 hours every day. Calculate the energy consumed in kWh in 30 days. If 1 unit costs ₹ 6, find the cost.",
          "Draw a labelled diagram of the magnetic field lines around a straight conductor carrying a current."]: P.Q(q)

P.section("SECTION D: THEORY & NUMERICALS (3 MARKS)")
for q in ["Describe Oersted’s experiment to show that a current-carrying wire produces a magnetic field.",
          "State the right hand thumb rule. Explain how it is used to find the direction of the magnetic field around a straight conductor.",
          "Explain the working of an electric motor with the help of a neat labelled diagram.",
          "Explain electromagnetic induction with the help of an experiment using a coil, a bar magnet and a galvanometer.",
          "Explain the construction and working of an AC generator with a neat labelled diagram.",
          "Write the differences between an electric motor and an electric generator (any three points)."]: P.Q(q)

P.section("SECTION E: LONG ANSWER (4 MARKS)")
for q in ["Explain with the help of a diagram how a DC generator differs from an AC generator.",
          "Explain the heating effect of electric current. Write the expression for the heat produced and list any three applications and one disadvantage of this effect.",
          "A heater of resistance 25 Ω is connected to a 220 V supply. Calculate (i) the current, (ii) the power, and (iii) the heat produced in 10 minutes."]: P.Q(q)
done(P, "P1_Ch04_Effects_of_Electric_Current", "Effects of Electric Current")
