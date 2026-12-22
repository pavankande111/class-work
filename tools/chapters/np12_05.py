"""Gurukul NOTES – Physics XII, Ch 5 Oscillations."""
import tempfile, math
from pn import *
import np12_05_figs as F
T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- verification ----------------
near = lambda a, b, r=0.005: abs(a - b) <= r * abs(b)
pi, sq, rad, deg = math.pi, math.sqrt, math.radians, math.degrees
assert near(2 * pi * sq(.2 / 5), .4 * pi) and near(5 / .2 * .01, .25) and near(math.acos(.75) / (pi / 2), .46) and near(6 * math.cos(2 * pi * 7 / 6), 3)
assert near(10 * sq(1 - .36), 8) and near(10 * sq(1 - .64), 6) and near(2 * pi / 4, 1.57) and near(.08 / 4, .02) and 1110 == 3 * 360 + 30
v9 = sq(2 * .01 / .2); assert near(v9, .3162) and near(2 * pi * .07 / v9, 1.39) and near(1.1**2, 1.21) and near(2 * pi / sq(9.8), 2.007)
n11 = 86400 / (2 * sq(.99)); assert near(n11, 43417.6, 1e-5) and near((n11 - 43200) * 2, 435, .001) and near(.12 * 1700e-6 / 12, 1.7e-5) and near(4 * 1.7e-5 / 3.4, 2e-5) and near(5 * sq(3), 8.66)
assert near(.5 * (.06 * 100)**2, 18) and near(5 * sq(3) / 2, 4.33) and near(6 / 2 / pi, .955) and near(2 * pi / 6, 1.047) and near((10 * pi)**2 * .04 * math.sin(pi / 3), 34.2) and near(sq(10) / 2, 1.581) and near(sq(40), 6.324)
assert near(math.asin(1 / 3) * 2 / pi, .2163) and near(.05 * 9.8 * .03, 1.47e-2) and near(.05 / pi**2, .00507)
assert near(sq(34 + 30 * math.cos(rad(15))), 7.936) and near(deg(math.atan2(5 * math.sin(pi / 3) + 3 * math.sin(pi / 4), 2.5 + 3 * math.cos(pi / 4))), 54.38, .001)
assert near(4 * 31 / 3 * 1e-3, .04133) and near(60 / (2 * pi * sq(3e-6 / (3 * 1.6e-5))), 38.19) and near(sq(40) / (2 * sq(10)), 1) and near(.5 * 40 * .0625, 1.25)
def per(a, n=2000):  # exact pendulum ratio by AGM
    x, y = 1.0, math.cos(rad(a) / 2)
    for _ in range(30): x, y = (x + y) / 2, sq(x * y)
    return 1 / x
assert [round(per(a), 2) for a in (20, 45, 50, 70, 90)] == [1.01, 1.04, 1.05, 1.10, 1.18]

N = PNotes("PHYSICS – XII", "Ch5", class_label="12")
N.title("Chapter 5 : Oscillations", "Complete notes for HSC Board (Std XII)  •  with CET / NEET / JEE points")
N.box("key", "Chapter at a glance", ["A body in stable equilibrium, when disturbed, moves to and fro. The simplest such motion is <b>simple harmonic motion (S.H.M.)</b>, in which the restoring force is proportional to the displacement: f = –kx.", "From this one law we get everything: x, v, a, period, energy. Then we apply it to a spring, a simple pendulum, a twisted wire and a magnet, and at the end study damping and resonance."])

N.h1("1. Periodic and Oscillatory Motion")
N.box("def", "Periodic motion", "Any motion which repeats itself after a definite interval of time. The time taken for one such set of movements is the <b>period</b> (periodic time).")
N.box("def", "Oscillatory (vibratory) motion", "A periodic motion in which a particle repeatedly moves to and fro along the same path.")
N.bullets(["Periodic but not oscillatory: moon around the earth, uniform circular motion, planets around the sun.", "Oscillatory (and also periodic): swing, cradle, pendulum of a clock, guitar string, prong of a tuning fork, needle of a sewing machine.", "<b>Every oscillatory motion is periodic, but every periodic motion is not oscillatory.</b>", "At the end of every period the body has the same position <b>and</b> the same velocity as at the beginning.", "If the displacement is given by sine or cosine functions (harmonic functions), the motion is called harmonic motion."])
N.box("act", "Can you tell? Is the motion of a leaf blowing in the wind periodic?", "Generally no. The wind is irregular, so the leaf does not repeat its motion after a fixed time. It is an oscillation of irregular kind.")

N.h1("2. Linear Simple Harmonic Motion")
N.figure(fig["springs3"], 12.6, "Spring–mass oscillator: stretched, relaxed and compressed")
N.para("Fix one end of a spring to a wall, and its other end to a block on a smooth table. Pull the block to the right and release it. It moves to and fro about the relaxed position. This position, where the net force is zero, is the <b>mean (equilibrium) position</b>. All displacements are measured from it.")
N.bullets(["<b>(a) Block displaced to the right by x:</b> the stretched spring pulls it to the left.", "<b>(b) At the mean position:</b> the spring is relaxed. Force = 0.", "<b>(c) Block displaced to the left:</b> the compressed spring pushes it to the right."])
N.para("So the force always tries to bring the block back to the mean position. It is called the <b>restoring force</b>, and its magnitude is proportional to the displacement:")
N.eqs(r"f=-kx,\qquad a=\frac{f}{m}=-\left(\frac{k}{m}\right)x")
N.para("k is the <b>force constant</b> of the spring (restoring force per unit displacement; unit N/m, dimensions [M^1L^0T^–2]). A stiff spring has large k. The <b>negative sign</b> shows that force and displacement are always in opposite directions.")
N.box("def", "Linear S.H.M.", "The linear periodic motion of a body, in which the force (or acceleration) is always directed towards the mean position and its magnitude is proportional to the displacement from the mean position.")
N.h2("Story of one oscillation")
N.numbered(["At the right extreme the block is at rest. The force is maximum, towards the left. The block starts moving left.", "As it comes near the mean position, the force decreases, but it is still in the direction of motion, so the speed goes on increasing.", "At the mean position the force is zero but the <b>speed is maximum</b>. So the block does not stop (inertia). It moves on to the left.", "Now the spring is compressed. The force is opposite to the velocity, so the block slows down and stops at the left extreme.", "The force pushes it back and the same thing happens in the other direction. One complete oscillation is from one extreme to the other and <b>back</b>."])
N.figure(fig["line"], 12.6, "S.H.M. of a particle P on the line MN")
N.box("remember", "Conditions for S.H.M.", ["The oscillation is about a fixed point.", "The net force or acceleration is always directed towards that fixed point.", "The particle returns to the fixed point because of the restoring force, which is proportional to displacement."])
N.tbl([["Harmonic oscillation", "Non-harmonic oscillation"], ["Can be expressed by a <b>single</b> harmonic function", "Cannot be expressed by a single harmonic function; it is a combination of two or more"], ["x = a sin ωt or x = a cos ωt", "x = a sin ωt + b sin 2ωt"]], [8.5, 8.5])
N.box("act", "Use your brain power: What if there is friction between the block and the surface?", "Friction always opposes the motion and takes away energy. The amplitude becomes smaller in every oscillation and the block finally stops. It is a damped oscillation.")
N.h2("Activities: two easy S.H.M.s")
N.figure(fig["floats"], 10.8, "A floating hydrometer and a mercury column perform linear S.H.M.")
N.bullets(["<b>Hydrometer:</b> push it down by x. The extra upthrust is Axρg upwards (A = area of the stem), so F = –(Aρg)x. Here k = Aρg.", "<b>U-tube:</b> if one level goes down by x, the other goes up by x. The difference 2x gives the restoring force F = –(2Aρg)x. For a column of total length L, T = 2π√(L/2g)."])

N.h1("3. Differential Equation of S.H.M.")
N.derivation("d²x/dt² + ω²x = 0", ["By Newton’s second law, f = ma. For S.H.M. f = –kx.", r"ma=-kx\,", "But v = dx/dt and a = dv/dt = d^2x/dt^2. So", r"m\frac{d^2x}{dt^2}=-kx\qquad\Rightarrow\qquad \frac{d^2x}{dt^2}+\frac{k}{m}x=0", "Put k/m = ω^2, where ω is the angular frequency:", r"\frac{d^2x}{dt^2}+\omega^2x=0"])
N.box("act", "Can you tell? Why the word “angular” frequency for a linear motion?", "Every S.H.M. can be seen as the projection of a uniform circular motion (section 7). ω is the angular velocity of that circular motion.")
N.example("A body of mass 0.2 kg performs linear S.H.M. The restoring force is 0.2 N when its displacement is 4 cm. Find (i) the force constant, (ii) the period, (iii) the acceleration when the displacement is 1 cm.", [r"k=\frac{f}{x}=\frac{0.2}{0.04}=5\;\mathrm{N/m}", r"T=2\pi\sqrt{\frac{m}{k}}=2\pi\sqrt{\frac{0.2}{5}}=0.4\pi\;\mathrm{s}", r"a=-\frac{k}{m}x=-\frac{5}{0.2}\times 0.01=-0.25\;\mathrm{m/s^2}", "(The book puts x = 0.04 m in the last step and gets –1 m/s^2. That is the acceleration at 4 cm, not at 1 cm.)"], "5 N/m; 0.4π s; 0.25 m/s^2 towards the mean position")

N.h1("4. Acceleration, Velocity and Displacement")
N.derivation("Expressions for a, v and x", ["<b>Acceleration.</b> From the differential equation:", r"a=\frac{d^2x}{dt^2}=-\omega^2x", "<b>Velocity.</b> Write the acceleration as (dv/dx)(dx/dt) = v(dv/dx):", r"v\frac{dv}{dx}=-\omega^2x\qquad\Rightarrow\qquad \int v\,dv=-\omega^2\int x\,dx", r"\frac{v^2}{2}=-\frac{\omega^2x^2}{2}+C", "At the extreme position x = ±A the velocity is zero, so C = ω^2A^2/2. Hence", r"v=\pm\,\omega\sqrt{A^2-x^2}", "<b>Displacement.</b> Put v = dx/dt and separate the variables:", r"\int\frac{dx}{\sqrt{A^2-x^2}}=\int\omega\,dt\qquad\Rightarrow\qquad \sin^{-1}\left(\frac{x}{A}\right)=\omega t+\phi", r"x=A\sin(\omega t+\phi)", "φ is the constant of integration. It is called the <b>initial phase (epoch)</b> and depends on where the particle is at t = 0."])
N.h2("Two important cases")
N.tbl([["Start of counting time (t = 0)", "φ", "Displacement"], ["Mean position, x = 0, moving to positive side", "0", "x = A sin ωt"], ["Mean position, moving to negative side", "π", "x = –A sin ωt"], ["Positive extreme, x = +A", "π/2", "x = A cos ωt"], ["Negative extreme, x = –A", "3π/2", "x = –A cos ωt"]], [8.4, 3, 5.6])
N.box("remember", "“Starts S.H.M.” – what does it mean?", "The particle is already oscillating. We only start our stop-watch (t = 0) at that moment. So φ depends on the observer, not on the oscillator.")
N.h2("x, v and a as functions of time")
N.eqs(r"x=A\sin(\omega t+\phi)", r"v=\frac{dx}{dt}=A\omega\cos(\omega t+\phi),\qquad a=\frac{dv}{dt}=-A\omega^2\sin(\omega t+\phi)")
N.para("(In the book the negative sign of a is missing in this formula.)")
N.h2("Extreme values")
N.tbl([["Quantity", "At mean position (x = 0)", "At extreme position (x = ±A)"], ["Displacement", "0 (minimum)", "±A (maximum)"], ["Velocity", "±Aω (maximum)", "0 (minimum)"], ["Acceleration", "0 (minimum)", "∓Aω^2 (maximum)"]], [4, 6, 7])
N.figure(fig["vxax"], 12.4, "Graphs of velocity and acceleration against displacement")
N.para("From v^2 = ω^2(A^2 – x^2) we get x^2/A^2 + v^2/(A^2ω^2) = 1, which is the equation of an <b>ellipse</b>. From a = –ω^2x, the a–x graph is a <b>straight line</b> of slope –ω^2.")
N.box("act", "Can you tell?", ["<b>Where is the velocity zero but the acceleration positive?</b> At the negative extreme, x = –A.", "<b>When is v positive but x negative?</b> Moving from the negative extreme to the mean position. v is negative and x is positive when moving from the positive extreme to the mean position.", "<b>When are both in the same direction?</b> When the particle moves away from the mean position."])
N.example("A particle performs S.H.M. of period 4 s and amplitude 4 cm. Find the time taken by it to travel 1 cm from the positive extreme.", ["Start from the positive extreme: x = A cos ωt. After travelling 1 cm, x = 4 – 1 = 3 cm.", r"3=4\cos\left(\frac{2\pi}{4}t\right)\;\Rightarrow\;\frac{\pi}{2}t=\cos^{-1}(0.75)=41.4^{\circ}=41.4\times\frac{\pi}{180}\;\mathrm{rad}"], "t = 0.46 s")
N.example("A particle in S.H.M. of period 6 s is at the positive extreme at t = 0. It is 3 cm from this position at t = 7 s, before reaching the mean position. Find the amplitude.", ["x = A – 3 at t = 7 s, and x = A cos ωt:", r"A-3=A\cos\left(\frac{2\pi}{6}\times 7\right)=A\cos\left(2\pi+\frac{\pi}{3}\right)=\frac{A}{2}"], "A = 6 cm")
N.example("The speeds of a particle in S.H.M. are 8 cm/s and 6 cm/s at displacements 6 cm and 8 cm. Find its amplitude and period.", [r"\frac{8}{6}=\frac{\sqrt{A^2-36}}{\sqrt{A^2-64}}\;\Rightarrow\;16(A^2-64)=9(A^2-36)\;\Rightarrow\;A=10\;\mathrm{cm}", r"8=\omega\sqrt{100-36}=8\omega\;\Rightarrow\;\omega=1\;\mathrm{rad/s},\quad T=2\pi"], "A = 10 cm, T = 6.28 s")
N.example("The maximum velocity of a particle in S.H.M. is 6.28 cm/s. The length of its path is 8 cm. Find its period.", ["Path length = 2A, so A = 4 cm.", r"v_{max}=A\frac{2\pi}{T}\;\Rightarrow\;6.28=4\times\frac{6.28}{T}"], "T = 4 s")
N.example("The maximum speed of a particle in S.H.M. is 0.08 m/s and its maximum acceleration is 0.32 m/s^2. Find its period and amplitude.", [r"\frac{a_{max}}{v_{max}}=\frac{A\omega^2}{A\omega}=\omega=\frac{0.32}{0.08}=4\;\mathrm{rad/s},\qquad T=\frac{2\pi}{4}=1.57\;\mathrm{s}", r"A=\frac{v_{max}}{\omega}=\frac{0.08}{4}=0.02\;\mathrm{m}"], "T = 1.57 s, A = 2 cm")

N.h1("5. Amplitude, Period and Frequency")
N.tbl([["Term", "Definition"], ["Amplitude (A)", "The maximum displacement of a particle performing S.H.M. from its mean position. The length of the path is 2A."], ["Period (T)", "The time taken by the particle to complete one oscillation."], ["Frequency (n)", "The number of oscillations performed per unit time. Unit: hertz (Hz)."]], [4, 13])
N.derivation("Expression for the period", ["At time t, x = A sin(ωt + φ). At the time (t + 2π/ω):", r"x=A\sin\left[\omega\left(t+\frac{2\pi}{\omega}\right)+\phi\right]=A\sin(\omega t+2\pi+\phi)=A\sin(\omega t+\phi)", "The displacement repeats after 2π/ω, and this is the smallest such time. So", r"T=\frac{2\pi}{\omega}", "As ω^2 = k/m = acceleration per unit displacement (magnitude):", r"T=\frac{2\pi}{\sqrt{\mathrm{acceleration\;per\;unit\;displacement}}}=2\pi\sqrt{\frac{m}{k}},\qquad n=\frac{1}{T}=\frac{1}{2\pi}\sqrt{\frac{k}{m}}"])
N.box("remember", "Note", "The period does <b>not</b> depend on the amplitude. A large swing and a small swing take the same time. Heavy mass: slow oscillation. Stiff spring: fast oscillation. For a spring, T does not depend on g.")

N.h1("6. Combination of Springs")
N.figure(fig["combos"], 13.6, "Springs in series and in parallel")
N.derivation("Series combination", ["The springs form a single chain. Each light spring is stretched by the <b>same force</b> f. The extensions add:", r"e=e_1+e_2=\frac{f}{k_1}+\frac{f}{k_2}", "A single spring of constant k_s giving the same extension has e = f/k_s:", r"\frac{1}{k_s}=\frac{1}{k_1}+\frac{1}{k_2}\qquad\Rightarrow\qquad k_s=\frac{k_1k_2}{k_1+k_2}", "For n identical springs, k_s = k/n."])
N.derivation("Parallel combination", ["All the springs are joined between the same two points. Each has the <b>same extension</b> e. The forces add:", r"f=f_1+f_2=k_1e+k_2e=k_pe\,", r"k_p=k_1+k_2\,", "For m identical springs, k_p = mk."])
N.para("If a mass is fixed between two springs, as in figure (c), a displacement stretches one and compresses the other by the same amount. Both forces are in the same direction, so this is also a <b>parallel</b> combination. If a spring is cut into n equal parts, each part has the constant nk.")

N.h1("7. Reference Circle: S.H.M. and U.C.M.")
N.figure(fig["shadow"], 8.8, "Shadow of a rotating rod")
N.para("Rotate a rod in a vertical circle with a constant angular speed and send parallel light from the side. The tip of its shadow on the y-axis moves up and down. We shall prove that this motion is an S.H.M.")
N.figure(fig["ucm"], 14.6, "S.H.M. as the projection of a uniform circular motion")
N.derivation("Projection of U.C.M. on a diameter is S.H.M.", ["A particle P moves with uniform angular velocity ω on a circle of radius r. At t = 0 it is at P_0, making an angle φ with OX. At time t the angle is θ = ωt + φ. Drop a perpendicular PM on the diameter along the y-axis.", "<b>Displacement of M:</b>", r"y=OP\sin\theta=r\sin(\omega t+\phi)", "<b>Velocity:</b> P has velocity rω along the tangent. Its component along y is", r"v_y=r\omega\cos\theta=r\omega\cos(\omega t+\phi)", "<b>Acceleration:</b> P has acceleration rω^2 towards the centre. Its component along y is", r"a_y=-r\omega^2\sin\theta=-\omega^2y", "All three are the same as for an S.H.M. of amplitude r and angular frequency ω. So the projection of a U.C.M. on <b>any</b> diameter is an S.H.M."])
N.tbl([["Circular motion", "S.H.M."], ["radius r", "amplitude A"], ["angular velocity ω", "angular frequency ω"], ["angular position θ = ωt + φ", "phase"], ["period of revolution", "period of oscillation"], ["linear speed rω", "maximum speed Aω"]], [8.5, 8.5])

N.h1("8. Phase in S.H.M.")
N.box("def", "Phase", "The state of oscillation of a particle. It tells the position, the direction of motion and the number of the oscillation. It is measured by the angle <b>θ = ωt + φ</b>.")
N.para("Displacement alone is not enough: the particle passes through the same point twice in one oscillation, in opposite directions. Velocity alone is also not enough: the same velocity occurs at two points. The angle θ increases continuously, so it describes the state completely.")
N.figure(fig["phase"], 12.2, "Phase angle and position of the particle")
N.tbl([["Phase θ", "State in the 1st oscillation", "Same state in the 2nd oscillation"], ["0", "mean position, moving to positive", "2π (360°)"], ["π/2", "positive extreme", "2π + π/2"], ["π", "mean position, moving to negative", "2π + π"], ["3π/2", "negative extreme", "2π + 3π/2"]], [3, 7.4, 6.6])
N.example("Describe the state of oscillation if the phase angle is 1110°.", ["1110° = 3 × 360° + 30°. Three oscillations are complete and the fourth is going on.", "Displacement = A sin 30° = A/2, and cos 30° is positive, so v is positive."], "In its 4th oscillation the particle is at +A/2, moving towards the positive extreme.")
N.example("While completing its third oscillation, a particle is at –(√3/2)A, heading to the mean position. Find the phase angle.", ["sin θ_1 = –√3/2 gives θ_1 = π + π/3 or 2π – π/3. It is coming back from the negative side, so its velocity is positive. So θ_1 = 2π – π/3 (fourth quadrant).", r"\theta=2\times 2\pi+\left(2\pi-\frac{\pi}{3}\right)=6\pi-\frac{\pi}{3}=\frac{17\pi}{3}"], "17π/3 rad")

N.h1("9. Graphs of S.H.M.")
N.figure(fig["shmgraphs"], 15, "Displacement, velocity and acceleration against time")
N.h2("(a) Starting from the mean position (φ = 0)")
N.tbl([["t", "0", "T/4", "T/2", "3T/4", "T", "5T/4"], ["θ", "0", "π/2", "π", "3π/2", "2π", "5π/2"], ["x = A sin ωt", "0", "A", "0", "–A", "0", "A"], ["v = Aω cos ωt", "Aω", "0", "–Aω", "0", "Aω", "0"], ["a = –Aω^2 sin ωt", "0", "–Aω^2", "0", "Aω^2", "0", "–Aω^2"]], [4.4, 2.1, 2.1, 2.1, 2.1, 2.1, 2.1])
N.h2("(b) Starting from the positive extreme (φ = π/2)")
N.tbl([["t", "0", "T/4", "T/2", "3T/4", "T", "5T/4"], ["θ", "π/2", "π", "3π/2", "2π", "5π/2", "3π"], ["x = A cos ωt", "A", "0", "–A", "0", "A", "0"], ["v = –Aω sin ωt", "0", "–Aω", "0", "Aω", "0", "–Aω"], ["a = –Aω^2 cos ωt", "–Aω^2", "0", "Aω^2", "0", "–Aω^2", "0"]], [4.4, 2.1, 2.1, 2.1, 2.1, 2.1, 2.1])
N.box("key", "Conclusions from the graphs", ["x, v and a are all periodic functions of time with the same period T.", "Velocity is ahead of displacement by π/2. Acceleration is ahead of velocity by π/2.", "Acceleration and displacement differ in phase by π: they are always opposite.", "The curves repeat after 2π radian or time T."])

N.h1("10. Composition of Two S.H.M.s")
N.para("A particle is given two S.H.M.s at the same time, of the <b>same period and along the same line</b>. Its displacement at any instant is the sum of the two displacements.")
N.figure(fig["compose"], 15, "Composition of two S.H.M.s and the three special cases")
N.derivation("Resultant amplitude and phase", [r"x_1=A_1\sin(\omega t+\varphi_1),\qquad x_2=A_2\sin(\omega t+\varphi_2)", "Add and expand:", r"x=(A_1\cos\varphi_1+A_2\cos\varphi_2)\sin\omega t+(A_1\sin\varphi_1+A_2\sin\varphi_2)\cos\omega t", "The brackets are constants. Put", r"R\cos\delta=A_1\cos\varphi_1+A_2\cos\varphi_2,\qquad R\sin\delta=A_1\sin\varphi_1+A_2\sin\varphi_2", r"x=R\,(\sin\omega t\cos\delta+\cos\omega t\sin\delta)=R\sin(\omega t+\delta)", "So the resultant is also an S.H.M. of the same period. Squaring and adding the two equations:", r"R=\sqrt{A_1^2+A_2^2+2A_1A_2\cos(\varphi_1-\varphi_2)}", "Dividing one by the other:", r"\tan\delta=\frac{A_1\sin\varphi_1+A_2\sin\varphi_2}{A_1\cos\varphi_1+A_2\cos\varphi_2}"])
N.tbl([["Phase difference", "R", "If A_1 = A_2 = A"], ["0° (in phase)", "A_1 + A_2 (maximum)", "2A"], ["90°", "√(A_1^2 + A_2^2)", "√2 A"], ["180° (opposite phase)", "|A_1 – A_2| (minimum)", "0"]], [5.5, 6.5, 5])
N.activity("Three pendula on one string", ["Tie a string tightly between two supports. From it hang pendula A and B of equal lengths, and C of a slightly different length.", "Set A and B oscillating at right angles to the string. Energy passes through the string and C also starts oscillating, with the period of A and B.", "Two S.H.M.s of the same period act on C. Start A and B in the same phase: C gets a large amplitude. Start them in opposite phases: C hardly moves."])
N.figure(fig["three"], 8.6, "Two S.H.M.s given to the pendulum C")

N.h1("11. Energy of a Particle in S.H.M.")
N.derivation("Kinetic, potential and total energy", ["<b>Kinetic energy</b> at displacement x:", r"E_k=\frac{1}{2}mv^2=\frac{1}{2}m\omega^2(A^2-x^2)=\frac{1}{2}k(A^2-x^2)", "<b>Potential energy:</b> to displace the particle by a further dx, external work is done against the restoring force f = –kx:", r"dW=-f\,dx=kx\,dx", r"E_p=\int_0^x kx\,dx=\frac{1}{2}kx^2=\frac{1}{2}m\omega^2x^2", "<b>Total energy:</b>", r"E=E_k+E_p=\frac{1}{2}k(A^2-x^2)+\frac{1}{2}kx^2=\frac{1}{2}kA^2=\frac{1}{2}m\omega^2A^2", "This does not contain x or t. So the <b>total energy is conserved</b>. With ω = 2πn:", r"E=2\pi^2mn^2A^2=\frac{2\pi^2mA^2}{T^2}"])
N.bullets(["In terms of time, E_k = ½kA^2cos^2(ωt + φ) and E_p = ½kA^2sin^2(ωt + φ). (The book prints cos^2 for E_p in one line. It should be sin^2.)", "Total energy is directly proportional to the mass, the square of the amplitude, the square of the frequency and the force constant, and inversely proportional to the square of the period."])
N.figure(fig["energy"], 14.8, "Energy in S.H.M.")
N.tbl([["Position", "K.E.", "P.E."], ["Mean position, x = 0", "E = ½mω^2A^2 (maximum)", "0"], ["Extreme position, x = ±A", "0", "E (maximum)"], ["x = ±A/√2", "E/2", "E/2 (equal)"], ["x = ±A/2", "3E/4 (75%)", "E/4 (25%)"]], [6, 6, 5])
N.para("Each energy goes from zero to maximum and back <b>twice</b> in one oscillation. So K.E. and P.E. vary with the period T/2 (frequency 2n).")
N.box("act", "Can you tell? Starting a pendulum", ["Pulling the bob to one side raises it: we give it <b>gravitational potential energy</b>.", "On release, P.E. changes to K.E. up to the lowest point, and then K.E. changes back to P.E.", "Another way: give the bob a push at its lowest position. Then we supply <b>kinetic energy</b>."])
N.example("The total energy of a particle of mass 200 g in S.H.M. is 10^-2 J. Find its maximum velocity, and its period if the amplitude is 7 cm.", [r"v_{max}=\sqrt{\frac{2E}{m}}=\sqrt{\frac{2\times 10^{-2}}{0.2}}=0.3162\;\mathrm{m/s}", r"T=\frac{2\pi A}{v_{max}}=\frac{2\pi\times 0.07}{0.3162}=1.39\;\mathrm{s}"], "0.3162 m/s; 1.39 s")

N.h1("12. Simple Pendulum")
N.box("def", "Simple pendulum", ["<b>Ideal:</b> a heavy particle suspended by a massless, inextensible, flexible string from a rigid support.", "<b>Practical:</b> a small heavy sphere (bob) suspended by a light and inextensible string from a rigid support. Its <b>length L</b> is the distance from the point of suspension to the centre of gravity of the bob."])
N.figure(fig["pend"], 9.6, "Forces on the bob of a simple pendulum")
N.derivation("Period of a simple pendulum", ["Displace the bob through a small angle θ. Two forces act on it: the tension T′ along the string and the weight mg downwards. Resolve mg:", "• mg cos θ along the string. It is balanced by the tension at the extreme position.", "• mg sin θ perpendicular to the string, towards the mean position. This is the <b>restoring force</b>:", r"F=-mg\sin\theta", "For a small angle (θ < 10°), sin θ ≈ θ in radian, and θ = x/L:", r"F=-mg\frac{x}{L}\qquad\Rightarrow\qquad a=\frac{F}{m}=-\frac{g}{L}x", "g and L are constant, so a ∝ –x: the motion is linear S.H.M. Acceleration per unit displacement = g/L:", r"T=2\pi\sqrt{\frac{L}{g}},\qquad n=\frac{1}{2\pi}\sqrt{\frac{g}{L}}"])
N.box("remember", "Assumptions", ["The amplitude is very small (at least 20 times smaller than the length).", "The string is long.", "The bob oscillates in a single vertical plane."])
N.box("key", "Laws of simple pendulum", ["T ∝ √L (law of length).", "T ∝ 1/√g (law of acceleration due to gravity).", "T does not depend on the mass or material of the bob.", "T does not depend on the amplitude, if it is small (law of isochronism)."])
N.h2("Second’s pendulum")
N.para("A simple pendulum whose period is <b>two seconds</b> is called a second’s pendulum. (It takes one second to go from one extreme to the other.)")
N.eqs(r"2=2\pi\sqrt{\frac{L_s}{g}}\qquad\Rightarrow\qquad L_s=\frac{g}{\pi^2}")
N.para("With g = 9.8 m/s^2, L_s = 0.993 m, about 1 metre. If L_s is measured, we can find g at that place.")
N.example("The period of a simple pendulum increases by 10% when its length is increased by 21 cm. Find its initial length and period.", [r"\frac{T_2}{T_1}=\sqrt{\frac{l_1+0.21}{l_1}}=1.1\;\Rightarrow\;1.21\,l_1=l_1+0.21\;\Rightarrow\;l_1=1\;\mathrm{m}", r"T=2\pi\sqrt{\frac{1}{9.8}}=2.007\;\mathrm{s}"], "1 m; about 2.0 s")
N.example("A pendulum clock keeps correct time as a second’s pendulum in summer. In winter its length decreases by 1%. How much will it gain or lose in one day?", [r"\frac{T_w}{T_s}=\sqrt{0.99}\;\Rightarrow\;T_w=2\sqrt{0.99}=1.99\;\mathrm{s}", "Correct number of oscillations in a day = 86400/2 = 43200. In winter it makes 86400/1.99 = 43417 oscillations, that is 217 more. For each oscillation the clock shows 2 s.", "Time gained = 217 × 2 = 434 s."], "The clock gains 434 s = 7 min 14 s per day")
N.activity("How small should the amplitude be?", ["For large angles the period T_θ is slightly more than T_0 = 2π√(L/g):"])
N.tbl([["Angular amplitude", "20°", "45°", "50°", "70°", "90°"], ["T_θ/T_0", "1.01", "1.04", "1.05", "1.10", "1.18"]], [5, 2.4, 2.4, 2.4, 2.4, 2.4])
N.para("Up to 20° the error is only about 1% (the book’s table shows 1.02 for 20°). At 90° it is 18%. So the amplitude should be less than 20°. A small amplitude also keeps the motion in one vertical plane.")
N.h2("Conical pendulum and simple pendulum")
N.figure(fig["twop"], 10.6, "Conical pendulum and simple pendulum")
N.tbl([["", "Conical pendulum", "Simple pendulum"], ["Path", "horizontal circle", "part of a vertical circle"], ["Energy", "K.E. and P.E. are both constant", "K.E. and P.E. change into each other; their sum is constant"], ["Governing force", "horizontal component of tension = centripetal force", "tangential component of weight = restoring force"], ["Period", "2π√(L cos θ/g)", "2π√(L/g)"], ["String", "fixed angle; can never be horizontal", "can be horizontal at some instant for a large amplitude"]], [3.2, 6.8, 7])

N.h1("13. Angular S.H.M.")
N.figure(fig["torsion"], 14.4, "Two examples of angular S.H.M.")
N.para("Hang a metal disc from a thin wire. Twist it slightly and release. It rotates to and fro. These are <b>torsional (angular) oscillations</b>. The twisted wire gives a restoring <b>torque</b>.")
N.box("def", "Angular S.H.M.", "The oscillatory motion of a body in which the torque for angular acceleration is directly proportional to the angular displacement and its direction is opposite to that of the angular displacement.")
N.derivation("Differential equation of angular S.H.M.", [r"\tau=-c\,\theta", "c is the restoring torque per unit angular displacement (torsion constant). Also τ = Iα, where I is the moment of inertia:", r"I\frac{d^2\theta}{dt^2}+c\,\theta=0", r"\alpha=\frac{d^2\theta}{dt^2}=-\frac{c}{I}\theta,\qquad T=\frac{2\pi}{\sqrt{\mathrm{angular\;acceleration\;per\;unit\;angular\;displacement}}}=2\pi\sqrt{\frac{I}{c}}"])
N.tbl([["Linear S.H.M.", "Angular S.H.M."], ["displacement x", "angular displacement θ"], ["mass m", "moment of inertia I"], ["force f = –kx", "torque τ = –cθ"], ["T = 2π√(m/k)", "T = 2π√(I/c)"]], [8.5, 8.5])
N.h2("Magnet vibrating in a uniform magnetic field")
N.derivation("T = 2π√(I/μB)", ["A bar magnet of magnetic moment μ is free to rotate in a uniform field B. In equilibrium it is along the field. Turn it through a small angle θ. The two equal and opposite forces q_mB form a couple which brings it back:", r"\tau=\mu B\sin\theta\approx\mu B\,\theta", "The torque is opposite to θ. So Iα = –μBθ:", r"\alpha=-\left(\frac{\mu B}{I}\right)\theta", "μ, B and I are constant, so α ∝ –θ: the magnet performs angular S.H.M.", r"T=\frac{2\pi}{\sqrt{\alpha/\theta}}=2\pi\sqrt{\frac{I}{\mu B}}"])
N.example("A bar magnet of mass 120 g has l = 40 mm, b = 10 mm, h = 80 mm. With h vertical, it oscillates in a magnetic field with period π s. Its magnetic moment is 3.4 A m^2. Find the field.", [r"I=M\,\frac{l^2+b^2}{12}=0.12\times\frac{(1600+100)\times 10^{-6}}{12}=1.7\times 10^{-5}\;\mathrm{kg\,m^2}", r"\pi=2\pi\sqrt{\frac{I}{\mu B}}\;\Rightarrow\;B=\frac{4I}{\mu}=\frac{4\times 1.7\times 10^{-5}}{3.4}=2\times 10^{-5}\;\mathrm{T}"], "2 × 10^-5 T")
N.example("Two identical-size magnets with μ_1 = 100 A m^2 and μ_2 = 50 A m^2 are tied together in the earth’s field. With like poles together the period is 5 s. Find the period with unlike poles together.", ["Like poles together: moment μ_1 + μ_2. Unlike poles together: μ_1 – μ_2. I is the same.", r"\frac{T_2}{T_1}=\sqrt{\frac{\mu_1+\mu_2}{\mu_1-\mu_2}}=\sqrt{\frac{150}{50}}=\sqrt{3}"], "T_2 = 5√3 = 8.66 s")

N.h1("14. Damped Oscillations")
N.box("def", "Damped harmonic oscillations", "Periodic oscillations of gradually decreasing amplitude. The oscillator is called a damped harmonic oscillator.")
N.figure(fig["damped"], 14.6, "A damped oscillator and its displacement–time graph")
N.para("A block on a spring has a rod with a vane dipping in a liquid. As the vane moves, the liquid opposes it with a drag force. The mechanical energy slowly changes to heat in the liquid. A simple pendulum in air also stops for the same reason.")
N.derivation("Equation of a damped oscillator", ["The damping force is proportional to the speed and opposite to it. b is the <b>damping constant</b>:", r"F_d=-bv,\qquad F_s=-kx", r"ma=-bv-kx\qquad\Rightarrow\qquad m\frac{d^2x}{dt^2}+b\frac{dx}{dt}+kx=0", "Its solution is", r"x=A\,e^{-bt/2m}\cos(\omega^{\prime}t+\phi)", "where the angular frequency and the period are", r"\omega^{\prime}=\sqrt{\frac{k}{m}-\left(\frac{b}{2m}\right)^2},\qquad T=\frac{2\pi}{\sqrt{\frac{k}{m}-\left(\frac{b}{2m}\right)^2}}"])
N.bullets(["The amplitude Ae^{–bt/2m} decreases <b>exponentially</b> with time.", "ω′ is less than ω. So damping <b>increases the period</b> (slows the motion) and decreases the amplitude.", "If b = 0 we get back the ideal S.H.M.", "<b>Use:</b> shock absorbers of vehicles, moving-coil meters and door closers use damping."])

N.h1("15. Free Oscillations, Forced Oscillations and Resonance")
N.tbl([["Free oscillations", "Forced oscillations"], ["Body is disturbed once and left to itself", "A periodic external force acts all the time"], ["Frequency = <b>natural frequency</b> of the body", "Frequency = frequency of the <b>driver</b>"], ["Amplitude falls slowly due to damping", "Amplitude is steady; it depends on how close the two frequencies are"], ["Pendulum pulled and released", "Table top vibrating with a tuning fork"]], [8.5, 8.5])
N.figure(fig["forced"], 14.8, "Forced oscillations of pendula and the resonance curve")
N.bullets(["A is the driver pendulum with a heavy (solid) bob. B, C and D have light (hollow) bobs. B is shorter, D is longer, and <b>C has the same length as A</b>.", "When A is made to oscillate, B, C and D also start oscillating, all with the frequency of A. These are forced oscillations.", "C gets the <b>largest amplitude</b>, because its natural frequency equals that of A. It absorbs maximum energy."])
N.box("def", "Resonance", "When the frequency of the external periodic force is equal to the natural frequency of the body, the body absorbs maximum energy and oscillates with maximum amplitude. This is called resonance. The frequency at the peak is the resonant frequency.")
N.para("The graph of (amplitude)^2 against forced frequency has a peak at f = f_r. With less damping the peak is higher and sharper. <b>Examples:</b> musical instruments, tuning a radio (LC circuit), a swing pushed at the right time. Soldiers break step on a bridge to avoid resonance.")

N.h1("16. Textbook Exercise – Answers")
N.para("<b>Q1. Multiple choice questions</b>")
N.qa([("(i) Displacement when the speed is half the maximum.", "<b>(A) (√3/2)A.</b> ω√(A^2 – x^2) = Aω/2."), ("(ii) x = 6 sin(100t + π/4) cm, m = 1 kg. Maximum K.E.?", "<b>(D) 18 J.</b> ½ × 1 × (0.06 × 100)^2."), ("(iii) Length of a second’s pendulum on the moon.", "<b>(A) 1/6 m.</b> L_s ∝ g."), ("(iv) Two identical springs, series then parallel. Ratio of frequencies?", "<b>(B) 1 : 2.</b> k_s = k/2, k_p = 2k, and n ∝ √k."), ("(v) Correct statement from the graph.", "<b>(B) The force is maximum at 3T/4</b> (extreme position). At T the acceleration is zero; at T/2 the speed is maximum; at T/4 the energy is all potential.")])
N.figure(fig["exg"], 7.4, "Graph for Q1 (v)")
N.para("<b>Q2 to Q7, Q19. Theory questions</b>")
N.qa([("Q2 (i), (ii)", "Definition: section 2. Velocity and acceleration from the differential equation: section 4."), ("Q2 (iii), (iv), Q7", "Period, laws and factors of a simple pendulum: section 12."), ("Q2 (v), Q3", "Magnet in a uniform magnetic field: section 13. Condition: θ is small and B is uniform."), ("Q4. S.H.M. is the projection of U.C.M.", "Section 7."), ("Q5. Graphs", "Section 9."), ("Q6. Energy", "Section 11."),
      ("Q19. Prove that x = a sin ωt + b cos ωt is S.H.M. with amplitude √(a^2 + b^2).", ["Differentiate twice:", r"\frac{d^2x}{dt^2}=-\omega^2(a\sin\omega t+b\cos\omega t)=-\omega^2x", "Acceleration ∝ –x, so it is a linear S.H.M. Put a = A cos φ and b = A sin φ. Then x = A sin(ωt + φ), and squaring and adding, <b>A = √(a^2 + b^2)</b>."])])
N.para("<b>Numerical problems</b>")
N.qa([("Q8. Path 10 cm. Where is the speed half the maximum?", "A = 5 cm. x = (√3/2)A = <b>4.33 cm</b>"),
      ("Q9. d^2x/dt^2 = –36x.", "ω^2 = 36, ω = 6 rad/s. n = 6/2π = <b>0.955 Hz</b>, T = <b>1.05 s</b>"),
      ("Q10. Sewing machine needle, A = 4 cm, n = 5 Hz, t = 1/30 s after the mean position.", "ω = 10π. a = ω^2A sin ωt = 100π^2 × 0.04 × sin 60° = <b>34.2 m/s^2</b>"),
      ("Q11. P.E. = 0.1π^2x^2, m = 20 g.", "½k = 0.1π^2, k = 0.2π^2. ω^2 = k/m = 10π^2. n = √10/2 = <b>1.581 Hz</b>"),
      ("Q12. E = 40 J, m = 2 kg. Speed at the centre?", "v = √(2E/m) = √40 = <b>6.324 m/s</b> (the book prints cm/s by mistake)."),
      ("Q13. T = 4 s. Time from the mean position to x = A/3?", "sin(πt/2) = 1/3, πt/2 = 0.3398 rad, t = <b>0.2163 s</b>"),
      ("Q14. L = 100 cm, m = 50 g, x = 3 cm. Restoring force?", "F = mgx/L = 0.05 × 9.8 × 0.03/1 = <b>1.47 × 10^-2 N</b>"),
      ("Q15. Second’s pendulum, g changes from 9.75 to 9.8 m/s^2.", "L = g/π^2, so ΔL = 0.05/π^2 = <b>0.0051 m</b>. As g is more, the length must be <b>increased</b> to keep T = 2 s. (The book prints “decreases”.)"),
      ("Q16. A = 8 cm. Where is K.E. = 3 P.E.?", "A^2 – x^2 = 3x^2, x = A/2 = <b>4 cm</b>"),
      ("Q17. T = 2π s, speed b√3 at distance b, moving away.", "ω = 1. 3b^2 = A^2 – b^2, so A = 2b. sin θ goes from 1/2 to 1, that is θ from π/6 to π/2. t = <b>π/3 s</b>"),
      ("Q18. m_1 has period T; m_1 + m_2 has period 2T.", "(m_1 + m_2)/m_1 = 4, so <b>m_1/m_2 = 1/3</b>"),
      ("Q20. x_1 = 5 sin(4πt + π/3), x_2 = 3 sin(4πt + π/4).", ["R = √(25 + 9 + 30 cos 15°) = √62.98 = <b>7.936 cm</b>", "tan δ = (4.330 + 2.121)/(2.5 + 2.121) = 1.396, δ = <b>54° 23′</b>"]),
      ("Q21. Disc of width 20 cm, 200 g, twisted by 60°, T = 1 s.", "I = ½MR^2 = ½ × 0.2 × 0.1^2 = 10^-3 kg m^2. c = 4π^2I/T^2. τ = cθ = 4π^2 × 10^-3 × π/3 = <b>0.04133 N m</b>"),
      ("Q22. B = 1.6 × 10^-5 T, I = 3 × 10^-6 kg m^2, μ = 3 A m^2.", "T = 2π√[3 × 10^-6/(4.8 × 10^-5)] = 2π × 0.25 = 1.571 s. Per minute 60/1.571 = <b>38.19 oscillations</b>"),
      ("Q23. Block on a piston, A = 25 cm.", ["The block leaves the piston at the top, where the acceleration is maximum and downwards. Only gravity can give this acceleration, so the limit is ω^2A = g (N = 0).", "ω^2 = 10/0.25 = 40. n = √40/(2√10) = <b>1 Hz</b>. E/m = ½ω^2A^2 = ½ × 40 × 0.0625 = <b>1.25 J/kg</b>"])])
N.figure(fig["piston"], 7.6, "Forces on the block in Q23")

N.h1("17. Quick Revision")
N.tbl([["Topic", "Formula"], ["S.H.M.", "f = –kx; d^2x/dt^2 + ω^2x = 0; ω = √(k/m)"], ["Displacement", "x = A sin(ωt + φ)"], ["Velocity", "v = ±ω√(A^2 – x^2); maximum Aω"], ["Acceleration", "a = –ω^2x; maximum Aω^2"], ["Period", "T = 2π/ω = 2π√(m/k)"], ["Springs", "series 1/k_s = Σ1/k; parallel k_p = Σk"], ["Energy", "K.E. = ½k(A^2 – x^2); P.E. = ½kx^2; E = ½kA^2"], ["Composition", "R^2 = A_1^2 + A_2^2 + 2A_1A_2cos(φ_1 – φ_2)"], ["Simple pendulum", "T = 2π√(L/g); L_s = g/π^2"], ["Angular S.H.M.", "T = 2π√(I/c); magnet T = 2π√(I/μB)"], ["Damped", "x = Ae^{–bt/2m}cos(ω′t + φ)"]], [4.6, 12.4])
N.box("exam", "CET / NEET / JEE corner", ["Time from mean to A/2 is T/12; from A/2 to the extreme is T/6.", "Average speed in one oscillation = 4A/T = (2/π)v_{max}.", "Pendulum in a lift: going up with acceleration a, g_{eff} = g + a; going down, g – a; free fall, T = ∞.", "Pendulum in a liquid: T′ = T√[ρ/(ρ – σ)]. In a car with acceleration a: g_{eff} = √(g^2 + a^2).", "Small change: ΔT/T = ½ΔL/L. Loss of a clock per day = 86400 × ΔT/T.", "Two masses m_1, m_2 joined by a spring: T = 2π√(μ/k), where μ = m_1m_2/(m_1 + m_2) is the reduced mass."])

N.h1("18. Practice MCQs"); N.n = 0
N.mcqs([("Which motion is periodic but not oscillatory?", ["swing", "simple pendulum", "motion of the moon around the earth", "vibration of a tuning fork"], "c"),
        ("In S.H.M. the acceleration is maximum at", ["mean position", "extreme position", "x = A/2", "x = A/√2"], "b"),
        ("The phase difference between displacement and acceleration in S.H.M. is", ["0", "π/4", "π/2", "π"], "d"),
        ("The graph of velocity against displacement in S.H.M. is", ["a straight line", "an ellipse", "a parabola", "a sine curve"], "b"),
        ("If the mass on a spring is made four times, its period becomes", ["2 times", "4 times", "half", "same"], "a"),
        ("Two springs of constant k each are joined in series. The effective constant is", ["2k", "k", "k/2", "4k"], "c"),
        ("If the amplitude of S.H.M. is doubled, its total energy becomes", ["2 times", "4 times", "half", "same"], "b"),
        ("K.E. and P.E. are equal at x =", ["A/2", "A/√2", "A/4", "A"], "b"),
        ("If the length of a simple pendulum is made four times, its period becomes", ["same", "2 times", "4 times", "half"], "b"),
        ("The period of a second’s pendulum is", ["1 s", "2 s", "0.5 s", "4 s"], "b"),
        ("Damping of an oscillator", ["increases the amplitude", "decreases the period", "increases the period and decreases the amplitude", "has no effect"], "c"),
        ("At resonance the driven body has", ["zero amplitude", "minimum energy", "maximum amplitude", "zero frequency"], "c")])
N.answer_key()
finish(N, "P12_Ch05_Oscillations", "Oscillations – Notes", ["Periodic motion", "Oscillatory", "mean (equilibrium) position", "restoring force", "force constant", "Linear S.H.M.", "Harmonic oscillation", "Non-harmonic", "Hydrometer", "U-tube", "Differential equation", "angular frequency", "Amplitude", "Period", "Frequency", "initial phase", "epoch", "ellipse", "Series combination", "Parallel combination", "Reference circle", "projection", "Phase", "Composition", "Resultant amplitude", "Kinetic energy", "Potential energy", "Total energy", "Simple pendulum", "Laws of simple pendulum", "Second’s pendulum", "Conical pendulum", "Angular S.H.M.", "torsional", "torsion constant", "moment of inertia", "magnetic moment", "Damped", "damping constant", "exponentially", "Free oscillations", "Forced oscillations", "natural frequency", "Resonance", "resonant frequency", "driver"])
