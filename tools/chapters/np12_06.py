"""Gurukul NOTES – Physics XII, Ch 6 Superposition of Waves."""
import tempfile, math
from pn import *
import np12_06_figs as F
T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- verification ----------------
near = lambda a, b, r=0.005: abs(a - b) <= r * abs(b)
pi, sq = math.pi, math.sqrt
assert (25 * 5 - 80) - (20 * 5 - 60) == 5 and 1 / 16e-3 == 62.5 and near(62.5 * .04, 2.5) and near(48 / 64 / 2, .375)
assert near(340 / .68, 500) and near(340 / .34, 1000) and 11 * 500 == 5500 and near(330 / 225, 1.467) and near(15 * .7, 10.5)
assert near(3.5 * 9.8 / (4 * 125**2 * .25), 2.195e-3) and 1.5 * 4 == 6 and near(6 / (2 * 2.143) * sq(360 / 4e-3), 420) and near(7 / (2 * 2.143) * sq(360 / 4e-3), 490)
assert near(8 / (1 / .81 - 1 / .825), 356.4) and near(326.4 * (1 / 320 - 1 / 340), .06) and near(14 / (1 / .5 - 1 / .51), 357) and near(sq(1.25), 1.118)
assert near(350 / 500 / 8, .0875) and near(1500 / .075, 20000) and near(2 * 540 * .5 / 330, 1.636) and (1152 - 896) / 2 == 128 == 640 / 5 and near(340 / 600, .567)
assert near(330 / 1200, .275) and near(3 * 330 / 4800, .20625) and near(15 * 4 / 9, 6.67) and 2 * 28 == 28 + 7 * 4 and near(384 - 384 * sq(38.76 / 40), 6, .02) and near(49 / (4 * 1e4 * .25), 4.9e-3) and near(80 * 112 / 160, 56)
# end correction: closed pipe n(l+e)=const, open pipe n(l+2e)=const
e, l1, l2 = .009, .2, .3; n1, n2 = 340 / 4 / (l1 + e), 340 / 4 / (l2 + e); assert near((n1 * l1 - n2 * l2) / (n2 - n1), e); n1, n2 = 170 / (l1 + 2 * e), 170 / (l2 + 2 * e); assert near((n1 * l1 - n2 * l2) / (2 * (n2 - n1)), e)

N = PNotes("PHYSICS – XII", "Ch6", class_label="12")
N.title("Chapter 6 : Superposition of Waves", "Complete notes for HSC Board (Std XII)  •  with CET / NEET / JEE points")
N.box("key", "Chapter at a glance", ["When two waves meet, their displacements simply add. This one rule, the <b>principle of superposition</b>, explains interference, stationary waves and beats.", "Stationary waves explain the notes of all musical instruments: air columns (flute, organ pipe) and strings (sitar, guitar). At the end we study beats and the characteristics of sound."])

N.h1("1. Waves and Progressive Waves")
N.para("Drop a stone in still water. Ripples spread out, but a leaf on the water only moves up and down. The water does not travel; the <b>disturbance and energy</b> travel. A disturbance produced for a short time is called a <b>wave pulse</b>.")
N.bullets(["<b>Mechanical wave:</b> a disturbance produced in an elastic medium due to periodic vibrations of its particles about their mean positions. It needs a medium. Examples: sound, waves on a string, water waves.", "<b>Electromagnetic wave:</b> does not need a material medium. Example: light."])
N.box("def", "Progressive (travelling) wave", "A wave in which the disturbance produced in the medium travels in a given direction continuously, without any damping and obstruction, from one particle to another.")
N.figure(fig["progressive"], 14.4, "Transverse and longitudinal progressive waves. C = compression, R = rarefaction")
N.h2("Properties of progressive waves")
N.numbered(["Every particle performs the same type of vibration, an S.H.M. about its mean position.", "All particles have the same amplitude, period and frequency.", "The phase changes from one particle to the next.", "No particle remains permanently at rest. It is at rest only for a moment at its extreme positions.", "Particles have maximum velocity at their mean positions.", "Energy is transferred along the wave. There is no transfer of matter.", "The wave travels with a definite velocity which depends on the properties of the medium.", "There are two types: transverse and longitudinal."])
N.tbl([["Transverse wave", "Longitudinal wave"], ["Particles vibrate perpendicular to the direction of the wave", "Particles vibrate along the direction of the wave"], ["Crests and troughs", "Compressions and rarefactions"], ["Can travel through solids (and on water surface), not inside fluids", "Can travel through solids, liquids and gases"], ["Wave on a string", "Sound in air"]], [8.5, 8.5])
N.h2("Equation of a progressive wave")
N.para("If a shape f moves to the right with speed v, the displacement at the point x at time t is the same as that at x = 0 at the earlier time (t – x/v). So y must be a function of (x – vt). For a simple harmonic wave:")
N.eqs(r"y(x,t)=A\sin(kx-\omega t)\;\;(\mathrm{along}\;+x),\qquad y(x,t)=A\sin(kx+\omega t)\;\;(\mathrm{along}\;-x)")
N.tbl([["Symbol", "Name", "Formula and unit"], ["A", "amplitude", "m"], ["k", "wave number", "k = 2π/λ, rad m^–1"], ["ω", "angular frequency", "ω = 2πn = 2π/T, rad s^–1"], ["v", "wave speed", "v = ω/k = nλ, m/s"]], [3, 6, 8])
N.box("act", "Can you tell? What is the minimum distance between two particles which always have the same speed?", "λ/2. Particles half a wavelength apart have equal and opposite velocities at every instant, so the same speed. (For the same velocity the distance is λ.)")

N.h1("2. Reflection of Waves")
N.box("def", "Reflection of a wave", "When a progressive wave reaches the interface separating two media, a part of its energy comes back into the same medium. The wave changes its direction of travel. This is called reflection of the wave from the interface.")
N.h2("Reflection of a transverse wave")
N.figure(fig["refends"], 14.4, "A crest reflected from a fixed end and from a free end")
N.bullets(["<b>Fixed end (denser medium):</b> the crest pulls the point B upwards. But B is rigid. By Newton’s third law it pulls the string downwards with an equal force. So the crest comes back as a <b>trough</b>. There is a <b>phase change of π</b>.", "<b>Free end (rarer medium):</b> B is a light ring sliding on a smooth rod. The crest pulls the ring up, and the ring moves up freely. So a crest comes back as a <b>crest</b>. There is <b>no phase change</b>."])
N.figure(fig["junction"], 14.4, "A crest at the junction O of a heavy string and a light string")
N.para("At a junction, a part of the pulse is reflected and a part is transmitted. From heavy to light (denser → rarer) the crest is reflected as a crest. From light to heavy (rarer → denser) the crest is reflected as a trough. The <b>transmitted</b> pulse never changes its phase.")
N.h2("Reflection of a longitudinal wave")
N.figure(fig["reflong"], 14.4, "Reflection of a compression from a denser and from a rarer medium")
N.bullets(["<b>From a denser medium:</b> the compression cannot push the heavy medium. The reaction compresses the layer of the first medium again. So a <b>compression is reflected as a compression</b>, and a rarefaction as a rarefaction.", "<b>From a rarer medium:</b> the layers easily move forward into the rarer medium, leaving a low pressure behind. So a <b>compression is reflected as a rarefaction</b>, and a rarefaction as a compression."])
N.tbl([["Reflection from", "Transverse wave", "Longitudinal wave"], ["Denser medium (rigid)", "crest → trough; phase change π", "compression → compression"], ["Rarer medium (free)", "crest → crest; no phase change", "compression → rarefaction"]], [4.6, 6.2, 6.2])
N.box("remember", "Are the two results opposite?", "No. In a longitudinal wave we are speaking of <b>pressure</b>. If we speak of <b>displacement</b>, both waves change phase by π at a rigid end.")

N.h1("3. Principle of Superposition of Waves")
N.box("def", "Principle of superposition", "When two or more waves, travelling through a medium, pass through a common point, each wave produces its own displacement at that point, independent of the presence of the other wave. The resultant displacement at that point is equal to the <b>vector sum</b> of the displacements due to the individual waves at that point.")
N.figure(fig["pulses"], 14, "Two pulses crossing each other")
N.bullets(["<b>(a) Same phase:</b> when they overlap, displacements add and the height is double. This is <b>constructive interference</b>.", "<b>(b) Opposite phase:</b> at the moment of overlap the displacements cancel and the string is flat. This is <b>destructive interference</b>. The energy is not lost: the string is moving fastest at this moment.", "After crossing, both pulses go on with their <b>own shape</b>, as if nothing had happened.", "The principle is true for all waves: sound, light, waves on a string."])
N.box("act", "Noise cancelling headphones", "A tiny microphone in the earpiece picks up the noise from outside. An electronic circuit produces a sound wave exactly opposite to it (<b>antisound</b>). The two cancel each other by superposition, and you hear only the music.")
N.h2("Amplitude of the resultant wave")
N.derivation("Two waves of the same frequency with phase difference φ", ["At x = 0 let", r"y_1=A_1\sin\omega t,\qquad y_2=A_2\sin(\omega t+\varphi)", "By superposition y = y_1 + y_2. Expanding:", r"y=(A_1+A_2\cos\varphi)\sin\omega t+A_2\sin\varphi\cos\omega t", "Put", r"A_1+A_2\cos\varphi=A\cos\theta,\qquad A_2\sin\varphi=A\sin\theta", r"y=A\sin(\omega t+\theta)", "The resultant has the <b>same frequency</b>. Squaring and adding the two equations:", r"A=\sqrt{A_1^2+2A_1A_2\cos\varphi+A_2^2}"])
N.figure(fig["interf"], 14.2, "Resultant of two waves in phase and in opposite phase; use in noise cancellation")
N.tbl([["Phase difference φ", "Amplitude", "Intensity (∝ A^2)", "If A_1 = A_2 = A"], ["0", "A_1 + A_2 (maximum)", "I_{max} ∝ (A_1 + A_2)^2", "2A"], ["π", "|A_1 – A_2| (minimum)", "I_{min} ∝ (A_1 – A_2)^2", "0"]], [3.8, 4.8, 4.9, 3.5])
N.example("y_1 = 4 sin(20x – 30t) and y_2 = 4 sin(25x – 40t), with x, y in cm and t in s. (a) Find the phase difference at x = 5 cm and t = 2 s. (b) Find the maximum and minimum intensity.", ["(a) Phase of y_1 = 100 – 60 = 40 rad. Phase of y_2 = 125 – 80 = 45 rad. Difference = 5 rad.", r"I_{max}\propto(4+4)^2=64,\qquad I_{min}\propto(4-4)^2=0"], "5 rad; 64 and 0 (relative units)")
N.example("A particle of a string takes 4.0 ms to move from its mean position to an extreme position. The distance between two consecutive points at their mean positions is 2.0 cm. Find the frequency, wavelength and speed.", ["Mean to extreme is T/4. So T = 16 ms and n = 1/(16 × 10^-3) = 62.5 Hz.", "Two consecutive points at the mean position are λ/2 apart (one going up and the other down). So λ = 4 cm.", r"v=n\lambda=62.5\times 0.04=2.5\;\mathrm{m/s}"], "62.5 Hz; 0.04 m; 2.5 m/s")
N.figure(fig["ex62"], 10.8, "Graphs for this example")

N.h1("4. Stationary Waves")
N.box("def", "Stationary (standing) wave", "When two identical waves travelling along the same path in opposite directions interfere with each other, the resultant wave is called a stationary wave.")
N.para("Pluck a string fixed at both ends. Two progressive waves run in opposite directions, are reflected at the ends and superpose. The string is then seen in the form of <b>loops</b>, which do not move to the left or right.")
N.figure(fig["standing"], 14, "Stationary wave on a string at different instants")
N.derivation("Equation of a stationary wave", ["Two waves of the same amplitude a and wavelength λ in opposite directions:", r"y_1=a\sin2\pi\left(nt-\frac{x}{\lambda}\right),\qquad y_2=a\sin2\pi\left(nt+\frac{x}{\lambda}\right)", "Resultant y = y_1 + y_2. Use sin C + sin D = 2 sin[(C + D)/2] cos[(C – D)/2]:", r"y=2a\cos\left(\frac{2\pi x}{\lambda}\right)\sin(2\pi nt)", r"y=A\sin\omega t\qquad\mathrm{with}\qquad A=2a\cos\frac{2\pi x}{\lambda}", "x and t are in <b>separate</b> factors, not together as (nt ± x/λ). So this is not a progressive wave. Every particle vibrates with the same frequency n, but the amplitude A is different at different x."])
N.derivation("Positions of nodes and antinodes", ["<b>Nodes</b> (A = 0):", r"\cos\frac{2\pi x}{\lambda}=0\;\Rightarrow\;\frac{2\pi x}{\lambda}=\frac{\pi}{2},\frac{3\pi}{2},\cdots\;\Rightarrow\;x=\frac{\lambda}{4},\frac{3\lambda}{4},\frac{5\lambda}{4},\cdots=(2p-1)\frac{\lambda}{4}", "<b>Antinodes</b> (A = ±2a):", r"\cos\frac{2\pi x}{\lambda}=\pm1\;\Rightarrow\;x=0,\frac{\lambda}{2},\lambda,\frac{3\lambda}{2},\cdots=p\,\frac{\lambda}{2}", "So two successive nodes, or two successive antinodes, are <b>λ/2</b> apart. A node and the next antinode are <b>λ/4</b> apart."])
N.figure(fig["longst"], 9.2, "Longitudinal stationary wave in a pipe closed at one end")
N.para("A stationary <b>sound</b> wave in a pipe is also drawn as loops for convenience. But the air particles really move along the length of the pipe.")
N.h2("Properties of stationary waves")
N.numbered(["Produced by superposition of two identical waves travelling in opposite directions along the same path.", "Two transverse waves give a transverse stationary wave; two longitudinal waves give a longitudinal one.", "<b>Nodes</b> are the points of minimum (zero) amplitude. <b>Antinodes</b> are the points of maximum amplitude. They are formed alternately.", "Successive nodes (or antinodes) are λ/2 apart; node to antinode is λ/4.", "All points vibrate with the same frequency, but the amplitude varies periodically from point to point.", "Energy is not carried along the wave. The wave velocity is zero.", "All particles in one loop are in the same phase. Particles in the next loop are in the opposite phase.", "All particles cross their mean positions at the same time, twice in every vibration."])
N.tbl([["Progressive wave", "Stationary wave"], ["Disturbance travels forward with a definite velocity", "Disturbance stays in its region; velocity is zero"], ["All particles have the same amplitude", "Amplitude is different: zero at nodes, maximum at antinodes"], ["Particles cross their mean positions one after another", "All particles cross their mean positions together"], ["All particles are moving", "Particles at nodes are always at rest"], ["Energy is transferred", "No transfer of energy"], ["Phase changes from particle to particle", "All particles in a loop are in phase; adjacent loops differ by 180°"]], [8.5, 8.5])
N.example("Find the distance between two successive nodes on a string vibrating with frequency 64 Hz. The velocity of the progressive wave is 48 m/s.", [r"\lambda=\frac{v}{n}=\frac{48}{64}=0.75\;\mathrm{m},\qquad \frac{\lambda}{2}=0.375\;\mathrm{m}"], "0.375 m")

N.h1("5. Free and Forced Vibrations, Resonance")
N.tbl([["Free vibrations", "Forced vibrations"], ["Body is displaced once and left alone", "An external periodic force acts continuously"], ["Vibrates with its <b>natural frequency</b>", "Vibrates with the frequency of the external force"], ["Amplitude decreases and the body stops", "Amplitude depends on the difference between the two frequencies"], ["Pendulum, plucked guitar string", "Drill machine, washing machine, table top touched by a tuning fork"]], [8.5, 8.5])
N.box("def", "Resonance", "If the frequency of the external periodic force exactly matches the natural frequency of the body, the amplitude of vibration is maximum. This is called resonance. For sound, we hear a louder sound.")
N.para("Two tuning forks of different frequencies touched to a table make it vibrate with <b>different</b> frequencies, because the table performs forced vibrations.")

N.h1("6. Harmonics and Overtones")
N.para("A string or an air column of a given length can have stationary waves of only some wavelengths, because each end must be a node or an antinode (<b>boundary conditions</b>). The allowed vibrations are called <b>normal modes</b>.")
N.tbl([["Term", "Meaning"], ["Fundamental frequency (first harmonic)", "The lowest frequency of the normal modes"], ["Harmonics", "All integral multiples of the fundamental: n, 2n, 3n, …"], ["Overtones", "The frequencies higher than the fundamental that are <b>actually present</b> in the sound. First overtone, second overtone, …"]], [6, 11])
N.para("So every overtone here is a harmonic, but every harmonic may not be present as an overtone.")
N.h2("End correction")
N.para("In a pipe there is a node at a closed end (air cannot move) and an antinode at an open end (air is free to move). The antinode is formed slightly <b>outside</b> the open end, because the air just outside is more free to vibrate. The distance of the antinode from the open end is the <b>end correction e</b>. According to Reynolds, e = 0.3d, where d is the inner diameter of the pipe. So the length L of the vibrating air column is more than the length l of the pipe:")
N.eqs(r"\mathrm{closed\;at\;one\;end:}\;L=l+e,\qquad \mathrm{open\;at\;both\;ends:}\;L=l+2e,\qquad e=0.3\,d")

N.h1("7. Air Column in a Pipe Closed at One End")
N.figure(fig["closed"], 14.4, "First three modes in a pipe closed at one end (end correction is exaggerated)")
N.para("Hold a vibrating tuning fork near the open end. Longitudinal waves go down the pipe, are reflected from the closed end and superpose. The closed end must be a node and the open end an antinode.")
N.derivation("Only odd harmonics are present", ["<b>(a) Fundamental mode:</b> one node and one antinode.", r"L=\frac{\lambda}{4}\;\Rightarrow\;\lambda=4L,\qquad n=\frac{v}{\lambda}=\frac{v}{4L}=\frac{v}{4(l+e)}", "<b>(b) Next mode:</b> two nodes and two antinodes.", r"L=\frac{3\lambda_1}{4}\;\Rightarrow\;n_1=\frac{v}{\lambda_1}=\frac{3v}{4L}=3n", "This is the third harmonic and the first overtone.", "<b>(c) Next mode:</b> three nodes and three antinodes.", r"L=\frac{5\lambda_2}{4}\;\Rightarrow\;n_2=\frac{5v}{4L}=5n", "This is the fifth harmonic and the second overtone. For the p^{th} overtone:", r"n_p=(2p+1)\,n", "The frequencies are n, 3n, 5n, … So in a closed pipe <b>only odd harmonics are present</b>; even harmonics are absent."])

N.h1("8. Air Column in a Pipe Open at Both Ends")
N.figure(fig["openp"], 14.4, "First three modes in a pipe open at both ends")
N.para("The air inside the pipe is slightly denser than the free air outside, so a wave is partly reflected at an open end also. Both ends are antinodes.")
N.derivation("All harmonics are present", ["<b>(a) Fundamental mode:</b> two antinodes and one node.", r"L=\frac{\lambda}{2},\qquad n=\frac{v}{2L}=\frac{v}{2(l+2e)}", "<b>(b) Next mode:</b> three antinodes and two nodes.", r"L=\lambda_1,\qquad n_1=\frac{v}{L}=2n", "Second harmonic, first overtone.", "<b>(c) Next mode:</b> four antinodes and three nodes.", r"L=\frac{3\lambda_2}{2},\qquad n_2=\frac{3v}{2L}=3n", "Third harmonic, second overtone. For the p^{th} overtone:", r"n_p=(p+1)\,n", "The frequencies are n, 2n, 3n, … So in an open pipe <b>all harmonics are present</b>."])
N.tbl([["", "Closed at one end", "Open at both ends"], ["Fundamental", "v/4L", "v/2L"], ["Harmonics present", "odd only: 1, 3, 5, …", "all: 1, 2, 3, …"], ["p^{th} overtone", "(2p + 1)n", "(p + 1)n"], ["Quality of sound", "less rich", "richer (more overtones)"]], [4.6, 6.2, 6.2])
N.box("remember", "Two facts", ["For the same length, the fundamental of an open pipe is <b>double</b> that of a closed pipe.", "Knowing n, l and e, we can find the speed of sound in air at room temperature: v = 4n(l + e) or v = 2n(l + 2e)."])
N.example("An air column is 17 cm long. Find the frequency of the 5th overtone if it is (a) closed at one end, (b) open at both ends. (v = 340 m/s)", [r"\mathrm{(a)}\;n=\frac{v}{4L}=\frac{340}{4\times 0.17}=500\;\mathrm{Hz},\qquad n_5=(2\times 5+1)\times 500=5500\;\mathrm{Hz}", r"\mathrm{(b)}\;n=\frac{v}{2L}=\frac{340}{2\times 0.17}=1000\;\mathrm{Hz},\qquad n_5=(5+1)\times 1000=6000\;\mathrm{Hz}"], "5500 Hz; 6000 Hz")
N.example("A closed pipe and an open pipe have the same length. Show that no mode of one has the same wavelength as any mode of the other.", [r"\lambda_{closed}=\frac{4L}{2p+1},\qquad \lambda_{open}=\frac{2L}{m+1}", "If they were equal, 2(m + 1) = 2p + 1. The left side is even and the right side is odd. This is impossible."], "No common wavelength or frequency.")
N.h2("Practical determination of end correction")
N.para("Take two pipes of the <b>same diameter</b> and different lengths l_1 and l_2, with fundamental frequencies n_1 and n_2.")
N.derivation("Formula for e", ["<b>Open at both ends:</b> v = 2n_1L_1 = 2n_2L_2, so", r"n_1(l_1+2e)=n_2(l_2+2e)\qquad\Rightarrow\qquad e=\frac{n_1l_1-n_2l_2}{2(n_2-n_1)}", "<b>Closed at one end:</b> v = 4n_1L_1 = 4n_2L_2, so", r"n_1(l_1+e)=n_2(l_2+e)\qquad\Rightarrow\qquad e=\frac{n_1l_1-n_2l_2}{n_2-n_1}", "(The book prints 2 in the denominator for the closed pipe also. Solving the equation shows that there is no 2.) The inner diameter must be uniform. The effect of the flow and temperature of the outside air is neglected."])
N.figure(fig["restube"], 10.6, "Activities with air columns")
N.activity("Resonance tube", ["Dip a glass tube in water. The water surface is the closed end. Raise or lower the tube to change the length of the air column.", "Hold a vibrating fork (488 Hz or 512 Hz) over the tube. At a certain length the sound becomes loud: <b>resonance</b>. The first resonance is at l_1 + e = λ/4 and the next at l_2 + e = 3λ/4. So l_2 – l_1 = λ/2 and <b>v = 2n(l_2 – l_1)</b>, without needing e.", "<b>Two pipes, one sliding in the other:</b> this is an open pipe of variable length. With a fork of 320 Hz or 288 Hz, the sound is loud when the total length is λ/2, λ, …"])

N.h1("9. Vibrations of a Stretched String")
N.para("A string of length l and linear density m (mass per unit length) is stretched with a tension T between two rigid supports. The speed of a transverse wave on it is v = √(T/m). Both ends are fixed, so they are <b>nodes</b>.")
N.figure(fig["strings"], 12.6, "First three modes of a stretched string")
N.derivation("All harmonics are present", ["<b>(a) Plucked at the centre, one loop:</b>", r"l=\frac{\lambda}{2},\qquad n=\frac{v}{\lambda}=\frac{1}{2l}\sqrt{\frac{T}{m}}", "<b>(b) Centre touched lightly and plucked at l/4, two loops:</b>", r"l=\lambda_1,\qquad n_1=\frac{1}{l}\sqrt{\frac{T}{m}}=2n", "<b>(c) Three loops:</b>", r"l=\frac{3\lambda_2}{2},\qquad n_2=\frac{3}{2l}\sqrt{\frac{T}{m}}=3n", "In general, with p loops (p^{th} harmonic):", r"n_p=p\,n=\frac{p}{2l}\sqrt{\frac{T}{m}}"])
N.example("A string is fixed at both ends. What is the ratio of the frequency of the first harmonic to that of the second harmonic?", ["l = λ/2 for the first and l = λ_1 for the second. n/n_1 = λ_1/λ = l/2l."], "1 : 2")
N.example("The velocity of a transverse wave on a string of length 0.5 m is 225 m/s. (a) Find its fundamental frequency. (b) Find the wavelength of the sound produced in air. (v_s = 330 m/s)", [r"n=\frac{v}{2l}=\frac{225}{2\times 0.5}=225\;\mathrm{Hz}", "The frequency of the sound in air is the same as that of the string, but the speed is different:", r"\lambda_s=\frac{v_s}{n}=\frac{330}{225}=1.467\;\mathrm{m}"], "225 Hz; 1.467 m")
N.example("A string 105 cm long is fixed at one end. The other end is moved with frequency 15 Hz. A stationary wave of 3 loops is formed. Find the speed of the progressive waves.", [r"l=3\,\frac{\lambda}{2}\;\Rightarrow\;\lambda=\frac{2}{3}\times 105=70\;\mathrm{cm},\qquad v=n\lambda=15\times 0.70"], "10.5 m/s")
N.h2("Laws of a vibrating string")
N.tbl([["Law", "Statement", "Condition"], ["Law of length", "n ∝ 1/l : frequency is inversely proportional to the vibrating length", "T and m constant"], ["Law of tension", "n ∝ √T : frequency is directly proportional to the square root of tension", "l and m constant"], ["Law of linear density", "n ∝ 1/√m : frequency is inversely proportional to the square root of the mass per unit length", "T and l constant"]], [4, 9, 4])
N.para("For a wire of radius r and density ρ, m = πr^2ρ. So n ∝ 1/r and n ∝ 1/√ρ. This is why the thick strings of a guitar give low notes and thin strings give high notes.")
N.eqs(r"n=\frac{1}{2l}\sqrt{\frac{T}{\pi r^2\rho}}=\frac{1}{2lr}\sqrt{\frac{T}{\pi\rho}}")

N.h1("10. Sonometer")
N.figure(fig["sono"], 13.6, "Experimental set-up of a sonometer")
N.para("<b>Construction:</b> a hollow wooden <b>sound box</b> carries a uniform metal wire. One end of the wire is fixed to a hook. The other end passes over two movable bridges P and Q and a pulley, and carries a hanger with slotted weights. The box makes a large mass of air vibrate, so the sound becomes loud.")
N.para("<b>Working:</b> touch the stem of a vibrating tuning fork to the box. Change the distance between the bridges. When the natural frequency of the wire AB equals that of the fork, the wire vibrates with a large amplitude (resonance, or unison). A light <b>paper rider</b> at the middle, which is an antinode, is thrown off.")
N.h2("Verification of the laws")
N.tbl([["Law", "Keep constant", "Change and measure", "Result"], ["Length", "T, m (same wire, same load)", "Use forks n_1, n_2, n_3 and find lengths l_1, l_2, l_3 in unison", "n_1l_1 = n_2l_2 = n_3l_3 = constant"], ["Tension", "l, m", "Use forks n_1, n_2, n_3 and change the load to T_1, T_2, T_3", "n_1/√T_1 = n_2/√T_2 = constant"], ["Linear density", "T, n (same fork, same load)", "Use wires m_1, m_2 and find lengths l_1, l_2", "l_1√m_1 = l_2√m_2 = constant; with n ∝ 1/l this gives n ∝ 1/√m"]], [2.6, 3.8, 5.6, 5])
N.example("A sonometer wire of length 50 cm is stretched by 3.5 kg. Its fundamental frequency is 125 Hz. Find the linear density.", [r"m=\frac{T}{4n^2l^2}=\frac{3.5\times 9.8}{4\times(125)^2\times(0.5)^2}=2.195\times 10^{-3}\;\mathrm{kg/m}"], "2.195 × 10^-3 kg/m")
N.example("Two wires of the same material and cross section have lengths 60 cm and 30 cm. The second is loaded with 1.5 kg. Both have the same fundamental frequency. Find the load on the first.", [r"\frac{1}{l_1}\sqrt{T_1}=\frac{1}{l_2}\sqrt{T_2}\;\Rightarrow\;\frac{T_1}{T_2}=\left(\frac{60}{30}\right)^2=4", "Load = 4 × 1.5 kg"], "6 kg")
N.example("A wire of linear density 4.0 × 10^-3 kg/m has a tension of 360 N. It resonates at 420 Hz and 490 Hz in two successive modes. Find its length.", ["420 = pn and 490 = (p + 1)n. So (p + 1)/p = 490/420 gives p = 6 (and n = 70 Hz).", r"420=\frac{6}{2l}\sqrt{\frac{360}{4.0\times 10^{-3}}}=\frac{6}{2l}\times 300\;\Rightarrow\;l=\frac{900}{420}"], "2.14 m")

N.h1("11. Beats")
N.para("Strike two tuning forks of slightly different frequencies together. The sound becomes loud, soft, loud, soft, … at regular intervals.")
N.box("def", "Beats", "When two sound waves of the same amplitude but slightly different frequencies, travelling in the same direction, superpose, the intensity of sound varies periodically with time. This is called the production of beats. Maximum intensity is <b>waxing</b> and minimum intensity is <b>waning</b>. One waxing and the next waning make one beat. The number of beats heard per second is the <b>beat frequency</b>.")
N.figure(fig["beats"], 14, "Formation of beats")
N.derivation("Beat frequency N = n₁ – n₂", ["Let the listener be at x = 0, where the waves are in phase at t = 0:", r"y_1=a\sin2\pi n_1t,\qquad y_2=a\sin2\pi n_2t", "By superposition, using sin C + sin D:", r"y=2a\cos\left[2\pi\left(\frac{n_1-n_2}{2}\right)t\right]\sin\left[2\pi\left(\frac{n_1+n_2}{2}\right)t\right]", r"y=A\sin2\pi nt,\qquad n=\frac{n_1+n_2}{2},\qquad A=2a\cos\left[2\pi\left(\frac{n_1-n_2}{2}\right)t\right]", "The resultant has the mean frequency n, and its amplitude A changes slowly with time.", "<b>Waxing</b> (A = ±2a): the cosine is ±1,", r"\pi(n_1-n_2)t=0,\pi,2\pi,\cdots\;\Rightarrow\;t=0,\frac{1}{n_1-n_2},\frac{2}{n_1-n_2},\cdots", "<b>Waning</b> (A = 0): the cosine is zero,", r"t=\frac{1}{2(n_1-n_2)},\frac{3}{2(n_1-n_2)},\frac{5}{2(n_1-n_2)},\cdots", "The interval between two successive waxings (or wanings) is the period of beats:", r"T=\frac{1}{n_1-n_2}\qquad\Rightarrow\qquad N=\frac{1}{T}=n_1-n_2"])
N.bullets(["Waxing and waning occur alternately and with equal frequency. A waning comes exactly midway between two waxings.", "Beats can be heard only if the difference is small, less than about <b>6–7 Hz</b>. For a larger difference the ear cannot separate them.", "Beats are an interference in <b>time</b> at one place. Stationary waves are an interference in <b>space</b>."])
N.tbl([["", "Stationary waves", "Beats"], ["Frequencies", "equal", "slightly different"], ["Direction of waves", "opposite", "same"], ["Intensity changes", "from place to place", "with time"]], [4.4, 6.3, 6.3])
N.h2("Applications of beats")
N.bullets(["<b>Tuning of musical instruments:</b> the string is adjusted till no beats are heard. Then both instruments have the same frequency (they are in unison).", "<b>Finding an unknown frequency:</b> sound it with a source of adjustable, known frequency. Adjust till the beats vanish. Then both are equal.", "<b>Speed of an aeroplane or a vehicle:</b> a RADAR sends microwaves of known frequency. The reflected wave has a different frequency, due to the Doppler effect (twice). The two waves give beats, and the beat frequency gives the speed. Traffic police use the same method. SONAR uses sound for submarines.", "<b>Doppler ultrasonography and echocardiogram:</b> find the speed and direction of blood flow and detect circulation problems."])
N.figure(fig["radar"], 9.6, "Doppler RADAR: the echo from a moving plane has a different frequency")
N.activity("Wax on a tuning fork", ["Take two forks of the same frequency. Put a little wax on the prongs of one. Sound them together: beats are heard.", "Wax increases the mass, so the frequency of that fork <b>decreases</b>. If N beats are heard per second, its new frequency = n – N. (Filing a prong increases the frequency.)"])
N.example("Two sound waves of wavelengths 81 cm and 82.5 cm produce 8 beats per second. Find the speed of sound.", [r"n_1-n_2=\frac{v}{0.81}-\frac{v}{0.825}=8\;\Rightarrow\;v=\frac{8}{\frac{1}{0.81}-\frac{1}{0.825}}=356.4\;\mathrm{m/s}"], "356.4 m/s")
N.example("Two forks of 320 Hz and 340 Hz are sounded together. The velocity of sound is 326.4 m/s. Find the difference in the wavelengths.", [r"\lambda_1-\lambda_2=v\left(\frac{1}{n_1}-\frac{1}{n_2}\right)=326.4\left(\frac{1}{320}-\frac{1}{340}\right)=1.02-0.96"], "0.06 m")

N.h1("12. Characteristics of Sound")
N.figure(fig["chars"], 14.4, "Loudness, pitch and quality seen as waveforms")
N.h2("Loudness")
N.para("Loudness is the human perception of the <b>intensity</b> of sound. Intensity I is the energy crossing unit area in unit time. It is proportional to the square of the amplitude. It also depends on the distance of the source, density of the medium, surface area of the sounding body, motion of air and objects nearby which resonate.")
N.para("The ear can hear pressure changes from 2.0 × 10^–5 Pa (feeblest) to 28 Pa (loudest tolerable). This range is so large that a logarithmic scale is used. The <b>sound level β</b> is")
N.eqs(r"\beta=10\log_{10}\left(\frac{I}{I_0}\right)\;\mathrm{dB},\qquad I_0=10^{-12}\;\mathrm{W/m^2}")
N.tbl([["Sound", "Level"], ["Just audible (I = I_0)", "0 dB"], ["Whisper at 1 m", "10 dB"], ["Normal speech at 1 m", "60 dB"], ["Maximum tolerable", "120 dB"]], [9, 8])
N.bullets(["1 decibel = 1/10 bel. If the intensity becomes 10 times, the level increases by 10 dB.", "Two sounds of the same intensity but different frequency do not seem equally loud. So loudness is measured in <b>phon</b>: the loudness in decibel of an equally loud pure tone of 1000 Hz."])
N.h2("Pitch")
N.para("Pitch is the human perception of <b>frequency</b>. Higher frequency means higher (shriller) pitch. A female voice generally has a higher pitch than a male voice.")
N.h2("Quality (timbre)")
N.para("Quality is the characteristic which enables us to distinguish between two sounds of the same pitch and loudness. It depends on the <b>number of overtones</b> present and their amplitudes. So we recognise a friend’s voice, or a sitar and a flute playing the same note.")
N.tbl([["Characteristic", "Depends on"], ["Loudness", "amplitude (intensity)"], ["Pitch", "frequency"], ["Quality", "overtones (waveform)"]], [8.5, 8.5])
N.h2("Musical sound, noise and musical scale")
N.bullets(["<b>Musical sound</b> is pleasing. It is produced by regular and periodic vibrations, without sudden changes in loudness. Its frequencies are normally harmonics of a fundamental.", "<b>Noise</b> is a mixture of frequencies which have no relation with each other. It is not pleasant, and loud noise may cause headache.", "<b>Musical scale:</b> a sequence of frequencies which have a specific relationship with each other. Eight notes make an <b>octave</b>. The last note has double the frequency of the first."])
N.tbl([["Sa", "Re", "Ga", "Ma", "Pa", "Dha", "Ni", "Sa′"], ["240", "270", "300", "320", "360", "400", "450", "480"]], [2.1] * 8)
N.para("(Example of frequencies in Hz.)")

N.h1("13. Musical Instruments")
N.tbl([["Type", "Vibrating part", "Sub-types and examples"], ["Stringed", "stretched strings; tuned by changing the tension", ["Plucked: tanpura, sitar, guitar, veena", "Bowed: violin, sarangi", "Struck: santoor, piano"]], ["Wind", "air column", ["Free reed: mouth organ, harmonium", "Edge: flute", "Reed pipes: saxophone, clarinet (single reed), bassoon (double reed); bugle (without reed)"]], ["Percussion", "stretched membrane or metal plates", ["Membrane: tabla, drum, dhol, mridangam, sambal, daphali", "Metal: cymbals (jhanja), xylophone"]]], [2.8, 5, 9.2]) if 0 else N.tbl([["Type", "Vibrating part", "Sub-types and examples"], ["Stringed", "stretched strings; tuned by changing the tension", "<b>Plucked:</b> tanpura, sitar, guitar, veena. <b>Bowed:</b> violin, sarangi. <b>Struck:</b> santoor, piano"], ["Wind", "air column", "<b>Free reed:</b> mouth organ, harmonium. <b>Edge:</b> flute. <b>Reed pipes:</b> saxophone, clarinet (single reed), bassoon (double reed). Bugle has no reed"], ["Percussion", "stretched membrane or metal plates", "<b>Membrane:</b> tabla, drum, dhol, mridangam, sambal, daphali. <b>Beaten bars and plates:</b> cymbals (jhanja), xylophone"]], [2.8, 5, 9.2])
N.para("When a string is plucked or a membrane is struck, the fundamental and many overtones are produced together. Their relative amplitudes give each instrument its own quality. In a flute, opening the holes changes the length of the air column and so the note.")
N.box("act", "Do you know?", "Sir C. V. Raman, the first Indian Nobel laureate in physics, did research on the mridangam and tabla. He showed that the loaded (black) membrane gives overtones which are harmonics, so these drums sound musical.")

N.h1("14. Textbook Exercise – Answers")
N.para("<b>Q1. Multiple choice questions</b>")
N.qa([("(i) Closed pipe with three nodes.", "<b>(D) 5.</b> L = 5λ/4."), ("(ii) Open pipes of 50 cm and 51 cm, 7 beats per second. Speed of sound?", "<b>(D) 357 m/s.</b> (v/2)(1/0.50 – 1/0.51) = 7."), ("(iii) Tension increased by 25%. Frequency becomes", "<b>(B) 1.12 times.</b> √1.25 = 1.118."), ("(iv) Wave travelling along the y-axis.", "<b>(A) x = A sin(ky – ωt).</b> y and t are together in one bracket. (C) and (D) are stationary waves."), ("(v) String fixed at one end, other end free.", "<b>(A)</b> Its length must be an odd integral multiple of λ/4 (node at one end, antinode at the other).")])
N.para("<b>Q2. Answer in brief</b>")
N.qa([("(i) y = A sin(Bx + Ct). Direction?", "Along the negative x-direction, because x and t have the same sign."), ("(ii) Points on a string which can be touched without disturbing the motion.", "These are the nodes. Fundamental mode: no point other than the ends. First overtone: the midpoint. Second overtone: two points, at l/3 and 2l/3."), ("(iii) Harmonics and overtones.", "See section 6."), ("(iv) Ratio of the fundamental to the second harmonic of a string.", "1 : 2"), ("(v) y = 0.2 sin 4π[t/0.08 – x/0.8].", "Write it as y = 0.2 sin 2π[t/0.04 – x/0.4]. So λ = <b>0.4 m</b>, n = 1/0.04 = <b>25 Hz</b>, A = <b>0.2 m</b>.")])
N.para("<b>Q3 to Q9. Theory questions</b>")
N.tbl([["Question", "Where to find the answer"], ["Q3. Progressive waves", "section 1"], ["Q4, Q5. Stationary waves: characteristics, equation", "section 4"], ["Q6. Amplitude of the resultant wave", "section 3"], ["Q7. Laws of vibrating strings and sonometer", "sections 9 and 10"], ["Q8. Closed pipe: only odd harmonics", "section 7"], ["Q9. Open pipe: all harmonics", "section 8"]], [10.5, 6.5])
N.para("<b>Numerical problems</b>")
N.qa([("Q10. n = 500 Hz, v = 350 m/s.", "(a) Phase difference = 2πnt = 2π × 500 × 10^-3 = <b>π</b>. (b) λ = 0.7 m; 45° is λ/8 = <b>8.75 cm</b>"),
      ("Q11. Successive nodes 3.75 cm apart, v = 1500 m/s.", "λ = 7.5 cm; n = 1500/0.075 = <b>20 kHz</b>"),
      ("Q12. Two sources 4 m apart, 330 Hz, 180° out of phase.", "λ = 330/330 = 1 m. The sources are already opposite in phase. So for a maximum the path difference 2x must be an odd multiple of λ/2: 2x = ±0.5, ±1.5, ±2.5, ±3.5 m. x = <b>±0.25, ±0.75, ±1.25, ±1.75 m</b> from the centre.")])
N.figure(fig["twosrc"], 10.4, "Points of maximum intensity in Q12")
N.qa([("Q13. n = 540 Hz, distances 3.5 m and 3 m.", "λ = 330/540 = 0.611 m. Phase difference = 2π × 0.5/0.611 = <b>1.64π</b>"),
      ("Q14. Loads 1.5 kg and 6 kg, first length 60 cm, same frequency.", "l_2 = l_1√(T_2/T_1) = 60 × 2 = 120 cm = <b>1.2 m</b>"),
      ("Q15. Closed pipe overtones 640, 896, 1152 Hz.", "Successive overtones differ by 2n = 256 Hz. n = <b>128 Hz</b> (they are 5n, 7n, 9n)."),
      ("Q16. Open tube, 300 Hz, v = 340 m/s.", "l = v/2n = 340/600 = <b>0.57 m</b>"),
      ("Q17. Open pipe of 25 cm, v = 330 m/s.", "n = 330/0.5 = <b>660 Hz</b>; 2n = <b>1320 Hz</b>; 3n = <b>1980 Hz</b>"),
      ("Q18. Open pipe n = 600 Hz. First overtones of the open and closed pipes are equal. (v = 330 m/s)", "Open: L = 330/1200 = <b>27.5 cm</b>. First overtone = 1200 Hz = 3v/4L′. L′ = 990/4800 = <b>20.625 cm</b>"),
      ("Q19. String of 1 m, one end moved at 15 Hz, four complete loops.", "The moving end is an antinode, so there is an extra half loop: l = 4(λ/2) + λ/4 = 9λ/4. λ = 4/9 m. v = 15 × 4/9 = <b>6.67 m/s</b>"),
      ("Q20. Violin string 440 Hz.", "2n = <b>880 Hz</b>, 3n = <b>1320 Hz</b>"),
      ("Q21. 8 forks, 4 beats between neighbours, last = 2 × first.", "n + 7 × 4 = 2n. n = <b>28 Hz</b>, last = <b>56 Hz</b>"),
      ("Q22. T = 40 N, 384 Hz; tension decreased by 1.24 N.", "n′ = 384√(38.76/40) = 378 Hz. 6 beats per second, so <b>12 beats</b> in two seconds"),
      ("Q23. l = 0.5 m, 5 kg, 100 Hz.", "m = T/(4n^2l^2) = 49/(4 × 10^4 × 0.25) = <b>4.9 × 10^-3 kg/m</b>"),
      ("Q24. Guitar string 80 cm, 112 Hz. Length for 160 Hz?", "nl = constant. l = 80 × 112/160 = <b>56 cm</b> (press at 56 cm from the bridge end)")])

N.h1("15. Quick Revision")
N.tbl([["Topic", "Formula"], ["Progressive wave", "y = A sin(kx – ωt); k = 2π/λ; v = nλ = ω/k"], ["Resultant amplitude", "A^2 = A_1^2 + A_2^2 + 2A_1A_2cos φ"], ["Stationary wave", "y = 2a cos(2πx/λ) sin 2πnt; N–N = λ/2, N–A = λ/4"], ["End correction", "e = 0.3d"], ["Closed pipe", "n = v/4L, L = l + e; n_p = (2p + 1)n"], ["Open pipe", "n = v/2L, L = l + 2e; n_p = (p + 1)n"], ["String", "n = (1/2l)√(T/m); harmonics pn"], ["Beats", "N = n_1 – n_2; period 1/(n_1 – n_2)"], ["Sound level", "β = 10 log_{10}(I/I_0) dB"]], [4.6, 12.4])
N.box("exam", "CET / NEET / JEE corner", ["I_{max}/I_{min} = [(A_1 + A_2)/(A_1 – A_2)]^2.", "Resonance tube: v = 2n(l_2 – l_1) and e = (l_2 – 3l_1)/2.", "Small change in tension: Δn/n = ½ΔT/T.", "Longitudinal vibrations of a rod clamped in the middle: n = v/2L (like an open pipe).", "Loaded fork: frequency decreases. Filed fork: frequency increases.", "Melde’s experiment: Tp^2 = constant, where p is the number of loops.", "If the intensity is doubled, the sound level rises by 3 dB."])

N.h1("16. Practice MCQs"); N.n = 0
N.mcqs([("A crest reflected from a rigid support comes back as a", ["crest", "trough", "compression", "rarefaction"], "b"),
        ("The distance between a node and the next antinode is", ["λ", "λ/2", "λ/4", "2λ"], "c"),
        ("In a stationary wave the energy", ["is transferred forward", "is not transferred", "is transferred backward", "is maximum at nodes"], "b"),
        ("A pipe closed at one end gives", ["all harmonics", "only even harmonics", "only odd harmonics", "no harmonics"], "c"),
        ("The fundamental of an open pipe is 400 Hz. That of a closed pipe of the same length is", ["100 Hz", "200 Hz", "400 Hz", "800 Hz"], "b"),
        ("The end correction of a pipe of inner diameter 4 cm is", ["0.6 cm", "1.2 cm", "2.4 cm", "4 cm"], "b"),
        ("If the tension of a string is made 4 times, its frequency becomes", ["2 times", "4 times", "half", "16 times"], "a"),
        ("The paper rider on a sonometer wire is placed at", ["a node", "an antinode", "a bridge", "the pulley"], "b"),
        ("Two forks of 256 Hz and 260 Hz are sounded together. The number of beats per second is", ["2", "4", "258", "516"], "b"),
        ("Quality of sound depends on", ["amplitude", "frequency", "overtones", "speed"], "c"),
        ("The loudness of sound is measured in", ["hertz", "phon", "metre", "watt"], "b"),
        ("Which of these is an edge type wind instrument?", ["harmonium", "flute", "clarinet", "sitar"], "b")])
N.answer_key()
finish(N, "P12_Ch06_Superposition_of_Waves", "Superposition of Waves – Notes", ["wave pulse", "Mechanical wave", "Electromagnetic wave", "Progressive", "Transverse", "Longitudinal", "Compression", "Rarefaction", "wave number", "Reflection", "denser", "rarer", "phase change of π", "Principle of superposition", "constructive interference", "destructive interference", "antisound", "Intensity", "Stationary", "Nodes", "Antinodes", "loops", "Free vibrations", "Forced vibrations", "Resonance", "Fundamental", "Harmonics", "Overtones", "End correction", "Reynolds", "closed at one end", "open at both ends", "odd harmonics", "Resonance tube", "linear density", "Law of length", "Law of tension", "Sonometer", "paper rider", "Beats", "waxing", "waning", "beat frequency", "Tuning", "RADAR", "Doppler", "SONAR", "ultrasonography", "Loudness", "decibel", "phon", "Pitch", "Quality", "Noise", "octave", "Stringed", "Wind", "Percussion", "Raman", "mridangam"])
