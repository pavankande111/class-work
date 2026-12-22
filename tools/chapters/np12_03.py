"""Gurukul NOTES – Physics XII, Ch 3 Kinetic Theory of Gases and Radiation."""
import tempfile, math
from pn import *
import np12_03_figs as F
T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- verification ----------------
near = lambda a, b, r=0.005: abs(a - b) <= r * abs(b)
pi, sq, kB, R = math.pi, math.sqrt, 1.38e-23, 8.314
lam = kB * 273 / (sq(2) * pi * 324e-12**2 * 1.01e5); assert near(lam, .8e-7) and near(lam / 324e-12, 247)
assert near(sq(3 * R * 300 / .028), 517) and near(sq(3 * R * 300 / .032), 483.6) and near(sq(3 * kB * 300 / (4 * 1.66e-27)), 1368)
assert near(8300 / 2000, 4.15) and near(8000 / .65, 12307.69) and near(2.897e-3 / 5800, 4.995e-7) and near(2.897e-3 / 300, 9.66e-6)
assert near(5.7e-8 * .02 * 60 * 400**4, 1751.04) and near((60 / (.5 * 5.67e-8 * 5e-5))**.25, 2550) and near((11**4 - 81) / (7**4 - 81), 182 / 29) and near(300 * 2**.25 - 300, 57, .01)
assert near(sq(3e5 / 1.44), 456.4) and near(273 * 8, 2184) and near(sq(200 / (300 / 32)), 8 / sq(3)) and near(1.5 * 1.013e5 * 5e-3, 759.75) and near(1.5 * 8.31 * 400e3, 4.986e6) and near(4.986e6 / 32, 1.558e5) and near(4986 / 6.02e23, 8.28e-21)
assert near(5.67e-8 * .01 * 60 * 500**4, 2126.25) and near(20 / 5.7e4, 3.5e-4) and near((1e12 - 81e8) / (625e8 - 81e8), 18.23) and near(2.897e-3 / 280, 1.035e-5)
d = 4 * pi * .025**2 * (383**4 - 373**4); assert near(d * 5.67e-8, .962) and near(d * 5.76e-8, .9775) and near(2.897e-3 / 7e-7, 4138)

N = PNotes("PHYSICS – XII", "Ch3", class_label="12")
N.title("Chapter 3 : Kinetic Theory of Gases and Radiation", "Complete notes for HSC Board (Std XII)  •  with CET / NEET / JEE points")
N.box("key", "Chapter at a glance", ["<b>Part A – Kinetic theory:</b> a gas is a crowd of molecules in random motion. From this picture we get its pressure, the meaning of temperature, rms speed and specific heats.", "<b>Part B – Radiation:</b> every hot body gives out electromagnetic waves. We study the perfect blackbody, emissivity and the laws of Kirchhoff, Wien and Stefan–Boltzmann."])

N.h1("1. Gas Laws and the Ideal Gas Equation")
N.figure(fig["gaslaws"], 15.4, "Gas laws, and behaviour of a real gas compared with an ideal gas")
N.tbl([["Law", "Statement (fixed mass of gas)", "Constant quantity"], ["Boyle’s law", "V ∝ 1/P", "temperature"], ["Charles’ law", "V ∝ T", "pressure"], ["Gay-Lussac’s law", "P ∝ T", "volume"]], [4.5, 7.5, 5])
N.para("Here T is the <b>absolute</b> temperature in kelvin. Combining the three laws, PV ∝ T:")
N.eqs(r"\frac{P_1V_1}{T_1}=\frac{P_2V_2}{T_2},\qquad PV=nRT,\qquad PV=Nk_BT")
N.bullets(["n = number of moles = M/M_0 = N/N_A, where M = mass of the gas, M_0 = molar mass (mass of 1 mole), N = number of molecules.", "R = universal gas constant = 8.314 J mol^–1 K^–1 (same for all gases).", "N_A = Avogadro number = 6.022 × 10^23 per mole.", "k_B = Boltzmann constant = R/N_A = 1.38 × 10^–23 J/K. So <b>R = N_Ak_B</b>: R is the gas constant for one mole and k_B is the gas constant for one molecule."])
N.box("def", "Equation of state", "The state of a gas is given by physical quantities such as P, V, T and internal energy E. The equation relating these quantities is called the equation of state.")
N.h2("Why do we need kinetic theory?")
N.para("The path of a single stone is found from Newton’s laws. But a gas has about 10^23 particles or more, so we cannot follow each one. P, V and T are the <b>macroscopic</b> (large scale) quantities. The motion of molecules is the <b>microscopic</b> picture. Kinetic theory makes some assumptions about the molecules, takes <b>averages</b> over all of them, and connects these averages with P, V and T.")

N.h1("2. Ideal Gas and Real Gas")
N.box("def", "Ideal gas", "A gas that obeys the equation PV = nRT at <b>all</b> pressures and temperatures. Its molecules have no intermolecular interaction.")
N.tbl([["", "Ideal gas", "Real gas"], ["Gas equation", "obeyed always", "obeyed only at low pressure and high temperature"], ["Force between molecules", "zero (except during collisions)", "present"], ["Size of molecules", "point particles", "small but definite size"], ["Internal energy", "only kinetic", "kinetic and potential"], ["Liquefaction", "cannot be liquefied", "can be liquefied"], ["Exists?", "no, it is a model", "yes: O_2, N_2, H_2, CO_2"]], [4.4, 5.8, 6.8])
N.para("A real gas behaves almost like an ideal gas when its molecules are far apart, that is, at <b>low pressure and high temperature</b> (well above the liquefaction temperature). We then say that it is in the <b>ideal state</b>.")
N.box("act", "Can you tell?", ["<b>Why is the deviation large at high pressure and low temperature?</b> At high pressure the molecules are close, so their size and their attraction cannot be neglected. At low temperature they are slow, so the attraction affects their motion.", "<b>Effect of the size of the molecules:</b> the space free for motion is less than V, and collisions are more frequent, so the mean free path is smaller.", "<b>Does an ideal gas exist?</b> No. But helium and hydrogen at ordinary conditions come very close."])
N.box("key", "Assumptions of the kinetic theory", ["A gas has a very large number of identical molecules, moving at random in all directions.", "The molecules are very small. Their own volume is negligible compared with the volume of the gas.", "They exert no force on each other except during collisions. So between two collisions they move in straight lines with constant velocity.", "All collisions (with each other and with the walls) are perfectly <b>elastic</b> and take negligible time.", "The gas is in a steady state: its density is the same everywhere."])

N.h1("3. Mean Free Path")
N.figure(fig["gas"], 12.6, "Molecules in a gas and the random path of one molecule")
N.para("When two molecules come very close they repel, and behave like small hard balls. At each collision the speed and direction change suddenly. So the path of a molecule is a zig-zag line (like Brownian motion).")
N.box("def", "Mean free path (λ)", "The average distance traversed by a molecule with constant velocity between two successive collisions.")
N.figure(fig["mfp"], 10.4, "Collision cylinder of a molecule of diameter d")
N.derivation("Where does the formula come from?", ["A molecule of diameter d hits every molecule whose centre comes within a distance d. In time t it sweeps a cylinder of area πd^2 and length vt. The number of molecules in it is πd^2vt(N/V), and this is the number of collisions. So λ = vt/[πd^2vt(N/V)] = 1/[πd^2(N/V)].", "The other molecules are also moving. The average relative speed is √2 times more, so the collisions are √2 times more:", r"\lambda=\frac{1}{\sqrt{2}\,\pi d^2\,(N/V)}=\frac{k_BT}{\sqrt{2}\,\pi d^2P}"])
N.bullets(["λ ∝ 1/(N/V): in a dense gas the free path is short.", "λ ∝ 1/d^2: small molecules have a long free path. It depends on the <b>cross-section</b> of the molecule.", "At constant pressure λ ∝ T; at constant temperature λ ∝ 1/P."])
N.example("Obtain the mean free path of a nitrogen molecule at 0 °C and 1.0 atm (d = 324 pm).", [r"\lambda=\frac{k_BT}{\sqrt{2}\,\pi d^2P}=\frac{1.38\times 10^{-23}\times 273}{\sqrt{2}\,\pi\,(324\times 10^{-12})^2\times 1.01\times 10^5}", "This is about 247 times the diameter of the molecule."], "0.8 × 10^-7 m")
N.para("<b>Use – metal coating:</b> to coat an article with a metal film, the metal is evaporated in an evacuated chamber. At low pressure the mean free path of air molecules becomes longer than the chamber. So metal atoms reach the article without hitting air molecules.")

N.h1("4. Pressure of an Ideal Gas")
N.para("A gas presses on the walls because its molecules hit the walls again and again. Each hit gives a small push. The total push per second per unit area is the pressure.")
N.figure(fig["box"], 14.6, "Molecule in a cubical box and its elastic collision with a wall")
N.derivation("P = (1/3)(N/V)m⟨v²⟩", ["Let N molecules, each of mass m, be in a cube of side L (V = L^3). The shaded wall is parallel to the yz-plane. First neglect the collisions between molecules.", "<b>Step 1. Change in momentum.</b> In an elastic collision with the wall only v_x is reversed. v_y and v_z do not change. For one molecule:", r"\Delta p_x=(-mv_x)-(mv_x)=-2mv_x", "So momentum given to the wall in one hit = +2mv_x.", "<b>Step 2. Time between two hits on the same wall.</b> The molecule goes to the opposite wall and returns, a distance 2L:", r"\Delta t=\frac{2L}{v_x}", "<b>Step 3. Average force by molecule 1</b> = rate of change of momentum:", r"F_1=\frac{2mv_{x1}}{2L/v_{x1}}=\frac{mv_{x1}^2}{L}", "<b>Step 4. All N molecules.</b> Pressure = total force / area L^2:", r"P=\frac{m(v_{x1}^2+v_{x2}^2+\cdots+v_{xN}^2)}{L\cdot L^2}=\frac{mN\,\overline{v_x^2}}{V},\qquad \overline{v_x^2}=\frac{v_{x1}^2+v_{x2}^2+\cdots+v_{xN}^2}{N}", "<b>Step 5. Use symmetry.</b> No direction is special, so the three averages are equal:", r"\overline{v^2}=\overline{v_x^2}+\overline{v_y^2}+\overline{v_z^2}\;\;\Rightarrow\;\;\overline{v_x^2}=\frac{1}{3}\overline{v^2}", r"P=\frac{1}{3}\,\frac{N}{V}\,m\,\overline{v^2}=\frac{1}{3}\,\rho\,\overline{v^2}", "In the last form ρ = Nm/V is the density of the gas."])
N.box("remember", "Is this formula general?", ["It is true for a container of <b>any shape</b>.", "Collisions between molecules do not change it. If one molecule loses its velocity (v_x, v_y, v_z) in a collision, some other molecule gains that velocity, because the gas is in a steady state and N is very large.", "We say molecular <b>speed</b>, not velocity, because kinetic energy does not depend on direction. (The average velocity of all the molecules is zero.)"])

N.h1("5. Root Mean Square Speed")
N.box("def", "rms speed", "The square root of the mean of the squares of the speeds of all the molecules of a gas.")
N.derivation("Expression for v_{rms}", [r"P=\frac{1}{3}\frac{N}{V}m\overline{v^2}\;\;\Rightarrow\;\;\overline{v^2}=\frac{3PV}{Nm}", "Put PV = nRT and N = nN_A. Also N_Am = M_0, the molar mass:", r"\overline{v^2}=\frac{3nRT}{nN_Am}=\frac{3RT}{M_0}", r"v_{rms}=\sqrt{\overline{v^2}}=\sqrt{\frac{3RT}{M_0}}=\sqrt{\frac{3k_BT}{m}}=\sqrt{\frac{3P}{\rho}}"])
N.bullets(["v_{rms} ∝ √T. It does not depend on pressure if the temperature is constant.", "v_{rms} ∝ 1/√M_0: light molecules move faster. At 300 K: N_2 517 m/s, O_2 483 m/s, He 1368 m/s.", "In the formula M_0 must be in <b>kg/mol</b> (O_2 = 32 × 10^–3) and T in kelvin."])
N.para("<b>Speed of sound and rms speed:</b> v_s = √(γRT/M_0). Molecules carry the sound, so sound cannot travel faster than the molecules. γ is at most 5/3, which is less than 3, so v_s is always less than v_{rms}, but of the same order. v_s/v_{rms} = √(γ/3).")
N.example("At 300 K, what is the rms speed of a helium atom? (mass = 4 u, 1 u = 1.66 × 10^-27 kg)", [r"\overline{v^2}=\frac{3k_BT}{m}=\frac{3\times 1.38\times 10^{-23}\times 300}{4\times 1.66\times 10^{-27}}=187.05\times 10^4\;\mathrm{m^2/s^2}"], "v_{rms} = 1368 m/s")
N.h2("Distribution of speeds of molecules (Maxwell)")
N.figure(fig["maxwell"], 14.4, "Maxwell’s distribution of molecular speeds")
N.para("At one temperature all molecules do not have the same speed. The speeds range from zero to very large values. The graph of the number of molecules against speed is called <b>Maxwell’s distribution</b>. The shaded area n_vdv is the number of molecules with speeds between v and v + dv. The whole area is N, the total number.")
N.bullets(["Very few molecules are very slow or very fast.", "The peak gives the most probable speed v_p. The three speeds are in the order v_p < v_{av} < v_{rms}, in the ratio √2 : √(8/π) : √3.", "When temperature rises, the peak moves to the right and becomes lower and wider. The area stays the same."])

N.h1("6. Kinetic Interpretation of Temperature")
N.derivation("Average energy of a molecule = (3/2)k_BT", [r"PV=\frac{1}{3}Nm\overline{v^2}=\frac{2}{3}N\left(\frac{1}{2}m\overline{v^2}\right)", "½m⟨v^2⟩ is the average translational kinetic energy of a molecule. An ideal gas has no potential energy, so its total (internal) energy is E = N(½m⟨v^2⟩). Therefore", r"PV=\frac{2}{3}E", "But PV = Nk_BT, so", r"E=\frac{3}{2}Nk_BT\qquad\mathrm{or}\qquad \frac{E}{N}=\frac{1}{2}m\overline{v^2}=\frac{3}{2}k_BT"])
N.box("key", "Meaning of temperature", ["The average translational kinetic energy per molecule is directly proportional to the absolute temperature. <b>Temperature is a measure of the average kinetic energy of the molecules.</b>", "It does not depend on the kind of gas. At the same T, an H_2 molecule and an O_2 molecule have the same average translational kinetic energy, but H_2 moves faster."])
N.tbl([["Kinetic energy (translational)", "Formula"], ["per molecule", "(3/2)k_BT"], ["per mole", "(3/2)RT"], ["per kg", "(3/2)RT/M_0"], ["of the whole gas", "(3/2)PV"], ["per unit volume", "(3/2)P"]], [8.5, 8.5])

N.h1("7. Law of Equipartition of Energy")
N.para("For motion in three directions, the kinetic energy is ½mv_x^2 + ½mv_y^2 + ½mv_z^2. The average total is (3/2)k_BT and no direction is preferred. So each part is equal:")
N.eqs(r"\left\langle\frac{1}{2}mv_x^2\right\rangle=\left\langle\frac{1}{2}mv_y^2\right\rangle=\left\langle\frac{1}{2}mv_z^2\right\rangle=\frac{1}{2}k_BT")
N.box("def", "Degrees of freedom (dof)", "The total number of coordinates or independent quantities required to describe the position and configuration of a system completely.")
N.para("A particle moving on a straight line has 1 degree of freedom, on a plane 2, and in space 3. These are <b>translational</b> degrees of freedom.")
N.figure(fig["dof"], 15.2, "Degrees of freedom of molecules")
N.bullets(["<b>Monatomic</b> (He, Ar): 3 translational dof.", "<b>Diatomic, rigid</b> (O_2, N_2): 3 translational + <b>2 rotational</b> = 5. It rotates about the two axes perpendicular to the molecular axis (y and z). Turning about its own axis (x) does not change the position of the atoms, so it is not counted.", "Its energy is ½mv_x^2 + ½mv_y^2 + ½mv_z^2 + ½I_yω_y^2 + ½I_zω_z^2. There are five quadratic terms.", "<b>Vibration:</b> the bond is like a spring, so the two atoms can also oscillate along the axis. E(vibrational) = ½mu^2 + ½kr^2. There is a kinetic term and a potential term, so <b>one mode of vibration gives 2 × ½k_BT = k_BT</b>."])
N.box("def", "Law of equipartition of energy", "For a gas in thermal equilibrium at a temperature T, the average energy per molecule associated with each quadratic term is ½k_BT.")
N.para("The law is valid at high temperatures. At very low temperatures quantum effects become important and it fails.")

N.h1("8. Specific Heats of Gases")
N.para("When a gas is heated, both its pressure and volume can change a lot. So a gas has two important specific heats: <b>C_V</b> (molar specific heat at constant volume) and <b>C_P</b> (molar specific heat at constant pressure).")
N.figure(fig["mayer"], 12.4, "One mole of gas heated through dT in two ways")
N.derivation("Mayer’s relation: C_P – C_V = R", ["Take one mole of an ideal gas in a cylinder with a light, frictionless, airtight piston.", "<b>(a) Constant volume.</b> The piston does not move, so no work is done. All the heat increases the internal energy:", r"dQ_1=dE=C_V\,dT", "<b>(b) Constant pressure,</b> same rise dT. The gas expands by dV and does work PdV:", r"dQ_2=dE+P\,dV=C_P\,dT", "The internal energy of an ideal gas depends only on temperature. So dE is the same in both: dE = C_VdT.", r"C_P\,dT=C_V\,dT+P\,dV\;\;\Rightarrow\;\;(C_P-C_V)\,dT=P\,dV", "For one mole PV = RT. At constant pressure PdV = RdT. Therefore", r"C_P-C_V=R\,"])
N.bullets(["<b>C_P is greater than C_V</b>, because at constant pressure extra heat is needed to do the work of expansion.", "If heat is in calories and work in joules: C_P – C_V = R/J, where J is the mechanical equivalent of heat.", "Principal specific heats (per kg) S_P and S_V: C_P = M_0S_P, C_V = M_0S_V. So S_P – S_V = R/(M_0J)."])
N.example("For hydrogen, S_P = 3400 cal kg^-1 K^-1 and S_V = 2400 cal kg^-1 K^-1. Find J if R = 8300 J kmol^-1 K^-1.", ["M_0 = 2 kg/kmol. S_P – S_V = R/(M_0J). So 1000 = 8300/(2J).", "(The book prints the unit of R as J kg^–1 K^–1. The value 8300 is per <b>kilomole</b>.)"], "J = 4.15 J/cal")
N.example("The difference between the two molar specific heats of a gas is 8000 (in J kmol^-1 K^-1) and their ratio is 1.65. Find them.", ["C_P = 1.65C_V. So 0.65C_V = 8000 and C_V = 12307.69.", "C_P = 8000 + 12307.69. (The book prints the unit as J kg^–1 K^–1.)"], "C_V = 12307.69, C_P = 20307.69 J kmol^-1 K^-1")
N.h2("Specific heats from equipartition")
N.para("Method: count the quadratic terms, multiply by ½N_Ak_BT = ½RT to get the energy E of one mole, then C_V = dE/dT, C_P = C_V + R, and γ = C_P/C_V.")
N.tbl([["Gas", "Energy of 1 mole, E", "C_V", "C_P", "γ"], ["Monatomic (He, Ar)", "(3/2)RT", "(3/2)R", "(5/2)R", "5/3 = 1.67"], ["Diatomic, rigid (O_2, N_2, CO, HCl)", "(3/2)RT + (2/2)RT = (5/2)RT", "(5/2)R", "(7/2)R", "7/5 = 1.40"], ["Diatomic, vibrating", "(5/2)RT + (2/2)RT = (7/2)RT", "(7/2)R", "(9/2)R", "9/7 = 1.29"], ["Polyatomic, f vibrational modes (non-linear)", "(3/2)RT + (3/2)RT + fRT = (3 + f)RT", "(3 + f)R", "(4 + f)R", "(4 + f)/(3 + f)"]], [4.6, 5.8, 2.0, 2.0, 2.6])
N.para("<b>Polyatomic gases</b> (more than two atoms, e.g. NH_3): 3 translational dof, 3 rotational dof about three perpendicular axes (a <b>linear</b> molecule has only 2), and f modes of vibration. f depends on the shape of the molecule. As the number of dof increases, γ comes closer to 1.")

N.h1("9. Heat Radiation: Absorption, Reflection, Transmission")
N.para("Conduction and convection need a material medium. <b>Radiation does not.</b> Heat and light from the Sun reach us through vacuum as electromagnetic waves. Radiation is the fastest mode of heat transfer.")
N.box("def", "Thermal radiation", "Electromagnetic radiation emitted by a body because of its temperature. The energy emitted is called radiant energy.")
N.para("<b>Do you know? Two bodies in vacuum, not touching:</b> they still exchange heat, by radiation only. The hot body loses more than it receives, so it cools, and the cold body warms up.")
N.figure(fig["art"], 9.4, "What happens to the radiation falling on a body")
N.derivation("a + r + t_r = 1", ["Let Q be the heat incident on a body. Q_a is absorbed, Q_r is reflected and Q_t is transmitted. By conservation of energy", r"Q=Q_a+Q_r+Q_t\;\;\Rightarrow\;\;1=\frac{Q_a}{Q}+\frac{Q_r}{Q}+\frac{Q_t}{Q}", r"a+r+t_r=1\,"])
N.tbl([["Coefficient", "Definition"], ["Coefficient of absorption, absorptive power (a)", "ratio of heat absorbed to the total heat incident, Q_a/Q"], ["Coefficient of reflection, reflectance (r)", "ratio of radiant energy reflected to the total energy incident, Q_r/Q"], ["Coefficient of transmission, transmittance (t_r)", "ratio of radiant energy transmitted to the total energy incident, Q_t/Q"]], [7.4, 9.6])
N.para("They have no unit and no dimensions. They depend on the material and also on the <b>wavelength</b>.")
N.tbl([["Case", "Meaning"], ["t_r = 1 (a = r = 0)", "perfect transmitter, completely transparent"], ["r = 1 (a = t_r = 0)", "perfect reflector"], ["a = 1 (r = t_r = 0)", "<b>perfect blackbody</b>"], ["t_r = 0 (a + r = 1)", "opaque body"]], [6.5, 10.5])
N.box("def", "Diathermanous and athermanous substances", ["<b>Diathermanous:</b> heat radiations can pass through it (t_r is not zero). Examples: glass, quartz, sodium chloride, hydrogen, oxygen, dry air.", "<b>Athermanous:</b> it is largely opaque to heat radiations (t_r = 0). Examples: water, wood, iron, copper, moist air, benzene."])

N.h1("10. Perfect Blackbody")
N.box("def", "Perfect blackbody", "A body which absorbs the entire radiant energy incident on it, at all wavelengths (a = 1).")
N.para("Lamp black and platinum black absorb nearly 97% of the incident heat, so they are close to a perfect blackbody. Such a surface looks black, unless it is so hot that it glows.")
N.h2("Good absorbers are good emitters")
N.figure(fig["surf"], 11.6, "Polished and black surfaces at the same temperature")
N.para("Take two opaque bodies of equal area at the same temperature, one polished and one painted black. The black one absorbs more. To keep its temperature constant, it must also <b>emit</b> more. The polished one reflects most of the radiation, absorbs little, and so emits little. Therefore good absorbers are good emitters, and good reflectors are poor emitters. This is why the walls of a <b>thermos flask</b> are silvered.")
N.h2("Ferry’s blackbody")
N.figure(fig["ferry"], 12.6, "Ferry’s blackbody")
N.bullets(["<b>Construction:</b> a double walled hollow sphere with a tiny hole. The space between the walls is evacuated. The outer surface is silvered and the inner surface is coated with lamp black. A <b>conical projection</b> faces the hole.", "<b>Working:</b> a ray entering the hole is reflected many times inside. At each reflection about 97% is absorbed. After a few reflections almost all of it is absorbed.", "<b>Use of the cone:</b> a ray along the axis would hit the opposite wall normally and go straight back out. The cone turns it aside.", "The <b>hole</b>, not the sphere, acts as the perfect blackbody. Wien used a cylinder with a vertical slit, which gives a larger effective area."])
N.h2("Cavity radiator")
N.figure(fig["cavity"], 13.4, "A cavity with a small hole")
N.para("A block with an internal cavity and a small hole also traps radiation. When the block is heated, the radiation that comes out of the hole is called <b>cavity radiation</b>. It is the same as blackbody radiation. It depends only on the <b>temperature of the walls</b>, and not on the size, shape or material of the cavity.")

N.h1("11. Emission of Heat Radiation")
N.box("def", "Prevost’s theory of exchange of heat (1792)", "All bodies at all temperatures above 0 K radiate thermal energy and, at the same time, absorb radiation received from the surroundings.")
N.figure(fig["prevost"], 15.0, "Exchange of heat by radiation with the room")
N.bullets(["Emits more than it absorbs: temperature falls (hot tea).", "Absorbs more than it emits: temperature rises (ice).", "Emits and absorbs at the same rate: temperature is constant. The body is in <b>thermal equilibrium</b> with the surroundings, but the exchange has not stopped."])
N.para("<b>Colour and temperature:</b> below about 800 °C a body gives out only invisible infrared radiation. Near 800 °C it glows red. Near 3000 °C, like a tungsten filament, it is white hot.")
N.para("<b>The heat radiated by a body depends on</b> its absolute temperature, the nature of its surface, its area and the time.")
N.box("def", "Emissive power (R)", "The quantity of heat radiated per unit area per unit time by a body at a given temperature.")
N.eqs(r"R=\frac{Q}{At}")
N.para("SI unit: J m^–2 s^–1 or W/m^2. Dimensions: [L^0M^1T^–3].")
N.box("def", "Coefficient of emission or emissivity (e)", "The ratio of the emissive power R of a surface to the emissive power R_B of a perfect blackbody at the same temperature.")
N.eqs(r"e=\frac{R}{R_B}")
N.para("For a perfect blackbody e = 1, for a perfect reflector e = 0, and for an ordinary body 0 < e < 1 (copper: 0.3). It is larger for rough surfaces and smaller for smooth, polished surfaces. It changes a little with temperature and wavelength.")
N.box("act", "Use your brain power", ["<b>Cooking utensils have black bottoms and polished tops:</b> the black bottom absorbs heat well. The polished top is a poor emitter, so less heat is lost.", "<b>A closed car in sunlight becomes hotter than the outside air:</b> visible light enters through the glass and is absorbed. The warm seats emit long infrared waves, which glass does not let out. (This is the greenhouse effect.)", "<b>Why do bodies not cool down to 0 K by emitting?</b> They also absorb radiation from the surroundings all the time."])

N.h1("12. Kirchhoff’s Law of Heat Radiation")
N.box("def", "Kirchhoff’s law", ["At a given temperature, the ratio of the emissive power to the coefficient of absorption of a body is equal to the emissive power of a perfect blackbody at the same temperature, for all wavelengths.", "Or: for a body in thermal equilibrium, <b>the emissivity is equal to the absorptivity</b>, a(λ) = e(λ)."])
N.figure(fig["kirch"], 9.8, "Bodies A and B in an enclosure at constant temperature")
N.derivation("Theoretical proof", ["An ordinary body A and a perfect blackbody B of the same shape and size are placed in an enclosure. In equilibrium both are at the temperature of the enclosure. Let Q be the radiant heat incident on unit area of each in unit time.", "<b>Body A</b> absorbs aQ and emits R. Its temperature is constant, so", r"aQ=R\,", "<b>Body B</b> absorbs all of Q and emits R_B:", r"Q=R_B\,", "Divide the first equation by the second:", r"a=\frac{R}{R_B}\qquad\mathrm{or}\qquad \frac{R}{a}=R_B", "But R/R_B = e. Therefore", r"a=e\,"])
N.para("<b>Applications in daily life:</b> (1) a cooling pipe or radiator is painted black, so that it emits well; (2) a thermos flask is silvered, so that it neither absorbs nor emits much; (3) white clothes are used in summer. In spectra, sodium vapour absorbs the same yellow light that it emits when hot.")

N.h1("13. Spectral Distribution of Blackbody Radiation")
N.para("Lummer and Pringsheim heated a cavity radiator to different temperatures and measured the power radiated at each wavelength.")
N.figure(fig["spectrum"], 12.4, "Radiant power of a blackbody per unit range of wavelength")
N.numbered(["At a given temperature the energy is <b>not uniformly</b> distributed among the wavelengths.", "The power first increases with wavelength, reaches a maximum at <b>λ_{max}</b> and then decreases. (λ_{max} is the wavelength of maximum power. It is not the longest wavelength emitted.)", "The <b>area</b> under a curve is the total energy emitted per unit time per unit area at all wavelengths.", "When temperature rises, the peak shifts to the <b>left</b>, to shorter wavelengths.", "At higher temperature the whole curve is higher and the area is larger.", "At room temperature (300 K) the peak is in the infrared, near 9.7 × 10^–6 m. (The book prints 5 × 10^–6 m. Wien’s law gives 2.897 × 10^–3/300 = 9.66 × 10^–6 m.)"])
N.h2("How the curve was explained")
N.figure(fig["theories"], 9.8, "Three theories compared with experiment (schematic)")
N.bullets(["<b>Wien’s formula</b> (from thermodynamics) fitted only the <b>short</b> wavelengths.", "<b>Rayleigh–Jeans formula</b> (from equipartition of energy) fitted only the <b>long</b> wavelengths. At short wavelengths it goes to infinity.", "<b>Planck’s formula</b> fitted the whole curve."])
N.box("key", "Planck’s idea of quanta", ["The atoms in the walls of the cavity are tiny oscillators. An oscillator can have only the energies <b>E = nhν</b>, where n = 1, 2, 3, …, ν is its frequency and h = 6.626 × 10^–34 J s.", "It does not radiate continuously. It gives or takes energy only in jumps or <b>quanta</b>, when it goes from one level to another.", "This was the birth of quantum theory. Einstein used it to explain the photoelectric effect (Chapter 14)."])

N.h1("14. Wien’s Displacement Law")
N.box("def", "Statement", "The wavelength for which the emissive power of a blackbody is maximum is inversely proportional to the absolute temperature of the blackbody.")
N.eqs(r"\lambda_{max}\propto\frac{1}{T}\qquad\mathrm{or}\qquad\lambda_{max}T=b")
N.para("b = Wien’s constant = <b>2.897 × 10^–3 m K</b>. λ_{max} gives the dominant colour of the body. The law is used to find the temperatures of the Sun, the Moon and distant stars. White dwarfs are hot (about 10000 K); red giants are cooler (about 3000 K).")
N.example("Calculate λ_{max} for the Sun (surface temperature 5800 K). In which part of the spectrum does it lie?", [r"\lambda_{max}=\frac{b}{T}=\frac{2.897\times 10^{-3}}{5800}=4.995\times 10^{-7}\;\mathrm{m}"], "4995 Å, in the visible region")
N.para("<b>Can you tell? Why does the Sun look yellow if λ_{max} is blue-green?</b> The Sun gives out all visible colours in large amounts, so its light is really white. The atmosphere scatters away part of the blue light. The remaining direct light looks yellowish, and it is more red at sunrise and sunset.")

N.h1("15. Stefan–Boltzmann Law of Radiation")
N.box("def", "Statement", "The rate of emission of radiant energy per unit area, or the power radiated per unit area, of a perfect blackbody is directly proportional to the fourth power of its absolute temperature.")
N.eqs(r"R=\sigma T^4,\qquad \frac{Q}{At}=\sigma T^4")
N.bullets(["σ = Stefan’s constant = <b>5.67 × 10^–8 J m^–2 s^–1 K^–4</b> (W m^–2 K^–4). Dimensions: [L^0M^1T^–3K^–4].", "For an ordinary body of emissivity e: R = eσT^4 and Q = eσAtT^4.", "Stefan found it by experiment in 1879. Boltzmann derived it from thermodynamics five years later."])
N.figure(fig["stefan"], 12.6, "Net loss of heat, and variation of emissive power with temperature")
N.derivation("Net rate of loss of heat", ["A blackbody at T is kept in surroundings at a lower temperature T_0. Energy radiated per unit area per unit time = σT^4. Energy absorbed per unit area per unit time = σT_0^4. So", r"\mathrm{net\;loss}=\sigma T^4-\sigma T_0^4=\sigma(T^4-T_0^4)", "For an ordinary body of area A:", r"\frac{dQ}{dt}=e\sigma A(T^4-T_0^4)", "If T is less than T_0, the body has a net gain eσA(T_0^4 – T^4)."])
N.para("<b>How fast is T^4?</b> If T is doubled, the power becomes 2^4 = 16 times. From 300 K, a rise of only 57 °C doubles the power, because (357/300)^4 ≈ 2.")
N.example("Calculate the energy radiated in one minute by a blackbody of area 200 cm^2 at 127 °C (σ = 5.7 × 10^-8).", ["T = 400 K, A = 2 × 10^–2 m^2, t = 60 s.", "Q = σAtT^4 = 5.7 × 10^–8 × 2 × 10^–2 × 60 × (400)^4"], "1751.04 J")
N.example("A 60 W lamp loses all its energy by radiation. Emissivity 0.5, area of filament 5 × 10^-5 m^2. Find its temperature.", [r"T^4=\frac{dQ/dt}{e\sigma A}=\frac{60}{0.5\times 5.67\times 10^{-8}\times 5\times 10^{-5}}=4.23\times 10^{13}"], "T = 2550 K")
N.example("Compare the rates of loss of heat from a metal sphere at 827 °C and at 427 °C. The surroundings are at 27 °C.", [r"\frac{R_1}{R_2}=\frac{T_1^4-T_0^4}{T_2^4-T_0^4}=\frac{1100^4-300^4}{700^4-300^4}=\frac{14560}{2320}"], "182 : 29 (about 6.3 : 1)")
N.example("A virtual star has surface temperature 3000 K and radiates 25 times the power of the Sun (6000 K). Find its size.", ["P = σ(4πr^2)T^4. So", r"25=\frac{r_{star}^2\,(3000)^4}{r_{Sun}^2\,(6000)^4}\;\;\Rightarrow\;\;\frac{r_{star}^2}{r_{Sun}^2}=25\times 16=400"], "r_{star} = 20 r_{Sun}")

N.h1("16. Textbook Exercise – Answers")
N.para("<b>Q1. Multiple choice questions</b>")
N.tbl([["No.", "Answer", "Reason"], ["i", "(A) only kinetic energy", "no intermolecular forces"], ["ii", "(C) 1/(√2 πnd^2)", "section 3"], ["iii", "(D) increase by 11.11%", "V_2 = V/0.9 = 1.1111V"], ["iv", "(B) 0.04", "1 – 0.72 – 0.24"], ["v", "(B) 16 : 1", "(1600/800)^4 = 2^4"]], [1.4, 5.6, 10])
N.para("<b>Q2 to Q10</b>")
N.qa([("Q2 i) Effect of temperature on mean square speed?", "It increases, because the mean square speed 3RT/M_0 is proportional to T."),
      ("Q2 ii) On what do the degrees of freedom depend?", "On the number of atoms in the molecule, their arrangement (linear or not), whether the molecule is rigid, and the temperature (vibration starts at high temperature)."),
      ("Q2 iii) Ideal gas equation for 7 g of nitrogen.", "n = 7/28 = 1/4. So <b>PV = RT/4</b>."),
      ("Q2 iv) Density of oxygen 1.44 kg/m^3 at 10^5 N/m^2. Find v_{rms}.", "v_{rms} = √(3P/ρ) = √(3 × 10^5/1.44) = <b>456.4 m/s</b>"),
      ("Q3. Why does the temperature rise when a gas is heated?", "The heat supplied increases the kinetic energy of the molecules. Average kinetic energy = (3/2)k_BT, so T increases."),
      ("Q4. Volume reduced at constant temperature.", "The speeds do not change. But the molecules have less distance to travel between the walls, so they hit the walls more often, on a smaller area. So the pressure increases (Boyle’s law): P = (1/3)(N/V)m⟨v^2⟩ ∝ 1/V."),
      ("Q5. When does a real gas obey the ideal gas equation?", "At low pressure and high temperature, well above its liquefaction temperature."),
      ("Q2 v and Q6 to Q10", "Athermanous and diathermanous substances – section 9. Equipartition and specific heats – sections 7, 8. Blackbody – section 10. Stefan’s and Wien’s laws – sections 15, 14. Spectral distribution – section 13. Kirchhoff’s law – section 12.")])
N.para("<b>Numericals</b>")
N.qa([("Q11. Mean square speeds at 30 K and 120 K.", "Mean square speed ∝ T: 30 : 120 = <b>1 : 4</b>"),
      ("Q12. V, T and P in vessel A are twice those in B.", "N = PV/k_BT. N_A/N_B = 2 × 2/2 = <b>2 : 1</b>"),
      ("Q13. Mass of molecules one third, speed doubled.", "P ∝ mv^2: (1/3) × 4 = 4/3. New pressure = <b>(4/3)P</b>"),
      ("Q14. O_2 and SO_2 at STP.", "v ∝ 1/√M_0. Ratio = √(64/32) = <b>√2</b>"),
      ("Q15. When will O_2 have the rms speed of He at STP?", "T/32 = 273/4. T = <b>2184 K</b>"),
      ("Q16. H_2 at 127 °C and O_2 at 27 °C.", "√[(400/2)/(300/32)] = √(64/3) = <b>8 : √3</b>"),
      ("Q17. Kinetic energy of 5 litres of gas at STP.", "E = (3/2)PV = 1.5 × 1.013 × 10^5 × 5 × 10^-3 = <b>759.7 J = 0.7597 × 10^3 J</b>"),
      ("Q18. Oxygen at 127 °C.", ["(i) per kmol: (3/2)RT = 1.5 × 8.31 × 10^3 × 400 = <b>4.986 × 10^6 J</b>", "(ii) per kg: 4.986 × 10^6/32 = <b>1.56 × 10^5 J</b> (the book prints 1.56 × 10^2 J, which is per gram)", "(iii) per molecule: 4.986 × 10^6/(6.02 × 10^26) = <b>8.28 × 10^-21 J</b>"]),
      ("Q19. Blackbody, 100 cm^2, 227 °C, one minute.", "Q = 5.67 × 10^-8 × 10^-2 × 60 × 500^4 = <b>2126.25 J</b>"),
      ("Q20. Hole in a furnace, 20 W, 727 °C.", "A = 20/(5.7 × 10^-8 × 1000^4) = <b>3.5 × 10^-4 m^2</b>"),
      ("Q21. R = 0.5 kcal s^-1 m^-2, 0.02 m^2, 20 s.", "Q = RAt = 0.5 × 0.02 × 20 = <b>0.2 kcal</b>"),
      ("Q22. Blackbodies at 727 °C and 227 °C, enclosure at 27 °C.", ["Rates of emission: (1000/500)^4 = <b>16 : 1</b>", "Rates of loss: (1000^4 – 300^4)/(500^4 – 300^4) = <b>18.23 : 1</b>"]),
      ("Q23. Earth at 280 K.", "λ_{max} = 2.897 × 10^-3/280 = <b>1.035 × 10^-5 m</b>. The curve has the usual shape, but it is very low and its peak is far to the right. This wavelength is in the <b>infrared</b> region (the book’s “microwave” is not correct)."),
      ("Q24. Copper sphere, r = 2.5 cm, at 110 °C in a chamber at 100 °C.", "P = σ4πr^2(383^4 – 373^4) = 5.67 × 10^-8 × 7.854 × 10^-3 × 2.161 × 10^9 = <b>0.962 W</b>. (The question prints σ = 5.76 × 10^-8. The answer 0.962 needs the correct value 5.67 × 10^-8.)"),
      ("Q25. T for λ_{max} = 700 nm, 3 cm and 3 m.", "T = b/λ_{max}: <b>4138 K, 0.0966 K, 0.966 × 10^-3 K</b>")])

N.h1("17. Quick Revision")
N.tbl([["Topic", "Formula"], ["Gas equation", "PV = nRT = Nk_BT; R = N_Ak_B"], ["Mean free path", "λ = 1/[√2 πd^2(N/V)] = k_BT/(√2 πd^2P)"], ["Pressure", "P = (1/3)(N/V)m⟨v^2⟩ = (1/3)ρ⟨v^2⟩"], ["rms speed", "√(3RT/M_0) = √(3k_BT/m) = √(3P/ρ)"], ["Energy", "per molecule (3/2)k_BT; total E = (3/2)PV"], ["Equipartition", "½k_BT for each quadratic term"], ["Specific heats", "C_P – C_V = R; γ = 5/3, 7/5, 9/7, (4 + f)/(3 + f)"], ["Radiation", "a + r + t_r = 1; e = R/R_B; a = e"], ["Wien", "λ_{max}T = b = 2.897 × 10^–3 m K"], ["Stefan–Boltzmann", "Q = eσAtT^4; net rate = eσA(T^4 – T_0^4)"]], [4.6, 12.4])
N.box("exam", "CET / NEET / JEE corner", ["v_p : v_{av} : v_{rms} = √2 : √(8/π) : √3 = 1 : 1.128 : 1.225.", "For F degrees of freedom: C_V = (F/2)R and γ = 1 + 2/F.", "Mixture of gases: C_V = (n_1C_{V1} + n_2C_{V2})/(n_1 + n_2).", "Power of a star or sphere: P ∝ r^2T^4. Rate of cooling dT/dt = eσA(T^4 – T_0^4)/(mc).", "Small temperature difference: T^4 – T_0^4 ≈ 4T_0^3(T – T_0), which gives Newton’s law of cooling.", "Frequency at the peak is directly proportional to T."])

N.h1("18. Practice MCQs"); N.n = 0
N.mcqs([("A real gas behaves like an ideal gas at", ["low pressure and high temperature", "high pressure and low temperature", "low pressure and low temperature", "high pressure and high temperature"], "a"),
        ("If the diameter of the molecules is doubled, the mean free path becomes", ["2 times", "half", "one fourth", "4 times"], "c"),
        ("The rms speed of a gas at 27 °C is v. At 927 °C it will be", ["v/2", "v", "2v", "4v"], "c"),
        ("At the same temperature H_2 and O_2 molecules have the same", ["rms speed", "average kinetic energy", "momentum", "mass"], "b"),
        ("The number of degrees of freedom of a rigid diatomic molecule is", ["3", "5", "6", "7"], "b"),
        ("For a monatomic gas C_P/C_V is", ["1.29", "1.40", "1.67", "1.33"], "c"),
        ("C_P – C_V for one mole of an ideal gas is", ["R", "R/2", "2R", "zero"], "a"),
        ("Which of these is a diathermanous substance?", ["water", "iron", "wood", "quartz"], "d"),
        ("For a perfect blackbody the coefficient of absorption is", ["0", "0.5", "0.97", "1"], "d"),
        ("Kirchhoff’s law states that", ["a = r", "a = e", "e = r", "a + e = 1"], "b"),
        ("If the temperature of a blackbody is doubled, λ_{max} becomes", ["double", "half", "16 times", "one fourth"], "b"),
        ("The temperature of a blackbody is raised from 27 °C to 327 °C. The power radiated becomes", ["2 times", "4 times", "8 times", "16 times"], "d")])
N.answer_key()
finish(N, "P12_Ch03_Kinetic_Theory_of_Gases_and_Radiation", "Kinetic Theory of Gases and Radiation – Notes", ["Boyle", "Charles", "Gay-Lussac", "Avogadro", "Boltzmann constant", "Equation of state", "macroscopic", "microscopic", "Ideal gas", "Real gas", "elastic", "Mean free path", "cross-section", "Brownian", "metal coating", "symmetry", "Root Mean Square", "Speed of sound", "Maxwell", "Kinetic Interpretation", "Equipartition", "Degrees of freedom", "translational", "rotational", "Vibration", "Monatomic", "Diatomic", "Polyatomic", "Mayer", "mechanical equivalent", "Thermal radiation", "absorptive power", "reflectance", "transmittance", "Diathermanous", "Athermanous", "blackbody", "Lamp black", "Ferry", "conical projection", "Cavity radiation", "Prevost", "Emissive power", "emissivity", "Kirchhoff", "Lummer", "Rayleigh", "Planck", "quanta", "Wien’s constant", "white dwarfs", "Stefan", "Net rate of loss", "thermos"])
