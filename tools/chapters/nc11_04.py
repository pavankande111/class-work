"""Gurukul NOTES – Chemistry XI, Ch 4 Structure of Atom."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nc11_04_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
close = lambda a, b, r=3e-3: abs(a - b) <= r * abs(b)
h, c, RJ, RH = 6.626e-34, 3e8, 2.18e-18, 109677
assert close(c / 400e-9, 7.5e14) and close(c / 750e-9, 4.0e14)
assert close(RJ / (h * 3e10), RH, 1e-3)                                    # Bohr gives Rydberg constant
assert close(52.9 * 1 / 2, 26.45) and close(-RJ * 4, -8.72e-18) and close(-RJ / 4, -0.545e-18)
nu = RH * (1 / 4 - 1 / 25); assert close(nu, 23032.17, 1e-6) and close(1e7 / nu, 434, 2e-3)
assert (3 * 35 + 37) / 4 == 35.5 and 40 - 18 == 22 and [40 - n for n in (22, 21, 20)] == [18, 19, 20]
assert sum(2 * l + 1 for l in range(4)) == 16 and 2 * 3 ** 2 == 18 and 1.67262e-27 / 9.10938e-31 > 1836
iso = {"C-14": (6, 14), "Pb-208": (82, 208), "Cl-35": (17, 35), "U-238": (92, 238), "O-18": (8, 18), "Ra-223": (88, 223)}
assert [a - z for z, a in iso.values()] == [8, 126, 18, 146, 10, 135]
order = sorted([(n, l) for n in range(1, 8) for l in range(min(n, 4))], key=lambda t: (t[0] + t[1], t[0]))
names = [f"{n}{'spdf'[l]}" for n, l in order][:16]
assert names == ["1s", "2s", "2p", "3s", "3p", "4s", "3d", "4p", "5s", "4d", "5p", "6s", "4f", "5d", "6p", "7s"]

N = Notes("CHEMISTRY", "Ch4", class_label="11")
N.title("Chapter 4 : Structure of Atom", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Discovery of electron, proton, neutron; atomic number, mass number; isotopes, isobars, isotones",
      "Rutherford model and its drawbacks; electromagnetic radiation, Planck’s quantum theory, photons",
      "Line spectrum of hydrogen, Rydberg equation; Bohr’s model – postulates, radius, energy, explanation of spectrum, limitations",
      "de Broglie relation, Heisenberg uncertainty principle; quantum mechanical model, Schrödinger equation",
      "Quantum numbers, shapes of s, p, d orbitals, energies, aufbau, Pauli, Hund; electronic configuration, Cr and Cu"])

N.h1("1. Subatomic Particles")
N.para("Dalton’s hard-sphere atom explained the laws of chemical combination but not, for example, why glass or ebonite rubbed with silk or fur becomes charged. Discovery of subatomic particles in the late 19th – early 20th century ended the idea of an indivisible atom. <b>Protons and neutrons</b> are in the nucleus (together called <b>nucleons</b>); <b>electrons</b> are in the extranuclear part.", after=2)
N.table([["Particle", "Symbol", "Charge (C)", "Relative charge", "Mass (kg)", "Mass (u)", "≈ u"],
         ["Electron", "e⁻", "−1.6022 × 10⁻¹⁹", "−1", "9.10938 × 10⁻³¹", "0.00054", "0"],
         ["Proton", "p", "+1.6022 × 10⁻¹⁹", "+1", "1.6726 × 10⁻²⁷", "1.00727", "1"],
         ["Neutron", "n", "0", "0", "1.67493 × 10⁻²⁷", "1.00867", "1"]], widths=[2.2, 1.6, 3.2, 2.3, 3.2, 2.0, 1.2])
N.shade_header()
N.h2("4.1.1 Discovery of electron – J. J. Thomson (1897)")
N.para("In a <b>cathode ray tube</b> (gas at very low pressure, high voltage), rays travel from cathode to anode and make a fluorescent screen glow. Thomson showed they are a stream of very small <b>negatively charged particles</b>, <b>1837 times lighter than a hydrogen atom</b> and present in <b>all</b> atoms (same rays whatever the gas or cathode metal) – named <b>electrons</b>.", after=2)
N.figure(fig["crt"], 15.0, "Cathode ray tube experiment (textbook fig. 4.1)")
N.h2("4.1.2 Discovery of proton – Rutherford")
N.para("In <b>1911</b> Rutherford bombarded a thin gold foil with α-particles. Most passed straight, some were deflected and <b>a few bounced back</b>. He inferred a <b>massive, positively charged nucleus</b> occupying a tiny volume, the rest of the atom being largely empty.", after=2)
N.figure(fig["rutherford"], 16.0, "Rutherford’s α-particle scattering experiment (textbook fig. 4.2)")
N.para("In <b>1919</b> he found fast α-particles transmute nitrogen into oxygen with release of hydrogen: <b>¹⁴₇N + ⁴₂α → ¹⁷₈O + ¹₁H</b>. Since hydrogen was emitted from every element transmuted, the hydrogen nucleus must be present in all nuclei – it was renamed <b>proton</b>.", after=2)
N.h2("4.1.3 Discovery of neutron – Chadwick (1932)")
N.para("Rutherford (<b>1920</b>) predicted a neutral massive particle to account for the gap between atomic number and atomic mass. In <b>1932 James Chadwick</b> bombarded beryllium with α-particles; the unknown neutral radiation knocked protons out of paraffin. From the protons’ velocity he found the mass of the neutral particle ≈ mass of proton – the <b>neutron</b>.", after=2)
N.figure(fig["neutron"], 15.0, "Discovery of neutron (textbook fig. 4.3)")

N.h1("2. Atomic Number, Mass Number, Isotopes")
N.box("def", "Definitions", ["<b>Atomic number Z</b> = number of protons (= number of electrons in a neutral atom). Nuclear charge = +Ze; electronic charge = −Ze. Z is the chemical identity of an element.",
      "<b>Mass number A</b> = number of nucleons = Z + N, so <b>N = A − Z</b>. Mass of atom is concentrated in nucleus; approximate atomic mass in daltons = A.",
      "Notation: <sup>A</sup><sub>Z</sub>X. An atom/nucleus with a unique composition is a <b>nuclide</b>."])
N.example("Problem 4.1 – ⁴⁰₁₈Ar", ["p = e = Z = 18; N = A − Z = 40 − 18 = 22."], "18 p, 18 e, 22 n")
N.table([["Term", "Same", "Different", "Example", "Chemical properties"], ["Isotopes", "Z (protons)", "N, A", "¹²C, ¹³C, ¹⁴C", "similar – same place in periodic table"],
         ["Isobars", "A", "Z, N", "¹⁴₆C, ¹⁴₇N", "different elements, different properties"], ["Isotones", "N (neutrons)", "Z, A", "¹¹₅B, ¹²₆C (N = 6)", "different"],
         ["Isoelectronic", "number of electrons", "Z", "Ne, Na⁺, O²⁻ (10 e)", "different"]], widths=[2.6, 3.0, 2.4, 3.6, 5.4])
N.shade_header()
N.table([["Carbon isotope", "Z", "A", "N", "Abundance", "Stability"], ["¹²C", "6", "12", "6", "98.9 %", "stable"], ["¹³C", "6", "13", "7", "1.1 %", "stable"], ["¹⁴C", "6", "14", "8", "< 0.00017 %", "radioactive"]], widths=[3, 1.5, 1.5, 1.5, 3.5, 3])
N.shade_header()
N.bullets(["Some elements occur as a single nuclide (¹⁹₉F); most are mixtures of isotopes with definite natural abundance.",
           "Problem 4.2: Cl-35 : Cl-37 = 3 : 1 → average = (3 × 35 + 1 × 37)/4 = 35.5 u.", "Problem 4.3: A = 40, N = 22, 21, 20 → Z = 18, 19, 20 → ⁴⁰₁₈Q, ⁴⁰₁₉R, ⁴⁰₂₀T (isobars)."])

N.h1("3. Drawbacks of Rutherford’s Model")
N.numbered(["<b>Instability:</b> like a mini solar system, electrons must revolve (a stationary electron would fall into the nucleus). Circular motion is accelerated motion; by <b>Maxwell’s electromagnetic theory</b> an accelerated charge radiates energy, so the orbit would shrink and the electron would <b>spiral into the nucleus</b>. Real atoms are stable.",
            "It does <b>not describe the distribution and energies of electrons</b> around the nucleus."])
N.para("Bohr removed these drawbacks using two results: (1) <b>wave–particle duality of electromagnetic radiation</b> and (2) <b>line emission spectrum of hydrogen</b>.", after=2)

N.h1("4. Electromagnetic Radiation – Wave and Particle")
N.para("Diffraction and interference are explained by the <b>wave</b> nature of light; black-body radiation and the photoelectric effect need the <b>particle</b> nature. Hence light has <b>dual behaviour</b>: it propagates as a wave and interacts with matter as particles (<b>photons</b>).", after=2)
N.figure(fig["wave"], 13.5, "Electromagnetic wave (textbook fig. 4.4)")
N.table([["Parameter", "Meaning", "Unit"], ["Wavelength λ", "distance between two consecutive crests or troughs", "m (nm, pm)"], ["Frequency ν", "number of waves passing a point per second", "Hz = s⁻¹"],
         ["Wavenumber ν̄", "number of wavelengths per unit length, ν̄ = 1/λ", "m⁻¹ (cm⁻¹ common)"], ["Amplitude", "height of crest; amplitude² = intensity", "—"],
         ["Velocity c", "same for all EM radiation in vacuum: 3.0 × 10⁸ m s⁻¹ (2.997925 × 10⁸)", "m s⁻¹"]], widths=[3, 10, 4])
N.shade_header()
N.eqn(r"$c=\nu\lambda \qquad \bar{\nu}=\dfrac{1}{\lambda}=\dfrac{\nu}{c} \qquad E=h\nu=\dfrac{hc}{\lambda}$", fs=15)
N.figure(fig["spectrum_em"], 15.5, "Electromagnetic spectrum")
N.box("def", "Planck’s quantum theory (1900) and Einstein (1905)", ["Energy of radiation depends on <b>frequency, not amplitude</b>. The smallest packet of energy emitted or absorbed is a <b>quantum</b>: <b>E = hν</b>, h = Planck’s constant = <b>6.626 × 10⁻³⁴ J s</b>.",
      "Einstein explained the <b>photoelectric effect</b> by treating radiation as a stream of <b>photons</b> of energy hν; a photon has zero rest mass."])
N.example("Problem 4.4 / 4.5 – visible light 400 nm (violet) and 750 nm (red)", ["ν = c/λ = 3 × 10⁸ / 400 × 10⁻⁹ = 7.50 × 10¹⁴ Hz; 3 × 10⁸ / 750 × 10⁻⁹ = 4.00 × 10¹⁴ Hz.",
          "E = hν: shorter λ → higher ν → higher energy, so the 400 nm (blue/violet) light is more energetic."])

N.h1("5. Line Emission Spectrum of Hydrogen")
N.para("Atoms that absorb energy (light or heat) become <b>excited</b>; when they give it back as radiation it is <b>emission</b>, and the recorded radiation is the <b>emission spectrum</b>. When electric discharge is passed through hydrogen gas, the spectrum is <b>not continuous</b> but a set of sharp <b>lines</b> in groups (series). Fluorescent tubes, sodium vapour lamps, neon signs and halogen lamps are examples of atomic emission. Hydrogen has the <b>simplest</b> spectrum.", after=2)
N.figure(fig["hlines"], 16.0, "Balmer lines of hydrogen in the visible region (see textbook fig. 4.5)")
N.para("<b>Balmer (1885)</b> fitted the visible lines; <b>Rydberg</b> gave a general equation for all five series:", after=2)
N.eqn(r"$\bar{\nu}=109677\left(\dfrac{1}{n_1^2}-\dfrac{1}{n_2^2}\right)\ cm^{-1},\qquad n_2=n_1+1,\ n_1+2,\ \ldots$", fs=15)
N.table([["Series", "n₁", "n₂", "Region"], ["Lyman", "1", "2, 3, …", "Ultraviolet"], ["Balmer", "2", "3, 4, …", "Visible"], ["Paschen", "3", "4, 5, …", "Infrared"],
         ["Brackett", "4", "5, 6, …", "Infrared"], ["Pfund", "5", "6, 7, …", "Infrared"]], widths=[4, 2, 4, 5])
N.shade_header()
N.para("109 677 cm⁻¹ is the <b>Rydberg constant for hydrogen, R<sub>H</sub></b>.", after=2)

N.h1("6. Bohr’s Model of the Hydrogen Atom (1913)")
N.figure(fig["bohr"], 15.0, "Bohr model – postulates and results")
N.h2("Postulates")
N.numbered(["The electron moves round the nucleus in one of many <b>circular paths of fixed radius and energy</b> – <b>orbits / stationary states / allowed energy states</b>, arranged concentrically in increasing order of energy.",
            "Energy of an electron in an orbit <b>does not change with time</b>. It moves to a higher state only when it absorbs the required energy and emits energy when it falls to a lower state; the change is not continuous.",
            "<b>Bohr’s frequency rule:</b> radiation absorbed/emitted in a transition between states differing by ΔE has ν = ΔE/h = (E₂ − E₁)/h.",
            "<b>Angular momentum is quantised:</b> mvr = n h/2π (n = 1, 2, 3 …) – only those orbits are allowed."])
N.box("remember", "Angular momentum", ["Angular momentum = I ω, with I = mr² and ω = v/r, so angular momentum = mr² × v/r = <b>mvr</b>."])
N.h2("Results of Bohr theory")
N.eqn(r"$r_n=\dfrac{52.9\,n^2}{Z}\ pm \qquad E_n=-2.18\times10^{-18}\left(\dfrac{Z^2}{n^2}\right)\ J$", fs=15)
N.bullets(["n = 1, 2, 3 … are <b>principal quantum numbers</b>. Bohr radius a₀ = <b>52.9 pm</b> (n = 1, H).", "R<sub>H</sub> in joules = 2.18 × 10⁻¹⁸ J. E₁(H) = −2.18 × 10⁻¹⁸ J (ground state); E₂ = −0.545 × 10⁻¹⁸ J.",
           "Applies to H and <b>hydrogen-like species</b> with one electron: He⁺, Li²⁺, Be³⁺. As Z increases energy becomes more negative and radius smaller.",
           "Velocity of electron increases with Z and decreases with n."])
N.box("def", "Why is the energy negative?", ["A free electron at rest at infinite distance (n = ∞) feels no attraction and is given <b>E = 0</b>. A bound electron has <b>lower</b> energy than this, so its energy is negative. Smaller n → closer to nucleus → larger negative energy. The negative sign reflects <b>attraction</b> between electron and nucleus."])
N.example("Problem 4.6 – electrons in ²₁H, ²He, He⁺", ["²₁H: 1 e; He: 2 e; He⁺: 2 − 1 = 1 e.", "Hydrogen-like (one electron): ²₁H and He⁺."])
N.example("Problem 4.7 – first orbit of He⁺ (Z = 2, n = 1)", ["r₁ = 52.9 × 1²/2 = 26.45 pm.", "E₁ = −2.18 × 10⁻¹⁸ × 2²/1² = −8.72 × 10⁻¹⁸ J."], "26.45 pm; −8.72 × 10⁻¹⁸ J")
N.derivation("Explaining the hydrogen spectrum (derivation of Rydberg equation)", ["Electron falls from outer orbit nᵢ to inner orbit n_f: ΔE = Eᵢ − E_f.",
      ("eq", r"$\Delta E=\left(-\dfrac{R_H}{n_i^2}\right)-\left(-\dfrac{R_H}{n_f^2}\right)=R_H\left(\dfrac{1}{n_f^2}-\dfrac{1}{n_i^2}\right)=2.18\times10^{-18}\left(\dfrac{1}{n_f^2}-\dfrac{1}{n_i^2}\right)J$"),
      "Using ΔE = hν and ν̄ = ν/c:", ("eq", r"$\bar{\nu}=\dfrac{\Delta E}{hc}=\dfrac{2.18\times10^{-18}}{6.626\times10^{-34}\times3\times10^{10}}\left(\dfrac{1}{n_f^2}-\dfrac{1}{n_i^2}\right)=109677\left(\dfrac{1}{n_f^2}-\dfrac{1}{n_i^2}\right)cm^{-1}$"),
      "This is exactly Rydberg’s equation with n₁ = n_f and n₂ = nᵢ. Bohr thus gives physical meaning to the integers: they are the quantum numbers of the final and initial orbits."])
N.figure(fig["levels"], 15.5, "Electronic transitions giving the five spectral series (textbook fig. 4.6)")
N.para("Lyman series: electrons fall to n = 1 from n = 2, 3, 4 …; Balmer: to n = 2 from 3, 4, …; and so on. Ionisation enthalpy of hydrogen = 1312 kJ mol⁻¹ (n = 1 → ∞).", after=2)
N.example("Problem 4.8 – λ of photon for n = 5 → n = 2 in H", ["ν̄ = 109677 (1/2² − 1/5²) = 109677 × 21/100 = 23032.17 cm⁻¹.", "λ = 1/ν̄ = 4.34 × 10⁻⁵ cm = 434 nm (violet-blue Balmer line)."], "434 nm")
N.h2("Limitations of the Bohr model")
N.numbered(["Fails to explain the <b>finer details</b> of the hydrogen spectrum seen with sophisticated spectroscopes.", "Cannot explain spectra of atoms <b>other than hydrogen</b> (multi-electron atoms).",
            "Cannot explain splitting of lines in a magnetic field (<b>Zeeman effect</b>) or electric field (<b>Stark effect</b>).", "Cannot explain the ability of atoms to form molecules by <b>chemical bonds</b>."])

N.h1("7. Towards Quantum Mechanics")
N.h2("de Broglie’s dual behaviour of matter (1924)")
N.para("Matter, like radiation, should show both <b>particle</b> (momentum p) and <b>wave</b> (wavelength λ) properties. Confirmed by <b>electron diffraction</b> experiments.", after=2)
N.eqn(r"$\lambda=\dfrac{h}{mv}=\dfrac{h}{p}$", fs=16)
N.h2("Heisenberg uncertainty principle (1927)")
N.box("def", "Statement", ["“It is impossible to determine simultaneously the exact position and exact momentum (or velocity) of an electron.” If one is known with high certainty, the other is highly uncertain."])
N.eqn(r"$\Delta x\cdot\Delta p_x\geq\dfrac{h}{4\pi}\qquad \Delta x\cdot\Delta v_x\geq\dfrac{h}{4\pi m}$", fs=15)
N.para("<b>Why Bohr failed:</b> Bohr treated the electron as a particle on a well-defined circular path with exactly known position and momentum – ruled out by Heisenberg. For an electron of given energy we can speak only of the <b>probability</b> of finding it at a point.", after=2)
N.h2("Quantum mechanical model (1926)")
N.para("Developed by <b>Werner Heisenberg</b> (uncertainty) and <b>Erwin Schrödinger</b> (wave motion). The Schrödinger wave equation includes wave–particle duality:", after=2)
N.eqn(r"$\hat{H}\psi=E\psi$", fs=16)
N.bullets(["Ĥ = Hamiltonian operator, ψ = <b>wave function</b>, E = total energy. Solution gives allowed E and ψ.", "Solving for hydrogen gives three quantum numbers n, l, m<sub>l</sub> naturally; the fourth, spin m<sub>s</sub>, was proposed by <b>Uhlenbeck and Goudsmit (1925)</b> to explain line splitting.",
           "ψ itself has no physical meaning; <b>ψ²</b> at a point is proportional to the <b>probability of finding the electron</b> there (Max Born: probability density).",
           "An <b>atomic orbital</b> is a wave function ψ for an electron; orbitals differ in size, shape and orientation. Each orbital: n, l, m<sub>l</sub>; each electron: n, l, m<sub>l</sub>, m<sub>s</sub>."])
N.box("exam", "Orbit vs orbital (frequently asked)", ["<b>Orbit</b> (Bohr): definite circular path, planar, contradicts uncertainty principle, holds 2n² electrons.",
      "<b>Orbital</b> (QM): 3-D region of high probability (ψ²), has shape, max 2 electrons, consistent with uncertainty principle."])

N.h1("8. Quantum Numbers")
N.table([["Quantum number", "Symbol / values", "Tells", "Notes"],
         ["Principal", "n = 1, 2, 3 …", "shell (K, L, M, N); size and energy", "orbitals in shell = n²; electrons = 2n²"],
         ["Azimuthal (subsidiary)", "l = 0 … (n − 1)", "subshell and SHAPE (s, p, d, f for l = 0, 1, 2, 3)", "subshells in shell = n"],
         ["Magnetic", "mₗ = −l … 0 … +l", "ORIENTATION of orbital", "(2l + 1) orbitals in a subshell"],
         ["Spin", "mₛ = +½ or −½", "spin state ↑ / ↓", "two spins of electron about its axis"]], widths=[3.4, 3.6, 5.5, 4.5])
N.shade_header()
N.bullets(["Increasing n: distance from nucleus, size and energy increase (energy becomes less negative). In H-like species energy depends on n only; in multi-electron atoms on <b>n and l</b>.",
           "Significance of l (Ex. 6N): fixes the subshell, the shape of the orbital, the number of subshells in a shell and (with n) the energy in multi-electron atoms."])
N.table([["Shell", "n", "Subshells (l)", "Orbitals 2l + 1", "Total n²", "Max e⁻ 2n²"], ["K", "1", "1s (0)", "1", "1", "2"], ["L", "2", "2s (0), 2p (1)", "1 + 3", "4", "8"],
         ["M", "3", "3s, 3p, 3d", "1 + 3 + 5", "9", "18"], ["N", "4", "4s, 4p, 4d, 4f", "1 + 3 + 5 + 7", "16", "32"]], widths=[1.8, 1.2, 4.2, 3.6, 2.4, 2.8])
N.shade_header()
N.example("Problem 4.9 – orbitals in N shell", ["n = 4 → n² = 16 orbitals in 4 subshells: 4s (1), 4p (3), 4d (5), 4f (7)."], "16")
N.example("Problem 4.10 – quantum numbers of two 4s electrons", ["n = 4, l = 0, mₗ = 0; spins opposite.", "Electron 1: (4, 0, 0, +½); electron 2: (4, 0, 0, −½)."])

N.h1("9. Shapes of Atomic Orbitals")
N.para("ψ² diagrams look like clouds (<b>probability density plots</b>). A <b>boundary surface diagram</b> encloses the region where the probability of finding the electron is about <b>90 %</b> (100 % would need infinity, since ψ² is never zero at a finite distance). A <b>node</b> is a region of nearly zero probability where ψ changes sign.", after=2)
N.figure(fig["sorb"], 16.0, "Shapes of 1s and 2s orbitals (textbook fig. 4.7)")
N.bullets(["<b>s orbitals:</b> spherical; size increases with n; 2s has one spherical node.", "<b>p orbitals:</b> dumb-bell, two lobes on either side of a <b>nodal plane</b> through the nucleus; three orbitals pₓ, p_y, p_z along the axes, same size and energy; size and energy increase with n."])
N.figure(fig["porb"], 14.5, "Shapes of 2p orbitals (textbook fig. 4.8)")
N.para("<b>d orbitals:</b> five orbitals d<sub>xy</sub>, d<sub>yz</sub>, d<sub>xz</sub> (lobes between axes), d<sub>x²−y²</sub> (lobes on x and y axes) and d<sub>z²</sub> (two lobes on z axis with a ring). Though shapes differ, all five are <b>equivalent in energy</b>. 4d, 5d… have similar shapes but are larger (more diffused).", after=2)
N.figure(fig["dorb"], 16.0, "Shapes of 3d orbitals (textbook fig. 4.9)")

N.h1("10. Energies of Orbitals and Filling of Electrons")
N.bullets(["<b>Hydrogen / H-like:</b> energy depends only on n: 1s < 2s = 2p < 3s = 3p = 3d < 4s = 4p = 4d = 4f. Orbitals of equal energy are <b>degenerate</b>.",
           "<b>Multi-electron atoms:</b> electron–electron repulsion makes energy depend on n and l – the <b>(n + l) rule</b>: lower (n + l) → lower energy; equal (n + l) → lower n first."])
N.table([["Orbital", "n", "l", "n + l"], ["1s", "1", "0", "1"], ["2s", "2", "0", "2"], ["2p / 3s", "2 / 3", "1 / 0", "3 / 3 → 2p first"], ["3p / 4s", "3 / 4", "1 / 0", "4 / 4 → 3p first"], ["3d / 4p", "3 / 4", "2 / 1", "5 / 5 → 3d first"], ["4s vs 3d", "4 / 3", "0 / 2", "4 < 5 → 4s before 3d"]], widths=[4, 3, 3, 7])
N.shade_header()
N.figure(fig["aufbau"], 12.0, "Increasing order of orbital energy (textbook fig. 4.10)")
N.box("def", "Rules for filling electrons", ["<b>Aufbau principle</b> (German ‘building up’): electrons fill orbitals in increasing order of energy – 1s < 2s < 2p < 3s < 3p < 4s < 3d < 4p < 5s < 4d < 5p < 6s < 4f < 5d < 6p < 7s.",
      "<b>Pauli exclusion principle (1926):</b> no two electrons in an atom can have the same set of four quantum numbers; an orbital holds at most <b>two electrons with opposite spins</b> (an electron pair). Hence a shell holds 2n².",
      "<b>Hund’s rule of maximum multiplicity:</b> pairing in orbitals of the same subshell does not occur until each orbital of that subshell has one electron."])
N.figure(fig["hund"], 15.5, "Pauli and Hund rules; extra stability of half- and fully-filled d subshells")
N.para("Half-filled and fully filled sets of degenerate orbitals have <b>extra stability</b> (symmetry and exchange energy). Oxygen is written 1s² 2s² 2pₓ² 2p_y¹ 2p_z¹, not 1s² 2s² 2pₓ² 2p_y² 2p_z⁰, by Hund’s rule (Ex. 6P).", after=2)

N.h1("11. Electronic Configuration")
N.para("Distribution of electrons in orbitals. Two representations: <b>orbital notation</b> nsᵃnpᵇndᶜ … and <b>orbital diagram</b> (boxes with arrows, which accounts for all four quantum numbers). <b>Condensed notation</b>: write the preceding noble gas in brackets as the core, e.g. K = 1s²2s²2p⁶3s²3p⁶4s¹ = <b>[Ar] 4s¹</b>.", after=2)
N.table([["Z", "El.", "Config.", "Z", "El.", "Config.", "Z", "El.", "Config."],
         ["1", "H", "1s¹", "11", "Na", "[Ne]3s¹", "21", "Sc", "[Ar]4s²3d¹"], ["2", "He", "1s²", "12", "Mg", "[Ne]3s²", "22", "Ti", "[Ar]4s²3d²"],
         ["3", "Li", "[He]2s¹", "13", "Al", "[Ne]3s²3p¹", "23", "V", "[Ar]4s²3d³"], ["4", "Be", "[He]2s²", "14", "Si", "[Ne]3s²3p²", "24", "Cr", "[Ar]4s¹3d⁵ *"],
         ["5", "B", "[He]2s²2p¹", "15", "P", "[Ne]3s²3p³", "25", "Mn", "[Ar]4s²3d⁵"], ["6", "C", "[He]2s²2p²", "16", "S", "[Ne]3s²3p⁴", "26", "Fe", "[Ar]4s²3d⁶"],
         ["7", "N", "[He]2s²2p³", "17", "Cl", "[Ne]3s²3p⁵", "27", "Co", "[Ar]4s²3d⁷"], ["8", "O", "[He]2s²2p⁴", "18", "Ar", "[Ne]3s²3p⁶", "28", "Ni", "[Ar]4s²3d⁸"],
         ["9", "F", "[He]2s²2p⁵", "19", "K", "[Ar]4s¹", "29", "Cu", "[Ar]4s¹3d¹⁰ *"], ["10", "Ne", "[He]2s²2p⁶", "20", "Ca", "[Ar]4s²", "30", "Zn", "[Ar]4s²3d¹⁰"]],
        widths=[1.0, 1.1, 3.6, 1.0, 1.1, 3.0, 1.0, 1.1, 3.6])
N.shade_header()
N.box("remember", "Anomalous Cr and Cu (Ex. 6I)", ["Cr (24): expected [Ar]4s²3d⁴; actual <b>[Ar]4s¹3d⁵</b> – one 4s electron enters 3d so both 4s and 3d become half-filled (extra stability).",
      "Cu (29): expected [Ar]4s²3d⁹; actual <b>[Ar]4s¹3d¹⁰</b> – 3d becomes completely filled, 4s half-filled.",
      "* The textbook table prints Cr as [Ar]4s²3d⁵ in the condensed column – a misprint; the full column and text give 4s¹3d⁵."])
N.box("def", "Isoelectronic species", ["Atoms/ions with the <b>same number of electrons</b> and hence the same configuration. K → K⁺ + e⁻ (19 → 18 e): K⁺, Ar, Ca²⁺, Cl⁻ all have 1s²2s²2p⁶3s²3p⁶.",
      "Problem 4.12: isoelectronic with Ne (10 e): O²⁻ (8 + 2) and Na⁺ (11 − 1): 1s²2s²2p⁶."])

N.h1("Exercise – Short Answers")
N.para("<b>Q1:</b> A–b (decreasing)  B–a  C–b  D–a  E–b.  <b>Q2:</b> a–iv, b–i, c–ii, d–iii.", after=2)
N.table([["Q3 isotope", "A", "p", "n", "e"], ["Carbon-14", "14", "6", "8", "6"], ["Lead-208", "208", "82", "126", "82"], ["Chlorine-35", "35", "17", "18", "17"],
         ["Uranium-238", "238", "92", "146", "92"], ["Oxygen-18", "18", "8", "10", "8"], ["Radium-223", "223", "88", "135", "88"]], widths=[5, 3, 3, 3, 3])
N.shade_header()
N.para("<b>Q4:</b> a–iv (22), b–iii (8), c–ii (21), d–i (7).  <b>Q5:</b> A ¹¹₅X (boron); B hydrogen; C see Sec 7; D n, l, mₗ, mₛ; E Ne, O²⁻, Na⁺ (or Ar, Cl⁻, K⁺ – book’s ‘Cl²⁻’ should be Cl⁻).", after=2)
N.table([["Q6", "Answer"], ["A, B", "see table in Sec 2; electronic configuration = distribution of electrons in orbitals"], ["C, D, H", "Pauli, Hund, aufbau – Sec 10"], ["E", "Sec 3"], ["F, G", "Sec 6"], ["I", "Cr and Cu box"],
         ["J (quantum nos.)", "a. 2p  b. 4d  c. 3d"], ["K", "Fe [Ar]3d⁶4s²; Fe²⁺ [Ar]3d⁶; Fe³⁺ [Ar]3d⁵ (4s electrons removed first)"],
         ["L", "Li [He]2s¹; C [He]2s²2p²; O [He]2s²2p⁴; Si [Ne]3s²3p²; Cl [Ne]3s²3p⁵; Ca [Ar]4s²"], ["M", "Fig. 7 and 8"],
         ["O", "n = 3: l = 0, 1, 2; mₗ = 0; −1, 0, +1; −2 … +2"], ["P", "Hund’s rule – Sec 10"], ["Q", "Sec 8"],
         ["R", "M shell (n = 3): 3 subshells 3s, 3p, 3d; 1 + 3 + 5 = 9 orbitals; 2 × 9 = 18 electrons (2, 6, 10)"],
         ["S", "Si 3p² → 2 unpaired; Cr 4s¹3d⁵ → 6 unpaired"], ["T", "29 protons (Cu, A = 64); [Ar]3d¹⁰4s¹"]], widths=[3, 14])
N.shade_header()

N.h1("Quick Revision")
N.table([["Item", "Key fact"], ["Electron", "Thomson 1897"], ["Nucleus", "Rutherford 1911"], ["Proton named", "1919, N → O transmutation"], ["Neutron", "Chadwick 1932 (predicted 1920)"],
         ["Planck", "1900, E = hν, h = 6.626 × 10⁻³⁴ J s"], ["Einstein", "1905 photoelectric effect"], ["Balmer", "1885"], ["Bohr", "1913; r = 52.9 n²/Z pm; E = −2.18 × 10⁻¹⁸ Z²/n² J"],
         ["de Broglie", "1924, λ = h/mv"], ["Uhlenbeck & Goudsmit", "1925 spin"], ["Schrödinger / QM", "1926, Ĥψ = Eψ"], ["Heisenberg", "1927, ΔxΔp ≥ h/4π"], ["Pauli", "1926"]], widths=[6, 11])
N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Number of neutrons in ³⁵₁₇Cl", ["17", "18", "35", "52"], "b"), ("Isotones have the same", ["Z", "A", "N", "electrons"], "c"), ("Balmer series lies in", ["UV", "visible", "IR", "microwave"], "b"),
        ("Radius of 2nd orbit of H", ["52.9 pm", "105.8 pm", "211.6 pm", "26.45 pm"], "c"), ("Energy of electron in H first orbit", ["−2.18 × 10⁻¹⁸ J", "+2.18 × 10⁻¹⁸ J", "0", "−13.6 J"], "a"),
        ("Number of orbitals in n = 3", ["3", "6", "9", "18"], "c"), ("Shape of orbital is given by", ["n", "l", "mₗ", "mₛ"], "b"), ("Which orbital fills first?", ["3d", "4s", "4p", "5s"], "b"),
        ("Unpaired electrons in Cr", ["4", "5", "6", "3"], "c"), ("de Broglie wavelength is", ["h/mv", "mv/h", "hν", "h/4π"], "a"), ("Zeeman effect is splitting of lines in", ["electric field", "magnetic field", "gravity", "vacuum"], "b"),
        ("Isoelectronic with Ne", ["Na", "Mg²⁺", "Cl⁻", "K⁺"], "b")])
N.answer_key()
N.coverage(["nucleons", "Thomson", "1897", "1837", "cathode ray", "1911", "gold foil", "1919", "proton", "1920", "1932", "Chadwick", "paraffin", "beryllium", "Atomic number", "Mass number",
    "nuclide", "Isotopes", "Isobars", "Isotones", "Maxwell", "spiral", "dual behaviour", "photons", "Wavelength", "Frequency", "Wavenumber", "Amplitude", "3.0 × 10⁸", "quantum", "6.626",
    "photoelectric", "excited", "emission spectrum", "Balmer", "Rydberg", "Lyman", "Paschen", "Brackett", "Pfund", "stationary states", "frequency rule", "mvr", "52.9", "2.18", "hydrogen-like",
    "Zeeman", "Stark", "de Broglie", "Heisenberg", "uncertainty", "Schrödinger", "Hamiltonian", "wave function", "Uhlenbeck", "Goudsmit", "Max Born", "Principal", "Azimuthal", "Magnetic", "Spin",
    "boundary surface", "node", "nodal plane", "degenerate", "(n + l) rule", "Aufbau", "Pauli exclusion principle", "Hund’s rule", "half-filled", "Condensed notation", "Isoelectronic"])
out = os.path.join(ROOT, "NOTES", "C11_Ch04_Structure_of_Atom", "C11_Ch04_Structure_of_Atom_Notes.docx")
print(N.save(out, "Structure of Atom – Notes"))
