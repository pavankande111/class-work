"""Gurukul NOTES – Physics XII, Ch 4 Thermodynamics."""
import tempfile, math
from pn import *
import np12_04_figs as F
T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- verification ----------------
near = lambda a, b, r=0.005: abs(a - b) <= r * abs(b)
R, ln = 8.31, math.log
W3 = 1.01e5 * (1.671 - 1e-3); assert near(W3, 1.687e5) and near(2256 - 168.7, 2087.3)
assert -125 - (-104) == -21 and near(.5 * R * 300 * ln(3), 1369) and near(1.01e5 * .5, 5.05e4)
assert near(R * 300 / 1e6, 24.9e-4) and near(1e6 * 24.93e-4, 2493)
pf = 1.01e5 * 15**1.4; Wad = (pf * 1e-3 / 15 - 101) / (1 - 1.4); assert near(pf, 44.8e5) and near(Wad, -494) and near(300 * 15**.4, 886, .001) and near(101 * ln(1 / 15), -273.5) and near(15 * 1.01e5, 15.15e5)
assert 5000 * 10 * 1000 == 5e7 and 2000 * 350 / 500 == 1400 and near(600 / 2000, .3) and near(1 - 400 / 800, .5)
assert near(400 - 506.65, -106.65) and near(1.0133e5 * 5e-3, 506.65); assert 1000 * .25 - 273 == -23 and 250 / 50 == 5 and near(2**2.5, 5.66) and near(math.pi * 2e-3 * 5e5, 3141.6) and near(25 * math.pi * 1000, 7.85e4) and near(6e5 * 4e-3, 2400) and near(2e5 * 4e-3, 800)
assert near(1000 * 334e3 / 86400, 3870, .005)

N = PNotes("PHYSICS – XII", "Ch4", class_label="12")
N.title("Chapter 4 : Thermodynamics", "Complete notes for HSC Board (Std XII)  •  with CET / NEET / JEE points")
N.box("key", "Chapter at a glance", ["<b>Zeroth law</b> gives the idea of temperature. <b>First law</b> (Q = ΔU + W) is conservation of energy. <b>Second law</b> tells in which direction heat flows and why no engine is 100% efficient.", "We study five processes on p–V diagrams, and then the machines that use them: heat engine, refrigerator, air conditioner, heat pump, Carnot and Stirling cycles."])

N.h1("1. What is Thermodynamics?")
N.para("In 1798 Benjamin Thomson was boring cannons. He saw that the metal became very hot and boiled the cooling water, as long as the boring went on. So heat was not a fluid stored in the metal. It was coming from the <b>mechanical work</b>. This was the beginning of the study of the relation between heat and work.")
N.box("def", "Thermodynamics", "The branch of physics that deals with the concepts of heat and temperature, and the inter-conversion of heat and other forms of energy.")
N.para("Kinetic theory looks at single molecules (microscopic). Thermodynamics looks at the system as a whole, using quantities that can be measured: p, V, T, internal energy U, heat Q and work W.")

N.h1("2. Thermal Equilibrium and the Zeroth Law")
N.para("Keep a hot body in contact with a cold body. Heat flows from hot to cold till both have the same temperature. Then there is no net flow of heat. They are now in <b>thermal equilibrium</b>. Two systems separated by an insulating wall do not affect each other, even if their temperatures are different.")
N.box("def", "Zeroth law of thermodynamics", "If two systems are each in thermal equilibrium with a third system, they are also in thermal equilibrium with each other.")
N.figure(fig["zeroth"], 14.2, "Zeroth law, and its use in a thermometer")
N.bullets(["If A is in thermal equilibrium with B, and A is in thermal equilibrium with C, then B and C are in thermal equilibrium.", "So all bodies in thermal equilibrium have one property in common. We call it <b>temperature</b>.", "<b>Thermometer:</b> C is the thermometer. If it shows the same reading in A and in B, then A and B are at the same temperature, even if A and B never touch each other. Measurement of temperature is called <b>thermometry</b>."])
N.box("act", "Can you tell?", ["<b>Why is it called the zeroth law?</b> It was stated after the first and second laws, but it is more basic. So it was given the number zero.", "<b>A steel almirah and a wooden table in the same room: are they at the same temperature?</b> Yes, both are at room temperature. Steel only feels colder because it conducts heat away from the hand faster.", "<b>Why must a thermometer be kept in contact for some time?</b> It must come to thermal equilibrium with the body."])

N.h1("3. Internal Energy")
N.box("def", "Internal energy (U)", "The energy associated with the random, disordered motion of the molecules of a system. It is the sum of the kinetic and potential energies of all its molecules.")
N.bullets(["It is different from the ordered energy of a moving object. A glass of water at rest on a table has no kinetic energy as a whole, but its molecules are moving at random, so it has internal energy.", "For an <b>ideal gas</b> there is no force between molecules, so U is only kinetic and depends <b>only on temperature</b>.", "Internal energy depends on the state of the system, not on how it reached that state."])
N.tbl([["Gas", "Internal energy per molecule", "Per mole"], ["Monatomic (argon)", "(3/2)k_BT (translation only)", "(3/2)RT"], ["Diatomic (oxygen)", "(5/2)k_BT (translation and rotation)", "(5/2)RT"]], [5, 7, 5])

N.h1("4. System, Surroundings and Process")
N.figure(fig["system"], 14.6, "A thermodynamic system and the three types of systems")
N.bullets(["<b>System:</b> a collection of objects that we choose to study as one unit.", "<b>Environment (surroundings):</b> everything outside the system that can exchange energy with it.", "<b>Boundary:</b> the real or imaginary surface that separates the two."])
N.tbl([["Type", "Energy exchange", "Matter exchange", "Example"], ["Open system", "yes", "yes", "water boiling in an open kettle"], ["Closed system", "yes", "no", "gas in a cylinder with a piston; closed boiler"], ["Isolated system", "no", "no", "ideal thermos flask"]], [3.6, 3.6, 3.6, 6.2])
N.box("def", "Thermodynamic process", "A process in which the state of a system changes (p, V or T changes), with exchange of heat or work with the environment.")

N.h1("5. Heat and Work: Two Ways to Change Internal Energy")
N.box("def", "Heat", "Energy that is transferred between two systems, or between a system and its environment, because of a temperature difference between them.")
N.para("Let T_S be the temperature of the system and T_E that of the environment.")
N.figure(fig["heatflow"], 14.4, "Direction of flow of heat decides the sign of Q")
N.box("remember", "Correction", "In the text of this section the book interchanges the two cases. The figures in the book are right: when T_S < T_E the system <b>gains</b> energy (Q is positive).")
N.para("The internal energy of the gas in a cylinder can be increased in two different ways:")
N.figure(fig["twoways"], 14.2, "Raising the temperature by heating, or by doing work")
N.numbered(["<b>By heating:</b> keep the cylinder on a burner. Energy goes in because the burner is hotter.", "<b>By doing work:</b> push the piston in quickly. The molecules bounce back faster from the moving piston. The temperature rises with no heat supplied. (A cycle pump becomes hot in the same way.)"])
N.para("Seeing only the final hot gas, we cannot tell which way was used. <b>So “heat” and “work” are not stored in a body. They are only ways of transferring energy. What is stored is internal energy.</b> Joule showed that they are equivalent: W = JH, with J = 4.186 J/cal.")
N.box("key", "Sign convention used in this chapter", ["Heat given <b>to</b> the system: Q positive. Heat given out <b>by</b> the system: Q negative.", "Work done <b>by</b> the system (expansion): W positive. Work done <b>on</b> the system (compression): W negative.", "In chemistry the sign of W is the opposite. Do not mix them."])

N.h1("6. Work Done by a Gas")
N.figure(fig["work"], 14.6, "Molecules and a moving piston; work in a small displacement")
N.para("Molecules pressing on the piston push it out. If the piston moves out, a molecule returns with less speed: the gas loses energy, it has done <b>positive</b> work. If the piston is pushed in, a molecule returns with more speed: the gas gains energy and the work done by the gas is <b>negative</b>.")
N.derivation("W = ∫p dV", ["Let A be the area of the piston and p the pressure of the gas. Force on the piston:", r"F=pA\,", "Let it move out by a very small distance dx. Then dV = A dx and", r"dW=F\,dx=pA\,dx=p\,dV", "For a change of volume from V_i to V_f:", r"W=\int_{V_i}^{V_f}p\,dV", "If the pressure is constant it comes out of the integral:", r"W=p\,(V_f-V_i)=p\,\Delta V"])

N.h1("7. First Law of Thermodynamics")
N.box("def", "First law", "The change in the internal energy of a system is the heat supplied to the system minus the work done by the system on its surroundings:  ΔU = Q – W,  or  <b>Q = ΔU + W</b>.")
N.para("In simple words: the heat you give is shared in two parts. One part stays inside as internal energy, the other part goes out as work. It is the law of <b>conservation of energy</b> applied to a system that exchanges heat. For very small changes, dQ = dU + dW = dU + p dV.")
N.figure(fig["firstlaw"], 14.6, "Energy account of a system in three cases")
N.tbl([["Case", "Q", "W", "ΔU = Q – W", "Result"], ["(a)", "+200 J", "+100 J", "+100 J", "more heat in than work out: U and T rise"], ["(b)", "–200 J", "–100 J", "–100 J", "more heat lost than work received: U falls"], ["(c)", "+200 J", "+200 J", "0", "all heat becomes work: U same"]], [1.8, 2.4, 2.4, 3.4, 7])
N.bullets(["Q and W separately depend on the path. But Q – W = ΔU does not. It depends only on the initial and final states.", "<b>Pressure cooker:</b> the volume is fixed, so W = 0 and all the heat increases the internal energy of water and steam. Pressure and boiling point rise and food cooks faster. When the whistle lifts, steam comes out and does work."])
N.example("A gas is expanded to double its initial volume at a constant pressure of one atmosphere. How much work is done? (p = 1.01 × 10^5 Pa, take V_f – V_i = 0.5 m^3)", [r"W=p\,(V_f-V_i)=1.01\times 10^5\times 0.5=5.05\times 10^4\;\mathrm{J}", "The volume increases, so work is done <b>by</b> the gas and it is positive. (The book prints 0.505 × 10^5 = 5.05 × 10^5. The correct power is 10^4.)"], "5.05 × 10^4 J")
N.example("1.0 kg of water is boiled at 100 °C and 1.01 × 10^5 Pa into steam. The volume changes from 1.0 × 10^-3 m^3 to 1.671 m^3. L = 2256 kJ/kg. Find (a) Q, (b) W, (c) ΔU.", [r"Q=mL=1.0\times 2256=2256\;\mathrm{kJ}", r"W=p\,\Delta V=1.01\times 10^5\times(1.671-0.001)=1.69\times 10^5\;\mathrm{J}=169\;\mathrm{kJ}", r"\Delta U=Q-W=2256-169=2087\;\mathrm{kJ}", "Only about 7% of the heat is used to push back the air. The rest separates the molecules (increases their potential energy). The temperature does not change. (The book takes 2265 by mistake and gets 2096 kJ.)"], "Q = 2256 kJ, W = 169 kJ, ΔU = 2087 kJ")
N.example("104 kJ of work is done on a gas. It releases 125 kJ of heat. Find the change in internal energy.", ["Work is done on the gas: W = –104 kJ. Heat is released: Q = –125 kJ.", r"\Delta U=Q-W=-125-(-104)=-21\;\mathrm{kJ}", "The gas loses more energy as heat than it gets as work, so its internal energy <b>decreases</b> by 21 kJ. (The book writes only the magnitude, 21 kJ. In the board exam show the sign.)"], "ΔU = –21 kJ")

N.h1("8. Thermodynamic State and State Variables")
N.box("def", "State variables", "Properties that describe the state of a system, such as pressure p, volume V, temperature T, internal energy U and mass m. Their values depend only on the state, not on the path.")
N.tbl([["", "Intensive variable", "Extensive variable"], ["Meaning", "does not depend on the size of the system", "depends on the size (amount) of the system"], ["If the system is cut into two equal halves", "same in each half", "half in each half"], ["Examples", "p, T, density", "V, U, mass"]], [4.6, 6.2, 6.2])
N.box("remember", "Heat and work are not state variables", "We cannot say “this gas has 100 J of heat” or “100 J of work”. Q and W are path functions.")
N.h2("Thermodynamic equilibrium")
N.para("A system is in thermodynamic equilibrium when its p, V and T do not change with time. For this it needs all three:")
N.bullets(["<b>Mechanical equilibrium:</b> no unbalanced force, so the pressure is the same everywhere.", "<b>Chemical equilibrium:</b> no chemical reaction and no movement of a substance from one part to another.", "<b>Thermal equilibrium:</b> the same temperature everywhere."])
N.figure(fig["noneq"], 10.6, "A punctured ball is not in equilibrium: p and T have no single value")
N.h2("Equation of state")
N.para("The relation between the state variables of a system is called its <b>equation of state</b>. For an ideal gas, pV = nRT. If any two of p, V, T are known, the third is fixed. So one point on a p–V graph gives the complete state of a fixed mass of gas.")
N.h2("p–V diagram (indicator diagram)")
N.figure(fig["areas"], 14.8, "Area under a p–V curve is the work done")
N.bullets(["Each <b>point</b> on the diagram is an equilibrium state. A <b>curve</b> is a process.", "<b>Area under the curve = ∫p dV = work.</b> Arrow to the right (expansion): W positive. Arrow to the left (compression): W negative."])

N.h1("9. Work and Heat Depend on the Path")
N.para("A process which takes place infinitesimally slowly, so that the system is always in thermodynamic equilibrium, is called a <b>quasi-static process</b>. Only such a process can be drawn as a line on the p–V diagram. The series of intermediate states is called the <b>path</b>.")
N.figure(fig["paths"], 15, "Three paths from A to B. The shaded areas (work) are different")
N.tbl([["Path", "What happens", "Work"], ["1 (A → B)", "p and V change together", "area under the curve"], ["2 (A → C → B)", "first expand at p_i, then cool at constant V", "p_i(V_f – V_i): largest"], ["3 (A → D → B)", "first cool at constant V, then expand at p_f", "p_f(V_f – V_i): smallest"]], [4, 8, 5])
N.para("The initial and final states are the same, so ΔU is the same for all three. As W is different, <b>Q = ΔU + W is also different</b>. Heat also depends on the path. Another proof:")
N.figure(fig["free"], 14, "Same change of volume, one with heat and one without heat")
N.bullets(["<b>(a) Slow isothermal expansion:</b> the gas pushes the piston and does work. The burner supplies the same amount of heat. Q > 0.", "<b>(b) Free expansion:</b> the vessel is insulated. The partition between gas X and vacuum Y is broken and the gas fills the whole vessel. There is no piston to push. Q = 0, W = 0, so ΔU = 0 and the temperature of an ideal gas does not change.", "The initial and final states are the same in both, but the heat is different."])

N.h1("10. Reversible and Irreversible Processes")
N.figure(fig["revirr"], 11.6, "Reversible and irreversible processes on a p–V diagram")
N.box("def", "Reversible process", "A process that can be retraced exactly in the opposite direction, so that the system passes through the same states and there is no net change in the system or in the surroundings.")
N.tbl([["Reversible", "Irreversible"], ["Follows the same path back", "Cannot come back along the same path"], ["Very slow (quasi-static), always in equilibrium", "Fast, passes through non-equilibrium states"], ["No loss of energy by friction", "Some energy is lost as heat"], ["Ideal. Melting of ice or slow expansion comes close", "All natural processes: free expansion, heat flow, diffusion, burst tyre"]], [8.5, 8.5])
N.box("act", "Try this", "Rub your palms together. They become warm: work has changed to heat. Now rub them in the opposite direction. They do not become cool! Work changes fully to heat easily, but the process does not reverse.")
N.bullets(["<b>Causes of irreversibility:</b> (i) processes such as free expansion or an explosive reaction take the system to non-equilibrium states; (ii) dissipative forces such as friction, viscosity, electrical resistance and inelasticity (hysteresis).", "<b>Why study reversible processes?</b> A reversible engine has the greatest possible efficiency. It is the ideal with which real engines are compared."])
N.box("key", "Assumptions while studying the processes", ["The system is an ideal gas of fixed mass, so pV = nRT.", "Each process is quasi-static and reversible (except free expansion).", "First law holds: Q = ΔU + W, and ΔU = nC_VΔT <b>for every process</b> of an ideal gas, because U depends on T only."])

N.h1("11. The Four Basic Processes")
N.figure(fig["four"], 15, "p–V diagrams of the four basic processes")
N.h2("(a) Isothermal process (T constant)")
N.para("The gas is kept in a conducting vessel in contact with a large reservoir and changed very <b>slowly</b>, so that heat can flow and keep the temperature constant. Example: melting of ice, very slow expansion.")
N.derivation("Work in an isothermal process", ["Equation: pV = constant (Boyle’s law), p_iV_i = p_fV_f. As T is constant, ΔU = 0.", r"W=\int_{V_i}^{V_f}p\,dV\qquad\mathrm{with}\qquad p=\frac{nRT}{V}", r"W=nRT\int_{V_i}^{V_f}\frac{dV}{V}=nRT\ln\frac{V_f}{V_i}=2.303\,nRT\log_{10}\frac{V_f}{V_i}", r"W=nRT\ln\frac{p_i}{p_f},\qquad Q=\Delta U+W=W", "All the heat supplied is converted into work. (Do not use W = pΔV here, because p is not constant.)"])
N.example("0.5 mole of a gas at 300 K expands isothermally from 2.0 L to 6.0 L. Find the work done by the gas and the heat supplied. (R = 8.31 J mol^-1 K^-1)", [r"W=nRT\ln\frac{V_f}{V_i}=0.5\times 8.31\times 300\times\ln 3=1.369\times 10^3\;\mathrm{J}", "Q = W because ΔU = 0. Positive W means the gas expands and does work. Positive Q means heat is absorbed by the gas."], "W = Q = 1.369 kJ")
N.h2("(b) Isobaric process (p constant)")
N.para("Example: heating water in an open vessel, or heating a gas under a freely moving piston. V ∝ T.")
N.eqs(r"W=p\,(V_f-V_i)=nR\,(T_f-T_i)", r"\Delta U=nC_V\Delta T,\qquad Q=\Delta U+W=n(C_V+R)\Delta T=nC_p\Delta T")
N.para("Some heat raises the temperature and some does work. For a monatomic gas the ratio is ΔU : W : Q = 3 : 2 : 5; for a diatomic gas it is 5 : 2 : 7.")
N.example("One mole of an ideal gas is at 1.0 MPa and 27 °C in a cylinder with a frictionless, massless piston. It expands isobarically till its volume is doubled. Find the work done.", [r"V_i=\frac{nRT_i}{p}=\frac{8.31\times 300}{1.0\times 10^6}=24.9\times 10^{-4}\;\mathrm{m^3}", r"W=p\,(2V_i-V_i)=pV_i=10^6\times 24.9\times 10^{-4}=2.49\times 10^3\;\mathrm{J}", "(The book uses W = 2pV_i and gets 4.9 kJ. But V_f – V_i = V_i, so the correct value is half of it.)"], "2.49 kJ")
N.h2("(c) Isochoric process (V constant)")
N.para("Example: heating a gas in a closed rigid vessel. p ∝ T. As ΔV = 0,")
N.eqs(r"W=0,\qquad Q=\Delta U=nC_V\Delta T")
N.para("All the heat supplied goes to raise the internal energy.")
N.h2("(d) Adiabatic process (Q = 0)")
N.para("No heat enters or leaves. The vessel is insulated, or the change is so <b>quick</b> that there is no time for heat to flow. Examples: bursting of a tyre, compression in a diesel engine, propagation of sound.")
N.eqs(r"pV^{\gamma}=\mathrm{constant},\qquad TV^{\gamma-1}=\mathrm{constant},\qquad \gamma=\frac{C_p}{C_V}")
N.para("γ = 5/3 for a monatomic gas, 7/5 for a diatomic gas and 4/3 for a polyatomic gas.")
N.derivation("Work in an adiabatic process", ["Let pV^γ = C, so p = CV^{–γ}.", r"W=\int_{V_i}^{V_f}\frac{C\,dV}{V^{\gamma}}=\frac{C}{1-\gamma}\left[V^{1-\gamma}\right]_{V_i}^{V_f}=\frac{1}{1-\gamma}\left(\frac{C}{V_f^{\gamma-1}}-\frac{C}{V_i^{\gamma-1}}\right)", "But C = p_iV_i^γ = p_fV_f^γ. Therefore", r"W=\frac{p_fV_f-p_iV_i}{1-\gamma}=\frac{nR\,(T_i-T_f)}{\gamma-1}", "From the first law with Q = 0:", r"\Delta U=-W"])
N.bullets(["<b>Adiabatic expansion:</b> W > 0, so U falls and the gas <b>cools</b> (T_f < T_i).", "<b>Adiabatic compression:</b> W < 0, so U rises and the gas becomes <b>hot</b>."])
N.figure(fig["compare"], 13.6, "Adiabatic curve is steeper than isothermal curve")
N.derivation("Why is the adiabatic curve steeper?", ["Isothermal: pV = constant. Differentiating, p dV + V dp = 0:", r"\left(\frac{dp}{dV}\right)_{iso}=-\frac{p}{V}", "Adiabatic: pV^γ = constant. Differentiating, γp dV + V dp = 0:", r"\left(\frac{dp}{dV}\right)_{adi}=-\gamma\frac{p}{V}", "As γ > 1, the adiabatic slope is γ times more. Reason: in adiabatic expansion the pressure falls because the volume increases <b>and</b> because the temperature falls."])
N.box("act", "Use your brain power: How do clouds form at high altitude?", "Warm moist air rises. The pressure is lower at height, so the air expands quickly. The expansion is adiabatic, so the air cools. When it cools below the dew point, the water vapour condenses into tiny droplets, and a cloud is formed.")
N.example("1.0 L of an ideal gas at 1.01 × 10^5 Pa and 27 °C is adiabatically compressed to 1/15 of its volume. γ = 1.4. Find (a) final pressure, (b) work done, (c) final temperature. (d) What if the process were isothermal?", [r"p_f=p_i\left(\frac{V_i}{V_f}\right)^{\gamma}=1.01\times 10^5\times 15^{1.4}=44.8\times 10^5\;\mathrm{Pa}\;\;(\mathrm{about\;45\;atm})", r"W=\frac{p_fV_f-p_iV_i}{1-\gamma}=\frac{(44.8\times 10^5)(10^{-3}/15)-(1.01\times 10^5)(10^{-3})}{1-1.4}=-494\;\mathrm{J}", r"T_f=T_i\left(\frac{V_i}{V_f}\right)^{\gamma-1}=300\times 15^{0.4}=886\;\mathrm{K}=613\;^{\circ}\mathrm{C}", "(d) Isothermal: T_f = 300 K, p_f = 15 × 1.01 × 10^5 = 15.2 × 10^5 Pa, and", r"W=p_iV_i\ln\frac{V_f}{V_i}=101\times\ln\frac{1}{15}=-273.5\;\mathrm{J}", "So <b>more</b> work is needed for adiabatic compression than for isothermal compression. This agrees with the steeper curve. (The book prints –2726 J for the isothermal case, which is ten times too large.)"], "44.8 × 10^5 Pa; –494 J; 886 K")
N.h2("Comparison table")
N.tbl([["Process", "Constant", "W", "ΔU", "Q"], ["Isothermal", "T, pV", "nRT ln(V_f/V_i)", "0", "W"], ["Isobaric", "p, V/T", "pΔV = nRΔT", "nC_VΔT", "nC_pΔT"], ["Isochoric", "V, p/T", "0", "nC_VΔT", "nC_VΔT"], ["Adiabatic", "pV^γ", "nR(T_i – T_f)/(γ – 1)", "–W", "0"], ["Free expansion", "T (ideal gas)", "0", "0", "0"], ["Cyclic", "–", "area of loop", "0", "W"]], [3.2, 2.8, 4.8, 3.1, 3.1])

N.h1("12. Cyclic Process and Free Expansion")
N.box("def", "Cyclic process", "A process in which the system returns to its initial state after a series of changes.")
N.figure(fig["cyclic"], 14.2, "Cyclic processes. The sense of the arrow decides the sign of work")
N.bullets(["The initial and final states are the same, so ΔU = 0 and <b>Q = W</b>.", "Work in the whole cycle = area under the upper curve minus area under the lower curve = <b>area enclosed by the loop</b>.", "<b>Clockwise</b> loop: W positive (heat engine). <b>Anticlockwise</b> loop: W negative (refrigerator)."])
N.example("The total work done in the cyclic process of figure (a) above is –1000 J. (a) What does the negative sign mean? (b) What are ΔU and Q? (c) What happens when the direction is reversed?", ["(a) The gas expands from A to B along the lower path 1 (small positive work) and is compressed from B to A along the upper path 2 (large negative work). The net work is negative, so work is done <b>on</b> the gas.", "(b) For a cycle ΔU = 0, so Q = W = –1000 J. The gas gives out 1000 J of heat.", "(c) The cycle becomes clockwise. W = +1000 J and Q = +1000 J: it works as an engine.", "(In the book the path numbers are interchanged in this solution. With its labels the net work would come out positive.)"])
N.example("An engine works at 5000 RPM and does 1000 J of work in one cycle. Find the work done in 10 minutes. (one cycle per revolution)", ["Number of cycles = 5000 × 10 = 50000. W = 50000 × 1000 J"], "5 × 10^7 J")
N.para("<b>Free expansion:</b> the sudden bursting of a balloon or tyre is an adiabatic expansion against no piston. Q = W = ΔU = 0. It is quick and passes through non-equilibrium states, so only its first and last points can be shown on a p–V diagram, not the path.")
N.example("A cyclic process ABCA of an ideal gas is shown on a V–T diagram. How will it look on a p–V diagram?", ["<b>A → B:</b> the line, when produced, passes through the origin, so V ∝ T and p is constant: isobaric expansion.", "<b>B → C:</b> V is constant and T falls, so p falls: isochoric cooling (vertical line down).", "<b>C → A:</b> T is constant and V decreases: isothermal compression (curve pV = constant)."])
N.figure(fig["vtex"], 11, "The same cycle on a V–T and a p–V diagram")

N.h1("13. Heat Engines")
N.box("def", "Heat engine", "A device that transforms heat partly into work or mechanical energy, by taking a working substance through a cyclic process.")
N.para("<b>Parts of a heat engine:</b>")
N.bullets(["<b>Working substance:</b> takes in heat, does work and gives out heat. Example: a mixture of petrol vapour and air, or steam.", "<b>Hot reservoir (source)</b> at high temperature T_H, and <b>cold reservoir (sink)</b> at low temperature T_C. A reservoir is so large that its temperature does not change.", "<b>Cylinder and piston:</b> convert the energy of the gas into motion, which a crankshaft changes into rotation."])
N.tbl([["External combustion engine", "Internal combustion engine"], ["Fuel burns outside the cylinder", "Fuel burns inside the cylinder"], ["Steam engine, Stirling engine", "Petrol engine, diesel engine"]], [8.5, 8.5])
N.figure(fig["engine"], 14.6, "Energy flow and p–V diagram of a heat engine")
N.numbered(["The working substance absorbs heat Q_H from the hot reservoir.", "Part of it is converted into work W.", "The remaining heat Q_C is rejected to the cold reservoir. The cycle then repeats."])
N.derivation("Thermal efficiency of a heat engine", ["After one full cycle ΔU = 0, so the net heat = the net work. Q_H is positive and Q_C is negative:", r"W=Q_H+Q_C=|Q_H|-|Q_C|\,", "Efficiency = (what we get)/(what we pay) = work output / heat input:", r"\eta=\frac{W}{Q_H}=1-\frac{|Q_C|}{|Q_H|}", "Some heat is always rejected, so η is always less than 1 (100%)."])
N.para("<b>p–V diagram:</b> A→B is heating at constant volume (fuel burns). B→C is expansion: the gas does work (power stroke). C→D is cooling at constant volume (exhaust). D→A is compression: work is done on the gas. The loop is clockwise and its area is the net work in one cycle.")

N.h1("14. Refrigerator, Air Conditioner and Heat Pump")
N.para("Heat cannot flow by itself from a cold body to a hot body. It can be forced by doing work. A refrigerator, an air conditioner and a heat pump do this. They are <b>heat engines working in the reverse direction</b>. The working substance is a <b>refrigerant</b>, a fluid that evaporates and condenses easily (such as a fluorinated hydrocarbon).")
N.box("def", "Refrigeration", "The process of cooling a space or substance and keeping its temperature below the surrounding temperature. It is artificial cooling.")
N.figure(fig["fridge"], 14.2, "Schematic diagram of a refrigerator")
N.numbered(["<b>Expansion valve:</b> the liquid refrigerant passes through a narrow opening into a low pressure region. It evaporates partly and cools (almost adiabatic expansion).", "<b>Evaporator (cooling coil, inside):</b> the cold fluid absorbs heat Q_C from the food and evaporates at constant pressure.", "<b>Compressor:</b> the vapour is compressed adiabatically. It becomes hot. This is where the electrical work W is done.", "<b>Condenser (coil at the back):</b> the hot vapour gives heat Q_H to the room and condenses at constant pressure. So the air behind a refrigerator is warm."])
N.figure(fig["fridgeflow"], 14.6, "Energy flow of a refrigerator; air conditioner and heat pump")
N.derivation("Coefficient of performance (CoP)", ["For one cycle ΔU = 0. Energy entering = energy leaving:", r"|Q_H|=|Q_C|+|W|\,", "A good refrigerator removes much heat for little work:", r"K=\frac{|Q_C|}{|W|}=\frac{|Q_C|}{|Q_H|-|Q_C|}", "K has no unit. Unlike efficiency it can be more than 1. For a household refrigerator K ≈ 5."])
N.tbl([["", "Refrigerator", "Air conditioner", "Heat pump"], ["Cold side", "inside the box", "the room", "outside air"], ["Hot side", "the room", "outside air", "the room"], ["Purpose", "cool the food", "cool the room", "warm the building"], ["Capacity / K", "in litres; K ≈ 5", "in tonne; K = 2.5 to 3.0", "–"]], [3.2, 4.3, 5, 4.5])
N.para("<b>For an air conditioner</b> we use the rate of heat removal, called the heat current H = Q_C/t, and the power P = W/t:")
N.eqs(r"K=\frac{Q_C}{W}=\frac{H\,t}{P\,t}=\frac{H}{P}")
N.box("act", "Do you know?", ["<b>Why is the capacity of an AC given in tonne?</b> Before ACs, rooms were cooled with blocks of ice. A 1 tonne machine removes in 24 hours the same heat that melts about 1 tonne of ice (a rate of about 3.5 kW).", "<b>Capacity of a refrigerator</b> in litres is the volume available inside it.", "<b>Can we cool a room by keeping the refrigerator door open?</b> No. Q_H given to the room is more than Q_C taken from it, so the room becomes warmer."])

N.h1("15. Second Law of Thermodynamics")
N.h2("Why is the first law not enough?")
N.para("The first law only says that energy is conserved. It does not tell the <b>direction</b> of a process or the <b>limit</b> of conversion. A cup of tea never becomes hotter by taking heat from the cool room, though the first law would allow it.")
N.figure(fig["limits"], 12, "Limit on energy conversion: falling body and heat engine")
N.para("<b>Analogy:</b> a body at height h which falls only to height h/2 can give only half of its potential energy. To get all of it, it must fall to the ground. In the same way, an engine working between 800 K and 400 K can convert at most 1 – 400/800 = 50% of the heat. For 100% the sink must be at absolute zero (0 K), which is impossible.")
N.box("def", "Second law – engine statement (Kelvin–Planck)", "It is impossible for a system to go through a cycle in which it absorbs heat from a reservoir at one temperature, converts it <b>completely</b> into work and ends in the same state in which it began.")
N.box("def", "Second law – refrigerator statement (Clausius)", "It is impossible for any process to have as its <b>sole</b> result the transfer of heat from a colder body to a hotter body.")
N.figure(fig["second"], 15, "The perfect engine and the perfect refrigerator are not possible")
N.bullets(["<b>In short:</b> no perfect engine (Q_C cannot be zero), and no perfect refrigerator (W cannot be zero).", "The two statements are equivalent. If one were false, the other would also be false.", "Radiation goes from a cold body to a hot body also, but the <b>net</b> transfer is always from hot to cold."])

N.h1("16. Carnot Cycle and Carnot Engine")
N.para("What is the greatest efficiency possible between two temperatures? In 1824 the French engineer Sadi Carnot answered this with an ideal, completely reversible engine. In it (i) heat is exchanged only at the constant temperatures T_H and T_C (isothermal processes), and (ii) between them the temperature changes without any exchange of heat (adiabatic processes).")
N.figure(fig["carnot"], 12.8, "Carnot cycle on a p–V diagram")
N.figure(fig["steps"], 14.6, "The four steps of the Carnot engine")
N.tbl([["Step", "Process", "Heat", "Temperature"], ["A → B", "isothermal expansion V_1 → V_2", "Q_H absorbed", "T_H"], ["B → C", "adiabatic expansion V_2 → V_3", "0", "falls from T_H to T_C"], ["C → D", "isothermal compression V_3 → V_4", "Q_C rejected", "T_C"], ["D → A", "adiabatic <b>compression</b> V_4 → V_1", "0", "rises from T_C to T_H"]], [2.4, 6.6, 3.6, 4.4])
N.derivation("Efficiency of a Carnot engine", ["Isothermal steps:", r"|Q_H|=nRT_H\ln\frac{V_2}{V_1},\qquad |Q_C|=nRT_C\ln\frac{V_3}{V_4}", r"\frac{|Q_C|}{|Q_H|}=\frac{T_C}{T_H}\cdot\frac{\ln(V_3/V_4)}{\ln(V_2/V_1)}", "Adiabatic steps (TV^{γ–1} = constant):", r"T_HV_2^{\gamma-1}=T_CV_3^{\gamma-1}\quad\mathrm{and}\quad T_HV_1^{\gamma-1}=T_CV_4^{\gamma-1}", "Dividing one by the other:", r"\frac{V_2}{V_1}=\frac{V_3}{V_4}", "So the two logarithms are equal, and", r"\frac{|Q_C|}{|Q_H|}=\frac{T_C}{T_H}\qquad\Rightarrow\qquad \eta=1-\frac{T_C}{T_H}"])
N.box("key", "Points about the Carnot engine", ["η depends <b>only</b> on the two temperatures, not on the working substance. T must be in <b>kelvin</b>.", "η is large when T_H is high and T_C is low (large difference). η = 0 if T_H = T_C. η = 1 only if T_C = 0 K, which cannot be reached.", "<b>Carnot’s theorem:</b> no engine working between two given temperatures can be more efficient than a Carnot engine working between them.", "It is ideal. A real engine is quick and has friction, so its efficiency is less."])
N.example("A Carnot engine receives 2.0 kJ of heat from a reservoir at 500 K and rejects some heat to a reservoir at 350 K. Find (a) the work done, (b) the heat rejected, (c) the efficiency.", [r"|Q_C|=|Q_H|\frac{T_C}{T_H}=2000\times\frac{350}{500}=1400\;\mathrm{J}", r"W=|Q_H|-|Q_C|=2000-1400=600\;\mathrm{J}", r"\eta=1-\frac{350}{500}=0.30"], "W = 600 J, Q_C = 1400 J, η = 30%")
N.h2("Carnot refrigerator")
N.para("Each step of the Carnot cycle is reversible, so the whole cycle can run backwards (A→D→C→B→A). It then takes heat Q_C at T_C and gives Q_H at T_H. Using Q_C/Q_H = T_C/T_H:")
N.eqs(r"K=\frac{|Q_C|}{|Q_H|-|Q_C|}=\frac{T_C}{T_H-T_C}")
N.para("K is large when the temperature difference is <b>small</b>. When T_C is very low, K becomes small. So it is very difficult to cool things near absolute zero. Relation with efficiency: K = (1 – η)/η.")

N.h1("17. Stirling Cycle")
N.figure(fig["stirling"], 10.4, "Stirling cycle on a p–V diagram")
N.para("It is a closed reversible cycle with <b>two isothermal and two isochoric</b> processes. The working substance may be air, helium, hydrogen or nitrogen.")
N.tbl([["Step", "Process", "Heat"], ["A → B", "isothermal expansion at T_H", "Q_H absorbed from the source"], ["B → C", "isochoric cooling from T_H to T_C", "Q given out (stored in a regenerator)"], ["C → D", "isothermal compression at T_C", "Q_C given to the coolant (sink)"], ["D → A", "isochoric heating from T_C to T_H", "same Q taken back"]], [3, 7.5, 6.5])
N.bullets(["When heat is supplied it works as an engine. When work is done on it, it works as a refrigerator.", "The <b>reversed Stirling cycle</b> is used in <b>cryogenics</b> to produce extremely low temperatures and to liquefy air and other gases.", "(The book calls B→C and D→A isobaric. In its figure they are vertical lines, that is, at constant volume.)"])

N.h1("18. Textbook Exercise – Answers")
N.para("<b>Q1. Multiple choice questions</b>")
N.qa([("(i) Gas heated with 10 J, lid rises 2 m with a force of 3 N. Change in energy?", "<b>(B) 4 J.</b> W = 3 × 2 = 6 J; ΔU = 10 – 6 = 4 J."),
      ("(ii) Example of the first law of thermodynamics.", "<b>(D)</b> Ball falling down a hill: kinetic energy + heat = initial potential energy."),
      ("(iii) Efficiency of a Carnot engine is large when", "<b>(C) T_H – T_C is large.</b>"), ("(iv) The second law deals with transfer of", "<b>(D) heat.</b>"), ("(v) In a refrigeration cycle heat is rejected by the refrigerant in the", "<b>(A) condenser.</b>")])
N.para("<b>Q2. Answer in brief</b>")
N.qa([("(i) Gas in an insulated cylinder is quickly compressed. Heat transferred? Work done?", "(a) No, it is insulated (adiabatic). (b) Yes, work is done on the gas, so its internal energy and temperature rise."),
      ("(ii) A familiar process with no heat added or removed, but temperature changes.", "Pumping air quickly in a cycle tyre (pump gets hot), or air rushing out of a burst tyre (it cools). These are adiabatic."),
      ("(iii) Heat is added but the temperature does not change.", "Melting of ice at 0 °C, or boiling of water at 100 °C."),
      ("(iv) What limits the efficiency of a heat engine?", "The second law: some heat must be rejected to the sink. The limit is 1 – T_C/T_H, set by the two temperatures. Friction and heat losses reduce it more."),
      ("(v) Why two isothermal and two adiabatic processes in a Carnot cycle?", "A cycle is most efficient if it is reversible. Heat exchange is reversible only when the gas is at the same temperature as the reservoir: two reservoirs need two isothermal processes. To go from one temperature to the other without exchanging heat, two adiabatic processes are needed.")])
N.para("<b>Q3. Theory questions</b>")
N.qa([("(i) H_2 + O_2 ignited in a rigid insulated cylinder.", "Insulated: Q = 0. Rigid: W = 0. So ΔU = 0. The total internal energy does not change. The chemical (potential) energy of the molecules is converted into their kinetic energy, so T and p rise."),
      ("(ii) Resistor in running water carrying a current (resistor = system).", "(a) No heat flows into the resistor. (b) Yes, heat flows from it to the water, Q < 0. (c) Yes, electrical work is done <b>on</b> the resistor, W < 0. (d) Its state does not change: ΔU = 0, so Q = W. The heat given to water equals the electrical work I^2Rt."),
      ("(iii) Fuel and oxygen burned in a constant-volume chamber in a water bath.", "(a) Yes, heat goes from the mixture to the water: Q is negative. (b) No, the volume is constant: W = 0. (c) ΔU = Q – W is <b>negative</b>."),
      ("(iv) Positive and negative work on a p–V diagram.", "See section 8: expansion gives positive work (gas pushing a piston out in an engine), compression gives negative work (pumping air in a cycle pump)."),
      ("(v) Solar cooker and pressure cooker.", ["<b>Similar:</b> both are closed systems, both take in heat, the volume is nearly constant (W ≈ 0) and the heat raises the internal energy of food.", "<b>Different:</b> a solar cooker gets heat by radiation from the sun, works at atmospheric pressure and is slow. A pressure cooker gets heat from a burner by conduction, works at a high pressure and boiling point (about 120 °C) and is fast. When its whistle lifts, steam escapes and does work."])])
N.para("<b>Numerical problems</b>")
N.qa([("Q4. Expansion against 1 atm from 5 L to 10 L, 400 J absorbed. ΔU?", "W = 1.013 × 10^5 × 5 × 10^-3 = 506.65 J. ΔU = 400 – 506.65 = <b>–106.65 J</b> (a decrease; the book gives the magnitude)."),
      ("Q5. 125 kJ of heat released, 104 kJ of work done on the system.", "ΔU = –125 – (–104) = <b>–21 kJ</b> (a decrease of 21 kJ)."),
      ("Q6. Carnot efficiency 75%, T_H = 727 °C. T_C?", "T_C = T_H(1 – η) = 1000 × 0.25 = 250 K = <b>–23 °C</b> (the book omits the minus sign)."),
      ("Q7. Carnot refrigerator between 250 K and 300 K.", "K = 250/(300 – 250) = <b>5</b>"),
      ("Q8. Isothermal process, 2000 J of work done by the gas. Heat added?", "ΔU = 0, so Q = W = <b>2000 J</b>. (The book prints “Zero”. That is the value of ΔU, not of Q.)"),
      ("Q9. Monatomic gas compressed adiabatically, T_f = 2T_i. p_f/p_i?", [r"\frac{p_f}{p_i}=\left(\frac{T_f}{T_i}\right)^{\gamma/(\gamma-1)}=2^{5/2}=5.66"])])
N.figure(fig["exq"], 12.8, "Diagrams for Q10 and Q12")
N.qa([("Q10. Work done in 25 cycles of the elliptical cycle.", "Area = π × (2 × 10^-3) × (5 × 10^5) = 3.14 × 10^3 J per cycle. In 25 cycles W = <b>7.85 × 10^4 J</b>."),
      ("Q12. Work done along each path of ABCD.", ["AB: 6 × 10^5 × (6 – 2) × 10^-3 = <b>+2.4 × 10^3 J</b>. CD: 2 × 10^5 × (2 – 6) × 10^-3 = <b>–8 × 10^2 J</b>. BC and DA: <b>zero</b> (constant volume).", "The volume in the figure is in litres. The book has not converted it, so its powers of ten (10^6 and 10^5) are too large by 10^3. Net work = 1.6 × 10^3 J = area of the rectangle."]),
      ("Q11. p–V and p–T diagrams for the given V–T cycle.", "b → c and d → a are vertical on the V–T diagram, so they are isothermal: b → c is compression at the higher temperature, d → a is expansion at the lower temperature. They become curves on the p–V diagram and vertical lines on the p–T diagram.")])
N.figure(fig["exvt"], 14.2, "Answer to Q11")

N.h1("19. Quick Revision")
N.tbl([["Topic", "Formula / point"], ["First law", "Q = ΔU + W"], ["Work", "W = ∫p dV = area under the p–V curve"], ["Ideal gas, any process", "ΔU = nC_VΔT"], ["Isothermal", "pV = constant; Q = W = nRT ln(V_f/V_i)"], ["Adiabatic", "pV^γ, TV^{γ–1} = constant; W = nR(T_i – T_f)/(γ – 1)"], ["Isobaric", "W = pΔV; Q = nC_pΔT"], ["Isochoric", "W = 0; Q = ΔU"], ["Cyclic", "ΔU = 0; W = Q = area of loop; clockwise is positive"], ["Heat engine", "η = W/Q_H = 1 – Q_C/Q_H"], ["Refrigerator", "K = Q_C/W = Q_C/(Q_H – Q_C)"], ["Carnot", "η = 1 – T_C/T_H; K = T_C/(T_H – T_C)"]], [5, 12])
N.box("exam", "CET / NEET / JEE corner", ["Slope of adiabatic = γ × slope of isothermal.", "For the same expansion from the same state: W_{isobaric} > W_{isothermal} > W_{adiabatic}. For the same compression, adiabatic needs more work than isothermal.", "T^γp^{1–γ} = constant for an adiabatic process, so p ∝ T^{γ/(γ–1)}.", "Bulk modulus of a gas: isothermal = p, adiabatic = γp.", "Molar heat capacity: isothermal = ∞, adiabatic = 0.", "Equal efficiencies for two Carnot engines in series: T = √(T_1T_2). Equal work: T = (T_1 + T_2)/2.", "Lowering T_C increases η more than raising T_H by the same amount."])

N.h1("20. Practice MCQs"); N.n = 0
N.mcqs([("The zeroth law of thermodynamics gives the concept of", ["heat", "work", "temperature", "internal energy"], "c"),
        ("The internal energy of an ideal gas depends on", ["pressure only", "volume only", "temperature only", "p and V both"], "c"),
        ("A system takes 200 J of heat and does 120 J of work. ΔU is", ["320 J", "80 J", "–80 J", "120 J"], "b"),
        ("Which of these is not a state variable?", ["pressure", "volume", "temperature", "work"], "d"),
        ("In an isochoric process", ["W = 0", "Q = 0", "ΔU = 0", "Δp = 0"], "a"),
        ("When a gas expands adiabatically, its temperature", ["rises", "falls", "is constant", "first rises then falls"], "b"),
        ("Work done in a cyclic process is equal to", ["zero", "ΔU", "area enclosed by the loop", "area under the upper curve only"], "c"),
        ("The slope of an adiabatic curve is … times the slope of an isothermal curve.", ["γ", "1/γ", "γ – 1", "1"], "a"),
        ("In free expansion of an ideal gas", ["Q > 0", "W > 0", "ΔU > 0", "Q = W = ΔU = 0"], "d"),
        ("A Carnot engine works between 600 K and 300 K. Its efficiency is", ["25%", "50%", "75%", "100%"], "b"),
        ("The efficiency of a Carnot engine can be 100% only if the sink is at", ["0 °C", "–100 °C", "0 K", "273 K"], "c"),
        ("The Stirling cycle has two isothermal and two … processes.", ["adiabatic", "isochoric", "isobaric", "free expansion"], "b")])
N.answer_key()
finish(N, "P12_Ch04_Thermodynamics", "Thermodynamics – Notes", ["Benjamin Thomson", "Thermal equilibrium", "Zeroth law", "thermometry", "Internal energy", "Boundary", "Open system", "Closed system", "Isolated system", "Heat", "Joule", "Sign convention", "First law", "Pressure cooker", "conservation of energy", "State variables", "Intensive", "Extensive", "Mechanical equilibrium", "Chemical equilibrium", "Equation of state", "indicator diagram", "quasi-static", "path", "Reversible", "Irreversible", "hysteresis", "Isothermal", "Isobaric", "Isochoric", "Adiabatic", "clouds", "Cyclic", "Free expansion", "RPM", "Heat engine", "Working substance", "reservoir", "Internal combustion", "External combustion", "efficiency", "Refrigerator", "refrigerant", "Compressor", "Condenser", "Evaporator", "Expansion valve", "Coefficient of performance", "Air conditioner", "tonne", "heat current", "Heat pump", "Second law", "Kelvin–Planck", "Clausius", "Carnot", "Stirling", "cryogenics", "regenerator"])
