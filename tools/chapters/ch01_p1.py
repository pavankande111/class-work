from p1 import *
import numpy as np
from matplotlib.patches import Ellipse, Polygon

# Kepler's second law figure
f, ax, kp = fig("kepler", 6.4, 3.4)
a, b, c = 3.0, 1.9, np.sqrt(3.0**2 - 1.9**2)
th = np.linspace(0, 2*np.pi, 400); ax.plot(a*np.cos(th), b*np.sin(th), color="#333", lw=1.5)
S = (c, 0); ax.plot(*S, "o", color="orange", ms=13, mec="#444"); ax.text(c+0.15, -0.35, "S (Sun)", fontsize=10)
def pt(t): return (a*np.cos(t), b*np.sin(t))
for (t1, t2, lab1, lab2, col) in [(np.radians(-25), np.radians(25), "A", "B", "#BDD7EE"), (np.radians(155), np.radians(185), "C", "D", "#F8CBAD")]:
    ts = np.linspace(t1, t2, 30); arc = [pt(t) for t in ts]
    ax.add_patch(Polygon([S] + arc, closed=True, fc=col, ec="#444", lw=1.0, alpha=0.9))
    p1, p2 = pt(t1), pt(t2)
    ax.plot(*p1, "ko", ms=4); ax.plot(*p2, "ko", ms=4)
    off = 0.28 if lab1 == "A" else -0.28
    ax.text(p1[0]+off, p1[1]-0.1, lab1, fontsize=11, fontweight="bold", ha="center"); ax.text(p2[0]+off, p2[1]+0.05, lab2, fontsize=11, fontweight="bold", ha="center")
ax.set_xlim(-3.6, 3.9); ax.set_ylim(-2.2, 2.2); ax.set_aspect("equal"); ax.axis("off")
finish(f, kp)

P = new("Gravitation")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The force which keeps a body moving in a circle and is directed towards the centre of the circle is called ______.", ["centrifugal force", "centripetal force", "frictional force", "gravitational force"])
P.Q("Kepler’s law which states that the orbit of a planet is an ellipse with the Sun at one focus is the ______.", ["first law", "second law", "third law", "law of gravitation"])
P.Q("According to Newton’s law of gravitation, the force between two bodies is ______ to the square of the distance between them.", ["directly proportional", "inversely proportional", "equal", "not related"])
P.Q("The SI unit of the universal gravitational constant G is ______.", ["N m kg<sup>–1</sup>", "N m<sup>2</sup> kg<sup>–2</sup>", "N kg m<sup>–2</sup>", "kg m s<sup>–2</sup>"])
P.Q("The value of g is maximum at ______.", ["the equator", "the poles", "the centre of the earth", "the top of Mount Everest"])
P.Q("The mass of an object on the moon, compared with its mass on the earth, is ______.", ["one-sixth", "six times", "the same", "zero"])
P.Q("The escape velocity of the earth is ______.", ["7.9 km/s", "9.8 km/s", "11.2 km/s", "2.37 km/s"])
P.Q("The velocity of a freely falling body, released from rest, after time t is ______.", ["g t", "g t<sup>2</sup>", "g / t", "2 g t"])

P.section("SECTION B: THEORY (1 MARK)")
P.sub("Find the odd man out:")
P.Q("Mass, Weight, Gravitational force, Force of friction")
P.Q("Newton, Kepler, Cavendish, Mendeleev")
P.sub("Complete the analogy:")
P.Q("Mass : kg :: Weight : ______")
P.Q("Value of g on the earth : 9.8 m/s<sup>2</sup> :: Escape velocity of the earth : ______")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The gravitational force between two bodies depends on the medium between them.")
P.Q("The weight of an object is the same everywhere in the universe.")
P.Q("In free fall, the initial velocity of the body is zero.")
P.sub("Match the pairs:")
P.Q("Match the quantity in Column A with its SI unit in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Weight", "a. kg"), ("2. Mass", "b. m/s<sup>2</sup>"), ("3. Acceleration due to gravity", "c. N"), ("4. Velocity", "d. m/s")])
P.sub("Name the following:")
P.Q("The force that acts on a planet towards the Sun.")
P.Q("The scientist who first measured the value of G experimentally.")
P.Q("The minimum velocity with which an object must be projected to escape the gravitational pull of the earth.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows a planet moving in an elliptical orbit around the Sun at S. The planet takes equal times to go from A to B and from C to D, and the shaded areas SAB and SCD are equal.", keep=True); P.picture(kp, 9.5)
P.parts(["(a) Which law of Kepler is illustrated by the figure?", "(b) At which of the two arcs, AB or CD, is the speed of the planet greater? (Arc AB is the longer arc.)"])

P.section("SECTION C: THEORY & NUMERICALS (2 MARKS)")
for q in ["State Kepler’s three laws of planetary motion in short.",
          "State Newton’s universal law of gravitation. Write its mathematical form.",
          "Distinguish between mass and weight (any two points).",
          "Distinguish between g and G (any two points).",
          "What is free fall? Why is true free fall possible only in a vacuum?",
          "Give scientific reasons: Astronauts in a spacecraft orbiting the earth feel weightless.",
          "Give scientific reasons: The value of g is different at the poles and at the equator of the earth.",
          "Give scientific reasons: Tides occur in the sea.",
          "Two masses of 5 kg and 10 kg are kept 2 m apart. Calculate the gravitational force between them. (G = 6.67 × 10<sup>–11</sup> N m<sup>2</sup>/kg<sup>2</sup>)",
          "A student has a mass of 60 kg. Find his weight on the earth. How much will his weight be on the moon, where g is one-sixth of that on the earth? (g = 9.8 m/s<sup>2</sup>)",
          "A stone is dropped from the top of a tower 80 m high. How much time will it take to reach the ground? (g = 10 m/s<sup>2</sup>)"]: P.Q(q)

P.section("SECTION D: THEORY & NUMERICALS (3 MARKS)")
for q in ["Explain with the help of a diagram how Kepler’s second law shows that a planet moves faster when it is nearer the Sun.",
          "Derive the expression for the acceleration due to gravity of the earth, g = GM/R<sup>2</sup>, using Newton’s law of gravitation.",
          "What is escape velocity? Write the formula for it and calculate the escape velocity of the earth. (g = 9.8 m/s<sup>2</sup>, R = 6.4 × 10<sup>6</sup> m)",
          "A ball is thrown vertically upwards with a velocity of 20 m/s. Calculate (i) the maximum height reached and (ii) the total time taken to return to the thrower’s hand. (g = 10 m/s<sup>2</sup>)",
          "According to Kepler’s third law, T<sup>2</sup> ∝ r<sup>3</sup>. A planet is at a distance 4 times the distance of the earth from the Sun. Find its period of revolution in earth-years.",
          "The mass of a planet is the same as that of the earth, but its radius is twice that of the earth. Find the ratio of the acceleration due to gravity on this planet to that on the earth."]: P.Q(q)

P.section("SECTION E: LONG ANSWER (4 MARKS)")
for q in ["Explain how Newton used Kepler’s third law to arrive at the inverse square law of gravitation.",
          "Explain how the value of g changes with (i) latitude and (ii) height above the earth’s surface.",
          "Write the three equations of motion for a freely falling body and use them to solve: An iron ball is released from a height of 125 m. Find the time taken to reach the ground and its velocity on reaching it. (g = 10 m/s<sup>2</sup>)"]: P.Q(q)
done(P, "P1_Ch01_Gravitation", "Gravitation")
