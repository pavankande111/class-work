from p1 import *
import numpy as np
from matplotlib.patches import Circle, Rectangle, Polygon

# --- Figure 1: orbits around the earth (schematic, not to scale) ---
f, ax, orb = fig("orbits", 4.6, 4.6)
ax.add_patch(Circle((0, 0), 1.0, fc="#9DC3E6", ec="#1F4E79", lw=1.6)); ax.text(0, 0, "Earth", ha="center", va="center", fontsize=10, fontweight="bold")
th = np.linspace(0, 2 * np.pi, 400)
for r, lab, ang in [(1.5, "A", 35), (2.5, "B", 35), (3.7, "C", 35)]:
    ax.plot(r * np.cos(th), r * np.sin(th), color="#555", lw=1.2, ls="--")
    a = np.radians(ang); ax.plot(r * np.cos(a), r * np.sin(a), "s", color="#C55A11", ms=6)
    ax.text(r * np.cos(a) + 0.12, r * np.sin(a) + 0.12, lab, fontsize=14, fontweight="bold", color="#C00000")
ax.set_xlim(-4.1, 4.1); ax.set_ylim(-4.1, 4.1); ax.set_aspect("equal"); ax.axis("off")
finish(f, orb)

# --- Figure 2: multistage launch vehicle (PSLV style, four stages) ---
f, ax, rk = fig("rocket", 2.9, 4.3)
stages = [("Satellite", "#D9D9D9", 1.3, 0.8), ("P", "#FFF2CC", 1.2, 1.2), ("Q", "#FCE4D6", 1.4, 1.2), ("R", "#DDEBF7", 1.6, 1.5), ("S", "#E2F0D9", 1.8, 1.9)]
y = 0
for name, col, w, h in reversed(stages):
    ax.add_patch(Rectangle((-w / 2, y), w, h, fc=col, ec="#333", lw=1.5))
    ax.text(0, y + h / 2, name, ha="center", va="center", fontsize=13 if len(name) == 1 else 8, fontweight="bold", color="#C00000" if len(name) == 1 else "#222")
    y += h
ax.add_patch(Polygon([(-0.45, y), (0.45, y), (0, y + 1.0)], fc="#BFBFBF", ec="#333", lw=1.5))
ax.annotate("Order of firing", xy=(1.6, 0.5), xytext=(1.6, 5.2), arrowprops=dict(arrowstyle="-|>", lw=1.6, color="#333"), fontsize=9, rotation=90, ha="center", va="center")
ax.set_xlim(-2.1, 2.1); ax.set_ylim(-0.2, y + 1.3); ax.set_aspect("equal"); ax.axis("off")
finish(f, rk)

P = new("Space Missions")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The first artificial satellite sent into space in 1957 was ______.", ["Aryabhatta", "Sputnik", "INSAT", "Chandrayaan"])
P.Q("The functioning of a satellite launch vehicle is based on ______.", ["Newton’s first law of motion", "Newton’s second law of motion", "Newton’s third law of motion", "Kepler’s law"])
P.Q("The orbit of a satellite at a height of 35780 km above the earth’s surface is called a ______ orbit.", ["low earth", "geostationary", "polar", "elliptical"])
P.Q("The minimum velocity needed by a spacecraft to escape the earth’s gravity is ______.", ["7.9 km/s", "9.8 km/s", "11.2 km/s", "3.08 km/s"])
P.Q("The first Indian satellite sent into space was ______.", ["Aryabhatta", "INSAT-1A", "Chandrayaan", "Mangalyaan"])
P.Q("PSLV stands for ______.", ["Planetary Satellite Launch Vehicle", "Polar Satellite Launch Vehicle", "Powerful Satellite Launch Vehicle", "Pilot Satellite Launch Vehicle"])
P.Q("India’s first mission to the moon was ______.", ["Chandrayaan-1", "Mangalyaan", "Aryabhatta", "Apollo-11"])
P.Q("The time taken by a geostationary satellite to complete one revolution around the earth is about ______.", ["12 hours", "24 hours", "48 hours", "90 minutes"])

P.section("SECTION B: THEORY (1 MARK)")
P.sub("Find the odd man out:")
P.Q("INSAT, GSAT, Sputnik, Cartosat")
P.Q("Neil Armstrong, Yuri Gagarin, Rakesh Sharma, Vikram Sarabhai")
P.sub("Complete the analogy:")
P.Q("Mangalyaan : Mars :: Chandrayaan : ______")
P.Q("Low earth orbit : 180 km to 2000 km :: Medium earth orbit : ______")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("A geostationary satellite appears stationary with respect to the earth.")
P.Q("A single-stage rocket is more efficient than a multistage rocket.")
P.Q("A satellite revolving around the earth is in a state of free fall.")
P.sub("Match the pairs:")
P.Q("Match the persons in Column A with their achievements in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Yuri Gagarin", "a. First Indian to orbit the earth (1984)"), ("2. Neil Armstrong", "b. First man to orbit the earth (1961)"), ("3. Rakesh Sharma", "c. First man to step on the moon (1969)")], widths=[4.5, 12.5])
P.sub("Name the following:")
P.Q("The organisation responsible for India’s space programme.")
P.Q("The satellite launch vehicle developed by ISRO to launch satellites into geosynchronous orbit.")
P.Q("The Indian mission that placed a spacecraft into orbit around Mars.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows three orbits A, B and C of satellites around the earth (not to scale).", keep=True); P.picture(orb, 6.6)
P.parts(["(a) Name the orbit in which a geostationary satellite moves.", "(b) In which orbit are scientific and remote sensing satellites usually placed?", "(c) Write the range of height of orbit B above the earth’s surface."])

P.section("SECTION C: THEORY & NUMERICALS (2 MARKS)")
for q in ["What is an artificial satellite? Write any two uses of artificial satellites.",
          "Distinguish between natural and artificial satellites (any two points).",
          "What is meant by a geostationary satellite? At what height is it placed?",
          "Why are multistage rockets used to launch satellites?",
          "Give scientific reasons: Astronauts in a spacecraft orbiting the earth feel weightless.",
          "Give scientific reasons: Geostationary satellites are not useful for studying the polar regions.",
          "Write the full forms of ISRO, GSLV and INSAT.",
          "Write the names of the classes of artificial satellites according to their function (any four).",
          "Write any two objectives of the Chandrayaan-1 mission.",
          "Find the orbital (tangential) velocity of a satellite revolving at a height of 35780 km above the earth’s surface. (G = 6.67 × 10<sup>–11</sup> N m<sup>2</sup>/kg<sup>2</sup>, M = 6 × 10<sup>24</sup> kg, R = 6.4 × 10<sup>6</sup> m)",
          "Calculate the escape velocity of the earth if g = 9.8 m/s<sup>2</sup> and R = 6.4 × 10<sup>6</sup> m."]: P.Q(q)
P.Q("The figure shows a multistage launch vehicle. Observe and answer.", keep=True); P.picture(rk, 4.6)
P.parts(["(a) Which of the stages P, Q, R and S fires first, and which fires last?", "(b) Why is the empty lower stage dropped during the flight?"])

P.section("SECTION D: THEORY & NUMERICALS (3 MARKS)")
for q in ["Explain the classification of satellite orbits into low, medium and high earth orbits with their heights.",
          "Explain the working of a satellite launch vehicle on the basis of Newton’s third law of motion.",
          "Write a short note on India’s Mars Orbiter Mission (Mangalyaan).",
          "Write a short note on the contribution of Dr Vikram Sarabhai to the Indian space programme.",
          "Explain why the escape velocity is needed for space missions to other planets. Write the formula for escape velocity and the value for the earth.",
          "A satellite is revolving at a distance of 35780 km above the earth’s surface with a velocity of 3.08 km/s. Calculate the time taken for one revolution around the earth in hours. (R = 6400 km)"]: P.Q(q)

P.section("SECTION E: LONG ANSWER (4 MARKS)")
for q in ["Describe the types of artificial satellites (communication, navigational, remote sensing, weather, scientific) with one use and one Indian example of each.",
          "What is space debris? Write the problems it causes and the measures to reduce it.",
          "Write the milestones in space exploration: Sputnik, first man in space, moon landing, first Indian in space, Chandrayaan-1 and Mangalyaan."]: P.Q(q)
done(P, "P1_Ch10_Space_Missions", "Space Missions")
