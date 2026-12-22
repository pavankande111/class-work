"""Gurukul NOTES – Physics XII, Ch 11 Magnetic Materials."""
import tempfile, math
from pn import *
import np12_11_figs as F
T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- verification ----------------
near = lambda a, b, r=0.005: abs(a - b) <= r * abs(b)
pi = math.pi; m0 = 4e-7 * pi; e = 1.6e-19; me = 9.1e-31
assert near(4 * pi**2 * 500e-7 / (36 * .36e-4), 1.52) and near(e / (2 * me), 8.8e10) and near(1.602e-19 * 6.626e-34 / (4 * pi * 9.109e-31), 9.274e-24)
n = 7.9e-12 * 6.023e23 / 55; assert near(n, 8.65e10) and near(n * 9.27e-24, 8.02e-13) and near(n * 9.27e-24 / 1e-18, 8e5)
assert near(m0 * (5e3 + 5e6), 6.29) and near(m0 * (5e3 + 5e5), .634) and near(1 / (m0 * 4000), 199, .001) and near(198 * 4000, 7.92e5) and .6 / 360 - 1 / 600 < 1e-12
assert near(.5 * e * 2e6 * 5.3e-11, 8.48e-24) and near(9.1e-31 * 2e6 * 5.3e-11, 9.65e-35) and near(2e26 * 1.5e-23, 3e3) and near(1.5 * 1.38e-23 * 300, 6.21e-21)
assert near(4 * pi**2 * 7.2e-7 / (2e-2 * .36), 3.948e-3) and near(.014 / (.07 * .5), .4) and near(2 * .4 * .07, .056) and near(2e-4 * 9.8 / 40, 4.9e-5)

N = PNotes("PHYSICS – XII", "Ch11", class_label="12")
N.title("Chapter 11 : Magnetic Materials", "Complete notes for HSC Board (Std XII)  •  with CET / NEET / JEE points")
N.box("key", "Chapter at a glance", ["A magnet in a uniform field experiences a torque and can oscillate.", "The magnetism of matter comes from the <b>orbital motion</b> and the <b>spin</b> of electrons.", "Materials are <b>diamagnetic, paramagnetic</b> or <b>ferromagnetic</b>. We compare them by M, H, χ and µ_r.", "The hysteresis loop tells us which material is good for an electromagnet and which for a permanent magnet."])

N.h1("1. Introduction")
N.para("Magnetic materials are used in cupboard doors, motors, speakers, computer hard disks, transformers, credit card strips and medical instruments. A nail is not a magnet, but it is attracted by one. A piece of copper is not. This chapter explains why materials behave so differently.")
N.figure(fig["hang"], 9, "Freely suspended magnet and a second magnet")
N.activity("Activity and Try this: freely suspended magnet", ["A bar magnet suspended by an inextensible string comes to rest in the <b>north–south</b> direction. Turned to east–west and released, it turns back. The torque is due to the Earth’s magnetic field.", "Bring another magnet near it. Like poles repel and unlike poles attract.", "The suspended magnet does not rotate continuously. It turns through a certain angle and stops where the torque of the magnetic field is balanced by the restoring torque of the string."])

N.h1("2. Magnetic Dipole in a Uniform Magnetic Field")
N.h2("Torque")
N.figure(fig["torque"], 12, "Equal and opposite forces on the two poles form a couple (p = pole strength)")
N.para("In the last chapter we found the torque on a current loop. A bar magnet of magnetic moment <b>m</b> behaves in the same way:")
N.eqs(r"\vec{\tau}=\vec{m}\times\vec{B},\qquad\tau=mB\sin\theta")
N.para("The net force is zero because the field is uniform. The torque tries to turn <b>m</b> along <b>B</b>. It is maximum (mB) at θ = 90°.")
N.h2("Magnetic potential energy")
N.eqs(r"U_m=\int\tau\,d\theta=\int mB\sin\theta\,d\theta=-mB\cos\theta=-\vec{m}\cdot\vec{B}")
N.figure(fig["ugraph"], 7.6, "Potential energy against the angular position of the magnet")
N.tbl([["θ", "U_m", "Position"], ["0°", "–mB (minimum)", "m is parallel to B: <b>most stable</b>"], ["90°", "0", "m is perpendicular to B"], ["180°", "+mB (maximum)", "m is antiparallel to B: <b>most unstable</b>"]], [3, 5.5, 8.5])
N.h2("Oscillations of a magnet")
N.figure(fig["vibmag"], 6, "Vibration magnetometer")
N.derivation("Period of angular oscillations", ["The magnet is turned through a small angle θ and released. I is its moment of inertia. The magnetic torque is a restoring torque:", r"I\,\frac{d^2\theta}{dt^2}=-mB\sin\theta", "The minus sign shows that the torque is opposite to θ. For a small angle sin θ ≈ θ:", r"\frac{d^2\theta}{dt^2}=-\left(\frac{mB}{I}\right)\theta", "Angular acceleration ∝ –θ. This is an <b>angular S.H.M.</b> with", r"\omega=\sqrt{\frac{mB}{I}},\qquad T=\frac{2\pi}{\omega}=2\pi\sqrt{\frac{I}{mB}}"])
N.para("A <b>vibration magnetometer</b> uses this formula. It is used to find or compare magnetic moments, or to find B.")
N.example("A bar magnet of moment of inertia 500 g cm^2 makes 10 oscillations per minute in a horizontal field of 0.36 gauss. Find its magnetic moment.", ["I = 500 × 10^-3 kg × 10^-4 m^2 = 5 × 10^-5 kg m^2. T = 60/10 = 6 s. B = 0.36 × 10^-4 T.", r"T=2\pi\sqrt{\frac{I}{mB}}\;\Rightarrow\;m=\frac{4\pi^2I}{T^2B}=\frac{4\pi^2\times 5\times 10^{-5}}{36\times 0.36\times 10^{-4}}"], "1.52 A m^2")
N.h2("Poles of a current loop")
N.figure(fig["poles"], 8, "Clock rule for the face of a current loop")
N.para("Look at the face of a loop. If the current is <b>anticlockwise</b>, that face is a <b>north</b> pole. If it is <b>clockwise</b>, that face is a <b>south</b> pole. A magnetic pole never exists alone: every loop has both faces.")

N.h1("3. Origin of Magnetism in Materials")
N.h2("3.1 Magnetic moment of an orbiting electron")
N.figure(fig["electron"], 6.4, "The electron moves anticlockwise, so the current is clockwise. L is upward and m_{orb} is downward")
N.derivation("Orbital magnetic moment", ["An electron moves with speed v in a circle of radius r. Its period is T = 2πr/v. It is equivalent to a current", r"I=\frac{e}{T}=\frac{ev}{2\pi r}", "Magnetic moment = current × area:", r"m_{orb}=I\,(\pi r^2)=\frac{ev}{2\pi r}\,\pi r^2=\frac{1}{2}evr", "The angular momentum is L = m_evr. So", r"m_{orb}=\left(\frac{e}{2m_e}\right)m_evr=\left(\frac{e}{2m_e}\right)L", "The electron is negative, so the two vectors are opposite:", r"\vec{m}_{orb}=-\left(\frac{e}{2m_e}\right)\vec{L}"])
N.box("def", "Gyromagnetic ratio", ["The ratio of the orbital magnetic moment to the angular momentum of the electron:", r"\frac{m_{orb}}{L}=\frac{e}{2m_e}=8.8\times 10^{10}\;\mathrm{C/kg}"])
N.derivation("Bohr magneton", ["According to Bohr’s theory L = nh/2π. So", r"m_{orb}=\frac{e}{2m_e}\,\frac{nh}{2\pi}=n\left(\frac{eh}{4\pi m_e}\right)", "For the first orbit n = 1. This value is the natural unit of magnetic moment, called the <b>Bohr magneton</b>:", r"\mu_B=\frac{eh}{4\pi m_e}=9.274\times 10^{-24}\;\mathrm{A\,m^2}", "(The book prints the unit A/m^2; it is A m^2.)"])
N.h2("3.2 Spin magnetic moment")
N.para("An electron also has a <b>spin angular momentum</b> and a spin magnetic moment. Spin is a quantum property. It should not be pictured as a real rotation. The total magnetic moment of an atom is the vector sum of the orbital and spin moments of all its electrons. The nucleus contributes very little because of its large mass.")
N.figure(fig["spins"], 6, "Two possible orientations of spin in a magnetic field. m_s is opposite to s")
N.box("act", "Do you know? Effective magnetic moments of iron group ions", ["Measured in Bohr magnetons: Fe^{3+} (3d^5) 5.9; Fe^{2+} (3d^6) 5.4; Co^{2+} (3d^7) 4.8; Ni^{2+} (3d^8) 3.2.", "More unpaired electrons give a larger moment."])
N.h2("3.3 Paired and unpaired electrons")
N.para("By Pauli’s exclusion principle, two electrons in the same orbital must have opposite spins. Such <b>paired</b> electrons cancel each other’s magnetic moments. An atom has a net moment only if it has <b>unpaired electrons</b>.")
N.figure(fig["boxes"], 6.8, "Outer shell of chlorine (3s^2 3p^5): one unpaired electron".replace("3s^2 3p^5", "3s² 3p⁵"))
N.tbl([["Atom", "Outer configuration", "Unpaired electrons", "Resultant atomic moment?"], ["Fe", "3d^6 4s^2", "4", "yes"], ["Zn", "3d^{10} 4s^2", "0", "no"], ["He", "1s^2", "0", "no"], ["B", "2s^2 2p^1", "1", "yes"], ["Ni", "3d^8 4s^2", "2", "yes"]], [2.5, 5, 4.5, 5])

N.h1("4. Magnetization and Magnetic Intensity")
N.box("def", "Magnetization (M)", ["The net magnetic moment per unit volume of a material:", r"\vec{M}=\frac{\vec{m}_{net}}{V},\qquad\mathrm{unit:}\;\mathrm{A/m},\;\;[M]=[L^{-1}A]", "The unit is (A m^2)/m^3 = A/m."])
N.derivation("Relation between B, H and M", ["A long solenoid with n turns per metre carries a current I. The field inside, without any material, is", r"B_0=\mu_0nI", "Put a rod of a magnetic material inside. The rod becomes magnetised and adds its own field B_m:", r"B=B_0+B_m,\qquad B_m=\mu_0M", "Define the <b>magnetic intensity</b> (magnetising field) H:", r"H=\frac{B_0}{\mu_0}=nI", r"B=\mu_0(H+M)", "H is due to the external current. M is due to the material. Both are in A/m."])
N.derivation("Susceptibility and permeability", ["For many materials M is proportional to H:", r"M=\chi H,\qquad\chi=\frac{M}{H}", "χ is the <b>magnetic susceptibility</b>. It has no unit. It tells how easily the material is magnetised.", r"B=\mu_0(H+\chi H)=\mu_0(1+\chi)H=\mu_0\mu_rH=\mu H", r"\mu_r=1+\chi=\frac{\mu}{\mu_0},\qquad\mu=\mu_0(1+\chi)", "µ_r is the <b>relative permeability</b> (no unit). µ = B/H is the <b>permeability</b> of the material (T m/A)."])
N.tbl([["Quantity", "Symbol", "SI unit"], ["Magnetic field (induction)", "B", "T (Wb/m^2)"], ["Magnetic intensity", "H", "A/m"], ["Magnetization", "M", "A/m"], ["Susceptibility", "χ", "no unit"], ["Relative permeability", "µ_r", "no unit"], ["Permeability", "µ", "T m/A"]], [7, 4, 6])
N.example("The region inside a current carrying toroid winding is filled with aluminium of susceptibility χ = 2.3 × 10^-5. What is the percentage increase in the magnetic field?", [r"B_0=\mu_0H,\qquad B=\mu_0(1+\chi)H", r"\frac{B-B_0}{B_0}\times 100=\chi\times 100=2.3\times 10^{-5}\times 100"], "0.0023 %")
N.h2("Values of susceptibility at room temperature")
N.tbl([["Diamagnetic", "χ", "Paramagnetic", "χ"], ["Silicon", "–4.2 × 10^–6", "Aluminium", "2.3 × 10^–5"], ["Bismuth", "–1.66 × 10^–5", "Calcium", "1.9 × 10^–5"], ["Copper", "–9.8 × 10^–6", "Chromium", "2.7 × 10^–4"], ["Diamond", "–2.2 × 10^–5", "Lithium", "2.1 × 10^–5"], ["Gold", "–3.6 × 10^–5", "Magnesium", "1.2 × 10^–5"], ["Lead", "–1.7 × 10^–5", "Niobium", "2.6 × 10^–5"], ["Mercury", "–2.9 × 10^–5", "Oxygen", "2.1 × 10^–6"], ["Nitrogen", "–5.0 × 10^–9", "Platinum", "2.9 × 10^–4"]], [4.2, 4.3, 4.2, 4.3])
N.tbl([["Material", "Range of χ", "µ_r"], ["Diamagnetic", "–10^–3 to –10^–5", "slightly less than 1"], ["Paramagnetic", "0 to 10^–3", "slightly more than 1"], ["Ferromagnetic", "10^2 to 10^3", "much more than 1"], ["Superconductor", "–1 (perfect diamagnet)", "0"]], [5, 6.5, 5.5])

N.h1("5. Diamagnetism")
N.box("def", "Diamagnetic materials", "Materials which are weakly repelled by a magnet. Their atoms have <b>no net magnetic moment</b>, because all the electrons are paired. Examples: copper, gold, bismuth, lead, water, silicon, nitrogen.")
N.figure(fig["diapair"], 10, "Effect of a field on two electrons orbiting in opposite senses (I = current, I_i = induced current)")
N.derivation("Origin of diamagnetism", ["Take two electrons revolving in opposite senses in the same atom. Without a field their moments cancel.", "Apply a field B. By <b>Lenz’s law</b> an induced current appears in each orbit which opposes the change of flux.", "Orbit (a), with m along B: the current decreases, so m decreases.", "Orbit (b), with m opposite to B: the current increases, so m increases.", "The two moments no longer cancel. The atom gets a small net moment <b>opposite to B</b>."])
N.para("This effect occurs in <b>all</b> materials. In paramagnetic and ferromagnetic materials it is hidden by the much stronger effect of the permanent atomic moments.")
N.figure(fig["lines3"], 12.4, "Field lines near a diamagnetic and a paramagnetic rod (drawn with exaggerated χ)")
N.h2("Properties")
N.bullets(["In a uniform field the lines are pushed out of the material. B inside is slightly less than outside.", "In a non-uniform field it moves from the stronger part to the weaker part.", "A thin rod suspended in a uniform field sets itself <b>perpendicular</b> to the field.", "A diamagnetic liquid in a U tube goes <b>down</b> in the limb placed between the poles.", "χ is small and negative. It does not depend on temperature. µ_r < 1."])
N.figure(fig["utube"], 10.8, "Liquid in a U tube with one limb between the poles of a magnet")
N.box("act", "Try this: water and a magnet", ["Float a small test tube containing water on a piece of wood in a tray of water. Bring a strong magnet near it.", "The tube moves slowly away, because water is weakly diamagnetic. The effect is very small, so a strong magnet and still water are needed. Repeat with the empty tube to compare."])
N.box("act", "Do you know? Meissner effect", ["When a superconductor (χ = –1) is placed in a magnetic field, the field lines are completely expelled. This perfect diamagnetism is called the <b>Meissner effect</b>. B = µ_0(1 – 1)H = 0 inside."])

N.h1("6. Paramagnetism")
N.box("def", "Paramagnetic materials", "Materials which are weakly attracted by a magnet. Their atoms have <b>unpaired electrons</b> and a permanent magnetic moment. Examples: aluminium, platinum, chromium, oxygen, calcium, lithium.")
N.figure(fig["para"], 12.4, "Atomic dipoles of a paramagnetic material")
N.bullets(["<b>No field:</b> thermal motion keeps the atomic dipoles in random directions. The net magnetization is zero.", "<b>Field applied:</b> the dipoles tend to align along B. Thermal agitation opposes it, so the alignment is partial.", "<b>Strong field and low temperature:</b> the alignment becomes nearly complete (saturation).", "<b>Field removed:</b> the magnetization disappears."])
N.h2("Properties")
N.bullets(["The lines crowd slightly into the material. B inside is slightly more than outside.", "In a non-uniform field it moves from the weaker part to the stronger part.", "A thin rod sets itself <b>parallel</b> to the field.", "A paramagnetic liquid in a U tube <b>rises</b> in the limb placed between the poles.", "χ is small and positive. It decreases when the temperature rises. µ_r is slightly more than 1."])
N.derivation("Curie’s law", ["The magnetization of a paramagnetic sample is directly proportional to the external field and inversely proportional to the absolute temperature:", r"M\propto\frac{B_{ext}}{T}\;\Rightarrow\;M=C\,\frac{B_{ext}}{T}", "C is the Curie constant. With B_{ext} = µ_0H:", r"\chi=\frac{M}{H}=C\,\frac{\mu_0}{T}\;\Rightarrow\;\chi\propto\frac{1}{T}", "The law fails for very large fields or very low temperatures, when saturation is near."])
N.box("act", "Use your brain power: diamagnetic or paramagnetic?", ["Unpaired electrons: H (1), O (2), Fe (4), F (1) → the atoms have a moment.", "All paired: Zn, Ar, He → diamagnetic.", "<b>Oxygen gas:</b> the O_2 molecule has an even number of electrons (16) but two of them are unpaired. So oxygen gas is paramagnetic."])

N.h1("7. Ferromagnetism")
N.box("def", "Ferromagnetic materials", "Materials which are strongly attracted by a magnet and can be permanently magnetised. Examples: iron, cobalt, nickel, gadolinium and their alloys.")
N.h2("Domain theory")
N.para("Ferromagnetic atoms have permanent moments. A strong interaction called <b>exchange interaction</b> makes neighbouring moments parallel, even without an external field. It is a quantum effect, and much stronger than the ordinary dipole–dipole interaction. The regions of parallel moments are called <b>domains</b>.")
N.bullets(["Size of a domain: about 10^–6 m to 10^–4 m. It contains 10^{10} to 10^{17} atoms.", "Two domains are separated by a boundary called the <b>domain wall</b>.", "In an unmagnetised piece the domains point in random directions. The total moment is zero."])
N.figure(fig["domains"], 11.6, "Domains without and with an external field")
N.para("<b>When a field is applied:</b> domains along the field grow, and other domains turn towards the field. This is called flipping or <b>domain rotation</b>. In a strong field all domains join into one giant domain. This is saturation.")
N.para("<b>When the field is removed:</b> the domains do not return fully to the old positions. The material keeps some magnetization. This property is used to make permanent magnets.")
N.example("A domain in iron is a cube of side 1 µm. Molar mass 55 g/mol, density 7.9 g/cm^3 and moment of each atom 9.27 × 10^-24 A m^2. Find the number of atoms, the maximum dipole moment and the magnetization of the domain.", ["V = (10^-6)^3 = 10^-18 m^3 = 10^-12 cm^3. Mass = 7.9 × 10^-12 g.", r"N=\frac{7.9\times 10^{-12}\times 6.023\times 10^{23}}{55}=8.65\times 10^{10}", r"m_{max}=8.65\times 10^{10}\times 9.27\times 10^{-24}=8.0\times 10^{-13}\;\mathrm{A\,m^2}", r"M=\frac{m_{max}}{V}=\frac{8.0\times 10^{-13}}{10^{-18}}=8.0\times 10^5\;\mathrm{A/m}"], "8.65 × 10^{10} atoms; 8 × 10^-13 A m^2; 8 × 10^5 A/m (in one line the book prints 8.56 by mistake)")
N.box("act", "Other types of magnetic order", ["<b>Antiferromagnetic:</b> neighbouring moments are equal and opposite, so the net moment is zero (MnO).", "<b>Ferrimagnetic:</b> opposite moments are unequal, so a net moment remains (ferrites, magnetite Fe_3O_4).", "<b>Spin glass:</b> moments are frozen in random directions at low temperature."])
N.h2("Effect of temperature: Curie temperature")
N.figure(fig["curie"], 7.2, "Susceptibility of a ferromagnetic material against temperature")
N.para("When a ferromagnet is heated, thermal agitation disturbs the alignment of its atomic moments. At a certain temperature the domain structure is completely destroyed. The material then becomes <b>paramagnetic</b>.")
N.box("def", "Curie temperature (T_C)", ["The temperature above which a ferromagnetic material becomes paramagnetic. Above it the susceptibility follows the <b>Curie–Weiss law</b>:", r"\chi=\frac{C}{T-T_C},\qquad T>T_C"])
N.tbl([["Material", "Cobalt", "Iron", "Fe_2O_3", "Nickel", "Gadolinium"], ["T_C (K)", "1394", "1043", "893", "631", "317"]], [3.5, 2.7, 2.7, 2.7, 2.7, 2.7])

N.h1("8. Hysteresis")
N.para("Put a ferromagnetic rod in a solenoid. Increase, decrease and reverse the current. Plot B in the rod against H. The curve is a closed loop.")
N.figure(fig["hyst"], 9, "Hysteresis loop of a ferromagnetic material")
N.tbl([["Part of the curve", "What happens"], ["O to a (dashed)", "H increases from zero. B increases slowly, then quickly, then becomes nearly constant. At a the material is <b>saturated</b>."], ["a to b", "H is reduced to zero. B does not become zero. Ob is the retained field."], ["b to c", "H is reversed. B becomes zero at c."], ["c to d", "H increases in the reverse direction up to the opposite saturation."], ["d to e to f to a", "H is brought back to zero and increased in the first direction. The loop closes."]], [4.5, 12.5])
N.box("def", "Important terms", ["<b>Hysteresis:</b> the lagging of B behind H when a ferromagnetic material is taken through a cycle of magnetization.", "<b>Retentivity (remanence):</b> the value of B remaining in the material when H is reduced to zero (Ob).", "<b>Coercivity:</b> the reverse magnetising field H needed to reduce B to zero (Oc)."])
N.bullets(["B is not a single valued function of H. It depends on the past history of the sample.", "<b>The area of the loop is the energy lost as heat per unit volume in each cycle.</b>", "This is similar to the stress–strain hysteresis of rubber studied in Std XI."])
N.figure(fig["hardsoft"], 10.4, "Loops of hard and soft magnetic materials")
N.tbl([["", "Soft magnetic material", "Hard magnetic material"], ["Example", "soft iron, silicon steel, Permalloy", "steel, Alnico, neodymium magnets"], ["Loop", "narrow, small area", "wide, large area"], ["Coercivity", "low", "high"], ["Retentivity", "low", "high"], ["Magnetising and demagnetising", "easy", "difficult"], ["Energy loss per cycle", "small", "large"], ["Use", "electromagnets, transformer cores", "permanent magnets"]], [4.6, 6.2, 6.2])

N.h1("9. Permanent Magnets and Electromagnets")
N.figure(fig["emagnet"], 8, "An electromagnet")
N.tbl([["Permanent magnet", "Electromagnet"], ["Material: high retentivity, high coercivity, high Curie temperature", "Core: high permeability, low retentivity, low coercivity"], ["Keeps its magnetism for a long time", "Works only when the current flows"], ["Strength is fixed", "Strength can be changed by the current or the number of turns"], ["Poles are fixed", "Poles are reversed by reversing the current"], ["Loudspeakers, galvanometers, compass, small motors", "Cranes, electric bells, relays, MRI, maglev trains"]], [8.5, 8.5])
N.para("A permanent magnet is made by placing a steel rod in a solenoid and passing a strong current, or by rubbing it with a strong magnet in one direction only.")

N.h1("10. Magnetic Shielding")
N.figure(fig["shield"], 8.4, "A soft iron ring in a magnetic field (calculated lines)")
N.para("Put a soft iron ring in a magnetic field. The permeability of iron is very high, so most of the lines pass through the iron and very few enter the hollow space. The space inside is protected from the external field. This is called <b>magnetic shielding</b>. Sensitive instruments, watches and electron microscopes are kept in soft iron cases.")
N.box("act", "Do you know? Other types of shielding", ["<b>Electrical:</b> insulation on wires acts as a barrier for current. A hollow metal cage shields from electric fields.", "<b>Acoustic:</b> sound absorbing walls of a recording studio keep outside noise away."])

N.h1("11. Comparison of Magnetic Materials")
N.tbl([["Property", "Diamagnetic", "Paramagnetic", "Ferromagnetic"], ["Atomic moment", "zero", "permanent, random", "permanent, in domains"], ["In a magnetic field", "weakly repelled", "weakly attracted", "strongly attracted"], ["χ", "small, negative", "small, positive", "large, positive"], ["µ_r", "less than 1", "slightly more than 1", "much more than 1"], ["Effect of temperature", "none", "χ ∝ 1/T", "becomes paramagnetic above T_C"], ["Rod in a uniform field", "perpendicular to B", "parallel to B", "parallel to B, quickly"], ["In a non-uniform field", "moves to the weaker part", "moves to the stronger part", "moves strongly to the stronger part"], ["Hysteresis", "no", "no", "yes"], ["Examples", "Cu, Au, Bi, water", "Al, Pt, O_2, Cr", "Fe, Co, Ni, Gd"]], [3.8, 4.2, 4.4, 4.6])

N.h1("12. Textbook Exercise – Answers")
N.h2("Q1. Multiple choice questions")
N.qa([("(i) Earth’s field inside a hollow iron box", "The lines pass through the iron. The field inside is practically zero. <b>(D) zero</b>. (Strictly, a very small field remains.)"),
      ("(ii) Soft iron for a transformer core", "<b>(A) low coercivity and low retentivity</b>"),
      ("(iii) Correct for diamagnetic materials", "µ_r < 1, χ is small and negative, and it does not depend on temperature. <b>(D) all of above</b>"),
      ("(iv) Magnet broken into two halves of half length; T′/T", "Mass and length are halved, so I′ = I/8. The magnetic moment is m/2. T′/T = √[(1/8)/(1/2)] = <b>(B) 1/2</b>"),
      ("(v) H = 360 A/m, B = 0.6 T; permeability", "µ = B/H = 0.6/360 = <b>(C) 1/600 T m/A</b>")])
N.h2("Q2. Answer in brief")
N.qa([("(i) Property of soft iron useful for an electromagnet", "High permeability with low retentivity and low coercivity. It is magnetised quickly, and loses its magnetism as soon as the current is stopped."),
      ("(ii) Ferromagnetic material above the Curie temperature", "The domains break up and it becomes paramagnetic."),
      ("(iii) Retentivity and coercivity of a permanent magnet", "Both should be <b>high</b>. High retentivity makes the magnet strong. High coercivity protects it from stray fields and rough handling."),
      ("(iv) Curie law", "M = CB/T, so χ ∝ 1/T. See section 6."),
      ("(v) Orbital magnetic moment of an electron", "m_{orb} = ½evr = (e/2m_e)L. See section 3.1."),
      ("(vi) What does the hysteresis loop represent?", "It shows the variation of B with H in one full cycle. It gives the retentivity and coercivity. Its area gives the energy lost per unit volume in one cycle."),
      ("(vii) One application of an electromagnet", "<b>Crane in a scrap yard:</b> when the current is on, the soft iron core becomes a strong magnet and lifts iron pieces. When the current is off, the pieces drop.")])
N.h2("Q3 to Q11. Numerical problems")
N.qa([("Q3. Plate 10 cm × 0.5 cm × 0.2 cm, H = 0.5 × 10^4 A/m, moment 5 A m^2. Find B.", ["V = 1 cm^3 = 10^-6 m^3. M = 5/10^-6 = 5 × 10^6 A/m.", r"B=\mu_0(H+M)=4\pi\times 10^{-7}\,(0.005+5)\times 10^6=6.29\;\mathrm{Wb/m^2}", "The book gives 0.634 Wb/m^2. That needs M = 5 × 10^5 A/m, that is, a volume of 10^-5 m^3 or a moment of 0.5 A m^2. With the printed data the answer is <b>6.29 Wb/m^2</b>."]),
      ("Q4. Area 0.25 cm^2, H = 4000 A/m, flux 25 × 10^-6 Wb.", ["B = φ/A = 25 × 10^-6/(0.25 × 10^-4) = 1 T.", "(a) µ_r = B/(µ_0H) = 1/(4π × 10^-7 × 4000) = <b>199</b>", "(b) χ = µ_r – 1 = <b>198</b>", "(c) M = χH = <b>7.92 × 10^5 A/m</b>"]),
      ("Q5. Work for 90° is n times the work for 60°.", "W = mB(1 – cos θ). W_{90} = mB and W_{60} = mB/2. <b>n = 2</b>"),
      ("Q6. r = 5.3 × 10^-11 m, v = 2 × 10^6 m/s.", ["m_{orb} = ½evr = ½ × 1.6 × 10^-19 × 2 × 10^6 × 5.3 × 10^-11 = <b>8.48 × 10^-24 A m^2</b>", "L = m_evr = 9.1 × 10^-31 × 2 × 10^6 × 5.3 × 10^-11 = <b>9.65 × 10^-35 N m s</b>"]),
      ("Q7. 2.0 × 10^{26} atoms/m^3, 1.5 × 10^-23 A m^2 each, 27 °C, 3 T.", ["(a) M_{max} = 2 × 10^{26} × 1.5 × 10^-23 = <b>3.0 × 10^3 A/m</b>", "(b) Thermal energy = (3/2)k_BT = 6.2 × 10^-21 J. Magnetic energy mB = 4.5 × 10^-23 J. The thermal energy is about 138 times larger, so the dipoles cannot be aligned. <b>No</b>, saturation is not possible."]),
      ("Q8. m = 2 × 10^-2 A m^2, I = 7.2 × 10^-7 kg m^2, 10 oscillations in 6 s.", ["T = 0.6 s.", r"B=\frac{4\pi^2I}{mT^2}=\frac{4\pi^2\times 7.2\times 10^{-7}}{2\times 10^{-2}\times 0.36}", "= <b>39.48 × 10^-4 Wb/m^2</b>"]),
      ("Q9. 700 gauss, 30°, torque 0.014 N m.", ["m = τ/(B sin θ) = 0.014/(0.07 × 0.5) = <b>0.4 A m^2</b>", "Work from 0° to 180° = 2mB = 2 × 0.4 × 0.07 = <b>0.056 J</b>. (The book prints 0.048 J, but these data give 0.056 J.)"]),
      ("Q10. Weight 0.2 g on one end, pole strength 20 A m. Find B_V.", ["Let the half length be ℓ. The vertical forces pB_V on the two poles form a couple of moment 2pB_Vℓ. The weight gives the moment mgℓ.", "B_V = mg/(2p) = 0.2 × 10^-3 × 9.8/(2 × 20) = <b>4.9 × 10^-5 T</b>"]),
      ("Q11. χ at 27 °C; at what temperature is it χ/3?", "χ ∝ 1/T, so T_2 = 3 × 300 = 900 K = <b>627 °C</b>")])

N.h1("13. Quick Revision")
N.tbl([["Topic", "Formula or fact"], ["Torque, energy", "τ = mB sin θ; U = –mB cos θ"], ["Oscillation", "T = 2π√(I/mB)"], ["Work from θ_1 to θ_2", "mB(cos θ_1 – cos θ_2)"], ["Orbital moment", "½evr = (e/2m_e)L"], ["Bohr magneton", "eh/4πm_e = 9.274 × 10^–24 A m^2"], ["Magnetization", "M = m_{net}/V = χH"], ["Field in a material", "B = µ_0(H + M) = µ_0µ_rH"], ["Permeability", "µ_r = 1 + χ"], ["Curie law; Curie–Weiss law", "χ = Cµ_0/T; χ = C/(T – T_C)"], ["Retentivity; coercivity", "B at H = 0; reverse H for B = 0"], ["Area of the loop", "energy lost per unit volume per cycle"]], [6, 11])
N.box("exam", "CET / NEET / JEE corner", ["Magnet cut <b>perpendicular</b> to its length into n equal parts: moment m/n, period T/n for each part.", "Magnet cut <b>along</b> its length into n equal parts: moment m/n, but the period stays T.", "Two magnets together, like poles on the same side (sum) and on opposite sides (difference): m_1/m_2 = (T_d^2 + T_s^2)/(T_d^2 – T_s^2).", "Hysteresis loss per second = volume × area of the loop × frequency.", "For a superconductor χ = –1 and µ_r = 0.", "Diamagnetism is universal. It is present in every material."])

N.h1("14. Practice MCQs"); N.n = 0
N.mcqs([("The potential energy of a magnet in a uniform field is minimum when θ is", ["0°", "45°", "90°", "180°"], "a"),
        ("The gyromagnetic ratio of an electron is", ["e/m_e", "e/2m_e", "2e/m_e", "m_e/2e"], "b"),
        ("The unit of magnetization is", ["A m^2", "A/m", "T", "Wb"], "b"),
        ("The susceptibility of a superconductor is", ["0", "1", "–1", "infinite"], "c"),
        ("Which of these is paramagnetic?", ["Copper", "Water", "Aluminium", "Bismuth"], "c"),
        ("For a paramagnetic material χ is proportional to", ["T", "1/T", "T^2", "T^0"], "b"),
        ("Above the Curie temperature a ferromagnet becomes", ["diamagnetic", "paramagnetic", "a superconductor", "non-magnetic"], "b"),
        ("A material suitable for a permanent magnet has", ["low retentivity, low coercivity", "high retentivity, high coercivity", "high retentivity, low coercivity", "low retentivity, high coercivity"], "b"),
        ("If µ_r = 1.00002, χ is", ["1.00002", "2 × 10^{–5}", "–2 × 10^{–5}", "0"], "b"),
        ("A diamagnetic rod suspended in a uniform field comes to rest", ["parallel to B", "perpendicular to B", "at 45° to B", "in any direction"], "b"),
        ("Diamagnetism is explained by", ["domain theory", "Lenz’s law", "Curie’s law", "Coulomb’s law"], "b"),
        ("If the moment of inertia of a vibrating magnet becomes 4 times, its period becomes", ["2 times", "4 times", "half", "one fourth"], "a")])
N.answer_key()
finish(N, "P12_Ch11_Magnetic_Materials", "Magnetic Materials – Notes", ["freely suspended", "Torque", "Magnetic potential energy", "most stable", "angular S.H.M.", "vibration magnetometer", "clockwise", "Orbital magnetic moment", "Gyromagnetic ratio", "Bohr magneton", "Spin", "Pauli", "unpaired electrons", "Magnetization", "magnetic intensity", "magnetic susceptibility", "relative permeability", "Diamagnetic", "Lenz’s law", "U tube", "Meissner effect", "Paramagnetic", "Curie’s law", "saturation", "Ferromagnetic", "exchange interaction", "domain wall", "domain rotation", "Antiferromagnetic", "Ferrimagnetic", "Spin glass", "Curie temperature", "Curie–Weiss law", "Hysteresis", "Retentivity", "Coercivity", "Hard magnetic material", "Electromagnet", "Permanent magnet", "magnetic shielding", "Acoustic"])
