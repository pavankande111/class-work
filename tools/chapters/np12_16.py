"""Gurukul NOTES – Physics XII, Ch 16 Semiconductor Devices."""
import tempfile, math
from pn import *
import np12_16_figs as F
T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- verification ----------------
near = lambda a, b, r=0.005: abs(a - b) <= r * abs(b)
assert near(2 / 5, .4) and near((12 - 5) / .4, 17.5) and near(5 / 1000, 5e-3) and near(.4 - .005, .395) and near(4 / math.pi**2, .405) and near(8 / math.pi**2, .81, .01)
assert near(math.sqrt((math.pi / 2)**2 - 1), 1.21) and near(math.sqrt(math.pi**2 / 8 - 1), .483) and near(10 * (1 - .967), .33) and near(10 - 9.8, .2) and near(6.20 / 6.28, .987)
assert near(.95 / .05, 19) and near(.98 / .02, 49) and near(1240 / 1.9, 653) and near(100 * 5 / 1, 500) and near(100 * 2000 / 1000, 200)
TT = {"OR": [0, 1, 1, 1], "AND": [0, 0, 0, 1], "NAND": [1, 1, 1, 0], "NOR": [1, 0, 0, 0], "X-OR": [0, 1, 1, 0]}; AB = [(0, 0), (0, 1), (1, 0), (1, 1)]
assert all([TT["OR"][i] == int(a or b) and TT["AND"][i] == a * b and TT["NAND"][i] == 1 - a * b and TT["NOR"][i] == 1 - int(a or b) and TT["X-OR"][i] == (a ^ b) for i, (a, b) in enumerate(AB)])
nd = lambda a, b: 1 - a * b; nr = lambda a, b: 1 - int(a or b); assert all(nd(a, a) == 1 - a and nd(nd(a, b), nd(a, b)) == a * b and nd(nd(a, a), nd(b, b)) == int(a or b) and nr(nr(a, a), nr(b, b)) == a * b and nr(nr(a, b), nr(a, b)) == int(a or b) for a, b in AB)
assert all((1 - a) * b + a * (1 - b) == (a ^ b) and 1 - a * b == int((1 - a) or (1 - b)) and 1 - int(a or b) == (1 - a) * (1 - b) for a, b in AB)

N = PNotes("PHYSICS – XII", "Ch16", class_label="12")
N.title("Chapter 16 : Semiconductor Devices", "Complete notes for HSC Board (Std XII)  •  with CET / NEET / JEE points")
N.box("key", "Chapter at a glance", ["<b>p–n junction diode:</b> used as a rectifier to change AC into DC.", "<b>Special diodes:</b> Zener diode (constant voltage), photodiode (detects light), solar cell (light → electricity), LED (electricity → light).", "<b>Transistor (BJT):</b> three terminals; used as an amplifier and a switch.", "<b>Logic gates:</b> NOT, OR, AND, NAND, NOR, X-OR. They are the building blocks of digital circuits."])
N.box("remember", "Recall from Std XI", ["<b>Forward bias</b> (p to +, n to –): the diode conducts, like a closed switch.", "<b>Reverse bias</b> (p to –, n to +): almost no current, like an open switch.", "<b>Knee voltage:</b> the forward voltage at which the current starts increasing rapidly: about 0.3 V for Ge and 0.7 V for Si.", "<b>Breakdown voltage:</b> the reverse voltage at which the current suddenly becomes large."])

N.h1("1. From AC Mains to Steady DC")
N.para("Electricity is generated and transmitted as AC because it is cheaper. In India it is 230 V, 50 Hz. But a TV or a mobile phone charger needs DC. A <b>DC power supply</b> does the conversion in four steps.")
N.figure(fig["blockd"], 14.6, "Block diagram of a DC power supply with the waveform after each stage")
N.tbl([["Stage", "Work", "Output"], ["Transformer", "Changes the AC voltage to the required value; isolates the circuit from the mains", "AC"], ["Rectifier", "Changes AC into DC with diodes", "Pulsating DC"], ["Filter", "Removes most of the AC component", "DC with a small ripple"], ["Voltage regulator", "Keeps the output voltage constant", "Steady DC"]], [3.6, 9, 4.4])

N.h1("2. p–n Junction Diode as a Rectifier")
N.box("def", "Rectification", "The conversion of an AC voltage into a DC voltage is called <b>rectification</b>. A circuit that does this is a <b>rectifier</b>. Types: half wave and full wave.")
N.h2("Half wave rectifier")
N.figure(fig["half"], 9, "Half wave rectifier")
N.para("<b>Circuit:</b> the secondary coil AB of a transformer, a diode D and the load R_L are in series. The transformer steps the voltage up or down as required. It also isolates the circuit from the mains and reduces the risk of shock.")
N.para("<b>Working:</b>")
N.bullets(["<b>Positive half cycle:</b> A is at a higher potential than B. The diode is forward biased. It conducts, and a current flows through R_L.", "<b>Negative half cycle:</b> A is at a lower potential than B. The diode is reverse biased. No current flows.", "So the current through R_L is always in the same direction, but only in alternate half cycles."])
N.figure(fig["halfw"], 8.6, "Input and output waveforms of a half wave rectifier")
N.para("The negative half cycles are lost, so the efficiency is low.")
N.h2("Full wave rectifier")
N.figure(fig["full"], 9.4, "Full wave rectifier with a centre tapped transformer")
N.para("<b>Circuit:</b> the transformer has a tap C at the centre of the secondary. Two diodes D_1 and D_2 are joined to the ends A and B. Their cathodes meet at P. The load R_L is between P and C.")
N.para("<b>Working:</b>")
N.bullets(["<b>Positive half cycle:</b> A is positive and B is negative with respect to C. D_1 conducts, D_2 does not. The current takes the path A–P–Q–R–C.", "<b>Negative half cycle:</b> B is positive. D_2 conducts, D_1 does not. The current takes the path B–P–Q–R–C.", "In both half cycles the current through R_L is from Q to R, that is, in the same direction."])
N.figure(fig["fullw"], 8.8, "Waveforms of a full wave rectifier")
N.tbl([["Point", "Half wave", "Full wave"], ["Diodes used", "1", "2 (with centre tap)"], ["Half cycles used", "Only one", "Both"], ["Maximum efficiency", "40.6%", "81.2%"], ["Output (ripple) frequency for 50 Hz", "50 Hz", "100 Hz"], ["Ripple factor", "1.21 (large)", "0.48 (smaller)"]], [6.5, 5.2, 5.3])
N.box("board", "Advantages of a full wave rectifier", ["Rectification takes place in both half cycles.", "The efficiency is higher (double).", "The ripple is smaller."])
N.example("The input frequency is 50 Hz. Find the output frequency of (a) a half wave, (b) a full wave rectifier.", ["(a) One pulse of DC for each AC cycle.", "(b) Two pulses of DC for each AC cycle."], "50 Hz; 100 Hz")
N.h2("Ripple factor")
N.figure(fig["ripple"], 6.6, "Ripple in the output of a rectifier")
N.box("def", "Ripple and ripple factor", ["<b>Ripple:</b> the small AC component present in the DC output of a rectifier.", r"\mathrm{Ripple\ factor}=\frac{\mathrm{rms\ value\ of\ AC\ component}}{\mathrm{value\ of\ DC\ component}}", "A smaller ripple factor means a more effective rectifier."])

N.h1("3. Filter Circuits")
N.box("def", "Filter", "A circuit that removes the AC component (ripple) from the output of a rectifier and allows only the DC component.")
N.figure(fig["filt"], 8, "Capacitor filter")
N.figure(fig["filtw"], 8.4, "Output with a capacitor filter")
N.bullets(["The capacitor C is connected in parallel with R_L.", "As the rectifier voltage rises, C is charged to the peak voltage V_P (point A).", "When the rectifier voltage falls, C discharges slowly through R_L. So the output falls only slightly, up to B.", "The next pulse charges C again to the peak (C). This repeats, so the output is almost steady.", "A large CR_L gives a smaller ripple."])
N.para("<b>Advantages:</b> low cost, small size, small weight. It is good for small load currents, for example in battery eliminators.")
N.box("def", "Regulated and unregulated supply", ["<b>Unregulated power supply:</b> its output voltage changes when a load is connected.", "<b>Regulated power supply:</b> its output voltage remains steady even when the load is connected. A Zener diode is commonly used."])

N.h1("4. Zener Diode")
N.h2("Junction breakdown")
N.para("When the reverse voltage of a diode crosses the breakdown voltage, the current rises sharply. An ordinary diode is damaged. There are two mechanisms:")
N.tbl([["", "Zener breakdown", "Avalanche breakdown"], ["Cause", "A strong electric field pulls electrons out of the covalent bonds", "Fast carriers hit atoms and free more carriers, which free still more"], ["Doping", "Heavy, so the depletion layer is thin", "Light, so the depletion layer is wide"], ["Voltage", "Mainly below 6 V", "Mainly above 6 V"]], [2.6, 7.2, 7.2])
N.para("In a thin depletion layer even a small reverse voltage gives a very large field, about 3 × 10^7 V/m. Both types of diode are called Zener diodes.")
N.figure(fig["zener"], 8.8, "Symbol and I–V characteristic of a Zener diode")
N.box("def", "Zener diode", "A heavily doped p–n junction diode designed to work in the breakdown region without damage.")
N.bullets(["<b>Forward bias:</b> it behaves like an ordinary diode.", "<b>Reverse bias:</b> a very small current flows until the voltage reaches the <b>Zener voltage V_Z</b>. Then the current rises steeply.", "In the breakdown region the voltage stays at V_Z, although the current changes from I_{Z(min)} to I_{Z(max)}. This makes it a voltage regulator."])
N.h2("Zener diode as a voltage regulator")
N.figure(fig["zreg"], 9.6, "Voltage regulator using a Zener diode")
N.para("The Zener diode is <b>reverse biased</b>, in parallel with the load R_L. A resistance R_S in series limits the current. The input must be greater than V_Z.")
N.eqs(r"I_S=I_Z+I_L,\qquad V_{in}=I_SR_S+V_Z,\qquad V_0=V_Z")
N.bullets(["<b>(a) Input voltage increases:</b> I_S and I_Z increase. The drop across R_S increases. The voltage across the Zener and the load stays V_Z.", "<b>(b) Load resistance decreases:</b> the load current I_L increases. I_Z decreases by the same amount. I_S does not change, so V_0 does not change.", "<b>(c) No load:</b> I_L = 0. All the current flows through the Zener. The power dissipated in it is maximum. R_S must be chosen for this case."])
N.derivation("Working range (without load)", ["Smallest input, when the Zener current is minimum:", r"V_{in(low)}=I_{Z(min)}\,R_S+V_Z", "Largest input, when the Zener current is maximum:", r"V_{in(high)}=I_{Z(max)}\,R_S+V_Z", "Maximum power rating of the Zener:", r"P_Z=I_{Z(max)}\,V_Z"])
N.para("If the current exceeds I_{Z(max)}, the diode is damaged by heat. This is the limitation of the circuit.")
N.para("<b>Applications:</b> voltage regulator; fixed reference voltage in transistor biasing circuits; peak clipper (limiter) in wave shaping; protecting a meter from accidental high voltage.")
N.box("remember", "Zener impedance", "V_Z is not perfectly constant. The diode has a small internal resistance R_Z (Zener impedance), so V_Z changes slightly with the current.")
N.example("A 5.0 V stabilized supply is made from a 12 V DC source. The maximum power P_Z of the Zener is 2.0 W. Find (a) the maximum Zener current, (b) the minimum R_S, (c) the load current for 1 kΩ, (d) the Zener current at full load.", [r"I_{Z(max)}=\frac{P_Z}{V_Z}=\frac{2.0}{5.0}=0.4\;\mathrm{A}", r"R_S=\frac{V_{in}-V_Z}{I_Z}=\frac{12-5}{0.4}=17.5\;\Omega", r"I_L=\frac{V_Z}{R_L}=\frac{5.0}{1000}=5\;\mathrm{mA}", "I_Z = I_S – I_L = 400 – 5"], "400 mA; 17.5 Ω; 5 mA; 395 mA")
N.box("act", "Can you tell?", ["<b>How does a phone charger give 5 V from 230 V?</b> A transformer (a small high frequency one in modern chargers) steps the voltage down. Diodes rectify it, a capacitor filters it and a regulator keeps it at 5 V.", "<b>Why is a series resistance used with a Zener diode?</b> In breakdown the resistance of the Zener is very small. R_S limits the current to a safe value. It also takes the additional voltage V_{in} – V_Z."])

N.h1("5. Photodiode")
N.box("def", "Photodiode", "A special p–n junction diode, used in reverse bias, that converts light energy into an electric signal. It is also called a photodetector or photosensor.")
N.figure(fig["photod"], 13.6, "Photodiode: symbol and working")
N.para("<b>Structure:</b> the junction is inside a glass case, so that only the junction is exposed to light. The other parts are painted or covered. A silicon nitride coating reduces the reflection.")
N.para("<b>Working:</b>")
N.bullets(["In reverse bias a very small current flows even without light. It is due to minority carriers (electrons in the p-region, holes in the n-region). This is the <b>dark current</b>.", "Light with photon energy hν greater than the band gap E_g produces electron–hole pairs in the depletion region.", "The electric field of the junction separates them. The electrons go to the n-side and the holes to the p-side.", "So the reverse current increases. It is proportional to the intensity of the light, and it almost does not depend on the reverse voltage."])
N.figure(fig["pdiv"], 13, "(a) I–V characteristics for increasing intensity; (b) reverse current against intensity")
N.para("Total current = photocurrent + dark current. The sensitivity is better when the dark current is small. At very high intensity the current reaches the <b>saturation current</b>. The <b>dark resistance</b> R_d is the resistance of the photodiode when no light falls on it:")
N.eqs(r"R_d=\frac{\mathrm{maximum\ reverse\ voltage}}{\mathrm{dark\ current}}")
N.tbl([["Advantages", "Disadvantages"], ["Quick response and high speed", "Properties depend on the temperature"], ["Linear response", "Small reverse current for low intensity"], ["Light weight, small, low cost", ""], ["Wide spectral response: silicon responds from 190 nm (UV) to 1100 nm (IR)", ""]], [10, 7])
N.para("<b>Applications:</b> counters and switches, burglar alarms, detection of visible and invisible radiation, fast switching circuits, optical fibre communication, optocouplers (electrical isolation between two circuits), light meters, fire and smoke detectors.")

N.h1("6. Solar Cell (Photovoltaic Cell)")
N.box("def", "Solar cell", "A p–n junction that converts light energy directly into electrical energy by the photovoltaic effect. No battery is needed.")
N.para("Solar devices are of two types. <b>Photothermal</b> devices change solar energy into heat (solar water heater). <b>Photovoltaic</b> devices change it into electricity.")
N.figure(fig["solar"], 10, "Structure of a solar cell and separation of the carriers")
N.bullets(["The <b>n-region</b> faces the Sun. It is very thin, so that light reaches the depletion region.", "The <b>p-region</b> (base) is thick.", "An <b>antireflection coating</b> allows visible light to enter. It also reflects infrared and prevents heating.", "The front and rear metal contacts take the current out."])
N.para("<b>Working – three steps:</b>")
N.numbered(["<b>Generation:</b> photons with energy greater than E_g produce electron–hole pairs in the depletion region.", "<b>Separation:</b> the electric field of the junction sweeps electrons to the n-side and holes to the p-side, before they can recombine.", "<b>Collection:</b> the n-side becomes negative and the p-side positive. This is the photovoltage. If a load is connected, a current flows (<b>light-generated current</b>)."])
N.figure(fig["solariv"], 7.4, "Characteristic of a solar cell")
N.bullets(["<b>Short circuit current I_{sc}:</b> the current when V = 0. The power is zero.", "<b>Open circuit voltage V_{oc}:</b> the voltage when I = 0. The power is zero.", "In between there is a point where the power P = VI is maximum.", "A solar cell gives current to the load and does not take it. So on the usual axes its curve lies in the <b>fourth quadrant</b>."])
N.h2("Material for solar cells")
N.bullets(["Band gap between 1.0 eV and 1.8 eV.", "High optical absorption.", "Good electrical conductivity.", "Easy availability."])
N.tbl([["Material", "Si", "GaAs", "CdTe", "CuInSe₂"], ["Band gap (eV)", "1.1", "1.43", "1.45", "1.04"]], [5, 3, 3, 3, 3])
N.para("<b>Uses:</b> charging batteries in the daytime for use at night; supply at remote places; satellites and space stations; calculators; traffic signals; lux meters. They do not pollute, need little maintenance and last long. The installation cost is high and the efficiency is low.")
N.tbl([["Photodiode", "Solar cell"], ["Used in reverse bias", "Used without any bias"], ["Detects light", "Produces electrical power"], ["Small area", "Large area"], ["Signal current is a few µA", "Current can be large"]], [8.5, 8.5])

N.h1("7. Light Emitting Diode (LED)")
N.box("def", "LED", "A forward biased p–n junction diode that emits light when a sufficient current passes through it.")
N.figure(fig["ledf"], 14.2, "LED: symbol, structure and working")
N.para("<b>Structure:</b> the n-region is heavily doped. The junction is in a transparent dome-shaped epoxy case. The dome works as a lens and the cup as a reflector. The longer leg is the anode (+).")
N.para("<b>Working:</b> in forward bias, electrons from the n-side and holes from the p-side come to the junction and recombine. The electron falls from the conduction band to the valence band, and the energy is given out as a photon:")
N.eqs(r"h\nu\approx E_g\qquad\Rightarrow\qquad\lambda\approx\frac{hc}{E_g}")
N.bullets(["The <b>colour</b> depends on the band gap, that is, on the material.", "The <b>brightness</b> is proportional to the forward current.", "In Si and Ge this energy is given out mostly as heat. So LEDs are made of compound semiconductors."])
N.tbl([["Material", "Colour"], ["Aluminium gallium arsenide (AlGaAs)", "Infrared"], ["Gallium arsenic phosphide (GaAsP)", "Red or yellow"], ["Aluminium gallium phosphide (AlGaP)", "Red or green"], ["Zinc selenide (ZnSe)", "Blue"]], [10, 7])
N.figure(fig["lediv"], 7.6, "I–V characteristics of LEDs of different colours (schematic)")
N.box("remember", "Always use a series resistance", "The current rating of an LED is only a few tens of mA. Its forward voltage is about 1.5 to 3.5 V, more than that of an ordinary diode. A suitable resistance must be connected in series.")
N.tbl([["Advantages", "Disadvantages"], ["Energy efficient (about 135 lumen/watt)", "Blue light can be harmful to the eyes"], ["Long life, 50000 hours or more", "Depends on the temperature"], ["Rugged: no filament, tube or bulb to break", "Sensitive to voltage changes"], ["No warm-up time", "High initial cost"], ["No mercury; brightness and colour can be controlled", ""]], [10, 7])
N.para("<b>Applications:</b> indicator lamps, street and home lighting, LED television, phone display, vehicle head lamps, burglar alarms, counters, optical communication.")
N.figure(fig["seven"], 8.4, "Seven segment display: seven LEDs A to G")
N.box("act", "White LED", "Shuji Nakamura was one of the inventors of the blue LED (Nobel Prize 2014, shared). A common white LED is a blue LED coated with a yellow phosphor. The phosphor changes a part of the blue light into yellow. Blue and yellow together appear white.")

N.h1("8. Bipolar Junction Transistor (BJT)")
N.box("def", "Junction transistor", "A semiconductor device with two p–n junctions and three terminals. The current is carried by both electrons and holes, so it is called <b>bipolar</b>.")
N.figure(fig["bjtsym"], 14.4, "Symbols and structure of n-p-n and p-n-p transistors")
N.para("The arrow is on the <b>emitter</b>. It shows the direction of the conventional current. In n-p-n it points <b>outward</b>, away from the base. In p-n-p it points <b>inward</b>.")
N.tbl([["Region", "Size", "Doping", "Work"], ["Emitter (E)", "Thick", "Heavy", "Supplies the majority carriers"], ["Base (B)", "Very thin", "Light", "Passes most carriers to the collector"], ["Collector (C)", "Thickest, large area", "Moderate", "Collects the carriers; gives out the heat"]], [3.5, 4, 3, 6.5])
N.figure(fig["analogy"], 7.6, "Two-diode analogy")
N.para("A transistor looks like two diodes joined back to back. But two separate diodes joined in this way do <b>not</b> work as a transistor, because the base must be very thin.")
N.h2("Biasing")
N.bullets(["<b>Emitter–base junction: forward biased.</b> It has a low resistance.", "<b>Collector–base junction: reverse biased.</b> It has a high resistance."])
N.tbl([["E–B junction", "C–B junction", "State", "Use"], ["Forward", "Reverse", "Active", "Amplifier"], ["Forward", "Forward", "Saturation", "Switch ON"], ["Reverse", "Reverse", "Cut-off", "Switch OFF"]], [4, 4, 4, 5])
N.para("The last two rows answer <b>“Use your brain power”</b>: with both junctions forward biased the transistor is fully ON. With both reverse biased no current flows.")
N.h2("Working of an n-p-n transistor")
N.figure(fig["bjtwork"], 11.4, "Flow of electrons and currents in an n-p-n transistor")
N.numbered(["The forward bias (more than 0.6 to 0.7 V for silicon) pushes a large number of electrons from the emitter into the base. This makes the emitter current I_E.", "The base is thin and lightly doped. So only about 5% of the electrons recombine there. They make the small base current I_B.", "The remaining 95% diffuse to the collector junction. Its electric field pulls them into the collector. They make the collector current I_C."])
N.eqs(r"I_E=I_B+I_C,\qquad I_C\approx I_E")
N.para("A p-n-p transistor works in the same way. The carriers are holes and the battery polarities are reversed.")
N.h2("Three configurations")
N.figure(fig["configs"], 14, "Common emitter, common base and common collector")
N.para("The terminal common to the input and the output gives the name. CE is used most, because it gives a large current gain and the largest power gain.")
N.derivation("Current gains α and β", [r"\alpha_{DC}=\frac{I_C}{I_E}\;\;\mathrm{(common\ base)},\qquad\beta_{DC}=\frac{I_C}{I_B}\;\;\mathrm{(common\ emitter)}", "Relation: divide I_E = I_B + I_C by I_C:", r"\frac{I_E}{I_C}=\frac{I_B}{I_C}+1\;\Rightarrow\;\frac{1}{\alpha}=\frac{1}{\beta}+1", r"\alpha=\frac{\beta}{1+\beta},\qquad\beta=\frac{\alpha}{1-\alpha}"])
N.bullets(["α is a little less than 1 (0.95 to 0.99).", "β is large, 20 to 200. If β = 100, a change of 1 µA in I_B changes I_C by 100 µA. So a small base current controls a large collector current."])

N.h1("9. Characteristics in the CE Configuration")
N.figure(fig["cecircuit"], 10, "Circuit to study the CE characteristics of an n-p-n transistor")
N.figure(fig["cechar"], 14.4, "CE characteristics: (a) input, (b) output")
N.h2("Input characteristic: I_B against V_{BE} at constant V_{CE}")
N.para("I_B is almost zero until V_{BE} crosses the barrier potential. Then it rises steeply, as in a forward biased diode. The <b>input resistance</b> r_i (dynamic) is:")
N.eqs(r"r_i=\left(\frac{\Delta V_{BE}}{\Delta I_B}\right)_{V_{CE}}")
N.h2("Output characteristic: I_C against V_{CE} at constant I_B")
N.bullets(["In the <b>active region</b> I_C hardly depends on V_{CE}. It depends on I_B.", "For small V_{CE} (saturation region) I_C rises quickly.", "For I_B = 0 the transistor is in cut-off.", "The <b>output resistance</b> r_o (dynamic) is large, because the curves are almost flat:"])
N.eqs(r"r_o=\left(\frac{\Delta V_{CE}}{\Delta I_C}\right)_{I_B}")

N.box("board", "Corrections to the textbook", ["Eq. (16.6) is printed as β = α/(α – 1). This would be negative. The correct relation is β = α/(1 – α).", "In Fig. 16.23 (input characteristic) the horizontal axis must be V_{BE}, not V_{CE}. Fig. 16.24 is the <b>output</b> characteristic.", "In the photodiode section, holes are the minority carriers in the <b>n-region</b>, not in the p-region."])
N.h1("10. Transistor as an Amplifier")
N.box("def", "Amplifier", "A device that increases the amplitude of an alternating signal (voltage, current or power).")
N.figure(fig["amp"], 11, "Common emitter amplifier")
N.derivation("Voltage gain", ["<b>Without signal</b> (v_i = 0), by Kirchhoff’s law for the output and the input loop:", r"V_{CC}=V_{CE}+I_CR_L,\qquad V_{BB}=V_{BE}+I_BR_B", "<b>With signal,</b> the base current changes by ΔI_B. R_B is small, so", r"v_i=\Delta I_B(R_B+r_i)\approx r_i\,\Delta I_B", "The change ΔI_B produces a larger change in the collector current. AC current gain:", r"\beta_{AC}=\frac{\Delta I_C}{\Delta I_B}=\frac{i_c}{i_b}", "V_{CC} is constant, so its change is zero:", r"0=\Delta V_{CE}+R_L\Delta I_C\;\Rightarrow\;v_o=\Delta V_{CE}=-\beta_{AC}R_L\,\Delta I_B", r"A_v=\frac{v_o}{v_i}=-\frac{\beta_{AC}R_L}{r_i}"])
N.bullets(["The <b>negative sign</b> means the output is in opposite phase to the input (180° phase difference). When I_C increases, the drop across R_L increases and V_{CE} decreases.", "<b>Power gain</b> (magnitude): A_p = β_{AC} × A_v.", "The capacitor C in the output blocks DC and passes only the amplified AC signal."])
N.box("act", "Use your brain power", "<b>A transistor amplifies power. Why is it not used to generate power?</b> The additional energy does not come from the transistor. It comes from the DC supply V_{CC}. The transistor only controls the flow of this energy according to the input. By conservation of energy it cannot generate power.")
N.example("In a CE amplifier β = 100, R_L = 2 kΩ and r_i = 1 kΩ. Find the voltage gain and the power gain.", [r"|A_v|=\frac{100\times 2000}{1000}=200", "A_p = 100 × 200"], "Voltage gain 200 (phase reversed); power gain 20000")

N.h1("11. Logic Gates")
N.figure(fig["signals"], 10.6, "Analog and digital signals")
N.bullets(["<b>Analog signal:</b> varies continuously, for example a sine wave.", "<b>Digital signal:</b> has only two values: low (0 V, written 0) and high (5 V, written 1).", "<b>Digital electronics:</b> the branch that deals with digital circuits."])
N.box("def", "Three terms", ["<b>Logic gate:</b> a digital circuit with one or more inputs but only one output, which follows a logical relation between them.", "<b>Truth table:</b> a table of all possible inputs and the corresponding outputs.", "<b>Boolean expression:</b> the mathematical statement of the relation between the inputs and the output."])
N.figure(fig["gates"], 13.6, "Symbols and Boolean expressions of the logic gates")
N.tbl([["Gate", "Rule", "Remember"], ["NOT", "Output is the opposite of the input", "Inverter"], ["OR", "1 if any input is 1", "Logical addition"], ["AND", "1 only if all inputs are 1", "Logical multiplication"], ["NAND", "0 only if all inputs are 1", "AND followed by NOT"], ["NOR", "1 only if all inputs are 0", "OR followed by NOT"], ["X-OR", "1 only if the two inputs are different", "Compares two inputs"]], [3, 8, 6])
N.h2("Truth tables")
N.tbl([["A", "B", "OR", "AND", "NAND", "NOR", "X-OR"]] + [[str(a), str(b)] + [str(TT[k][i]) for k in ("OR", "AND", "NAND", "NOR", "X-OR")] for i, (a, b) in enumerate(AB)], [2, 2, 2.6, 2.6, 2.6, 2.6, 2.6])
N.para("<b>NOT gate:</b> A = 0 gives Y = 1; A = 1 gives Y = 0. <b>X-OR gate:</b> its full Boolean expression is")
N.eqs(r"Y=A\oplus B=\overline{A}\cdot B+A\cdot\overline{B}")
N.figure(fig["switches"], 9.6, "AND and OR explained with switches (1 = closed switch, glowing lamp)")
N.h2("Universal gates")
N.para("NAND and NOR are called <b>universal gates</b>, because every other gate can be made by using only NAND gates or only NOR gates.")
N.figure(fig["universal"], 13.6, "NOT, AND and OR gates made only of NAND gates")
N.box("exam", "De Morgan’s theorems", [r"\overline{A\cdot B}=\overline{A}+\overline{B},\qquad\overline{A+B}=\overline{A}\cdot\overline{B}", "They change a NAND into an OR with inverted inputs, and a NOR into an AND with inverted inputs."])

N.h1("12. Textbook Exercise – Answers")
N.h2("Q1. Multiple choice questions")
N.qa([("(i) In a BJT the largest current flows", "<b>(A) in the emitter</b>. I_E = I_B + I_C."), ("(ii) A series resistance in the Zener circuit is used to", "<b>(B) protect the Zener</b>."), ("(iii) An LED emits visible light when its", "<b>(C) holes and electrons recombine</b>."),
      ("(iv) A solar cell operates on the principle of", "<b>(C) photovoltaic action</b>."), ("(v) A logic gate is an electronic circuit which", "<b>(A) makes logical decisions</b>.")])
N.h2("Q2. Answer in brief")
N.qa([("(i) Why is the base thin and lightly doped?", "So that very few carriers recombine in it. Then most of them (about 95%) reach the collector, I_B is small and the current gain is large."),
      ("(ii) How is a Zener diode different from an ordinary diode?", "It is heavily doped, has a thin depletion layer and a sharp, low breakdown voltage. It works in the breakdown region without damage. An ordinary diode is damaged there."),
      ("(iii) On what does the wavelength of light from an LED depend?", "On the band gap of the material, λ ≈ hc/E_g. The band gap depends on the materials used and their proportion."),
      ("(iv) Why is a photodiode operated in reverse bias?", "In reverse bias the current without light is very small. So even a small change in the light produces a clear change in the current. The depletion layer is also wider and the response is faster."),
      ("(v) Principle and uses of a solar cell", "Photovoltaic effect: light produces electron–hole pairs, and the field of the junction separates them and gives an emf. Uses: section 6.")])
N.h2("Q3 to Q17")
N.qa([("Q3. Half wave rectifier. Frequency of the ripple?", "See section 2. The ripple frequency is equal to the frequency of the input: <b>50 Hz</b>."), ("Q4. Why do we need filters in a power supply?", "The output of a rectifier is pulsating. Electronic circuits need steady DC. The filter removes the AC component (ripple)."),
      ("Q5 to Q10. Full wave rectifier, Zener regulator, Zener characteristic, LED, solar cell, photodiode", "See sections 2, 4, 4, 7, 6 and 5."),
      ("Q11, Q12. Logic gate, truth table, Boolean expression; AND gate", "See section 11. For AND: Y = A·B; the output is 1 only for A = B = 1."),
      ("Q13. Uses of logic gates. Why is NOT called an inverter?", "They are used in computers, calculators, digital watches, alarms and control circuits. A NOT gate gives the opposite of its input (0 → 1, 1 → 0), so it is called an inverter."),
      ("Q14. Boolean expressions of OR, AND and NAND", [r"Y=A+B,\qquad Y=A\cdot B,\qquad Y=\overline{A\cdot B}"]),
      ("Q15. Why are the emitter, base and collector doped differently?", "The emitter is heavily doped to supply many carriers. The base is lightly doped to reduce recombination. The collector is moderately doped to collect the carriers and to withstand the reverse voltage."),
      ("Q16. Biasing for a transistor amplifier", "Emitter–base junction forward biased, collector–base junction reverse biased (active region)."), ("Q17. Define α and β and derive the relation", "See section 8.")])
N.h2("Q18 to Q20. Numerical problems")
N.qa([("Q18. α = 0.967, I_E = 10 mA. Base current?", "I_C = αI_E = 9.67 mA. I_B = I_E – I_C = <b>0.33 mA</b>"), ("Q19. I_E = 10 mA, I_C = 9.8 mA. Base current?", "I_B = 10 – 9.8 = <b>0.2 mA</b>"), ("Q20. I_E = 6.28 mA, I_C = 6.20 mA. α?", "α = 6.20/6.28 = <b>0.987</b>")])

N.h1("13. Quick Revision")
N.tbl([["Device", "Bias", "Main point"], ["Rectifier diode", "Forward in one half cycle", "AC → pulsating DC"], ["Zener diode", "Reverse (breakdown)", "V_0 = V_Z; I_S = I_Z + I_L"], ["Photodiode", "Reverse", "Current ∝ intensity"], ["Solar cell", "None", "Light → electricity; I_{sc}, V_{oc}"], ["LED", "Forward", "hν ≈ E_g"], ["Transistor", "E–B forward, C–B reverse", "I_E = I_B + I_C; β = α/(1 – α)"], ["CE amplifier", "Active region", "A_v = –βR_L/r_i; A_p = βA_v"]], [4, 5.5, 7.5])
N.box("exam", "CET / NEET / JEE corner", ["Average output voltage: half wave V_P/π, full wave 2V_P/π. Bridge rectifier: 4 diodes, no centre tap.", "β = 49 for α = 0.98 and β = 19 for α = 0.95.", "The minimum photon energy a photodiode can detect is E_g: λ_{max} (nm) = 1240/E_g (eV). An LED with E_g = 1.9 eV emits 650 nm (red).", "Transistor as a switch: cut-off = OFF, saturation = ON. As an amplifier: active region."])

N.h1("14. Practice MCQs"); N.n = 0
N.mcqs([("The ripple frequency of a full wave rectifier for 50 Hz input is", ["25 Hz", "50 Hz", "100 Hz", "200 Hz"], "c"),
        ("In a capacitor filter the capacitor is connected", ["series with load", "parallel to load", "before diode", "in the mains"], "b"),
        ("A Zener diode as a voltage regulator is used in", ["forward bias", "reverse bias", "no bias", "any bias"], "b"),
        ("Zener breakdown occurs in a diode that is", ["lightly doped", "heavily doped", "undoped", "heated"], "b"),
        ("A photodiode is used in", ["forward bias", "reverse bias", "no bias", "breakdown"], "b"),
        ("The colour of an LED depends on the", ["current", "size", "band gap", "battery"], "c"),
        ("The most heavily doped region of a transistor is the", ["emitter", "base", "collector", "junction"], "a"),
        ("If α = 0.98, then β is", ["0.49", "49", "98", "50"], "b"),
        ("In a CE amplifier the phase difference between input and output is", ["0°", "90°", "180°", "270°"], "c"),
        ("Which is a universal gate?", ["OR", "AND", "NOT", "NAND"], "d"),
        ("The output of an X-OR gate is 1 when the inputs are", ["both 0", "both 1", "different", "equal"], "c"),
        ("The Boolean expression of a NOR gate is", ["Y = A + B", "Y = A·B", "Y = NOT (A + B)", "Y = NOT (A·B)"], "c")])
N.answer_key()
finish(N, "P12_Ch16_Semiconductor_Devices", "Semiconductor Devices – Notes", ["Knee voltage", "Breakdown voltage", "Transformer", "Rectification", "Half wave rectifier", "Full wave rectifier", "centre tap", "Maximum efficiency", "Ripple factor", "Filter", "capacitor", "Regulated power supply", "Unregulated", "Zener breakdown", "Avalanche breakdown", "Zener voltage", "voltage regulator", "power rating", "Zener impedance", "Photodiode", "dark current", "saturation current", "Dark resistance", "optocouplers", "Solar cell", "Photothermal", "antireflection coating", "light-generated current", "Short circuit current", "Open circuit voltage", "Band gap", "LED", "recombine", "GaAsP", "Seven segment display", "White LED", "phosphor", "bipolar", "Emitter", "Base", "Collector", "Two-diode analogy", "Saturation", "Cut-off", "Common emitter", "common base", "common collector", "Current gains", "Input characteristic", "Output characteristic", "Input resistance", "Output resistance", "Amplifier", "Voltage gain", "Power gain", "Analog signal", "Digital signal", "Logic gate", "Truth table", "Boolean expression", "Inverter", "NAND", "NOR", "X-OR", "universal gates"])
