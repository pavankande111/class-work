"""Gurukul NOTES – Std 10 Science & Technology Part 1, Ch 4 Effects of Electric Current."""
import os, sys, tempfile, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import n04_s1_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- checks ----------------
close = lambda a, b, t=1e-6: abs(a - b) <= t
assert 220 ** 2 / 22 == 2200 and 220 ** 2 / 11 == 4400                      # Ex 1
assert math.sqrt(400 * 9) == 60                                              # Ex 2
assert 1100 / 220 == 5 and 330 / 220 == 1.5 and 220 / 5 == 44 and close(220 / 1.5, 146.67, 0.01)   # Ex 3
assert close(220 * 0.45, 99) and close(99 * 10 / 1000, 0.99)                 # Ex 4
assert 1000 * 3600 == 3.6e6
assert close(100 / 3 ** 2, 11.11, 0.01)                                      # 12a
assert close((100 + 60) / 220, 0.727, 0.001)                                 # 12b
assert 500 * 0.5 == 250 and close(600 * 20 / 60, 200)                        # 12c (Wh)
assert 1.1 * 2 * 30 == 66.00000000000001 or close(1.1 * 2 * 30, 66) ; assert close(1.1 * 2 * 30 * 5, 330)  # 12d
assert 1 / 50 == 0.02

N = Notes("SCIENCE & TECHNOLOGY – I", "Ch4", class_label="10")
N.title("Chapter 4 : Effects of Electric Current", "Complete notes for SSC Board  •  with CET / NEET / JEE foundation points")
N.box("key", "Chapter at a glance", ["Energy transfer in an electric circuit  •  Electric power P = VI  •  Joule’s law of heating H = I<sup>2</sup>Rt",
      "Heating effect and its uses (heater, bulb, fuse); kWh (unit); short circuit, overloading, MCB",
      "Magnetic effect: Oersted; field of straight wire, loop and solenoid; right hand thumb rule",
      "Force on a current-carrying conductor; Fleming’s left hand rule; electric motor; galvanometer",
      "Electromagnetic induction (Faraday); Fleming’s right hand rule; AC and DC; AC and DC generators"])
N.box("remember", "Can you recall?", ["<b>Conductor</b> allows current to pass easily (metals); <b>insulator</b> does not (rubber, plastic, dry wood) – tested by putting it in a circuit with a bulb.",
      "We do not get a shock on lifting an iron piece from the ground because <b>no potential difference</b> is applied across it – no current flows through our body.",
      "Objects become charged by <b>transfer of negatively charged particles (electrons)</b>."])
N.figure(fig["circuit"], 9.5, "Energy transfer in an electric circuit")

# ---------------- 1 ----------------
N.h1("1. Energy Transfer in an Electric Circuit and Electric Power")
N.bullets(["In the circuit, A is connected to the <b>positive</b> terminal and B to the <b>negative</b> terminal of the cell, so the potential at A is higher than at B.",
           "When charge Q flows from A to B, <b>work V<sub>AB</sub>Q</b> is done on it (Std 9, Ch 3). The energy comes from the <b>cell</b>, which gives it through the charge to the resistor.",
           "The resistor converts this energy into <b>heat</b> – its temperature rises. If the resistor is replaced by a <b>motor</b>, the energy becomes <b>mechanical (kinetic) energy</b>."])
N.derivation("Derivation: electric power and Joule’s law of heating", [
    "Energy given in time t = V<sub>AB</sub>Q.  Electric power = energy / time:",
    ("eq", r"$P = \dfrac{V_{AB}\,Q}{t} = V_{AB}\,I \qquad (\because\ I = Q/t)$"),
    "Heat produced in the resistor in time t:",
    ("eq", r"$H = P \times t = V_{AB}\, I\, t$"),
    "Using Ohm’s law V<sub>AB</sub> = IR:",
    ("eq", r"$H = I^2 R\, t = \dfrac{V_{AB}^2}{R}\, t$"),
    "<b>H = I<sup>2</sup>Rt is called Joule’s law of heating.</b>  (The textbook’s eq. (4) should read H = V<sup>2</sup>t/R.)"])
N.box("def", "Unit of electric power", ["P = V × I → 1 volt × 1 ampere = (1 J/1 C) × (1 C/1 s) = <b>1 J/s = 1 watt (W)</b>.",
      "<b>Think about it:</b> mechanical power = work / time = force × velocity – written just like electrical power = energy / time = V × I.",
      "Useful forms: <b>P = VI = I<sup>2</sup>R = V<sup>2</sup>/R</b>."])

# ---------------- 2 ----------------
N.h1("2. Heating Effect of Electric Current")
N.bullets(["When current flows through a resistor, <b>heat is produced</b> in it – the <b>heating effect of electric current</b>.",
           "Used in water boiler, electric cooker, iron, heater, toaster and electric bulb. Conductors of <b>high resistivity</b> are used.",
           "<b>Nichrome</b> (alloy) coil – heater/cooker: high resistivity, high melting point, does not oxidise easily when red hot.",
           "<b>Tungsten</b> wire – electric bulb: gets heated to nearly <b>3400 °C</b> and emits light (it also radiates some heat). Tungsten has a very high melting point (about 3422 °C)."])
N.figure(fig["bulb"], 9.0, "Construction of an electric (incandescent) bulb")
N.box("remember", "Always remember – the commercial unit kWh", ["1 W is a small unit, so 1 kW = 1000 W is used.  Energy = power × time.",
      "<b>1 kWh = 1 kilowatt hour = 1000 W × 3600 s = 3.6 × 10<sup>6</sup> J.</b>",
      "<b>Find out:</b> the electricity bill shows consumption in <b>‘units’</b>; <b>1 unit = 1 kWh</b>."])
N.h2("Short circuit, fuse, overloading and MCB")
N.bullets(["Home wiring has <b>live, neutral and earth</b> wires. Live and neutral have a potential difference of <b>220 V</b>; earth is connected to the ground.",
           "<b>Short circuit:</b> due to a fault, or when the plastic insulation of live and neutral wires wears off, the two wires touch; resistance becomes very low and a <b>very large current</b> flows, producing a lot of heat – nearby wood, cloth, plastic may catch fire.",
           "<b>Fuse wire</b> (low melting point) is put in series: when a high current flows it <b>melts and breaks the circuit</b>, preventing mishap.",
           "<b>Overloading:</b> in summer evenings many lights, fans, ACs are used together; the transformer supplies excessive current and if its capacity is insufficient its fuse melts and supply shuts down.",
           "<b>MCB (miniature circuit breaker)</b>: a switch that <b>opens automatically</b> when the current suddenly increases. MCBs are used in homes; the usual fuse wire is used for the entire house."])
N.h2("Solved examples (textbook)")
N.example("A 6 m nichrome wire coil has resistance 22 Ω and is connected to 220 V. Will we get more heat if it is cut to half its length and made into a coil?",
          ["Whole wire: P = V<sup>2</sup>/R = (220)<sup>2</sup>/22 = <b>2200 W</b>.", "Half wire: R = 11 Ω (R ∝ length), P = (220)<sup>2</sup>/11 = <b>4400 W</b>."],
          "Yes – the half-length coil gives double the heat (at the same voltage, P ∝ 1/R).")
N.example("A cell connected to a 9 Ω resistance produces 400 J of heat per second. Find the potential difference.",
          ["P = 400 J/1 s = 400 W;  P = V<sup>2</sup>/R → 400 = V<sup>2</sup>/9 → V<sup>2</sup> = 3600."], "V = √3600 = 60 V")
N.example("An iron uses 1100 W at high setting and 330 W at low setting on 220 V. Find the current and resistance in each case.",
          ["High: I<sub>1</sub> = P/V = 1100/220 = <b>5 A</b>;  R<sub>1</sub> = V/I<sub>1</sub> = 220/5 = <b>44 Ω</b>.",
           "Low: I<sub>2</sub> = 330/220 = <b>1.5 A</b>;  R<sub>2</sub> = 220/1.5 ≈ <b>146.7 Ω</b> (book: 146 Ω)."], "5 A, 44 Ω and 1.5 A, ≈146.7 Ω")
N.example("A tungsten bulb on 220 V draws 0.45 A. Find its power and the units consumed in 10 hours.",
          ["P = VI = 220 × 0.45 = <b>99 W</b>.", "Energy = 99 W × 10 h = 990 Wh = <b>0.99 kWh</b>."], "99 W; 0.99 unit")

# ---------------- 3 ----------------
N.h1("3. Magnetic Effect of Electric Current")
N.activity("Oersted’s experiment", ["Connect a thick straight copper wire AB in a circuit with a plug key and keep a <b>magnetic needle</b> near (below/parallel to) the wire.",
           "Key open → needle points north–south. Key closed → <b>needle deflects</b>. Reverse the cell connections → needle deflects in the <b>opposite direction</b>.",
           "<b>Conclusion:</b> a current produces a magnetic field; electricity and magnetism are closely related."])
N.box("def", "Introduction to scientist – Hans Christian Oersted (1777–1851)", ["In <b>1820</b> he observed that a magnetic needle near a current-carrying wire turns through an angle, and pointed out the relation between electricity and magnetism (electromagnetism).",
      "In his honour the unit of intensity of magnetic field is called the <b>oersted</b>."])
N.h2("(a) Magnetic field around a straight conductor")
N.bullets(["Pass a thick copper wire vertically through a cardboard and send a large current (≈ 1 A or more). A magnetic needle at different points stands in different directions; <b>iron filings arrange themselves in concentric circles</b> around the wire (along the magnetic lines of force).",
           "Increasing the current → stronger field (needle deflects more); moving away from the wire → weaker field."])
N.figure(fig["straight"], 14.5, "Magnetic field of a straight current-carrying conductor and the right hand thumb rule")
N.box("remember", "Always remember", ["A magnetic field is produced around a straight current-carrying conductor. For the same current, the field <b>reduces as the distance increases</b> – so the concentric circles are drawn <b>bigger and farther apart</b> away from the wire.",
      "If the current is increased, the intensity of the magnetic field increases."])
N.box("key", "Right hand thumb rule", ["Imagine holding the conductor in your <b>right hand</b> with the <b>thumb pointing in the direction of the current</b>; the direction in which the <b>fingers curl</b> gives the direction of the <b>magnetic lines of force</b>.",
      "<b>Find out:</b> it is also called <b>Maxwell’s cork-screw rule</b> – if a right-handed cork-screw is driven forward in the direction of the current, the direction of rotation of its handle gives the direction of the magnetic field."])
N.h2("(b) Magnetic field due to a current in a circular loop")
N.bullets(["Near every point of the loop (e.g. P and Q) the lines of force are concentric circles, becoming bigger away from the wire.",
           "Towards the centre of the loop the circles become so big that their arcs are <b>almost straight lines</b>; by the right hand thumb rule <b>every part of the loop contributes field at the centre in the same direction</b>.",
           "Field depends on the current; with <b>n turns</b>, the field is <b>n times</b> that of a single loop."])
N.figure(fig["loop"], 9.5, "Magnetic field due to a current through a circular loop")
N.h2("(c) Magnetic field due to a current in a solenoid")
N.bullets(["<b>Solenoid:</b> an insulated (resistive-coated) copper wire wound in a chain of loops like a spring.",
           "The field pattern of a current-carrying solenoid is <b>very similar to that of a bar magnet</b>; one end acts as a <b>north pole</b> and the other as a <b>south pole</b>.",
           "Inside the solenoid the lines of force are <b>parallel</b> → the field is <b>uniform</b> inside."])
N.figure(fig["solenoid"], 11.0, "Magnetic lines of force of a current-carrying solenoid")
N.table([["Solenoid", "Bar magnet"], ["Field produced only while current flows (temporary)", "Permanent field"], ["Strength can be changed by current / number of turns / soft iron core", "Fixed strength"],
         ["Polarity reverses when current is reversed", "Polarity fixed"], ["Field pattern: same as bar magnet; uniform inside", "Field lines from N to S outside"]], widths=[8.5, 8.5])
N.shade_header()

# ---------------- 4 ----------------
N.h1("4. Force on a Current-Carrying Conductor in a Magnetic Field")
N.activity("flexible wire between the poles of a horseshoe magnet", ["No current → wire stays straight (position A).",
           "Current from top to bottom → wire bends to position <b>C</b>; current reversed (bottom to top) → wire bends to position <b>B</b>.",
           "Reversing the magnet poles also reverses the force. The force is <b>maximum when the current is perpendicular to the field</b> (zero when parallel).",
           "<b>Conclusion:</b> a force acts on a current-carrying conductor in a magnetic field; its direction is <b>perpendicular to both</b> the current and the field and depends on both directions."])
N.figure(fig["force"], 12.5, "Force acting on a current-carrying conductor in a magnetic field")
N.box("key", "Fleming’s left hand rule", ["Stretch the <b>thumb, index (fore) finger and middle finger of the left hand</b> mutually perpendicular.",
      "If the <b>index finger</b> points in the direction of the <b>magnetic field</b> and the <b>middle finger</b> in the direction of the <b>current</b>, the <b>thumb</b> gives the direction of the <b>force</b> on the conductor.",
      "Memory aid: <b>F-B-I</b> → thumb Force, index B (field), middle I (current)."])
N.figure(fig["fleming"], 13.0, "Fleming’s left hand rule and right hand rule")

# ---------------- 5 ----------------
N.h1("5. Electric Motor")
N.box("def", "Electric motor", ["A device that converts <b>electrical energy into mechanical energy</b>. Used in fans, refrigerators, mixers, washing machines, computers, pumps.",
      "<b>Principle:</b> a current-carrying conductor placed in a magnetic field experiences a force (Fleming’s left hand rule)."])
N.figure(fig["motor"], 11.5, "Electric motor – principle and working")
N.h2("Construction")
N.bullets(["A <b>rectangular loop (coil) ABCD</b> of insulated copper wire placed between the N and S poles of a magnet so that arms <b>AB and CD are perpendicular</b> to the field.",
           "The two ends of the loop are connected to the two halves <b>X and Y of a split ring</b> (commutator). The halves are insulated on the inside and tightly fitted on the <b>axle</b>.",
           "The outer conducting surfaces of X and Y touch two stationary <b>carbon brushes E and F</b>, which are connected to the battery."])
N.h2("Working")
N.numbered(["Current flows through brush E → X → <b>A → B → C → D</b> → Y → F.",
            "Field is from N to S. By Fleming’s left hand rule, the force on <b>AB is downward</b>; current in CD is opposite, so the force on <b>CD is upward</b> → the coil and axle rotate <b>anticlockwise</b>.",
            "After half a rotation, X touches F and Y touches E; current now flows <b>D → C → B → A</b>. The arm now on the left (DC) is again pushed down and the one on the right (BA) up – rotation continues anticlockwise.",
            "Thus the <b>split ring reverses the current in the loop after every half rotation</b>, keeping the rotation in one direction. Commercial motors use the same principle (many turns, soft iron core, strong electromagnets)."])
N.box("def", "Find out – why carbon brushes?", ["Carbon (graphite) is a good conductor, is soft and self-lubricating, so it keeps a <b>sliding contact</b> with the rotating rings with little friction and wear, and can be replaced easily."])
N.box("def", "Galvanometer", ["A <b>sensitive device</b> working on the principle of the electric motor. A coil between the pole pieces of a magnet carries a pointer; a small current (e.g. 1 mA) rotates the coil, and the <b>rotation is proportional to the current</b>.",
      "The pointer deflects on <b>both sides of zero</b> depending on the direction of current. <b>Voltmeter and ammeter</b> work on the same principle."])

# ---------------- 6 ----------------
N.h1("6. Electromagnetic Induction")
N.bullets(["In <b>1831 Michael Faraday</b> showed that an electric current can be produced in a conductor with the help of a <b>moving magnet</b>.",
           "<b>Experiment 1 (Fig. 4.15):</b> keep a bar magnet erect with a pole just below a copper wire connected to a galvanometer. Move the wire (A ↔ B) → galvanometer deflects. Keep the wire fixed and move the magnet → deflection again.",
           "<b>Experiment 2 (Fig. 4.16):</b> a coil connected to a galvanometer is placed near a solenoid connected to a battery and key. (a) Switching the solenoid current <b>on or off</b> → momentary deflection (opposite directions for on and off). (b), (c) Moving the current-carrying solenoid sideways, towards or away from the coil → deflection; <b>faster movement → larger deflection</b>. Increasing/decreasing the solenoid current also induces current."])
N.figure(fig["emi"], 12.0, "Electromagnetic induction with a coil, magnet and galvanometer")
N.box("def", "Faraday’s law of induction", ["<b>Whenever the number of magnetic lines of force passing through a coil changes, a current is induced in the coil.</b> This is electromagnetic induction; the current is the <b>induced current</b>.",
      "Induced current is maximum when the direction of motion of the conductor is perpendicular to the magnetic field."])
N.box("key", "Fleming’s right hand rule", ["Stretch the thumb, index finger and middle finger of the <b>right hand</b> mutually perpendicular.",
      "<b>Thumb</b> → direction of <b>motion</b> of the conductor;  <b>index finger</b> → direction of <b>magnetic field</b>;  <b>middle finger</b> → direction of <b>induced current</b>.",
      "Left hand → motor (force); right hand → generator (induced current)."])
N.box("def", "Introduction to scientist – Michael Faraday (1791–1867)", ["An experimental scientist with no formal education. As a teenager he worked in a <b>book-binding shop</b>, where reading books made him interested in science.",
      "<b>Sir Humphry Davy</b> appointed him laboratory assistant at the <b>Royal Institution, London</b>. He discovered the <b>laws of electromagnetic induction and the laws of electrolysis</b>. He refused honorary degrees offered by several universities."])

# ---------------- 7 ----------------
N.h1("7. Alternating Current (AC) and Direct Current (DC)")
N.table([["Direct current (DC)", "Alternating current (AC)"], ["Flows in <b>one direction</b> only (from cell to cell)", "Changes <b>magnitude and direction</b> after equal intervals of time"],
         ["Not oscillatory – may be steady, increasing or decreasing", "Oscillatory, <b>sinusoidal</b>; symbol ~"], ["Sources: cell, battery, DC generator", "Source: AC generator (power station)"],
         ["–", "In India: <b>frequency 50 Hz</b> (50 cycles per second, 1 cycle in 1/50 s)"],
         ["Large losses over long distance", "<b>Minimum power loss</b> in long-distance transmission; home supply is AC"]], widths=[8.5, 8.5])
N.shade_header()
N.figure(fig["acdc"], 15.0, "Graphs of alternating and direct current")

# ---------------- 8 ----------------
N.h1("8. Electric Generator")
N.box("def", "Electric generator", ["Converts <b>mechanical energy into electrical energy</b>.  <b>Principle:</b> electromagnetic induction – a coil rotated in a magnetic field has a current induced in it."])
N.figure(fig["generator"], 11.5, "AC generator")
N.h2("AC generator – construction and working")
N.bullets(["A copper coil ABCD between the pole pieces of a magnet; its two ends are connected to two <b>conducting (slip) rings R<sub>1</sub> and R<sub>2</sub></b> fixed on the axle (insulated from it).",
           "Stationary <b>carbon brushes B<sub>1</sub> and B<sub>2</sub></b> press on the rings and connect to a galvanometer (external circuit). The axle is rotated by an external machine.",
           "When AB moves up and CD moves down (clockwise rotation), by Fleming’s right hand rule current is induced <b>A → B and C → D</b>, i.e. along A → B → C → D; in the external circuit it flows from <b>B<sub>2</sub> to B<sub>1</sub></b>.",
           "After half a rotation AB and CD exchange places and the induced current is D → C → B → A. But BA is always connected to B<sub>1</sub> and DC to B<sub>2</sub>, so in the external circuit current now flows <b>B<sub>1</sub> → B<sub>2</sub></b> – opposite to before.",
           "This repeats every half rotation → <b>alternating current</b>. Using a coil of many turns gives a current several times larger."])
N.h2("DC generator (Use your brain power)")
N.bullets(["Replace the slip rings by a <b>split ring (commutator)</b> as in the motor.",
           "The arm of the coil moving <b>upward is always in contact with one brush</b> and the arm moving downward with the other brush, so the current in the external circuit is always in <b>one direction → DC</b>.",
           "Diagram: same as Fig. of the motor, with the battery replaced by a galvanometer and the axle turned from outside."])
N.table([["AC generator", "DC generator"], ["Two separate slip rings", "One split ring (commutator)"], ["Each brush is always connected to the same end of the coil", "Each brush connects to the arm moving in one particular direction"],
         ["Current in external circuit reverses every half rotation", "Current in external circuit always in one direction"]], widths=[8.5, 8.5])
N.shade_header()
N.table([["Point", "Electric motor", "Electric generator"], ["Energy conversion", "Electrical → mechanical", "Mechanical → electrical"], ["Principle", "Force on current in magnetic field", "Electromagnetic induction"],
         ["Rule", "Fleming’s left hand rule", "Fleming’s right hand rule"], ["Rings", "Split ring", "Slip rings (AC) / split ring (DC)"]], widths=[4.0, 6.5, 6.5])
N.shade_header()

# ---------------- exercise ----------------
N.h1("Textbook Exercise – Answer Points")
N.bullets(sym="▪", items=[
    "<b>Q1.</b> (a) <b>Generator</b> – fuse wire, bad conductor and rubber gloves are used for electrical safety; generator produces electricity.  (b) <b>Thermometer</b> – others are electrical measuring instruments based on the galvanometer.  (c) <b>Magnet</b> – loud speaker, microphone and electric motor are electromagnetic devices that work with electric current.",
    "<b>Q2.</b> Electric motor (Section 5) and AC generator (Section 8) – diagram, construction, working.",
    "<b>Q3.</b> (c) Generation of a current in a coil due to relative motion between the coil and the magnet.",
    "<b>Q4.</b> See the AC vs DC generator table.",
    "<b>Q5.</b> (c) Electric generator – explain with diagram.",
    "<b>Q6.</b> Short circuit – live and neutral wires touch when insulation fails or the appliance is faulty; resistance becomes very small, a very large current flows, much heat is produced and fire may break out; fuse/MCB breaks the circuit.",
    "<b>Q7.</b> (a) Tungsten has a very high melting point (≈3422 °C) and high resistivity; it can glow white-hot (≈3400 °C) without melting; coiling packs a long wire in small space.  (b) Nichrome has high resistivity and high melting point and does not oxidise (burn) easily when red hot, unlike pure metals.  (c) Copper and aluminium have very low resistivity, so little energy is lost as heat in transmission (aluminium is also light and cheap).  (d) Joule is a very small unit; household energy use is millions of joules, so the larger unit kWh (= 3.6 × 10<sup>6</sup> J) is convenient.",
    "<b>Q8.</b> (d) Concentric circles with the wire as centre, in a plane perpendicular to the conductor.",
    "<b>Q9.</b> Solenoid – definition, figure, comparison with bar magnet (table in Section 3c).",
    "<b>Q10.</b> The two hand diagrams are <b>Fleming’s left hand rule</b> (thumb – force, index – field, middle – current; used for motor) and <b>Fleming’s right hand rule</b> (thumb – motion, index – field, middle – induced current; used for generator). Identify by the hand shown.",
    "<b>Q11.</b> (a) <b>Cartridge fuse</b> – melts and breaks the circuit when excess current flows.  (b) <b>MCB</b> – switch that trips (opens) automatically on overload/short circuit and can be reset.  (c) Coil and magnet connected to a meter – set-up showing electromagnetic induction (current induced by relative motion).",
    "<b>Q12a.</b> P = I<sup>2</sup>R → R = 100/3<sup>2</sup> = 11.1 Ω ≈ <b>11 Ω</b>.",
    "<b>Q12b.</b> Total power = 160 W; I = P/V = 160/220 = <b>0.72 A</b> (I<sub>1</sub> = 0.455 A, I<sub>2</sub> = 0.273 A).",
    "<b>Q12c.</b> TV: 500 W × 0.5 h = 250 Wh; heater: 600 W × (1/3) h = 200 Wh → <b>TV set</b> uses more.",
    "<b>Q12d.</b> 1.1 kW × 2 h × 30 days (April) = 66 kWh = 66 units; cost = 66 × ₹5 = <b>₹330</b>."])
assert close(100 / 220, 0.4545, 0.0001) and close(60 / 220, 0.2727, 0.0001)

# ---------------- revision ----------------
N.h1("Formula Sheet and Quick Revision")
N.table([["Quantity", "Formula", "Unit"], ["Electric power", "P = VI = I<sup>2</sup>R = V<sup>2</sup>/R", "watt (W)"], ["Heat (Joule’s law)", "H = I<sup>2</sup>Rt = VIt = V<sup>2</sup>t/R", "joule (J)"],
         ["Electrical energy", "E = P × t", "J or kWh"], ["Commercial unit", "1 kWh = 3.6 × 10<sup>6</sup> J", "1 unit"], ["Ohm’s law", "V = IR", "Ω"], ["AC frequency (India)", "50 Hz", "1 cycle = 0.02 s"]],
        widths=[4.6, 7.2, 5.2])
N.shade_header()
N.box("board", "Board exam tips", ["Diagrams most asked: electric motor, AC generator, solenoid field, right hand thumb rule, Fleming’s rules. Label split ring / slip rings and brushes clearly.",
      "Numericals: write ‘Given’, choose P = V<sup>2</sup>/R when V is fixed (household), P = I<sup>2</sup>R when I is given; convert minutes to hours for kWh.",
      "Remember: left hand – motor; right hand – generator."])
N.box("exam", "CET / NEET / JEE corner", ["For the same voltage, a lower resistance appliance has higher power (P = V<sup>2</sup>/R); in series the higher resistance bulb glows brighter, in parallel the lower resistance (higher wattage) bulb glows brighter.",
      "Force on a conductor F = BIL sinθ (maximum at θ = 90°); magnetic field of a straight wire ∝ I/r; induced emf ∝ rate of change of magnetic flux (Faraday), direction by Lenz’s law (Std 12)."])
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Joule’s law of heating is", ["H = IRt", "H = I<sup>2</sup>Rt", "H = IR<sup>2</sup>t", "H = V/R"], "b"),
        ("1 kWh equals", ["3.6 × 10<sup>3</sup> J", "3.6 × 10<sup>5</sup> J", "3.6 × 10<sup>6</sup> J", "1000 J"], "c"),
        ("The filament of an electric bulb is made of", ["nichrome", "copper", "tungsten", "aluminium"], "c"),
        ("The magnetic field inside a long solenoid is", ["zero", "uniform", "maximum at ends", "circular"], "b"),
        ("Fleming’s left hand rule gives the direction of", ["induced current", "force on conductor", "magnetic field of wire", "emf"], "b"),
        ("The split ring in a motor", ["reverses current every half rotation", "increases speed", "produces AC", "stores charge"], "a"),
        ("Electromagnetic induction was discovered by", ["Oersted", "Faraday", "Maxwell", "Fleming"], "b"),
        ("Frequency of AC in India is", ["50 Hz", "60 Hz", "100 Hz", "220 Hz"], "a"),
        ("A 100 W bulb on 220 V draws a current of about", ["0.45 A", "2.2 A", "0.22 A", "4.5 A"], "a"),
        ("Device that converts mechanical energy into electrical energy", ["motor", "generator", "galvanometer", "fuse"], "b"),
        ("Fuse wire should have", ["high melting point", "low melting point", "zero resistance", "high resistivity only"], "b"),
        ("Magnetic lines around a straight current-carrying wire are", ["straight", "parallel", "concentric circles", "radial"], "c"),
        ("Unit of electric power is", ["joule", "watt", "volt", "ampere"], "b")])
N.answer_key()
assert close(100 / 220, 0.45, 0.01)

N.coverage(["V<sub>AB</sub>".replace("<sub>", "").replace("</sub>", ""), "watt", "Joule’s law", "Nichrome", "tungsten", "3400", "kWh", "3.6 × 10", "live", "neutral", "earth",
            "220 V", "fuse", "short circuit", "overloading", "MCB", "Oersted", "1820", "iron filings", "concentric", "right hand thumb rule", "cork-screw",
            "loop", "n turns", "solenoid", "bar magnet", "uniform", "horseshoe", "Fleming’s left hand rule", "electric motor", "split ring", "carbon brushes",
            "anticlockwise", "galvanometer", "Faraday", "1831", "induced current", "Fleming’s right hand rule", "book-binding", "Davy", "electrolysis",
            "alternating current", "direct current", "50 Hz", "transmission", "AC generator", "DC generator", "slip rings", "2200", "4400", "60 V",
            "146", "99 W", "0.99", "11 Ω", "0.72", "330"])
out = os.path.join(ROOT, "NOTES", "S1_Ch04_Effects_of_Electric_Current", "S1_Ch04_Effects_of_Electric_Current_Notes.docx")
print(N.save(out, "Effects of Electric Current – Notes"))
