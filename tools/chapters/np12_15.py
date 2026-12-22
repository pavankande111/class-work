"""Gurukul NOTES – Physics XII, Ch 15 Structure of Atoms and Nuclei."""
import tempfile, math
from pn import *
import np12_15_figs as F
T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- verification ----------------
near = lambda a, b, r=0.005: abs(a - b) <= r * abs(b)
pi, ln = math.pi, math.log; h, e, me, e0, c, u = 6.626e-34, 1.602e-19, 9.109e-31, 8.854e-12, 2.998e8, 931.5
mp, mn, mH = 1.00728, 1.00866, 1.007825
a0 = h * h * e0 / (pi * me * e * e); assert near(a0, .0529e-9) and near(me * e**4 / (8 * e0**2 * h**2) / e, 13.6) and near(me * e**4 / (8 * c * e0**2 * h**3), 1.097e7) and near(e * e / (2 * e0 * h), 2.19e6)
assert near(9e9 * 2 * 79 * 1.6e-19**2 / 8.03e-15, 4.53e-12) and near(4.53e-12 / 1.6e-13, 28.31)
R = 1.097e7; L = lambda n, m: 1 / (R * (1 / n**2 - (1 / m**2 if m else 0))); assert near(L(3, 4), 1.876e-6) and near(L(3, 5), 1.282e-6) and near(L(3, 6), 1.094e-6) and near(L(1, 0), 912e-10) and near(L(2, 0), 3646e-10) and near(L(3, 0), 8204e-10) and near(L(5, 0), 22790e-10) and near(L(4, 0), 14585e-10)
assert near(1.2 * 70**(1 / 3), 4.95) and near(3 * 69.924 * 1.66e-27 / (4 * pi * (4.95e-15)**3), 2.29e17) and near(3 * 1.66e-27 / (4 * pi * (1.2e-15)**3), 2.3e17)
assert near((3 * mH + 4 * mn - 7.016) * u, 39.23) and near((238.04955 - 234.04095 - 4.002603) * u, 5.586) and near((21.994437 - 21.991385 - .00055) * u, 2.3306) and near((21.994437 - 21.991385 - .0011) * u, 1.818)
assert near(.693 / 3.2, .2166) and near(1 / .2166, 4.617) and near(9.03e20 * 2.5e-6 / 3.7e10, 6.1e4) and near((236.04557 - 136.91787 - 96.91827 - 2 * 1.00865) * u, 178.98, .012) and near((4 * mp - 4.001506 - .0011) * u, 24.698)
bA = (2 * mp + 2 * mn - 4.00151) * u; bAm = (95 * mH + 149 * mn - 244.06428) * u / 244
f2 = 2.19e6 / 2 / (2 * pi * 4 * a0) * 1e-8; w1 = 2.19e6 / a0; assert near(f2, 8.23e6) and near(w1, 4.13e16)
assert near((7.016 + mH - 2 * 4.0026) * u, 17.35, .01)
qa_ = (223.0185 - 208.9811 - 14.00324) * u; qb = (236.0456 - 139.9106 - 93.9341 - 2 * mn) * u; qc = (11.01143 - 11.0093 - .00055) * u; qc2 = (11.01143 - 11.0093 - .0011) * u
assert near(bA, 28.29) and near(bAm, 7.519) and near(bAm * 244, 1834.5) and near(bA * 939.565 / u, 28.535) and near(bAm * 939.565 / u, 7.5836) and near(qa_ * 939.565 / u, 32.096) and near(qb * 939.565 / u, 172.485)
yr = 3.156e7; assert near(ln(15.3 / 12.3) / 3.839e-12 / yr, 1803) and near(ln(2) / (28 * yr) * 5e-3 / 90 * 6.02e23, 2.626e10) and near(3.7e8 / (ln(2) / (5.3 * yr)) * 60 / 6.02e23, 8.88e-6, .01)
T19 = 10 * ln(2) / ln(1e10 / 6.3e9); N0 = 1e10 * math.exp(20 * ln(2) / 15) / (ln(2) / 15); assert near(T19, 15) and near(N0, 5.45e11)
lam = ln(2) / (272 * 86400); assert near(1 / lam, 3.39e7) and near(lam, 2.95e-8) and near(7.4e4 / lam, 2.51e12) and near(2 * math.exp(-lam * 365 * 86400), .789)
assert near(ln(9 * .85 / .15) / (ln(2) / 14.3 - ln(2) / 25.3), 186.6)
l14 = ln(2) / (5730 * yr); fr = .255 / l14 / (6.02e23 / 12); assert near(fr, 4 / 3e12, .02) and near(ln(.5 * .255 * 3600 / 174) / l14 / yr, 8020)
assert near(3e9 * 86400 / (202.79 * 1.602e-13) * 0.235 / 6.02e23, 3.1, .01)
# magnesium by mass fraction x of 25Mg, taking abundance by number
x = (25.98259 * .2101 - (24.312 - 23.98504 * .7899)) / (25.98259 - 24.98584); assert near(x, .093, .01) and near(.2101 - x, .117, .01)
print("checks:", round(bA, 3), round(bAm, 4), [round(q, 3) for q in (qa_, qb, qc, qc2)], round((236.04557 - 136.91787 - 96.91827 - 2 * 1.00865) * u, 3))

N = PNotes("PHYSICS – XII", "Ch15", class_label="12")
N.title("Chapter 15 : Structure of Atoms and Nuclei", "Complete notes for HSC Board (Std XII)  •  with CET / NEET / JEE points")
N.box("key", "Chapter at a glance", ["<b>First half – the atom:</b> Thomson → Rutherford → Bohr. Each model was improved because an experiment did not agree with it.", "<b>Second half – the nucleus:</b> its size, mass, binding energy, radioactivity, and the energy obtained from fission and fusion.", "An atom is about 10^-10 m wide. Its nucleus is about 10^5 times smaller, but it has 99.9% of the mass."])

N.h1("1. Early Ideas and Thomson’s Model")
N.para("Leucippus and Democritus (5th century BC) said that matter is made of indivisible atoms. Dalton’s theory: matter is made of indestructible atoms; all atoms of one element are identical; atoms combine to form new substances. J. J. Thomson discovered the <b>electron</b> with a vacuum tube. The rays from the cathode were found to be negatively charged particles. So atoms are not indivisible.")
N.figure(fig["thomson"], 6.6, "Thomson’s atomic model")
N.box("def", "Thomson’s model (plum pudding model, 1903)", "The atom is a sphere of uniform positive charge in which the electrons are embedded. The total positive and negative charges are equal, so the atom is neutral.")
N.bullets(["It explained why only electrons are emitted, and how ions are formed.", "It <b>failed</b> to explain the large angle scattering of alpha particles."])

N.h1("2. Geiger–Marsden Experiment")
N.para("Rutherford suggested this experiment. Geiger and Marsden performed it between 1908 and 1913. Alpha particles are helium nuclei with the charge +2e.")
N.figure(fig["geiger"], 9.6, "Geiger–Marsden experiment")
N.bullets(["A collimated narrow beam of α particles falls on a very thin gold foil.", "The scattered particles strike a screen and give tiny flashes of light (<b>scintillations</b>). They are counted at different angles with a movable microscope."])
N.tbl([["Observation", "Conclusion"], ["Most α particles pass straight through", "Most of the atom is empty space"], ["Only about 0.14% are scattered by more than 0.1°", "The positive charge occupies a very small region"], ["About 1 in 8000 is deflected by more than 90°; very few by about 180°", "They met a massive, tiny, positively charged centre: the <b>nucleus</b>"]], [8.5, 8.5])
N.figure(fig["scatter"], 8, "Paths of α particles near a nucleus: the closer the approach, the larger the deflection")
N.example("An α particle (radius 1.80 fm) moves straight towards a gold nucleus (Z = 79, radius 6.23 fm) and stops just at its surface. Find its initial energy.", ["At the closest distance r = 6.23 + 1.80 = 8.03 fm, all the kinetic energy has become potential energy.", r"K=\frac{1}{4\pi\varepsilon_0}\,\frac{(2e)(Ze)}{r_1+r_2}=\frac{9\times 10^9\times 2\times 79\times(1.6\times 10^{-19})^2}{8.03\times 10^{-15}}=4.53\times 10^{-12}\;\mathrm{J}"], "28.3 MeV")

N.h1("3. Rutherford’s Atomic Model")
N.box("def", "Rutherford’s model", ["The entire positive charge and 99.9% of the mass are in a tiny central <b>nucleus</b>, about 10 fm in size (10^-5 of the atom).", "The electrons revolve around it in circular orbits, like planets around the Sun. The space between is empty."])
N.figure(fig["collapse"], 9, "Rutherford’s atom and its difficulty")
N.h2("Difficulties of Rutherford’s model")
N.numbered(["<b>Stability:</b> a revolving electron is accelerated. By electromagnetic theory it should radiate energy continuously. It should then spiral into the nucleus and the atom should collapse. But atoms are stable.", "<b>Spectrum:</b> the frequency of revolution would change continuously, so the atom should give a continuous spectrum. But atoms give only certain wavelengths, and only when energy is supplied."])

N.h1("4. Atomic Spectra")
N.para("A hot solid gives a continuous spectrum. Hydrogen gas at a high temperature gives only certain bright lines: a <b>line spectrum</b> or emission lines. In the visible region they are at 410, 434, 486 and 656 nm.")
N.figure(fig["visible"], 9.4, "Visible lines of hydrogen")
N.figure(fig["series"], 12.6, "Lyman, Balmer and Paschen series, drawn from the calculated wavelengths")
N.para("The wavelengths follow a simple rule:")
N.eqs(r"\frac{1}{\lambda}=R\left(\frac{1}{n^2}-\frac{1}{m^2}\right),\qquad m=n+1,\;n+2,\ldots")
N.tbl([["Series", "n", "m", "Region", "Series limit n²/R"], ["Lyman", "1", "2, 3, …", "Ultraviolet", "912 Å"], ["Balmer", "2", "3, 4, …", "Visible and near UV", "3646 Å"], ["Paschen", "3", "4, 5, …", "Infrared", "8204 Å"], ["Brackett", "4", "5, 6, …", "Infrared", "14585 Å"], ["Pfund", "5", "6, 7, …", "Infrared", "22790 Å"]], [3, 1.8, 3, 4.7, 4.5])
N.bullets(["In each series the lines come closer towards the shorter wavelengths and end at the <b>series limit</b> (m = ∞).", "Each element has its own set of lines. So an element can be identified from its spectrum."])

N.h1("5. Bohr’s Atomic Model")
N.box("def", "Bohr’s postulates (1913)", ["<b>1.</b> The electrons revolve around the nucleus in circular orbits. The electrostatic attraction gives the centripetal force.", "<b>2.</b> Only those orbits are allowed in which the angular momentum is an integral multiple of h/2π. These are <b>stable orbits</b>. The electron does not radiate in them.", r"m_ev_nr_n=\frac{nh}{2\pi}", "<b>3.</b> An electron can jump from an orbit to one of lower energy. It then emits a photon whose energy is equal to the difference:", r"h\nu=E_m-E_n"])
N.figure(fig["orbits"], 7.4, "Bohr orbits: radii are in the ratio 1 : 4 : 9 : 16 (not to scale here)")
N.derivation("Radius of the nth orbit", ["n is the <b>principal quantum number</b>. For a nucleus of charge Ze:", r"\frac{m_ev_n^2}{r_n}=\frac{1}{4\pi\varepsilon_0}\,\frac{Ze^2}{r_n^2}", "From postulate 2:", r"v_n=\frac{nh}{2\pi m_er_n}\;\Rightarrow\;\frac{n^2h^2}{4\pi^2m_er_n^3}=\frac{Ze^2}{4\pi\varepsilon_0r_n^2}", r"r_n=\frac{n^2h^2\varepsilon_0}{\pi m_eZe^2}\qquad\Rightarrow\;r_n\propto\frac{n^2}{Z}", "For hydrogen in the first orbit this is the <b>Bohr radius</b>:", r"a_0=\frac{h^2\varepsilon_0}{\pi m_ee^2}=0.053\;\mathrm{nm},\qquad r_n=a_0n^2"])
N.derivation("Speed in the nth orbit", [r"v_n=\frac{Ze^2}{2\varepsilon_0hn}\qquad\Rightarrow\;v_n\propto\frac{Z}{n}", "For hydrogen v_1 = 2.19 × 10^6 m/s, about c/137."])
N.example("Find the radius of the 3rd orbit of hydrogen.", [r"r_3=a_0\times 3^2=9\times 0.053"], "0.477 nm")
N.derivation("Energy of the electron", ["Kinetic energy, from the force equation:", r"KE=\frac{1}{2}m_ev_n^2=\frac{Ze^2}{8\pi\varepsilon_0r_n}", "Potential energy:", r"PE=-\frac{Ze^2}{4\pi\varepsilon_0r_n}", r"E_n=KE+PE=-\frac{Ze^2}{8\pi\varepsilon_0r_n}", "Put the value of r_n:", r"E_n=-\frac{m_eZ^2e^4}{8\varepsilon_0^2h^2n^2}=-13.6\,\frac{Z^2}{n^2}\;\mathrm{eV}"])
N.bullets(["The energy is <b>negative</b>. The electron is bound, and energy must be given to free it.", "E_n = –KE = PE/2.", "As n increases the energy increases (becomes less negative) and the levels come closer. At n = ∞ the energy is zero."])
N.figure(fig["levels"], 10, "Energy levels and transitions of hydrogen (not to scale)")
N.box("def", "Energies of the electron", ["<b>Ground state:</b> n = 1, the lowest energy, –13.6 eV for hydrogen. <b>Excited states:</b> n = 2, 3, …", "<b>Excitation energy:</b> the energy needed to take the electron from the ground state to an excited state.", "<b>Ionization energy:</b> the minimum energy needed to remove the electron from the ground state of the atom. For hydrogen it is 13.6 eV.", "<b>Binding energy:</b> the energy released when a proton and an electron at infinity combine to form the atom. It is equal to the ionization energy."])
N.example("Find the energies and the excitation energies of the first two excited states of hydrogen.", ["E_2 = –13.6/4 = –3.4 eV. E_3 = –13.6/9 = –1.51 eV.", "Excitation energies: –3.4 + 13.6 and –1.51 + 13.6."], "10.2 eV and 12.09 eV")
N.derivation("Rydberg’s formula from Bohr’s theory", ["For a jump from the orbit m to the orbit n (m > n):", r"h\nu=E_m-E_n=\frac{m_eZ^2e^4}{8\varepsilon_0^2h^2}\left(\frac{1}{n^2}-\frac{1}{m^2}\right)", "Since ν = c/λ:", r"\frac{1}{\lambda}=R_HZ^2\left(\frac{1}{n^2}-\frac{1}{m^2}\right),\qquad R_H=\frac{m_ee^4}{8c\varepsilon_0^2h^3}=1.097\times 10^7\;\mathrm{m^{-1}}", "R_H is <b>Rydberg’s constant</b>. For Z = 1 this is exactly the observed formula of the hydrogen spectrum."])
N.example("Find the wavelengths of the first three lines of the Paschen series.", [r"\frac{1}{\lambda_1}=1.097\times 10^7\left(\frac{1}{9}-\frac{1}{16}\right)=0.0533\times 10^7\;\mathrm{m^{-1}}", "In the same way for m = 5 and m = 6."], "1.876 × 10^-6 m, 1.282 × 10^-6 m, 1.094 × 10^-6 m")
N.h2("Limitations of Bohr’s model")
N.numbered(["It could not explain the spectra of atoms with more than one electron. Some hydrogen lines also have several close components, which it could not explain.", "It could not explain why some lines are brighter than others.", "There was no theoretical reason for the second postulate."])
N.h2("De Broglie’s explanation of the second postulate")
N.figure(fig["standing"], 5, "Standing electron wave for n = 4")
N.derivation("mvr = nh/2π from standing waves", ["An electron in an orbit is a wave. It is stable only as a <b>standing wave</b>. So the circumference must contain a whole number of wavelengths:", r"2\pi r_n=n\lambda_n,\qquad\lambda_n=\frac{h}{m_ev_n}", r"2\pi r_n=\frac{nh}{m_ev_n}\;\Rightarrow\;m_ev_nr_n=\frac{nh}{2\pi}"])

N.h1("6. The Atomic Nucleus")
N.bullets(["The nucleus has <b>protons</b> (charge +e) and <b>neutrons</b> (no charge). Together they are called <b>nucleons</b>. The proton is about 1836 times as heavy as the electron. The neutron is slightly heavier than the proton.", "<b>Atomic number Z</b> = number of protons = number of electrons in a neutral atom.", "<b>Mass number A</b> = Z + N, where N is the number of neutrons. Symbol: ^{A}_{Z}X" if 0 else "<b>Mass number A</b> = Z + N, where N is the number of neutrons. The nucleus is written with A above and Z below, to the left of the symbol."])
N.figure(fig["isotopes"], 11.4, "Isotopes of hydrogen and helium")
N.tbl([["Name", "Same", "Different", "Example"], ["Isotopes", "Z", "N, A", "hydrogen, deuterium, tritium"], ["Isobars", "A", "Z, N", "tritium and helium-3"], ["Isotones", "N", "Z, A", "tritium and helium-4 (N = 2)"]], [3, 2.5, 3, 8.5])
N.h2("Units of mass")
N.para("The <b>unified atomic mass unit</b> (u) is 1/12 of the mass of a neutral carbon-12 atom in its ground state. 1 u = 1.66 × 10^-27 kg. By E = mc^2, 1 u is equivalent to <b>931.5 MeV</b>.")
N.tbl([["Particle", "Mass (kg)", "Mass (u)", "Mass (MeV/c²)"], ["Electron", "9.109 × 10^-31", "0.00055", "0.511"], ["Proton", "1.6726 × 10^-27", "1.00728", "938.27"], ["Neutron", "1.6749 × 10^-27", "1.00866", "939.57"], ["Hydrogen atom", "1.6735 × 10^-27", "1.007825", "938.78"]], [4, 4.6, 4, 4.4])
N.para("The section on units in the book prints 1.007825 u for the proton. That is the mass of the hydrogen <b>atom</b>. The exercise gives the correct value 1.00728 u.")
N.h2("Size and density of the nucleus")
N.box("def", "Nuclear radius", [r"R=R_0A^{1/3},\qquad R_0=1.2\times 10^{-15}\;\mathrm{m}", "1 fm (femtometre, fermi) = 10^-15 m. The volume of a nucleus is proportional to A."])
N.derivation("Nuclear density is constant", ["Let m be the average mass of a nucleon:", r"\rho=\frac{mA}{\frac{4}{3}\pi R^3}=\frac{3mA}{4\pi R_0^3A}=\frac{3m}{4\pi R_0^3}\approx 2.3\times 10^{17}\;\mathrm{kg/m^3}", "It does not contain A. So all nuclei have the same density. It is about 10^13 times the density of osmium, the densest element."])
N.example("Find the radius and the density of the germanium-70 nucleus of mass 69.924 u.", [r"R=1.2\times 10^{-15}\times(70)^{1/3}=4.95\times 10^{-15}\;\mathrm{m}", r"\rho=\frac{3\times 69.924\times 1.66\times 10^{-27}}{4\pi(4.95\times 10^{-15})^3}"], "4.95 fm; 2.29 × 10^17 kg/m^3")
N.h2("Nuclear force")
N.figure(fig["force"], 7.2, "Nuclear force between two nucleons (schematic)")
N.para("The protons in a nucleus repel each other. The <b>strong nuclear force</b> overcomes this repulsion and holds the nucleons together.")
N.numbered(["It is the strongest force, about 50 to 60 times stronger than the electrostatic force at these distances.", "It has a very <b>short range</b>, a few fm. Beyond that it is negligible.", "It is <b>charge independent</b>. The force is the same for p–p, n–n and p–n pairs at the same distance.", "It is mostly attractive."])

N.h1("7. Nuclear Binding Energy")
N.figure(fig["defect"], 8.6, "A nucleus has less mass than its separate nucleons")
N.box("def", "Mass defect and binding energy", ["<b>Mass defect ΔM:</b> the difference between the total mass of the nucleons and the mass of the nucleus:", r"\Delta M=Zm_p+Nm_n-M", "<b>Binding energy:</b> the energy needed to separate the nucleus completely into its nucleons:", r"E_B=\Delta M\,c^2=\left[Zm_p+Nm_n-M\right]c^2"])
N.para("Usually atomic masses are known, not nuclear masses. Add and subtract Z electron masses. Then m_p changes into the mass of the hydrogen atom m_H, and M becomes the atomic mass:")
N.eqs(r"E_B=\left[Zm_H+Nm_n-M_{atom}\right]c^2")
N.example("Find the binding energy of lithium-7. (m_H = 1.007825 u, m_n = 1.00866 u, m_{Li} = 7.016 u)", [r"E_B=\left[3\times 1.007825+4\times 1.00866-7.016\right]\times 931.5"], "39.23 MeV, or 5.6 MeV per nucleon")
N.h2("Binding energy per nucleon")
N.figure(fig["bind"], 10.8, "Binding energy per nucleon against mass number")
N.para("E_B/A is the average energy needed to remove one nucleon. A larger value means a more stable nucleus.")
N.bullets(["It is lowest for deuterium (about 1.1 MeV). For a single proton it is zero.", "It rises quickly, with peaks at helium-4, carbon-12 and oxygen-16.", "It is almost flat and highest for A = 50 to 80. The maximum, about 8.8 MeV, is near <b>iron (A = 56)</b>. These nuclei are the most stable.", "For A > 80 it decreases slowly, to about 7.6 MeV for uranium.", "<b>So energy is released</b> when a heavy nucleus breaks (fission), and when light nuclei join (fusion). In both cases the products have a larger E_B/A."])

N.h1("8. Radioactive Decays")
N.box("def", "Radioactivity", "The spontaneous change of an unstable nucleus into another by the emission of particles or radiation. The decaying nucleus is the <b>parent</b> and the product is the <b>daughter</b>.")
N.box("act", "Discovery by chance", ["Henri Becquerel was studying a uranium salt with photographic plates wrapped in black paper. He believed that sunlight was necessary. On a cloudy day he developed the plates anyway, and found images on them.", "So uranium itself gives out rays. A magnetic field deflected them, so they were different from X-rays. This was in 1896. (The book prints 1876.)", "Marie Curie gave the name radioactivity. She and Pierre Curie discovered radium. The three shared the Nobel Prize of 1903."])
N.figure(fig["abg"], 6.8, "Alpha, beta and gamma rays in a magnetic field")
N.figure(fig["decays"], 14, "The three types of decay")
N.h2("Alpha decay")
N.eqs(r"^{A}_{Z}X\;\rightarrow\;^{A-4}_{Z-2}Y+\alpha", r"^{212}_{\;83}Bi\;\rightarrow\;^{208}_{\;81}Tl+\alpha")
N.para("The nucleus emits a helium nucleus. It occurs in heavy nuclei (A > 210). They have many protons, and the electrostatic repulsion becomes too large for the short range nuclear force.")
N.eqs(r"Q=\left[m_X-m_Y-m_{He}\right]c^2")
N.para("<b>Q-value</b> = energy released = total kinetic energy of the products. Atomic masses are used.")
N.example("Find the energy released in the alpha decay of plutonium-238 (238.04955 u) into uranium-234 (234.04095 u). m_{He} = 4.002603 u.", [r"Q=\left[238.04955-234.04095-4.002603\right]\times 931.5=0.005997\times 931.5"], "5.586 MeV")
N.h2("Beta decay")
N.para("<b>β^{–} decay:</b> a neutron in the nucleus changes into a proton. An electron and an antineutrino are emitted.")
N.eqs(r"n\;\rightarrow\;p+e^-+\bar{\nu},\qquad ^{A}_{Z}X\;\rightarrow\;^{\;\;A}_{Z+1}Y+e^-+\bar{\nu}", r"^{60}_{27}Co\;\rightarrow\;^{60}_{28}Ni+e^-+\bar{\nu}")
N.para("<b>β^{+} decay:</b> a proton changes into a neutron. A positron (antiparticle of the electron) and a neutrino are emitted.")
N.eqs(r"p\;\rightarrow\;n+e^++\nu,\qquad ^{A}_{Z}X\;\rightarrow\;^{\;\;A}_{Z-1}Y+e^++\nu", r"^{22}_{11}Na\;\rightarrow\;^{22}_{10}Ne+e^++\nu")
N.bullets(["A does not change. Z changes by one.", "Neutrino and antineutrino have no charge and almost no mass.", "A free proton cannot decay in this way, because the neutron is heavier. Inside a nucleus the additional energy comes from the rest of the nucleus."])
N.eqs(r"Q=\left[m_X-m_Y-m_e\right]c^2")
N.example("Find the maximum kinetic energy of the positron from sodium-22. (m_{Na} = 21.994437 u, m_{Ne} = 21.991385 u, m_e = 0.00055 u)", [r"Q=\left[21.994437-21.991385-0.00055\right]\times 931.5=0.002502\times 931.5"], "2.33 MeV, when the neutrino gets no energy")
N.box("exam", "Which masses to use in beta decay", ["The formula above is exact when m_X and m_Y are the masses of the <b>nuclei</b>.", "With <b>atomic</b> masses: for β^{–}, Q = (m_X – m_Y)c^2. For β^{+}, Q = (m_X – m_Y – 2m_e)c^2.", "For sodium-22 with atomic masses this gives 1.82 MeV. In the board examination use the formula of the book."])
N.h2("Gamma decay")
N.para("After an α or β decay the daughter nucleus is often left in an excited state. It comes to a lower state by emitting a high energy photon, a <b>gamma ray</b>. Z and A do not change. Atomic levels differ by a few eV. Nuclear levels differ by keV to MeV, so γ rays are much more energetic than light.")
N.figure(fig["co57"], 8, "Gamma rays after the decay of cobalt-57")
N.para("Iron-57 is formed in a state of 136 keV. It reaches the ground state either by one photon of 136 keV, or by two photons of 122 keV and 14 keV. (Exercise Q20 correctly says that cobalt-57 changes by <b>electron capture</b>. It gives the same daughter nucleus as β^{+} decay.)")
N.h2("Series decay")
N.figure(fig["chain238"], 12, "Uranium-238 series: 14 decays to stable lead-206")
N.tbl([["Property", "α", "β", "γ"], ["Nature", "Helium nucleus", "Electron or positron", "Photon"], ["Charge", "+2e", "–e or +e", "0"], ["Rest mass", "4 u", "0.00055 u", "0"], ["Penetrating power", "Least (paper stops it)", "Medium (thin aluminium)", "Highest (thick lead)"], ["Ionizing power", "Highest", "Medium", "Least"]], [3.8, 4.4, 4.6, 4.2])
N.box("act", "Use your brain power", "<b>Why do heavy nuclei not emit a single proton or neutron?</b> The α particle has a very large binding energy (28.3 MeV). So when it is formed and emitted, energy is released. For a single proton or neutron the Q-value is negative, so it cannot come out by itself.")

N.h1("9. Law of Radioactive Decay")
N.para("We cannot say when one particular nucleus will decay. But for a large number of nuclei the rate is well defined.")
N.box("def", "Decay law", "The number of nuclei decaying per unit time is directly proportional to the number of nuclei present at that time.")
N.derivation("N = N_0e^{–λt}", [r"\frac{dN}{dt}=-\lambda N", "λ is the <b>decay constant</b>. Integrate from N_0 at t = 0:", r"\int_{N_0}^{N}\;\frac{dN}{N}=-\lambda\int_0^{t}\;dt\;\Rightarrow\;\ln\frac{N}{N_0}=-\lambda t", r"N(t)=N_0e^{-\lambda t}"])
N.figure(fig["decaycurve"], 8, "Radioactive decay curve")
N.box("def", "Activity", ["The rate of decay:", r"A(t)=-\frac{dN}{dt}=\lambda N=A_0e^{-\lambda t},\qquad A_0=\lambda N_0", "SI unit: <b>becquerel</b>. 1 Bq = 1 decay per second. 1 <b>curie</b> (Ci) = 3.7 × 10^10 Bq."])
N.derivation("Half-life", ["The time in which half of the nuclei decay:", r"\frac{N_0}{2}=N_0e^{-\lambda T_{1/2}}\;\Rightarrow\;T_{1/2}=\frac{\ln 2}{\lambda}=\frac{0.693}{\lambda}", "After k half-lives, N = N_0/2^k."])
N.derivation("Average life", ["The number decaying between t and t + dt is λN_0e^{–λt} dt. Each of them has lived for the time t:", r"\tau=\frac{1}{N_0}\int_0^{\infty}\;t\,\lambda N_0e^{-\lambda t}\,dt=\frac{1}{\lambda}", r"T_{1/2}=\tau\,\ln 2=0.693\,\tau", "In one average life N falls to N_0/e, about 37%."])
N.example("The half-life of a species is 3.2 days. Find (i) the decay constant, (ii) the average life, (iii) the activity of 1.5 mg (atomic mass Y).", ["(i) λ = 0.693/3.2 = 0.2166 per day = 2.5 × 10^-6 s^–1.", "(ii) τ = 1/0.2166 = 4.617 days.", r"N=\frac{6.02\times 10^{23}\times 1.5\times 10^{-3}}{Y}=\frac{9.03\times 10^{20}}{Y}", r"A=\lambda N=\frac{2.26\times 10^{15}}{Y}\;\mathrm{Bq}"], "2.5 × 10^-6 s^–1; 4.617 days; about 6.1 × 10^4/Y Ci")
N.example("The activity of a sample falls from 350 s^–1 to 175 s^–1 in one hour. Find the half-life.", ["The activity has become exactly half in one hour."], "3600 s. (λ = 1.925 × 10^-4 s^–1)")
N.example("A daughter nucleus is also unstable. The numbers are N_p and N_d, and the decay constants λ_p and λ_d. When does N_d remain constant?", ["Daughters formed in dt = λ_pN_p dt. Daughters decaying in dt = λ_dN_d dt. They must be equal."], "λ_pN_p = λ_dN_d (radioactive equilibrium)")
N.box("act", "Other exponential changes", ["Amplitude of a damped pendulum: A = A_0e^{–bt}.", "Cooling of a hot body: the excess temperature is θ = θ_0e^{–kt}.", "Discharging of a capacitor: Q = Q_0e^{–t/RC}. Charging is Q = Q_0(1 – e^{–t/RC})."])

N.h1("10. Nuclear Energy")
N.para("Coal, petroleum and gas are limited. A chemical reaction gives a few eV per atom. A nuclear reaction gives several MeV. So for the same mass of fuel, nuclear energy is about a million times larger.")
N.h2("(a) Nuclear fission")
N.box("def", "Nuclear fission", "The process in which a heavy nucleus breaks into two lighter nuclei with the release of energy.")
N.figure(fig["fission"], 11.4, "Fission of uranium")
N.para("More than 99% of natural uranium is uranium-238. Less than 1% is uranium-235. Uranium-235 absorbs a slow neutron and becomes uranium-236, which breaks up in several ways:")
N.eqs(r"^{235}_{\;92}U+n\;\rightarrow\;^{236}_{\;92}U", r"^{236}_{\;92}U\;\rightarrow\;^{137}_{\;53}I+^{97}_{39}Y+2n", r"^{236}_{\;92}U\;\rightarrow\;^{140}_{\;56}Ba+^{94}_{36}Kr+2n", r"^{236}_{\;92}U\;\rightarrow\;^{133}_{\;51}Sb+^{99}_{41}Nb+4n")
N.para("The energy appears as the kinetic energy of the products, that is, as heat.")
N.example("Find the energy released when uranium-236 breaks into iodine-137 and yttrium-97 with 2 neutrons. Masses: 236.04557, 136.91787, 96.91827 and 1.00865 u.", [r"Q=\left[236.04557-136.91787-96.91827-2\times 1.00865\right]\times 931.5=0.19213\times 931.5"], "179 MeV. (The book prints 0.19011 u and 177.09 MeV. It is a small error in subtraction.)")
N.h2("Chain reaction")
N.figure(fig["chain"], 8.8, "Chain reaction (3 neutrons per fission taken for the picture)")
N.para("Each fission gives on the average 2.7 neutrons. They cause more fissions, and the number grows very quickly. This is a <b>chain reaction</b>. If it is not controlled, it causes an explosion, as in an atom bomb.")
N.h2("Nuclear reactor")
N.figure(fig["reactor"], 13, "Nuclear reactor and power station (schematic)")
N.box("def", "Nuclear reactor", "A device in which nuclear fission is carried out in a controlled manner to produce energy.")
N.tbl([["Part", "Work"], ["Fuel", "Uranium-235"], ["Moderator (water, heavy water, graphite)", "Slows down the neutrons"], ["Control rods (cadmium, boron)", "Absorb additional neutrons and keep the chain reaction steady"], ["Coolant (water)", "Carries the heat away to make steam for the turbine"], ["Concrete shield", "Stops harmful radiation"]], [7.5, 9.5])
N.para("The largest nuclear power plant in India is at Kudankulam, Tamil Nadu. The book gives 22 reactors in India.")
N.h2("(b) Nuclear fusion")
N.box("def", "Nuclear fusion", "The process in which two light nuclei join to form a heavier nucleus with the release of energy.")
N.para("The two nuclei must come within about 1 fm of each other. Their positive charges repel. So they need a very high kinetic energy, that is, a very high temperature (about 10^7 K or more). The temperature needed increases with Z.")
N.figure(fig["fusion"], 8.8, "Net fusion reaction in the Sun")
N.eqs(r"4p\;\rightarrow\;\alpha+2e^++\mathrm{neutrinos}+26.7\;\mathrm{MeV}")
N.para("This takes place at the centre of the Sun in several steps. It has continued for 4.5 billion years. In hotter stars heavier nuclei are formed.")
N.example("Find the energy released in 4p → α + 2e^{+} + neutrinos. (m_p = 1.00728 u, m_α = 4.001506 u, m_e = 0.00055 u)", [r"Q=\left[4\times 1.00728-4.001506-2\times 0.00055\right]\times 931.5=0.026514\times 931.5"], "24.7 MeV. The two positrons then combine with two electrons and give 2.04 MeV more. The total is 26.7 MeV.")
N.box("act", "Do you know?", ["<b>Fusion in stars stops at iron</b>, because iron has the highest E_B/A. Joining heavier nuclei would need energy.", "Elements heavier than iron are formed in stellar explosions.", "Light elements such as deuterium, helium and lithium were formed within the first 200 seconds after the big bang."])
N.tbl([["Fission", "Fusion"], ["A heavy nucleus breaks", "Light nuclei join"], ["Started by slow neutrons at ordinary temperature", "Needs about 10^7 K or more"], ["About 200 MeV per fission, 0.85 MeV per nucleon", "26.7 MeV per helium nucleus, 6.7 MeV per nucleon"], ["Radioactive waste is produced", "Products are mostly not radioactive"], ["Used in reactors and atom bombs", "Source of energy of the stars; hydrogen bomb"]], [8.5, 8.5])

N.h1("11. Textbook Exercise – Answers")
N.h2("Q1. Multiple choice questions")
N.qa([("(i) Smallest first orbit", "r ∝ 1/Z. <b>(B) singly ionized helium</b> (Z = 2)"), ("(ii) Radius of the 4th orbit is smaller than the 8th by a factor of", "(8/4)^2 = <b>(B) 4</b>"),
      ("(iii) Longest wavelength", "Smallest energy difference: <b>(D) n = 8 to n = 7</b>"), ("(iv) Does not depend on the mass number", "<b>(D) density</b>"), ("(v) After two half-lives", "<b>(B) N/4</b>")])
N.h2("Q2 to Q9")
N.qa([("Q2 (i) to (iv), Q3, Q7, Q8. Theory questions", "Bohr’s postulates and energy: section 5. Rutherford’s difficulties: section 3. α, β, γ decay: section 8. Fission and fusion: section 10."),
      ("Q2. (v) First Lyman line = difference of the limiting frequencies of Lyman and Balmer.", ["Limits: ν_L = cR and ν_B = cR/4.", r"\nu_L-\nu_B=cR\left(\frac{1}{1^2}-\frac{1}{2^2}\right)", "This is the frequency of the first line of the Lyman series."]),
      ("Q4. Lyman and Balmer wavelengths and their shortest wavelengths", ["For Lyman n = 1, for Balmer n = 2:", r"\frac{1}{\lambda}=R_H\left(1-\frac{1}{m^2}\right),\qquad\frac{1}{\lambda}=R_H\left(\frac{1}{4}-\frac{1}{m^2}\right)", "Shortest, with m = ∞: 1/R_H = <b>912 Å</b> and 4/R_H = <b>3646 Å</b>."]),
      ("Q5. Maximum angular speed of the electron in hydrogen", "ω = v/r is largest for n = 1. ω = 2.19 × 10^6/0.53 × 10^-10 = <b>4.1 × 10^16 rad/s</b>"),
      ("Q6. Series limits of Balmer, Paschen and Pfund, given Lyman 912 Å", "λ = n^2 × 912 Å. Balmer <b>3648 Å</b>, Paschen <b>8208 Å</b> (3646 and 8204 Å with the exact R), Pfund (n = 5) <b>22800 Å</b>. (The book prints 14585 Å for Pfund. That is the limit of the Brackett series, n = 4.)"),
            ("Q9. Principle of a reactor. Reactor and bomb?", "See section 10. In a reactor the chain reaction is controlled by control rods and the energy is released slowly. In a bomb it is uncontrolled and all the energy is released in a very short time.")])
N.h2("Q10 to Q24. Numerical problems")
N.qa([("Q10. Binding energy of the α particle, 4.00151 u.", "E_B = [2 × 1.00728 + 2 × 1.00866 – 4.00151] × 931.5 = 0.03037 × 931.5 = <b>28.29 MeV</b>. (The book prints 28.535 MeV.)"),
      ("Q11. Electron in the 2nd orbit for 10^-8 s.", "v_2 = 1.095 × 10^6 m/s, r_2 = 2.12 × 10^-10 m. Revolutions = v_2t/2πr_2 = <b>8.2 × 10^6</b>"),
      ("Q12. Americium-244 (Z = 95), 244.06428 u.", "E_B = [95 × 1.007825 + 149 × 1.00866 – 244.06428] × 931.5 = 1834.5 MeV. Per nucleon = <b>7.52 MeV</b>. (The book prints 7.5836 MeV.)"),
      ("Q13. Lithium-7 + p → 2α.", "With atomic masses use m_H for the proton: Q = [7.016 + 1.007825 – 2 × 4.0026] × 931.5 = <b>17.35 MeV</b>. (The book prints 17.499 MeV.)"),
      ("Q14. Complete the equations.", ["(a) Radium-226 (Z = 88; the book prints 86) → α + <b>radon-222</b> (Z = 86)", "(b) Oxygen-19 (Z = 8) → e^{–} + <b>fluorine-19</b> (Z = 9) + antineutrino", "(c) Thorium-228 (Z = 90) → α + <b>radium-224</b> (Z = 88)", "(d) Nitrogen-12 → carbon-12 + <b>e^{+} + neutrino</b>"]),
      ("Q15. Energy released.", ["(a) [223.0185 – 208.9811 – 14.00324] × 931.5 = <b>31.8 MeV</b>. (Book: 32.096 MeV)", "(b) [236.0456 – 139.9106 – 93.9341 – 2 × 1.00866] × 931.5 = <b>171.0 MeV</b>. (Book: 172.485 MeV)", "(c) [11.01143 – 11.0093 – 0.00055] × 931.5 = <b>1.47 MeV</b>. (Book: 1.485 MeV)", "<b>Note:</b> in Q10, Q12, Q13 and Q15 the book has used 939.565 MeV for 1 u. That is the mass of the neutron. The correct value is 931.5 MeV."]),
      ("Q16. Charcoal: 15.3 to 12.3 decays, λ = 3.839 × 10^-12 s^–1.", "t = (1/λ) ln(15.3/12.3) = 0.2183/3.839 × 10^-12 = 5.69 × 10^10 s = <b>1803 years</b>"),
      ("Q17. Strontium-90, 28 years, 5 mg.", "λ = 7.85 × 10^-10 s^–1. N = 5 × 10^-3 × 6.02 × 10^23/90 = 3.34 × 10^19. A = <b>2.63 × 10^10 s^–1</b>"),
      ("Q18. Cobalt-60 for 10.0 mCi, 5.3 years.", "A = 3.7 × 10^8 Bq, λ = 4.14 × 10^-9 s^–1. N = A/λ = 8.93 × 10^16. Mass = N × 60/6.02 × 10^23 = <b>8.9 × 10^-6 g</b>"),
      ("Q19. 10^10 per hour at 20 h; 6.3 × 10^9 per hour at 30 h.", "λ = ln(10/6.3)/10 = 0.0462 per hour. T = <b>15 hours</b>. A_0 = 10^10 × e^{0.924} = 2.52 × 10^10 per hour. N_0 = A_0/λ = <b>5.45 × 10^11</b>"),
      ("Q20. Cobalt-57, 272 days, 2.0 µCi.", ["(a) λ = 0.693/(272 × 86400) = <b>2.95 × 10^-8 s^–1</b>. τ = 1/λ = <b>3.39 × 10^7 s</b>", "(b) N = 7.4 × 10^4/2.95 × 10^-8 = <b>2.51 × 10^12</b>", "(c) A = 2.0 × e^{–0.93} = <b>0.789 µCi</b>"]),
      ("Q21. Phosphorus-32 (14.3 d) and phosphorus-33 (25.3 d); 90% to 15%.", ["Ratio of activities at the start = 90/10 = 9. At the end = 15/85 = 0.1765.", r"9\,e^{-(\lambda_1-\lambda_2)t}=0.1765\;\Rightarrow\;t=\frac{\ln 51}{\lambda_1-\lambda_2}", "λ_1 – λ_2 = 0.04847 – 0.02740 = 0.02107 per day. t = 3.932/0.02107 = <b>186.6 days</b>"]),
      ("Q22. Carbon-14: 0.255 Bq per gram; a 500 mg sample gives 174 decays per hour.", ["(a) λ = 3.83 × 10^-12 s^–1. N = 0.255/λ = 6.65 × 10^10 per gram. One gram has 5.02 × 10^22 carbon atoms. Fraction = 1.33 × 10^-12 = <b>4 in 3 × 10^12</b>", "(b) Original activity = 0.1275 Bq = 459 per hour. t = (1/λ) ln(459/174) = <b>8020 years</b>"]),
      ("Q23. Uranium-235 for 3000 MW per day, 202.79 MeV per fission.", "Energy = 3 × 10^9 × 86400 = 2.592 × 10^14 J. Fissions = 7.98 × 10^24. Mass = 7.98 × 10^24 × 235/6.02 × 10^23 = 3115 g = <b>3.1 kg</b>"),
      ("Q24. Isotopes of magnesium, average 24.312 u.", ["Let the abundances of Mg-25 and Mg-26 be x and 0.2101 – x.", "0.7899 × 23.98504 + 24.98584x + 25.98259(0.2101 – x) = 24.312", "x = 0.093. So Mg-25 is <b>9.3%</b> and Mg-26 is <b>11.7%</b>."])])

N.h1("12. Quick Revision")
N.tbl([["Topic", "Formula"], ["Bohr radius; speed", "r_n = 0.53 n^2/Z Å; v_n = 2.19 × 10^6 Z/n m/s"], ["Energy", "E_n = –13.6 Z^2/n^2 eV"], ["Spectrum", "1/λ = RZ^2(1/n^2 – 1/m^2)"], ["Nuclear radius; density", "1.2 A^{1/3} fm; 2.3 × 10^17 kg/m^3"], ["Binding energy", "[Zm_H + Nm_n – M] × 931.5 MeV"], ["α; β^{–}; β^{+}; γ", "(Z–2, A–4); (Z+1, A); (Z–1, A); (Z, A)"], ["Decay law; activity", "N = N_0e^{–λt}; A = λN"], ["Half-life; average life", "0.693/λ; 1/λ"], ["Fission; fusion", "about 200 MeV; 26.7 MeV"]], [6, 11])
N.box("exam", "CET / NEET / JEE corner", ["Number of lines possible from level n to the ground state = n(n – 1)/2.", "KE : PE : E = 1 : –2 : –1 in any Bohr orbit.", "Time period ∝ n^3/Z^2. Frequency of revolution ∝ Z^2/n^3.", "Distance of closest approach ∝ 1/KE. It gives an upper limit of the nuclear radius.", "Two decay modes at the same time: λ = λ_1 + λ_2, 1/T = 1/T_1 + 1/T_2.", "Fraction left after time t = (1/2)^{t/T}.", "1 g of matter fully converted gives 9 × 10^13 J."])

N.h1("13. Practice MCQs"); N.n = 0
N.mcqs([("The nucleus was discovered through the scattering of", ["electrons", "α particles", "neutrons", "X-rays"], "b"),
        ("In Bohr’s model the radius is proportional to", ["n", "n^2", "1/n", "1/n^2"], "b"),
        ("The energy of the electron in the second orbit of hydrogen is", ["–13.6 eV", "–6.8 eV", "–3.4 eV", "–1.51 eV"], "c"),
        ("The Balmer series lies mainly in the", ["ultraviolet", "visible", "infrared", "microwave region"], "b"),
        ("Isotones have the same number of", ["protons", "neutrons", "nucleons", "electrons"], "b"),
        ("1 u is equivalent to about", ["0.511 MeV", "13.6 MeV", "931.5 MeV", "939.6 MeV"], "c"),
        ("The binding energy per nucleon is maximum near A =", ["4", "56", "120", "238"], "b"),
        ("In β^{–} decay the atomic number", ["increases by 1", "decreases by 1", "decreases by 2", "does not change"], "a"),
        ("After 3 half-lives the fraction left is", ["1/3", "1/6", "1/8", "1/9"], "c"),
        ("One curie is equal to", ["1 Bq", "3.7 × 10^7 Bq", "3.7 × 10^10 Bq", "10^6 Bq"], "c"),
        ("Control rods are made of", ["graphite", "cadmium", "uranium", "copper"], "b"),
        ("The source of energy of the Sun is", ["fission", "fusion", "burning", "radioactive decay"], "b")])
N.answer_key()
finish(N, "P12_Ch15_Structure_of_Atoms_and_Nuclei", "Structure of Atoms and Nuclei – Notes", ["Dalton", "Thomson’s model", "plum pudding", "Geiger–Marsden", "scintillations", "gold foil", "Rutherford’s model", "Stability", "line spectrum", "Lyman", "Balmer", "Paschen", "Brackett", "Pfund", "series limit", "Bohr’s postulates", "angular momentum", "principal quantum number", "Bohr radius", "Ground state", "Excited states", "Excitation energy", "Ionization energy", "Rydberg’s constant", "Limitations of Bohr’s model", "standing wave", "nucleons", "Atomic number", "Mass number", "Isotopes", "Isobars", "Isotones", "atomic mass unit", "Nuclear radius", "density", "strong nuclear force", "charge independent", "Mass defect", "Binding energy per nucleon", "parent", "daughter", "Becquerel", "Alpha decay", "Q-value", "Beta decay", "positron", "antineutrino", "Gamma decay", "Series decay", "decay constant", "Activity", "curie", "Half-life", "Average life", "Nuclear fission", "Chain reaction", "Nuclear reactor", "Control rods", "Nuclear fusion", "big bang"])
