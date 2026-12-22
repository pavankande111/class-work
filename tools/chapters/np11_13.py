"""Gurukul NOTES – Physics XI, Ch 13 Electromagnetic Waves and Communication System."""
import tempfile, math
from pn import *
import np11_13_figs as F
T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- verification ----------------
near = lambda a, b, r=0.005: abs(a - b) <= r * abs(b)
c, pi, R = 3e8, math.pi, 6.4e6; rg = lambda h: math.sqrt(2 * R * h)
assert near(1 / math.sqrt(4e-7 * pi * 8.85e-12), 3e8) and near(9.6 / c, 3.2e-8) and near(5e-6 * c * 4e-4, .6) and near(c / 3e10, 1e-2) and near(c * 1e-9, .3)
assert near(rg(500), 80e3) and near(rg(128), 40.477e3, 1e-4) and near(pi * rg(128)**2 / 1e6, 5147, .001) and near(rg(68) + rg(34), 50.4e3)
assert near(c / 250, 1.2e6) and near(c / 2e18, .15e-9) and near(c / 6.5e-7, 4.6e14) and near(c / 8e9, .0375) and near(c / 2e10, 1.5e-2) and near(c * 5e-7, 150)
assert near(pi * rg(200)**2 / 1e6 * 1000, 8.04e6) and near(rg(600), 87.6e3) and near(rg(32) + rg(50), 45.537e3, .001) and near(640e3**2 / 2 / R, 32000) and near(c / 15e3 / 4, 5000)
assert near(c / 1e5, 3e3)

N = PNotes("PHYSICS – XI", "Ch13", class_label="11")
N.title("Chapter 13 : Electromagnetic Waves and Communication System", "Complete notes for HSC Board (Std XI)  •  with CET / NEET / JEE points")
N.box("key", "Chapter at a glance", ["<b>Accelerated charges</b> radiate EM waves. E, B and the direction of travel are mutually perpendicular; E_0 = cB_0.", "<b>EM spectrum:</b> radio, microwave, infrared, visible, ultraviolet, X-rays, γ-rays.", "<b>Propagation:</b> ground wave, space wave (range d = √(2Rh)) and sky wave.", "<b>Communication system:</b> transmitter, channel, receiver.", "<b>Modulation:</b> AM, FM and PM."])

N.h1("1. Introduction")
N.para("TV, cell phones and the internet all use <b>electromagnetic (EM) waves</b> as carriers. The energy of the Sun reaches us as EM waves through nearly 150 million km of empty space. Bulbs, hot engines, X-ray machines, lightning, radioactive materials, stars and galaxies also emit them.")

N.h1("2. EM Wave")
N.h2("The four basic laws (Maxwell’s equations)")
N.para("Four laws describe electric and magnetic fields and how charges and currents produce them.")
N.tbl([["Law", "What it says"], ["1. Gauss’ law (electrostatics)", "electric flux through a closed surface = enclosed charge/ε_0. It links charge with the electric field it produces"], ["2. Gauss’ law for magnetism", "magnetic flux through a closed surface is zero. Magnetic poles always occur in pairs; field lines are closed curves"], ["3. Faraday’s law with Lenz’s law", "a changing magnetic flux induces an emf, and hence an electric field, which opposes the change"], ["4. Ampere–Maxwell law", "a magnetic field is produced by a current <b>and also by a changing electric field</b>"]], [5.5, 11.5])
N.eqs(r"(1)\ \oint\vec{E}\cdot d\vec{S}=\frac{Q_{in}}{\varepsilon_0}\qquad\qquad(2)\ \oint\vec{B}\cdot d\vec{S}=0", r"(3)\ \oint\vec{E}\cdot d\vec{l}=-\frac{d\phi_m}{dt}\qquad\qquad(4)\ \oint\vec{B}\cdot d\vec{l}=\mu_0I+\varepsilon_0\mu_0\frac{d\phi_E}{dt}")
N.box("def", "Displacement current", "In 1861 Maxwell found that Ampere’s law fails for fields that change with time. He added a term for the changing electric field, ε_0(dφ_E/dt), called the <b>displacement current</b>. Without this term EM waves would not be possible.")
N.h2("History")
N.tbl([["Year", "Scientist", "Work"], ["1865", "J. C. Maxwell", "proposed that an oscillating charge radiates energy as EM waves"], ["1888", "H. Hertz", "produced and detected EM waves; showed reflection, refraction and interference"], ["1895", "Sir Jagdish Chandra Bose", "produced EM waves of very short wavelength (5 mm to 25 mm), in the laboratory"], ["1896", "G. Marconi", "pioneer of wireless communication; Nobel prize 1909"]], [2, 5, 10])
N.para("<i>(The book prints “5 mm to 25 nm”. The second unit should be mm; Bose worked with millimetre waves.)</i>")
N.h2("Sources of EM waves")
N.figure(fig["source"], 14.4, "How an EM wave is produced")
N.para("According to Maxwell, <b>accelerated charges radiate EM waves</b>. An oscillating charge gives an oscillating electric field. This produces an oscillating magnetic field, which again produces an oscillating electric field. The two fields regenerate each other and move away as a wave.")
N.tbl([["State of the charge", "Fields around it", "EM wave?"], ["at rest", "constant E, no B", "no"], ["moving with constant velocity", "E and B, but B is steady", "no"], ["accelerated or oscillating", "E and B both change with space and time", "<b>yes</b>, of the same frequency as the oscillation"]], [5.5, 6, 5.5])
N.box("exam", "Two exceptions and extras", ["An electron in a stable orbit is accelerated but does <b>not</b> radiate. By quantum theory it radiates only when it falls from a higher to a lower energy orbit.", "X-rays are produced when fast electrons hit a target of high atomic number, such as copper or molybdenum."])
N.box("def", "EM wave", "A wave caused by accelerated charges, made of electric and magnetic fields vibrating sinusoidally <b>at right angles to each other and to the direction of propagation</b>.")
N.figure(fig["em"], 14.6, "EM wave travelling along the z-axis: E along x, B along y")

N.h1("3. Characteristics of EM Waves")
N.numbered(["E and B are perpendicular to each other and to the direction of travel. So EM waves are <b>transverse</b>.", "The direction of travel is that of <b>E × B</b>. This product also gives the energy carried.", "E and B vary sinusoidally and are <b>in phase</b>.", "They are produced by accelerated electric charges.", "They travel through free space, and also through solids, liquids and gases. <b>No medium is needed.</b>", "In free space their speed is that of light, c.", "In a medium the speed is v_m, less than c.", "They obey the principle of <b>superposition</b>.", "The ratio of amplitudes E_0/B_0 is constant and equals the speed of the wave.", "E is responsible for optical effects, so it is called the <b>light vector</b>.", "Intensity is proportional to the square of the amplitude.", "Energy is shared <b>equally</b> between the electric and magnetic fields."])
N.eqs(r"c=\frac{1}{\sqrt{\mu_0\varepsilon_0}}=3\times10^{8}\ \mathrm{m/s}\qquad\quad v_m=\frac{1}{\sqrt{\mu\,\varepsilon}}\qquad\quad\frac{E_0}{B_0}=c", r"I_E=\frac{1}{2}\,\varepsilon_0E_0^2\qquad\qquad I_B=\frac{1}{2}\,\frac{B_0^2}{\mu_0}\qquad\qquad I_E=I_B")
N.para("Here µ_0 = 4π × 10^-7 T m/A and ε_0 = 8.85 × 10^-12 C^2/N m^2. <i>(Strictly, ½ε_0E^2 and B^2/2µ_0 are energies per unit volume; multiplied by c they give intensity.)</i>")
N.derivation("Energy is shared equally", ["Put E_0 = cB_0 in the electric part:", r"\frac{1}{2}\,\varepsilon_0E_0^2=\frac{1}{2}\,\varepsilon_0\,c^2B_0^2", "But c^2 = 1/µ_0ε_0, so", r"\frac{1}{2}\,\varepsilon_0\,\frac{1}{\mu_0\varepsilon_0}\,B_0^2=\frac{1}{2}\,\frac{B_0^2}{\mu_0}", "The electric part equals the magnetic part."])
N.h2("Equations of an EM wave")
N.para("For a wave travelling along x with E along y and B along z:")
N.eqs(r"E_y=E_0\sin(kx-\omega t)\qquad\qquad B_z=B_0\sin(kx-\omega t)", r"k=\frac{2\pi}{\lambda}\qquad\omega=2\pi\nu\qquad c=\nu\lambda=\frac{\omega}{k}")
N.para("k is the propagation constant and ω the angular frequency. Both fields reach their maximum at the same time and at the same place.")
N.box("remember", "To find the direction of the third vector", "Use the right-hand rule for E × B = direction of travel. With unit vectors: j × k = i, i × j = k, k × i = j. So for travel along +x and E along +y, B is along +z.")
N.example("Calculate the speed of EM waves in vacuum. (Example 13.1)", ["c = 1/√(8.85 × 10^-12 × 4π × 10^-7)"], "3.00 × 10^8 m/s")
N.example("An EM wave of frequency 28 MHz travels along x in free space. E = 9.6 V/m along y. Find B. (Example 13.2; Example 13.4 with 50 MHz is the same)", ["B = E/c = 9.6/(3 × 10^8)", "E × B must be along x; j × k = i, so B is along z"], "3.2 × 10^-8 T along the z-axis (the frequency is not needed)")
N.example("A red beam has 2.5 times the amplitude of another beam of the same colour. Find the ratio of intensities. (Example 13.3)", ["I_1/I_2 = (2.5a)^2/a^2"], "6.25")
N.example("A wave along x has B along z, frequency 3 × 10^10 Hz, amplitude 10^-9 T. Find the wavelength and write the equation of E. (Example 13.5)", ["λ = c/ν = 3 × 10^8/(3 × 10^10) = 10^-2 m", "E_0 = cB_0 = 0.3 V/m, along y"], "λ = 10^-2 m;  E_y = 0.3 sin 2π[100x – 3 × 10^10 t] V/m")
N.example("B = k 4 × 10^-4 sin(ωt – kx) T. Find the peak electric force on a charge of 5 µC moving at 5 × 10^5 m/s along y. (Example 13.6)", ["E_0 = cB_0 = 12 × 10^4 N/C", "F = qE_0 = 5 × 10^-6 × 12 × 10^4. The electric force does not depend on velocity."], "0.6 N")

N.h1("4. Electromagnetic Spectrum")
N.box("def", "EM spectrum", "The orderly arrangement of EM waves according to their wavelength or frequency, in groups with different properties.")
N.figure(fig["spectrum"], 16.0, "The electromagnetic spectrum")
N.tbl([["Name", "Wavelength (m)", "Frequency (Hz)", "Produced by"], ["γ-rays", "6×10^-13 to 1×10^-10", "5×10^20 to 3×10^18", "changes of nuclear energy level; radioactive substances"], ["X-rays", "1×10^-11 to 3×10^-8", "3×10^19 to 1×10^16", "fast electrons (keV) hitting a heavy target; inner electron transitions"], ["Ultraviolet", "3×10^-8 to 4×10^-7", "1×10^16 to 8×10^14", "orbital electron transitions: discharge tube, Sun, mercury lamp"], ["Visible", "4×10^-7 to 8×10^-7", "8×10^14 to 4×10^14", "outer electron transitions"], ["Infrared", "8×10^-7 to 3×10^-4", "4×10^14 to 1×10^12", "hot objects"], ["Microwaves", "3×10^-4 to 6×10^-2", "1×10^12 to 5×10^9", "special devices such as the klystron tube"], ["Radio waves", "6×10^-4 to 1×10^5", "5×10^11 to about 3×10^3", "accelerated electrons in circuits"]], [2.4, 4.3, 4.4, 5.9])
N.para("<i>(The book gives the lower limit of radio frequency as 8 × 10^10 Hz. For λ = 10^5 m, ν = c/λ = 3 × 10^3 Hz.)</i> Neighbouring groups overlap; they differ in how they are produced.")
N.box("remember", "Order and units", ["Increasing frequency: <b>R</b>adio, <b>M</b>icro, <b>I</b>nfrared, <b>V</b>isible, <b>U</b>ltraviolet, <b>X</b>-rays, <b>G</b>amma. (Raju Makes Idli, Vada, Upma, Xtra Ghee.)", "1 kHz = 10^3 Hz, 1 MHz = 10^6 Hz, 1 GHz = 10^9 Hz; 1 µm = 10^-6 m, 1 nm = 10^-9 m, 1 Å = 10^-10 m."])
N.h2("Radio waves")
N.bullets(["Produced by accelerated charges in a wire. The circuit’s inductance and capacitance decide the frequency.", "Wavelengths from a few centimetres to hundreds of kilometres.", "<b>AM radio</b> 530–1710 kHz; <b>FM radio</b> 88–108 MHz; <b>TV</b> 54–890 MHz.", "<b>Uses:</b> wireless communication, radio and TV broadcasting, cell phones (ultra high frequency, UHF band)."])
N.h2("Microwaves")
N.bullets(["Discovered by H. Hertz (1888). Produced by oscillator circuits with a capacitor and an inductor, or by special vacuum tubes.", "They heat certain substances (such as food containing water). Detected by crystal detectors.", "<b>Uses:</b> TV signals, long-distance telephone, microwave ovens, <b>radar</b> to locate ships and aeroplanes, study of atomic and molecular structure."])
N.h2("Infrared waves")
N.bullets(["Discovered by William Herschel (1800). All hot bodies emit them. About 60% of solar radiation is infrared.", "Detected by thermocouple, thermopile and bolometer.", "They heat objects, are strongly absorbed by glass, and pass through fog, mist and cloud.", "<b>Uses:</b> remote sensing; TV remote controls; night-vision binoculars and thermal cameras; solar heaters and cookers; keeping a green house warm; treating sprains, fractures and infantile paralysis; detecting superficial tumours and varicose veins.", "<b>Thermograms</b> are infrared photographs of the body. Diseased parts radiate a different amount of heat from healthy parts. <i>(The book says less; inflamed parts and tumours are often warmer and radiate more.)</i>"])
N.h2("Visible light")
N.tbl([["Colour", "Violet", "Blue", "Green", "Yellow", "Orange", "Red"], ["λ (nm)", "380–450", "450–495", "495–570", "570–590", "590–620", "620–750"]], [2.6, 2.4, 2.4, 2.4, 2.4, 2.4, 2.4])
N.bullets(["Emitted by atomic excitations and detected by the eye. Each wavelength gives a different colour.", "It gives us information about objects around us."])
N.h2("Ultraviolet rays")
N.bullets(["Discovered by J. Ritter (1801). Sources: mercury vapour lamp, electric spark, carbon arc, discharge in hydrogen or xenon, and the Sun. Most solar UV is absorbed by the <b>ozone layer</b>.", "They cause fluorescence and the photoelectric effect, do not pass through glass but pass through quartz, fluorite and rock salt, and help the skin make <b>vitamin D</b>.", "<b>Uses:</b> sterilising surgical instruments, purifying water, burglar alarms, testing gems, chemical analysis, detecting forgery.", "<b>Fluorescent lamp:</b> the gas emits UV, and the powder coating inside the tube turns it into visible light.", "Many insects and birds see in the UV region."])
N.h2("X-rays")
N.bullets(["Discovered by W. C. Rontgen (1895) while studying cathode rays. Produced when cathode rays are suddenly stopped by an obstacle.", "High energy, not deflected by electric or magnetic fields, ionise gases, very penetrating. An overdose kills living tissue.", "<b>Uses:</b> crystal structure, bone fractures, CT scan, cracks in metals, detection of explosives and opium."])
N.h2("Gamma rays")
N.bullets(["Discovered by P. Villard (1900). Emitted by the <b>nuclei</b> of radioactive elements such as uranium and radium.", "Highest energy (keV to GeV), highly penetrating, small ionising power, kill living cells.", "<b>Uses:</b> disinfecting wheat and flour, food preservation, radiotherapy of cancer, producing nuclear reactions."])
N.box("exam", "Do you know?", ["<b>Ionising radiations</b> are UV, X-rays and γ-rays. They strip electrons from atoms, and so damage living cells.", "<b>Telescopes:</b> only radio waves and visible light reach the ground well. So radio and optical telescopes are on the ground (GMRT near Pune; Himalayan Chandra Telescope at Hanle, Ladakh, 4500 m high). Telescopes for γ-rays, X-rays, UV, infrared and microwaves are kept on satellites."])

N.h1("5. Propagation of EM Waves")
N.para("An antenna in the transmitter radiates EM waves; the receiving antenna picks them up. The strength keeps decreasing with distance. The atmosphere decides which path a wave can follow.")
N.figure(fig["layers"], 11.0, "Layers of the Earth’s atmosphere")
N.figure(fig["modes"], 14.4, "Ground wave, space wave and sky wave")
N.h2("Ground (surface) wave")
N.bullets(["Travels close to the surface and follows the curve of the Earth.", "It induces currents in the ground and loses energy by absorption. So it cannot go far.", "Used for frequencies <b>below 2 MHz</b> (medium wave): <b>local broadcasting</b> only. Not possible for TV or FM."])
N.h2("Space wave")
N.bullets(["Reaches the receiver directly along a straight line (<b>line of sight</b>), or after reflection from the ground, a satellite or the troposphere (tropospheric waves).", "Waves <b>above 30 MHz</b> pass through the ionosphere (60–1000 km) with only a small deviation, so they are not returned by it. TV signals therefore need a line of sight or a satellite.", "<b>Range</b> is the maximum distance a signal can reach. Tall antennas give a larger range."])
N.figure(fig["rng"], 10.4, "Range of a space wave")
N.derivation("Range of a transmitting antenna", ["Antenna AA' has height h. The straight ray A'B just touches the Earth at B, so angle OBA' = 90°. In triangle OA'B:", r"(R+h)^2=d^2+R^2\,\ \Rightarrow\,\ R^2+2Rh+h^2=d^2+R^2", "As h is much smaller than R, neglect h^2:", r"d\approx\sqrt{2Rh}", "If the receiver is at height h', the range increases to", r"d_{max}=d+d^{\prime}=\sqrt{2Rh}+\sqrt{2Rh^{\prime}}", "Area covered:", r"A=\pi d^2=2\pi Rh"])
N.example("A radar of power 10 kW and frequency 20 GHz is on a hill 500 m high. Up to what distance can it detect objects on the surface? R = 6.4 × 10^6 m. (Example 13.7)", ["d = √(2 × 6.4 × 10^6 × 500) = 8 × 10^4 m"], "80 km (power and frequency are not needed)")
N.example("A TV antenna is 128 m high. What area is covered if the receiver is at ground level? (Example 13.8)", ["d = √(2 × 6.4 × 10^6 × 128) = 4.048 × 10^4 m = 40.48 km", "A = πd^2 = 3.142 × (40.48)^2"], "about 5147 km^2 (book: 5144.58, from a rounded d)")
N.example("Transmitting antenna 68 m, receiving antenna 34 m. Find the maximum line-of-sight distance. (Example 13.9)", ["d = √(2 × 6.4 × 10^6 × 68) + √(2 × 6.4 × 10^6 × 34) = 29.5 km + 20.9 km"], "50.4 km")
N.h2("Sky wave")
N.bullets(["Reaches the receiver after reflection from the <b>ionosphere</b>. Frequencies <b>3 MHz to 30 MHz</b> (short wave).", "It can be reflected many times between the ionosphere and the Earth, so it covers <b>very large distances</b>."])
N.figure(fig["skip"], 14.4, "Skip distance")
N.box("def", "Critical frequency and skip distance", ["<b>Critical frequency:</b> the maximum frequency reflected back to the Earth when the wave is sent <b>normally</b> to the ionosphere.", "<b>Skip distance (zone):</b> the shortest distance from the transmitter, along the surface, at which a sky wave of a fixed frequency (greater than critical) returns to the Earth. No sky wave is received within it."])
N.tbl([["", "Ground wave", "Space wave", "Sky wave"], ["Frequency", "below 2 MHz", "above 30 MHz", "3 to 30 MHz"], ["Path", "along the surface", "straight line or via satellite", "reflected by the ionosphere"], ["Distance", "short", "limited by the horizon", "very long"], ["Use", "local (medium wave) radio", "TV, FM, radar, satellite", "short wave radio"]], [2.6, 4.6, 5.2, 4.6])

N.h1("6. Communication System")
N.para("<b>Communication</b> is the exchange of information. A <b>communication system</b> is a set-up for sending and receiving information from one place to another. Modern systems are based on the work of J. C. Bose, S. F. B. Morse, G. Marconi and Alexander Graham Bell.")
N.figure(fig["blockd"], 15.8, "Block diagram of a communication system")
N.h2("Three essential elements")
N.bullets(["<b>Transmitter:</b> converts the signal from the source into a form suitable for the channel.", "<b>Communication channel:</b> the path of the signal. It may be wires, cables or wireless.", "<b>Receiver:</b> takes the signal at the channel output and rebuilds the original message."])
N.tbl([["Point to point", "Broadcast"], ["one transmitter and one receiver", "one transmitter and many receivers"], ["example: telephone", "example: radio and television"]], [8.5, 8.5])
N.h2("Common terms")
N.figure(fig["adsig"], 14.2, "Analog and digital signals")
N.tbl([["Term", "Meaning"], ["Signal", "information converted into electrical form, suitable for transmission"], ["Analog signal", "varies continuously, e.g. sound and picture signals in TV"], ["Digital signal", "has only two discrete values, e.g. a square wave of +5 V and 0 V"], ["Transducer", "converts one form of energy into another. A microphone changes sound to electrical energy; a loudspeaker does the reverse"], ["Noise", "a random unwanted signal, from inside or outside the system"], ["Attenuation", "loss of strength of a signal while travelling through the channel"], ["Amplification", "raising the strength of a signal with an amplifier"], ["Range", "largest distance at which the signal is received with sufficient strength"], ["Bandwidth", "range of frequencies over which a circuit works efficiently"], ["Modulation", "superimposing a low-frequency signal on a high-frequency carrier wave"], ["Demodulation", "getting the signal back from the modulated wave"], ["Repeater", "a receiver and transmitter together: receives, amplifies and sends on, to increase the range"]], [3.8, 13.2])
N.figure(fig["repeat"], 13.0, "Repeaters increase the range")

N.h1("7. Modulation")
N.para("An audio signal has a low frequency (below 20 kHz). It cannot be sent far as it is. So it is loaded on a high-frequency <b>carrier wave</b>.")
N.box("def", "Modulation", "The process of changing some characteristic (amplitude, frequency or phase) of a high-frequency carrier wave in accordance with the amplitude of the signal.")
N.h2("Why modulation is needed")
N.numbered(["<b>Size of antenna:</b> it must be at least λ/4 long. For 15 kHz, λ = 20 km, so λ/4 = 5 km, which is impossible. For 1 MHz, λ/4 is only 75 m.", "<b>Power radiated:</b> for a given antenna of length l, the power is proportional to (l/λ)^2. High frequency radiates much more.", "<b>Mixing of signals:</b> audio signals from different stations have the same range of frequencies and would mix. Each station is given its own carrier frequency."])
N.para("<i>Do you know?</i> The TV tower at Rameshwaram, Tamil Nadu (323 m) is India’s tallest.")
N.figure(fig["modul"], 12.6, "Carrier, signal and the three kinds of modulation. Left: the book’s square signal. Right: a sine signal")
N.tbl([["", "AM", "FM", "PM"], ["What changes", "amplitude", "frequency", "phase"], ["What stays the same", "frequency, phase", "amplitude", "amplitude"], ["Merits", "simple, cheap, large range", "faithful to the original, little noise", "easier than FM"], ["Demerits", "wastes power, noisy, may not match the original exactly", "complex, difficult to implement", "–"], ["Use", "long, medium and short wave broadcast", "high quality broadcast", "velocity of a moving target"]], [3.2, 4.8, 4.8, 4.2])
N.box("board", "CET / NEET / JEE corner", ["Average intensity: I = ½ε_0E_0^2c = E_0B_0/2µ_0.", "Refractive index: n = c/v = √(µ_rε_r).", "Momentum of EM radiation of energy U: p = U/c (absorbed), 2U/c (reflected).", "Radiation pressure: I/c (absorber), 2I/c (perfect reflector).", "Displacement current: I_d = ε_0 dφ_E/dt; equal to the charging current of a capacitor.", "Critical frequency: f_c = 9√(N_{max}), N in m^-3.", "AM: modulation index m = A_m/A_c; side bands f_c ± f_m; bandwidth 2f_m."])

N.h1("8. Textbook Exercise – Answers")
N.h2("Q1. Choose the correct option")
N.tbl([["No.", "Answer", "Reason"], ["i", "(A) Infra-red radiation", "heating effect; trapped by the atmosphere"], ["ii", "(B) IR", "UV and X-rays are absorbed high up; warm air and ground emit IR"], ["iii", "(A) No change", "frequency depends only on the source <i>(D means the same)</i>"], ["iv", "(A) E × B", ""], ["v", "(A) h^{1/2}", "d = √(2Rh)"], ["vi", "(A) Microwave", "pass through the ionosphere"], ["vii", "(A) 32000 m", "h = d^2/2R = (640)^2/(2 × 6400) km = 32 km"]], [1.4, 6.6, 9])
N.h2("Q2. Answer briefly")
N.qa([("i) Two characteristics of an EM wave.", "Transverse; travels in vacuum at 3 × 10^8 m/s. (See section 3.)"),
      ("ii) Why are microwaves used in radar?", "Their wavelength is short, so they travel as a narrow straight beam with little bending, and reflect well from ships and aeroplanes."),
      ("iii), iv) What are EM waves; how are they produced?", "See section 2: varying E and B fields at right angles, produced by accelerated charges."),
      ("v) Can we produce a pure electric or magnetic wave?", "No. A changing electric field always produces a magnetic field, and the reverse. The two exist together."),
      ("vi) Does an ordinary electric lamp emit EM waves?", "Yes: visible light and mostly infrared, from its hot filament."),
      ("vii) Why does light travel in vacuum but not sound?", "Light is an oscillation of E and B fields and needs no medium. Sound is an oscillation of particles, so it needs a medium."),
      ("viii), ix) Ultraviolet rays and radio waves; two uses each.", "UV: λ from 3 × 10^-8 to 4 × 10^-7 m; sterilising instruments, detecting forgery. Radio: the longest waves; broadcasting, cell phones."),
      ("x) Most harmful radiation from outer space?", "Gamma rays (highest energy). The atmosphere absorbs them."),
      ("xi) Reasons.", ["(i) Short waves (3–30 MHz) are reflected by the ionosphere, so they reach very far.", "(ii) TV frequencies are not reflected by the ionosphere, and line of sight is limited by the Earth’s curve. A satellite receives and returns the signal over a large area."]),
      ("xii)–xix) Definitions.", "Three units: transmitter, channel, receiver. For carrier wave, modulation, AM, noise, bandwidth and demodulation see sections 6 and 7."),
      ("xx) Modulation for television?", "Amplitude modulation for the picture and frequency modulation for the sound."),
      ("xxi) Power radiated and wavelength?", "For an antenna of fixed length, P ∝ 1/λ^2."),
      ("xxii) Why different frequencies for different programmes?", "So that signals do not mix, and the receiver can be tuned to one station."),
      ("xiv), xxiii), xxv) Need of a carrier wave / modulation.", "Practical antenna size, more radiated power, no mixing of signals. (Section 7.)"),
      ("xxiv) Why does AM give noisy reception?", "Noise adds to the <b>amplitude</b> of the wave, and in AM the information is in the amplitude. So noise is received with the signal.")])
N.h2("Q3. Solve the numerical problems")
N.qa([("i) λ = 250 m. Frequency?", "ν = 3 × 10^8/250 = <b>1.2 MHz</b>"),
      ("ii) X-ray, ν = 2.0 × 10^18 Hz. λ?", "<b>0.15 nm</b>"),
      ("iii) Red light, 6.5 × 10^-7 m. ν?", "<b>4.6 × 10^14 Hz</b>"),
      ("iv) Microwave, 8.0 GHz. λ?", "<b>3.75 cm</b>"),
      ("v) ν = 2 × 10^10 Hz. λ?", "<b>1.5 × 10^-2 m</b>"),
      ("vi) B_0 = 5 × 10^-7 T. E_0?", "E_0 = cB_0 = <b>150 V/m</b>"),
      ("vii) Tower 200 m, 1000 persons/km^2. Population covered?", "A = 2πRh = 2π × 6400 × 0.2 = 8042 km^2;  population = <b>8 × 10^6</b>"),
      ("viii) Tower 600 m. Range? Height for double the area?", "d = √(2 × 6400 × 0.6) = <b>87.6 km</b>. Area = 2πRh ∝ h, so height = <b>1200 m</b>"),
      ("ix) Antennas 32 m and 50 m. Maximum distance?", "20.24 km + 25.30 km = <b>45.54 km</b>")])

N.h1("Quick Revision")
N.tbl([["Topic", "Formula / fact"], ["Speed", "c = 1/√(µ_0ε_0) = νλ = E_0/B_0"], ["Direction", "E × B"], ["Energy", "½ε_0E_0^2 = B_0^2/2µ_0"], ["Discoverers", "UV Ritter; IR Herschel; X-rays Rontgen; γ-rays Villard; microwaves Hertz"], ["Range", "d = √(2Rh);  d_{max} = √(2Rh) + √(2Rh');  area 2πRh"], ["Ground / sky / space wave", "below 2 MHz / 3–30 MHz / above 30 MHz"], ["Antenna", "length at least λ/4;  power ∝ (l/λ)^2"], ["System", "transmitter – channel – receiver"], ["Modulation", "AM amplitude, FM frequency, PM phase"]], [5, 12])
N.h1("Practice MCQs"); N.n = 0
N.mcqs([("EM waves are produced by a charge", ["at rest", "moving uniformly", "accelerated", "in a stable orbit"], "c"),
        ("The ratio E_0/B_0 in free space is", ["1", "c", "1/c", "c^2"], "b"),
        ("If E is along x and B along y, the wave travels along", ["x", "y", "z", "–z"], "c"),
        ("The concept of displacement current was given by", ["Hertz", "Maxwell", "Faraday", "Marconi"], "b"),
        ("Which has the highest frequency?", ["infrared", "X-rays", "γ-rays", "radio waves"], "c"),
        ("Rays absorbed by the ozone layer are", ["infrared", "visible", "ultraviolet", "radio"], "c"),
        ("Sky waves have frequencies", ["below 2 MHz", "3–30 MHz", "above 30 MHz", "above 1 GHz"], "b"),
        ("If the height of a TV tower is made four times, its range becomes", ["2 times", "4 times", "16 times", "√2 times"], "a"),
        ("A microphone is a", ["repeater", "transducer", "modulator", "receiver"], "b"),
        ("Loss of signal strength in the channel is", ["noise", "attenuation", "amplification", "modulation"], "b"),
        ("Modulation least affected by noise is", ["AM", "FM", "both equally", "none"], "b"),
        ("Minimum antenna length for a 3 MHz carrier is", ["25 m", "50 m", "75 m", "100 m"], "a")])
N.answer_key()
finish(N, "P11_Ch13_EM_Waves_and_Communication", "Electromagnetic Waves and Communication System – Notes", ["displacement current", "Maxwell", "Hertz", "Jagdish Chandra Bose", "Marconi", "Accelerated charges", "transverse", "in phase", "superposition", "light vector", "propagation constant", "EM spectrum", "klystron", "Radio waves", "Microwaves", "radar", "Infrared", "Herschel", "bolometer", "Thermograms", "Visible", "Ultraviolet", "Ritter", "ozone layer", "Rontgen", "Villard", "GMRT", "Hanle", "Ionising", "Ground", "Space wave", "Sky wave", "line of sight", "tropospheric", "ionosphere", "Critical frequency", "Skip distance", "Transmitter", "Receiver", "channel", "Broadcast", "Analog", "Digital", "Transducer", "Noise", "Attenuation", "Amplification", "Bandwidth", "Modulation", "Demodulation", "Repeater", "carrier wave", "Rameshwaram"])
