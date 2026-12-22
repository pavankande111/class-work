"""Gurukul NOTES – Physics XII, Ch 13 AC Circuits."""
import tempfile, math
from pn import *
import np12_13_figs as F
T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- verification ----------------
near = lambda a, b, r=0.005: abs(a - b) <= r * abs(b)
pi = math.pi; sq = math.sqrt; XL = lambda f, L: 2 * pi * f * L; XC = lambda f, C: 1 / (2 * pi * f * C)
assert near(6 * math.sin(314 * .002), 3.53) and near(3142 / 2 / pi, 500) and near(140 / sq(2), 99) and near(140 / sq(2) / 50, 1.98)
assert near(XL(50, .2), 62.83) and near(210 / XL(50, .2), 3.342) and near(250 * 100 * pi * 2e-6, .1571) and near(.1571 / sq(2), .111)
assert near(1 / (2 * pi * sq(.1 * 25e-6)), 100.65) and near(120 / 15, 8) and near(math.hypot(1, pi), 3.297) and near(math.degrees(math.atan(pi)), 72.34) and near(72.34 / 360 / 50, .00402)
x = XL(50, 25.48e-3) - XC(50, 796e-6); Z = math.hypot(3, x); assert near(x, 4, .01) and near(Z, 5) and near(283**2 / 2 / 5 * .6, 4805) and near(283**2 / 2 / 5, 8009)
assert near(5 * sq(2) * math.sin(pi / 3), 5 * sq(1.5)) and near(500 / math.hypot(500, 500), 1 / sq(2)) and near(75 * 75, 5625) and near(5 * sq(2) * .5, 3.535) and near(220**2 / 100, 484) and near(100 / 220, .4545)
assert near(XC(50, 15e-6), 212.2) and near(220 / 212.2, 1.037) and near(1.037 * sq(2), 1.466) and near(XL(60, 2) * .25 / sq(2), 133.3) and near(2.2 / sq(2), 1.555)
x = XC(50, 25e-6) - XL(50, .1); Z = math.hypot(25, x); assert near(x, 95.9) and near(Z, 99.1) and near(310 / sq(2) / Z, 2.21) and near(math.atan(x / 25), 1.316)
assert near(110 / math.hypot(50, XL(50, .5) - XC(50, 1e-4)), .816) and near(1 / (2 * pi * 100 * 10 * sq(3)), 9.19e-5) and near(1 / 400, 2.5e-3)
assert near(1 / ((2e6 * pi)**2 * 101.4e-6) * 1e12, 249.8) and near(25 * sq(1e-5 / .1), .25) and near(1e-4 * (50 / 5)**2, .01)

N = PNotes("PHYSICS – XII", "Ch13", class_label="12")
N.title("Chapter 13 : AC Circuits", "Complete notes for HSC Board (Std XII)  •  with CET / NEET / JEE points")
N.box("key", "Chapter at a glance", ["The supply at home is <b>alternating</b>. Its voltage and current change direction 100 times in a second (50 cycles).", "We study what R, L and C do in an AC circuit, alone and together.", "Main results: rms value, reactance, impedance, power factor, resonance, sharpness, choke coil."])

N.h1("1. Direct and Alternating Current")
N.tbl([["Direct current (DC)", "Alternating current (AC)"], ["Flows in one direction", "Direction reverses periodically"], ["Magnitude is constant (steady DC)", "Magnitude changes continuously"], ["From cells, DC generators", "From AC generators"], ["Transformer cannot be used", "Voltage can be changed by a transformer, so AC is cheap to transmit"]], [8.5, 8.5])
N.box("def", "Alternating emf and current", ["An alternating emf changes in magnitude continuously and reverses its direction periodically:", r"e=e_0\sin\omega t", r"i=i_0\sin(\omega t+\alpha)", "e and i are the <b>instantaneous</b> values. e_0 and i_0 are the <b>peak</b> values. ω = 2πf = 2π/T, and α is the phase difference between the current and the emf."])
N.figure(fig["wave"], 8.6, "Alternating emf during one cycle")
N.para("One full set of positive and negative values is one <b>cycle</b>. The time for one cycle is the period T. The number of cycles per second is the frequency f. In India f = 50 Hz.")

N.h1("2. Peak, Average and rms Values")
N.box("def", "Peak value", "The maximum value of an alternating emf or current in either direction. It is also called the amplitude: e_0 or i_0.")
N.h2("Average (mean) value")
N.para("Over a <b>complete cycle</b> the positive and negative halves cancel, so the average is zero. So we take the average over a <b>half cycle</b>.")
N.derivation("i_{av} = 0.637 i_0", [r"i_{av}=\frac{\int_0^{\pi}i\,d\theta}{\int_0^{\pi}d\theta}=\frac{1}{\pi}\int_0^{\pi}i_0\sin\theta\,d\theta", r"i_{av}=\frac{i_0}{\pi}\left[-\cos\theta\right]_0^{\pi}=\frac{i_0}{\pi}(1+1)=\frac{2i_0}{\pi}", "So i_{av} = 0.637 i_0, and in the same way e_{av} = 0.637 e_0."])
N.h2("Root mean square (rms) or effective value")
N.para("A moving coil meter shows zero for AC, because the average over a cycle is zero. But AC does heat a wire. The heat depends on i^2, which is never negative. So AC is measured by its heating effect.")
N.box("def", "rms value", "The rms value of an alternating current is the steady direct current that produces the same heat in the same resistance in the same time.")
N.derivation("i_{rms} = i_0/√2", ["Mean of i² over one cycle:", r"\overline{i^2}=\frac{1}{2\pi}\int_0^{2\pi}i_0^2\sin^2\theta\,d\theta=\frac{i_0^2}{2\pi}\int_0^{2\pi}\frac{1-\cos 2\theta}{2}\,d\theta=\frac{i_0^2}{2}", "Square root of the mean square:", r"i_{rms}=\sqrt{\frac{i_0^2}{2}}=\frac{i_0}{\sqrt{2}}=0.707\,i_0", "In the same way:", r"e_{rms}=\frac{e_0}{\sqrt{2}}=0.707\,e_0", "Heat produced in one cycle in a resistance R:", r"H=i_{rms}^2\,R\,\frac{2\pi}{\omega}"])
N.figure(fig["rmsfig"], 8.8, "Peak, rms and average value of an alternating current")
N.box("remember", "Remember this", ["AC meters read rms values. “220 V, 50 Hz” means e_{rms} = 220 V. The peak is 220√2 = 311 V. So AC at 220 V gives a stronger shock than DC at 220 V.", "i_{rms} > i_{av}. The ratio i_{rms}/i_{av} = 1.11 is the form factor."])
N.example("An alternating voltage is given by e = 6 sin 314t. Find (i) the peak value, (ii) the frequency, (iii) the period, (iv) the value at t = 2 ms.", ["(i) Compare with e = e_0 sin ωt: e_0 = 6 V.", "(ii) f = ω/2π = 314/6.28 = 50 Hz. (iii) T = 1/50 = 0.02 s.", "(iv) ωt = 314 × 2 × 10^-3 = 0.628 rad = 36°.", r"e=6\,\sin 36^{\circ}=6\times 0.588"], "6 V, 50 Hz, 0.02 s, 3.53 V. (The book prints 6 V for the last part. It is a misprint: 6 V is the peak value.)")

N.h1("3. Phasors")
N.box("def", "Phasor", "A rotating vector that represents a quantity varying harmonically with time. Its length is the peak value. It rotates anticlockwise with the angular velocity ω. The diagram is called a <b>phasor diagram</b>.")
N.figure(fig["phasors"], 9.4, "Projection of a phasor on the Y axis and on the X axis")
N.bullets(["The angle with the X axis at time t is the phase ωt.", "The projection on the Y axis is i_0 sin ωt. The projection on the X axis is i_0 cos ωt.", "Emf and current are scalars. We use phasors because they can be added like vectors."])

N.h1("4. AC through a Pure Resistor")
N.figure(fig["pureR"], 14.4, "Resistor: current and emf are in phase")
N.derivation("Current in a resistor", [r"e=e_0\sin\omega t=iR", r"i=\frac{e_0}{R}\sin\omega t=i_0\sin\omega t,\qquad i_0=\frac{e_0}{R}"])
N.para("The current and the emf are <b>in phase</b>. They are zero together and maximum together. R does not depend on the frequency.")
N.example("e = 140 sin 3142t is connected across a resistor of 50 Ω. Find the frequency and the rms current.", ["ω = 3142, so f = 3142/(2 × 3.142) = 500 Hz.", r"e_{rms}=\frac{140}{\sqrt{2}}=99\;\mathrm{V},\qquad i_{rms}=\frac{99}{50}"], "500 Hz; 1.98 A. (The book prints 50 Hz, but 3142/6.284 = 500.)")
N.figure(fig["zigzag"], 8.4, "Same wire, first zigzag and then wound as a coil")
N.activity("A zigzag wire and a coil", ["Take two equal pieces of wire. Bend A in a zigzag. Wind B as a compact coil.", "With a <b>DC</b> source both pass the same current. They have the same resistance.", "With an <b>AC</b> source of high frequency the coil passes less current. The coil has an additional opposition, due to the induced emf. It is called inductive reactance."])

N.h1("5. AC through a Pure Inductor")
N.figure(fig["pureL"], 14.4, "Inductor: current lags the emf by π/2")
N.derivation("Current in an inductor", ["The applied emf balances the back emf L di/dt:", r"e_0\sin\omega t=L\,\frac{di}{dt}\;\Rightarrow\;di=\frac{e_0}{L}\sin\omega t\,dt", r"i=\int\frac{e_0}{L}\sin\omega t\,dt=-\frac{e_0}{\omega L}\cos\omega t", r"i=i_0\sin\left(\omega t-\frac{\pi}{2}\right),\qquad i_0=\frac{e_0}{\omega L}", "The constant of integration is zero, because the current oscillates symmetrically about zero."])
N.para("The current <b>lags behind</b> the emf by π/2 (90°). The emf leads the current by a quarter cycle.")
N.box("def", "Inductive reactance", ["The opposition offered by an inductor to AC:", r"X_L=\omega L=2\pi fL", "Unit: ohm. X_L ∝ f. For DC, f = 0 and X_L = 0. So an ideal inductor offers no opposition to steady DC."])
N.example("An inductor of 200 mH is connected to a source of 210 V, 50 Hz. Find the rms current. What is the instantaneous voltage when the current is at its peak?", [r"X_L=2\pi fL=2\times 3.142\times 50\times 0.2=62.84\;\Omega", r"i=\frac{210}{62.84}", "The current lags by 90°. So when the current is at its peak, the voltage is zero."], "3.342 A; zero")

N.h1("6. AC through a Pure Capacitor")
N.figure(fig["pureC"], 14.4, "Capacitor: current leads the emf by π/2")
N.derivation("Current in a capacitor", ["The charge at any instant is", r"q=Ce=Ce_0\sin\omega t", r"i=\frac{dq}{dt}=\omega Ce_0\cos\omega t", r"i=i_0\sin\left(\omega t+\frac{\pi}{2}\right),\qquad i_0=\frac{e_0}{1/\omega C}"])
N.para("The current <b>leads</b> the emf by π/2.")
N.box("def", "Capacitive reactance", ["The opposition offered by a capacitor to AC:", r"X_C=\frac{1}{\omega C}=\frac{1}{2\pi fC}", "Unit: ohm. X_C ∝ 1/f. For DC, f = 0 and X_C is infinite. So a capacitor <b>blocks DC</b> and passes AC. At very high frequency it acts like a conducting wire."])
N.figure(fig["reac"], 8.6, "Reactance against frequency")
N.example("A capacitor of 2 µF is connected to e = 250 sin 100πt. Write the equation of the current and find the rms current.", [r"i_0=\omega Ce_0=100\pi\times 2\times 10^{-6}\times 250=0.1571\;\mathrm{A}", r"i_{rms}=\frac{0.1571}{\sqrt{2}}"], "i = 0.1571 sin(100πt + π/2) A; 0.111 A")
N.box("exam", "Memory aid: CIVIL", "In a <b>C</b>, <b>I</b> comes before <b>V</b>. <b>V</b> comes before <b>I</b> in an <b>L</b>.")
N.h2("Resistance and reactance compared")
N.tbl([["Resistance", "Reactance"], ["Acts for AC and DC", "Acts for AC only (X_L = 0 and X_C = ∞ for DC)"], ["Does not depend on frequency", "Depends on frequency: X_L ∝ f, X_C ∝ 1/f"], ["Current is in phase with the emf", "Current lags (L) or leads (C) by π/2"], ["Energy is lost as heat", "No average power is used"]], [8.5, 8.5])
N.tbl([["Element", "Opposition", "Phase of the current", "Average power"], ["R", "R", "in phase", "e_{rms} i_{rms}"], ["L", "ωL", "lags by π/2", "0"], ["C", "1/ωC", "leads by π/2", "0"]], [3, 4, 6, 4])

N.h1("7. Series LCR Circuit")
N.figure(fig["lcr"], 7.8, "L, C and R in series with an AC source")
N.para("The same current i = i_0 sin ωt flows through all three. The peak voltages are")
N.bullets(["e_R = i_0R, in phase with i.", "e_L = i_0X_L, leading i by π/2.", "e_C = i_0X_C, lagging behind i by π/2."])
N.figure(fig["lcrph"], 6.2, "Phasor diagram for X_L > X_C")
N.derivation("Impedance", ["e_L and e_C are in opposite directions. Their resultant OB′ is e_L – e_C. The resultant of all three is OK = e_0. In the right angled triangle OAK:", r"e_0^2=e_R^2+(e_L-e_C)^2=i_0^2\left[R^2+(X_L-X_C)^2\right]", r"i_0=\frac{e_0}{\sqrt{R^2+(X_L-X_C)^2}}=\frac{e_0}{Z}", r"Z=\sqrt{R^2+(X_L-X_C)^2}=\sqrt{R^2+\left(\omega L-\frac{1}{\omega C}\right)^2}", "Phase angle between the emf and the current:", r"\tan\phi=\frac{e_L-e_C}{e_R}=\frac{X_L-X_C}{R}", "So with i = i_0 sin ωt, the emf is e = e_0 sin(ωt + φ)."])
N.box("def", "Impedance and admittance", ["<b>Impedance Z</b> is the total opposition of a circuit to AC. Z = e_0/i_0 = e_{rms}/i_{rms}. Unit: ohm.", "<b>Admittance</b> is its reciprocal, 1/Z. Unit: siemens (Ω^–1).", "X_L – X_C is the net reactance."])
N.figure(fig["imptri"], 5, "Impedance triangle")
N.tbl([["Case", "tan φ", "Result"], ["X_L > X_C", "positive", "Emf leads the current. The circuit is <b>inductive</b>"], ["X_L < X_C", "negative", "Emf lags behind the current. The circuit is <b>capacitive</b>"], ["X_L = X_C", "zero", "Emf and current are in phase. Z = R. This is <b>resonance</b>"]], [3.5, 3, 10.5])
N.example("L = 100 mH, C = 25 µF and R = 15 Ω are in series with a 120 V source at resonance. Find the impedance, the current and the resonant frequency.", ["At resonance Z = R = 15 Ω. i = 120/15 = 8 A.", r"f_r=\frac{1}{2\pi\sqrt{LC}}=\frac{1}{2\pi\sqrt{0.1\times 25\times 10^{-6}}}"], "15 Ω, 8 A, 100.65 Hz")
N.example("A coil of 0.01 H and 1 Ω is connected to 200 V, 50 Hz. Find the impedance and the time lag between the voltage and the current.", ["X_L = 2π × 50 × 0.01 = 3.142 Ω.", r"Z=\sqrt{1^2+3.142^2}=3.297\;\Omega", "tan φ = 3.142, φ = 72.35° = 1.263 rad.", r"\Delta t=\frac{\phi}{\omega}=\frac{1.263}{314.2}"], "3.297 Ω; about 0.004 s")

N.h1("8. Power in an AC Circuit")
N.para("Instantaneous power P = ei. It changes with time, so we find the average over one cycle.")
N.figure(fig["power"], 14, "Instantaneous power in a resistor and in an inductor")
N.derivation("(a) Resistor", [r"P=e_0i_0\sin^2\omega t", "The average of sin² over a cycle is ½:", r"P_{av}=\frac{e_0i_0}{2}=\frac{e_0}{\sqrt{2}}\,\frac{i_0}{\sqrt{2}}=e_{rms}\,i_{rms}"])
N.derivation("(b) Pure inductor", [r"P=e_0\sin\omega t\times(-i_0\cos\omega t)=-\frac{e_0i_0}{2}\sin 2\omega t", "The average of sin 2ωt over a cycle is zero. So <b>P_{av} = 0</b>.", "In one quarter cycle the inductor takes energy and stores it in its magnetic field. In the next quarter it returns this energy to the source."])
N.derivation("(c) Pure capacitor", [r"P=e_0\sin\omega t\times i_0\cos\omega t=\frac{e_0i_0}{2}\sin 2\omega t", "The average is again zero. The energy goes to the electric field and comes back."])
N.derivation("(d) Series LCR circuit", ["Take e = e_0 sin ωt and i = i_0 sin(ωt – φ):", r"P=e_0i_0\sin\omega t\,\sin(\omega t-\phi)=e_0i_0\left[\sin^2\omega t\,\cos\phi-\sin\omega t\cos\omega t\,\sin\phi\right]", "Averages over a cycle: sin²ωt gives ½, and sin ωt cos ωt gives 0.", r"P_{av}=\frac{e_0i_0}{2}\cos\phi=e_{rms}\,i_{rms}\cos\phi"])
N.box("def", "Power factor", ["<b>True power</b> = e_{rms} i_{rms} cos φ. <b>Apparent power</b> = e_{rms} i_{rms}.", r"\cos\phi=\frac{\mathrm{true\;power}}{\mathrm{apparent\;power}}=\frac{R}{Z}", "It is 1 for a pure resistor or at resonance. It is 0 for a pure inductor or capacitor."])
N.box("def", "Wattless current", "The current in a circuit whose average power is zero (pure L or pure C). It flows but uses no power. In general the component i_{rms} sin φ is the wattless component.")
N.example("A bulb of 100 Ω is connected to 220 V, 50 Hz. Find the rms current and the power.", ["i = 220/100 = 2.2 A. P = 220 × 2.2."], "2.2 A; 484 W")
N.example("A voltage of peak value 283 V, 50 Hz is applied to a series circuit with R = 3 Ω, L = 25.48 mH, C = 796 µF. Find the impedance, the phase difference, the power factor and the power.", ["X_L = 2πfL = 8 Ω, X_C = 1/2πfC = 4 Ω.", r"Z=\sqrt{3^2+(8-4)^2}=5\;\Omega", "tan φ = 4/3, φ = 53.1°, cos φ = 3/5 = 0.6.", "e_{rms} = 283/√2 = 200 V, i_{rms} = 200/5 = 40 A.", r"P=e_{rms}\,i_{rms}\cos\phi=200\times 40\times 0.6"], "5 Ω, 53.1°, 0.6, about 4800 W. (Check: i²R = 40² × 3 = 4800 W. The book prints 8008.9 W, which is the apparent power.)")

N.h1("9. LC Oscillations")
N.box("def", "LC oscillations", "When a charged capacitor is connected to an inductor, the charge and the current oscillate. The energy goes back and forth between the electric field of C and the magnetic field of L.")
N.figure(fig["lcosc"], 15, "Half a cycle of LC oscillations")
N.numbered(["At t = 0 the capacitor has the charge q_0. All the energy is electric: q_0^2/2C. The current is zero.", "The capacitor discharges through L. The current grows, and the magnetic energy ½LI^2 increases.", "At t = T/4 the capacitor is empty. The current is maximum, I_0. All the energy is magnetic: ½LI_0^2.", "The current continues because of the inductance. It charges the capacitor in the opposite sense.", "At t = T/2 the capacitor is fully charged with reversed polarity. Then the process repeats in the reverse direction."])
N.eqs(r"\frac{q_0^2}{2C}=\frac{1}{2}LI_0^2,\qquad f=\frac{1}{2\pi\sqrt{LC}},\qquad\omega=\frac{1}{\sqrt{LC}}")
N.figure(fig["lcgraph"], 13, "Ideal and damped LC oscillations")
N.para("<b>Real LC circuits are damped</b> for two reasons: (i) every inductor has some resistance, so energy is lost as heat; (ii) the circuit radiates energy as electromagnetic waves. Radio and TV transmitters use this radiation.")
N.tbl([["LC circuit", "Mass on a spring"], ["Charge q; current I", "Displacement x; velocity v"], ["Inductance L", "Mass m"], ["1/C", "Force constant k"], ["Energy q^2/2C; ½LI^2", "½kx^2; ½mv^2"], ["ω = 1/√(LC)", "ω = √(k/m)"]], [8.5, 8.5])

N.h1("10. Electric Resonance")
N.h2("(a) Series resonance circuit")
N.figure(fig["serres"], 11, "Series resonance circuit and its current curve")
N.para("X_L increases with the frequency and X_C decreases. At one frequency f_r they are equal. Then Z = R is minimum and the current is maximum. This is <b>series resonance</b>.")
N.derivation("Resonant frequency", [r"X_L=X_C\;\Rightarrow\;\omega_rL=\frac{1}{\omega_rC}", r"\omega_r=\frac{1}{\sqrt{LC}},\qquad f_r=\frac{1}{2\pi\sqrt{LC}}"])
N.bullets(["Impedance is minimum and purely resistive: Z = R.", "Current is maximum: i = e_{rms}/R. It is in phase with the emf. Power factor is 1.", "The voltages across L and C are equal and opposite. Each can be much larger than the supply voltage.", "The circuit accepts the current of one frequency out of many. So it is called an <b>acceptor circuit</b>. It is used to tune a radio or a TV."])
N.h2("(b) Parallel resonance circuit")
N.figure(fig["parres"], 11, "Parallel resonance circuit and its current curve")
N.derivation("Condition for parallel resonance", ["L and C (ideal) are in parallel across e = e_0 sin ωt. The two currents are in opposite phase:", r"i_L=-\frac{e_0}{\omega L}\cos\omega t,\qquad i_C=\omega Ce_0\cos\omega t", r"i=i_L+i_C=e_0\cos\omega t\left(\omega C-\frac{1}{\omega L}\right)", "The current is minimum (zero for ideal L and C) when", r"\omega C=\frac{1}{\omega L}\;\Rightarrow\;f_r=\frac{1}{2\pi\sqrt{LC}}"])
N.bullets(["Impedance is maximum and current is minimum at resonance.", "The circuit rejects the current of the frequency f_r. So it is called a <b>rejector circuit</b>. It is used as a filter and in transmitters."])
N.tbl([["Series resonance", "Parallel resonance"], ["Impedance minimum", "Impedance maximum"], ["Current maximum", "Current minimum"], ["Acceptor circuit", "Rejector circuit"], ["Magnifies voltage", "Magnifies current"], ["Tuning of receivers", "Filters, transmitters"]], [8.5, 8.5])
N.box("act", "Do you know?", "Resonance needs both L and C. Their voltages must cancel each other. So an LR or a CR circuit cannot resonate.")

N.h1("11. Sharpness of Resonance: Q Factor")
N.figure(fig["sharp"], 9.4, "Current amplitude against ω for three values of R, same L and C")
N.para("At ω_r the current amplitude is e_0/R. At the two frequencies ω_1 = ω_r + Δω and ω_2 = ω_r – Δω the current falls to 1/√2 of the maximum, and the power falls to half. They are the <b>half power frequencies</b>. ω_1 – ω_2 = 2Δω is the <b>bandwidth</b>.")
N.box("def", "Quality factor (Q)", ["The ratio of the resonant frequency to the bandwidth. It measures the sharpness of resonance:", r"Q=\frac{\omega_r}{2\Delta\omega}", "In terms of the components:", r"Q=\frac{\omega_rL}{R}=\frac{1}{R}\sqrt{\frac{L}{C}}"])
N.bullets(["Small R: large Q, small bandwidth, sharp curve. The circuit selects one station clearly.", "Large R: small Q, flat curve. Nearby stations are heard together.", "<b>Tuning:</b> the antenna receives signals of all stations. We change C until f_r equals the frequency of the wanted station. Its current is then the largest."])

N.h1("12. Choke Coil")
N.figure(fig["choke"], 7.2, "Choke coil in series with a lamp")
N.box("def", "Choke coil", "A coil of high inductance and very small resistance, used to reduce the current in an AC circuit almost without loss of power. It is made of thick insulated copper wire wound on a <b>laminated</b> soft iron core.")
N.eqs(r"P=e_{rms}\,i_{rms}\cos\phi,\qquad\cos\phi=\frac{R}{\sqrt{R^2+\omega^2L^2}}\approx 0")
N.bullets(["If a resistor is used to reduce the current, energy is wasted as i^2R. In a choke cos φ is nearly zero, so very little power is lost.", "At low frequency an iron core is used, to get a large L. At high (radio) frequency an air core coil is enough, because X_L = ωL is already large.", "It cannot be used with DC, because X_L = 0 for DC.", "Use: fluorescent tubes, sodium and mercury vapour lamps."])

N.h1("13. Textbook Exercise – Answers")
N.h2("Q1. Multiple choice questions")
N.qa([("(i) i_{rms} = 5 A, 50 Hz. Current 1/300 s after zero", "ωt = 100π/300 = 60°. i = 5√2 sin 60° = <b>(B) 5√(3/2) A</b>"),
      ("(ii) 500 Ω and 0.5 H, ω = 1000", "X_L = 500 Ω = R. cos φ = R/Z = <b>(A) 1/√2</b>"),
      ("(iii) LCR in series, current leads by 45°", ["tan 45° = 1, so X_C – X_L = R.", r"\frac{1}{2\pi fC}=2\pi fL+R\;\Rightarrow\;C=\frac{1}{2\pi f(2\pi fL+R)}", "<b>Option (D)</b>."]),
      ("(iv) e = 150 sin(150t), i = 150 sin(150t + π/3)", "P = ½ × 150 × 150 × cos 60° = <b>(C) 5625 W</b>"),
      ("(v) Power factor for 45°", "cos 45° = <b>(B) 0.707</b>")])
N.h2("Q2. Answer in brief")
N.qa([("(i) Lamp in series with a capacitor; C is increased.", "X_C = 1/ωC decreases, so the current increases. The lamp glows <b>brighter</b>."),
      ("(ii) Impedance decreases when a capacitor is added to L and R.", "Z changes from √(R^2 + X_L^2) to √(R^2 + (X_L – X_C)^2). X_C cancels a part of X_L. (True when X_C < 2X_L.)"),
      ("(iii) Capacitor at very high frequency", "X_C = 1/2πfC → 0. It offers no opposition, like a pure conductor."),
      ("(iv) Wattless current", "A current that uses no average power, as in a pure L or C (φ = 90°)."),
      ("(v) Natural frequency of an LC circuit; its reactance", "f = 1/(2π√(LC)). Here X_L = X_C, so the net series reactance is zero.")])
N.h2("Q3 to Q11")
N.qa([("Q3. LR circuit with X_L = R; then C with X_C = X_L is added. Find P_1/P_2.", "P_1 = R/√(R^2 + R^2) = 1/√2. P_2 = 1 (resonance). <b>P_1/P_2 = 1/√2</b>"),
      ("Q4, Q5. Average power in an ideal inductor and in an ideal capacitor", "See section 8 (b) and (c)."),
      ("Q6. (a) Average power in LCR. (b) Low power factor means a large loss in transmission.", ["(a) See section 8 (d). With i = I_0 sin ωt the emf is e_0 sin(ωt + φ).", "(b) P = e i cos φ. For a given P and e, a small cos φ needs a large current i. The loss i^2R in the lines then becomes large."]),
      ("Q7. Device Y with i = i_0 sin(ωt + π/2)", "Y is a <b>capacitor</b>. X_C = 1/ωC, which is inversely proportional to f. Graphs and phasor: see section 6."),
      ("Q8. Impedance of an LCR circuit", "See section 7."), ("Q9. Compare resistance and reactance", "See the table in section 6."),
      ("Q10. Voltage is ahead of current in an inductor", "See section 5."), ("Q11. Current through a capacitor", "See section 6.")])
N.h2("Q12 to Q23. Numerical problems")
N.qa([("Q12. Effective current 5 A, 50 Hz. Peak value? Current 1/600 s after zero?", "i_0 = 5√2 = <b>7.07 A</b>. ωt = 100π/600 = 30°. i = 7.07 × 0.5 = <b>3.535 A</b>"),
      ("Q13. Bulb 100 W, 220 V.", "R = V^2/P = 220^2/100 = <b>484 Ω</b>. i = 100/220 = <b>0.45 A</b>"),
      ("Q14. 15.0 µF, 220 V, 50 Hz.", "X_C = 1/(2π × 50 × 15 × 10^-6) = <b>212 Ω</b>. i_{rms} = 220/212 = <b>1.04 A</b>, i_0 = <b>1.47 A</b>. If f is doubled, X_C is halved and the current is doubled."),
      ("Q15. L = 2 H, i_0 = 0.25 A, 60 Hz.", "X_L = 2π × 60 × 2 = 754 Ω. e_0 = 188.5 V. e_{rms} = 188.5/√2 = <b>133.3 V</b>"),
      ("Q16. e = 220 sin 100πt, L = 1/π H.", "X_L = 100 Ω. <b>i = 2.2 sin(100πt – π/2)</b>. Meter: 2.2/√2 = <b>1.555 A</b>"),
      ("Q17. 25 µF, 0.10 H, 25 Ω, e = 310 sin 314t.", ["f = 314/2π = <b>50 Hz</b>. X_C = 127.3 Ω, X_L = 31.4 Ω. Reactance = <b>95.9 Ω</b> (capacitive).", r"Z=\sqrt{25^2+95.9^2}=99.1\;\Omega", "e_{rms} = 310/√2 = 219.2 V. i = 219.2/99.1 = <b>2.21 A</b>.", "tan φ = 95.9/25 = 3.84, φ = <b>1.31 rad</b>. The current leads."]),
      ("Q18. 100 µF, 50 Ω, 0.5 H, 110 V, 50 Hz.", "X_L = 157.1 Ω, X_C = 31.8 Ω. Z = √(50^2 + 125.3^2) = 134.9 Ω. i = <b>0.816 A</b>"),
      ("Q19. Capacitor with 10 Ω, power factor 0.5, 100 Hz.", "Z = R/0.5 = 20 Ω. X_C = √(400 – 100) = 17.32 Ω. C = 1/(2π × 100 × 17.32) = <b>9.2 × 10^-5 F</b>"),
      ("Q20. Time from zero to the rms value, 50 Hz.", "sin ωt = 1/√2, ωt = π/4. t = T/8 = 0.02/8 = <b>2.5 × 10^-3 s</b>"),
      ("Q21. L = 101.4 µH, f = 1 MHz.", "C = 1/(4π^2f^2L) = <b>249.7 pF</b>"),
      ("Q22. 10 µF at 25 V connected to 100 mH.", "½LI^2 = ½CV^2. I = V√(C/L) = 25 × √(10^-5/0.1) = 25 × 0.01 = <b>0.25 A</b>"),
      ("Q23. 100 µF at 50 V; the current is 5 A.", "L = C(V/I)^2 = 10^-4 × 100 = <b>0.01 H</b>")])

N.h1("14. Quick Revision")
N.tbl([["Topic", "Formula"], ["Average (half cycle); rms", "0.637 i_0; 0.707 i_0"], ["Reactance", "X_L = 2πfL; X_C = 1/(2πfC)"], ["Impedance", "Z = √[R^2 + (X_L – X_C)^2]"], ["Phase", "tan φ = (X_L – X_C)/R"], ["Average power", "e_{rms} i_{rms} cos φ = i_{rms}^2 R"], ["Power factor", "cos φ = R/Z"], ["Resonance", "f_r = 1/(2π√(LC))"], ["LC energy", "q_0^2/2C = ½LI_0^2"], ["Q factor", "ω_r/2Δω = ω_rL/R"]], [6, 11])
N.box("exam", "CET / NEET / JEE corner", ["In a series circuit rms voltages add as phasors: V = √[V_R^2 + (V_L – V_C)^2]. They do not add as numbers.", "If f < f_r a series LCR circuit is capacitive. If f > f_r it is inductive.", "The power in a cycle has twice the frequency of the supply.", "At the half power points Z = √2 R and φ = 45°.", "DC ammeters read zero on AC. Hot wire meters read the rms value of both.", "To find R and L of a coil: R = V/I with DC; Z = V/I with AC; X_L = √(Z^2 – R^2)."])

N.h1("15. Practice MCQs"); N.n = 0
N.mcqs([("The peak value of 220 V AC mains is about", ["155 V", "220 V", "311 V", "440 V"], "c"),
        ("The average of an alternating current over a complete cycle is", ["i_0", "0.637 i_0", "0.707 i_0", "zero"], "d"),
        ("In a pure inductor the current", ["leads the emf by π/2", "lags the emf by π/2", "is in phase", "is zero"], "b"),
        ("The reactance of a capacitor for DC is", ["zero", "infinite", "1 Ω", "ωC"], "b"),
        ("At series resonance the impedance is", ["maximum", "zero", "equal to R", "infinite"], "c"),
        ("The power factor of a pure capacitor is", ["0", "0.5", "0.707", "1"], "a"),
        ("If the frequency is doubled, the inductive reactance", ["is halved", "is doubled", "is unchanged", "becomes 4 times"], "b"),
        ("A choke coil has", ["high R, low L", "low R, high L", "high R, high L", "low R, low L"], "b"),
        ("The parallel resonance circuit is called", ["acceptor", "rejector", "rectifier", "amplifier"], "b"),
        ("For a sharp resonance R should be", ["large", "small", "infinite", "equal to X_L"], "b"),
        ("The unit of admittance is", ["ohm", "siemens", "henry", "farad"], "b"),
        ("If L and C are both made 4 times, f_r becomes", ["4 times", "double", "half", "one fourth"], "d")])
N.answer_key()
finish(N, "P12_Ch13_AC_Circuits", "AC Circuits – Notes", ["Alternating emf", "instantaneous", "peak value", "average (mean) value", "half cycle", "rms value", "heating effect", "Phasor", "phasor diagram", "in phase", "zigzag", "Pure Inductor", "Inductive reactance", "Pure Capacitor", "Capacitive reactance", "Series LCR", "Impedance", "Admittance", "siemens", "Impedance triangle", "Power factor", "True power", "Apparent power", "Wattless current", "LC oscillations", "damped", "Electric resonance", "Series resonance", "acceptor circuit", "Parallel resonance", "rejector circuit", "Quality factor", "half power", "bandwidth", "Sharpness", "Tuning", "Choke coil", "laminated"])
