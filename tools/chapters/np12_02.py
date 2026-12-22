"""Gurukul NOTES – Physics XII, Ch 2 Mechanical Properties of Fluids."""
import tempfile, math
from pn import *
import np12_02_figs as F
T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- verification ----------------
near = lambda a, b, r=0.005: abs(a - b) <= r * abs(b)
pi, sq = math.pi, math.sqrt
assert near(6e3 * 9.8, 5.88e4) and near(5.88e4 / 1.013e5, .58) and near(100 * 25, 2500) and near((50 / 3.6)**2 / 5, 38.58) and near(.075 * .2, .015)
assert near(8 * pi * 1e-4 * .025, 6.283e-5) and near(4 * 7.27e-2 / 80, 3.635e-3) and near(math.degrees(math.acos(-8e-3 * 5e-4 * 13600 * 9.8 / .93)), 124.97) and near(6 * pi * .833 * 3e-4 * 2, 9.42e-3)
assert near(sq(9 * 1.8e-4 * 4 / (2 * (.9 - .00129) * 980)), 1.92e-3) and near(sq(9 * 1.8e-4 * 4 / (2 * .1 * 980)), 5.75e-3) and near(2 * .02 / .4, .1)
assert near(.5e3 * (.1**2 - .05**2), 3.75) and near(sq(392), 19.8) and near(.5e3 * 21 / (12600 * 9.8), .085) and near(21 / 19.6, 1.07)
assert near(2000 * 9.8 / 2.25e-2, .8711e6) and near(8 * pi * 9e-4 * .04, .905e-3) and near(1.013e5 + 200 * 1060 * 9.8, 21.789e5) and near(6 * pi * 1.8e-5 * 5e-4 * 2, 3.393e-7) and near(1.5e-3 / 2e-4, 7.5)
assert near(2 / 9 * 4e-8 * (1.29 - 900) * 98, -.783e-3) and near(10 / sq(2), 7.07) and near(sq(800), 28.28) and near(sq(200), 14.14) and near(.14 / (1e-4 * 9800), .1429) and near(2 * .072 / 2e-4, 720)
assert near(4 * pi * (27 * 1e-8 - 9e-8) * .072, 1.629e-7) and near(4 * pi * (8e-6 - 4e-6) * .4355, 2.189e-5) and near(8 * pi * 4e-4 * .07, 7.04e-4) and near(2 * 5e-4 * .03, 3e-5)

N = PNotes("PHYSICS – XII", "Ch2", class_label="12")
N.title("Chapter 2 : Mechanical Properties of Fluids", "Complete notes for HSC Board (Std XII)  •  with CET / NEET / JEE points")
N.box("key", "Chapter at a glance", ["<b>Fluids at rest:</b> pressure p = hρg, Pascal’s law, hydraulic lift and brakes, barometer, manometer.", "<b>Surface tension:</b> molecular theory, surface energy, angle of contact, excess pressure in drops and bubbles, capillarity.", "<b>Fluids in motion:</b> streamline and turbulent flow, viscosity, Stokes’ law, terminal velocity.", "<b>Two laws of flow:</b> equation of continuity (conservation of mass) and Bernoulli’s equation (conservation of energy), with their applications."])

N.h1("1. Fluids")
N.box("def", "Fluid", "Any substance that can <b>flow</b>. It deforms continually under the action of an external force. Liquids, gases and plasmas are fluids.")
N.para("A fluid has no shape of its own, because it has almost no rigidity: its <b>shear modulus is zero</b>. Air, water, flour dough, toothpaste and molten lava are examples. <b>Plasma</b> is the fourth state of matter: a gas of ions, free electrons and neutral atoms.")
N.figure(fig["stress"], 14.0, "Shear stress and normal stress")
N.bullets(["A <b>solid</b> can bear shear stress as well as normal stress (compressive and tensile). It develops a restoring force.", "An <b>ideal fluid</b> at rest can bear only a normal, compressive stress, which is called <b>pressure</b>. Real fluids have viscosity, so they offer a weak resistance to shear while flowing."])
N.box("def", "Ideal fluid – four properties", ["<b>Incompressible:</b> its density is constant.", "<b>Irrotational:</b> the flow is smooth, without turbulence.", "<b>Non-viscous:</b> there is no internal friction.", "<b>Steady flow:</b> the velocity at each point does not change with time."])
N.box("key", "Properties of fluids", ["They do not oppose deformation; they get permanently deformed.", "They have the ability to flow.", "They take the shape of the container.", "All this is because a fluid in equilibrium cannot oppose a shear stress."])
N.para("<b>Remember this:</b> “fluid” means both liquid and gas. In daily talk it is used only for liquids. ‘Brake fluid’ is hydraulic oil and does not work if there is gas in it.")

N.h1("2. Pressure of a Fluid at Rest")
N.para("<b>Hydrostatics</b> is the study of fluids at rest. A fluid at rest pushes every surface in contact with it at right angles, in whatever direction the surface is placed.")
N.figure(fig["pforce"], 13.4, "A fluid at rest exerts a normal force on any surface")
N.box("def", "Pressure", "The normal force exerted by a fluid at rest per unit surface area of contact.")
N.eqs(r"p=\frac{F}{A}")
N.bullets(["SI unit: N/m^2 = <b>pascal (Pa)</b>. Dimensions: [L^–1M^1T^–2]. Pressure is a <b>scalar</b>.", "Other units: 1 bar = 10^5 Pa; 1 hectapascal (hPa) = 100 Pa; 1 torr = 1 mm of Hg.", "The same 10 N gives 10^5 Pa on 1 cm^2 but only 10 Pa on 1 m^2. Smaller area, greater pressure."])
N.box("act", "Can you tell? and brain power", ["<b>Why does a knife have a sharp edge and a needle a sharp tip?</b> The area is very small, so a small force gives a very large pressure and it cuts or pierces easily.", "<b>Pressure of a 50 kg student on the ground:</b> weight = 500 N. Take the area of two feet as 2 × 150 cm^2 = 0.03 m^2. p = 500/0.03 ≈ 1.7 × 10^4 Pa. When lying on the back the area is about 0.5 m^2, so the pressure falls about 15 times, to about 10^3 Pa."])
N.h2("Pressure due to a liquid column")
N.figure(fig["column"], 14.8, "Pressure inside a liquid and above it")
N.derivation("p = hρg", ["Take an imaginary cylinder of liquid of height h and base area A. Its weight F = mg acts on the base. Mass = volume × density = Ahρ.", r"p=\frac{F}{A}=\frac{mg}{A}=\frac{(Ah\rho)g}{A}=h\rho g"])
N.box("remember", "Remember this", ["p = hρg does not depend on A. So it does not depend on the shape or size of the container.", "It is true for liquids and gases.", "In a liquid it is easier to use pressure and density than force and mass, because a fluid has no fixed shape or volume."])
N.example("Two liquids of densities ρ_1 and ρ_2 exert the same pressure at a point. Find the ratio of the heights of their columns.", ["h_1ρ_1g = h_2ρ_2g. So h_1/h_2 = ρ_2/ρ_1. For the same pressure, height is inversely proportional to density."], "h_1 : h_2 = ρ_2 : ρ_1")
N.example("Find the pressure on a swimmer due to water, 6 m below the surface (ρ = 1000 kg/m^3, g = 9.8 m/s^2).", ["p = hρg = 6 × 1000 × 9.8 = 5.88 × 10^4 N/m^2.", "<b>Correction:</b> the book prints 5.88 × 10^5 and calls it 6 times the atmospheric pressure. Actually it is about <b>0.6 times</b>. Remember: every 10 m of water adds about 1 atmosphere."], "5.88 × 10^4 Pa")
N.h2("Atmospheric pressure")
N.para("At any point it is the weight of a column of air of unit cross-section, from that point up to the top of the atmosphere. It is greatest at sea level (<b>normal atmospheric pressure</b>) and decreases as we go up. The density of air also decreases with height. If the density stayed the same as at sea level, a column of about 8 km would give the normal pressure.")
N.bullets(["<b>Vacuum:</b> a region where the gas pressure is less than the atmospheric pressure.", "<b>Perfect (absolute) vacuum:</b> a region with no matter at all."])
N.h2("Absolute pressure and gauge pressure")
N.derivation("Pressure difference between two levels", ["For the cylinder in the figure (part b), the forces balance: F_2 = F_1 + mg. Here F_1 = p_1A, F_2 = p_2A and m = ρA(x_1 – x_2).", r"p_2A=p_1A+\rho A(x_1-x_2)g\;\;\Rightarrow\;\;p_2=p_1+\rho g(x_1-x_2)", "<b>At a depth h</b> below the surface: x_1 = 0, p_1 = p_0 and x_2 = – h:", r"p=p_0+h\rho g", "<b>At a height d</b> above the surface: x_1 = d, x_2 = 0, p_2 = p_0 and the fluid is air:", r"p=p_0-d\,\rho_{air}\,g"])
N.box("def", "Two pressures", ["<b>Absolute pressure</b> (total pressure): p = p_0 + hρg.", "<b>Gauge pressure:</b> the difference between the absolute pressure and the atmospheric pressure, p – p_0 = hρg."])
N.para("A tyre gauge reads the gauge pressure. A flat tyre reads zero, although the pressure inside it is 1 atmosphere.")
N.figure(fig["shapes"], 8.4, "Three containers with the same oil up to the same height")
N.para("<b>Can you tell?</b> The pressures at the reference line are <b>equal</b>, because the height of oil above the line is the same in all three.")
N.h2("Hydrostatic paradox")
N.figure(fig["paradox"], 13.2, "Hydrostatic paradox")
N.para("Vessels of different shapes are joined at the bottom. A liquid poured in one of them stands at the <b>same level in all</b>. This looks strange, because vessel C holds much more liquid than B. We may expect C to push its liquid into B. But the pressure at the bottom depends only on the height, so it is the same in all and there is no flow.")
N.para("<b>Where does the extra weight in C go?</b> The slanting walls push the liquid at right angles to themselves. The vertical parts of these forces support the liquid in the side portions A and C of figure (b). Only the liquid straight above the base (portion B) presses on the base. So there is no paradox.")

N.h1("3. Pascal’s Law and its Applications")
N.box("def", "Pascal’s law", "The pressure applied at any point of an enclosed fluid at rest is transmitted <b>equally and undiminished</b> to every point of the fluid and to the walls of the container, provided the effect of gravity is neglected.")
N.h2("Experimental proof")
N.figure(fig["pascal"], 6.8, "Vessel with four pistons")
N.para("Pistons A, B, C and D have areas a, 2a, 3a and a/2. A force F is applied on A, so p = F/a. The other pistons move out. To hold them in place, forces 2F, 3F and F/2 are needed.")
N.eqs(r"p_B=\frac{2F}{2a}=\frac{F}{a},\qquad p_C=\frac{3F}{3a}=\frac{F}{a},\qquad p_D=\frac{F/2}{a/2}=\frac{F}{a}")
N.para("So the pressure is the same everywhere. <b>Observe and discuss:</b> when a balloon is filled with a pump, the pressure of the air goes equally in all directions, so the balloon swells on all sides.")
N.h2("Hydraulic lift")
N.figure(fig["lift"], 9.0, "Hydraulic lift")
N.para("A small force F_1 on the small piston S_1 makes a pressure p = F_1/A_1. The same pressure acts on the large piston S_2:")
N.eqs(r"F_2=p\,A_2=F_1\left(\frac{A_2}{A_1}\right)")
N.para("As A_2 is much greater than A_1, a small force lifts a heavy load. <b>Energy is not gained:</b> the volume of liquid moved is the same (A_1d_1 = A_2d_2), so the load rises through a much smaller distance and F_1d_1 = F_2d_2.")
N.h2("Hydraulic brakes")
N.figure(fig["brake"], 13.4, "Hydraulic brake system (schematic)")
N.numbered(["The brake pedal pushes the piston of the <b>master cylinder</b> (small area A_1).", "The pressure p = F_1/A_1 goes through the brake fluid to the <b>slave cylinders</b> (large area A_2) at the wheels.", "Each slave piston gets a large force F_2 = F_1(A_2/A_1). It pushes the friction pads against the rotating disc and the wheel slows down.", "The pressure is the same at all wheels, so the braking is even."])
N.example("A 1000 kg car moving at 50 km/h has a master piston of radius 0.5 cm and a slave cylinder of radius 2.5 cm. A force of 100 N is applied on the brake. How far will the car go before it stops?", [r"F_2=F_1\frac{A_2}{A_1}=100\times\left(\frac{2.5}{0.5}\right)^2=2500\;\mathrm{N}", "Taking F_2 as the retarding force, a = 2500/1000 = 2.5 m/s^2. u = 50 × 1000/3600 = 13.89 m/s.", r"s=\frac{u^2}{2a}=\frac{(13.89)^2}{2\times 2.5}=38.58\;\mathrm{m}"], "38.58 m")
N.h2("Measurement of pressure")
N.figure(fig["meters"], 14.2, "Mercury barometer and open tube manometer")
N.para("<b>(a) Mercury barometer</b> (Torricelli) measures atmospheric pressure.")
N.numbered(["A glass tube about 1 m long is filled with mercury and inverted in a dish of mercury.", "The mercury falls a little and leaves a gap at the top. This gap has no air (only a little mercury vapour). It is called <b>Torricelli’s vacuum</b>. So p_A = 0.", "Points B (inside the tube) and C (on the open surface) are at the same level. So p_B = p_C = p_0."])
N.eqs(r"p_B=p_A+h\rho g\;\;\Rightarrow\;\;p_0=h\rho g")
N.para("At sea level h = 76 cm. So 1 atm = 76 cm of Hg = 760 mm of Hg = 760 torr = 1.013 × 10^5 Pa = <b>1.013 bar</b>. <b>Caution:</b> mercury vapour is harmful to health and the environment, so mercury is avoided in laboratories.")
N.para("<b>(b) Open tube manometer</b> measures the gauge pressure of a gas. One arm of a U-tube is open to air and the other is joined to the container D. B and C are at the same level, so")
N.eqs(r"p=p_C=p_B=p_0+h\rho g\;\;\Rightarrow\;\;p-p_0=h\rho g")
N.para("A liquid of <b>low density</b> (water or kerosene) is used, so that even a small pressure difference gives a large, easily read h.")

N.h1("4. Surface Tension – Molecular Theory")
N.para("A water spider walks on water, a greased needle or blade floats, and raindrops and soap bubbles are round. In all these the surface of the liquid behaves like a <b>stretched elastic membrane</b>.")
N.box("def", "Terms used in molecular theory", ["<b>Intermolecular force:</b> the force of attraction between any two molecules.", "<b>Cohesive force:</b> attraction between molecules of the <b>same</b> substance (water–water). Strongest in solids and weakest in gases.", "<b>Adhesive force:</b> attraction between molecules of <b>different</b> substances (water–glass). Ink sticks to paper and chalk to the board by adhesion.", "<b>Range of molecular force:</b> the maximum distance up to which this force is effective, a few nanometres (10^–9 m). So it is a short range force.", "<b>Sphere of influence:</b> an imaginary sphere with the molecule at its centre and radius equal to the molecular range.", "<b>Surface film:</b> the surface layer of a liquid whose thickness is equal to the molecular range.", "<b>Free surface:</b> the surface of a fluid that does not experience any shear stress, such as water in contact with air."])
N.figure(fig["influence"], 14.4, "Sphere of influence and surface film")
N.h2("Explanation of surface tension")
N.bullets(["<b>Molecule A</b> is deep inside. Its whole sphere of influence is in the liquid, so it is pulled equally in all directions. The net force is <b>zero</b>.", "<b>Molecule B</b> is in the surface film. A part of its sphere is in air, where molecules are few. The downward cohesive pull is greater than the weak upward adhesive pull of air. So it is pulled <b>into</b> the liquid.", "<b>Molecule C</b> is on the surface. Half of its sphere is in air, so the net inward pull is the <b>greatest</b>.", "Thus all molecules in the surface film are pulled inwards. The film tries to have the least number of molecules, that is, the <b>least area</b>. So it stays under tension like a stretched membrane."])
N.para("Gases have no free surface, so they do not show surface tension.")
N.h2("Surface tension and surface energy")
N.figure(fig["tension"], 14.2, "Force of surface tension, and work done on a soap film")
N.box("def", "Surface tension (T)", "The tangential force acting per unit length on both sides of an imaginary line drawn on the free surface of a liquid.")
N.eqs(r"T=\frac{F}{L}")
N.para("SI unit: <b>N/m</b> (CGS: dyne/cm; 1 dyne/cm = 10^–3 N/m). Dimensions: [L^0M^1T^–2].")
N.tbl([["Liquid at 20 °C", "T (N/m)", "T (dyne/cm)"], ["Mercury", "0.4355", "435.5"], ["Water", "0.0727", "72.7"], ["Glycerin", "0.0632", "63.2"], ["Soap solution", "0.025", "25"]], [7, 5, 5])
N.box("def", "Surface energy", "The <b>extra potential energy</b> of the molecules in the surface layer, compared with the molecules inside the liquid.")
N.para("To bring a molecule from inside to the surface, work must be done against the inward pull. This work is stored as surface energy. Every system tries to have the least potential energy, so a liquid surface tries to shrink.")
N.derivation("Relation between surface energy and surface tension", ["A frame has a movable arm QR of length L. A soap film is formed on it. The film has <b>two surfaces</b>, so the inward force on QR is", r"F=T\times 2L", "Pull the arm slowly (at constant temperature) through dx with an equal and opposite force F′. Work done:", r"dW=F^{\prime}dx=T(2L\,dx)=T\,dA", "Here dA = 2L dx is the increase in the area of the two surfaces. This work is stored as surface energy. So", r"\mathrm{Surface\;energy}=T\,dA\;\;\Rightarrow\;\;T=\frac{dW}{dA}", "<b>Surface tension is equal to the surface energy per unit area.</b> So its unit can also be J/m^2: 1 J/m^2 = 1 N m/m^2 = 1 N/m."])
N.box("remember", "Drops joining and breaking", ["When small droplets join to form a big drop, the total surface area decreases. Energy is <b>released</b> and the drop becomes a little warm.", "When a big drop is broken (sprayed), area increases. Energy is <b>absorbed</b>."])
N.example("Find the force of surface tension on any diametrical line on water in a beaker of radius 10 cm (T = 0.075 N/m).", ["L = 2 × 10 cm = 0.2 m. F = TL = 0.075 × 0.2."], "1.5 × 10^-2 N")
N.example("Find the work done in blowing a soap bubble of radius 1 cm (T = 2.5 × 10^-2 N/m).", ["A bubble has two surfaces: dA = 2 × 4πr^2 = 8π(0.01)^2 = 2.51 × 10^-3 m^2.", "W = T dA = 2.5 × 10^-2 × 2.51 × 10^-3."], "6.28 × 10^-5 J")
N.activity("Thread in a soap film", ["Tie a loose thread across a wire ring of diameter 5 cm. Dip the ring in soap solution and take it out. The thread lies loosely in the film, as it is pulled equally from both sides.", "Break the film on one side. The thread is at once pulled into a smooth <b>arc</b>. This shows that the film pulls and that it takes the <b>least area</b>."])
N.figure(fig["ring"], 11.6, "Try this: thread in a soap film")

N.h1("5. Angle of Contact")
N.box("def", "Angle of contact (θ)", "The angle between the tangents drawn to the free surface of the liquid and to the surface of the solid at the point of contact, <b>measured within the liquid</b>.")
N.figure(fig["meniscus"], 12.6, "Meniscus of water and of mercury in glass")
N.tbl([["", "Acute angle", "Obtuse angle"], ["Meniscus", "concave", "convex"], ["Example", "water or kerosene in glass", "mercury in glass"], ["Forces", "adhesion is strong", "cohesion is strong"], ["Wetting", "wets the solid (partially)", "does not wet the solid"], ["In a capillary", "rises", "falls"], ["Reading of level", "tangent at the bottom of the meniscus", "tangent at the top of the meniscus"]], [3.6, 6.7, 6.7])
N.h2("Why the meniscus is curved")
N.para("Take a molecule A of the liquid close to a vertical wall. Two forces act on it: <b>AP</b>, the net adhesive force, horizontal and into the solid; and <b>AC</b>, the net cohesive force, at nearly 45° into the liquid. Their resultant is <b>AR</b>. In equilibrium the liquid surface must be <b>perpendicular to AR</b>, because a liquid at rest cannot bear a tangential force. The tangent AT is therefore perpendicular to AR. (Gravity on the molecule is negligible compared with these forces.)")
N.figure(fig["contact"], 14.8, "Forces on a molecule A near the wall and the angle of contact θ")
N.tbl([["Case", "Condition", "Direction of AR", "Meniscus"], ["Acute θ", "AP > AC/√2", "inside the solid", "liquid piles up at the wall: concave"], ["Obtuse θ", "AP < AC/√2", "inside the liquid", "liquid creeps down at the wall: convex"], ["θ = 0°", "AC negligible, AR = AP", "horizontal, into the solid", "tangent along the wall; liquid wets completely (very pure water, clean glass)"], ["θ = 90°", "AP = AC/√2", "along the wall", "plane surface"]], [2.4, 3.8, 4.2, 6.6])
N.h2("Shape of a drop on a solid surface")
N.figure(fig["drops"], 13.2, "Surface tensions at the edge of a drop")
N.para("T_1 = force at the liquid–solid interface, T_2 = force at the air–solid interface, T_3 = force at the air–liquid interface (all per unit length). For equilibrium along the surface:")
N.eqs(r"T_2=T_1+T_3\cos\theta\;\;\Rightarrow\;\;\cos\theta=\frac{T_2-T_1}{T_3}")
N.tbl([["Condition", "cos θ", "Result"], ["T_2 > T_1 and T_2 – T_1 < T_3", "positive", "θ is acute"], ["T_2 < T_1 and T_1 – T_2 < T_3", "negative", "θ is obtuse"], ["T_2 – T_1 = T_3", "1", "θ is nearly 0°"], ["T_2 – T_1 > T_3, that is T_2 > T_1 + T_3", "more than 1: impossible", "the liquid spreads; no drop is formed"]], [6.8, 4.4, 5.8])
N.tbl([["Pair", "θ", "Pair", "θ"], ["Pure water – clean glass", "0°", "Kerosene – clean glass", "26°"], ["Chloroform, organic liquids – clean glass", "0°", "Water – paraffin", "107°"], ["Ether – clean glass", "16°", "Mercury – clean glass", "140°"]], [6.4, 2.1, 6.4, 2.1])
N.bullets(["<b>The angle of contact depends on</b> the nature of the liquid and the solid, the impurities in the liquid, and the temperature (it decreases when temperature increases). For a given pair at a given temperature it is constant.", "<b>Can you tell? Waterproofing agent:</b> it coats the fabric so that the angle of contact with water becomes obtuse. Water forms drops and rolls off instead of wetting the cloth."])
N.h2("Effect of impurity and temperature on surface tension")
N.tbl([["Change", "Surface tension of water", "Example"], ["Highly soluble substance", "increases", "common salt"], ["Sparingly soluble substance", "decreases", "detergent, phenol. Water then enters the fabric and removes stains"], ["Insoluble impurity", "decreases", "dust on mercury: it no longer forms round droplets"], ["Rise in temperature", "decreases (most liquids)", "hot water removes tough stains; new cotton is washed in cold water to save its colour"]], [4.6, 4.6, 7.8])
N.para("For molten copper and cadmium, surface tension <b>increases</b> with temperature. At the <b>critical temperature</b> the surface tension of a liquid becomes <b>zero</b>.")

N.h1("6. Excess Pressure in Drops and Bubbles")
N.figure(fig["surfaces"], 13.6, "Pressure just below a plane, a convex and a concave surface")
N.para("A is just above the surface and B is just below it. At A the pressure is atmospheric. Let f_A be the downward force due to the atmosphere and f_T the resultant of surface tension on B.")
N.bullets(["<b>Plane surface:</b> the pulls of surface tension balance each other, f_T = 0. So p_B = p_A.", "<b>Convex surface:</b> f_T is downwards and adds to f_A. So p_B is <b>more</b> than p_A.", "<b>Concave surface:</b> f_T is upwards and opposes f_A. So p_B is <b>less</b> than p_A."])
N.box("key", "One rule for all", "The pressure on the <b>concave side</b> of a curved liquid surface is always <b>greater</b> than the pressure on the convex side.")
N.para("<b>Why are drops and small bubbles spherical?</b> For a small quantity of liquid, surface tension dominates gravity. It makes the surface area least, and for a given volume a <b>sphere</b> has the least area. A drop does not collapse, because the pressure inside is greater than outside and balances the inward pull.")
N.figure(fig["drop"], 13.0, "Excess pressure inside a drop and a soap bubble")
N.derivation("Excess pressure inside a liquid drop (Laplace’s law)", ["Let p_i and p_0 be the pressures inside and outside a drop of radius r. Let the radius increase by a very small Δr, so that the pressure stays almost the same.", r"A_1=4\pi r^2,\qquad A_2=4\pi(r+\Delta r)^2=4\pi r^2+8\pi r\,\Delta r+4\pi\,\Delta r^2", "Δr^2 is very small and is neglected. Increase in area: dA = 8πr Δr. So the increase in surface energy is", r"dW=T\,dA=T(8\pi r\,\Delta r)", "The same work is done by the excess pressure. Force = excess pressure × area:", r"dW=F\,\Delta r=(p_i-p_0)\,4\pi r^2\,\Delta r", "Equate the two:", r"(p_i-p_0)\,4\pi r^2\,\Delta r=T(8\pi r\,\Delta r)\;\;\Rightarrow\;\;p_i-p_0=\frac{2T}{r}"])
N.para("<b>Soap bubble:</b> it has two free surfaces, inner and outer. So dA = 2(8πr Δr) and")
N.eqs(r"p_i-p_0=\frac{4T}{r}")
N.tbl([["", "Free surfaces", "Excess pressure", "Energy to form it"], ["Liquid drop", "1", "2T/r", "4πr^2T"], ["Air bubble inside a liquid", "1", "2T/r", "4πr^2T"], ["Soap bubble in air", "2", "4T/r", "8πr^2T"]], [5.6, 3.4, 4, 4])
N.para("<b>Smaller drop, greater excess pressure.</b> If a small and a big soap bubble are joined by a tube, air flows from the small one to the big one.")
N.example("What should be the diameter of a water drop for an excess pressure of 80 N/m^2? (T = 7.27 × 10^-2 N/m)", [r"r=\frac{2T}{p_i-p_0}=\frac{2\times 7.27\times 10^{-2}}{80}=1.8\times 10^{-3}\;\mathrm{m}"], "d = 2r = 3.6 mm")
N.box("act", "Brain teasers", ["<b>Measuring T of a soap solution:</b> measure the excess pressure of a bubble with a manometer and use T = r(p_i – p_0)/4, or measure the rise in a capillary. It is useful for makers of detergents, inks and paints.", "<b>Different gravity:</b> surface tension comes from molecular forces, so it does <b>not</b> change. But in a space station even large drops are perfectly round, and on the Moon water rises about 6 times higher in a capillary."])

N.h1("7. Capillary Action")
N.box("def", "Capillarity", "The rise or fall of a liquid inside a capillary tube (a tube of very fine bore, about 1 mm, open at both ends) when it is dipped in the liquid.")
N.bullets(["Oil rises in the wick of a lamp.", "A cloth rag sucks water; blotting paper absorbs ink.", "Water rises in the crevices of rocks.", "Sap and water rise to the topmost leaves of a tree."])
N.figure(fig["capil"], 15.0, "Capillary fall of mercury and capillary rise of water")
N.para("A and B are just above and below the meniscus in the tube. C and D are just above and below the plane surface outside. p_A = p_C = p_D = atmospheric pressure.")
N.bullets(["<b>Capillary fall (mercury):</b> the meniscus is convex, so p_B is more than p_A. Hence p_B > p_D, although B and D are at the same level. Mercury flows out of the tube and the level falls until p_B = p_D.", "<b>Capillary rise (water):</b> the meniscus is concave, so p_B is less than p_A. Hence p_B < p_D. Water is pushed from outside into the tube and rises until the pressure of the column hρg makes up the difference."])
N.figure(fig["capforce"], 12.0, "Two ways to find the capillary rise")
N.derivation("Method I: using pressure difference", ["The pressure of the column balances the pressure difference at the meniscus of radius R:", r"h\rho g=\frac{2T}{R}", "From the figure (part a), r = R cos θ, so R = r/cos θ, where r is the radius of the tube:", r"h=\frac{2T\cos\theta}{r\rho g}"])
N.derivation("Method II: using forces", ["The liquid touches the tube along a circle of length 2πr. The force of surface tension on it is f_T = T × 2πr, along the tangent. Its vertical component is", r"(f_T)_v=T\times 2\pi r\times\cos\theta", "Neglect the small liquid in the meniscus. The volume of the column is πr^2h and its weight is πr^2hρg. In equilibrium", r"\pi r^2h\rho g=2\pi rT\cos\theta\;\;\Rightarrow\;\;h=\frac{2T\cos\theta}{r\rho g},\qquad T=\frac{rh\rho g}{2\cos\theta}"])
N.bullets(["h is inversely proportional to r: <b>the narrower the tube, the greater the rise</b> (rh = constant, Jurin’s law).", "If θ is obtuse, cos θ is negative and h is negative: the liquid <b>falls</b>.", "If the tube is shorter than h, the liquid does not overflow. It reaches the top and the meniscus becomes flatter, so that hR stays constant.", "If the tube is tilted, the <b>vertical</b> height stays the same and the length of liquid increases."])
N.example("In a tube of radius 5 × 10^-4 m, mercury stands 8 × 10^-3 m below the outside level. Find the angle of contact (T = 0.465 N/m, ρ = 13.6 × 10^3 kg/m^3).", ["The level falls, so h = – 8 × 10^-3 m.", r"\cos\theta=\frac{rh\rho g}{2T}=\frac{-8\times 10^{-3}\times 5\times 10^{-4}\times 13.6\times 10^3\times 9.8}{2\times 0.465}=-0.5732", "cos (180° – θ) = 0.5732, so 180° – θ = 55°2′."], "θ = 124°58′")
N.para("<b>Do you know?</b> Einstein’s first published scientific article (1901) was about capillarity.")

N.h1("8. Fluids in Motion")
N.para("<b>Hydrodynamics</b> is the study of fluids in motion. The motion of a real fluid is complicated, so we first study an ideal fluid.")
N.figure(fig["flows"], 14.6, "Flow tube, streamline flow and turbulent flow")
N.box("def", "Terms used for flow", ["<b>Steady flow:</b> pressure, velocity etc. at a given point do not change with time.", "<b>Flow line:</b> the path of an individual particle in a moving fluid.", "<b>Streamline:</b> a curve whose tangent at any point gives the direction of the velocity at that point. In a steady flow, streamlines and flow lines are the same.", "<b>Flow tube:</b> an imaginary bundle of flow lines bounded by an imaginary wall. In steady flow the fluid cannot cross this wall, so fluids of adjacent flow tubes do not mix.", "<b>Laminar (streamline) flow:</b> steady flow in which adjacent layers move smoothly over each other.", "<b>Turbulent flow:</b> irregular flow at a high rate, in which the flow pattern changes continuously."])
N.tbl([["Streamline flow", "Turbulent flow"], ["smooth flow, with velocity less than the critical velocity", "irregular and unsteady flow, with velocity more than the critical velocity"], ["velocity at a given point is constant", "velocity at a point keeps changing"], ["streamlines never intersect", "rotational motion at some points gives rise to eddies"], ["can be divided into layers; in a uniform pipe the streamlines are parallel to the axis", "flow tubes lose their order; particles move in random directions"], ["Example: slow, steady river; honey", "Example: flooded river, tap running fast, smoke high above a chimney"]], [8.5, 8.5])
N.para("<b>Can you tell? What if two streamlines intersect?</b> At that point there would be two tangents, that is, two directions of velocity at the same time. This is impossible. So they never intersect. Streamline flow is preferred in pipelines, blood vessels and around vehicles, because less energy is wasted.")
N.h2("Critical velocity and Reynolds number")
N.box("def", "Critical velocity", "The velocity beyond which a streamline flow becomes turbulent.")
N.eqs(r"v_c=\frac{R_n\,\eta}{\rho d}\;\;\Rightarrow\;\;R_n=\frac{v_c\,\rho d}{\eta}")
N.para("Here R_n = Reynolds number (Osborne Reynolds), η = coefficient of viscosity, ρ = density and d = diameter of the tube. R_n is a pure number: no unit, no dimensions.")
N.tbl([["Reynolds number", "Flow"], ["less than 1000", "streamline"], ["1000 to 2000", "unsteady; changes from streamline to turbulent"], ["more than 2000", "turbulent"]], [6, 11])
N.para("So the flow stays streamline more easily if the liquid is viscous, light, slow and in a narrow tube.")

N.h1("9. Viscosity")
N.para("Water pours quickly but honey flows slowly and sticks to the vessel. The difference is due to <b>fluid friction</b>. In a river the water is fastest at the centre and slowest near the banks. So neighbouring layers must be pulling each other back.")
N.box("def", "Viscosity", "The property of a fluid by virtue of which the relative motion between its different layers experiences a dragging force. This force is called the <b>viscous drag</b>.")
N.figure(fig["visc"], 14.6, "Viscous flow, non-viscous flow and velocity gradient")
N.bullets(["In <b>liquids</b> viscous drag is due to short range cohesive forces. In <b>gases</b> it is due to collisions between fast-moving molecules.", "For small relative velocity the drag is proportional to the relative velocity. In turbulent flow it increases much faster.", "Only liquid helium at about 2 K is almost non-viscous."])
N.h2("Coefficient of viscosity")
N.box("def", "Velocity gradient", "The rate of change of velocity (dv) with distance (dx) measured from a stationary layer: dv/dx. Unit: s^–1.")
N.para("<b>Newton’s law of viscosity:</b> for a streamline flow, the viscous force f on a layer is directly proportional to the area A of the layer and to the velocity gradient.")
N.eqs(r"f=\eta A\frac{dv}{dx}\;\;\Rightarrow\;\;\eta=\frac{f}{A(dv/dx)}")
N.box("def", "Coefficient of viscosity (η)", "The viscous force per unit area per unit velocity gradient.")
N.bullets(["SI unit: <b>N s/m^2</b> (Pa s). CGS unit: <b>poise</b>. Dimensions: [L^–1M^1T^–1].", "1 poise = 1 dyne s/cm^2 = 10^–5 N s/10^–4 m^2 = 0.1 N s/m^2. So <b>1 N s/m^2 = 10 poise</b>.", "A is the area of the <b>layer</b>, parallel to the flow. It is not the cross-section of the pipe."])
N.h2("A microscopic view of viscosity")
N.figure(fig["plates"], 7.6, "Layers of fluid between a fixed plate X and a moving plate Y")
N.para("Molecules also have large random velocities, so they keep crossing from one layer to another. A molecule going from the fast layer c to the slow layer b carries extra momentum and shares it by collisions. In this way momentum passes from plate Y, layer by layer, to plate X. If Y is not pulled, it slows down and stops. The ordered motion changes into random (thermal) motion, so the fluid gets slightly heated. Viscosity is thus a <b>dissipative</b> (frictional) process. In liquids the attraction between neighbouring layers adds a stronger drag.")
N.h2("Effect of temperature on viscosity")
N.tbl([["", "Liquids", "Gases"], ["On heating, η", "<b>decreases</b>", "<b>increases</b>"], ["Reason", "molecules are farther apart, so cohesive forces are weaker", "molecules move faster and collide more often"], ["Example", "water: 1 × 10^-3 at 20 °C; 0.3 × 10^-3 at 100 °C", "air: 0.017 × 10^-3 at 0 °C; 0.019 × 10^-3 at 40 °C"]], [3.4, 6.8, 6.8])
N.para("<i>(Values are in N s/m^2. For machine oil the book prints 0.113 × 10^-3 at 16 °C and 0.034 × 10^-3 at 38 °C. Oil is far thicker than water, so these must be 0.113 and 0.034 N s/m^2, without the 10^-3.)</i>")

N.h1("10. Stokes’ Law and Terminal Velocity")
N.box("def", "Stokes’ law (1845)", "The viscous force F_v acting on a small sphere falling through a viscous medium is directly proportional to the radius r of the sphere, its velocity v through the fluid, and the coefficient of viscosity η of the fluid.")
N.eqs(r"F_v=6\pi\eta rv")
N.para("The constant 6π is found by experiment. The form ηrv follows from dimensional analysis: [ηrv] = [L^–1M^1T^–1][L][LT^–1] = [L^1M^1T^–2], which is a force.")
N.figure(fig["stokes"], 14.6, "A sphere falling through a viscous liquid")
N.example("A steel ball of radius 0.3 mm falls at 2 m/s through glycerin (η = 0.833 N s/m^2). Find the viscous force.", ["F = 6πηrv = 6 × 3.142 × 0.833 × 0.3 × 10^-3 × 2"], "9.42 × 10^-3 N")
N.h2("Terminal velocity")
N.para("Three forces act on the falling sphere: weight F_g (down), upthrust or buoyant force F_u (up) and viscous force F_v (up). F_g and F_u are constant. As the speed increases, F_v increases. At a certain speed the net force becomes zero. After that the sphere falls with a constant velocity.")
N.box("def", "Terminal velocity", "The constant maximum downward velocity of a body falling through a viscous fluid, when the weight is balanced by the viscous force and the upthrust.")
N.derivation("Expression for terminal velocity", ["Let ρ = density of the sphere and σ = density of the medium. At terminal velocity, weight = viscous force + upthrust:", r"\frac{4}{3}\pi r^3\rho g=6\pi\eta rv+\frac{4}{3}\pi r^3\sigma g", r"6\pi\eta rv=\frac{4}{3}\pi r^3(\rho-\sigma)g", r"v=\frac{2}{9}\,\frac{r^2(\rho-\sigma)g}{\eta}\qquad\mathrm{or}\qquad\eta=\frac{2}{9}\,\frac{r^2(\rho-\sigma)g}{v}"])
N.bullets(["v is proportional to <b>r^2</b>. So big raindrops fall faster than fine drizzle. Fine dust and cloud droplets hardly fall at all.", "If σ is more than ρ, v is negative: the body rises. An <b>air bubble in water</b> goes up.", "The speed of a freely falling body in a fluid can never be more than the terminal velocity (if it starts from rest).", "Everything here is for streamline flow only."])
N.example("A drop of oil falls at a constant speed of 4 cm/s in air. Find its radius. Density of oil 0.9 g/cm^3, density of air 1.29 × 10^-3 g/cm^3, η of air = 1.8 × 10^-4 poise, g = 980 cm/s^2.", [r"r=\sqrt{\frac{9\eta v}{2(\rho-\sigma)g}}=\sqrt{\frac{9\times 1.8\times 10^{-4}\times 4}{2\times(0.9-0.00129)\times 980}}=1.92\times 10^{-3}\;\mathrm{cm}", "<b>Correction:</b> the book takes the density of air as 1.0 g/cm^3 (that is water) and gets 0.574 cm. In a medium denser than oil the drop would rise. Also, with the book’s numbers √(3.31 × 10^-5) is 0.00575 cm, not 0.574 cm."], "1.92 × 10^-3 cm")

N.h1("11. Equation of Continuity")
N.figure(fig["contin"], 14.0, "Flow through a tube of changing cross-section")
N.derivation("A_1v_1 = A_2v_2", ["An incompressible fluid flows steadily through a tube. It cannot leave through the wall. In time Δt, the fluid entering at A_1 has length v_1Δt, so its mass is ρA_1v_1Δt. The mass leaving at A_2 is ρA_2v_2Δt.", "Mass is neither created nor destroyed inside the tube, so", r"\rho A_1v_1\Delta t=\rho A_2v_2\Delta t\;\;\Rightarrow\;\;A_1v_1=A_2v_2\qquad\mathrm{or}\qquad Av=\mathrm{constant}"])
N.box("def", "Equation of continuity", "For the steady flow of an incompressible fluid, the volume rate of flow is the same throughout the flow. It expresses the <b>conservation of mass</b>.")
N.bullets(["<b>Volume flux</b> (rate of flow) = dV/dt = Av, in m^3/s. <b>Mass flux</b> = dm/dt = ρAv, in kg/s.", "Velocity is inversely proportional to the area. In a <b>narrow</b> part the fluid moves <b>faster</b>; otherwise it would have to be compressed there.", "Partly closing the mouth of a garden pipe with a thumb makes the water rush out faster. A stream of water from a tap becomes thinner as it falls, because its speed increases."])
N.para("<b>Do you know?</b> Water in dams is stated in <b>TMC</b> (thousand million cubic feet): 1 TMC = 10^9 cubic feet. It is a <b>volume</b>. (The book adds “per second”, which is not correct.) Rate of flow is measured in <b>cusec</b>: 1 cubic foot per second = 28.317 litres per second.")
N.example("A piston of area 2 cm^2 moving at 2 cm/s pushes a liquid out of an outlet of area 40 mm^2. Find the speed at the outlet.", [r"v_2=\frac{A_1v_1}{A_2}=\frac{2\times 10^{-4}\times 2\times 10^{-2}}{40\times 10^{-6}}=0.1\;\mathrm{m/s}"], "0.1 m/s")
N.para("<b>Use your brain power:</b> pipes of diameter 5.0 cm and 2.5 cm. v_2/v_1 = (d_1/d_2)^2 = 4. The water moves 4 times faster in the narrow pipe.")

N.h1("12. Bernoulli’s Equation")
N.para("A river flows faster where it is narrow. We may think that the pressure is higher there, but it is actually <b>lower</b>. Daniel Bernoulli found this for fluids in pipes.")
N.box("def", "Bernoulli’s principle", "Where the speed of a fluid increases, its internal pressure decreases (at the same level).")
N.figure(fig["bern"], 9.6, "Flow of an ideal fluid through a tube of changing area and height")
N.derivation("Bernoulli’s equation from the work–energy theorem", ["In time dt the fluid between P and R moves to the region between Q and S. At the lower end: area A_1, speed v_1, pressure p_1, height h_1, distance d_1. At the upper end: A_2, v_2, p_2, h_2, d_2.", "<b>Step 1. Volume.</b> By continuity dV = A_1d_1 = A_2d_2.", "<b>Step 2. Work done by the surrounding fluid.</b> The force at the upper end opposes the motion:", r"W=p_1A_1d_1-p_2A_2d_2=(p_1-p_2)\,dV", "<b>Step 3. Change in energy.</b> The part between Q and R is unchanged. In effect a mass ρdV has gone from the lower to the upper end:", r"\Delta\mathrm{KE}=\frac{1}{2}\rho\,dV(v_2^2-v_1^2),\qquad \Delta\mathrm{PE}=\rho\,dV\,g(h_2-h_1)", "<b>Step 4.</b> There is no friction, so W = ΔKE + ΔPE. Divide by dV:", r"p_1-p_2=\frac{1}{2}\rho(v_2^2-v_1^2)+\rho g(h_2-h_1)", r"p_1+\frac{1}{2}\rho v_1^2+\rho gh_1=p_2+\frac{1}{2}\rho v_2^2+\rho gh_2", r"p+\frac{1}{2}\rho v^2+\rho gh=\mathrm{constant}"])
N.box("def", "Statement", "The work done per unit volume of a fluid by the surrounding fluid is equal to the sum of the changes in kinetic and potential energies per unit volume that occur during the flow. It expresses the <b>conservation of energy</b>.")
N.bullets(["Each term is an energy per unit volume (J/m^3 = Pa): p is the <b>pressure energy</b>, ½ρv^2 the kinetic energy and ρgh the potential energy.", "Dividing by ρg gives heights: p/ρg = pressure head, v^2/2g = velocity head, h = potential head.", "It holds for a steady, incompressible, non-viscous, irrotational flow.", "<b>Fluid at rest:</b> put v_1 = v_2 = 0. Then p_1 – p_2 = ρg(h_2 – h_1), which is the law of hydrostatic pressure."])
N.example("Water flows in a horizontal tube. The area is 2 cm^2 at A and 1 cm^2 at B. The speed at A is 5 cm/s. Find the pressure difference.", ["v_2 = A_1v_1/A_2 = 2 × 5/1 = 10 cm/s = 0.1 m/s. The heights are equal.", r"p_1-p_2=\frac{1}{2}\rho(v_2^2-v_1^2)=\frac{1}{2}\times 1000\times(0.01-0.0025)=3.75\;\mathrm{Pa}", "<b>Correction:</b> the book takes v_2 = 10 m/s and gets about 5 × 10^4 Pa (printed as 4.99 × 10^5). With areas 2 cm^2 and 1 cm^2 the speed only doubles, so v_2 is 10 <b>cm</b>/s."], "3.75 Pa")

N.h1("13. Applications of Bernoulli’s Equation")
N.h2("Speed of efflux (Torricelli’s law)")
N.para("Efflux means outflow of a fluid. A tank of large area A_1 has a small hole (orifice) of area A_2 at a depth h below the free surface.")
N.figure(fig["efflux"], 6.6, "Efflux of a liquid from an orifice")
N.derivation("v = √(2gh)", ["Both the free surface and the hole are open to air, so the pressure is p_0 at both. Heights are h and 0:", r"p_0+\frac{1}{2}\rho v_1^2+\rho gh=p_0+\frac{1}{2}\rho v_2^2", "By continuity v_1 = (A_2/A_1)v_2. Substitute and simplify:", r"\left[1-\left(\frac{A_2}{A_1}\right)^2\right]v_2^2=2gh", "If A_2 is much smaller than A_1, the term (A_2/A_1)^2 is negligible:", r"v_2=\sqrt{2gh}", "This is the same as the speed of a body falling freely through a height h."])
N.example("The doors of a dam are 20 m below the water surface. Find the speed of the water that comes out when a door is opened.", ["v = √(2 × 9.8 × 20) = √392"], "19.8 m/s")
N.h2("Venturi tube")
N.figure(fig["venturi"], 14.2, "Venturi tube, and a pipe fitted with a mercury U-tube")
N.para("It measures the speed of flow. The tube has a constriction. There the speed increases and the pressure decreases. Vertical tubes at A_1 and A_2 show the pressure difference as a height h.")
N.derivation("Rate of flow", ["The tube is horizontal:", r"p_1-p_2=\frac{1}{2}\rho(v_2^2-v_1^2)=\rho gh\;\;\Rightarrow\;\;v_2^2-v_1^2=2gh", "Put v_2 = A_1v_1/A_2:", r"v_1=A_2\sqrt{\frac{2gh}{A_1^2-A_2^2}},\qquad \mathrm{rate\;of\;flow}=A_1v_1=A_1A_2\sqrt{\frac{2gh}{A_1^2-A_2^2}}"])
N.example("Water flows at 2 m/s at A and 5 m/s at B in a pipe with a mercury U-tube, as in the figure (part b). Find the difference in mercury level.", [r"p_A-p_B=\frac{1}{2}\times 1000\times(25-4)=10500\;\mathrm{Pa}", "In the U-tube, mercury on one side replaces water on the other. So p_A – p_B = (ρ_{Hg} – ρ_{water})gh:", r"h=\frac{10500}{(13600-1000)\times 9.8}=0.085\;\mathrm{m}", "<b>Correction:</b> the book uses 2gh = v_2^2 – v_1^2 and gets 1.07 m. That is the height of a <b>water</b> column (open vertical tubes), not of mercury."], "8.5 cm of mercury (1.07 m of water)")
N.h2("Lifting of an aeroplane")
N.figure(fig["aero"], 9.4, "Airflow along an aerofoil")
N.para("The wing has a special shape (aerofoil). When the plane runs on the runway, the streamlines are crowded above the wing, so the air above moves <b>faster</b> than the air below. By Bernoulli’s principle the pressure above is less than the pressure below. The difference gives an upward force, the <b>dynamic lift</b>. When it becomes more than the weight, the plane takes off.")
N.h2("Atomizer, and roofs blown off by wind")
N.figure(fig["atom"], 13.8, "Two effects of fast-moving air")
N.bullets(["<b>Atomizer</b> (scent spray, insect sprayer, paint gun, carburettor): the piston P sends air at high speed over the tip of tube T. The pressure there becomes low. The liquid is pushed up the tube by the atmosphere and is blown out as fine droplets.", "<b>Roof in a storm:</b> fast wind over the roof makes the pressure p above it low. The air inside the room is still at p_0. The difference lifts the roof and the wind then carries it away."])
N.box("act", "Do you know? – answers", ["<b>Why do racing cars, birds and helmets have special shapes?</b> A streamlined shape keeps the flow laminar and reduces air drag.", "<b>Sideways jerk when a heavy vehicle overtakes a two-wheeler:</b> the air between them moves fast and its pressure falls. The higher pressure on the other side pushes the two-wheeler towards the vehicle.", "<b>Fan blades:</b> a blade is tilted, so the air flows at different speeds on its two sides and air is pushed forward. Dust collects mostly on the leading edge, which meets the air first and where a thin layer of air stays almost at rest on the blade."])

N.h1("14. Textbook Exercise – Answers")
N.para("<b>Q1. Multiple choice questions</b>")
N.tbl([["No.", "Answer", "Reason"], ["i", "(A) 0.8711 × 10^6 N/m^2", "p = 2000 × 9.8/(2.25 × 10^-2); it is the same on both pistons"], ["ii", "(B) 2 : 1", "h is proportional to 1/r"], ["iii", "(A) 0.9 × 10^-3 J", "8πr^2T = 8π(0.03)^2 × 0.04"], ["iv", "(C) 1 : 16", "v is proportional to r^2"], ["v", "(D) energy", "Bernoulli’s theorem is conservation of energy"]], [1.4, 5.2, 10.4])
N.para("<b>Q2 to Q9</b>")
N.qa([("Q2 i) Why is the surface tension of paints and lubricating oils kept low?", "With low surface tension (small angle of contact) they spread easily into a thin, even layer over a large area."),
      ("Q2 ii) Work done in forming a soap bubble of radius r?", "W = T × increase in area = T × 2 × 4πr^2 = <b>8πr^2T</b>."),
      ("Q2 iii) What is the basis of Bernoulli’s principle?", "The conservation of energy (work–energy theorem) for a flowing ideal fluid."),
      ("Q2 iv) Why is a low density liquid used in a manometer?", "h = (p – p_0)/ρg. For a small ρ, the level difference h is large and can be read accurately."),
      ("Q2 v) What is an incompressible fluid?", "A fluid whose density does not change with pressure. Liquids are nearly incompressible."),
      ("Q3. Why do mercury drops in contact form a single drop?", "One big drop has a smaller surface area, and so less surface energy, than the separate drops. Every system tends to the state of least potential energy. Cohesion of mercury is strong, so they join."),
      ("Q4. Why does velocity increase when water enters a narrow pipe?", "The same volume must pass every section each second. Av is constant, so a smaller A needs a greater v."),
      ("Q5. Why does speed increase and pressure decrease at a constriction?", "Speed increases by continuity. The pipe is horizontal, so p + ½ρv^2 = constant. When ½ρv^2 increases, p must decrease. The fluid is speeded up by the higher pressure behind it."),
      ("Q6 to Q9", "Excess pressure in a drop – section 6. Continuity and conservation of mass – section 11. Capillary action and expression for rise – section 7.")])
N.para("<b>Numericals</b>")
N.qa([("Q10. Pressure 200 m below the sea (ρ = 1060 kg/m^3).", "p = p_0 + hρg = 1.013 × 10^5 + 200 × 1060 × 9.8 = <b>21.789 × 10^5 N/m^2</b>"),
      ("Q11. Lift: 30 cm^2, 1500 cm^2, 25 N.", "F_2 = 25 × 1500/30 = <b>1250 N</b>"),
      ("Q12. Raindrop, diameter 1 mm, 2 m/s, η = 1.8 × 10^-5.", "F = 6π × 1.8 × 10^-5 × 0.5 × 10^-3 × 2 = <b>3.393 × 10^-7 N</b>"),
      ("Q13. Plate 10^-2 m^2 on oil 1.5 × 10^-3 m thick, 1 N, 2 × 10^-2 m/s.", "η = F/(A dv/dx) = 1 × 1.5 × 10^-3/(10^-2 × 2 × 10^-2) = <b>7.5 N s/m^2</b>"),
      ("Q14. Air bubble, diameter 0.4 mm, in a liquid (η = 0.1, relative density 0.9).", "v = (2/9)(2 × 10^-4)^2(1.29 – 900)(9.8)/0.1 = <b>– 0.78 × 10^-3 m/s</b>. The minus sign shows that it rises."),
      ("Q15. Pipe 10 cm at 2 m/s; nozzle at 4 m/s.", "d_2^2 = d_1^2v_1/v_2 = 100 × ½ = 50, d_2 = 7.07 cm = <b>7.07 × 10^-2 m</b>"),
      ("Q16. Gauge pressure 4 × 10^5 N/m^2 at the orifice.", "½ρv^2 = p – p_0. v = √(2 × 4 × 10^5/1000) = <b>28.28 m/s</b>"),
      ("Q17. Pressure falls from 3 × 10^5 to 2 × 10^5 N/m^2 on opening the valve.", "½ρv^2 = 10^5, v = √200 = <b>14.14 m/s</b>"),
      ("Q18. Rise in a tube of radius 0.1 mm, T = 7 × 10^-2 N/m.", "h = 2 × 0.07/(10^-4 × 1000 × 9.8) = <b>0.143 m</b>"),
      ("Q19. Air bubble of radius 0.2 mm just below the water surface.", "One surface: 2T/r = 2 × 7.2 × 10^-2/(2 × 10^-4) = <b>720 N/m^2</b>. (The book prints 7200; there is one zero too many.)"),
      ("Q20. 27 droplets of radius 0.1 mm join.", ["Volume: R^3 = 27r^3, R = 0.3 mm. Decrease in area = 4π(27r^2 – R^2) = 4π(27 – 9) × 10^-8 = 2.26 × 10^-6 m^2.", "Energy released = 0.072 × 2.26 × 10^-6 = <b>1.628 × 10^-7 J</b>. (The power of ten in the book, 10^-3, is a misprint.)"]),
      ("Q21. Mercury drop of 0.2 cm broken into 8 droplets.", "r = 0.1 cm. Increase in area = 4π(8r^2 – R^2) = 4π × 4 × 10^-6 m^2. W = 0.4355 × 5.027 × 10^-5 = <b>2.19 × 10^-5 J</b>"),
      ("Q22. Bubble of radius 2 cm, T = 0.07 N/m.", "W = 8π(0.02)^2 × 0.07 = <b>0.704 × 10^-3 J</b>"),
      ("Q23. Film from 2 cm × 2 cm to 3 cm × 3 cm, T = 3 × 10^-2 N/m.", "dA = 2(9 – 4) × 10^-4 = 10^-3 m^2. W = <b>3 × 10^-5 J</b>")])

N.h1("15. Quick Revision")
N.tbl([["Topic", "Formula"], ["Pressure", "p = F/A; p = p_0 + hρg; gauge pressure = hρg"], ["Pascal’s law", "F_1/A_1 = F_2/A_2"], ["Surface tension", "T = F/L = dW/dA; film: F = 2TL"], ["Excess pressure", "drop 2T/r; air bubble in liquid 2T/r; soap bubble 4T/r"], ["Drop on a solid", "cos θ = (T_2 – T_1)/T_3"], ["Capillary rise", "h = 2T cos θ/rρg"], ["Reynolds number", "R_n = vρd/η"], ["Viscosity", "f = ηA dv/dx; F_v = 6πηrv"], ["Terminal velocity", "v = (2/9)r^2(ρ – σ)g/η"], ["Continuity", "A_1v_1 = A_2v_2"], ["Bernoulli", "p + ½ρv^2 + ρgh = constant"], ["Efflux; Venturi", "v = √(2gh); v_2^2 – v_1^2 = 2gh"]], [4.6, 12.4])
N.box("exam", "CET / NEET / JEE corner", ["n droplets of radius r join: R = n^{1/3}r. Energy released = 4πT(nr^2 – R^2) = 4πR^2T(n^{1/3} – 1).", "If n equal drops with terminal velocity v join, the big drop has terminal velocity n^{2/3}v.", "Two soap bubbles of radii r_1 and r_2 join in vacuum at constant temperature: R^2 = r_1^2 + r_2^2.", "Horizontal range of the jet from a hole at depth h in a tank filled to a height H: 2√[h(H – h)]; it is greatest when h = H/2.", "Capillary in a freely falling lift: effective g = 0, so the liquid fills the whole tube.", "In a horizontal pipe, the pressure is least where the area is least."])

N.h1("16. Practice MCQs"); N.n = 0
N.mcqs([("The pressure at a point in a liquid at rest does not depend on", ["depth", "density", "area of the vessel", "g"], "c"),
        ("The unit J/m^2 is equal to the unit of", ["pressure", "surface tension", "viscosity", "force"], "b"),
        ("A detergent cleans clothes because it", ["increases surface tension", "decreases surface tension", "increases viscosity", "raises the boiling point"], "b"),
        ("For a liquid that wets glass, the angle of contact is", ["acute", "90°", "obtuse", "180°"], "a"),
        ("The excess pressure in a soap bubble of radius r is", ["T/r", "2T/r", "4T/r", "8T/r"], "c"),
        ("If the radius of a capillary is halved, the rise becomes", ["half", "double", "four times", "the same"], "b"),
        ("With rise in temperature the viscosity of a gas", ["increases", "decreases", "stays the same", "becomes zero"], "a"),
        ("The radius of a falling sphere is doubled. Its terminal velocity becomes", ["2 times", "4 times", "8 times", "the same"], "b"),
        ("The equation of continuity expresses the conservation of", ["energy", "momentum", "mass", "angular momentum"], "c"),
        ("Water comes out of a hole 5 m below the surface. Its speed is (g = 10 m/s^2)", ["5 m/s", "7 m/s", "10 m/s", "20 m/s"], "c"),
        ("1 N s/m^2 is equal to", ["0.1 poise", "1 poise", "10 poise", "100 poise"], "c"),
        ("The working of an atomizer is based on", ["Pascal’s law", "Stokes’ law", "Bernoulli’s principle", "Archimedes’ principle"], "c")])
N.answer_key()
finish(N, "P12_Ch02_Mechanical_Properties_of_Fluids", "Mechanical Properties of Fluids – Notes", ["plasma", "shear", "Ideal fluid", "Incompressible", "Irrotational", "Hydrostatics", "Pressure", "hectapascal", "torr", "atmospheric pressure", "vacuum", "Absolute pressure", "Gauge pressure", "Hydrostatic paradox", "Pascal’s law", "Hydraulic lift", "Hydraulic brakes", "master cylinder", "slave", "barometer", "Torricelli", "manometer", "Cohesive", "Adhesive", "Range of molecular force", "Sphere of influence", "Surface film", "Free surface", "Surface tension", "Surface energy", "Angle of contact", "meniscus", "waterproofing", "impurity", "critical temperature", "Excess pressure", "Laplace", "soap bubble", "Capillarity", "Capillary fall", "Capillary rise", "Hydrodynamics", "Steady flow", "Flow line", "Streamline", "Flow tube", "Laminar", "Turbulent", "Critical velocity", "Reynolds number", "Viscosity", "viscous drag", "Velocity gradient", "Coefficient of viscosity", "poise", "Stokes", "Terminal velocity", "upthrust", "continuity", "Volume flux", "Mass flux", "cusec", "TMC", "Bernoulli", "efflux", "Venturi", "dynamic lift", "Atomizer", "roof", "Einstein"])
