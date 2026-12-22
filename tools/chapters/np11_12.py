"""Gurukul NOTES – Physics XI, Ch 12 Magnetism."""
import tempfile, math
from pn import *
import np11_12_figs as F
T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- verification ----------------
near = lambda a, b, r=0.005: abs(a - b) <= r * abs(b)
k = 1e-7
assert near(k * 2 * .5 / .008, 1.25e-5) and near(k * .5 / .008, .625e-5) and near(4e-5 * 6.4e6**3 / k, 1.05e23) and near(3.5e-5 / (k * math.sqrt(2)), 247.5)
th = math.degrees(math.atan(math.sqrt(2))); assert near(th, 54.736) and near(3 * math.cos(math.radians(th))**2 + 1, 2)
m = 200 * .05; assert near(100 * k * 2 * m / .2**3, 2.5e-2) and near(100 * k * 2 * m * .2 / (.04 - .025**2)**2, 2.58e-2)
assert near(math.cos(math.radians(30)), .866) and near(math.degrees(math.atan(.866)), 40.9) and near(math.hypot(2e-7, 1e-7), math.sqrt(5) * 1e-7)

N = PNotes("PHYSICS – XI", "Ch12", class_label="11")
N.title("Chapter 12 : Magnetism", "Complete notes for HSC Board (Std XI)  •  with CET / NEET / JEE points")
N.box("key", "Chapter at a glance", ["Magnetic lines of force form <b>closed loops</b>; B = φ/A.", "Bar magnet is a <b>magnetic dipole</b>: m = q_m(2l). Axis: B = (µ_0/4π)(2m/r^3). Equator: B = (µ_0/4π)(m/r^3).", "Any point: B = (µ_0/4π)(m/r^3)√(3cos^2θ + 1).", "<b>Gauss’ law of magnetism</b>: net magnetic flux through a closed surface is zero, so monopoles do not exist.", "<b>Earth’s magnetism</b>: declination, dip and horizontal component."])

N.h1("1. Introduction")
N.para("Magnets were known before 600 B.C., but the subject was understood only in modern times.")
N.tbl([["Scientist", "Contribution"], ["William Gilbert (1544–1603)", "first systematic study of magnetism; found that the Earth is a weak magnet"], ["Hans Oersted (1777–1851)", "suggested the link between electricity and magnetism"], ["James Clerk Maxwell (1831–1879)", "proved that electricity and magnetism are two aspects of the same force field"]], [5.5, 11.5])
N.h2("Facts about magnets")
N.bullets(["Every magnet, whatever its size or shape, has <b>two poles</b>: north (N) and south (S).", "If a magnet is broken, each piece is a complete, somewhat weaker magnet. An isolated pole (<b>magnetic monopole</b>) has never been found.", "Like poles repel; unlike poles attract.", "A freely suspended magnet settles in the geographic <b>north–south</b> direction. The end pointing north is its N pole."])
N.figure(fig["cut"], 14.6, "Cutting a bar magnet: poles always stay in pairs")
N.box("exam", "Pole strength after cutting", ["Pole strength depends on the <b>area</b> of the end face.", "Cut across the length: area same, so q_m same; length half; m becomes m/2.", "Cut along the length: area half, so q_m/2; length same; m becomes m/2."])

N.h1("2. Magnetic Lines of Force and Magnetic Field")
N.para("Lines of force are drawn to picture the magnetic field around a magnet. Outside the magnet they go from N to S; inside, they go from S to N.")
N.figure(fig["lines3"], 15.6, "Lines of force of a bar magnet, a solenoid and an electric dipole. The dashed ovals are closed Gaussian surfaces (section 5)")
N.h2("Properties of magnetic lines of force")
N.numbered(["They form <b>closed loops</b>. (Electric lines start on a positive charge and end on a negative charge; they do not close.)", "The <b>tangent</b> at a point gives the direction of the net magnetic field B there.", "The <b>number of lines per unit area</b>, normal to the surface, gives the magnitude of B. Crowded lines mean a strong field.", "They <b>never intersect</b>. At a crossing, B would have two directions at one point, which is impossible."])
N.activity("Tracing the field with a compass", ["Fix a bar magnet on a sheet of paper and place a small compass needle near it.", "Mark the two ends of the needle, move it to the next position, and repeat.", "The needle always lies along B, so joining the marks gives a line of force."])
N.box("def", "Magnetic flux and magnetic field", ["<b>Magnetic flux (φ):</b> the number of lines of force crossing a surface. SI unit <b>weber (Wb)</b>.", "<b>Magnetic field (B):</b> flux per unit area, for a uniform field normal to the area. SI unit <b>tesla (T)</b> = Wb/m^2.", "1 tesla = 10^4 gauss."])
N.eqs(r"B=\frac{\phi}{A}")
N.para("Lines of force are only a picture. B is defined properly by the Lorentz force law (Std XII). In this chapter B is called the <b>magnetic field</b>, not “magnetic induction”.")

N.h1("3. The Bar Magnet")
N.figure(fig["bar"], 12.6, "Parts of a bar magnet")
N.tbl([["Term", "Meaning"], ["Pole strength (q_m)", "+q_m at N, –q_m at S. SI unit <b>A m</b>"], ["Magnetic length (2l)", "distance between the two poles. The poles lie slightly inside the ends: <b>magnetic length = (5/6) × geometric length</b>"], ["Axis", "the line through both poles. A magnet has only one axis"], ["Equator", "a line through the centre, perpendicular to the axis"], ["Equatorial plane", "the plane containing all the equators"], ["Equatorial circle", "all points of the equatorial plane at the same distance from the centre. The “equator” of Geography is really such a circle"]], [4.5, 12.5])
N.box("def", "Magnetic dipole moment (m)", ["Two equal and opposite poles a small distance apart form a <b>magnetic dipole</b>.", "<b>m = q_m (2l)</b>, a vector directed from <b>S to N</b> inside the magnet. SI unit <b>A m^2</b>."])
N.h2("The electrostatic analogue")
N.para("Maxwell suggested that magnetism can be studied like electrostatics. Replace charge q by pole strength q_m, E by B, p by m, and 1/4πε_0 by µ_0/4π. Here µ_0 = 4π × 10^-7 T m/A, so µ_0/4π = 10^-7.")
N.tbl([["Quantity", "Electrostatics", "Magnetism"], ["Basic quantity", "charge q", "magnetic pole q_m"], ["Field", "E", "B"], ["Constant", "1/4πε_0", "µ_0/4π"], ["Dipole moment", "p = q(2l), from – to +", "m = q_m(2l), from S to N"], ["Force", "F = qE", "F = q_m B"], ["Energy of a dipole", "U = –p·E", "U = –m·B"], ["Coulomb’s law", "F = (1/4πε_0) q_1q_2/r^2", "no analogous law, as monopoles do not exist"], ["Axial field (short dipole)", "2p/4πε_0r^3, along p", "µ_0(2m)/4πr^3, along m"], ["Equatorial field (short dipole)", "p/4πε_0r^3, opposite to p", "µ_0m/4πr^3, opposite to m"]], [5, 6, 6])
N.h2("Bar magnet in a uniform field: torque and energy")
N.bullets(["Forces q_mB on the two poles are equal and opposite, so the net force is zero. They form a couple.", "Torque: <b>τ = mB sin θ</b>. It turns m towards B. This is why a compass needle sets along the field.", "Energy: <b>U = –mB cos θ</b>. Least when m is along B (stable); greatest when opposite (unstable).", "In a <b>non-uniform</b> field the two forces are unequal, so there is a net force as well as a torque. This is how a magnet pulls a nail."])

N.h1("4. Magnetic Field due to a Bar Magnet")
N.figure(fig["axeq"], 15.4, "Field on the axis and on the equator")
N.derivation("Field at a point on the axis", ["P is at distance r from the centre O. It is (r – l) from N and (r + l) from S. Using the analogy, the field of a pole is (µ_0/4π)(q_m/distance^2). The N pole pushes and the S pole pulls, so the two fields are opposite:", r"B_a=\frac{\mu_0}{4\pi}\,q_m\left[\frac{1}{(r-l)^2}-\frac{1}{(r+l)^2}\right]=\frac{\mu_0}{4\pi}\,q_m\,\frac{4rl}{(r^2-l^2)^2}", "Put m = q_m(2l):", r"B_a=\frac{\mu_0}{4\pi}\,\frac{2mr}{(r^2-l^2)^2}", "For a short magnet, r is much greater than l, so l^2 is neglected:", r"B_a=\frac{\mu_0}{4\pi}\,\frac{2m}{r^3}", "Its direction is along m."])
N.derivation("Field at a point on the equator", ["P is at distance r from O on the equator. OS = ON = l, so P is equally far from both poles:", r"NP=SP=\sqrt{r^2+l^2}", "The two fields are equal in magnitude. Components perpendicular to the axis cancel; components parallel to the axis add. If β is the angle at each pole, cos β = l/NP:", r"B_{eq}=2\times\frac{\mu_0}{4\pi}\,\frac{q_m}{r^2+l^2}\times\frac{l}{\sqrt{r^2+l^2}}=\frac{\mu_0}{4\pi}\,\frac{m}{(r^2+l^2)^{3/2}}", "For a short magnet:", r"\vec{B}_{eq}=-\,\frac{\mu_0}{4\pi}\,\frac{\vec{m}}{r^3}", "The negative sign shows that this field is <b>opposite</b> to m."])
N.box("remember", "At the same distance from a short magnet", "<b>B_{axis} = 2B_{eq}</b>. Both fall as 1/r^3, faster than the field of a single pole (1/r^2).")
N.h2("Field at an arbitrary point")
N.figure(fig["arbit"], 10.6, "Resolving m to find the field at any point P")
N.derivation("Magnitude and direction of B", ["Let the position vector r of P make angle θ with m. Resolve m about the centre O into <b>m cos θ along r</b> and <b>m sin θ perpendicular to r</b>.", "For the component m cos θ, P is an axial point:", r"B_a=\frac{\mu_0}{4\pi}\,\frac{2m\cos\theta}{r^3}\qquad(\mathrm{along}\ m\cos\theta)", "For the component m sin θ, P is an equatorial point:", r"B_{eq}=\frac{\mu_0}{4\pi}\,\frac{m\sin\theta}{r^3}\qquad(\mathrm{opposite\ to}\ m\sin\theta)", "The two are at right angles, so", r"B=\sqrt{B_a^2+B_{eq}^2}=\frac{\mu_0}{4\pi}\,\frac{m}{r^3}\sqrt{(2\cos\theta)^2+(\sin\theta)^2}", "As sin^2θ = 1 – cos^2θ:", r"B=\frac{\mu_0}{4\pi}\,\frac{m}{r^3}\sqrt{3\cos^2\theta+1}", "If B makes angle α with r:", r"\tan\alpha=\frac{B_{eq}}{B_a}=\frac{1}{2}\tan\theta", "The angle between B and m is then (θ + α)."])
N.bullets(["Check: θ = 0 gives the axial field 2m/r^3; θ = 90° gives the equatorial field m/r^3 (each × µ_0/4π)."])
N.example("A short magnetic dipole has m = 0.5 A m^2. Find B at 20 cm from its centre (i) on the axis (ii) on the equator. (Example 12.1)", ["B_a = 10^-7 × 2 × 0.5/(0.2)^3 = 10^-7/(8 × 10^-3)", "B_{eq} = B_a/2"], "(i) 1.25 × 10^-5 Wb/m^2;  (ii) 0.625 × 10^-5 Wb/m^2")

N.h1("5. Gauss’ Law of Magnetism")
N.box("def", "Statement", "The net magnetic flux through any closed (Gaussian) surface is <b>zero</b>.")
N.eqs(r"\Phi_B=\oint\vec{B}\cdot d\vec{S}=0\qquad\qquad\mathrm{compare:}\quad\Phi_E=\oint\vec{E}\cdot d\vec{S}=\frac{q}{\varepsilon_0}")
N.h2("Explanation using the lines of force (Fig. 2)")
N.bullets(["<b>Surface (i)</b> encloses no pole and no charge. As many lines enter as leave, so the net flux is zero in all three cases.", "<b>Surface (ii), magnet and solenoid:</b> it surrounds the N end. Lines leave from outside the magnet, but the same number enter through the body of the magnet, because lines are closed loops. Even a thin slice of a magnet has both poles. Net flux is zero.", "<b>Surface (ii), electric dipole:</b> it encloses a net positive charge. Lines only come out, so there is a net outward flux q/ε_0."])
N.box("key", "Conclusion", "An isolated electric charge exists, but an <b>isolated magnetic pole does not exist</b>. The smallest unit in magnetism is a dipole.")

N.h1("6. Earth’s Magnetism")
N.para("A freely suspended magnet always sets nearly north–south. So there is a magnetic field everywhere on the Earth. This is called <b>terrestrial magnetism</b>. It is very useful in navigation. If the needle can also turn about a horizontal axis, it settles inclined to the horizontal in the vertical N–S plane.")
N.figure(fig["earth"], 11.0, "Earth as a huge magnet. Lines leave the southern half and enter the northern half")
N.box("remember", "Do not mix the names", "The compass N pole points north because the Earth’s <b>S pole</b> (of the imaginary magnet) lies below north Canada. The Earth’s magnetic <b>N pole</b> lies below Antarctica.")
N.tbl([["Term", "Meaning"], ["Geographic axis", "the axis about which the Earth rotates"], ["Magnetic axis (MM')", "the line joining the Earth’s magnetic N and S poles"], ["Magnetic equator (AA')", "the great circle in the plane perpendicular to the magnetic axis. It passes near Thiruvananthapuram"], ["Geographic meridian", "the vertical plane at a place passing through the <b>geographic axis</b>"], ["Magnetic meridian", "the vertical plane at a place passing through the <b>magnetic axis</b>. The Earth’s resultant field always lies in this plane"]], [4.8, 12.2])
N.para("<i>(The book’s line says the geographic meridian is “perpendicular to geographic axis”. It should be “passing through” the axis, as its own Fig. 12.6 shows.)</i>")
N.h2("Magnetic elements of the Earth")
N.figure(fig["decl"], 15.4, "Declination and angle of dip")
N.box("def", "The three elements", ["<b>Magnetic declination (α):</b> the angle between the geographic meridian and the magnetic meridian at a place.", "<b>Magnetic inclination or angle of dip (φ):</b> the angle made by the resultant magnetic field with the <b>horizontal</b> at a place.", "<b>Horizontal component (B_H)</b> of the Earth’s field."])
N.bullets(["Declination is small in India: 0°58' west at Mumbai and 0°41' east at Delhi. So a compass there shows nearly true north."])
N.derivation("Relation between B, B_H, B_V and dip", ["The Earth’s field B, in the magnetic meridian, is resolved into horizontal and vertical parts:", r"B_H=B\cos\phi\qquad\qquad B_V=B\sin\phi", r"\frac{B_V}{B_H}=\tan\phi", r"B=\sqrt{B_H^2+B_V^2}"])
N.h2("Special cases")
N.figure(fig["dips"], 15.0, "Dip needle at different places in the northern hemisphere")
N.tbl([["Place", "B_H", "B_V", "Dip"], ["Magnetic great circle (equator)", "B, from south to north", "0", "0°"], ["Magnetic north pole (Antarctica)", "0", "B, directed <b>upward</b>", "90° in size (vertical)"], ["Magnetic south pole (north Canada)", "0", "B, directed <b>downward</b>", "90° in size (vertical)"]], [6, 4.2, 3.8, 3])
N.para("<i>(The book writes φ = 90° for the upward field and 270° for the downward one, measuring the angle anticlockwise from the horizontal. In problems, dip simply means the acute angle or 90°.)</i>")
N.h2("Apparent dip")
N.para("If the dip needle is kept in a vertical plane at angle θ to the magnetic meridian, only B_H cos θ acts in that plane, while B_V is unchanged. The needle shows a larger angle φ':")
N.eqs(r"\tan\phi^{\prime}=\frac{B_V}{B_H\cos\theta}=\frac{\tan\phi}{\cos\theta}")
N.h2("Magnetic maps")
N.para("B_H, α and φ vary from place to place and also with time. Maps giving their values are <b>magnetic maps</b>, used in navigation. Maps joining places with the same value of one element are <b>isomagnetic charts</b>.")
N.tbl([["Line", "Joins places of equal"], ["Isodynamic lines", "horizontal component B_H"], ["Isogonic lines", "declination α"], ["Aclinic lines (book’s name)", "dip φ"]], [7, 10])
N.para("<i>(In most books lines of equal dip are “isoclinic”, and “aclinic” is the line of zero dip, i.e. the magnetic equator. Similarly “agonic” is the line of zero declination.)</i>")
N.example("The Earth’s field at the equator is about 4 × 10^-5 T. Find the Earth’s dipole moment. R = 6.4 × 10^6 m. (Example 12.2)", ["B_{eq} = (µ_0/4π)(m/r^3), so m = B_{eq} r^3/(µ_0/4π)", "m = 4 × 10^-5 × (6.4 × 10^6)^3 × 10^7"], "1.05 × 10^23 A m^2")
N.para("<i>(The book prints 10^20. Check: 6.4^3 = 262, so (6.4 × 10^6)^3 = 2.62 × 10^20; × 4 × 10^-5 × 10^7 = 1.05 × 10^23. The accepted value is about 8 × 10^22 A m^2.)</i>")

N.h1("7. Neutral Point")
N.box("def", "Neutral point", "A point where the <b>resultant magnetic field is zero</b>: the field of the magnet is equal and opposite to the horizontal field of the Earth.")
N.figure(fig["ex3"], 10.6, "Neutral points P and Q for a magnet kept east–west")
N.example("A bar magnet is kept horizontal in the east–west direction. P and Q are its two neutral points, 1 m from its centre; B_H = 3.5 × 10^-5 T. Find (A) the angles between the position vectors of P and Q and m, (B) m. (Example 12.3)", ["At P and Q the magnet’s field is opposite to B_H, so it is perpendicular to m: θ + α = 90° at P (270° at Q)", "tan θ = 2 tan α = 2 tan(90° – θ) = 2 cot θ, so tan^2θ = 2 and tan θ = ±√2", "θ = 54°44' and 180° – 54°44' = 125°16'", "cos^2θ = 1/(1 + tan^2θ) = 1/3, so √(3cos^2θ + 1) = √2", "m = B_H r^3/(10^-7 × √2) = 350/√2"], "(A) 54°44' and 125°16';  (B) m = 247.5 A m^2")
N.h2("Magnet kept along the meridian")
N.tbl([["N pole of the magnet points", "Neutral points lie on", "Condition (short magnet)"], ["geographic north", "the equator of the magnet", "B_H = (µ_0/4π)(m/r^3)"], ["geographic south", "the axis of the magnet", "B_H = (µ_0/4π)(2m/r^3)"]], [6, 5.5, 5.5])
N.box("board", "CET / NEET / JEE corner", ["Force between two poles: F = (µ_0/4π)(q_1q_2/r^2) (used in problems, with the far poles ignored).", "Exact fields: axis 2mr/(r^2 – l^2)^2; equator m/(r^2 + l^2)^{3/2} (each × µ_0/4π).", "Thin magnet bent into a semicircle: new moment = 2m/π. Bent at 60° in the middle: m/2.", "Work to turn a magnet from θ_1 to θ_2: W = mB(cos θ_1 – cos θ_2).", "Period of a magnet oscillating in a field: T = 2π√(I/mB).", "True dip from two perpendicular planes: cot^2φ = cot^2φ_1 + cot^2φ_2.", "Field at a point with magnetic latitude λ: tan φ = 2 tan λ."])

N.h1("8. Textbook Exercise – Answers")
N.h2("Q1. Choose the correct option")
N.tbl([["No.", "Answer", "Reason"], ["i", "(D) not necessarily 1/r^3 at all points", "1/r^3 holds only when r is much greater than l"], ["ii", "(C) passing through the magnetic axis of Earth", "definition"], ["iii", "(B) 45°", "tan φ = B_V/B_H = 1"], ["iv", "(D) from S pole to N pole", "lines are closed loops"], ["v", "(A) 0°", "B_V = 0"], ["vi", "(D) one of the geomagnetic poles", "field is vertical there"], ["vii", "(C) both a force and a torque", "unequal forces on the two poles"]], [1.4, 8, 7.6])
N.h2("Q2. Answer in brief")
N.qa([("i) Bar magnet cut (a) transverse to (b) along its length?", ["Each piece becomes a complete magnet with its own N and S poles.", "(a) Transverse: pole strength same, length half, moment half. (b) Along: pole strength half, length same, moment half."]),
      ("ii) Gauss’ law if a monopole of strength p is enclosed?", "By analogy with Φ_E = q/ε_0 , the net flux would not be zero: ∮B·dS = <b>µ_0 p</b>.")])
N.h2("Q3. Answer in detail")
N.qa([("i) Gauss’ law for magnetic fields.", "See section 5: statement, equation, surfaces (i) and (ii), conclusion."),
      ("ii) Geographic meridian; variation of declination with latitude; where is it minimum?", "It is the vertical plane at a place through the geographic axis. Declination is generally <b>small near the equator and larger at high latitudes</b>, because near the poles the directions of the geographic and magnetic poles differ widely. It is minimum (zero) at places where the two meridians coincide."),
      ("iii) Angle of dip; how it changes from the magnetic equator to a magnetic pole?", "It is the angle between the resultant field and the horizontal. It <b>increases from 0° to 90°</b>.")])
N.h2("Q4. Solve the problems")
N.qa([("i) Pole of 100 A m, 20 cm from the centre of a magnet (200 A m, 5 cm), on its axis. Force?", ["m = 200 × 0.05 = 10 A m^2;  B = 10^-7 × 2 × 10/(0.2)^3 = 2.5 × 10^-4 T", "F = q_mB = <b>2.5 × 10^-2 N</b> <i>(short-magnet formula; the exact one gives 2.58 × 10^-2 N)</i>"]),
      ("ii) Needle at 45° to the horizontal in a plane 30° from the magnetic meridian. True dip?", "tan φ = tan φ' cos θ = tan 45° × cos 30° = 0.866;  φ = <b>tan^{-1}(0.866)</b> = 40.9°"),
      ("iii) Two magnets, 1.0 A m^2 each, axes perpendicular, centres 2 m apart. B at the midpoint?", "r = 1 m. It is axial for one: 2 × 10^-7 T, and equatorial for the other: 1 × 10^-7 T, at right angles. B = <b>√5 × 10^-7 T</b>"),
      ("iv) Circular magnet: N at the centre, S as the ring. Lines in the gap, and between the south poles of two such magnets.", "See the figure. In the gap the lines are radial, from N to S. Between the two south rims the lines turn away from each other, showing repulsion.")])
N.figure(fig["exer"], 14.6, "Answer to Q4 (iv)")
N.qa([("v) Two magnets on a line with north poles facing. Draw the lines and mark neutral points.", "For equal magnets there is a neutral point at the middle of the gap, where the two fields cancel.")])
N.figure(fig["facing"], 14.0, "Answer to Q4 (v)")

N.h1("Quick Revision")
N.tbl([["Topic", "Formula / fact"], ["Field and flux", "B = φ/A;  1 T = 1 Wb/m^2 = 10^4 G"], ["Dipole moment", "m = q_m(2l), S to N;  A m^2"], ["Magnetic length", "(5/6) × geometric length"], ["Axis / equator", "(µ_0/4π)(2m/r^3) along m;  (µ_0/4π)(m/r^3) opposite to m"], ["Any point", "(µ_0/4π)(m/r^3)√(3cos^2θ + 1);  tan α = ½ tan θ"], ["Torque, energy", "τ = mB sin θ;  U = –mB cos θ"], ["Gauss’ law", "∮B·dS = 0"], ["Dip", "B_H = B cos φ;  B_V = B sin φ;  tan φ = B_V/B_H"], ["Apparent dip", "tan φ' = tan φ/cos θ"], ["Lines on maps", "isodynamic B_H;  isogonic α;  equal dip φ"]], [5, 12])
N.h1("Practice MCQs"); N.n = 0
N.mcqs([("SI unit of magnetic dipole moment is", ["A m", "A m^2", "T m", "Wb"], "b"),
        ("One tesla equals", ["10^2 gauss", "10^-4 gauss", "10^4 gauss", "10^3 gauss"], "c"),
        ("Magnetic lines of force", ["start at N and end at S", "are closed loops", "can intersect", "exist only outside the magnet"], "b"),
        ("For a short magnet, the ratio of axial to equatorial field at the same distance is", ["1 : 1", "1 : 2", "2 : 1", "4 : 1"], "c"),
        ("If the distance from a short magnet is doubled, its axial field becomes", ["1/2", "1/4", "1/8", "1/16"], "c"),
        ("A geometric length of 12 cm gives a magnetic length of", ["12 cm", "10 cm", "14.4 cm", "6 cm"], "b"),
        ("Net magnetic flux through a closed surface around the N pole of a magnet is", ["µ_0q_m", "q_m/µ_0", "zero", "infinite"], "c"),
        ("Angle between the magnetic and geographic meridians is", ["dip", "declination", "latitude", "inclination"], "b"),
        ("At a place B_H = √3 B_V. The dip is", ["30°", "45°", "60°", "90°"], "a"),
        ("A freely suspended needle is vertical at", ["the magnetic equator", "Mumbai", "a magnetic pole", "the geographic equator"], "c"),
        ("Isogonic lines join places of equal", ["dip", "declination", "B_H", "B_V"], "b"),
        ("A bar magnet is cut into two equal halves along its length. Moment of each is", ["m", "m/2", "m/4", "2m"], "b")])
N.answer_key()
finish(N, "P11_Ch12_Magnetism", "Magnetism – Notes", ["Gilbert", "Oersted", "Maxwell", "monopole", "closed loops", "never intersect", "compass", "magnetic flux", "weber", "tesla", "gauss", "pole strength", "Magnetic length", "Equatorial circle", "Equatorial plane", "dipole moment", "electrostatic analogue", "short magnet", "arbitrary point", "Gaussian", "isolated magnetic pole", "terrestrial magnetism", "Antarctica", "north Canada", "Thiruvananthapuram", "Geographic meridian", "Magnetic meridian", "declination", "angle of dip", "Horizontal component", "Mumbai", "isomagnetic", "Isodynamic", "Isogonic", "Aclinic", "Neutral point", "torque", "solenoid"])
