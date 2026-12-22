"""Gurukul NOTES – Physics XII, Ch 14 Dual Nature of Radiation and Matter."""
import tempfile, math
from pn import *
import np12_14_figs as F
T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- verification ----------------
near = lambda a, b, r=0.005: abs(a - b) <= r * abs(b)
h, c, e, me, mp, mn, pi, sq = 6.63e-34, 3e8, 1.6e-19, 9.11e-31, 1.673e-27, 1.675e-27, math.pi, math.sqrt
n = 5e-4 / (pi * 230e-12**2); assert near(n, 3009e12) and near(2.3 * e / (2.5e-8 / n), .443e5) and near(h * c / 3e-7 / e, 4.144) and near(h * c / 7e-7 / e, 1.776) and near(h * 98.3e6 / e, 40.73e-8)
assert near(.1 / (h * c / 4e-7), 2.01e17) and near(1.228 / sq(120), .112) and near(h / 100, 6.63e-36) and near(h / 20000, 3.315e-38) and near(h / sq(2 * me * 100 * e), 1.228e-10) and near(1.228 / sq(54), .167) and near(h / sq(2 * me * e), 1.228e-9)
assert near(h * 5e14 / e, 2.07) and near(4.1e-15 * e, 6.56e-34) and near(h * c / 2.76e-7 / e, 4.504) and near(h * c / 1.8e-7 / e - 4.504, 2.40) and near(h * 4e15 / e - 4.504, 12.07)
p10 = h * c / 4.95e-7 / e - .8; assert near(p10, 1.71) and near(h * c / ((p10 + 1.2) * e), 4270e-10)
K = h * c / 4.5e-7 - 2 * e; assert near(sq(2 * me * K) / (e * .2), 1.47e-5)
H = 1.45 * e / (c * (1 / 2536e-10 - 1 / 3650e-10)); ph = H * c / 2536e-10 / e - 1.95; assert near(H, 6.42e-34) and near(ph, 2.80) and near(ph * e / H, 6.97e14) and near(ph * e / h, 6.76e14)
assert near(h / .167e-9, 39.7e-25) and near(39.7e-25 / me, 4.36e6) and near(1.228 / sq(150), .1003) and near(sq(2 * 150 * e / me), 7.26e6) and near(sq(1836), 42.85) and near(h / (mp * .08e-10), 49.57e3)
v = sq(2 * 5e-21 / mn); assert near(v, 2.44e3) and near(h / mn / v, 1.62e-10) and near(h / (5.97e24 * 2.98e4), 3.7e-63, .01) and near(h / me / c, 2.43e-12)

N = PNotes("PHYSICS – XII", "Ch14", class_label="12")
N.title("Chapter 14 : Dual Nature of Radiation and Matter", "Complete notes for HSC Board (Std XII)  •  with CET / NEET / JEE points")
N.box("key", "Chapter at a glance", ["Interference, diffraction and polarisation show that light is a <b>wave</b>.", "The photoelectric effect and Compton scattering show that light also behaves as a stream of particles, called <b>photons</b>.", "De Broglie suggested the reverse: moving particles, such as electrons, also behave as waves. Davisson and Germer proved it.", "This two-sided behaviour is called <b>wave–particle duality</b>."])

N.h1("1. Background: Planck’s Quantum Idea")
N.para("Electromagnetic radiation has oscillating electric and magnetic fields. They are perpendicular to each other and to the direction of travel. The wave theory explained most optical effects. It failed to explain the spectrum of a black body.")
N.para("Planck’s proposal:")
N.bullets(["Atoms behave like tiny oscillators. They emit radiation only in discrete packets (quanta): E = nhν.", "At a higher frequency the energy of one packet is larger.", "An oscillator emits only when it jumps from a higher energy level to a lower one."])

N.h1("2. The Photoelectric Effect")
N.box("def", "Photoelectric effect", "The emission of electrons from a metal surface when radiation of a suitable frequency falls on it. The surface is called <b>photosensitive</b>. The emitted electrons are called <b>photoelectrons</b>.")
N.figure(fig["process"], 7.4, "Photoelectric effect")
N.bullets(["Discovered by <b>Heinrich Hertz</b> in 1887. He saw that ultraviolet light on a metal electrode made the spark stronger.", "Zinc, cadmium and magnesium need ultraviolet light. For alkali metals (Li, Na, K, Cs) visible light is enough.", "Photoelectrons are ordinary electrons. The name only tells how they came out."])
N.box("act", "Two ways to get electricity from light", ["<b>Photo-emissive effect:</b> electrons come out of a metal surface (photocell).", "<b>Photo-voltaic effect:</b> a potential difference is produced in a semiconductor (solar cell)."])
N.h2("Experimental set-up")
N.figure(fig["setup"], 10, "Set-up to study the photoelectric effect")
N.bullets(["An evacuated glass tube has a photosensitive <b>emitter E</b> (cathode) and a <b>collector C</b> (anode). The window is of quartz, because glass absorbs ultraviolet light.", "Monochromatic light from the source S falls on E. The electrons that reach C give the photocurrent, read by the microammeter.", "The potential of C can be changed. If C is positive, it attracts the electrons: <b>accelerating potential</b>. If C is negative, it repels them: <b>retarding potential</b>. The commutator reverses the sign."])

N.h1("3. Observations")
N.numbered(["<b>Threshold frequency:</b> photocurrent flows only if ν is more than a minimum value ν_0. It is different for different metals. If ν > ν_0, electrons come out even in very feeble light.", "<b>No time lag:</b> emission starts within 10^-9 s of the light falling, and stops when the light is stopped.", "<b>Intensity:</b> for fixed ν and V, the photocurrent is proportional to the intensity.", "<b>Saturation current:</b> as V increases, the current first increases and then becomes constant. This value is I_0.", "The saturation current is proportional to the intensity.", "<b>Maximum kinetic energy</b> depends on the metal and on the frequency. It does <b>not</b> depend on the intensity.", "<b>Stopping potential:</b> at a certain negative potential –V_0 the current becomes zero. V_0 is the same for all intensities of the same frequency.", "For a higher frequency V_0 is larger, but the saturation current is the same if the number of photons is the same. V_0 increases linearly with ν. The slope is the same for all metals.", "The photocurrent depends on the intensity and not on the frequency (for ν > ν_0)."])
N.figure(fig["Iint"], 5.4, "Photocurrent against intensity")
N.figure(fig["IVint"], 8.6, "Photocurrent against potential: same frequency, different intensities")
N.figure(fig["IVfreq"], 8.6, "Photocurrent against potential: same saturation current, different frequencies")
N.figure(fig["V0nu"], 7.6, "Stopping potential against frequency for two metals")
N.box("def", "Three definitions", ["<b>Threshold frequency (ν_0):</b> the minimum frequency of radiation that can eject electrons from a given metal.", "<b>Threshold wavelength (λ_0):</b> the maximum wavelength that can eject electrons: λ_0 = c/ν_0.", "<b>Stopping potential (V_0):</b> the negative potential of the collector at which the photocurrent just becomes zero."])

N.h1("4. Work Function")
N.box("def", "Work function (φ_0)", "The minimum energy required to remove an electron from the surface of a metal. It is usually given in electron volt (1 eV = 1.6 × 10^-19 J). It depends on the metal and the nature of its surface.")
N.tbl([["Metal", "φ_0 (eV)", "Metal", "φ_0 (eV)"], ["Potassium", "2.3", "Aluminium", "4.3"], ["Sodium", "2.4", "Tungsten", "4.5"], ["Calcium", "2.9", "Copper", "4.7"], ["Zinc", "3.6", "Nickel", "5.0"], ["Silver", "4.3", "Gold", "5.1"]], [5, 3.5, 5, 3.5])
N.para("Ionization energy is for a single atom. Work function is the similar quantity for a solid, which is a very large collection of atoms.")

N.h1("5. Failure of the Wave Theory")
N.bullets(["<b>Time lag:</b> a wave spreads its energy over the whole surface. Each electron would need minutes or hours to collect enough energy. Actually emission is instantaneous.", "<b>Kinetic energy:</b> a more intense wave should give more energy to each electron. Actually KE_{max} does not depend on the intensity.", "<b>Threshold:</b> light of any frequency should work if it is intense enough. Actually no electron comes out below ν_0."])
N.example("Radiation of intensity 0.5 × 10^-4 W/m^2 falls on a potassium emitter of area 5 cm^2. According to the wave theory, how long will it take to emit electrons? (Radius of a potassium atom = 230 pm, φ_0 = 2.3 eV.)", ["Number of surface electrons, one per atom:", r"N=\frac{5\times 10^{-4}}{\pi(230\times 10^{-12})^2}=3.009\times 10^{15}", "Incident power = 0.5 × 10^-4 × 5 × 10^-4 = 2.5 × 10^-8 W.", "Power per electron = 2.5 × 10^-8/3.009 × 10^15 = 8.31 × 10^-24 W.", "Energy needed = 2.3 × 1.6 × 10^-19 = 3.68 × 10^-19 J.", r"t=\frac{3.68\times 10^{-19}}{8.31\times 10^{-24}}"], "0.443 × 10^5 s, about half a day. The experiment shows less than 10^-9 s.")

N.h1("6. Einstein’s Photon Theory")
N.box("def", "Photon", ["In 1905 Einstein proposed that light travels and is absorbed in bundles of energy. A quantum of light is called a <b>photon</b>:", r"E=h\nu=\frac{hc}{\lambda}", "h = 6.626 × 10^-34 J s is Planck’s constant."])
N.para("The left side, E, is a particle-like property. The right side, ν, is a wave-like property. The relation holds for the whole electromagnetic spectrum. High frequency means high energy photons.")
N.box("remember", "Quick formula", ["E (in eV) × λ (in Å) ≈ 12400. The book uses 12500 as a round number.", "E (in eV) × λ (in nm) ≈ 1240."])
N.figure(fig["spectrum"], 14.6, "Try this: photon energies and their regions in the electromagnetic spectrum")
N.example("Find the energy of the photons of (a) ultraviolet light of 3000 Å and red light of 7000 Å, (b) an FM radio wave of 98.3 MHz.", [r"E_{uv}=\frac{6.63\times 10^{-34}\times 3\times 10^8}{3000\times 10^{-10}}=6.63\times 10^{-19}\;\mathrm{J}=4.14\;\mathrm{eV}", r"E_{red}=\frac{6.63\times 10^{-34}\times 3\times 10^8}{7000\times 10^{-10}}=2.84\times 10^{-19}\;\mathrm{J}=1.77\;\mathrm{eV}", r"E_{FM}=6.63\times 10^{-34}\times 98.3\times 10^6=6.52\times 10^{-26}\;\mathrm{J}"], "4.14 eV; 1.77 eV; about 4.07 × 10^-7 eV")
N.h2("Einstein’s photoelectric equation")
N.figure(fig["well"], 8.4, "Energy of the photon = work function + kinetic energy")
N.derivation("KE_{max} = hν – φ_0", ["One photon gives all its energy hν to <b>one</b> electron. The photon disappears.", "A part φ_0 is used to escape from the metal. The rest is the kinetic energy:", r"KE_{max}=\frac{1}{2}mv_{max}^2=h\nu-\phi_0", "At the threshold frequency the kinetic energy is zero:", r"h\nu_0=\phi_0\;\Rightarrow\;KE_{max}=h(\nu-\nu_0)", "At the stopping potential the fastest electron just fails to reach the collector:", r"KE_{max}=e\,V_0", r"eV_0=h\nu-\phi_0\;\Rightarrow\;V_0=\left(\frac{h}{e}\right)\nu-\frac{\phi_0}{e}"])
N.para("V_0 against ν is a straight line. Its slope h/e is the same for all metals. Its intercept –φ_0/e depends on the metal.")
N.figure(fig["KEnu"], 6, "Maximum kinetic energy against frequency")
N.h2("How the photon theory explains every observation")
N.tbl([["Observation", "Wave theory expects", "Photon picture"], ["Emission is instantaneous", "Only very intense light can do this", "One photon gives its energy to one electron in a single collision"], ["Feeble light also works", "No photocurrent", "Few photons, but each has the full energy hν. So the current is small, not zero"], ["Current ∝ intensity", "Larger intensity means more energy and more electrons", "Larger intensity means more photons per second, so more electrons"], ["Intensity does not change KE_{max}", "KE should increase", "Energy of each photon is the same, hν"], ["Threshold frequency exists", "Any frequency should work after some time", "If hν < φ_0, a photon cannot free an electron"], ["KE_{max} increases with ν", "KE should not depend on ν", "Each photon has more energy"]], [4.2, 5.4, 7.4])
N.bullets(["<b>Saturation:</b> at a high accelerating potential all the emitted electrons reach the collector. The current cannot increase further.", "<b>Electrons have different kinetic energies</b> because they come from different depths, have different energies inside the metal, and lose some energy in collisions."])
N.para("Einstein’s idea was not accepted at once. Millikan measured V_0 for different frequencies and found h from the slope. It matched Planck’s value. Einstein received the Nobel Prize in 1921 and Millikan in 1923.")
N.example("Light of wavelength 4000 Å and power 0.1 W falls on a surface. Find the minimum change in light energy and the number of photons per second.", [r"E=\frac{hc}{\lambda}=\frac{6.63\times 10^{-34}\times 3\times 10^8}{4000\times 10^{-10}}=4.97\times 10^{-19}\;\mathrm{J}", r"N=\frac{0.1}{4.97\times 10^{-19}}"], "4.97 × 10^-19 J; about 2 × 10^17 photons per second. This step is so small that light energy seems continuous.")
N.box("act", "Use your brain power and Can you tell", ["<b>LEDs of different colours</b> are made of semiconductors with different band gaps E_g. The colour is given by hν ≈ E_g.", "<b>Planck’s constant with LEDs:</b> find the voltage V at which each LED just starts to glow. Then eV ≈ hc/λ. The graph of V against 1/λ has the slope hc/e.", "<b>Blue LED:</b> it needs a wide band gap crystal of high quality (gallium nitride). It was difficult to grow. Akasaki, Amano and Nakamura received the Nobel Prize in 2014.", "<b>If green light does not eject electrons</b>, only colours of higher frequency can: blue, indigo and violet."])

N.h1("7. Wave–Particle Duality of Electromagnetic Radiation")
N.h2("Compton effect")
N.figure(fig["compton"], 7.8, "Compton scattering")
N.para("In 1923 A. H. Compton sent X-rays of a single wavelength λ on graphite. The scattered rays had two wavelengths: λ, and a longer one λ′. The difference is the <b>Compton shift</b>. He treated it as a collision between a photon and an electron, like two billiard balls. The electron takes some energy. So the scattered photon has less energy and a longer wavelength.")
N.eqs(r"\Delta\lambda=\lambda^{\prime}-\lambda=\frac{h}{m_ec}(1-\cos\theta)")
N.bullets(["The shift depends only on the scattering angle θ, not on the incident wavelength.", "The wave theory gives no shift. (Put h = 0 in the formula and the shift is zero.)", "It proves that a photon has momentum."])
N.h2("Properties of a photon")
N.bullets(["Energy E = hν and momentum p = E/c = h/λ.", "It always moves with the speed c in vacuum. It is never at rest. Its rest mass is zero.", "It is electrically neutral. Electric and magnetic fields do not deflect it.", "In a photon–particle collision the energy and the momentum are conserved. The number of photons is not conserved: photons can be created or absorbed."])
N.box("def", "Wave–particle duality of radiation", "Some effects (interference, diffraction, polarisation) need the wave picture. Others (photoelectric effect, black body radiation, Compton scattering) need the particle picture. Radiation has both characters. One dominates in some situations and the other in the rest.")
N.para("The wave nature is clearly seen when the slit width is comparable to the wavelength.")

N.h1("8. Photocell")
N.box("def", "Photocell", "A device that uses the photoelectric effect to convert light energy into electrical energy.")
N.figure(fig["photocell"], 6.4, "Photocell")
N.para("<b>Construction:</b> an evacuated glass or quartz bulb has a semi-cylindrical photosensitive cathode E and a wire anode C. They are connected to a high tension battery and a microammeter. Sometimes the photosensitive material is coated on the inner wall of the bulb.")
N.para("<b>Working:</b> light of suitable wavelength falls on the cathode. The photoelectrons are attracted by the anode and a photocurrent flows. It is proportional to the intensity of the light.")
N.figure(fig["alarm"], 9.4, "Photocell in a burglar alarm or a counter")
N.bullets(["Burglar alarm, automatic doors, counting of persons or objects, detecting traffic offenders.", "Light meters in cameras.", "Automatic switching of street lights."])
N.para("<b>Use your brain power:</b> a solar cell is not a photocell of this type. In a photocell the electrons are emitted out of a metal and a battery is used. A solar cell uses the photovoltaic effect in a p–n junction and produces its own emf.")

N.h1("9. De Broglie Hypothesis")
N.para("In 1924 Louis de Broglie argued from the symmetry of nature. If radiation has a dual nature, matter should also have it.")
N.box("def", "De Broglie hypothesis", ["A moving particle has a wave associated with it, called a <b>matter wave</b>. Its frequency and wavelength are", r"\nu=\frac{E}{h},\qquad\lambda=\frac{h}{p}=\frac{h}{mv}", "λ is the <b>de Broglie wavelength</b>."])
N.figure(fig["matter"], 8.6, "Matter wave of a moving particle")
N.derivation("From the photon to a particle", ["For a photon", r"p=\frac{E}{c}=\frac{h\nu}{c}=\frac{h}{\lambda}\;\Rightarrow\;\lambda=\frac{h}{p}", "De Broglie used the same relation for a particle of momentum p = mv."])
N.derivation("In terms of kinetic energy and potential difference", ["Kinetic energy E_K:", r"E_K=\frac{p^2}{2m}\;\Rightarrow\;\lambda=\frac{h}{\sqrt{2mE_K}}", "A charge q accelerated from rest through V has E_K = qV:", r"\lambda=\frac{h}{\sqrt{2mqV}}", "For an <b>electron</b>, put the values of h, m_e and e:", r"\lambda=\frac{6.63\times 10^{-34}}{\sqrt{2\times 9.11\times 10^{-31}\times 1.6\times 10^{-19}\times V}}=\frac{1.228\times 10^{-9}}{\sqrt{V}}\;\mathrm{m}", r"\lambda=\frac{1.228}{\sqrt{V}}\;\mathrm{nm}=\frac{12.28}{\sqrt{V}}\;\mathrm{\AA}"])
N.para("It is not valid when V is very large (many kV), because then the speed of the electron is close to c.")
N.figure(fig["lamp"], 8.8, "De Broglie wavelength against momentum and against 1/√V")
N.box("remember", "Points to remember", ["λ ∝ 1/p. A light and slow particle has a longer wavelength.", "It does not depend on the charge. Neutral particles (neutrons, atoms) also have matter waves.", "Matter waves are not electromagnetic waves."])
N.example("An electron is accelerated through 120 V. Find its de Broglie wavelength.", [r"\lambda=\frac{1.228}{\sqrt{120}}\;\mathrm{nm}"], "0.112 nm")
N.box("act", "Use your brain power and Can you tell", ["<b>De Broglie wavelength of the Earth:</b> m = 6 × 10^24 kg, v = 3 × 10^4 m/s. λ = h/mv ≈ 3.7 × 10^-63 m. It can never be measured.", "<b>p = E/c is not true for an electron or a proton.</b> It is true only for particles of zero rest mass moving with the speed c. For a slow particle p = mv."])

N.h1("10. Davisson and Germer Experiment")
N.para("The spacing of atoms in a crystal is a few Å. The de Broglie wavelength of an electron of a few eV to about 100 eV is of the same order. So a crystal can diffract electrons, just as it diffracts X-rays. Davisson and Germer (USA, 1927) and G. P. Thomson (1928) observed this.")
N.figure(fig["dg"], 10.4, "Davisson and Germer experiment")
N.bullets(["<b>Electron gun:</b> a tungsten filament F is heated by the L.T. battery and gives electrons.", "<b>Collimating anode:</b> the electrons are accelerated by the H.T. supply and made into a fine beam.", "The beam falls on a <b>nickel crystal</b>, which scatters it in different directions.", "A <b>movable detector</b> on a circular scale measures the intensity of the scattered beam at different angles θ.", "The whole set-up is in a vacuum chamber."])
N.figure(fig["dgcurve"], 11.6, "Intensity against scattering angle (schematic): the peak is sharpest at 54 V")
N.para("<b>Observation:</b> the voltage was changed from 44 V to 68 V. A strong peak was seen at 54 V for the scattering angle 50°. Classical particles would not give such a peak. It is due to constructive interference of electron waves scattered from the regularly spaced atoms.")
N.derivation("Verification of the de Broglie relation", ["Theory, for V = 54 V:", r"\lambda=\frac{1.228}{\sqrt{54}}=0.167\;\mathrm{nm}", "Experiment: the diffraction measurement gave λ = 0.165 nm.", "The two agree closely. So electrons behave as waves, and de Broglie’s relation is verified."])
N.para("De Broglie received the Nobel Prize in 1929. Davisson and G. P. Thomson shared it in 1937. J. J. Thomson discovered the electron as a particle. His son G. P. Thomson showed that it behaves like a wave.")
N.h2("Electron diffraction tube")
N.figure(fig["etube"], 9.4, "Electron diffraction tube")
N.para("Electrons pass through a thin sheet of graphite and form bright rings on a phosphor screen. If the voltage is increased, the momentum increases and λ = h/p decreases. The diffraction angle becomes smaller. So the <b>radius of the rings decreases</b>.")

N.h1("11. Wave–Particle Duality of Matter")
N.box("def", "Wave–particle duality of matter", "Material particles show wave-like behaviour under certain conditions. Every moving particle has an associated wavelength.")
N.example("Find the de Broglie wavelength of (a) a student of 45 kg running at 8 km/h, (b) a car of 1200 kg moving at 60 km/h.", ["(a) p = 45 × 2.22 = 100 kg m/s. (b) p = 1200 × 16.67 = 20000 kg m/s.", r"\lambda_1=\frac{6.63\times 10^{-34}}{100},\qquad\lambda_2=\frac{6.63\times 10^{-34}}{20000}"], "6.63 × 10^-36 m; 3.32 × 10^-38 m. These are far too small to be measured. So we never see wave effects in daily life.")
N.example("Find the de Broglie wavelength of an electron of kinetic energy 100 eV passing through a hole of diameter 2 Å.", [r"v=\sqrt{\frac{2\times 100\times 1.6\times 10^{-19}}{9.11\times 10^{-31}}}=0.593\times 10^7\;\mathrm{m/s}", "p = mv = 5.40 × 10^-24 kg m/s.", r"\lambda=\frac{6.63\times 10^{-34}}{5.40\times 10^{-24}}"], "1.23 × 10^-10 m = 1.23 Å. It is comparable to the hole, so the wave nature is important.")
N.bullets(["The small value of h decides the scale. Quantum effects appear for objects smaller than about 10^-6 m.", "If λ is much smaller than the slits or obstacles, Newtonian mechanics can be used.", "During <b>interaction</b> with matter the particle nature dominates. During <b>travel</b> through space, when λ is comparable to the size of the opening, the wave nature dominates."])
N.h2("Three ways of electron emission")
N.figure(fig["emission"], 14, "Energy equal to the work function can be given by heat, by an electric field or by light")

N.h1("12. Electron Microscope")
N.para("The resolving power of a microscope is limited by the wavelength used. A shorter wavelength gives a better resolution. Electrons accelerated through several kV have a wavelength much smaller than 1 Å. So an electron microscope resolves several hundred times better than an optical microscope.")
N.bullets(["Electron beams are easily produced and controlled by electric and magnetic fields.", "They can be focused by magnetic lenses, as light is focused by glass lenses.", "They do not penetrate matter as deeply as light or X-rays do.", "Uses: images of viruses, crystals and nanoparticles smaller than 50 nm.", "It was developed by Ernst Ruska and co-workers in Berlin around 1931."])

N.h1("13. Textbook Exercise – Answers")
N.h2("Q1. Multiple choice questions")
N.qa([("(i) Cathode of a photocell that works with visible light", "<b>(D) potassium</b>. φ_0 = 2.3 eV, which is less than the energy of most visible photons."), ("(ii) Polychromatic light: the stopping potential", "<b>(C) depends on the shortest wavelength</b>. It gives the fastest electrons."),
      ("(iii) Same kinetic energy: longest de Broglie wavelength", "<b>(A) electron</b>. λ = h/√(2mE), and its mass is the smallest."), ("(iv) Red and blue sources of equal power", "<b>(C) N_{red} > N_{blue}</b>. A red photon has less energy, so more photons are needed."),
      ("(v) E = pc is valid", "<b>(C) for a photon but not for an electron</b>.")])
N.h2("Q2. Answer in brief")
N.qa([("(i) What is the photoelectric effect?", "Emission of electrons from a metal surface when light of suitable frequency falls on it."), ("(ii) Can microwaves be used?", "No. The energy of a microwave photon is less than about 10^-2 eV. Work functions are a few eV."),
      ("(iii) Is it always possible with red light?", "No. A red photon has only about 1.6 to 2 eV. It works only if φ_0 is smaller than that, as for some special (caesium coated) surfaces."), ("(iv) Which metal in the table needs the highest frequency?", "<b>Gold</b>. Its work function, 5.1 eV, is the largest."),
      ("(v) Wave–particle duality", "Radiation and matter show both wave and particle properties. It applies to all radiation and all moving particles. It is noticeable for microscopic particles.")])
N.h2("Q3 to Q6. Explain")
N.qa([("Q3. Stopping potential depends inversely and linearly on the wavelength.", [r"V_0=\frac{hc}{e}\,\frac{1}{\lambda}-\frac{\phi_0}{e}", "So V_0 against <b>1/λ</b> is a straight line of slope hc/e and intercept –φ_0/e. V_0 decreases when λ increases. It is zero at λ_0 = hc/φ_0."]),
      ("Q4. Intensity increases but KE_{max} does not. Where does the energy go?", "It is not lost. Higher intensity means more photons, not photons of more energy. The additional photons eject additional electrons, so the photocurrent increases. Photons that do not eject electrons heat the metal."),
      ("Q5. De Broglie wavelength of an electron. An electron at rest?", "It is the wavelength λ = h/mv of its matter wave. For an electron at rest p = 0 and λ would be infinite. So no matter wave is associated with it."),
      ("Q6. Importance of the Davisson–Germer experiment", "It gave the first direct proof of the wave nature of electrons. It verified λ = h/p: 0.165 nm measured, 0.167 nm calculated.")])
N.h2("Q7 to Q18. Numerical problems")
N.qa([("Q7. Photon of frequency 5 × 10^14 Hz.", "E = 6.63 × 10^-34 × 5 × 10^14 = 3.31 × 10^-19 J = <b>2.07 eV</b>"),
      ("Q8. Slope of V_0–ν graph = 4.1 × 10^-15 V s.", "h = slope × e = 4.1 × 10^-15 × 1.6 × 10^-19 = <b>6.56 × 10^-34 J s</b>"),
      ("Q9. Tungsten, λ_0 = 2.76 × 10^-5 cm.", ["(a) For λ > λ_0 the photon energy hc/λ is less than φ_0. So no electron comes out.", "(b) φ_0 = hc/λ_0 = 4.50 eV.", "(i) hc/λ = 6.90 eV. KE_{max} = 6.90 – 4.50 = <b>2.40 eV</b>", "(ii) hν = 16.57 eV. KE_{max} = 16.57 – 4.50 = <b>12.07 eV</b>"]),
      ("Q10. V_0 = 0.8 V for 4950 Å; then V_0 = 1.2 V.", "hc/λ = 2.51 eV. φ_0 = 2.51 – 0.8 = <b>1.71 eV</b>. New photon energy = 1.71 + 1.2 = 2.91 eV. λ = hc/E = <b>4270 Å</b>"),
      ("Q11. 4500 Å, φ_0 = 2.0 eV, path of radius 20 cm.", ["hc/λ = 2.76 eV, KE = 0.763 eV = 1.22 × 10^-19 J.", r"B=\frac{mv}{er}=\frac{\sqrt{2m\,KE}}{er}=\frac{4.72\times 10^{-25}}{1.6\times 10^{-19}\times 0.20}=1.47\times 10^{-5}\;\mathrm{T}"]),
      ("Q12. V_0 = 1.95 V at 2536 Å and 0.5 V at 3650 Å.", [r"h=\frac{e(V_1-V_2)}{c(1/\lambda_1-1/\lambda_2)}=\frac{1.6\times 10^{-19}\times 1.45}{3\times 10^8\times 1.204\times 10^6}=6.42\times 10^{-34}\;\mathrm{J\,s}", "φ_0 = hc/λ_1 – eV_1 = 4.75 – 1.95 = <b>2.80 eV</b>. The metal is most likely <b>calcium</b> (2.9 eV).", "ν_0 = φ_0/h = 6.97 × 10^14 Hz and λ_0 = 4300 Å with this value of h. The book uses the standard h = 6.63 × 10^-34 J s here and gets <b>6.76 × 10^14 Hz, 4440 Å</b>."]),
      ("Q13. Electron (a) accelerated through 54 V, (b) of energy 150 eV.", ["(a) λ = <b>0.167 nm</b>. p = h/λ = <b>39.7 × 10^-25 kg m/s</b>. v = p/m = <b>4.36 × 10^6 m/s</b>", "(b) λ = <b>0.100 nm</b>. p = <b>66.1 × 10^-25 kg m/s</b>. v = <b>7.26 × 10^6 m/s</b>"]),
      ("Q14. Electron and proton of the same λ.", "p = h/λ, so the ratio of momenta is <b>1</b>. KE = p^2/2m, so KE_e/KE_p = m_p/m_e = <b>1836</b>"),
      ("Q15. Same λ, one is 4 times as fast. The slower one is an α-particle.", "mv is the same. Mass of the other = m_α/4 = 1 u. It is a <b>proton or a neutron</b>."),
      ("Q16. Proton of λ = 0.08 Å.", "v = h/mλ = 6.63 × 10^-34/(1.67 × 10^-27 × 8 × 10^-12) = <b>4.96 × 10^4 m/s</b>"),
      ("Q17. Neutron of energy 5 × 10^-21 J.", "v = √(2E/m) = <b>2.44 × 10^3 m/s</b>. λ = h/mv = <b>1.62 Å</b>"),
      ("Q18. Ratio λ_e/λ_p at the same (a) speed, (b) energy, (c) momentum.", "(a) m_p/m_e = <b>1836</b>, electron longer. (b) √1836 = <b>42.85</b>, electron longer. (c) <b>1</b>, equal")])

N.h1("14. Quick Revision")
N.tbl([["Topic", "Formula or fact"], ["Photon", "E = hν = hc/λ; p = h/λ; rest mass 0"], ["Photons per second", "N = Pλ/hc"], ["Einstein’s equation", "KE_{max} = hν – φ_0 = h(ν – ν_0) = eV_0"], ["Threshold", "ν_0 = φ_0/h; λ_0 = hc/φ_0"], ["V_0–ν graph", "slope h/e; intercept –φ_0/e"], ["Compton shift", "(h/m_ec)(1 – cos θ)"], ["De Broglie wavelength", "h/mv = h/√(2mE_K) = h/√(2mqV)"], ["Electron", "λ = 1.228/√V nm"], ["Davisson–Germer", "54 V, 50°, 0.165 nm"]], [5.5, 11.5])
N.box("exam", "CET / NEET / JEE corner", ["If ν is doubled, KE_{max} becomes <b>more</b> than double: 2hν – φ_0 = 2KE_{max} + φ_0.", "For a point source the intensity is ∝ 1/d^2. If the distance is doubled, the saturation current becomes one fourth. V_0 does not change.", "h/m_ec = 0.0243 Å is the Compton wavelength of the electron.", "Thermal neutron at temperature T: λ = h/√(3mkT).", "At the same V: λ_p : λ_α = √8 : 1.", "An electron and a photon of the same λ have the same momentum. The photon has the larger energy."])

N.h1("15. Practice MCQs"); N.n = 0
N.mcqs([("The photoelectric effect was discovered by", ["Einstein", "Hertz", "Planck", "Millikan"], "b"),
        ("The maximum KE of photoelectrons depends on", ["intensity", "frequency", "time of exposure", "area"], "b"),
        ("The slope of the V_0 against ν graph is", ["h", "e/h", "h/e", "φ_0/e"], "c"),
        ("The rest mass of a photon is", ["zero", "h/λ", "9.1 × 10^-31 kg", "infinite"], "a"),
        ("If the intensity is doubled, the saturation current", ["is halved", "is doubled", "is unchanged", "becomes 4 times"], "b"),
        ("The momentum of a photon of wavelength λ is", ["hλ", "h/λ", "λ/h", "hc/λ"], "b"),
        ("The de Broglie wavelength of an electron accelerated by 100 V is about", ["12.28 Å", "1.228 Å", "0.123 Å", "122.8 Å"], "b"),
        ("Davisson and Germer used a crystal of", ["graphite", "nickel", "copper", "sodium"], "b"),
        ("The Compton shift is zero at θ =", ["0°", "90°", "180°", "45°"], "a"),
        ("If the KE of a particle becomes 4 times, its de Broglie wavelength becomes", ["double", "4 times", "half", "one fourth"], "c"),
        ("The photoelectric effect supports the", ["wave nature", "particle nature", "transverse nature", "none of these"], "b"),
        ("A metal has φ_0 = 3.1 eV. Its threshold wavelength is about", ["2000 Å", "3000 Å", "4000 Å", "6000 Å"], "c")])
N.answer_key()
finish(N, "P12_Ch14_Dual_Nature_of_Radiation_and_Matter", "Dual Nature of Radiation and Matter – Notes", ["quanta", "Photoelectric effect", "photosensitive", "photoelectrons", "Photo-emissive", "Photo-voltaic", "emitter", "collector", "accelerating potential", "retarding potential", "Threshold frequency", "No time lag", "Saturation current", "Stopping potential", "Work function", "electron volt", "Ionization energy", "wave theory", "Photon", "Planck’s constant", "photoelectric equation", "Millikan", "Compton shift", "momentum", "Wave–particle duality", "Photocell", "Burglar alarm", "De Broglie", "matter wave", "Davisson and Germer", "nickel crystal", "G. P. Thomson", "diffraction tube", "graphite", "field emission" if 0 else "electric field", "Electron Microscope", "resolving power"])
