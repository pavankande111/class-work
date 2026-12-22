"""Gurukul NOTES – Physics XII, Ch 9 Current Electricity."""
import tempfile, math
import numpy as np
from pn import *
import np12_09_figs as F
T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- verification ----------------
near = lambda a, b, r=0.005: abs(a - b) <= r * abs(b)
i1, i2 = np.linalg.solve([[13, 12], [12, 14]], [7, 13]); assert near(i1, -1.526) and near(i2, 2.237) and near(i1 + i2, .711) and near(12 * (i1 + i2), 8.53)
i1, i2 = np.linalg.solve([[4, -3], [4, 7]], [10, 5]); assert near(i1, 2.125) and near(i2, -.5)
Q = 1360 * 4400 / 300; assert near(Q, 19947) and near(30 * Q / (Q + 4400), 24.58) and near(30 * 1360 / 1660, 24.58)
assert near(1.49 * 5 / 6.49, 1.148) and near(2 / 1.148, 1.742) and near(1.49 * math.pi * .0006**2, 1.685e-6) and near((76.3 - 64.8) / 64.8 * 9.5, 1.686)
assert near(100 / 99, 1.01) and near(.2 * 99 / .8, 24.75) and near(10 / 25e-6 - 25, 399975) and near(.16 / .396, .404) and near(.5 / .004 - 40, 85)
R = 2; assert 1 + 2 * R / (2 + R) == R and near(24 / (10 * 30 / 40 + .5), 3) and near(2.5 / 2.5, 1) and near((5 / 3) / (5 + 2 / 3), 5 / 17) and near(4.1 / (1 / (1 / 10 + 1 / 12 + 1 / 15) + 37), .1)
assert near(4 / 15 * 10 / 150, .01778) and near(3 / 2.4, 1.25) and near(20 / 100 * 10, 2) and near(5e-3 * 2.16, .0108) and near(2 / .001 - 8, 1992) and near(2 * 100 / 120, 1.667)
# Q19: nodal analysis, 10 ohm edges, nodes A B G H F K
E = ["AB", "AG", "BH", "GH", "GF", "HK", "FK"]; n = {c: i for i, c in enumerate("ABGHFK")}; Y = np.zeros((6, 6))
for a, b in E: i, j = n[a], n[b]; Y[i, i] += .1; Y[j, j] += .1; Y[i, j] -= .1; Y[j, i] -= .1
Z = np.linalg.pinv(Y); req = lambda a, b: Z[n[a], n[a]] + Z[n[b], n[b]] - 2 * Z[n[a], n[b]]; assert near(req("F", "B"), 14) and near(req("A", "B"), 110 / 15)

N = PNotes("PHYSICS – XII", "Ch9", class_label="12")
N.title("Chapter 9 : Current Electricity", "Complete notes for HSC Board (Std XII)  •  with CET / NEET / JEE points")
N.box("key", "Chapter at a glance", ["Series and parallel rules cannot solve every circuit. <b>Kirchhoff’s two laws</b> can.", "Three instruments are based on them: the <b>Wheatstone bridge</b> (and metre bridge) for resistance, the <b>potentiometer</b> for emf, and the <b>galvanometer</b>, which is changed into an ammeter or a voltmeter."])

N.h1("1. Kirchhoff’s Laws of Electrical Network")
N.para("Gustav Robert Kirchhoff (1824–1887) gave two laws for analysing complicated circuits.")
N.figure(fig["network"], 8.6, "An electric network with two junctions and three branches")
N.tbl([["Term", "Meaning"], ["Junction", "A point where two or more conductors are joined together (a and b in the figure)"], ["Branch", "Any part of the network between two junctions (paths 1, 2, 3 from a to b)"], ["Loop or mesh", "Any closed conducting path in the network"]], [4, 13])
N.h2("First law (current law or junction law)")
N.box("def", "Kirchhoff’s first law", "The algebraic sum of the currents at a junction is zero in an electrical network: ΣI = 0.")
N.figure(fig["junction"], 7, "Six currents at a junction P")
N.para("<b>Sign convention:</b> currents <b>arriving</b> at the junction are positive, and currents <b>leaving</b> it are negative. For the junction P:")
N.eqs(r"I_1-I_2+I_3+I_4-I_5-I_6=0\;\;\Rightarrow\;\;I_1+I_3+I_4=I_2+I_5+I_6")
N.para("So the total current flowing towards a junction = the total current flowing away from it.")
N.figure(fig["ex91"], 5, "Part of a circuit")
N.example("Find the current X in the figure above.", ["At B: I_3 = 17 – 3 = 14 A.", "At C: I_5 = 14 + 2 = 16 A.", "At D: X = I_6 = 16 – 9 = 7 A."], "7 A")
N.h2("Second law (voltage law or loop law)")
N.box("def", "Kirchhoff’s voltage law", "The algebraic sum of the potential differences (products of current and resistance) and the electromotive forces in a closed loop is zero: ΣIR + Σε = 0.")
N.tbl([["While tracing the loop", "Sign"], ["Through a resistor, <b>along</b> the current", "–IR (potential falls)"], ["Through a resistor, <b>against</b> the current", "+IR"], ["Inside a source from its – terminal to its + terminal", "+ε (potential rises)"], ["Inside a source from + to –", "–ε"]], [10, 7])
N.figure(fig["network2"], 10.4, "Applying the voltage law to two loops")
N.derivation("The two loops in the figure", ["<b>Loop ABFGA</b>, clockwise. We go along I_1 in R_1, along I_3 in R_5, along I_1 in R_3, and from – to + in ε_1:", r"-I_1R_1-I_3R_5-I_1R_3+\varepsilon_1=0\;\Rightarrow\;\varepsilon_1=I_1R_1+I_3R_5+I_1R_3", "<b>Loop BFDCB</b>, anticlockwise:", r"-I_3R_5-I_2R_4+\varepsilon_2-I_2R_2=0\;\Rightarrow\;\varepsilon_2=I_2R_2+I_3R_5+I_2R_4"])
N.box("remember", "Which conservation law is behind each?", ["<b>First law → conservation of charge.</b> Charge cannot collect at a junction. The charge arriving per second must leave per second.", "<b>Second law → conservation of energy.</b> The energy given by the sources per unit charge (Σε) is equal to the energy used in the elements (ΣIR)."])
N.h2("Steps to solve a circuit problem")
N.numbered(["Choose a direction for each current.", "Reduce the number of unknown currents by the first law.", "Find the number of independent loops.", "Apply the voltage law to each independent loop.", "Solve the equations together.", "If a current comes out <b>negative</b>, it actually flows opposite to the chosen direction."])
N.figure(fig["ex92"], 7.8, "Two batteries in parallel with 12 Ω")
N.example("Two batteries of 7 V and 13 V, with internal resistances 1 Ω and 2 Ω, are connected in parallel with a resistance of 12 Ω. Find the current in each branch and the potential difference across 12 Ω.", ["The current in 12 Ω is I_1 + I_2. Loop AEFBA:", r"12(I_1+I_2)+1\,I_1=7\quad(1)", "Loop CEFDC:", r"12(I_1+I_2)+2\,I_2=13\quad(2)", "(2) – (1): 2I_2 – I_1 = 6, so I_1 = 2I_2 – 6. Put this in (2): 38I_2 = 85.", r"I_2=\frac{85}{38}=2.237\;\mathrm{A},\qquad I_1=2(2.237)-6=-1.526\;\mathrm{A}", r"I=I_1+I_2=0.711\;\mathrm{A},\qquad V=0.711\times 12=8.53\;\mathrm{V}", "I_1 is negative: the 13 V battery is actually <b>charging</b> the 7 V battery."], "–1.526 A, 2.237 A, 0.711 A; 8.53 V")
N.figure(fig["ex93"], 7.6, "Network of the next example")
N.example("Find the currents through the 4 Ω and 3 Ω resistances. The cells have negligible internal resistance.", ["At F: I_3 = I_1 + I_2.", "Loop EFCDE: we go against I_2 and along I_1:", r"3I_2-4I_1+10=0\;\Rightarrow\;4I_1-3I_2=10\quad(1)", "Loop FABCF:", r"-4I_3+5-3I_2=0\;\Rightarrow\;4(I_1+I_2)+3I_2=5\;\Rightarrow\;4I_1+7I_2=5\quad(2)", "(2) – (1): 10I_2 = –5.", r"I_2=-0.5\;\mathrm{A},\qquad I_1=\frac{10-1.5}{4}=2.12\;\mathrm{A},\qquad I_3=1.62\;\mathrm{A}"], "2.12 A in the lower 4 Ω, 1.62 A in the upper 4 Ω, and 0.5 A in 3 Ω from F to C")

N.h1("2. Wheatstone Bridge")
N.para("Resistance changes with temperature, strain, humidity, liquid level etc. So these quantities can be measured by measuring a resistance. The Wheatstone bridge (Charles Wheatstone, 1802–1875) measures resistances from tens to hundreds of ohms. It is also used for calibrating instruments.")
N.figure(fig["wheat"], 8.6, "Wheatstone bridge")
N.para("<b>Arrangement:</b> four resistances P, Q, R, S form a quadrilateral ABCD. A battery ε with a key is connected between A and C, and a galvanometer G between B and D.")
N.derivation("Balancing condition", ["I divides at A: I = I_1 + I_2. I_g flows through the galvanometer from B to D. So the current in Q is I_1 – I_g, and that in R is I_2 + I_g.", "<b>Loop ABDA:</b>", r"-I_1P-I_gG+I_2S=0\,", "<b>Loop BCDB:</b>", r"-(I_1-I_g)Q+(I_2+I_g)R+I_gG=0\,", "The bridge is <b>balanced</b> when no current flows through the galvanometer: I_g = 0. Then", r"I_1P=I_2S\,,\qquad I_1Q=I_2R", "Dividing:", r"\frac{P}{Q}=\frac{S}{R}"])
N.box("remember", "Balanced bridge", ["At balance B and D are at the <b>same potential</b>. The result does not depend on ε or G.", "If three resistances are known, the fourth can be found.", "At balance the galvanometer branch can be removed from the calculation. Interchanging the cell and the galvanometer does not disturb the balance."])
N.figure(fig["ex94"], 6.8, "Bridge of the next example")
N.example("At what value should Q be set so that the bridge is balanced? The source is 30 V. Find the output voltage across XY at balance.", [r"\frac{1.36}{Q}=\frac{0.3}{4.4}\;\Rightarrow\;Q=\frac{1.36\times 10^3\times 4.4\times 10^3}{300}=19.94\times 10^3\;\Omega", "Check. Potential difference across AD and across AB:", r"V_{AD}=\frac{30\times 19940}{19940+4400}=24.58\;\mathrm{V},\qquad V_{AB}=\frac{30\times 1360}{1360+300}=24.58\;\mathrm{V}", r"V_{out}=V_{AD}-V_{AB}=0\,"], "19.94 kΩ; output 0 V")

N.h1("3. Metre Bridge")
N.para("The metre bridge is a practical form of the Wheatstone bridge. Two of its arms are the two parts of a wire of uniform cross section, exactly <b>one metre</b> long, stretched on a metre scale. Thick metal strips of very low resistance leave two gaps.")
N.figure(fig["metre"], 14, "Metre bridge")
N.h2("Working")
N.numbered(["Connect the unknown resistance X in the left gap and the resistance box R in the right gap. Connect the cell, key and rheostat between A and B.", "Take out a suitable resistance R from the box.", "Tap the jockey on the wire and find the point D where the galvanometer shows <b>zero deflection</b> (null point).", "Measure ℓ_x = AD and ℓ_R = DB."])
N.derivation("Formula for X", ["At balance", r"\frac{X}{R}=\frac{R_{AD}}{R_{DB}}=\frac{\rho\,\ell_x/A}{\rho\,\ell_R/A}=\frac{\ell_x}{\ell_R}", r"X=\frac{\ell_x}{\ell_R}\,R=\frac{\ell_x}{100-\ell_x}\,R\qquad(\ell\;\mathrm{in\;cm})"])
N.box("board", "Sources of errors and how to minimize them", ["<b>Errors:</b> (1) The cross section of the wire may not be uniform. (2) Contact resistance is present where the wire is soldered to the strips. (3) ℓ_x and ℓ_R may not be measured accurately.", "<b>Remedies:</b> (i) Adjust R so that the null point is in the <b>middle one third</b> of the wire (34 cm to 66 cm). Then the percentage errors in ℓ_x and ℓ_R are small and nearly equal. (ii) Interchange X and R, repeat, and take the mean. (iii) <b>Tap</b> the jockey, do not slide it. Sliding scrapes the wire and makes its cross section non-uniform."])
N.figure(fig["ex95"], 8.8, "Metre bridge of the next example")
N.example("Resistances of 2 Ω and 3 Ω are connected in the two gaps of a metre bridge, with a 2 V cell. The bridge wire has a resistance of 1.49 Ω and a diameter of 0.12 cm. Find the current through the cell at balance and the specific resistance of the wire.", ["At balance no current flows through G. So 2 Ω and 3 Ω are in series (5 Ω), and this is in parallel with the wire (1.49 Ω):", r"R_p=\frac{1.49\times 5}{1.49+5}=1.15\;\Omega,\qquad I=\frac{2}{1.15}=1.74\;\mathrm{A}", r"\rho=\frac{R\,\pi r^2}{\ell}=\frac{1.49\times 3.14\times(0.06\times 10^{-2})^2}{1}=1.68\times 10^{-6}\;\Omega\,\mathrm{m}"], "1.74 A; 1.68 × 10^-6 Ω m")
N.h2("Kelvin’s method: resistance of a galvanometer")
N.figure(fig["kelvin"], 13.6, "Kelvin’s method. The galvanometer itself is in the left gap")
N.numbered(["The galvanometer (resistance G) is in one gap and the resistance box R in the other. The centre C is joined directly to the jockey.", "Close the key. Without touching the jockey to the wire, adjust the rheostat to get a deflection of about 2/3 of the range.", "Tap the jockey at different points. Find the point D where the deflection <b>does not change</b>.", "As the deflection is the same with or without contact, C and D are at the same potential. The bridge is balanced."])
N.eqs(r"\frac{G}{R}=\frac{\ell_g}{\ell_r}\;\;\Rightarrow\;\;G=\left(\frac{\ell_g}{100-\ell_g}\right)R")
N.para("This is an <b>equal deflection</b> method, not a null deflection method.")
N.h2("Post office box")
N.figure(fig["pobox"], 9.6, "Post office box")
N.para("It is a compact form of the Wheatstone bridge. The <b>ratio arms</b> P and Q have resistances of 10, 100 and 1000 Ω. The third arm R has resistances from 1 Ω to 5000 Ω. The unknown X is the fourth arm. K_1 and K_2 are tap keys. P and Q are fixed in a desired ratio, and R is adjusted till the galvanometer shows no deflection. Then")
N.eqs(r"X=\frac{RQ}{P},\qquad \rho=\frac{X\pi r^2}{L}\;\;\mathrm{for\;a\;wire\;of\;length}\;L\;\mathrm{and\;radius}\;r")
N.h2("Do you know? Strain gauge bridge")
N.figure(fig["strain"], 6.8, "Wheatstone bridge with a strain gauge")
N.bullets(["The resistance of a strain gauge (30 to 3000 Ω) changes slightly in proportion to the strain. R_1 = R_2, and R_3 is variable.", "With no force, R_3 is adjusted so that the voltmeter reads zero (balanced).", "When the gauge is stretched or compressed, its resistance changes, the bridge is unbalanced and the voltmeter reading gives the strain.", "The bridge is also used to measure galvanometer resistance, capacitance, inductance and impedance. With an operational amplifier it can measure temperature and strain."])

N.h1("4. Potentiometer")
N.para("A voltmeter always draws a small current from the circuit, so it reads a little less than the true value. An ideal voltmeter should have infinite resistance. A <b>potentiometer draws no current</b> from the source at the null point. So it acts as an ideal voltmeter.")
N.figure(fig["potprin"], 9.4, "Principle of a potentiometer")
N.derivation("Principle", ["A long uniform wire AB has the length L and resistance R. A cell ε with internal resistance r sends a steady current through it:", r"I=\frac{\varepsilon}{R+r},\qquad V_{AB}=IR=\frac{\varepsilon R}{R+r}", "The potential difference per unit length is the <b>potential gradient K</b>:", r"K=\frac{V_{AB}}{L}=\frac{\varepsilon R}{L(R+r)}", "For a point C at the distance ℓ from A:", r"V_{AC}=K\ell\qquad\Rightarrow\qquad V_{AC}\propto\ell"])
N.box("def", "Principle of a potentiometer", "The potential difference between two points on a wire is directly proportional to the length of the wire between them, if the wire has a uniform cross section, the current is constant and the temperature is constant.")
N.h2("(A) To compare the emfs of two cells: individual method")
N.figure(fig["potcomp"], 12.4, "Comparing emfs by connecting the cells individually")
N.para("The <b>positive</b> terminals of both cells are joined to A, which is at the higher potential. The negative terminals go to a two-way key.")
N.numbered(["Close K, and K_1 only. Cell ε_1 is in the circuit. Find the null point at the length ℓ_1: ε_1 = Kℓ_1.", "Open K_1 and close K_2. Cell ε_2 is in the circuit. The null point is at ℓ_2: ε_2 = Kℓ_2."])
N.eqs(r"\frac{\varepsilon_1}{\varepsilon_2}=\frac{\ell_1}{\ell_2}")
N.h2("Sum and difference method (combination method)")
N.figure(fig["sumdiff"], 13.2, "Two ways of joining two cells")
N.figure(fig["sumckt"], 12.2, "Circuit with a four-way key. Keys 1 and 3: sum. Keys 2 and 4: difference")
N.derivation("ε₁/ε₂ from the two lengths", ["Keys 1 and 3 closed: the cells assist each other. The balancing length is ℓ_1:", r"\varepsilon_1+\varepsilon_2=K\ell_1", "Keys 2 and 4 closed: the cells oppose each other. The balancing length is ℓ_2 (ε_1 > ε_2):", r"\varepsilon_1-\varepsilon_2=K\ell_2", r"\frac{\varepsilon_1+\varepsilon_2}{\varepsilon_1-\varepsilon_2}=\frac{\ell_1}{\ell_2}", "By componendo and dividendo:", r"\frac{\varepsilon_1}{\varepsilon_2}=\frac{\ell_1+\ell_2}{\ell_1-\ell_2}"])
N.para("The difference arrangement is still a series circuit. It is not a parallel combination of cells.")
N.h2("(B) To find the internal resistance of a cell")
N.figure(fig["internal"], 11.8, "Internal resistance of a cell")
N.derivation("r = R(ℓ₁/ℓ₂ – 1)", ["<b>K_2 open:</b> the cell gives no current. The null point at ℓ_1 balances its emf:", r"\varepsilon_1=K\ell_1", "<b>K_2 closed:</b> the cell sends a current I through R. The null point at ℓ_2 balances its terminal potential difference V, which is less than ε_1:", r"V=K\ell_2", "In the loop PQSTP: ε_1 = IR + Ir and V = IR. So", r"\frac{\varepsilon_1}{V}=\frac{IR+Ir}{IR}=\frac{R+r}{R}=\frac{\ell_1}{\ell_2}", r"r=R\left(\frac{\ell_1}{\ell_2}-1\right)=R\left(\frac{\ell_1-\ell_2}{\ell_2}\right)"])
N.example("The balance point of a cell of emf 1.5 V in open circuit is 76.3 cm. When a resistor of 9.5 Ω is connected across it, the balance point shifts to 64.8 cm. Find the internal resistance.", [r"r=\left(\frac{76.3-64.8}{64.8}\right)\times 9.5"], "1.686 Ω")
N.h2("(C) Practical applications")
N.figure(fig["divider"], 8.4, "Potentiometer as a voltage divider")
N.bullets(["<b>Voltage divider:</b> a device is connected between A and the slider P. By moving P, the voltage V_1 = (V/L)ℓ_1 across the device can be changed continuously from 0 to V.", "<b>Audio control:</b> sliding potentiometers (faders) and rotary ones (knobs) control loudness and other qualities of sound.", "<b>Sensor:</b> the slider is joined to a moving part of a machine. A small displacement changes the potential, which is amplified and calibrated to give the displacement."])
N.h2("Potentiometer and voltmeter")
N.tbl([["Potentiometer", "Voltmeter"], ["Draws no current at the null point", "Draws some current"], ["Measures the true emf as well as potential difference", "Measures only the terminal potential difference"], ["Very sensitive: can measure about 10^–6 V", "Less sensitive"], ["Very accurate", "Less accurate"], ["Not portable; gives no direct reading", "Portable; gives a direct reading"], ["Resistance is effectively infinite", "Resistance is high but finite"]], [8.5, 8.5])

N.h1("5. Galvanometer")
N.figure(fig["galv"], 8, "Internal structure of a moving coil galvanometer (top view)")
N.para("A galvanometer detects <b>weak currents</b>. A coil is pivoted (or suspended) between the concave poles of a strong horse shoe magnet, with a soft iron core inside. When a current passes, the coil turns. The deflection is <b>proportional to the current</b>, and is read with a pointer on a scale. The coil has a moderate resistance (about 100 Ω) and can carry only a small current (about 1 mA).")
N.h2("Conversion into an ammeter")
N.para("An ammeter measures current and is always connected in <b>series</b>. It must not change the current in the circuit, so its resistance should be very small (ideally zero). Three changes are needed: (1) its current capacity must be increased, (2) its effective resistance must be decreased, (3) it must be protected from a large current. All three are done by a <b>low resistance S, called a shunt, in parallel</b> with the galvanometer.")
N.figure(fig["ammeter"], 9.6, "Galvanometer converted into an ammeter")
N.derivation("Value of the shunt", ["G and S are in parallel, so the potential difference is the same. I_g is the full scale current:", r"GI_g=SI_s=S(I-I_g)\,", r"S=\left(\frac{I_g}{I-I_g}\right)G", "<b>If the range is increased n times</b> (I = nI_g):", r"S=\frac{G}{n-1}", "<b>Fraction of the current through the shunt:</b> G(I – I_s) = SI_s gives", r"\frac{I_s}{I}=\frac{G}{S+G}\qquad\mathrm{and}\qquad\frac{I_g}{I}=\frac{S}{S+G}"])
N.box("key", "Uses of a shunt", ["(a) It gives an alternative path to a large part of the current, and protects the galvanometer from damage.", "(b) It increases the range of the ammeter.", "(c) It decreases the resistance between the two points where it is connected."])
N.example("A galvanometer has a resistance of 100 Ω and a full scale current of 100 μA. What shunt is needed for a range of 0 to 10 mA?", [r"n=\frac{10}{0.1}=100,\qquad S=\frac{G}{n-1}=\frac{100}{99}"], "1.01 Ω")
N.example("What shunt allows 20% of the main current through a galvanometer of 99 Ω?", [r"S=\frac{I_gG}{I-I_g}=\frac{0.2I\times 99}{0.8I}"], "24.75 Ω")
N.h2("Conversion into a voltmeter")
N.para("A voltmeter measures potential difference and is always connected in <b>parallel</b>. It must not draw current from the main circuit, so its resistance should be very high (ideally infinite). This is done by a <b>high resistance X in series</b> with the galvanometer.")
N.figure(fig["voltmeter"], 6.6, "Galvanometer converted into a voltmeter")
N.derivation("Value of the series resistance", ["For the full scale voltage V the current is I_g:", r"V=I_gX+I_gG\;\;\Rightarrow\;\;X=\frac{V}{I_g}-G", "<b>If the voltage range is increased n_v times</b> (n_v = V/I_gG):", r"X=G(n_v-1)\,"])
N.example("A galvanometer has a resistance of 25 Ω and a full scale current of 25 μA. What resistance gives it a range of 0 to 10 V?", [r"X=\frac{10}{25\times 10^{-6}}-25"], "399.975 × 10^3 Ω in series")
N.example("A galvanometer of 40 Ω needs 4 mA for full scale deflection. How is it converted into (a) an ammeter of range 0.4 A, (b) a voltmeter of range 0.5 V?", [r"(a)\;S=\frac{0.004\times 40}{0.4-0.004}=0.404\;\Omega\;\;\mathrm{in\;parallel}", r"(b)\;X=\frac{0.5}{0.004}-40=85\;\Omega\;\;\mathrm{in\;series}"], "0.404 Ω in parallel; 85 Ω in series")
N.h2("Comparison")
N.tbl([["Ammeter", "Voltmeter"], ["Measures current", "Measures potential difference"], ["Connected in series", "Connected in parallel"], ["Galvanometer with a low resistance in parallel. Ideal resistance zero", "Galvanometer with a high resistance in series. Ideal resistance infinite"], ["Smaller the shunt, greater the current measured", "Larger the resistance, greater the potential difference measured"], ["R_A = SG/(S + G) = G/n", "R_V = G + X = Gn_v"]], [8.5, 8.5])

N.h1("6. Thermoelectricity")
N.para("A current in a resistor converts electrical energy into heat. The reverse is also possible: heat can be directly converted into electrical energy. This is the <b>thermoelectric effect</b>, discovered by Seebeck.")
N.box("def", "Seebeck effect", "If two different metals are joined to form a closed circuit and the two junctions are kept at different temperatures, a small emf (thermo emf) is produced and a current flows through the metals. The pair of metals is called a <b>thermocouple</b>.")
N.figure(fig["thermo"], 13.6, "Two thermocouples. Red arrows show the current")
N.bullets(["Antimony–bismuth: the current flows from <b>A</b>ntimony to <b>B</b>ismuth at the <b>C</b>old junction (<b>ABC rule</b>).", "Copper–iron: the current flows from <b>copper to iron at the hot junction</b>.", "If the hot and cold junctions are interchanged, the current is reversed. The effect is <b>reversible</b>."])
N.para("With the cold junction at 0 °C and the hot junction at T °C, the thermo emf is")
N.eqs(r"\varepsilon=\alpha T+\frac{1}{2}\beta T^2")
N.para("α and β are the <b>thermoelectric constants</b>. The graph of ε against T is a parabola.")

N.h1("7. Textbook Exercise – Answers")
N.h2("Q1. Multiple choice questions")
N.figure(fig["ladder"], 8.4, "Infinite series of resistances of (iii)")
N.qa([("(i) ΣI = 0 at a junction deals with the conservation of", "<b>(A) charge</b>"), ("(ii) At the balance point of a potentiometer a current is drawn from", "<b>(C) auxiliary battery only</b>"),
      ("(iii) Equivalent resistance of the infinite ladder", ["Removing one step does not change an infinite ladder. So", r"R=1+\frac{2R}{2+R}\;\Rightarrow\;R^2-R-2=0\;\Rightarrow\;R=2\;\Omega", "<b>Option (C)</b>"]),
      ("(iv) 10, 10, 10 and 15 Ω form a bridge. Shunt across 15 Ω for balance?", "The parallel combination must be 10 Ω. 1/x = 1/10 – 1/15 = 1/30. <b>(D) 30 Ω</b>"),
      ("(v) Loop of 40 Ω, points a quarter circumference apart, 24 V battery with 0.5 Ω.", "The parts are 10 Ω and 30 Ω in parallel = 7.5 Ω. I = 24/(7.5 + 0.5) = <b>(D) 3 A</b>"),
      ("(vi) Bangle in the left gap, 4 Ω in the right gap, null point at 20 cm.", "X = 4 × 20/80 = 1 Ω. The two halves of the bangle are in parallel, so X = R/4. R = <b>(B) 4 Ω</b>")])
N.h2("Q2. Answer in brief")
N.qa([("(i), (ii), (vii), (viii) Potentiometer; potential gradient", "Section 4. K = ε R/[L(R + r)]. It is found by dividing the potential difference across the wire by its length. It depends on the current, and on the resistance per unit length of the wire (its material, cross section and temperature)."),
      ("(iii) Why should the jockey not be slided?", "It would scrape the wire and make its cross section non-uniform. Then V is not proportional to ℓ."),
      ("(iv) Are Kirchhoff’s laws applicable to AC and DC?", "Yes, to both. For AC they are applied to the instantaneous values."),
      ("(v), (vi) Middle one third; errors", "Section 3."), ("(ix) to (xii) Potentiometer and voltmeter", "Section 4, with the comparison table."),
      ("(xiii) Effect on the null point if the current in the wire is (a) increased, (b) decreased?", "ε = Kℓ is constant. (a) K increases, so ℓ <b>decreases</b>. (b) K decreases, so ℓ <b>increases</b>.")])
N.h2("Q3 to Q9. Theory questions")
N.tbl([["Question", "Section"], ["Q3. Balancing condition of the Wheatstone network", "2"], ["Q4, Q5. Metre bridge; Kelvin’s method", "3"], ["Q6, Q7. Comparing emfs (individual; combination)", "4 (A)"], ["Q8. Internal resistance by potentiometer", "4 (B)"], ["Q9. Factors: distance between the electrodes, area of the electrodes dipped, nature, concentration and temperature of the electrolyte", "—"]], [14, 3])
N.h2("Numerical problems")
N.qa([("Q10. 4 V, 1 Ω in parallel with 1 V, 1 Ω (like poles together); external 2 Ω.", ["Let I_1 and I_2 be the cell currents. 2(I_1 + I_2) + I_1 = 4 and 2(I_1 + I_2) + I_2 = 1. Adding: 5(I_1 + I_2) = 5.", "I = <b>1 A</b>"]),
      ("Q11. 1.5 V, 1 Ω and 2 V, 2 Ω in parallel; external 5 Ω.", ["5I + I_1 = 1.5 and 5I + 2I_2 = 2, with I = I_1 + I_2. Then I_1 = 1.5 – 5I, I_2 = 1 – 2.5I. Adding: I = 2.5 – 7.5I.", "I = 2.5/8.5 = <b>5/17 A</b>"]),
      ("Q12. Voltmeter 30 Ω, cell 2 V, 10 Ω.", "V = 2 × 30/40 = <b>1.5 V</b>"),
      ("Q13. 10, 12, 15 Ω in parallel, in series with 10, 12, 15 Ω; 4.1 V.", "Parallel = 4 Ω. Total = 4 + 37 = <b>41 Ω</b>. I = 4.1/41 = <b>0.1 A</b>"),
      ("Q14. Wire 1.5 m, 10 Ω; cell 4 V, 5 Ω.", "I = 4/15 A. V = 2.667 V. K = 2.667/150 = <b>0.0178 V/cm</b>"),
      ("Q15. Assisting 2.7 m, opposing 0.3 m.", "ε_1/ε_2 = (2.7 + 0.3)/(2.7 – 0.3) = <b>1.25</b>"),
      ("Q16. ℓ_1 = 120 cm, ℓ_2 = 100 cm, R = 10 Ω.", "r = 10 × (120 – 100)/100 = <b>2 Ω</b>"),
      ("Q17. K = 5 × 10^-3 V/m, ℓ = 216 cm.", "ε = Kℓ = 5 × 10^-3 × 2.16 = <b>0.0108 V</b>"),
      ("Q18. Wire 8 Ω, 8 m; 2 V battery; required drop 1 μV/mm.", ["1 μV/mm = 10^-3 V/m. Drop across the wire = 8 × 10^-3 V. I = 8 × 10^-3/8 = 10^-3 A.", "Total resistance = 2/10^-3 = 2000 Ω. Box = 2000 – 8 = <b>1992 Ω</b>.", "(The book prints 15992 Ω. That would give a drop of only 0.125 μV/mm.)"]),
      ("Q19. Seven resistors of 10 Ω (figure below).", ["The battery is connected between F and B. Let the current be I. By symmetry the current entering at F divides as 3I/5 through FG and 2I/5 through the bottom resistor. Then GH carries I/5, GA and AB carry 2I/5, and HB carries 3I/5.", "Check loop F–G–H–(bottom corner)–F: 3 + 1 – 2 – 2 = 0.", r"V_{FB}=10\left(\frac{3I}{5}+\frac{2I}{5}+\frac{2I}{5}\right)=14I\;\Rightarrow\;R=14\;\Omega", "<b>14 Ω</b> (between F and B, the terminals of the battery)"]),
      ("Q20. Voltmeter 100 Ω, cell 2 V, 20 Ω.", "V = 2 × 100/120 = <b>1.67 V</b>")])
N.figure(fig["q19"], 6, "Network of Q19")

N.h1("8. Quick Revision")
N.tbl([["Topic", "Formula"], ["Kirchhoff’s laws", "ΣI = 0 (charge); ΣIR + Σε = 0 (energy)"], ["Wheatstone bridge", "P/Q = S/R when I_g = 0"], ["Metre bridge", "X = Rℓ_x/ℓ_R"], ["Kelvin’s method", "G = Rℓ_g/(100 – ℓ_g)"], ["Potential gradient", "K = εR/[L(R + r)]; V = Kℓ"], ["Comparing emfs", "ε_1/ε_2 = ℓ_1/ℓ_2 = (ℓ_1 + ℓ_2)/(ℓ_1 – ℓ_2) in the sum and difference method"], ["Internal resistance", "r = R(ℓ_1 – ℓ_2)/ℓ_2"], ["Ammeter", "S = I_gG/(I – I_g) = G/(n – 1), in parallel"], ["Voltmeter", "X = V/I_g – G = G(n_v – 1), in series"], ["Thermo emf", "ε = αT + ½βT^2"]], [4.6, 12.4])
N.box("exam", "CET / NEET / JEE corner", ["Two cells in parallel: ε_{eq} = (ε_1r_2 + ε_2r_1)/(r_1 + r_2), r_{eq} = r_1r_2/(r_1 + r_2).", "Maximum power is delivered when the external resistance R = r.", "Terminal voltage: V = ε – Ir while discharging, and V = ε + Ir while charging.", "The null point is not found if the positive terminal of the cell is not joined to A, or if the emf of the cell is more than the potential difference across the wire.", "A longer wire has a smaller K, so the potentiometer is more sensitive.", "Cube of 12 equal resistors R: across a body diagonal 5R/6, a face diagonal 3R/4, an edge 7R/12."])

N.h1("9. Practice MCQs"); N.n = 0
N.mcqs([("Kirchhoff’s second law is based on the conservation of", ["charge", "energy", "momentum", "mass"], "b"),
        ("In a balanced Wheatstone bridge the current through the galvanometer is", ["maximum", "zero", "1 A", "infinite"], "b"),
        ("In a metre bridge the null point is at 40 cm with R = 30 Ω in the right gap. X is", ["45 Ω", "20 Ω", "30 Ω", "12 Ω"], "b"),
        ("In Kelvin’s method the point D is where the deflection", ["is zero", "is maximum", "does not change", "is reversed"], "c"),
        ("The SI unit of potential gradient is", ["V", "V/m", "V m", "A/m"], "b"),
        ("A potentiometer is preferred to a voltmeter because it", ["is cheap", "is portable", "draws no current at balance", "gives a direct reading"], "c"),
        ("The balancing lengths of two cells are 300 cm and 200 cm. The ratio of their emfs is", ["2 : 3", "3 : 2", "5 : 1", "1 : 5"], "b"),
        ("A shunt is", ["a high resistance in series", "a low resistance in series", "a low resistance in parallel", "a high resistance in parallel"], "c"),
        ("To increase the range of an ammeter of resistance G ten times, the shunt is", ["G/10", "G/9", "9G", "10G"], "b"),
        ("The resistance of an ideal voltmeter is", ["zero", "1 Ω", "100 Ω", "infinite"], "d"),
        ("In the Sb–Bi thermocouple the current at the cold junction flows from", ["Bi to Sb", "Sb to Bi", "hot to cold", "it does not flow"], "b"),
        ("If the current in a potentiometer wire is increased, the balancing length", ["increases", "decreases", "is unchanged", "becomes zero"], "b")])
N.answer_key()
finish(N, "P12_Ch09_Current_Electricity", "Current Electricity – Notes", ["Junction", "Branch", "Loop", "Kirchhoff’s first law", "Kirchhoff’s voltage law", "Sign convention", "conservation of charge", "conservation of energy", "Wheatstone bridge", "balanced", "Metre bridge", "jockey", "null point", "Contact resistance", "middle one third", "specific resistance", "Kelvin’s method", "Post office box", "ratio arms", "Strain gauge", "Potentiometer", "potential gradient", "two-way key", "Sum and difference method", "componendo and dividendo", "internal resistance", "Voltage divider", "Audio control", "Sensor", "Galvanometer", "Ammeter", "shunt", "Voltmeter", "full scale", "Thermoelectricity", "Seebeck effect", "thermocouple", "ABC rule", "thermoelectric constants"])
