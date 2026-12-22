"""Gurukul NOTES – Physics XII, Ch 10 Magnetic Fields due to Electric Current."""
import tempfile, math
from pn import *
import np12_10_figs as F
from np12_09_figs import galv
T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}; fig["galv"] = galv(f"{T}/galv.png")

# ---------------- verification ----------------
near = lambda a, b, r=0.005: abs(a - b) <= r * abs(b)
pi = math.pi; m0 = 4e-7 * pi; e = 1.6e-19; mp = 1.67e-27
assert near(500 * 1e-4 * 1.26e-4, 6.3e-6) and near(m0 * 1000 * 10 / 2, 6.28e-3) and near(m0 * 1000 * 3, 3.77e-3)
assert near(1.3e-4 * 15, 19.5e-4) and near(.02 * 9.8, .196) and near(2e-7 * 5 / .02, 5e-5)
assert near(9e-31 * 3e7 / (e * 6e-4), .281) and near(e * 6e-4 / (2 * pi * 9e-31), 1.698e7) and near(.5 * 9e-31 * 9e14 / 1.6e-16, 2.53)
assert near((2 * e * 1.88 * .246)**2 / (2 * 1.6e-12), 6.84e-27) and near(2e-7 * 10 / .008, 2.5e-4) and near(2.5e-4 * 10 * .22, 5.5e-4)
assert near(2e-7 * 5.2 / .031, 3.35e-5) and near(math.sqrt(4.76e-2 * .0135 / 2e-7), 56.7) and near(16e-6 * .024 / 2e-7, 1.92)
I = 2 * .123 * 6.4e-6 / m0; assert near(I * pi * .123**2, 5.954e-2)
B = m0 * 2.3 / (2 * .097); assert near(B, 1.49e-5) and near(B / 2**1.5, 5.27e-6) and near(m0 * 100 * .4 / .16, 3.142e-4) and near(pi * mp / (e * 1.4), 2.34e-8)
assert near(1.5e-9 * 30 / (50 * 15e-4 * .05), 1.2e-5) and near(m0 * 1000 / pi * 5, 2e-3) and near(.1 * 5e-2 / (2e-7 * 1000), 25) and near(.5 * mp * (2 * pi * 1e7 * .6)**2 / 1.6e-13, 7.42)

N = PNotes("PHYSICS – XII", "Ch10", class_label="12")
N.title("Chapter 10 : Magnetic Fields due to Electric Current", "Complete notes for HSC Board (Std XII)  •  with CET / NEET / JEE points")
N.box("key", "Chapter at a glance", ["<b>Part 1 – Force:</b> a magnetic field exerts a force on a moving charge, on a current carrying wire, and a torque on a current loop. Uses: cyclotron, motor, galvanometer.", "<b>Part 2 – Field:</b> a current produces a magnetic field. We calculate it by the <b>Biot–Savart law</b> and by <b>Ampere’s law</b> for a wire, arc, loop, solenoid and toroid."])

N.h1("1. Introduction")
N.para("Hans Christian Oersted discovered that an electric current in a wire produces a magnetic field. Gauss, Henry and Faraday showed that magnetic and electric fields are closely related, and Maxwell gave the complete theory. Motors, generators, communication systems and computers are based on it.")
N.figure(fig["thumb"], 10.6, "Magnetic field around a straight current. The field lines are circles around the wire")
N.box("remember", "Right hand thumb rule", "Hold the wire in the right hand with the thumb along the current. The curled fingers show the direction of the magnetic field.")
N.box("remember", "Symbols", "⊗ is a field (or current) going <b>into</b> the paper, like the tail of an arrow. ⊙ is a field coming <b>out</b> of the paper, like its tip.")
N.figure(fig["trywires"], 9.6, "Two hanging wires with currents")
N.activity("Try this: force between two wires", ["Hang two wires from an insulating support and connect them to a cell.", "Currents in opposite directions: the wires <b>repel</b>. Currents in the same direction: they <b>attract</b>.", "The wires as a whole are electrically neutral. So this is not an electrostatic force. It is a <b>magnetic force</b>."])
N.figure(fig["twowire"], 6.4, "The field of wire 1 acts on the electrons moving in wire 2")
N.para("Wire 1 produces a field into the paper at wire 2. The electrons of wire 2 move opposite to the current. They experience a force towards wire 1, so wire 2 is attracted.")
N.para("<b>Do you know?</b> High tension power lines produce strong magnetic fields. Exposure should be kept below 0.5 milligauss.")

N.h1("2. Magnetic Force and Lorentz Force")
N.eqs(r"\vec{F}_m=q\,(\vec{v}\times\vec{B}),\qquad F_m=qvB\sin\theta")
N.para("For an electron q = –e, so the force is opposite to <b>v</b> × <b>B</b>.")
N.box("def", "Lorentz force", ["The total force on a charge q moving with velocity <b>v</b> in a region having both an electric field <b>E</b> and a magnetic field <b>B</b>:", r"\vec{F}=q\,[\vec{E}+(\vec{v}\times\vec{B})]=\vec{F}_e+\vec{F}_m"])
N.figure(fig["cross"], 5, "v × B is perpendicular to both v and B")
N.tbl([["Electric force qE", "Magnetic force q(v × B)"], ["Acts on a charge at rest or in motion", "Acts only on a <b>moving</b> charge"], ["Along the field", "Perpendicular to both v and B"], ["Does work; changes the speed", "<b>Does no work</b>; changes only the direction"], ["Does not depend on velocity", "Depends on speed and direction of velocity"]], [8.5, 8.5])
N.h2("Consequences")
N.bullets(["If v is parallel or antiparallel to B, θ = 0° or 180° and F_m = 0.", "If the charge is stationary, v = 0 and F_m = 0, even if B ≠ 0.", "F_m is always perpendicular to v. So <b>F</b>·<b>v</b> = 0: the magnetic force does no work. Speed and kinetic energy remain constant."])
N.h2("Unit of magnetic field")
N.eqs(r"B=\frac{F}{qv\sin\theta},\qquad 1\;\mathrm{tesla}=1\;\frac{\mathrm{N\,s}}{\mathrm{C\,m}},\qquad [B]=[M^1L^0T^{-2}I^{-1}]")
N.para("B is 1 T if a charge of 1 C moving at 1 m/s perpendicular to B experiences a force of 1 N. <b>1 T = 10^4 gauss.</b> Gauss is not an SI unit.")
N.tbl([["Source", "Magnetic field"], ["Earth’s surface", "about 3.6 × 10^–5 T = 0.36 gauss"], ["MRI (medical imaging)", "1.5 T to 7 T"], ["NMR experiments", "up to 14 T, with superconducting coils"]], [8.5, 8.5])
N.figure(fig["ex101"], 13, "Three situations of the next example")
N.example("A positively charged particle travels with velocity v through a uniform field B as shown. What is the direction of the magnetic force in each case?", ["Use the unit vectors: x × y = z, y × z = x, z × x = y.", "(a) v is along –x and B along –z. (–x) × (–z) = x × z = –y.", "(b) v is along –z and B along +y. (–z) × y = –(z × y) = +x.", "(c) v and B are antiparallel, θ = 180°, sin θ = 0. The force is zero."], "(a) –y, (b) +x, (c) zero (for (a) the book prints +y, but x × z = –y)")

N.h1("3. Cyclotron Motion")
N.figure(fig["circpath"], 6.2, "Positive charge in a field directed into the paper")
N.derivation("Circular motion in a uniform magnetic field", ["Let v be perpendicular to B. The force qvB has a constant size and is always perpendicular to v. So it acts as the centripetal force of a uniform circular motion:", r"qvB=\frac{mv^2}{R}", r"mv=p=qBR\,", "This is the <b>cyclotron formula</b>. The radius is", r"R=\frac{mv}{qB}", "Period and frequency:", r"T=\frac{2\pi R}{v}=\frac{2\pi m}{qB},\qquad f_c=\frac{1}{T}=\frac{qB}{2\pi m}"])
N.box("remember", "Most important point", "T and f_c do <b>not</b> depend on the speed or the radius. A faster particle moves in a bigger circle, but takes the same time.")
N.h2("Cyclotron accelerator")
N.para("It is a machine that accelerates charged particles (ions) to high energies. Lawrence and Livingston made it in 1934 to study nuclear structure. High energy beams (MeV to GeV) are also used to treat some tumours.")
N.figure(fig["cyclo"], 8.4, "Cyclotron (view from the top)")
N.box("key", "Principle", "An ion is accelerated again and again by an alternating electric field, while a perpendicular magnetic field keeps it in circular motion. The frequency of revolution does not depend on the energy. The electric and magnetic fields are perpendicular to each other (<b>crossed fields</b>).")
N.tbl([["Part", "Description"], ["Dees D_1, D_2", "Two hollow semicircular metal chambers with a small gap between them"], ["Electromagnet", "Uniform field B up to 1.5 T, perpendicular to the plane of the dees"], ["AC supply", "Up to 10000 V at about 10 MHz, connected between the dees"], ["Ion source P", "Placed in the gap; produces positive ions"], ["Vacuum chamber", "Encloses everything, so that ions do not collide with air molecules"]], [4.5, 12.5])
N.h2("Working")
N.numbered(["An ion from P is attracted by the dee which is negative at that time, and enters it.", "Inside a dee (hollow conductor) E = 0. Only B acts, so the ion moves in a semicircle with constant speed.", "It reaches the gap after a time T/2. At this moment the polarity of the dees is reversed, so the ion is accelerated again. It gains the kinetic energy qV at each crossing.", "As the speed increases, the radius increases. The path is a <b>spiral</b>.", "At the outermost radius R_{exit} the ion is deflected and taken out through the exit slit."])
N.box("def", "Resonance condition", "The frequency of the applied voltage must be equal to the cyclotron frequency: f_a = f_c = qB/2πm.")
N.derivation("Maximum kinetic energy", [r"v=\frac{qBR_{exit}}{m}", r"K.E.=\frac{1}{2}mv^2=\frac{q^2B^2R_{exit}^2}{2m}", "So the final energy is proportional to R^2_{exit} and to B^2. It does not depend on the voltage V. A lower V only means more revolutions."])
N.box("act", "Do you know? Accelerators in India", ["Synchrotron, a 2 GeV electron accelerator, at Raja Ramanna Centre for Advanced Technology, Indore.", "Microtron (8 to 10 MeV electrons) at the Physics Department, Savitribai Phule Pune University."])

N.h1("4. Helical Motion")
N.figure(fig["helix"], 11.4, "Helical path of a charged particle")
N.para("Suppose v makes an angle with B. Resolve it into two components:")
N.bullets(["<b>v_{∥} (parallel to B):</b> force = qv_{∥}B sin 0° = 0. This component does not change. The particle moves along B uniformly.", "<b>v_{⊥} (perpendicular to B):</b> produces uniform circular motion with radius mv_{⊥}/(qB)."])
N.para("The two motions together give a <b>helix</b>, with its axis along B. The distance moved along B in one revolution is the <b>pitch</b> = v_{∥}T = 2πmv_{∥}/(qB).")
N.figure(fig["ex102"], 7.4, "A particle deflected in a magnetic field")
N.example("A particle of charge q enters a region of width L having a uniform field B coming out of the paper. It is deflected upward by s. Find the sign of the charge and its momentum p.", ["v is along +x and B is out of the paper (+z). x × z = –y. But the force is along +y. So the charge is <b>negative</b>.", "For a small deflection the force is qvB along y, and the acceleration is a = qvB/m.", r"s=\frac{1}{2}\,\frac{qvB}{m}\,t^2,\qquad t=\frac{L}{v}", r"s=\frac{1}{2}\,\frac{qBL^2}{mv}\;\Rightarrow\;p=mv=\frac{qBL^2}{2s}"], "Negative; p = qBL^2/(2s)")

N.h1("5. Magnetic Force on a Current Carrying Wire")
N.h2("(i) Straight wire")
N.figure(fig["wireF"], 9, "Electrons drift to the right; the force on the wire is upward")
N.derivation("F = ILB", ["A wire of length L carries a current I in a field B perpendicular to it. v_d is the drift velocity. The charge q in the length L crosses the plane pp in the time t = L/v_d:", r"q=It=\frac{IL}{v_d}", r"\vec{F}_m=q(\vec{v}_d\times\vec{B})\;\Rightarrow\;F_m=\frac{IL}{v_d}\,v_dB\sin 90^\circ=ILB", "If the wire is not perpendicular to B:", r"\vec{F}_m=I\,\vec{L}\times\vec{B},\qquad F_m=ILB\sin\theta", "L is a vector along the current."])
N.h2("(ii) Wire of any shape")
N.figure(fig["arbwire"], 6, "Force on a small element of the wire")
N.eqs(r"d\vec{F}_m=I\,d\vec{\ell}\times\vec{B},\qquad\vec{F}_m=I\int d\vec{\ell}\times\vec{B}=I\left[\int d\vec{\ell}\right]\times\vec{B}\;\;\;(\mathrm{uniform}\;B)")
N.para("So in a uniform field a bent wire has the same force as a straight wire joining its ends.")
N.h2("Closed circuit in a uniform field")
N.eqs(r"\vec{F}_m=I\left[\oint d\vec{\ell}\right]\times\vec{B}=0")
N.para("The vectors d<b>ℓ</b> around a closed loop add up to zero. So the <b>net force on a closed circuit in a uniform magnetic field is zero</b>. But a torque can act on it.")
N.figure(fig["ex103"], 5.4, "Loop hanging in a magnetic field")
N.example("A square loop of side a, loaded with a bulb of mass m, has its upper side in a uniform horizontal field B. For what current will it hang in air?", ["The forces on the two vertical sides are equal and opposite. The upward force on the horizontal side is IaB.", r"IaB=mg\;\Rightarrow\;I=\frac{mg}{Ba}"], "I = mg/(Ba)")

N.h1("6. Torque on a Current Loop")
N.figure(fig["motor"], 9.4, "Current loop in a magnetic field: principle of an electric motor")
N.para("Equal and opposite forces act on the sides ab and cd. They act along different lines, so they form a couple and turn the loop. This is the principle of an <b>electric motor</b>.")
N.box("remember", "Right hand rule for force", "Stretch the thumb, first finger and middle finger of the right hand at right angles. First finger → current, middle finger → magnetic field, thumb → force.")
N.figure(fig["coila"], 7, "Forces on the four sides of the loop")
N.figure(fig["coilb"], 6.8, "Side view. n̂ makes an angle θ with B")
N.derivation("τ = NIAB sin θ", ["The rectangular loop has the sides ℓ_1 (ab and cd) and ℓ_2 (bc and da). Its normal makes an angle θ with B.", "<b>Sides bc and da:</b>", r"F_2=F_4=I\ell_2B\sin(90^\circ-\theta)", "They are equal, opposite and along the same line (the axis). They cancel.", "<b>Sides ab and cd</b> are perpendicular to B:", r"F_1=F_3=I\ell_1B", "They are equal and opposite, but not along the same line. The arm of each force about the axis is (ℓ_2/2) sin θ.", r"\tau=I\ell_1B\,\frac{\ell_2}{2}\sin\theta+I\ell_1B\,\frac{\ell_2}{2}\sin\theta=I\ell_1\ell_2B\sin\theta=IAB\sin\theta", "For N turns:", r"\tau=NIAB\sin\theta", "This is true for a plane coil of <b>any shape</b>."])
N.tbl([["θ (between normal and B)", "Plane of the coil", "Torque"], ["0°", "perpendicular to B", "zero"], ["90°", "parallel to B", "NIAB (maximum)"]], [6, 6, 5])
N.para("<b>How does a motor make full rotations?</b> When the coil passes the position of zero torque, the current in it must be reversed. Otherwise the torque would turn it back. A <b>commutator</b> with carbon brushes reverses the current every half turn, so the torque always acts in the same sense.")
N.h2("Moving coil galvanometer")
N.figure(fig["galvf"], 6.8, "Suspended type moving coil galvanometer (front view)")
N.figure(fig["galv"], 6.6, "Radial field between curved poles (top view)")
N.para("<b>Construction:</b> a coil of many turns is suspended or pivoted in a <b>radial uniform magnetic field</b>. The field is made radial and strong by curved pole pieces and a soft iron cylindrical core. A spring gives the opposing torque. The deflection is read by a pointer, or by a mirror and light beam.")
N.derivation("Deflection is proportional to current", ["In a radial field the plane of the coil is always parallel to B, so sin θ = 1. The deflecting torque is", r"\tau_d=NIAB", "The restoring torque of the spring for a deflection φ is Kφ. K is the torsional constant (torque per unit twist). In the steady position", r"K\phi=NIAB\;\Rightarrow\;\phi=\left(\frac{NAB}{K}\right)I", r"\phi\propto I", "So the scale is uniform."])

N.h1("7. Magnetic Dipole Moment and Potential Energy")
N.box("def", "Magnetic dipole moment of a current loop", ["µ = NIA, along the normal n̂ to the plane of the coil. If the fingers of the right hand curl along the current, the thumb gives the direction of µ. SI unit: A m^2 or J/T."])
N.eqs(r"\vec{\tau}=\vec{\mu}\times\vec{B},\qquad\tau=\mu B\sin\theta")
N.derivation("Potential energy of a dipole", ["Work done in turning the dipole from 90° (taken as zero energy) to θ:", r"U=\int_{90^\circ}^{\theta}\mu B\sin\theta\,d\theta=-\mu B\cos\theta", r"U=-\vec{\mu}\cdot\vec{B}"])
N.figure(fig["umin"], 7.4, "Positions of minimum and maximum potential energy")
N.tbl([["Quantity", "Electric dipole", "Magnetic dipole"], ["Moment", "p = q(2ℓ)", "µ = NIA"], ["Torque", "p × E", "µ × B"], ["Potential energy", "–p·E", "–µ·B"], ["Minimum energy (stable)", "–pE at 0°", "–µB at 0°"], ["Maximum energy (unstable)", "+pE at 180°", "+µB at 180°"]], [6, 5.5, 5.5])
N.example("A coil has 500 turns and an area 1.26 × 10^-4 m^2. A current of 100 µA passes through it. Find its magnetic moment.", [r"\mu=NIA=500\times 100\times 10^{-6}\times 1.26\times 10^{-4}"], "6.3 × 10^-6 A m^2 (or J/T)")

N.h1("8. Biot–Savart Law")
N.figure(fig["biot"], 6.8, "A current element Idℓ produces the field dB at P")
N.box("def", "Biot–Savart law", ["The magnetic field dB at a point due to a current element Id<b>ℓ</b> is directly proportional to the current I, to the length dℓ and to sin θ, and inversely proportional to the square of the distance r.", r"dB=\frac{\mu_0}{4\pi}\,\frac{I\,d\ell\,\sin\theta}{r^2},\qquad d\vec{B}=\frac{\mu_0}{4\pi}\,\frac{I\,d\vec{\ell}\times\vec{r}}{r^3}"])
N.bullets(["θ is the angle between d<b>ℓ</b> and <b>r</b>. <b>r</b> is directed from the element to the point.", "µ_0 = 4π × 10^–7 T m/A ≈ 1.26 × 10^–6 T m/A is the <b>permeability of free space</b>.", "The direction of dB is that of d<b>ℓ</b> × <b>r</b>: perpendicular to the plane of the element and the point.", "It is an inverse square law. (r^3 is in the denominator of the vector form, but r is in the numerator.)", "The total field is the vector sum (integral) over the whole wire."])
N.tbl([["", "Coulomb’s law", "Biot–Savart law"], ["Source", "charge dq (scalar)", "current element Idℓ (vector)"], ["Distance", "1/r^2", "1/r^2"], ["Direction", "along the line joining", "perpendicular to dℓ and r"], ["Angle", "no dependence", "depends on sin θ; zero on the line of the element"]], [3, 6, 8])

N.h1("9. Field due to a Long Straight Wire")
N.figure(fig["longwire"], 5.8, "Long straight wire")
N.derivation("B = μ₀I/2πR", ["P is at the perpendicular distance R. For an element dℓ at the distance ℓ from the foot of the perpendicular:", r"r=\sqrt{\ell^2+R^2},\qquad\sin\theta=\sin(\pi-\theta)=\frac{R}{\sqrt{\ell^2+R^2}}", "At P, all elements give dB in the same direction (into the paper). The upper and lower halves contribute equally:", r"B=2\int_0^{\infty}\frac{\mu_0}{4\pi}\,\frac{I\,d\ell\sin\theta}{r^2}=\frac{\mu_0I}{2\pi}\int_0^{\infty}\frac{R\,d\ell}{(\ell^2+R^2)^{3/2}}", "<b>The integral:</b> put ℓ = R tan α, so dℓ = R sec^2α dα. The limits are 0 to π/2.", r"\int_0^{\infty}\frac{d\ell}{(\ell^2+R^2)^{3/2}}=\int_0^{\pi/2}\frac{R\sec^2\alpha\,d\alpha}{R^3\sec^3\alpha}=\frac{1}{R^2}\int_0^{\pi/2}\cos\alpha\,d\alpha=\frac{1}{R^2}", r"B=\frac{\mu_0I}{2\pi}\,R\,\frac{1}{R^2}=\frac{\mu_0I}{2\pi R}"])
N.bullets(["B ∝ I and B ∝ 1/R. The lines are circles around the wire.", "For a <b>semi-infinite</b> wire (P opposite its end), only one half contributes: B = µ_0I/(4πR).", "For a wire of finite length: B = (µ_0I/4πR)(sin α_1 + sin α_2), where α_1 and α_2 are the angles made at P by its two ends."])

N.h1("10. Force between Two Long Parallel Wires")
N.figure(fig["parallel"], 9, "Forces between parallel currents")
N.derivation("F/L = μ₀I₁I₂/2πd", ["The field of wire 1 at wire 2 is", r"B=\frac{\mu_0I_1}{2\pi d}", "It is perpendicular to wire 2. The force on a length L of wire 2 is", r"F_{21}=I_2LB=\frac{\mu_0I_1I_2}{2\pi d}\,L", r"\frac{F}{L}=\frac{\mu_0}{2\pi}\,\frac{I_1I_2}{d}", "In the same way wire 2 exerts on wire 1 an equal and opposite force: F_{21} = –F_{12}."])
N.box("remember", "Result", "<b>Parallel currents attract. Antiparallel currents repel.</b>")
N.box("def", "Definition of the ampere", ["One ampere is that constant current which, if maintained in two infinitely long straight parallel wires 1 m apart in vacuum, produces between them a force of 2 × 10^–7 N per metre of length.", "Check: F/L = (µ_0/2π)(1 × 1/1) = 2 × 10^–7 N/m. This was the definition before the 2019 revision of SI units."])
N.para("<b>Use your brain power:</b> F_{21} = –F_{12} is consistent with Newton’s third law. The two forces act on two different wires, are equal and opposite, and act along the same line. The mutual pulls of the Earth and the Sun are similar.")

N.h1("11. Field due to a Circular Arc and a Circular Loop")
N.figure(fig["arc"], 5, "Field at the centre of an arc")
N.derivation("At the centre of an arc and of a circle", ["The arc AB of radius r subtends an angle θ (in radians) at O. Every element is perpendicular to r:", r"dB=\frac{\mu_0}{4\pi}\,\frac{I\,d\ell}{r^2},\qquad d\ell=r\,d\theta", "All dB are in the same direction, so", r"B=\frac{\mu_0}{4\pi}\,\frac{I}{r}\int_0^{\theta}d\theta=\frac{\mu_0I\theta}{4\pi r}", "For a <b>full circle</b> θ = 2π:", r"B=\frac{\mu_0I}{2r},\qquad\mathrm{for}\;N\;\mathrm{turns}\;\;B=\frac{\mu_0NI}{2r}"])
N.figure(fig["ex105"], 7.4, "Two straight parts and a semicircle")
N.example("Find the field at the centre O of the semicircle due to each of the three sections, and the total.", ["Sections (i) and (iii): O is on the line of the wire. θ is 0° or 180°, so sin θ = 0 and B = 0.", "Section (ii): θ = π.", r"B=\frac{\mu_0I\pi}{4\pi R}=\frac{\mu_0I}{4R}", "The current goes over the arc from left to right, that is clockwise. By the right hand rule B is into the paper."], "µ_0I/4R, into the paper (the book prints “out of the paper”)")
N.h2("Field on the axis of a circular loop")
N.figure(fig["axial"], 7.2, "Field at a point P on the axis")
N.derivation("Axial field", ["The loop of radius R is in the xy plane. P is on the z axis at the distance z. For every element r^2 = R^2 + z^2, and dℓ is perpendicular to r:", r"dB=\frac{\mu_0}{4\pi}\,\frac{I\,d\ell}{z^2+R^2}", "Resolve dB. The components dB_{⊥} of opposite elements cancel. Only the components along the axis add up:", r"dB_z=dB\cos\theta,\qquad\cos\theta=\frac{R}{r}=\frac{R}{\sqrt{z^2+R^2}}", r"B_z=\frac{\mu_0}{4\pi}\,\frac{IR}{(z^2+R^2)^{3/2}}\oint d\ell=\frac{\mu_0}{4\pi}\,\frac{IR}{(z^2+R^2)^{3/2}}\,2\pi R", r"B_z=\frac{\mu_0IR^2}{2(z^2+R^2)^{3/2}}", "<b>At the centre</b> z = 0:", r"B_0=\frac{\mu_0I}{2R}"])
N.h2("Loop as a magnetic dipole")
N.figure(fig["loopline"], 6.8, "Calculated field lines of a current loop")
N.para("The lines come out of one face of the loop (it acts as a <b>north pole</b>) and enter the other face (<b>south pole</b>). If the current is anticlockwise as you see it, that face is north.")
N.derivation("Far away from the loop", ["For z >> R, with the area A = πR^2 and the moment m = IA:", r"B_z=\frac{\mu_0IR^2}{2z^3}=\frac{\mu_0IA}{2\pi z^3}=\frac{\mu_0}{4\pi}\,\frac{2m}{z^3}", "This is similar to the axial field of an electric dipole:", r"E=\frac{1}{4\pi\varepsilon_0}\,\frac{2p}{z^3}"])
N.box("act", "Use your brain power", ["<b>Field on the perpendicular bisector:</b> for an electric dipole E = p/(4πε_0x^3). Replace p by m and 1/4πε_0 by µ_0/4π: B = (µ_0/4π)(m/x^3) for x >> R.", "<b>Fundamental difference:</b> the two charges of an electric dipole can be separated. The two poles of a magnetic dipole cannot be separated, because magnetic monopoles do not exist. Also, electric lines begin and end on charges, but magnetic lines are closed loops."])
N.example("A closely wound coil of 1000 turns has a radius of 1 m. Find the field at its centre for a current of 10 A.", [r"B=\frac{\mu_0NI}{2R}=\frac{4\pi\times 10^{-7}\times 10^3\times 10}{2\times 1}"], "6.28 × 10^-3 T")

N.h1("12. Ampere’s Law")
N.box("def", "Ampere’s circuital law", ["The line integral of the magnetic field around any closed path is equal to µ_0 times the net current enclosed by that path.", r"\oint\vec{B}\cdot d\vec{\ell}=\mu_0I"])
N.figure(fig["amploop"], 7.6, "Amperian loop enclosing three currents")
N.bullets(["The closed path is an imaginary curve called the <b>Amperian loop</b>.", "<b>Sign rule:</b> curl the right hand fingers along the direction of integration. A current along the thumb is positive, opposite to it negative.", "In the figure: ∮B cos θ dℓ = µ_0(I_1 + I_2 – I_3).", "I_4 is outside the loop. Its contribution to the integral is zero, although it does change B at each point.", "The law is due to André-Marie Ampere (1775–1836). It is useful when the current has symmetry. <b>Ampere’s law plays the same role in magnetism as Gauss’ law in electrostatics.</b>"])
N.h2("Long straight wire by Ampere’s law")
N.figure(fig["ampwire"], 5.8, "Circular Amperian loop around a wire")
N.para("By symmetry B is tangential and has the same value everywhere on a circle of radius r:")
N.eqs(r"\oint\vec{B}\cdot d\vec{\ell}=B\,(2\pi r)=\mu_0I\;\;\Rightarrow\;\;B=\frac{\mu_0I}{2\pi r}")
N.para("This is the same as the result of the Biot–Savart law, but it is much shorter.")
N.figure(fig["coax"], 5, "Cross section of a coaxial cable")
N.example("A coaxial cable has a central core of radius a and an outer conductor of radius b. They carry equal and opposite currents I. Find B for (i) a < r < b, (ii) r > b.", ["By symmetry B is tangential to circles around the axis.", r"(i)\;B\,(2\pi r)=\mu_0I\;\Rightarrow\;B=\frac{\mu_0I}{2\pi r}", r"(ii)\;B\,(2\pi r)=\mu_0(I-I)=0\;\Rightarrow\;B=0"], "µ_0I/(2πr), anticlockwise for a core current towards you; zero outside")

N.h1("13. Solenoid and Toroid")
N.h2("(a) Solenoid")
N.figure(fig["solen"], 9.2, "Calculated field lines of a short solenoid")
N.para("A <b>solenoid</b> is a long, closely wound helical coil. Its length is much larger than its diameter. Inside, the field is strong, uniform and parallel to the axis. Outside, it is very weak. In an <b>ideal solenoid</b> the length is infinite and the turns are perfectly close. Then B = 0 outside.")
N.figure(fig["solamp"], 10.4, "Amperian loop abcd for an ideal solenoid")
N.derivation("B = μ₀ni", ["Take the rectangular loop abcd, with ab = L inside and cd outside.", r"\oint\vec{B}\cdot d\vec{\ell}=\int_a^b+\int_b^c+\int_c^d+\int_d^a", "ab: B is parallel to dℓ, so the integral is BL.", "bc and da: B is perpendicular to dℓ (or zero outside), so 0.", "cd: outside, B = 0, so 0.", "n is the number of turns per unit length and i the current in the wire. The current enclosed is I = nLi.", r"BL=\mu_0nLi\;\Rightarrow\;B=\mu_0ni"])
N.para("It does not depend on the diameter of the solenoid. For a real long solenoid it is valid near the middle. At the ends it becomes half: µ_0ni/2.")
N.example("A solenoid of length 25 cm and inner radius 1 cm has 250 turns and carries 3 A. Find B inside.", [r"B=\mu_0ni=4\pi\times 10^{-7}\times\frac{250}{0.25}\times 3"], "3.77 × 10^-3 T")
N.h2("(b) Toroid")
N.figure(fig["toroid"], 6.2, "Cross section of a toroid")
N.para("A <b>toroid</b> is a solenoid bent into a closed ring, like the tube of a tyre. The field lines are concentric circles inside the ring.")
N.derivation("B = μ₀Ni/2πR", ["Take a circular Amperian loop of radius R along the central axis of the tube. N is the total number of turns:", r"B\,(2\pi R)=\mu_0Ni\;\Rightarrow\;B=\frac{\mu_0Ni}{2\pi R}"])
N.para("B ∝ 1/R, so the field is not exactly uniform over the cross section, unlike in a solenoid.")
N.box("act", "Use your brain power: B outside an ideal toroid", ["<b>Loop in the central empty space:</b> it encloses no current, so B = 0.", "<b>Loop outside the ring:</b> it encloses N currents going in and N coming out. The net current is zero, so B = 0.", "An ideal toroid is perfectly circular, with uniform and closely packed turns."])
N.h2("Which law for which case?")
N.tbl([["Current distribution", "Field"], ["Long straight wire", "µ_0I/2πR"], ["Centre of an arc of angle θ", "µ_0Iθ/4πr"], ["Centre of a circular coil", "µ_0NI/2R"], ["Axis of a loop", "µ_0IR^2/[2(z^2 + R^2)^{3/2}]"], ["Long solenoid", "µ_0ni"], ["Toroid", "µ_0Ni/2πR"]], [8.5, 8.5])

N.h1("14. Textbook Exercise – Answers")
N.h2("Q1. Multiple choice questions")
N.figure(fig["q1ii"], 8.6, "The two loops of (ii)")
N.qa([("(i) Straight–semicircle–straight wire; field at the centre P", "Straight parts give zero. <b>(C) µ_0I/4R</b>"),
      ("(ii) ∮B·dℓ in the cases (a) and (b)", ["(a) At the lower left the wire is in front of the loop, and at the upper right it is behind it. So the current goes <b>into</b> the paper through the loop. The loop is traced anticlockwise, for which the positive direction is out of the paper. So the integral is –µ_0I.", "(b) The wire does not pass through the loop, so 0. <b>Option (A)</b>"]),
      ("(iii) A proton enters at the origin along +x; B is into the paper.", "v × B = x × (–z) = +y. It moves along a circular path, bending towards the <b>positive y axis</b>. None of the printed options says this exactly. (B) “curved path, bending towards positive x axis” appears to be a misprint for the positive y axis."),
      ("(iv) 15 A from west to east; B = 1.3 × 10^-4 T from south to north.", "F = ILB = 19.5 × 10^-4 ≈ 20 × 10^-4 N. East × north = up. <b>(D) upward</b>"),
      ("(v) Kinetic energy of a charge in a magnetic field", "The magnetic force does no work. <b>(A) remains unchanged</b>")])
N.h2("Q2 to Q21. Numerical problems")
N.qa([("Q2. Wire of 20 g and 1 m levitated by 1 A.", "ILB = mg. B = 0.02 × 9.8/(1 × 1) = <b>0.196 T</b>. (The book prints 196 T.)"),
      ("Q3. 5 A, at 2 cm.", "B = 2 × 10^-7 × 5/0.02 = <b>5 × 10^-5 T</b>. (The book prints 2.5 × 10^-5 T.)"),
      ("Q4. Electron at 3 × 10^7 m/s, B = 6 × 10^-4 T.", ["R = mv/(eB) = 9 × 10^-31 × 3 × 10^7/(1.6 × 10^-19 × 6 × 10^-4) = <b>0.28 m</b>", "f = eB/(2πm) = <b>17 MHz</b>. (The book prints 18.7 MHz.)", "K.E. = ½mv^2 = 4.05 × 10^-16 J = <b>2.53 keV</b>", "(The speed is printed as 3 × 10^-7 m/s in the question; it should be 3 × 10^7 m/s.)"]),
      ("Q5. Alpha particle, 10 MeV, B = 1.88 T, R = 24.6 cm. Mass?", [r"m=\frac{q^2B^2R^2}{2\,K.E.}=\frac{(3.2\times 10^{-19}\times 1.88\times 0.246)^2}{2\times 1.6\times 10^{-12}}", "= <b>6.84 × 10^-27 kg</b>. (The book prints 6.62 × 10^-27 kg.)"]),
      ("Q6. Opposite currents 10 A, separation 8 mm, AB = 22 cm.", ["Field of wire 2 at AB: B = 2 × 10^-7 × 10/0.008 = <b>2.5 × 10^-4 T, into the paper</b>.", "F = ILB = 10 × 0.22 × 2.5 × 10^-4 = <b>5.5 × 10^-4 N, repulsive</b> (away from wire 2).", "(The book prints 2.75 × 10^-4 kg. That is half of this value, and the unit should be newton.)"])])
N.figure(fig["q6"], 4.4, "Wires of Q6")
N.qa([("Q7. 5.2 A, at 3.1 cm.", "B = 2 × 10^-7 × 5.2/0.031 = <b>3.35 × 10^-5 T</b>. (The book prints 8.35 × 10^-5 T.)"),
      ("Q8. d = 1.35 cm, F/L = 4.76 × 10^-2 N/m.", "I^2 = (F/L)d/(2 × 10^-7) = 3213. I = <b>56.7 A</b>"),
      ("Q9. 16 µT at 2.4 cm.", "I = 16 × 10^-6 × 0.024/(2 × 10^-7) = <b>1.92 A</b>"),
      ("Q10. Loop of radius 12.3 cm, B = 6.4 × 10^-6 T at the centre.", "I = 2RB/µ_0 = 1.253 A. µ = IπR^2 = <b>5.95 × 10^-2 A m^2</b>"),
      ("Q11. R = 9.7 cm, 2.3 A.", ["(a) B = µ_0I/2R = <b>1.49 × 10^-5 T</b>", "(b) z = R: B = µ_0I/(2R × 2^{3/2}) = <b>5.27 × 10^-6 T</b>. (The book prints 1.68 × 10^-6 T.)"]),
      ("Q12. 100 turns, 8 cm, 0.40 A.", "B = µ_0NI/2R = <b>3.142 × 10^-4 T</b>"),
      ("Q13. Time for reversing the field; B = 1.4 Wb/m^2, proton.", "t = T/2 = πm/(qB) = <b>2.34 × 10^-8 s</b>"),
      ("Q14. 50 turns, 5 cm × 3 cm, 0.05 T, K = 1.5 × 10^-9 N m/degree, 30°.", "I = Kφ/(NAB) = 4.5 × 10^-8/(50 × 15 × 10^-4 × 0.05) = <b>1.2 × 10^-5 A</b>"),
      ("Q15. Length π m, 1000 turns, 5 A.", "B = 4π × 10^-7 × (1000/π) × 5 = <b>2 × 10^-3 T</b>"),
      ("Q16. Toroid 10 cm, 1000 turns, 5 × 10^-2 T.", "I = 2πRB/(µ_0N) = <b>25 A</b>"),
      ("Q17. Radius 60 cm, 10 MHz, proton.", "v = 2πfR = 3.77 × 10^7 m/s. K.E. = ½mv^2 = 1.187 × 10^-12 J = <b>7.42 MeV</b>. (The book prints 7.515 MeV.)"),
      ("Q18. 270° arc closed by a chord.", ["Arc: θ = 3π/2, so B_1 = (µ_0I/4πR)(3π/2).", "Chord: its distance from P is R/√2, and each end makes 45°:", r"B_2=\frac{\mu_0I}{4\pi(R/\sqrt{2})}(\sin 45^\circ+\sin 45^\circ)=\frac{\mu_0I}{4\pi R}\times 2", "Both are into the paper (clockwise current).", r"B=\frac{\mu_0I}{4\pi R}\left[\frac{3\pi}{2}+2\right]", "(The book prints √2 in place of 2.)"])])
N.figure(fig["q18"], 4.8, "Loop of Q18")
N.qa([("Q19. Two parallel wires going into the paper, a distance R apart.", ["P is at the distance r = R/(2 cos θ) from each wire. Each field is B_1 = µ_0I/(2πr), perpendicular to its r. The vertical components cancel, and the horizontal components add:", r"B=2B_1\sin\theta=2\,\frac{\mu_0I}{2\pi}\,\frac{2\cos\theta}{R}\,\sin\theta=\frac{\mu_0I}{\pi R}\sin 2\theta", "It is <b>parallel to the plane containing the wires</b> and perpendicular to the wires (towards the right for P above them)."])])
N.figure(fig["q19"], 5.4, "Fields at P in Q19")
N.qa([("Q20. J = J_0r/a. Field inside at the distance r.", ["Current enclosed within the radius r:", r"I_r=\int_0^r\frac{J_0r}{a}\,2\pi r\,dr=\frac{2\pi J_0r^3}{3a}", r"B\,(2\pi r)=\mu_0I_r\;\Rightarrow\;B=\frac{\mu_0J_0r^2}{3a}"]),
      ("Q21. The same with uniform J.", ["I_r = Jπr^2.", r"B\,(2\pi r)=\mu_0J\pi r^2\;\Rightarrow\;B=\frac{\mu_0Jr}{2}", "(The book prints µ_0Jr/π.)"])])
N.figure(fig["q20"], 6, "Wire of Q20 and Q21 with the Amperian circle of radius r")

N.h1("15. Quick Revision")
N.tbl([["Topic", "Formula"], ["Lorentz force", "F = q[E + (v × B)]"], ["Circular motion", "R = mv/qB; T = 2πm/qB; f = qB/2πm"], ["Cyclotron energy", "q^2B^2R^2/2m"], ["Force on a wire", "F = ILB sin θ; closed loop in a uniform B: zero"], ["Torque", "τ = NIAB sin θ = µB sin θ"], ["Galvanometer", "φ = (NAB/K)I"], ["Dipole", "µ = NIA; U = –µB cos θ"], ["Biot–Savart law", "dB = (µ_0/4π) Idℓ sin θ/r^2"], ["Long wire", "µ_0I/2πR"], ["Two wires", "F/L = µ_0I_1I_2/2πd"], ["Circular coil", "µ_0NI/2R (centre); µ_0IR^2/[2(z^2 + R^2)^{3/2}] (axis)"], ["Ampere’s law", "∮B·dℓ = µ_0I"], ["Solenoid, toroid", "µ_0ni; µ_0Ni/2πR"]], [5, 12])
N.box("exam", "CET / NEET / JEE corner", ["Velocity selector (crossed E and B): undeflected if v = E/B.", "R = √(2mK)/(qB) = √(2mqV)/(qB) for a charge accelerated through V.", "For the same K.E. in the same B: R_p : R_d : R_α = 1 : √2 : 1.", "A cyclotron cannot accelerate neutrons (no charge). Electrons are not suitable: their mass increases quickly with speed, so resonance is lost.", "Current sensitivity of a galvanometer = NAB/K. Voltage sensitivity = NAB/(KG). Increasing N does not increase the voltage sensitivity.", "Inside a solid wire of radius a: B = µ_0Ir/(2πa^2), so B ∝ r. Outside B ∝ 1/r.", "Magnetic moment of a charge q moving in a circle: µ = qvr/2 = (q/2m)L."])

N.h1("16. Practice MCQs"); N.n = 0
N.mcqs([("The magnetic force on a charge does no work because it is", ["very small", "parallel to v", "perpendicular to v", "constant"], "c"),
        ("1 tesla is equal to", ["10^{–4} gauss", "10^4 gauss", "10^2 gauss", "10^7 gauss"], "b"),
        ("The period of a charge in a uniform magnetic field depends on", ["its speed", "the radius", "its q/m ratio", "its kinetic energy"], "c"),
        ("In a cyclotron the kinetic energy of the ion increases", ["inside the dees", "in the gap", "at the exit", "everywhere"], "b"),
        ("A charge enters a magnetic field at 60° to it. Its path is", ["a straight line", "a circle", "a helix", "a parabola"], "c"),
        ("The net force on a closed current loop in a uniform magnetic field is", ["ILB", "zero", "NIAB", "infinite"], "b"),
        ("The torque on a coil is maximum when its plane is", ["perpendicular to B", "parallel to B", "at 45° to B", "at 60° to B"], "b"),
        ("Two parallel wires carrying currents in the same direction", ["repel", "attract", "do not interact", "rotate"], "b"),
        ("If the distance from a long straight wire is doubled, B becomes", ["double", "half", "one fourth", "four times"], "b"),
        ("The field inside a long solenoid does not depend on", ["current", "turns per metre", "its radius", "permeability"], "c"),
        ("The field at the centre of a semicircular wire of radius R is", ["µ_0I/2R", "µ_0I/4R", "µ_0I/2πR", "zero"], "b"),
        ("The SI unit of magnetic dipole moment is", ["A/m", "A m^2", "T m", "Wb"], "b")])
N.answer_key()
finish(N, "P12_Ch10_Magnetic_Fields_due_to_Current", "Magnetic Fields due to Electric Current – Notes", ["Oersted", "Right hand thumb rule", "attract", "repel", "Lorentz force", "tesla", "gauss", "MRI", "cyclotron formula", "Cyclotron accelerator", "Dees", "crossed fields", "Resonance condition", "exit slit", "Synchrotron", "Microtron", "helix", "drift velocity", "closed circuit", "electric motor", "commutator", "Moving coil galvanometer", "radial", "torsional constant", "Magnetic dipole moment", "Potential energy", "Biot–Savart law", "permeability of free space", "semi-infinite", "Definition of the ampere", "Newton’s third law", "Circular Arc", "axis of a circular loop", "north pole", "Ampere’s circuital law", "Amperian loop", "coaxial cable", "solenoid", "ideal solenoid", "toroid"])
