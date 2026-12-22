"""Gurukul NOTES – Physics XII, Ch 12 Electromagnetic Induction."""
import tempfile, math
from pn import *
import np12_12_figs as F
T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- verification ----------------
near = lambda a, b, r=0.005: abs(a - b) <= r * abs(b)
pi = math.pi; m0 = 4e-7 * pi
assert near(400 * .04 * .5 / .8, 10) and near(100 * m0 * 2e4 * 1.4 * pi * .015**2 / .02, .1243) and near(100 * m0 * 2e4 * 1.4 * pi * .01**2 / .02, .0553)
assert near(2 * pi * 25 * .04, 6.28) and near(.5 * .1 * 6.28, .314) and near(m0 * 1200**2 * .02**2 / (2 * .15), 2.41e-3) and near(m0 * 200**2 * 5e-4 / .2, 1.257e-4) and near(1.2566e-4 * 60, 7.54e-3)
assert near(.75 * math.sqrt(75 * 55), 48.2) and near(1.5 / math.sqrt(20), .335) and near(.5e-4 * 20 * 10, .01) and near(20 * pi * .09, 5.65) and near(5.65 * .2, 1.13)
B = m0 * 1500 * 3; assert near(B, 5.66e-3) and near(B * 150 * 25e-4, 2.12e-3) and near(2 * B * 150 * 25e-4 / .5, 8.48e-3)
assert near(2000 * .6 * 1.5e-4 / .2, .9) and near(6e-5 * 50 * 400, 1.2) and near(5e-5 * 1.75 * 50 / 3.6, 1.215e-3) and near(.01 * 4 / .2, .2) and near(.01 * 4 / 5, 8e-3) and near(.096 / 1.2, .08)
assert near(m0 * 1e4 * 100, 1.256) and near(m0 * 1e8 * pi * .005**2, 9.87e-3)

N = PNotes("PHYSICS – XII", "Ch12", class_label="12")
N.title("Chapter 12 : Electromagnetic Induction", "Complete notes for HSC Board (Std XII)  •  with CET / NEET / JEE points")
N.box("key", "Chapter at a glance", ["A current produces a magnetic field (Ch 10). Can a magnetic field produce a current? Faraday (England) and Henry (USA) showed in 1831 that it can, if the magnetic flux is <b>changing</b>.", "<b>Faraday’s law</b> gives the size of the induced emf. <b>Lenz’s law</b> gives its direction.", "Uses: generator, transformer, inductor, induction cooker, wireless charger."])

N.h1("1. Faraday’s Experiments")
N.h2("(a) Magnet and coil")
N.figure(fig["faraday"], 8.8, "A magnet moving towards a coil connected to a galvanometer")
N.tbl([["What is done", "What the galvanometer shows"], ["Magnet moves towards the coil", "Deflection: a current flows"], ["Magnet moves away", "Deflection in the opposite direction"], ["Magnet at rest near the coil", "No deflection"], ["Coil moves, magnet at rest", "Same effect. Only the <b>relative motion</b> matters"], ["Faster motion", "Larger deflection"], ["S pole used in place of N pole", "Deflection is reversed"]], [8, 9])
N.h2("(b) Two coils")
N.figure(fig["twocoils"], 9.6, "Two coils near each other")
N.bullets(["When the key in the circuit of C_2 is <b>closed</b>, the galvanometer of C_1 shows a momentary deflection. Then it returns to zero.", "When the key is <b>opened</b>, there is a momentary deflection in the opposite direction.", "A steady current in C_2 gives no deflection. If C_2 with a steady current is moved, there is a deflection."])
N.box("def", "Electromagnetic induction", "The production of an emf in a conductor or a coil due to a change of the magnetic flux linked with it. The emf is called the <b>induced emf</b>. If the circuit is closed, an <b>induced current</b> flows.")

N.h1("2. Faraday’s Laws of Induction")
N.box("def", "Faraday’s laws", ["<b>First law:</b> whenever the magnetic flux linked with a coil or circuit changes, an emf is induced in it. It lasts as long as the flux is changing.", "<b>Second law:</b> the magnitude of the induced emf is directly proportional to the rate of change of the magnetic flux linked with the circuit.", r"e=-\frac{d\phi}{dt}"])
N.para("For a coil of n turns, with the flux φ′ through each turn, the flux linkage is nφ′:")
N.eqs(r"e=-n\,\frac{d\phi^{\prime}}{dt}=-\frac{d(n\phi^{\prime})}{dt}")
N.para("In SI units the constant of proportionality is 1. The relation is also called the <b>flux rule</b>. The minus sign expresses Lenz’s law.")
N.box("remember", "The flux can change in three ways", "φ = BA cos θ. So change <b>B</b> (move a magnet, switch a current), change <b>A</b> (sliding rod), or change <b>θ</b> (rotating coil in a generator).")

N.h1("3. Lenz’s Law")
N.box("def", "Lenz’s law (H. F. E. Lenz)", "The direction of the induced current is such that it opposes the change of flux that produces it.")
N.figure(fig["lenz"], 11.8, "Direction of the induced current in a loop (m = magnetic moment of the loop)")
N.bullets(["<b>N pole approaches:</b> the flux increases. The near face of the loop becomes a north pole and repels the magnet. Seen from the magnet, the current is <b>anticlockwise</b>.", "<b>N pole moves away:</b> the flux decreases. The near face becomes a south pole and attracts the magnet. The current is <b>clockwise</b>."])
N.box("key", "Lenz’s law and conservation of energy", ["To move the magnet we must do work against this opposing force. This <b>mechanical work</b> is converted into the electrical energy of the induced current, and finally into heat.", "Suppose the current helped the motion. The magnet would accelerate by itself, and we would get energy from nothing. That is impossible. So Lenz’s law is a result of the law of conservation of energy."])
N.figure(fig["jump"], 5.6, "Jumping ring")
N.activity("Jumping ring", ["A metal ring is placed on the iron core of a coil. When the current is switched on, the flux through the ring increases suddenly.", "The current induced in the ring opposes this, so the ring is repelled and jumps up.", "A ring with a cut does not jump, because no current can flow in it."])
N.box("exam", "How to use the minus sign", ["Take the area vector of the loop as positive in one direction, and the sense of the current by the right hand thumb rule.", "φ positive and increasing → e is negative → the current is opposite to the chosen sense.", "φ positive and decreasing → e is positive → the current is in the chosen sense."])

N.h1("4. Magnetic Flux")
N.figure(fig["flux"], 9, "Flux through a small area")
N.eqs(r"d\phi=\vec{B}\cdot d\vec{a}=B\,da\,\cos\theta,\qquad\phi=\int\vec{B}\cdot d\vec{a}")
N.para("θ is the angle between B and the <b>normal</b> to the area. For a uniform field φ = BA cos θ. SI unit: <b>weber</b> (Wb) = T m^2 = V s. Then")
N.eqs(r"e=-\frac{d}{dt}\int\vec{B}\cdot d\vec{a}")
N.example("A coil has 400 square turns of side 20 cm. A uniform field perpendicular to its plane changes linearly from 0 to 0.50 T in 0.8 s. Find the induced emf.", [r"e=NA\,\frac{\Delta B}{\Delta t}=400\times(0.20)^2\times\frac{0.50}{0.8}"], "10 V")
N.example("A long solenoid has 200 turns/cm, a diameter of 3 cm and a current of 1.4 A. A coil of 100 turns and diameter 2 cm is at its centre. The current falls steadily to zero in 20 ms. Find the emf induced in the coil.", ["n = 2 × 10^4 turns/m. B = µ_0ni = 4π × 10^-7 × 2 × 10^4 × 1.4 = 3.52 × 10^-2 T.", "The coil is <b>inside</b> the solenoid. So the flux passes through the area of the coil itself: a = π(0.01)^2 = 3.14 × 10^-4 m^2.", r"e=N\,\frac{Ba}{\Delta t}=\frac{100\times 3.52\times 10^{-2}\times 3.14\times 10^{-4}}{20\times 10^{-3}}=55.3\;\mathrm{mV}"], "55.3 mV. The book uses the area of the solenoid (7.065 cm^2) and gets 124.3 mV. That is right only if the coil surrounds the solenoid.")
N.example("A loop of area 1 m^2 is normal to a field of 3 Wb/m^2, which is reduced uniformly to 1 Wb/m^2 in 0.5 s. Find the induced emf.", [r"|e|=A\,\frac{\Delta B}{\Delta t}=1\times\frac{3-1}{0.5}"], "4 V")

N.h1("5. Motional emf")
N.h2("(a) Translational motion")
N.figure(fig["rail"], 8.4, "A rod PQ sliding on a U shaped conductor")
N.derivation("e = Bℓv from Faraday’s law", ["The rod PQ of length ℓ moves with velocity v on a U shaped conductor. B is perpendicular to the plane. When the rod is at the distance x:", r"\phi=B\ell x", r"|e|=\frac{d\phi}{dt}=B\ell\,\frac{dx}{dt}=B\ell v"])
N.figure(fig["rod"], 5.4, "Separation of charges in a moving rod")
N.derivation("e = Bℓv from the Lorentz force", ["Every free charge q in the rod moves with the velocity v. The magnetic force on it is qvB, along the rod.", "Electrons collect at the end P, and Q becomes positive. An electric field E builds up in the rod. In equilibrium", r"qE=qvB\;\Rightarrow\;E=vB", "Work done per unit charge from one end to the other:", r"e=E\ell=B\ell v"])
N.para("In general e = (<b>v</b> × <b>B</b>)·<b>ℓ</b>. The emf is zero if any two of v, B and ℓ are parallel.")
N.figure(fig["wires3"], 11, "The wire must cut the field lines to have an emf")
N.h2("(b) Rotating bar")
N.figure(fig["rotbar"], 5.4, "Bar OA rotating about O in a uniform field")
N.derivation("e = ½Bωℓ²", ["A small element dℓ at the distance ℓ′ from O has the speed v = ωℓ′:", r"de=Bv\,d\ell^{\prime}=B\omega\ell^{\prime}\,d\ell^{\prime}", r"e=\int_0^{\ell}B\omega\ell^{\prime}\,d\ell^{\prime}=\frac{1}{2}B\omega\ell^2", "Same result by area: in one turn (time 2π/ω) the bar sweeps πℓ^2."])
N.h2("(c) Magnet swinging through a stationary coil")
N.figure(fig["swing"], 6.8, "Magnet on a circular arc swinging through a coil")
N.para("A bar magnet is fixed at the middle of an aluminium arc of radius about 50 cm. The arc swings freely. The magnet passes through a coil of about 10,000 turns placed at the mean position.")
N.figure(fig["swgraph"], 10, "Flux and induced emf during one oscillation of period T_0")
N.bullets(["The flux is large only when the magnet is near the coil. So φ against t has sharp peaks.", "e = –dφ/dt. While the magnet enters, φ increases and e is negative. While it leaves, φ decreases and e is positive.", "Each pass gives one negative and one positive pulse. One full oscillation has two passes."])
N.derivation("Peak emf", [r"e=\frac{d\phi}{dt}=\frac{d\phi}{d\theta}\,\frac{d\theta}{dt}", "For the oscillation:", r"\theta=\theta_0\sin\frac{2\pi t}{T_0},\qquad\frac{d\theta}{dt}=\frac{2\pi\theta_0}{T_0}\cos\frac{2\pi t}{T_0}", "Near the mean position the cosine is almost 1:", r"e_0\approx\left(\frac{d\phi}{d\theta}\right)_{max}\frac{2\pi\theta_0}{T_0}", "So e_0 ∝ θ_0 and e_0 ∝ 1/T_0. A faster magnet gives a larger emf."])
N.figure(fig["rect2"], 6.4, "Measuring the peak emf with a diode and a capacitor")
N.para("The diode conducts only during the positive pulses. The capacitor charges a little more in each swing. After a few oscillations it reaches the peak value e_0 and the charging current stops.")

N.h1("6. Electric Generator")
N.para("A <b>generator</b> converts mechanical energy into electrical energy. An electric motor does the opposite.")
N.figure(fig["gener"], 7.6, "AC generator with slip rings")
N.derivation("e = NBAω sin ωt", ["A coil of N turns and area A rotates with a constant angular velocity ω in a uniform field B. At time t its normal makes the angle θ = ωt with B:", r"\phi=NBA\cos\omega t", r"e=-\frac{d\phi}{dt}=NBA\omega\sin\omega t", r"e=e_0\sin\omega t,\qquad e_0=NBA\omega", "The emf changes sign every half turn. It is an <b>alternating emf</b> of frequency f = ω/2π. In India f = 50 Hz."])
N.figure(fig["acwave"], 11, "Emf in one rotation. The lower row shows the end view of the coil; the thin arrow is its normal")
N.tbl([["Position of the coil", "Flux", "Emf"], ["Plane perpendicular to B (θ = 0°, 180°)", "maximum", "zero"], ["Plane parallel to B (θ = 90°, 270°)", "zero", "maximum"]], [8, 4.5, 4.5])
N.figure(fig["dcgen"], 10.4, "DC generator: split ring commutator and its output")
N.para("<b>DC generator:</b> the two slip rings are replaced by a split ring <b>commutator</b>. It reverses the connections every half turn. The output is always in one direction. It is a <b>pulsating DC</b>.")
N.example("The armature of a simple generator is a loop with AB = 10 cm and AD = 8 cm. It rotates at 1500 rpm in a field of 0.5 N/(A m). Find the emf between the terminals when AB moves perpendicular to B at a distance of 4 cm from the axis (only AB is taken, as in the book).", ["ω = 2π × 1500/60 = 50π rad/s, r = 4 cm.", r"v=r\omega=0.04\times 50\pi=6.28\;\mathrm{m/s}", r"e=B\ell v=0.5\times 0.1\times 6.28"], "0.314 V")
N.h2("Force on a wire: picture of field lines")
N.figure(fig["wirefield"], 13, "Combined field of a wire and a uniform field directed downward")
N.para("The field becomes stronger on one side of the wire and weaker on the other. The wire is pushed from the stronger side to the weaker side.")

N.h1("7. Back emf and Back Torque")
N.box("def", "Back emf of a motor", ["When the coil of a motor rotates, its flux changes. So an emf is induced in it, opposite to the applied emf. It is called the <b>back emf</b>.", r"I=\frac{V-e_{back}}{R}"])
N.bullets(["At the start the coil is at rest and the back emf is zero. So the starting current is large. A starter resistance is used in big motors.", "As the speed increases, the back emf increases and the current falls.", "If a heavy load slows the motor, the back emf falls and the current increases. This is why the lights may dim when a fridge or a mixer starts.", "<b>Back torque</b> of a generator: when a generator supplies current, the magnetic force on its coil opposes the rotation. More current drawn needs more mechanical work."])

N.h1("8. Induction and Energy Transfer")
N.figure(fig["loopout"], 8.6, "A loop pulled out of a magnetic field")
N.derivation("Mechanical power = heat produced per second", ["A loop of width L and resistance R is pulled out of a field B with a constant velocity v. The part inside the field has the length x.", r"\phi=BLx,\qquad e=BLv,\qquad i=\frac{BLv}{R}", "The flux into the paper is decreasing, so the current is clockwise. It produces a field into the paper.", "The forces F_2 and F_3 on the horizontal sides cancel. The force F_1 on the left side opposes the motion:", r"F=F_1=iLB=\frac{B^2L^2v}{R}", "Rate of doing work:", r"P=Fv=\frac{B^2L^2v^2}{R}", "Rate of heat production:", r"i^2R=\left(\frac{BLv}{R}\right)^2R=\frac{B^2L^2v^2}{R}", "The two are equal. All the mechanical work is converted into heat."])

N.h1("9. Eddy Currents")
N.box("def", "Eddy currents", "Currents induced in the body of a solid conductor when the magnetic flux through it changes. They flow in closed loops, like the eddies in water.")
N.figure(fig["eddy"], 11.6, "Eddy currents and their damping effect")
N.para("<b>Pendulum:</b> a copper disc swinging through a magnetic field stops quickly. When it enters or leaves the field, eddy currents are induced. By Lenz’s law they oppose the motion. The mechanical energy is converted into heat. If the plate has <b>slots</b>, the paths of the eddy currents are cut and the damping is much smaller.")
N.tbl([["Uses", "Unwanted effects"], ["Electromagnetic brakes of trains", "Heating of the iron core of transformers and motors, and loss of energy"], ["Dead beat galvanometer: the pointer stops quickly", "<b>Remedy:</b> the core is <b>laminated</b>. It is made of thin sheets, insulated from each other"], ["Induction furnace and induction cooker", "Slots are cut in moving parts"], ["Electric power meters, metal detectors", ""]], [8.5, 8.5])

N.h1("10. Self Induction")
N.figure(fig["selfL"], 7.4, "Changing the current changes the flux of the coil itself")
N.box("def", "Self induction and self inductance", ["<b>Self induction:</b> the production of an induced emf in a coil due to a change of the current in the same coil. It opposes the change of current.", "The flux linked is proportional to the current:", r"\phi=LI,\qquad e=-L\,\frac{dI}{dt}", "<b>L</b> is the self inductance. It is the flux linkage per unit current, or the emf induced per unit rate of change of current."])
N.bullets(["SI unit: <b>henry</b> (H). 1 H = 1 Wb/A = 1 V s/A = 1 Ω s. L is 1 henry if the emf is 1 V when the current changes at 1 A/s.", "Dimensions: [M^1L^2T^–2I^–2].", "L depends on the shape, the size, the number of turns and the core. It does not depend on the current.", "L plays the role of <b>mass</b> (inertia) in an electric circuit. It opposes changes, not the steady current."])
N.derivation("Inductance of a long solenoid", ["Length ℓ, area A, n turns per unit length, so N = nℓ:", r"B=\mu_0nI,\qquad\phi=NBA=(n\ell)(\mu_0nI)A", r"L=\frac{\phi}{I}=\mu_0n^2\ell A=\frac{\mu_0N^2A}{\ell}", "With a core of relative permeability µ_r it becomes µ_r times larger."])
N.example("Find the self inductance of a toroid of major radius 15 cm, circular cross section of radius 2.0 cm and 1200 turns.", [r"B=\frac{\mu_0NI}{2\pi R},\qquad\phi=NB\,(\pi r^2)", r"L=\frac{\phi}{I}=\frac{\mu_0N^2r^2}{2R}=\frac{4\pi\times 10^{-7}\times(1200)^2\times(0.02)^2}{2\times 0.15}"], "2.4 × 10^-3 H")
N.example("An air core solenoid has 200 turns, length 20 cm and area 5 cm^2. Find L, and the emf when the current decreases at 60 A/s.", [r"L=\frac{\mu_0N^2A}{\ell}=\frac{4\pi\times 10^{-7}\times(200)^2\times 5\times 10^{-4}}{0.20}=1.26\times 10^{-4}\;\mathrm{H}", r"e=-L\,\frac{dI}{dt}=1.26\times 10^{-4}\times 60"], "0.126 mH; about 7.5 mV")
N.example("The self inductance of a coil of 200 turns is 10 mH. Find the flux through its cross section for a current of 4 mA.", [r"N\phi=LI=10\times 10^{-3}\times 4\times 10^{-3}=4\times 10^{-5}\;\mathrm{Wb}", r"\phi=\frac{4\times 10^{-5}}{200}"], "2 × 10^-7 Wb")
N.h2("Inductors in series and in parallel (no mutual coupling)")
N.eqs(r"L_S=L_1+L_2+\ldots,\qquad\frac{1}{L_P}=\frac{1}{L_1}+\frac{1}{L_2}+\ldots")

N.h1("11. Energy Stored in a Magnetic Field")
N.derivation("U_B = ½LI²", ["When the current grows, work must be done against the back emf L dI/dt. For a charge dq = I dt:", r"dW=L\,\frac{dI}{dt}\,dq=L\,\frac{dI}{dt}\,I\,dt=LI\,dI", r"W=\int_0^{I}LI\,dI=\frac{1}{2}LI^2", "It is stored as the energy of the magnetic field:", r"U_B=\frac{1}{2}LI^2"])
N.para("For a unit current, L = 2W. So L is numerically twice the work done to establish a unit current.")
N.figure(fig["eden"], 8.4, "Length ℓ of a long solenoid")
N.derivation("Energy density", ["Energy per unit volume in the solenoid, with volume Aℓ and L = µ_0n^2ℓA:", r"u_B=\frac{U_B}{A\ell}=\frac{\mu_0n^2\ell A\,I^2}{2A\ell}=\frac{1}{2}\mu_0n^2I^2", "Since B = µ_0nI:", r"u_B=\frac{B^2}{2\mu_0}", "It is true for any magnetic field. Compare with the electric field:", r"u_E=\frac{1}{2}\varepsilon_0E^2"])
N.figure(fig["coaxL"], 8, "Coaxial cable: inner radius a, outer radius b")
N.example("Find the self inductance of a coaxial cable of length ℓ. The current I flows along the inner cylinder (radius a) and returns by the outer one (radius b).", ["Between the cylinders B = µ_0I/(2πr). Elsewhere it is zero.", r"u_B=\frac{B^2}{2\mu_0}=\frac{\mu_0I^2}{8\pi^2r^2}", "Energy in a shell of radius r and thickness dr:", r"dU=u_B\,(2\pi r\ell\,dr)=\frac{\mu_0I^2\ell}{4\pi}\,\frac{dr}{r}", r"U=\frac{\mu_0I^2\ell}{4\pi}\int_a^b\frac{dr}{r}=\frac{\mu_0I^2\ell}{4\pi}\ln\frac{b}{a}=\frac{1}{2}LI^2"], "L = (µ_0ℓ/2π) ln(b/a)")

N.h1("12. Mutual Induction")
N.figure(fig["mutual"], 10, "The changing current in the primary induces an emf in the secondary")
N.box("def", "Mutual induction and mutual inductance", ["<b>Mutual induction:</b> the production of an emf in a coil due to a change of the current in a neighbouring coil.", "The flux linked with coil 2 is proportional to the current in coil 1:", r"\phi_{21}=MI_1,\qquad e_2=-M\,\frac{dI_1}{dt}", "<b>M</b> is the mutual inductance. It is the flux linkage of the secondary per unit current in the primary. It is the same for both: M_{12} = M_{21} = M."])
N.bullets(["SI unit: henry. 1 H = 1 V s/A = 1 Ω s.", "M depends on the size, shape, number of turns, distance, relative position and the core.", "<b>Use your brain power:</b> the mutual potential energy of two circuits is W = MI_1I_2. So M is the mutual energy for unit currents."])
N.derivation("Two solenoids, one over the other", ["Primary: N_1 turns, length ℓ, area A. Secondary: N_2 turns wound over it.", r"B_1=\frac{\mu_0N_1I_1}{\ell},\qquad\phi_{21}=N_2B_1A", r"M=\frac{\phi_{21}}{I_1}=\frac{\mu_0N_1N_2A}{\ell}"])
N.figure(fig["charger"], 6.6, "Wireless charger of an electric toothbrush")
N.example("In a wireless battery charger the base has a solenoid of length ℓ, area A and N_B turns. The coil in the handle has N_H turns and surrounds it completely. Find the mutual inductance.", [r"B=\mu_0\,\frac{N_B}{\ell}\,i,\qquad\phi=N_HBA", r"M=\frac{\phi}{i}=\frac{\mu_0N_BN_HA}{\ell}"], "M = µ_0N_BN_HA/ℓ. The alternating current in the base induces a current in the handle, which charges the battery without any metal contact.")
N.h2("Coefficient of coupling")
N.eqs(r"M=K\sqrt{L_1L_2},\qquad K=\frac{M}{\sqrt{L_1L_2}}")
N.bullets(["K tells what part of the flux of one coil reaches the other. 0 ≤ K ≤ 1.", "K = 1: perfect coupling (coils on the same iron core). <b>K > 0.5:</b> tightly coupled. <b>K < 0.5:</b> loosely coupled. Radio coils: 0.001 to 0.05.", "K is maximum when the coils are parallel and in line. It is minimum when their axes are at right angles.", "In a clothes dryer a large M is dangerous. Its heating coils are counter wound, so that their fields cancel."])
N.example("Two coils of 75 mH and 55 mH have K = 0.75. Find M.", [r"M=K\sqrt{L_1L_2}=0.75\sqrt{75\times 55}"], "48.2 mH")
N.example("M = 1.5 H, L_1 = 5 H and L_2 = 4 H. Find K.", [r"K=\frac{1.5}{\sqrt{5\times 4}}"], "0.335 or 33.5 %")
N.figure(fig["pwires"], 7.2, "Two parallel wires carrying current to and fro")
N.derivation("Use your brain power: inductance of two parallel wires", ["The wires have radius a and separation d, and carry I in opposite directions. Between them both fields are in the same direction.", "Flux of one wire through the space between, for a length ℓ:", r"\phi_1=\int_a^{d-a}\frac{\mu_0I}{2\pi r}\,\ell\,dr=\frac{\mu_0I\ell}{2\pi}\ln\frac{d-a}{a}\approx\frac{\mu_0I\ell}{2\pi}\ln\frac{d}{a}", "The other wire gives an equal flux:", r"L=\frac{2\phi_1}{I}=\frac{\mu_0\ell}{\pi}\ln\frac{d}{a}"])

N.h1("13. Transformer")
N.box("def", "Transformer", "A device that changes a low alternating voltage into a high one, or a high into a low one, without changing the frequency. It works on <b>mutual induction</b>.")
N.figure(fig["trans"], 8, "Transformer with a laminated iron core")
N.derivation("Transformer equation", ["The core carries the same flux φ through every turn of both coils:", r"e_p=-N_p\,\frac{d\phi}{dt},\qquad e_s=-N_s\,\frac{d\phi}{dt}", r"\frac{e_s}{e_p}=\frac{N_s}{N_p}", "N_s/N_p is the <b>turns ratio</b>. In an ideal transformer there is no loss:", r"e_p\,i_p=e_s\,i_s", r"\frac{e_s}{e_p}=\frac{N_s}{N_p}=\frac{i_p}{i_s}"])
N.tbl([["Step up transformer", "Step down transformer"], ["N_s > N_p", "N_s < N_p"], ["e_s > e_p", "e_s < e_p"], ["i_s < i_p", "i_s > i_p"], ["At power stations, for transmission", "In adapters, bells, near houses"]], [8.5, 8.5])
N.bullets(["It does not work with DC. A steady current gives a steady flux, so there is no induced emf.", "<b>Losses:</b> heating of the coils (thick wire is used), eddy currents (laminated core), hysteresis (soft iron), leakage of flux.", "Power is transmitted at high voltage. The current is then small, and the loss I^2R in the lines is small."])
N.box("act", "Do you know? Induction around us", ["Electric guitar, microphone, hard disk, smart cards and wireless chargers use Faraday’s law.", "<b>Hybrid and electric cars:</b> when the brakes are applied, the motor works as a generator and charges the battery. This is called regenerative braking.", "The microtron at Savitribai Phule Pune University is an electron accelerator."])

N.h1("14. Textbook Exercise – Answers")
N.h2("Q1. Multiple choice questions")
N.qa([("(i) 100 turns, area 1 m^2, B = 1 T perpendicular to the plane; flux linkage", "NBA = 100 × 1 × 1 = <b>(B) 100 Wb</b>"), ("(ii) Rod of length ℓ moving normal to B", "<b>(A) Bℓv</b>"), ("(iii) 10 mH and 20 mH in series", "<b>(B) 30 mH</b>"), ("(iv) 10 mH, 0 to 1 A in 0.1 s", "e = 10 × 10^-3 × 1/0.1 = <b>(A) 0.1 V</b>"), ("(v) Energy for 1 A in 20 mH", "½LI^2 = ½ × 0.020 × 1 = <b>(A) 10 mJ</b>")])
N.h2("Q2. Answer in brief")
N.qa([("(i) Electromagnetic induction and Faraday’s law", "Production of an emf by a changing magnetic flux; |e| = dφ/dt. See sections 1 and 2."),
      ("(ii) Lenz’s law and conservation of energy", "See section 3. The work done against the opposing force appears as electrical energy."),
      ("(iii) Eddy currents and applications", "See section 9."),
      ("(iv) Copper disc swinging between the poles of a magnet", "Eddy currents are induced in the disc. By Lenz’s law they oppose the motion, so it stops quickly. Its mechanical energy is converted into <b>heat</b> in the disc."),
      ("(v) Why is the inductance of two coils in parallel less than that of either?", "The current divides. For the same rate of change of the total current, each coil has a smaller rate of change, so the common emf is smaller. 1/L = 1/L_1 + 1/L_2 gives L less than L_1 and L_2.")])
N.h2("Q3 to Q17. Numerical problems")
N.qa([("Q3. Faraday disc of radius R.", ["Each radius is a bar rotating about one end.", r"e=\int_0^R B\omega r\,dr=\frac{1}{2}B\omega R^2"]),
      ("Q4. Wire 20 m, 10 m/s, 0.5 × 10^-4 T.", "e = Bℓv = 0.5 × 10^-4 × 20 × 10 = 10^-2 V = <b>10 mV</b>"),
      ("Q5. Disc of 30 cm at 20 rev/s, 0.20 T.", ["(a) Area per second = 20 × π × (0.3)^2 = <b>5.65 m^2</b>", "(b) Flux cut per second = 0.20 × 5.65 = <b>1.130 Wb</b>", "(c) e = <b>1.130 V</b>"]),
      ("Q6. M = 1.5 H, current 0 to 10 A in 0.2 s; change of flux linkage?", "Δφ = MΔI = 1.5 × 10 = <b>15 Wb</b>. (The book prints 75 Wb. The number 75 is the induced emf in volt: 15/0.2 = 75 V.)"),
      ("Q7. n = 1.5 × 10^3 turns/m, 25 cm^2, N_C = 150, 3.0 A.", ["(a) B = µ_0nI = <b>5.66 × 10^-3 T</b>", "(b) N_CBA = 150 × 5.66 × 10^-3 × 25 × 10^-4 = <b>2.12 × 10^-3 Wb</b>", "(c) On reversal the change is 2 × 2.12 × 10^-3 Wb. e = 4.24 × 10^-3/0.5 = <b>8.48 × 10^-3 V</b>"]),
      ("Q8. Search coil: 2000 turns, 1.5 cm^2, 0.60 T, 0.2 s.", "e = NBA/t = 2000 × 0.60 × 1.5 × 10^-4/0.2 = <b>0.9 V</b>"),
      ("Q9. Wing span 50 m, 6 × 10^-5 T, 400 m/s.", "e = Bℓv = <b>1.2 V</b>")])
N.figure(fig["semiloop"], 5.6, "Semicircular wire of Q10")
N.qa([("Q10. Semicircular wire of radius R rotated with frequency f.", ["Area = πR^2/2, ω = 2πf.", r"\phi=\frac{\pi R^2}{2}B\cos\omega t,\qquad e_0=\frac{\pi R^2}{2}B\,(2\pi f)=\pi^2BR^2f"]),
      ("Q11. Axle 1.75 m, 50 km/h, B_V = 5 × 10^-5 T.", "v = 13.89 m/s. e = 5 × 10^-5 × 1.75 × 13.89 = 1.215 × 10^-3 V = <b>1.215 mV</b>. (The book prints 0.122 mV.)"),
      ("Q12. M = 10 mH, 5 A to 1 A in 0.2 s, R = 5 Ω.", "e = M ΔI/Δt = 10^-2 × 4/0.2 = <b>0.2 V</b>. Charge = MΔI/R = 0.04/5 = <b>8 mC</b>"),
      ("Q13. 96.0 mV at 1.20 A/s.", "M = 0.096/1.20 = <b>80 mH</b>"),
      ("Q14. Mutual inductance of a solenoid and a small coil at its centre.", "B = µ_0N_1I/ℓ, flux linkage = N_2BA. <b>M = µ_0N_1N_2A/ℓ</b>. (The ℓ is missing in the book’s answer.)"),
      ("Q15. L = 200 × 10^-6 H each, M = 4 × 10^-6 H.", "K = M/L = 4/200 = 0.02 = <b>2 %</b>"),
      ("Q16. Toroid from a bar 1 m long, 1 cm diameter; 100 turns/cm; 100 A.", ["n = 10^4 turns/m. B = µ_0nI = <b>1.256 T</b>", "L = µ_0n^2ℓA = 4π × 10^-7 × 10^8 × 1 × 7.85 × 10^-5 = 9.87 × 10^-3 H ≈ <b>10 mH</b>"]),
      ("Q17. B(t) fills a circular region of radius s. Find the induced electric field.", ["Take a circle of radius s. By symmetry E is the same all along it:", r"\oint\vec{E}\cdot d\vec{\ell}=E\,(2\pi s)=-\pi s^2\,\frac{dB}{dt}", r"E=-\frac{s}{2}\,\frac{dB}{dt}", "The emf round the circle is –πs^2(dB/dt). The expression printed in the book is this emf. If B increases upward, E is clockwise as seen from above."])])

N.h1("15. Quick Revision")
N.tbl([["Topic", "Formula"], ["Flux", "φ = BA cos θ (weber)"], ["Faraday–Lenz law", "e = –N dφ/dt"], ["Charge induced", "q = NΔφ/R (does not depend on time)"], ["Moving rod; rotating rod", "Bℓv; ½Bωℓ^2"], ["Generator", "e = NBAω sin ωt"], ["Loop pulled out", "F = B^2L^2v/R; P = B^2L^2v^2/R"], ["Self inductance", "φ = LI; e = –L dI/dt; solenoid µ_0n^2ℓA"], ["Energy; energy density", "½LI^2; B^2/2µ_0"], ["Mutual inductance", "φ_{21} = MI_1; µ_0N_1N_2A/ℓ; M = K√(L_1L_2)"], ["Transformer", "e_s/e_p = N_s/N_p = i_p/i_s"]], [6, 11])
N.box("exam", "CET / NEET / JEE corner", ["The induced charge depends only on the total change of flux. The induced emf and current depend also on the time.", "Terminal speed of a rod sliding down vertical rails: v = mgR/(B^2ℓ^2).", "L–R circuit: growth I = I_0(1 – e^{–Rt/L}), decay I = I_0e^{–Rt/L}, time constant τ = L/R.", "Two coils in series with mutual inductance: L = L_1 + L_2 ± 2M.", "Efficiency of a transformer = output power/input power.", "If the number of turns of a solenoid is doubled at the same length, L becomes 4 times."])

N.h1("16. Practice MCQs"); N.n = 0
N.mcqs([("Lenz’s law is a consequence of the conservation of", ["charge", "momentum", "energy", "mass"], "c"),
        ("The SI unit of magnetic flux is", ["tesla", "weber", "henry", "gauss"], "b"),
        ("A magnet is held at rest inside a coil. The induced emf is", ["maximum", "minimum but not zero", "zero", "infinite"], "c"),
        ("The emf of an AC generator is maximum when the plane of the coil is", ["perpendicular to B", "parallel to B", "at 45° to B", "at 30° to B"], "b"),
        ("The core of a transformer is laminated to reduce", ["hysteresis", "eddy currents", "copper loss", "flux"], "b"),
        ("1 henry is equal to", ["1 V A/s", "1 Wb A", "1 V s/A", "1 V/(A s)"], "c"),
        ("The energy stored in an inductor is", ["½LI", "LI^2", "½LI^2", "½L^2I"], "c"),
        ("If the current in a coil is doubled, its self inductance becomes", ["double", "half", "four times", "unchanged"], "d"),
        ("A transformer works on", ["self induction", "mutual induction", "eddy currents", "static charge"], "b"),
        ("A step up transformer increases", ["power", "frequency", "voltage", "current"], "c"),
        ("The emf across a bar of length ℓ rotating about one end is", ["Bωℓ^2", "½Bωℓ^2", "Bωℓ", "2Bωℓ^2"], "b"),
        ("For two coils K = 1 means", ["no coupling", "loose coupling", "perfect coupling", "opposite coupling"], "c")])
N.answer_key()
finish(N, "P12_Ch12_Electromagnetic_Induction", "Electromagnetic Induction – Notes", ["Electromagnetic induction", "induced emf", "Faraday’s law", "First law", "Second law", "flux rule", "Lenz’s law", "conservation of energy", "Jumping ring", "Magnetic flux", "weber", "Motional emf", "Lorentz force", "Rotating bar", "Magnet swinging", "Peak emf", "generator", "slip rings", "commutator", "pulsating DC", "Back emf", "Back torque", "Energy Transfer", "Eddy currents", "laminated", "Self induction", "self inductance", "henry", "long solenoid", "toroid", "series and in parallel", "Energy density", "coaxial cable", "Mutual induction", "wireless", "Coefficient of coupling", "tightly coupled", "Transformer", "turns ratio", "Step up transformer", "Step down transformer", "Hybrid"])
