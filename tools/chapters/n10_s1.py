"""Gurukul NOTES – Std 10 Science & Technology Part 1, Ch 10 Space Missions."""
import os, sys, math, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import n10_s1_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- checks ----------------
G, M, R = 6.67e-11, 6e24, 6.4e6
vc = lambda h: math.sqrt(G * M / (R + h))
per = lambda h, m=M: 2 * math.pi * math.sqrt((R + h) ** 3 / (G * m))
v1 = vc(35780e3); assert abs(v1 - 3080.2) < 1                                  # Ex 1: 3.08 km/s
T2 = 2 * 3.14 * (6400 + 35780) / 3.08; assert abs(T2 - 86003.4) < 1 and abs(T2 / 3600 - 23.89) < 0.01   # Ex 2
vesc = math.sqrt(2 * G * M / R); assert abs(vesc - 11180) < 5                    # 11.18 km/s
assert abs(math.sqrt(2 * G * 8 * M / (2 * R)) / vesc - 2) < 1e-9                  # Q5a -> 22.4 km/s
assert abs(per(35780e3, 4 * M) / per(35780e3) - 0.5) < 1e-9                       # Q5b -> ~12 h
r1 = R + 500e3; r2 = r1 * (2 * math.sqrt(2)) ** (2 / 3); assert abs(r2 / r1 - 2) < 1e-9   # Q5c: R + 2h1
assert 85 < per(300e3) / 60 < 95                                                  # LEO ~90 min
assert abs(vc(300e3) - 7730) < 20

N = Notes("SCIENCE & TECHNOLOGY – I", "Ch10", class_label="10")
N.title("Chapter 10 : Space Missions", "Complete notes for SSC Board  •  with CET / NEET / JEE foundation points")
N.box("key", "Chapter at a glance", ["Space missions – need and importance; two kinds of missions",
      "Artificial satellites and their classification by function (Indian satellite series and launchers)",
      "Orbits of satellites – critical velocity v<sub>c</sub> = √(GM/(R+h)); period; high, medium and low earth orbits",
      "Satellite launch vehicles – Newton’s third law, multi-stage vehicles, PSLV, space shuttle",
      "Missions away from the earth – escape velocity, moon and Mars missions; India and space technology; space debris"])
N.box("remember", "Can you recall?", ["<b>Space vs sky:</b> the sky is the blue dome we see above (light scattered by air); space is the vast region beyond the atmosphere containing all celestial bodies.",
      "Solar system: Sun, eight planets, their natural satellites, dwarf planets, asteroids, comets.  A <b>satellite</b> is an object revolving around a planet; the earth has <b>one natural satellite – the Moon</b>.",
      "Telescopes such as Hubble orbit the earth so that the atmosphere does not absorb or disturb the light they collect.",
      "From the Gravitation chapter: F = GMm/r<sup>2</sup>; centripetal force = mv<sup>2</sup>/r; escape velocity of earth ≈ 11.2 km/s."])
N.box("remember", "Do you know?", ["Yuri Gagarin (USSR) was the first person in space (1961). Neil Armstrong (USA) was the first person on the Moon (1969). Rakesh Sharma of India orbited the earth in 1984 in a Russian spacecraft. Kalpana Chawla and Sunita Williams of Indian origin flew on NASA missions."])

# ---------------- 1 ----------------
N.h1("1. Space Missions – Need and Importance")
N.bullets(["Since the second half of the twentieth century, space technology has made space voyages possible; more than a thousand artificial satellites orbit the earth.",
           "<b>Two types of missions:</b> (i) placing artificial satellites in orbits around the earth for research and applications; (ii) sending spacecraft to outer space to observe objects of the solar system (and beyond) closely.",
           "<b>Importance:</b> the world has become a <b>global village</b> – instant communication anywhere, worldwide news, internet; advance alerts of natural calamities; weather images (monsoon clouds); aerial surveillance in war; exploration of fossil fuels and minerals. Space technology is essential for national development."])
N.figure(fig["comm"], 11.5, "Communication through an artificial satellite")

# ---------------- 2 ----------------
N.h1("2. Artificial Satellites")
N.box("def", "Natural and artificial satellites", ["<b>Natural satellite:</b> an astronomical object orbiting the earth or any other planet (Moon for earth; some planets have many).",
      "<b>Artificial satellite:</b> a man-made object that revolves around the earth or any other planet in a fixed orbit.",
      "The first artificial satellite <b>Sputnik</b> was sent by the Soviet Union in <b>1957</b>. Satellites work on <b>solar energy</b> – solar photovoltaic panels on both sides like wings; instruments receive and transmit signals."])
N.table([["Type of satellite", "Function", "Indian series / launcher"],
         ["Weather satellite", "Study and prediction of weather", "INSAT, GSAT / GSLV"],
         ["Communication satellite", "Communication between different places in the world using specific waves", "INSAT, GSAT / GSLV"],
         ["Broadcast satellite", "Telecasting of television programmes", "INSAT, GSAT / GSLV"],
         ["Navigational satellite", "Fix the location of any place on earth in terms of precise latitude and longitude", "IRNSS / PSLV"],
         ["Military satellite", "Collect information for security", "–"],
         ["Earth observation satellite", "Study of forests, deserts, oceans, polar ice; exploration and management of natural resources; guidance during floods, earthquakes", "IRS / PSLV"]], widths=[4.0, 8.4, 4.4])
N.shade_header()
N.para("<b>Abbreviations:</b> INSAT – Indian National Satellite; GSAT – Geosynchronous Satellite; IRNSS – Indian Regional Navigation Satellite System; IRS – Indian Remote Sensing Satellite; GSLV – Geosynchronous Satellite Launch Vehicle; PSLV – Polar Satellite Launch Vehicle.", size=10.5)

# ---------------- 3 ----------------
N.h1("3. Orbits of Artificial Satellites")
N.bullets(["The function of a satellite decides the <b>height</b> of its orbit, its <b>shape</b> (circular/elliptical) and whether it is <b>parallel to the equator</b> or inclined.",
           "The launcher takes the satellite to the required height and gives it a specific velocity – the <b>critical velocity (v<sub>c</sub>)</b> – in a direction <b>tangential</b> to the orbit; the satellite then keeps revolving."])
N.figure(fig["orbit"], 8.5, "Orbit of an artificial satellite")
N.derivation("Derivation of critical velocity", [
    "A satellite of mass m revolves at height h with speed v<sub>c</sub>; radius of orbit r = R + h. The centripetal force needed is provided by the earth’s gravity:",
    ("eq", r"$\frac{m v_c^{2}}{R+h} = \frac{G M m}{(R+h)^{2}}$"),
    ("eq", r"$v_c^{2} = \frac{G M}{R+h}\qquad\Rightarrow\qquad v_c = \sqrt{\frac{G M}{R+h}}$"),
    "G = 6.67 × 10<sup>–11</sup> N m<sup>2</sup>/kg<sup>2</sup>; M = 6 × 10<sup>24</sup> kg; R = 6.4 × 10<sup>6</sup> m = 6400 km.",
    "<b>Conclusions:</b> v<sub>c</sub> does <b>not depend on the mass of the satellite</b>; as height h increases, v<sub>c</sub> <b>decreases</b>. Period of revolution T = 2π(R + h)/v<sub>c</sub>."])
N.h2("Classification of orbits by height")
N.table([["Orbit", "Height above earth’s surface", "Features / uses"],
         ["High Earth Orbit (HEO)", "≥ 35,780 km", "At 35,780 km, period ≈ 24 h. If the orbit is parallel to the equator the satellite appears stationary w.r.t. earth – <b>geosynchronous / geostationary</b>; observes one region continuously – meteorology, telephone, TV, radio signals."],
         ["Medium Earth Orbit (MEO)", "2000 km to 35,780 km", "Elliptical <b>polar orbits</b> pass over the poles – study of polar regions; period 2 to 24 h. Circular orbits at ≈ 20,200 km – <b>Global Positioning (GPS)</b> satellites."],
         ["Low Earth Orbit (LEO)", "180 km to 2000 km", "Scientific experiments, atmospheric studies; period ≈ 90 minutes. <b>International Space Station</b> and <b>Hubble telescope</b>."]], widths=[3.8, 3.6, 9.4])
N.shade_header()
N.figure(fig["orbits"], 10.0, "Low, medium and high earth orbits (to scale)")
N.figure(fig["geo"], 9.5, "Geostationary satellite – same period as the earth’s rotation")
N.box("remember", "Do you know?", ["Students of COEP (College of Engineering, Pune) built a small satellite <b>‘Swayam’</b> (about 1 kg), launched by ISRO in 2016; it orbits at about 515 km and was meant for point-to-point messaging."])
N.example("Find the tangential velocity of a satellite orbiting 35,780 km above the earth’s surface.",
          ["R + h = 6400 + 35780 = 42180 km = 42180 × 10<sup>3</sup> m",
           "v = √(GM/(R+h)) = √[(6.67 × 10<sup>–11</sup> × 6 × 10<sup>24</sup>) / (42180 × 10<sup>3</sup>)] = √(40.02 × 10<sup>13</sup> / 42180 × 10<sup>3</sup>) = √(9487909)"],
          "v ≈ 3080 m/s = 3.08 km/s")
N.example("How much time does this satellite take for one revolution?",
          ["T = 2π(R + h)/v  (km and km/s used together)", "T = 2 × 3.14 × 42180 / 3.08 = 86003 s"], "T ≈ 23.89 h ≈ 23 h 54 min – about one day (geosynchronous)")

# ---------------- 4 ----------------
N.h1("4. Satellite Launch Vehicles")
N.bullets(["A launch vehicle places a satellite in its orbit. It works on <b>Newton’s third law of motion</b>: fuel burns, the hot gases expand and are expelled forcefully through nozzles at the rear (action); a <b>thrust</b> (reaction) drives the vehicle upward.",
           "The structure and fuel depend on the weight of the satellite and the type of orbit. Fuel forms the <b>major part of the weight</b>.",
           "<b>Multi-stage vehicles:</b> when the fuel of the first stage is exhausted, its empty tank and engine are detached (fall into the sea or unpopulated land) and the next stage is ignited. The weight reduces step by step, so the vehicle gains <b>higher speed</b> with less fuel.",
           "<b>PSLV</b> (ISRO): four stages – first solid fuel (with strap-on solid boosters for initial thrust), second liquid, third solid, fourth liquid; satellite at the top.",
           "Launch vehicles can be used only once – costly. The USA developed the <b>space shuttle</b>, which returns to earth (except the fuel tank) and can be reused."])
N.figure(fig["pslv"], 15.0, "(a) Structure of PSLV  (b) Action–reaction and staging")
N.box("remember", "Always remember", ["A Diwali <b>rocket</b> is a small launcher – the burning fuel pushes gases down and the rocket goes up. A blown <b>balloon</b> released with its mouth open moves opposite to the escaping air – Newton’s third law."])

# ---------------- 5 ----------------
N.h1("5. Space Missions Away from the Earth")
N.bullets(["To travel into outer space a spacecraft must escape the earth’s gravity – its initial velocity must be greater than the <b>escape velocity</b>."])
N.derivation("Escape velocity", [
    "The kinetic energy given must at least equal the work needed to take the body from the surface to infinity (gravitational potential energy GMm/R):",
    ("eq", r"$\frac{1}{2} m v_{esc}^{2} = \frac{G M m}{R}\qquad\Rightarrow\qquad v_{esc} = \sqrt{\frac{2 G M}{R}}$"),
    ("eq", r"$v_{esc} = \sqrt{\frac{2 \times 6.67\times10^{-11} \times 6\times10^{24}}{6.4\times10^{6}}} = 11.18\times10^{3}\ \mathrm{m/s}$"),
    "So a spacecraft needs a minimum velocity of about <b>11.2 km/s</b> to leave the earth’s gravitational field. Note v<sub>esc</sub> = √2 × (orbital velocity close to the surface)."])
N.box("remember", "Do you know?", ["Light takes about <b>1 s</b> (more precisely ≈ 1.3 s) to travel from the Moon to the earth. The fastest spacecraft so far took <b>8 hours 36 minutes</b> to reach the Moon."])
N.h2("Moon missions")
N.bullets(["Executed by USA, Soviet Union, European countries, China, Japan and India.",
           "Soviet <b>Luna</b> series: Luna 2 (1959) was the first craft to reach the Moon; till 1975, 15 crafts analysed the Moon chemically and measured its gravity, density and radiation; the last four landed and brought back rock samples – all <b>unmanned</b>.",
           "USA: moon missions from 1962 to 1972, some <b>manned</b>; in July 1969 <b>Neil Armstrong</b> became the first human to step on the Moon.",
           "<b>Chandrayaan-1</b> (ISRO, 2008): placed in orbit around the Moon; sent information for about a year; most important discovery – <b>presence of water on the Moon’s surface</b> (India was the first to discover it)."])
N.h2("Mars missions")
N.bullets(["Mars is the next nearest object after the Moon; almost half of all Mars missions failed.",
           "ISRO’s <b>Mangalyaan</b> (Mars Orbiter Mission), built at minimum cost, was launched in November 2013 and placed in orbit around Mars in September 2014; it gave useful information about Mars’s surface and atmosphere."])
N.h2("Missions to other planets")
N.bullets(["Spacecraft have orbited planets, landed on some, flown past others; some have collected dust and stones from <b>asteroids and comets</b> and brought them to earth – helping us understand the origin and evolution of the solar system."])
N.table([["Astronaut", "Achievement (as given in the textbook)"],
         ["Rakesh Sharma", "First Indian in space; joint Indo-USSR programme with two Russian astronauts; stayed in space for 8 days."],
         ["Kalpana Chawla", "Aeronautical engineering degree from Punjab, doctorate from University of Colorado (1988); 336 hours in space; died when the Columbia spacecraft exploded while returning, on 1 February 2003."],
         ["Sunita Williams", "Went to the International Space Station on space shuttle Discovery (2006); worked 29 hours outside the station; record stay of 192 days in space."]], widths=[3.6, 13.2])
N.shade_header()

# ---------------- 6 ----------------
N.h1("6. India and Space Technology")
N.bullets(["India has developed launch vehicles that can put satellites of up to <b>2500 kg</b> into all types of orbits – <b>PSLV</b> and <b>GSLV</b>.",
           "<b>INSAT and GSAT</b> series – telecommunication, TV broadcasting, meteorology; TV, telephone and internet across the nation. <b>EDUSAT</b> – education.",
           "<b>IRS</b> series – monitoring and management of natural resources, disaster management.  <b>IRNSS</b> – precise position (latitude and longitude) of any place."])
N.table([["Satellite launch centres", "Space research organisations"], ["Thumba, Thiruvananthapuram", "Vikram Sarabhai Space Centre, Thiruvananthapuram"],
         ["Sriharikota", "Satish Dhawan Space Centre, Sriharikota"], ["Chandipur, Odisha", "Space Applications Centre, Ahmedabad"]], widths=[7.0, 9.8])
N.shade_header()
N.box("remember", "Introduction to scientist – Vikram Sarabhai", ["Considered the <b>father of the Indian space programme</b>. His efforts led to the Physical Research Laboratory (PRL), Ahmedabad. In 1962 the Indian National Committee for Space Research was formed under his chairmanship; the first launch centre was set up at Thumba in 1963. India’s first satellite <b>Aryabhatta</b> resulted from his efforts; he played an important role in establishing <b>ISRO</b>."])

# ---------------- 7 ----------------
N.h1("7. Space Debris and its Management")
N.bullets(["Besides working satellites, non-functional satellites, parts of launchers detached during launch, and fragments from collisions also revolve around the earth – <b>space debris</b>.",
           "An estimate made in 2016: about <b>2 crore</b> pieces longer than 1 cm orbit the earth.",
           "Debris can collide with and damage satellites and spacecraft; it is increasing daily and may make new launches difficult – so its <b>management</b> is essential; studies and experiments are going on."])

# ---------------- Exercise ----------------
N.h1("Textbook Exercise – Answer Points")
sym = "▪"
N.h2("Q1. Fill in the blanks and explain")
N.bullets(["(a) If the height of the orbit increases, the tangential velocity of the satellite will <b>decrease</b>, because v<sub>c</sub> = √(GM/(R+h)) – v<sub>c</sub> is inversely proportional to √(R+h).",
           "(b) The initial velocity of Mangalyaan must be greater than the <b>escape velocity</b> of the earth (11.2 km/s), so that it can leave the earth’s gravitational field and travel to Mars."], sym=sym)
N.h2("Q2. True or false with reasons")
N.bullets(["(a) <b>False</b> – to escape the earth’s gravity the velocity must be <b>equal to or greater than</b> the escape velocity.",
           "(b) <b>True</b> – v<sub>esc</sub> = √(2GM/R); the Moon’s M/R is much smaller, so its escape velocity (≈ 2.4 km/s) is less than the earth’s.",
           "(d) <b>True</b> – a satellite needs a specific velocity v<sub>c</sub> = √(GM/(R+h)) for a specific orbit.",
           "(e) <b>False</b> – if the height increases, the velocity <b>decreases</b>."], sym=sym)
N.h2("Q3. Answer the following")
N.bullets(["(a) Artificial satellite: man-made object revolving around the earth/planet in a fixed orbit. Classified by function: weather, communication, broadcast, navigational, military, earth-observation (table in Section 2).",
           "(b) Orbit: the fixed path along which a satellite revolves. Classified by <b>height</b> above earth’s surface: high (≥ 35,780 km), medium (2000–35,780 km), low (180–2000 km); the function decides height, shape and inclination.",
           "(c) Geostationary satellites revolve above the <b>equator</b>, so they cannot observe the polar regions; polar orbits are used instead.",
           "(d) Satellite launch vehicle: a vehicle that carries a satellite to the required height and places it in orbit with critical velocity, working on Newton’s third law. PSLV – see figure (four stages: solid–liquid–solid–liquid, strap-on boosters, satellite at top).",
           "(e) Fuel is most of the weight; in a multi-stage vehicle each empty stage is dropped, reducing weight step by step, so the vehicle reaches higher speed and height with less fuel."], sym=sym)
N.h2("Q4. Complete the table")
N.table([["Satellite series", "Function", "Launcher"], ["IRNSS", "Navigation – precise latitude and longitude", "PSLV"], ["INSAT / GSAT", "Weather study and prediction", "GSLV"],
         ["IRS", "Earth observation", "PSLV"]], widths=[4.6, 8.0, 4.2])
N.shade_header()
N.h2("Q5. Solve the following")
N.example("(a) A planet has 8 times the mass of the earth and twice its radius. Find its escape velocity.",
          ["v<sub>esc</sub> = √(2GM/R);  v<sub>p</sub>/v<sub>e</sub> = √[(M<sub>p</sub>/M<sub>e</sub>) × (R<sub>e</sub>/R<sub>p</sub>)] = √(8 × ½) = √4 = 2", "v<sub>p</sub> = 2 × 11.2 km/s"], "22.4 km/s")
N.example("(b) Time of revolution of a satellite at 35,780 km if the earth’s mass were four times its present value?",
          ["T = 2π(R+h)/v<sub>c</sub> = 2π √[(R+h)<sup>3</sup>/GM]  ⇒  T ∝ 1/√M", "T′ = T/√4 = 24 h / 2"], "≈ 12 hours")
N.example("(c) A satellite at height h<sub>1</sub> has period T. Find the height of a satellite with period 2√2 T.",
          ["T ∝ r<sup>3/2</sup>, i.e. T<sup>2</sup> ∝ r<sup>3</sup>:  (T′/T)<sup>2</sup> = (r′/r)<sup>3</sup>  ⇒  (2√2)<sup>2</sup> = 8 = (r′/r)<sup>3</sup>  ⇒  r′ = 2r",
           "R + h<sub>2</sub> = 2(R + h<sub>1</sub>)  ⇒  h<sub>2</sub> = R + 2h<sub>1</sub>"], "h<sub>2</sub> = R + 2h<sub>1</sub>")
N.h2("Project")
N.bullets(["Collect information about Sunita Williams’s missions and prepare an imaginary interview (questions and answers) – e.g. training, life on the ISS, spacewalks, record stay."], sym=sym)

# ---------------- Revision ----------------
N.h1("Formula Sheet and Quick Revision")
N.table([["Quantity", "Formula / value"], ["Critical (orbital) velocity", "v<sub>c</sub> = √(GM/(R+h))"], ["Period of revolution", "T = 2π(R+h)/v<sub>c</sub> = 2π√((R+h)<sup>3</sup>/GM)"],
         ["Escape velocity", "v<sub>esc</sub> = √(2GM/R) = 11.2 km/s (earth)"], ["Geosynchronous orbit", "h = 35,780 km, v ≈ 3.08 km/s, T ≈ 24 h"],
         ["LEO / MEO / HEO", "180–2000 km / 2000–35,780 km / ≥ 35,780 km"], ["Constants", "G = 6.67 × 10<sup>–11</sup> N m<sup>2</sup>/kg<sup>2</sup>, M = 6 × 10<sup>24</sup> kg, R = 6400 km"]], widths=[5.2, 11.6])
N.shade_header()
N.box("board", "Board exam tips", ["Derivation of v<sub>c</sub> and the two solved examples are frequently asked – write ‘Given’, formula, substitution, unit.",
      "Diagram of PSLV and the classification tables (satellites, orbits) are important.",
      "Remember: v<sub>c</sub> independent of satellite mass; v<sub>c</sub> decreases with height; geostationary satellites are above the equator."])
N.box("exam", "CET / NEET / JEE corner", ["Kepler’s third law: T<sup>2</sup> ∝ r<sup>3</sup>. Orbital speed near earth’s surface ≈ 7.9 km/s; v<sub>esc</sub> = √2 v<sub>orbital</sub>.",
      "Total energy of an orbiting satellite = –GMm/2r (negative ⇒ bound); kinetic energy = GMm/2r; binding energy = GMm/2r.",
      "Escape velocity is independent of the mass of the body and the direction of projection."])
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("The first artificial satellite was", ["Aryabhatta", "Sputnik", "Chandrayaan", "INSAT"], "b"),
        ("Critical velocity of a satellite depends on", ["mass of satellite", "height of orbit", "shape of satellite", "fuel used"], "b"),
        ("Height of a geosynchronous orbit is about", ["2000 km", "20,200 km", "35,780 km", "6400 km"], "c"),
        ("Low earth orbit satellites complete a revolution in about", ["24 h", "12 h", "90 min", "1 min"], "c"),
        ("Escape velocity of the earth is", ["7.9 km/s", "11.2 km/s", "3.08 km/s", "2.4 km/s"], "b"),
        ("A launch vehicle works on", ["Newton’s first law", "Newton’s second law", "Newton’s third law", "Kepler’s law"], "c"),
        ("IRNSS satellites are used for", ["weather", "navigation", "TV broadcast", "military"], "b"),
        ("Chandrayaan-1 discovered", ["ice on Mars", "water on the Moon", "a new planet", "Moon’s gravity"], "b"),
        ("Father of the Indian space programme is", ["Homi Bhabha", "Vikram Sarabhai", "A.P.J. Abdul Kalam", "Satish Dhawan"], "b"),
        ("If the mass of a planet is 8 times and radius 2 times that of earth, its escape velocity is", ["11.2 km/s", "22.4 km/s", "44.8 km/s", "5.6 km/s"], "b"),
        ("Geostationary satellites are not useful for polar studies because they are above the", ["poles", "equator", "tropic of cancer", "prime meridian"], "b"),
        ("GPS satellites revolve at a height of about", ["515 km", "20,200 km", "35,780 km", "180 km"], "b"),
        ("Reusable spacecraft developed by the USA is the", ["PSLV", "space shuttle", "GSLV", "Sputnik"], "b")])
N.answer_key()

N.coverage(["global village", "artificial satellite", "natural satellite", "Sputnik", "1957", "solar", "photovoltaic", "weather", "communication", "broadcast",
            "navigational", "military", "earth observation", "INSAT", "GSAT", "IRNSS", "IRS", "GSLV", "PSLV", "critical velocity", "tangential",
            "centripetal", "6.67", "6400", "High Earth Orbit", "35,780", "geosynchronous", "Medium Earth Orbit", "polar orbits", "20,200", "Global Positioning",
            "Low Earth Orbit", "90 minutes", "International Space Station", "Hubble", "Swayam", "3.08", "86003", "Newton’s third law", "thrust", "stages",
            "space shuttle", "rocket", "balloon", "escape velocity", "11.2", "Luna", "Neil Armstrong", "Chandrayaan", "water on the Moon", "Mangalyaan",
            "Rakesh Sharma", "Kalpana Chawla", "Sunita Williams", "asteroids", "2500 kg", "EDUSAT", "Thumba", "Sriharikota", "Vikram Sarabhai", "Aryabhatta",
            "space debris", "2 crore", "22.4", "12 hours", "R + 2h"])
out = os.path.join(ROOT, "NOTES", "S1_Ch10_Space_Missions", "S1_Ch10_Space_Missions_Notes.docx")
print(N.save(out, "Space Missions – Notes"))
