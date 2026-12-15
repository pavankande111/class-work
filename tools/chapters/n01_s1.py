"""Gurukul NOTES – Std 10 Science & Technology Part 1, Ch 1 Gravitation (Board + CET/NEET/JEE foundation)."""
import os, sys, tempfile, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import n01_s1_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- every number in the notes is checked here ----------------
G, ME, RE = 6.67e-11, 6e24, 6.4e6
close = lambda a, b, tol=0.005: abs(a - b) / abs(b) < tol
F_mv = G * 75 * 80 / 1 ** 2; assert close(F_mv, 4.002e-7)
a_m = F_mv / 75; assert close(a_m, 5.34e-9, 0.01)
t_1cm = math.sqrt(2 * 0.01 / a_m); assert 1900 < t_1cm < 1960                    # ≈ 1936 s ≈ 32 min
F_earth = G * ME * 75 / RE ** 2; assert close(F_earth, 733, 0.002); assert close(F_earth / F_mv, 1.83e9, 0.01)
g0 = G * ME / RE ** 2; assert close(g0, 9.77, 0.002)
W_moon = 750 * 3.7 ** 2 / 81; assert close(W_moon, 126.8, 0.002)
vesc_e = math.sqrt(2 * 9.8 * RE); assert close(vesc_e, 11.2e3, 0.002)
vesc_m = math.sqrt(2 * G * 7.34e22 / 1.74e6); assert close(vesc_m, 2.37e3, 0.003)
assert math.sqrt(2 * 125 / 10) == 5 and 10 * 5 == 50 and 125 - 0.5 * 10 * 2.5 ** 2 == 93.75
assert math.sqrt(2 * 10 * 4.05) == 9 and abs(2 * math.sqrt(2 * 4.05 / 10) - 1.8) < 1e-12
assert 2 * 5 / 5 ** 2 == 0.4                                                       # Ex 5a
assert close(49 / 6, 8.17, 0.001)                                                  # Ex 5c
assert math.sqrt(2 * 10 * 500) == 100 and 2 * 100 / 10 == 20                       # Ex 5d
assert 10 * 1 == 10 and 0.5 * 10 * 1 ** 2 == 5                                     # Ex 5e
F_em = 6.7e-11 * 6e24 * 7.4e22 / (3.84e8) ** 2; assert close(F_em, 2.0e20, 0.02)  # Ex 5f
M_sun = 3.5e22 * (1.5e11) ** 2 / (6.7e-11 * 6e24); assert close(M_sun, 1.96e30, 0.002)  # Ex 5g
assert close(2 ** 1.5, math.sqrt(8)) and close(math.sqrt(8), 2.828, 0.001)          # Ex 4
assert 735 == 75 * 9.8                                                              # weight of Rajeev
g_iss = G * ME / (RE + 400e3) ** 2; assert close(g_iss, 8.6, 0.02)                  # table: 400 km -> 8.7
g_geo = G * ME / (RE + 35700e3) ** 2; assert close(g_geo, 0.225, 0.02)              # table: 35700 km -> 0.225
v_orb = math.sqrt(G * ME / RE); assert close(vesc_e / 1000, 11.2, 0.01) and close(v_orb / 1000, 7.9, 0.01)

N = Notes("SCIENCE & TECHNOLOGY – I", "Ch1", class_label="10")
N.title("Chapter 1 : Gravitation", "Complete notes for SSC Board  •  with CET / NEET / JEE foundation points")
N.box("key", "Chapter at a glance", ["Gravitation  •  Circular motion and centripetal force", "Kepler’s three laws of planetary motion",
      "Newton’s universal law of gravitation (and how Kepler’s 3rd law gives the inverse-square law)",
      "Acceleration due to gravity g – its value and variation; mass and weight", "Free fall and equations of motion  •  Gravitational potential energy  •  Escape velocity"])

# ---------------- 1 ----------------
N.h1("1. Gravitation – How It Was Discovered")
N.bullets(["Gravitational force is a <b>universal force</b>: it acts between any two objects in the universe, not only on the earth.",
           "Sir Isaac Newton wondered why an apple always falls <b>vertically downward</b> and not at an angle or sideways.",
           "He concluded: the <b>earth attracts the apple</b> and this force is directed towards the <b>centre of the earth</b>. The line from the apple to the earth’s centre is the vertical at that place, so the apple falls vertically.",
           "Newton then asked: if this force acts on apples at different heights, can it also act on the <b>moon</b>, the planets and the Sun? – This led to the universal law of gravitation."])
N.figure(fig["concept"], 11.5, "Gravitational force on a falling apple and between the earth and the moon")
N.box("def", "Sir Isaac Newton (1642–1727)", ["English scientist; gave the laws of motion, equations of motion and theory of gravity in his book <b><i>Principia</i></b>.",
      "Mathematically derived Kepler’s laws using his theory of gravity; invented <b>calculus</b>; built the first <b>reflecting telescope</b>; worked on light, heat and sound."])
N.h2("Force and motion (recall)")
N.bullets(["A force is needed to change the <b>speed</b> or the <b>direction</b> of motion (or both) of an object.",
           "Newton’s laws: (1) inertia – a body stays at rest or in uniform motion unless a force acts; (2) F = ma; (3) action and reaction are equal and opposite."])

# ---------------- 2 ----------------
N.h1("2. Circular Motion and Centripetal Force")
N.activity("stone tied to a string", ["<b>Do:</b> Tie a stone to a string and whirl it in a circle.",
           "<b>Observe:</b> We must keep pulling the string <b>towards the centre</b> (our hand). If we release the string, the stone flies off along a <b>straight line tangent</b> to the circle at that point.",
           "<b>Conclude:</b> A body moving in a circle needs a force directed towards the centre. Its velocity at every instant is along the tangent. (Same as a ₹5 coin flying off a rotating disc along the tangent.)"])
N.figure(fig["stone"], 12.0, "Stone whirled on a string: (a) centripetal force and tangential velocity, (b) motion along the tangent when released")
N.box("def", "Centripetal force", ["The force acting on an object moving along a circle, directed <b>towards the centre</b> of the circle, is called the <b>centripetal force</b> (‘centre-seeking’).",
      "Magnitude for uniform circular motion:  <b>F = mv<sup>2</sup>/r</b>  (m = mass, v = speed, r = radius)."])
N.bullets(["The moon’s direction and speed keep changing as it goes round the earth, so a force must act on it continuously – the <b>earth’s attraction</b> provides this centripetal force.",
           "Similarly, the <b>Sun attracts the planets</b>; this provides the centripetal force for their motion around the Sun.",
           "If no force acted, the moon would move away in a straight line (Newton’s first law)."])

# ---------------- 3 ----------------
N.h1("3. Kepler’s Laws of Planetary Motion")
N.para("Johannes Kepler studied the planetary positions recorded (with the naked eye) by Tycho Brahe and found that planetary motion follows three laws. He had <b>no explanation</b> for why planets obey them – Newton later explained them through gravitation.", after=3)
N.box("remember", "Ellipse (needed for the first law)", ["An ellipse is the curve obtained when a cone is cut by an inclined plane. It has <b>two foci</b> F<sub>1</sub> and F<sub>2</sub>.",
      "For every point on the ellipse, the <b>sum of distances to the two foci is constant</b>: AF<sub>1</sub> + AF<sub>2</sub> = BF<sub>1</sub> + BF<sub>2</sub> = CF<sub>1</sub> + CF<sub>2</sub>."])
N.figure(fig["ellipse"], 9.0, "An ellipse with foci F₁ and F₂")
N.box("key", "Kepler’s three laws", ["<b>First law (law of orbits):</b> The orbit of a planet is an <b>ellipse with the Sun at one of the foci</b>.",
      "<b>Second law (law of areas):</b> The line joining the planet and the Sun <b>sweeps equal areas in equal intervals of time</b>.",
      "<b>Third law (law of periods):</b> The <b>square of the period</b> of revolution of a planet around the Sun is directly proportional to the <b>cube of its mean distance</b> from the Sun:  T<sup>2</sup> ∝ r<sup>3</sup>, i.e. T<sup>2</sup>/r<sup>3</sup> = constant = K."])
N.figure(fig["kepler"], 11.5, "Kepler’s second law – equal areas swept in equal times (areas computed to be equal)")
N.bullets(["AB and CD are distances covered in equal times, so <b>area ASB = area CSD</b>.",
           "Since AB (near the Sun) is longer than CD (far from the Sun), the planet moves <b>fastest when nearest the Sun</b> (perihelion) and <b>slowest when farthest</b> (aphelion).",
           "<b>Use your brain power:</b> if area ESF = area ASB, then the planet takes the <b>same time</b> to go from E to F as from A to B."])
N.eqn(r"$T^2 \propto r^3 \quad\Rightarrow\quad \dfrac{T^2}{r^3} = K\ (\mathrm{constant})$")
N.box("def", "Johannes Kepler (1571–1630)", "German astronomer and mathematician; helper to Tycho Brahe in Prague (1600); became Royal mathematician after Brahe’s death (1601). Used Brahe’s observations to discover the laws of planetary motion.")

# ---------------- 4 ----------------
N.h1("4. Newton’s Universal Law of Gravitation")
N.box("key", "Statement", "Every object in the universe attracts every other object with a force which is <b>directly proportional to the product of their masses</b> and <b>inversely proportional to the square of the distance</b> between them.")
N.figure(fig["masses"], 9.5, "Gravitational force between two masses")
N.eqn(r"$F \propto \dfrac{m_1 m_2}{d^2} \qquad\Rightarrow\qquad F = G\,\dfrac{m_1 m_2}{d^2}$")
N.bullets(["G = <b>universal gravitational constant</b>; G = 6.67 × 10<sup>-11</sup> N m<sup>2</sup> kg<sup>-2</sup> (first measured by <b>Henry Cavendish</b>).",
           "Meaning of G: the gravitational force between two masses of 1 kg each kept 1 m apart.",
           "If one mass is doubled, the force doubles. If the distance is doubled, the force becomes <b>one-fourth</b>.",
           "For spherical bodies the force acts along the line joining their <b>centres</b> and d = distance between centres. For irregular bodies, along the line joining their <b>centres of mass</b>.",
           "<b>Centre of mass:</b> the point (inside or outside the object) where the whole mass can be assumed to be concentrated. For a uniform sphere it is the geometrical centre; for any uniform object it is the centroid."])
N.derivation("Derivation: SI unit of G", ["From F = Gm<sub>1</sub>m<sub>2</sub>/d<sup>2</sup>,  G = Fd<sup>2</sup>/(m<sub>1</sub>m<sub>2</sub>).",
             ("eq", r"$\mathrm{unit\ of\ } G = \dfrac{\mathrm{N \times m^2}}{\mathrm{kg \times kg}} = \mathrm{N\,m^2\,kg^{-2}}$")])
N.derivation("Derivation: Inverse-square law from Kepler’s third law (Newton’s reasoning)", [
    "1. Assume a planet of mass m moves in a circular orbit of radius r around the Sun with uniform speed v. The centripetal force is",
    ("eq", r"$F = \dfrac{m v^2}{r}$"),
    "2. In one revolution it covers the perimeter 2πr in time T (period), so",
    ("eq", r"$v = \dfrac{2\pi r}{T} \quad\Rightarrow\quad F = \dfrac{m}{r}\left(\dfrac{2\pi r}{T}\right)^2 = \dfrac{4\pi^2 m r}{T^2}$"),
    "3. Multiply and divide by r<sup>2</sup>:",
    ("eq", r"$F = \dfrac{4\pi^2 m}{r^2} \times \dfrac{r^3}{T^2}$"),
    "4. By Kepler’s third law T<sup>2</sup>/r<sup>3</sup> = K, so r<sup>3</sup>/T<sup>2</sup> = 1/K:",
    ("eq", r"$F = \dfrac{4\pi^2 m}{K}\cdot\dfrac{1}{r^2} \qquad \dfrac{4\pi^2 m}{K} = \mathrm{constant} \;\Rightarrow\; F \propto \dfrac{1}{r^2}$"),
    "5. Newton identified this centripetal force with <b>gravity</b> and postulated the inverse-square law of gravitation."])
N.bullets(["Gravitational force is the <b>weakest</b> force in nature, yet it controls the universe because planets and stars have <b>huge masses</b>.",
           "<b>Use your brain power:</b> two objects on a table (or two friends) do attract each other, but the force is extremely small (~10<sup>-7</sup> N) and is much less than friction, so they don’t move towards each other."])
N.example("Mahendra (75 kg) and Virat (80 kg) sit 1 m apart. Find the gravitational force between them. (G = 6.67 × 10<sup>-11</sup> N m<sup>2</sup>/kg<sup>2</sup>)",
          ["F = Gm<sub>1</sub>m<sub>2</sub>/r<sup>2</sup> = 6.67 × 10<sup>-11</sup> × 75 × 80 / 1<sup>2</sup>"], "F = 4.002 × 10<sup>-7</sup> N (very small)")
N.example("If the bench is frictionless, what is Mahendra’s velocity towards Virat after 1 s? Will it change with time?",
          ["a = F/m = 4.002 × 10<sup>-7</sup>/75 = 5.34 × 10<sup>-9</sup> m/s<sup>2</sup>;  v = u + at = 0 + 5.34 × 10<sup>-9</sup> × 1",
           "Velocity will keep increasing; acceleration also increases because the distance decreases and the force increases."], "v = 5.34 × 10<sup>-9</sup> m/s")
N.example("(Use your brain power) Assuming constant acceleration, how long will Mahendra take to move 1 cm towards Virat?",
          ["s = ut + ½at<sup>2</sup> with u = 0:  t = √(2s/a) = √(2 × 0.01 / 5.34 × 10<sup>-9</sup>)"], "t ≈ 1.94 × 10<sup>3</sup> s ≈ 32 minutes")
N.h2("Tides – an effect of the moon’s gravity")
N.bullets(["The sea level at a place rises and falls <b>twice a day</b> at regular intervals.",
           "Water directly under the moon is pulled towards it → level rises → <b>high tide</b>. At places 90° away, the level is minimum → <b>low tide</b>.",
           "(Also: a second high tide occurs on the side of the earth opposite the moon.)"])
N.figure(fig["tides"], 11.0, "High and low tides due to the moon")

# ---------------- 5 ----------------
N.h1("5. Earth’s Gravitational Force")
N.bullets(["The earth’s centre of mass is at its centre, so the force on any object due to the earth is directed towards the <b>centre of the earth</b>; that is why objects fall vertically.",
           "A stone thrown upward is pulled down continuously, its velocity decreases to zero, and then it falls back. Its maximum height depends on its initial velocity.",
           "<b>Apple and earth:</b> the apple attracts the earth with an <b>equal force</b> (third law). But the earth’s mass is enormous, so its acceleration (a = F/M) is negligible; the apple’s acceleration is large, so the apple falls.",
           "The moon and satellites are attracted by the earth but do not fall on it because of their <b>velocity along the orbit</b>."])
N.example("Find the gravitational force due to the earth on Mahendra (75 kg). M = 6 × 10<sup>24</sup> kg, R = 6.4 × 10<sup>6</sup> m.",
          ["F = GMm/R<sup>2</sup> = 6.67 × 10<sup>-11</sup> × 6 × 10<sup>24</sup> × 75 / (6.4 × 10<sup>6</sup>)<sup>2</sup>",
           "This is 1.83 × 10<sup>9</sup> times the force between Mahendra and Virat."], "F = 733 N")
N.example("Starting from rest, what is Mahendra’s velocity after 1 s when falling under this force?",
          ["a = F/m = 733/75 = 9.77 m/s<sup>2</sup>;  v = u + at = 0 + 9.77 × 1"], "v = 9.77 m/s")

# ---------------- 6 ----------------
N.h1("6. Acceleration due to Gravity (g)")
N.box("def", "Definition", "The acceleration produced in a body due to the gravitational force of the earth is called <b>acceleration due to gravity</b> (g). It is a vector directed towards the centre of the earth (vertically downward). SI unit: m/s<sup>2</sup>.")
N.derivation("Derivation: g = GM/R²", ["Let an object of mass m be at distance r from the centre of the earth (mass M).",
    "By the law of gravitation and by Newton’s second law:",
    ("eq", r"$F = \dfrac{GMm}{r^2}\ \ldots(3) \qquad\qquad F = mg\ \ldots(4)$"),
    "Equating (3) and (4):",
    ("eq", r"$mg = \dfrac{GMm}{r^2} \;\Rightarrow\; g = \dfrac{GM}{r^2}\ \ldots(5)$"),
    "On the surface r = R (radius of the earth):",
    ("eq", r"$g = \dfrac{GM}{R^2} = \dfrac{6.67\times10^{-11}\times 6\times10^{24}}{(6.4\times10^{6})^2} = 9.77\ \mathrm{m/s^2}$")])
N.bullets(["g depends only on the <b>mass and radius of the earth</b>, not on the mass or any property of the falling object – so g is the same for all objects at a place.",
           "<b>Can you tell?</b> If the earth’s mass were doubled and radius halved: g′ = G(2M)/(R/2)<sup>2</sup> = 8GM/R<sup>2</sup> = <b>8g</b>.",
           "<b>Think about it:</b> no gravity → no weight, no atmosphere, no orbits; if G were doubled, all gravitational forces and g would double."])
N.box("exam", "g vs G (frequently asked)", ["<b>g</b>: acceleration due to gravity; varies from place to place; unit m/s<sup>2</sup>; vector; ≈ 9.8 m/s<sup>2</sup> on earth.",
      "<b>G</b>: universal gravitational constant; same everywhere in the universe; unit N m<sup>2</sup>/kg<sup>2</sup>; scalar; 6.67 × 10<sup>-11</sup>.",
      "Relation: g = GM/R<sup>2</sup>."])

# ---------------- 7 ----------------
N.h1("7. Variation in the Value of g")
N.h2("A. Along the surface of the earth (latitude)")
N.bullets(["The earth is not a perfect sphere – due to rotation it <b>bulges at the equator</b> and is <b>flatter at the poles</b>.",
           "Radius is largest at the equator and smallest at the poles; since g = GM/R<sup>2</sup>:",
           "g is <b>highest at the poles (9.832 m/s<sup>2</sup>)</b> and decreases with decreasing latitude; <b>lowest at the equator (9.78 m/s<sup>2</sup>)</b>."])
N.figure(fig["shape"], 8.5, "Shape of the earth and variation of g with latitude")
N.h2("B. With height")
N.bullets(["Going up increases r in g = GM/r<sup>2</sup>, so g decreases.",
           "For heights small compared with R (6400 km) the change is negligible – an aeroplane at 10 km changes r from 6400 to 6410 km only.",
           "For satellites the change is large and must be taken into account."])
N.table([["Place", "Height (km)", "g (m/s<sup>2</sup>)"], ["Surface of the earth (average)", "0", "9.8"], ["Mount Everest", "8.8", "9.8"],
         ["Max. height reached by man-made balloon", "36.6", "9.77"], ["Typical weather satellite", "400", "8.7"], ["Communication satellite", "35700", "0.225"]], widths=[9.0, 3.5, 4.5])
N.shade_header()
N.h2("C. With depth")
N.bullets(["Going inside, r decreases, but the part of the earth’s mass that pulls the object (M in g = GM/r<sup>2</sup>) also decreases.",
           "The combined effect: <b>g decreases with depth</b>, and <b>g = 0 at the centre</b> of the earth.",
           "<b>Why zero at the centre?</b> At the centre, the earth’s mass surrounds the object equally on all sides; the pulls in all directions cancel, so the net force and g are zero.",
           "Direction of gravitational force inside the earth is still towards the centre."])
N.figure(fig["ggraph"], 10.0, "Variation of g with distance from the centre of the earth (uniform earth)")
N.box("exam", "CET / JEE corner – formulas for variation of g", ["Height h (h ≪ R): g<sub>h</sub> ≈ g(1 – 2h/R);  exact: g<sub>h</sub> = g R<sup>2</sup>/(R + h)<sup>2</sup>.",
      "Depth d: g<sub>d</sub> = g(1 – d/R) → zero at d = R (centre).",
      "Check of the table above: g at 400 km = GM/(R + h)<sup>2</sup> ≈ 8.6–8.7 m/s<sup>2</sup>; at 35 700 km ≈ 0.225 m/s<sup>2</sup>."])
N.bullets(["Every planet and satellite has a different g (g = GM/R<sup>2</sup>). On the <b>moon g is about 1/6th</b> of that on the earth – with the same effort we can jump about 6 times higher there."])

# ---------------- 8 ----------------
N.h1("8. Mass and Weight")
N.table([["Mass", "Weight"], ["Amount of matter in an object", "Force with which the earth (planet) attracts the object"], ["Scalar quantity", "Vector quantity (towards the centre of the earth)"],
         ["SI unit: kilogram (kg)", "SI unit: newton (N)"], ["Same everywhere – does not change on another planet", "Changes from place to place as g changes"],
         ["Measure of inertia (Newton’s first law)", "W = mg"], ["Measured by a beam (two-pan) balance – compares masses", "Measured by a spring balance"]], widths=[8.5, 8.5])
N.shade_header()
N.bullets(["In daily language “weight 75 kg” means mass 75 kg; the real weight = mg = 75 × 9.8 = <b>735 N</b>. Weight of 1 kg = 9.8 N.",
           "Weighing machines tell us mass; two-pan balances in shops compare two weights (i.e. two masses).",
           "<b>Use your brain power:</b> weight decreases as we go up. At distance 2R from the centre, g becomes g/4, so weight becomes <b>one-fourth</b>."])
N.example("A person weighs 750 N on earth. Find his weight on the moon if M<sub>E</sub>/M<sub>M</sub> = 81 and R<sub>E</sub>/R<sub>M</sub> = 3.7.",
          ["On earth: 750 = mGM<sub>E</sub>/R<sub>E</sub><sup>2</sup> → m = 750R<sub>E</sub><sup>2</sup>/(GM<sub>E</sub>)",
           "On moon: W<sub>M</sub> = mGM<sub>M</sub>/R<sub>M</sub><sup>2</sup> = 750 × (R<sub>E</sub>/R<sub>M</sub>)<sup>2</sup> × (M<sub>M</sub>/M<sub>E</sub>) = 750 × (3.7)<sup>2</sup> × 1/81"],
          "W<sub>M</sub> = 126.8 N ≈ 1/6 of the weight on earth (so g<sub>moon</sub> ≈ g/6)")

# ---------------- 9 ----------------
N.h1("9. Free Fall")
N.activity("release a stone", ["<b>Holding:</b> gravity acts on the stone, balanced by the upward force of our hand → stone at rest.",
           "<b>Released:</b> only the earth’s gravitational force acts → the stone falls with increasing velocity."])
N.box("def", "Free fall", ["An object moving <b>under the influence of gravity alone</b> is said to be in <b>free fall</b>.",
      "In air, friction and buoyant force also act, so <b>true free fall is possible only in vacuum</b>.",
      "The moon and artificial satellites move only under the earth’s gravity → they are in free fall."])
N.h2("Equations of motion for free fall (u = 0, a = g)")
N.eqn(r"$v = g\,t \qquad\qquad s = \dfrac{1}{2}\,g\,t^2 \qquad\qquad v^2 = 2\,g\,s$")
N.bullets(["For an object thrown <b>upward</b>, acceleration is opposite to velocity: take a = <b>–g</b>. The magnitude of g is the same; the velocity decreases.",
           "Galileo (about 1590, leaning tower of Pisa): two spheres of different masses dropped together reach the ground together – since g is the same for all objects.",
           "A feather falls slower than a stone in air due to air friction and buoyancy; <b>in vacuum both reach together</b>.",
           "<b>Use your brain power:</b> a heavier object feels a larger force, but its inertia (mass) is larger in the same ratio, so a = F/m = g is the same."])
N.example("An iron ball of 3 kg is released from 125 m (g = 10 m/s<sup>2</sup>). Find (i) time to reach the ground, (ii) velocity on reaching the ground, (iii) height at half the time.",
          ["(i) s = ut + ½at<sup>2</sup>: 125 = 0 + ½ × 10 × t<sup>2</sup> = 5t<sup>2</sup> → t<sup>2</sup> = 25 → <b>t = 5 s</b>",
           "(ii) v = u + at = 0 + 10 × 5 = <b>50 m/s</b>",
           "(iii) at t = 2.5 s: s = ½ × 10 × 2.5<sup>2</sup> = 31.25 m fallen → height = 125 – 31.25 = <b>93.75 m</b>",
           "Note: the mass (3 kg) is not needed – free fall does not depend on mass."])
N.example("A tennis ball is thrown up and reaches 4.05 m. Find its initial velocity and the total time to come back (g = 10 m/s<sup>2</sup>).",
          ["Upward: v = 0, a = –10, s = 4.05: v<sup>2</sup> = u<sup>2</sup> + 2as → 0 = u<sup>2</sup> – 81 → <b>u = 9 m/s</b>",
           "Downward: u = 0, a = 10, s = 4.05: 4.05 = 5t<sup>2</sup> → t<sup>2</sup> = 0.81 → t = 0.9 s; time up = time down",
           "Total time = 2 × 0.9 = <b>1.8 s</b>"])
N.figure(fig["throw"], 14.0, "Height–time and velocity–time graphs for the tennis ball (u = 9 m/s)")
N.derivation("Derivation: Time to go up = time to come down (Exercise 2d)", [
    "Going up with initial velocity u, final velocity 0, a = –g:  0 = u – g t<sub>1</sub>  →  t<sub>1</sub> = u/g; height h = u<sup>2</sup>/2g.",
    "Coming down from h with u = 0, a = g:  h = ½ g t<sub>2</sub><sup>2</sup>  →  t<sub>2</sub> = √(2h/g) = √(2u<sup>2</sup>/2g<sup>2</sup>) = u/g.",
    "Hence <b>t<sub>1</sub> = t<sub>2</sub></b> and the total time of flight = 2u/g."])

# ---------------- 10 ----------------
N.h1("10. Gravitational Potential Energy")
N.bullets(["Potential energy = energy stored due to position or state. Earlier we took PE = mgh with PE = 0 on the ground – valid only when h ≪ R (g constant).",
           "For large heights g decreases; at <b>infinite distance</b> g = 0 and the earth’s force does not act, so it is better to take <b>PE = 0 at infinity</b>.",
           "Then at all finite distances the gravitational PE is <b>negative</b>."])
N.eqn(r"$\mathrm{PE\ at\ height\ } h = -\dfrac{GMm}{R+h} \qquad\qquad \mathrm{PE\ on\ the\ surface} = -\dfrac{GMm}{R}$")

# ---------------- 11 ----------------
N.h1("11. Escape Velocity")
N.bullets(["A ball thrown up reaches maximum height s = u<sup>2</sup>/2g (from v<sup>2</sup> = u<sup>2</sup> + 2as with v = 0, a = –g). Higher u → greater height.",
           "As the ball rises, g decreases, so the downward pull weakens. Above a certain initial velocity, the object overcomes the earth’s pull and <b>never returns</b>.",
           "Gravity becomes zero only at infinite distance, so the object must reach infinity (and come to rest there)."])
N.box("def", "Escape velocity", "The minimum initial velocity with which an object must be projected vertically upward from the surface of a planet so that it escapes the planet’s gravitational field for ever is called the <b>escape velocity</b> (v<sub>esc</sub>).")
N.figure(fig["escape"], 13.0, "Energy of the object at the surface and at infinity")
N.derivation("Derivation of escape velocity (law of conservation of energy)", [
    "On the surface: KE = ½mv<sub>esc</sub><sup>2</sup>, PE = –GMm/R, so total energy",
    ("eq", r"$E_1 = \dfrac{1}{2} m v_{esc}^2 - \dfrac{GMm}{R}$"),
    "At infinity the object is at rest: KE = 0 and PE = –GMm/∞ = 0, so E<sub>2</sub> = 0.",
    "By conservation of energy, E<sub>1</sub> = E<sub>2</sub>:",
    ("eq", r"$\dfrac{1}{2} m v_{esc}^2 - \dfrac{GMm}{R} = 0 \;\Rightarrow\; v_{esc}^2 = \dfrac{2GM}{R} \;\Rightarrow\; v_{esc} = \sqrt{\dfrac{2GM}{R}}$"),
    "Since GM = gR<sup>2</sup>:",
    ("eq", r"$v_{esc} = \sqrt{2gR} = \sqrt{2 \times 9.8 \times 6.4\times10^{6}} \approx 11.2\ \mathrm{km/s}$")])
N.bullets(["v<sub>esc</sub> does <b>not depend on the mass</b> of the object; it depends on the mass and radius of the planet.",
           "Spacecraft sent to the moon or other planets must have initial velocity greater than the escape velocity."])
N.example("Find the escape velocity on the moon (M = 7.34 × 10<sup>22</sup> kg, R = 1.74 × 10<sup>6</sup> m).",
          ["v<sub>esc</sub> = √(2GM/R) = √(2 × 6.67 × 10<sup>-11</sup> × 7.34 × 10<sup>22</sup> / 1.74 × 10<sup>6</sup>)"], "v<sub>esc</sub> = 2.37 km/s")
N.h2("Weightlessness in space")
N.figure(fig["orbit"], 8.0, "A spacecraft in orbit is in free fall")
N.bullets(["At the space station g is only about 11% less than on the surface, so <b>height is not the reason</b> for weightlessness.",
           "The spacecraft, the astronauts and objects inside are all in <b>free fall</b> with the same acceleration; an object released by an astronaut stays at rest relative to her and appears weightless.",
           "The spacecraft does not fall on the earth because of its velocity along the orbit."])
N.box("exam", "NEET / CET / JEE corner", ["Orbital velocity near the surface v<sub>o</sub> = √(GM/R) = √(gR) ≈ 7.9 km/s;  v<sub>esc</sub> = √2 × v<sub>o</sub>.",
      "Kepler’s second law follows from conservation of angular momentum – the planet is fastest at perihelion.",
      "Gravitational waves: ‘waves on the fabric of space-time’, predicted by <b>Einstein (1916)</b>, detected exactly 100 years later by <b>LIGO</b> (Laser Interferometric Gravitational Wave Observatory); Indian scientists contributed."])

# ---------------- exercise ----------------
N.h1("Textbook Exercise – Answer Points")
N.para("<b>1. Match the connected items:</b>", after=1)
N.table([["I", "II", "III"], ["Mass", "kg", "Measure of inertia"], ["Weight", "N", "Depends on height"], ["Acceleration due to gravity", "m/s<sup>2</sup>", "Zero at the centre"],
         ["Gravitational constant", "N m<sup>2</sup>/kg<sup>2</sup>", "Same in the entire universe"]], widths=[6.0, 4.0, 7.0])
N.shade_header()
N.bullets(sym="▪", items=["<b>2a.</b> Mass = matter (kg, scalar, constant); weight = mg (N, vector, varies). On Mars the <b>mass stays the same</b> but the <b>weight is different</b> because g on Mars is different.",
            "<b>2b.</b> Free fall – motion under gravity alone; g – acceleration due to the earth’s gravity; escape velocity – minimum velocity to escape the gravitational field; centripetal force – force towards the centre for circular motion.",
            "<b>2c.</b> Kepler’s laws as in Section 3; the third law (T<sup>2</sup> ∝ r<sup>3</sup>) with F = mv<sup>2</sup>/r gives F ∝ 1/r<sup>2</sup> (derivation in Section 4).",
            "<b>2d.</b> See derivation in Section 9: t<sub>up</sub> = t<sub>down</sub> = u/g.",
            "<b>2e.</b> If g doubles, the weight mg doubles, so the normal reaction and hence the friction (∝ normal force) double – twice the force is needed to pull the object.",
            "<b>3.</b> At the centre the earth’s mass surrounds the object symmetrically; attractions in all directions cancel → net force zero → g = 0.",
            "<b>4.</b> T<sup>2</sup> ∝ R<sup>3</sup>: T′<sup>2</sup>/T<sup>2</sup> = (2R)<sup>3</sup>/R<sup>3</sup> = 8 → <b>T′ = √8 T = 2√2 T ≈ 2.83 T</b>. (The PDF text shows ‘8 T’ – the square-root sign is missing.)",
            "<b>5a.</b> s = ½gt<sup>2</sup>: 5 = ½ g (5)<sup>2</sup> → <b>g = 0.4 m/s<sup>2</sup></b>.",
            "<b>5b.</b> g ∝ M/R<sup>2</sup>; R<sub>B</sub> = 2R<sub>A</sub> and g<sub>B</sub> = g<sub>A</sub>/2 → M<sub>B</sub>/(4R<sub>A</sub><sup>2</sup>) = M<sub>A</sub>/(2R<sub>A</sub><sup>2</sup>) → <b>M<sub>B</sub> = 2M<sub>A</sub></b>.",
            "<b>5c.</b> Mass on moon = <b>5 kg</b>; weight = 49/6 = <b>8.17 N</b>.",
            "<b>5d.</b> v<sup>2</sup> = u<sup>2</sup> – 2gh: u = √(2 × 10 × 500) = <b>100 m/s</b>; time up = u/g = 10 s, total = <b>20 s</b>.",
            "<b>5e.</b> v = gt = <b>10 m/s</b>; h = ½gt<sup>2</sup> = <b>5 m</b>.",
            "<b>5f.</b> F = 6.7 × 10<sup>-11</sup> × 6 × 10<sup>24</sup> × 7.4 × 10<sup>22</sup>/(3.84 × 10<sup>8</sup>)<sup>2</sup> ≈ <b>2 × 10<sup>20</sup> N</b> (convert km to m!).",
            "<b>5g.</b> M<sub>S</sub> = Fd<sup>2</sup>/(Gm) = 3.5 × 10<sup>22</sup> × (1.5 × 10<sup>11</sup>)<sup>2</sup>/(6.7 × 10<sup>-11</sup> × 6 × 10<sup>24</sup>) = <b>1.96 × 10<sup>30</sup> kg</b>."])

# ---------------- revision ----------------
N.h1("Formula Sheet and Quick Revision")
N.table([["Quantity", "Formula", "Unit / value"], ["Centripetal force", "F = mv<sup>2</sup>/r", "N"], ["Kepler’s third law", "T<sup>2</sup>/r<sup>3</sup> = K", "–"],
         ["Law of gravitation", "F = Gm<sub>1</sub>m<sub>2</sub>/d<sup>2</sup>", "G = 6.67 × 10<sup>-11</sup> N m<sup>2</sup> kg<sup>-2</sup>"], ["g on surface", "g = GM/R<sup>2</sup>", "9.8 m/s<sup>2</sup>"],
         ["Weight", "W = mg", "N"], ["Free fall", "v = gt, s = ½gt<sup>2</sup>, v<sup>2</sup> = 2gs", "–"], ["Max height (thrown up)", "h = u<sup>2</sup>/2g", "m"],
         ["Gravitational PE", "–GMm/(R + h)", "J"], ["Escape velocity", "v<sub>esc</sub> = √(2GM/R) = √(2gR)", "11.2 km/s (earth), 2.37 km/s (moon)"]], widths=[4.6, 6.2, 6.2])
N.shade_header()
N.box("board", "Board exam tips", ["Derivations most asked: inverse-square law from Kepler’s third law; g = GM/R<sup>2</sup>; escape velocity.",
      "Always write ‘Given’, formula, substitution with units, and the boxed answer. Convert km → m before substituting.",
      "Diagrams: Kepler’s second law (equal areas), stone whirled on a string."])

N.h1("Practice MCQs (Board + CET / NEET)")
N.n = 0
N.mcqs([("The SI unit of G is", ["N m/kg", "N m<sup>2</sup>/kg<sup>2</sup>", "N kg<sup>2</sup>/m<sup>2</sup>", "m/s<sup>2</sup>"], "b"),
        ("If the distance between two masses is doubled, the force becomes", ["double", "half", "one-fourth", "four times"], "c"),
        ("The value of g is maximum at the", ["equator", "poles", "centre of earth", "height of 400 km"], "b"),
        ("Escape velocity on the earth is about", ["7.9 km/s", "11.2 km/s", "2.37 km/s", "3 × 10<sup>8</sup> m/s"], "b"),
        ("A planet moves fastest when it is", ["farthest from Sun", "nearest to Sun", "at any point", "midway"], "b"),
        ("Weight of a 10 kg mass on the moon (g<sub>m</sub> = g/6, g = 9.8) is about", ["98 N", "16.3 N", "10 N", "58.8 N"], "b"),
        ("The value of g at the centre of the earth is", ["9.8 m/s<sup>2</sup>", "infinite", "zero", "4.9 m/s<sup>2</sup>"], "c"),
        ("Kepler’s third law is", ["T ∝ r", "T<sup>2</sup> ∝ r<sup>3</sup>", "T<sup>3</sup> ∝ r<sup>2</sup>", "T ∝ r<sup>2</sup>"], "b"),
        ("If the earth’s mass doubles and radius halves, g becomes", ["2g", "4g", "8g", "g/2"], "c"),
        ("Astronauts feel weightless because they are", ["outside gravity", "in free fall", "in vacuum", "massless"], "b"),
        ("A body thrown up with 20 m/s (g = 10 m/s<sup>2</sup>) reaches a height of", ["10 m", "20 m", "40 m", "200 m"], "b"),
        ("The gravitational potential energy at infinity is taken as", ["mgh", "zero", "negative", "infinite"], "b")])
N.answer_key()
assert 20 ** 2 / (2 * 10) == 20 and close(10 * 9.8 / 6, 16.3, 0.003)

N.coverage(["Gravitation", "centripetal force", "Kepler", "ellipse", "foci", "equal areas", "T<sup>2</sup>".replace("<sup>", "").replace("</sup>", ""),
            "universal law of gravitation", "Cavendish", "centre of mass", "Principia", "calculus", "reflecting telescope", "Tycho Brahe",
            "tides", "acceleration due to gravity", "9.832", "9.78", "Mount Everest", "35700", "depth", "Mass and Weight", "inertia",
            "free fall", "vacuum", "Galileo", "feather", "potential energy", "infinity", "escape velocity", "11.2", "2.37",
            "weightless", "gravitational waves", "LIGO", "Einstein", "Mahendra", "126.8", "93.75", "1.8 s", "2√2"])
out = os.path.join(ROOT, "NOTES", "S1_Ch01_Gravitation", "S1_Ch01_Gravitation_Notes.docx")
print(N.save(out, "Gravitation – Notes"))
