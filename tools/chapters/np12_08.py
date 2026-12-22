"""Gurukul NOTES – Physics XII, Ch 8 Electrostatics."""
import tempfile, math
from pn import *
import np12_08_figs as F
T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- verification ----------------
near = lambda a, b, r=0.005: abs(a - b) <= r * abs(b)
pi, sq, e0, k = math.pi, math.sqrt, 8.85e-12, 9e9
assert near(k * 1e-6 / .09, 1e5) and near(k * 1e-6 / .01, 9e5) and near(1.5e-6 / (2 * pi * e0 * 1.5), 1.798e4) and near(3e-6 / 2 / e0, 1.695e5)
assert near(k * 250e-6 / .1, 2.25e7) and near(k * 1e-9 / .09, 100) and near(5 / .1, 3 / .06) and near(5 / .4, 3 / .24) and near(1.6e-19 * 4e4 / 9.8, 6.53e-16)
assert near(k * 5e-9 * -2e-9 / .18, -5e-7) and near(k * 9e-10 / .3, 27) and near(k * -2e-6 * 4e-6 / .16, -.45) and near(-.45 + 8e5 * 2e-6 / .08, 19.55)
c = lambda *a: 1 / sum(1 / x for x in a)
Cx = 8 / 3 + c(1, 8); assert near(Cx, 32 / 9) and near(c(Cx, 32 / 23), 1) and near(32 / 23, 1.39)
assert near(e0 * 4e-4 / 2e-3, 1.77e-12) and near(e0 * 4e-4 * 6.7 / 2e-3, 1.186e-11) and near(20 * 2 / 1.5, 26.67) and near(.5 * 3e-9 * 160000, 24e-5) and near(.5 * 9e-9 * 160000, 72e-5)
assert near(e0 * pi * .0064 / 1e-3 * 100, 1.78e-8) and near(.5 * 6e-6 * 9e4 - (1.8e-3)**2 / 2 / 9e-6, .09) and near(k * 125 * .5e-6 / (5 * .05), 2.25e6) and near(6.3e-30 * 2.5e5 * 1e21, 1.575e-3)
V = k * (6e-6 / 8 - 5e-6 / 10); assert near(V, 2250) and near(1.6e-19 * V, 3.6e-16) and near(e0 * 6e-3 / 2e-3, 2.655e-11) and near(6 * 2.655e-9, 15.93e-9)
assert near(1 / ((1 + 1 / 3 + 1 / 6) / 3), 2) and near(4 / 2 + .5 / (.5 / 3 + .5 / 6), 4) and near(1 / 3 - 1, -2 / 3) and near(sq((2 / 3) / 3), sq(2) / 3)

N = PNotes("PHYSICS – XII", "Ch8", class_label="12")
N.title("Chapter 8 : Electrostatics", "Complete notes for HSC Board (Std XII)  •  with CET / NEET / JEE points")
N.box("key", "Chapter at a glance", ["Electrostatics is the study of charges at rest. We find the <b>field</b> of symmetric bodies by Gauss’ law, then the <b>potential</b> and the <b>potential energy</b> of charges and dipoles.", "Conductors and dielectrics behave differently in a field. A <b>capacitor</b> uses both, and stores charge and energy."])

N.h1("1. Gauss’ Law and its Use")
N.para("Gauss’ law (Std XI): the total electric flux through any closed surface is equal to the total charge enclosed by it divided by ε_0.")
N.eqs(r"\phi=\oint\vec{E}\cdot d\vec{s}=\frac{q}{\varepsilon_0}")
N.para("It gives E quickly when the charge distribution is <b>symmetric</b>. The imaginary closed surface is a <b>Gaussian surface</b>.")
N.box("remember", "Common steps for every problem", ["1. Describe the charge distribution (linear λ, surface σ, or volume).", "2. Write the flux by Gauss’ law: φ = q/ε_0. … (A)", "3. Choose a Gaussian surface through the point P, having the same symmetry, and justify it.", "4. Calculate the flux from geometry, taking E as unknown. … (B)", "5. Equate (A) and (B) and find E."])
N.h2("(a) Uniformly charged spherical shell or hollow sphere")
N.figure(fig["gsphere"], 14, "Gaussian sphere of radius r around a charged sphere of radius R, and the graph of E against r")
N.derivation("Field of a charged sphere", ["A sphere of radius R has the uniform surface charge density σ. Total charge q = σ × 4πR^2.", "P is at a distance r from the centre. The Gaussian surface is a concentric sphere of radius r. By symmetry E has the same magnitude everywhere on it and is radially outward, so θ = 0 between E and ds:", r"\phi=\oint E\,ds\cos0^{\circ}=E\oint ds=E\,(4\pi r^2)", "By Gauss’ law φ = q/ε_0. Therefore", r"E=\frac{q}{4\pi\varepsilon_0r^2}=\frac{\sigma\,4\pi R^2}{4\pi\varepsilon_0r^2}=\frac{\sigma R^2}{\varepsilon_0r^2}", "This is the same as the field of a point charge q at the centre."])
N.tbl([["Position of P", "Electric field"], ["Outside (r > R)", "q/(4πε_0r^2)"], ["On the surface (r = R)", "q/(4πε_0R^2) = σ/ε_0. This is the maximum"], ["Inside (r < R)", "0, because the Gaussian surface encloses no charge"]], [6, 11])
N.para("In a medium of dielectric constant k, replace ε_0 by ε = kε_0.")
N.example("A sphere of radius 10 cm carries a charge of 1 μC. Find the field (i) at 30 cm from the centre, (ii) at the surface, (iii) at 5 cm from the centre.", [r"(i)\;E=\frac{9\times 10^9\times 10^{-6}}{(0.3)^2}=10^5\;\mathrm{N/C}", r"(ii)\;E=\frac{9\times 10^9\times 10^{-6}}{(0.1)^2}=9\times 10^5\;\mathrm{N/C}", "(iii) The point is inside the sphere, so E = 0."], "10^5 N/C, 9 × 10^5 N/C, zero")
N.h2("(b) Infinitely long straight charged wire")
N.figure(fig["gwire"], 14, "Gaussian cylinder around a long charged wire, and the direction of the field")
N.derivation("Field of a long wire", ["The wire has the uniform linear charge density λ (charge per unit length). The Gaussian surface is a coaxial cylinder of radius r and length l, closed by flat caps.", "<b>Curved surface:</b> E is radial, so it is along the normal and constant. Flux = E × 2πrl.", "<b>Flat caps:</b> E is parallel to the caps, so the flux is zero.", r"\phi=E\,(2\pi rl),\qquad \phi=\frac{q}{\varepsilon_0}=\frac{\lambda l}{\varepsilon_0}", r"E=\frac{\lambda}{2\pi\varepsilon_0r}", "So E ∝ 1/r. The field is outward if λ is positive and inward if λ is negative."])
N.example("A straight thin wire 2 m long has a uniform charge of 3 μC. Find (i) its charge density and (ii) the field at a point 1.5 m from the centre of the wire. (Treat the wire as very long.)", [r"\lambda=\frac{3\times 10^{-6}}{2}=1.5\times 10^{-6}\;\mathrm{C/m}", r"E=\frac{\lambda}{2\pi\varepsilon_0r}=\frac{1.5\times 10^{-6}}{2\times 3.142\times 8.85\times 10^{-12}\times 1.5}=1.798\times 10^4\;\mathrm{N/C}"], "1.5 × 10^-6 C/m; 1.798 × 10^4 N/C")
N.h2("(c) Infinite plane charged sheet")
N.figure(fig["gsheet"], 11.4, "Gaussian cylinder passing through a charged sheet")
N.derivation("Field of a plane sheet", ["The sheet has the surface charge density σ. By symmetry the field is perpendicular to the sheet, outward on both sides, and equal at equal distances.", "The Gaussian surface is a cylinder of cross section A and length 2r, with the sheet passing through its middle.", "<b>Curved surface:</b> E is parallel to it, so the flux is zero. <b>Two end caps P and P′:</b> flux = EA + EA.", r"\phi=2EA,\qquad \phi=\frac{q}{\varepsilon_0}=\frac{\sigma A}{\varepsilon_0}", r"E=\frac{\sigma}{2\varepsilon_0}", "<b>E does not depend on the distance r</b> from the sheet."])
N.example("The charge per unit area of a large flat sheet is 3 μC/m^2. Find the field near its surface.", [r"E=\frac{\sigma}{2\varepsilon_0}=\frac{3\times 10^{-6}}{2\times 8.85\times 10^{-12}}"], "1.7 × 10^5 N/C")

N.h1("2. Electrostatic Potential Energy")
N.para("When a positive charge is brought near another positive charge, we must do work against the repulsion. This work does not disappear. It is stored as <b>electrostatic potential energy</b>, like the energy stored in a lifted stone.")
N.box("def", "Electrostatic potential energy", "The work done against the electrostatic forces to achieve a certain configuration of charges in a given system.")
N.figure(fig["work"], 11.4, "A charge q₀ is moved from A to B towards the charge Q")
N.derivation("Potential energy of two charges", ["Q is fixed at O. A small charge q_0 is brought from A (distance r_1) to B (distance r_2) against the repulsion F_E. The increase of potential energy in a small displacement is", r"dU=-\vec{F}_E\cdot d\vec{r}\qquad\mathrm{with}\qquad F_E=\frac{1}{4\pi\varepsilon_0}\frac{Qq_0}{r^2}", "The minus sign appears because the displacement is against F_E. Integrating:", r"\Delta U=-\frac{Qq_0}{4\pi\varepsilon_0}\int_{r_1}^{r_2}\frac{dr}{r^2}=\frac{Qq_0}{4\pi\varepsilon_0}\left(\frac{1}{r_2}-\frac{1}{r_1}\right)", "It depends only on the end points, not on the path. The electrostatic force is <b>conservative</b>.", "Take U = 0 at infinity, where the force is zero. Put r_1 = ∞ and r_2 = r. For charges q_1 and q_2:", r"U(r)=\frac{1}{4\pi\varepsilon_0}\frac{q_1q_2}{r}"])
N.bullets(["Like charges: U is positive (they repel; work is done on them). Unlike charges: U is negative (they are bound).", "SI unit: joule. Another convenient unit is the <b>electron volt (eV)</b>: the change in kinetic energy of an electron when it crosses a potential difference of 1 volt.", "1 eV = 1.6 × 10^-19 J; 1 meV = 1.6 × 10^-22 J; 1 keV = 1.6 × 10^-16 J."])

N.h1("3. Electric Potential")
N.box("def", "Electric potential", "The potential at a point in an electric field is the amount of work done in bringing a unit positive charge from infinity to that point.")
N.eqs(r"V=\frac{W}{q}=\frac{U}{q},\qquad 1\;\mathrm{volt}=\frac{1\;\mathrm{joule}}{1\;\mathrm{coulomb}}")
N.bullets(["Potential is a <b>scalar</b>. This makes calculations easier than with E.", "Potential energy of a charge q placed at potential V: <b>U = qV</b>.", "Potential difference: V_2 – V_1 = (U_2 – U_1)/q = work done per unit positive charge.", "<b>Zero potential</b> is our choice. For a point charge or a group of charges it is at infinity. In electric circuits the earth is at zero potential."])
N.h2("Relation between field and potential")
N.derivation("E = –dV/dx", ["A unit positive charge is moved through a small distance dx, against the field E. The force on it is E. The work done is", r"dW=-E\,dx=dV", r"E=-\frac{dV}{dx}", "The electric field at a point is the <b>negative of the potential gradient</b>. The minus sign shows that E points from high potential to low potential. Unit: V/m, the same as N/C."])
N.example("The potential at a point A is 4 × 10^5 V. (i) Find the work done in bringing a charge of 3 μC from infinity to A. (ii) Does it depend on the path?", [r"W=q_0V=3\times 10^{-6}\times 4\times 10^5=1.2\;\mathrm{J}", "(ii) No. The electrostatic force is conservative."], "1.2 J; independent of the path")
N.example("120 J of work is done in carrying a charge of 6 C from a place at 10 V to another place at potential V. Find V.", [r"V-10=\frac{120}{6}=20"], "30 V")
N.h2("Potential due to a point charge")
N.figure(fig["pointpot"], 11.6, "A unit positive charge is brought from infinity to A")
N.derivation("V = q/4πε₀r", ["At M, at a distance x from the charge q, the force on a unit positive charge is", r"F=\frac{1}{4\pi\varepsilon_0}\frac{q}{x^2}\;\;\mathrm{(away\;from\;O)}", "Work done in moving it from M to N through dx: dW = –F dx. Total work from ∞ to A:", r"W=-\int_{\infty}^{r}\frac{1}{4\pi\varepsilon_0}\frac{q}{x^2}\,dx=\frac{q}{4\pi\varepsilon_0}\left[\frac{1}{x}\right]_{\infty}^{r}=\frac{q}{4\pi\varepsilon_0r}", "By definition this is the potential at A:", r"V=\frac{1}{4\pi\varepsilon_0}\frac{q}{r}"])
N.figure(fig["evgraph"], 7, "Variation of V and E with distance")
N.bullets(["A positive charge gives positive potential, and a negative charge gives negative potential.", "V is the same at all points at the distance r: it is <b>spherically symmetric</b>. At r = ∞, V = 0.", "<b>Remember:</b> F ∝ 1/r^2 and E ∝ 1/r^2, but <b>V ∝ 1/r</b>."])
N.example("A wire is bent in a circle of radius 10 cm. A charge of 250 μC spreads on it uniformly. Find the potential at the centre.", ["All the charge is at the same distance R from the centre.", r"V=\frac{1}{4\pi\varepsilon_0}\frac{q}{R}=\frac{9\times 10^9\times 250\times 10^{-6}}{0.1}"], "2.25 × 10^7 V")
N.h2("Potential due to an electric dipole")
N.para("A dipole has charges +q and –q at a distance 2ℓ. Dipole moment p = q × 2ℓ, directed from –q to +q. The line through the charges is the <b>axis</b>. The perpendicular line through the centre O is the <b>equator</b>.")
N.figure(fig["dipole"], 9.8, "Potential at C due to a dipole")
N.derivation("V = p cos θ/4πε₀r²", ["C is at a distance r from O, at an angle θ with the axis. r_1 and r_2 are its distances from +q and –q.", r"V_C=\frac{q}{4\pi\varepsilon_0r_1}-\frac{q}{4\pi\varepsilon_0r_2}=\frac{q}{4\pi\varepsilon_0}\left(\frac{1}{r_1}-\frac{1}{r_2}\right)", "By geometry (cosine rule):", r"r_1^2=r^2+\ell^2-2r\ell\cos\theta,\qquad r_2^2=r^2+\ell^2+2r\ell\cos\theta", "For a short dipole r >> ℓ, so ℓ^2/r^2 can be neglected:", r"r_1=r\left(1-\frac{2\ell}{r}\cos\theta\right)^{1/2},\qquad r_2=r\left(1+\frac{2\ell}{r}\cos\theta\right)^{1/2}", "Using the binomial expansion (1 + x)^n ≈ 1 + nx:", r"\frac{1}{r_1}=\frac{1}{r}\left(1+\frac{\ell}{r}\cos\theta\right),\qquad \frac{1}{r_2}=\frac{1}{r}\left(1-\frac{\ell}{r}\cos\theta\right)", r"V_C=\frac{q}{4\pi\varepsilon_0r}\left[\frac{2\ell}{r}\cos\theta\right]=\frac{1}{4\pi\varepsilon_0}\frac{p\cos\theta}{r^2}=\frac{1}{4\pi\varepsilon_0}\frac{\vec{p}\cdot\hat{r}}{r^2}"])
N.tbl([["Position of the point", "θ", "Potential"], ["Axial, on the +q side", "0°", "+p/(4πε_0r^2), maximum"], ["Axial, on the –q side", "180°", "–p/(4πε_0r^2)"], ["Equatorial", "90°", "0"]], [7, 3, 7])
N.bullets(["The potential of a dipole falls as <b>1/r^2</b>, faster than that of a point charge (1/r).", "The equatorial plane is an equipotential plane with V = 0. No work is done in moving a charge in it. But the field E is not zero there."])
N.example("A short dipole has a dipole moment 1 × 10^-9 C m. Find the potential at 0.3 m from its centre (a) on the axis, (b) on the equator, (c) at 60° with the axis.", [r"(a)\;V=\frac{9\times 10^9\times 10^{-9}}{(0.3)^2}=100\;\mathrm{V},\qquad (b)\;V=0,\qquad (c)\;V=100\cos60^{\circ}=50\;\mathrm{V}"], "100 V, 0, 50 V")
N.h2("Potential due to a system of charges")
N.figure(fig["system"], 6.6, "Potential at P due to many charges")
N.para("Potential is a scalar. So by the superposition principle the total potential is the <b>algebraic sum</b> of the separate potentials. For a continuous distribution the sum becomes an integral.")
N.eqs(r"V=V_1+V_2+\cdots+V_n=\frac{1}{4\pi\varepsilon_0}\sum_{i=1}^{n}\frac{q_i}{r_i}")
N.box("act", "Use your brain power: is V necessarily zero where E is zero?", ["<b>No.</b> E = –dV/dx, so E = 0 means only that V is <b>constant</b> there.", "Example 1: inside a charged hollow sphere E = 0, but V = q/(4πε_0R).", "Example 2: midway between two equal positive charges E = 0, but V is positive."])
N.example("Charges 5 × 10^-8 C and –3 × 10^-8 C are 16 cm apart. At which points on the line joining them is the potential zero?", ["Let P be at a distance x from the positive charge. Between the charges:", r"\frac{5}{x}-\frac{3}{0.16-x}=0\;\Rightarrow\;x=0.10\;\mathrm{m}", "Beyond the negative charge:", r"\frac{5}{x}-\frac{3}{x-0.16}=0\;\Rightarrow\;x=0.40\;\mathrm{m}"], "10 cm and 40 cm from the positive charge, on the side of the negative charge")
N.figure(fig["zeropot"], 11, "The two points of zero potential")

N.h1("4. Equipotential Surfaces")
N.box("def", "Equipotential surface", "A surface at every point of which the electric potential is the same.")
N.figure(fig["equi1"], 13.4, "Equipotential surfaces (blue) and field lines (green)")
N.tbl([["Source", "Equipotential surfaces"], ["Point charge", "concentric spheres with the charge at the centre"], ["Line charge", "coaxial cylinders"], ["Uniform field", "parallel planes, perpendicular to the field"], ["Dipole", "closed surfaces around each charge, with the plane V = 0 midway"]], [5, 12])
N.figure(fig["equi2"], 13.8, "Calculated equipotential lines for two charges")
N.figure(fig["equi3"], 13.2, "Equipotentials between metal bodies")
N.h2("Properties")
N.derivation("No work, and E is perpendicular to the surface", ["If P and Q are on the same equipotential surface, V_P = V_Q, so the work W_{QP} = V_P – V_Q = 0. <b>No work is required to move a charge along an equipotential surface.</b>", "Let dx be a small displacement along the surface. Then", r"dW=\vec{E}\cdot d\vec{x}=E\,dx\cos\theta=0\;\Rightarrow\;\cos\theta=0\;\Rightarrow\;\theta=90^{\circ}", "So the electric field is always <b>normal</b> to the equipotential surface. If it were not, it would have a component along the surface, and work would be needed. This is a contradiction."])
N.figure(fig["perp"], 7.4, "E is perpendicular to an equipotential surface")
N.bullets(["<b>Two equipotential surfaces never intersect.</b> If they did, there would be two directions of the field at the point of intersection, which is not possible.", "The surfaces are closer where the field is stronger (E = –dV/dx)."])
N.example("A small particle with a negative charge 1.6 × 10^-19 C is suspended in equilibrium between two horizontal plates 10 cm apart with a potential difference of 4000 V. Find its mass.", [r"E=\frac{4000}{0.1}=4\times 10^4\;\mathrm{V/m}", r"mg=qE\;\Rightarrow\;m=\frac{1.6\times 10^{-19}\times 4\times 10^4}{9.8}"], "6.53 × 10^-16 kg")

N.h1("5. Potential Energy of a System of Charges")
N.box("def", "Potential energy of a system of point charges", "The total amount of work done to assemble the system of charges by bringing them from infinity to their present locations.")
N.figure(fig["twoch"], 7.2, "Two point charges")
N.derivation("Two charges, three charges, N charges", ["Bringing q_1 to A needs no work, because there is no field yet: W_1 = 0. It now produces a potential.", "Bringing q_2 to B, at a distance r_{12} from q_1:", r"W_2=V_1q_2=\frac{1}{4\pi\varepsilon_0}\frac{q_1q_2}{r_{12}}=U", "Bringing a third charge q_3 against both:", r"W_3=\frac{1}{4\pi\varepsilon_0}\left(\frac{q_1q_3}{r_{13}}+\frac{q_2q_3}{r_{23}}\right)", "For N charges, add over all the pairs (each pair only once):", r"U=\frac{1}{4\pi\varepsilon_0}\sum_{all\;pairs}\frac{q_jq_k}{r_{jk}}"])
N.example("Charges 5 nC and –2 nC are at (2 cm, 0, 0) and (20 cm, 0, 0). Find the potential energy.", [r"U=\frac{9\times 10^9\times 5\times 10^{-9}\times(-2\times 10^{-9})}{0.18}"], "–5 × 10^-7 J = –0.5 μJ")
N.figure(fig["square"], 4.4, "Four charges at the corners of a square")
N.example("Find the potential energy of the four charges shown above.", ["Four charges make 6 pairs. The 4 sides have unlike charges, and the 2 diagonals have like charges.", r"U=\frac{1}{4\pi\varepsilon_0}\left[-\frac{4q^2}{r}+\frac{2q^2}{r\sqrt{2}}\right]=-\frac{q^2}{4\pi\varepsilon_0r}\left(4-\sqrt{2}\right)", "(The figure in the book has +q, +q on one side and –q, –q on the other. Then two sides are +, two sides are –, and both diagonals are –.)", r"U=\frac{1}{4\pi\varepsilon_0}\left[\frac{2q^2}{r}-\frac{2q^2}{r}-\frac{2q^2}{r\sqrt{2}}\right]=-\frac{\sqrt{2}\,q^2}{4\pi\varepsilon_0r}"], "SQUARE")
N.example("Two particles, each with charge 3 × 10^-5 C, are brought from infinity to a separation of 30 cm. Find the increase in potential energy.", [r"U=\frac{9\times 10^9\times(3\times 10^{-5})^2}{0.3}"], "27 J")
N.h2("Potential energy in an external field")
N.para("Now the field E, with potential V, is produced by some <b>other</b> sources. They are not affected by our small charges.")
N.bullets(["<b>Single charge</b> q at the position r: U = qV(r).", "<b>Two charges:</b> work is done on each against the external field, and also against each other:"])
N.eqs(r"U=q_1V(\vec{r}_1)+q_2V(\vec{r}_2)+\frac{1}{4\pi\varepsilon_0}\frac{q_1q_2}{r_{12}}")
N.example("(a) Charges –2 μC and +4 μC are at (–8 cm, 0, 0) and (+8 cm, 0, 0), with no external field. Find the potential energy. (b) The same system is placed in an external field E = A/r^2, where A = 8 × 10^5 in SI units. Find the potential energy.", [r"(a)\;U=\frac{9\times 10^9\times(-2\times 10^{-6})\times 4\times 10^{-6}}{0.16}=-0.45\;\mathrm{J}", r"(b)\;V=-\int\frac{A}{r^2}dr=\frac{A}{r},\qquad U=-0.45+\frac{Aq_1}{r_1}+\frac{Aq_2}{r_2}", r"U=-0.45+\frac{8\times 10^5\times(-2\times 10^{-6})}{0.08}+\frac{8\times 10^5\times 4\times 10^{-6}}{0.08}=-0.45-20+40"], "(a) –0.45 J (the book prints 0.45 J without the minus sign); (b) 19.55 J")
N.h2("Potential energy of a dipole in a uniform field")
N.figure(fig["couple"], 9.6, "Couple acting on a dipole")
N.derivation("U = –pE cos θ", ["The two equal and opposite forces qE form a couple. Its torque tries to turn the dipole along the field:", r"\vec{\tau}=\vec{p}\times\vec{E},\qquad \tau=pE\sin\theta", "An external torque of equal size turns the dipole slowly from θ_0 to θ. The work done is stored as energy:", r"W=\int_{\theta_0}^{\theta}pE\sin\theta\,d\theta=pE\left[-\cos\theta\right]_{\theta_0}^{\theta}=pE\,(\cos\theta_0-\cos\theta)", "<b>(a)</b> If U = 0 is chosen at θ_0 = 90°:", r"U(\theta)=-pE\cos\theta=-\vec{p}\cdot\vec{E}", "<b>(b)</b> If the dipole is at first parallel to the field (θ_0 = 0):", r"U(\theta)=pE\,(1-\cos\theta)"])
N.tbl([["θ", "Torque", "U = –pE cos θ", "Equilibrium"], ["0°", "0", "–pE (minimum)", "stable"], ["90°", "pE (maximum)", "0", "—"], ["180°", "0", "+pE (maximum)", "unstable"]], [2.5, 4.5, 5.5, 4.5])
N.example("A dipole has charges of 1 μC separated by 2 cm, in a field of 10^5 N/C. Find (i) the maximum torque and (ii) the work done in turning it through 180° from θ = 0°.", [r"p=10^{-6}\times 0.02=2\times 10^{-8}\;\mathrm{C\,m}", r"\tau_{max}=pE=2\times 10^{-3}\;\mathrm{N\,m}", r"W=pE(\cos0^{\circ}-\cos180^{\circ})=2pE"], "2 × 10^-3 N m; 4 × 10^-3 J")

N.h1("6. Conductors and Insulators")
N.tbl([["", "Conductors", "Insulators"], ["Charges", "Outer electrons are loosely bound. They become <b>free charges</b> and drift opposite to the field", "All charges are <b>bound</b> to the nuclei. No free charges"], ["Examples", "Metals, human body, earth, animals", "Glass, wood, plastic, rubber"], ["Field inside", "Zero (static case)", "Can be non-zero"], ["Extra charge", "Only on the outer surface", "Anywhere, on the surface or inside"]], [3, 7.4, 6.6])
N.bullets(["In a metal, the nuclei with the inner electrons stay fixed. They are <b>bound charges</b>.", "In an electrolyte, positive and negative ions carry the charge.", "We get an electric shock because our body is a good conductor and the current passes through it to the earth."])
N.figure(fig["shield"], 13, "Conductors in the static condition")
N.box("remember", "Properties of a conductor under electrostatic conditions", ["1. The net electric field inside is <b>zero</b>. (If it were not, free electrons would move.)", "2. The potential is <b>constant</b> inside and on the surface.", "3. There is no net charge in the interior. All extra charge is on the surface.", "4. Just outside, the field is <b>perpendicular</b> to the surface at every point (E = σ/ε_0).", "5. The surface charge density can be different at different points. It is largest at sharp points."])
N.box("key", "Electrostatic shielding and Faraday cage", ["To protect a delicate instrument from outside charges, place it inside a <b>hollow conductor</b>, where E = 0. This is <b>electrostatic shielding</b>. Thin metal foils are used as shields.", "During lightning it is safer to stay inside a car than under a tree. The metal body acts as a shield.", "A <b>Faraday cage</b> is an enclosure of conducting material which blocks external electric fields. MRI rooms are shielded so that outside radio signals do not mix with those of the machine."])

N.h1("7. Dielectrics and Polarization")
N.box("def", "Dielectric", "An insulating (non-conducting) material which can be polarized through a small localised displacement of its charges. Examples: glass, wax, water, wood, mica, rubber, plastic.")
N.para("Each molecule has a centre of positive charge and a centre of negative charge. If the two do not coincide, the molecule is a tiny dipole.")
N.figure(fig["molecules"], 13.4, "Polar and non-polar molecules")
N.tbl([["", "Polar dielectric", "Non-polar dielectric"], ["Centres of + and – charge", "do not coincide", "coincide"], ["Shape", "asymmetric", "symmetric"], ["Dipole moment without field", "permanent, about 10^-30 C m", "zero"], ["Examples", "HCl, H_2O (6.1 × 10^-30 C m), alcohol, NH_3", "H_2, N_2, O_2, CO_2, benzene, methane"]], [5, 6, 6])
N.h2("What happens in an electric field?")
N.figure(fig["polarise"], 14.6, "Dielectrics without and with an external field")
N.bullets(["<b>Non-polar:</b> the field pulls the + centre along E_0 and the – centre opposite to it. The molecule is stretched till the restoring force balances. Each molecule becomes an <b>induced dipole</b>. When the field is removed, the dipole moment disappears.", "<b>Polar:</b> permanent dipoles are at first in random directions due to thermal motion, so the total moment is zero. The field turns them along itself. Two effects compete: the field <b>aligns</b> them, and the thermal energy <b>disturbs</b> them.", "In both cases the dielectric gets a net dipole moment. This is <b>polarization</b>."])
N.box("def", "Polarization (P)", ["The dipole moment per unit volume. For a linear isotropic dielectric it is proportional to the field: <b>P = χ_eE</b>.", "χ_e is the <b>electric susceptibility</b> of the medium. For vacuum χ_e = 0."])
N.h2("Reduction of the field inside a dielectric")
N.figure(fig["reduce"], 14.4, "The induced charges reduce the field inside the dielectric")
N.numbered(["Molecules of the slab align with the applied field E.", "Inside the slab the + and – ends cancel. But a layer of <b>negative</b> charge remains on the left face and a layer of <b>positive</b> charge on the right face. These are bound charges, so no current flows.", "These layers produce a <b>polarization field E_0</b> opposite to E.", "The net field inside is <b>E′ = E – E_0</b>, which is less than E."])
N.bullets(["The ratio of the applied field to the net field is the <b>dielectric constant k</b>.", "<b>Dielectric strength:</b> a very large field can ionize the atoms, and the dielectric then conducts. The field required for this breakdown is the dielectric strength.", "A charged comb attracts bits of paper because of the dipole moment induced in the paper."])
N.tbl([["Material", "k (min to max)", "Material", "k (min to max)"], ["Air", "1", "Porcelain", "5 to 6.5"], ["Ebonite", "2.7", "Quartz", "5"], ["Glass", "3.8 to 14.5", "Rubber", "2 to 4"], ["Mica", "4 to 9", "Wood (dry)", "1.4 to 2.9"], ["Paper", "1.5 to 3", "Metals", "infinite"], ["Paraffin", "2 to 3", "", ""]], [4, 4.5, 4, 4.5])

N.h1("8. Capacitors and Capacitance")
N.para("A resistor only wastes energy as heat. A <b>capacitor</b> stores electrical energy. It is a pair of conductors with charges +Q and –Q, separated by a dielectric.")
N.box("def", "Capacitance", "The ratio of the charge on a capacitor to the potential difference between its conductors. It depends on the size, shape and separation of the conductors and on the medium, not on Q or V.")
N.eqs(r"C=\frac{Q}{V},\qquad 1\;\mathrm{farad}=\frac{1\;\mathrm{coulomb}}{1\;\mathrm{volt}},\qquad [C]=[M^{-1}L^{-2}T^{4}A^{2}]")
N.para("A capacitor has a capacitance of <b>1 farad</b> if 1 coulomb of charge raises the potential difference by 1 volt. It is a very big unit, so we use 1 μF = 10^-6 F, 1 nF = 10^-9 F and 1 pF = 10^-12 F.")
N.h2("Principle of a capacitor")
N.figure(fig["capprin"], 13.6, "Principle of a capacitor")
N.numbered(["A plate P_1 with charge Q has the potential V. Its capacity is C_1 = Q/V.", "Bring an uncharged plate P_2 near it. By induction, negative charge appears on its near face and positive charge on its far face. The negative charge is nearer, so the potential of P_1 falls a little.", "Now earth P_2. The free positive charge goes to the earth. The bound negative charge stays, and lowers the potential of P_1 by V_1.", "The capacity is now C_2 = Q/(V – V_1), which is <b>greater than C_1</b>."])
N.box("key", "Principle", "The capacity of a conductor is increased by placing an identical earthed conductor near it. According to the shape we have parallel plate, spherical and cylindrical capacitors.")
N.example("When 10^8 electrons are transferred from one conductor to another, a potential difference of 10 V appears. Find the capacitance.", [r"Q=ne=10^8\times 1.6\times 10^{-19}=1.6\times 10^{-11}\;\mathrm{C},\qquad C=\frac{Q}{V}=\frac{1.6\times 10^{-11}}{10}"], "1.6 × 10^-12 F = 1.6 pF (the book prints 1.6 × 10^-10 F)")

N.h1("9. Combination of Capacitors")
N.h2("(a) Series")
N.figure(fig["series"], 14.2, "Capacitors in series")
N.derivation("1/C_s = 1/C₁ + 1/C₂ + 1/C₃", ["The second plate of each capacitor is joined to the first plate of the next. By induction the <b>charge Q is the same</b> on each. The potential difference is divided:", r"V=V_1+V_2+V_3=\frac{Q}{C_1}+\frac{Q}{C_2}+\frac{Q}{C_3}", "If C_s is the equivalent capacitance, V = Q/C_s. Cancelling Q:", r"\frac{1}{C_s}=\frac{1}{C_1}+\frac{1}{C_2}+\frac{1}{C_3}", "For n equal capacitors C_{eq} = C/n."])
N.h2("(b) Parallel")
N.figure(fig["parallel"], 8.6, "Capacitors in parallel")
N.derivation("C_p = C₁ + C₂ + C₃", ["All the first plates are joined to A and all the second plates to B. The <b>potential difference V is the same</b>. The charge is divided:", r"Q=Q_1+Q_2+Q_3=C_1V+C_2V+C_3V", "With Q = C_pV:", r"C_p=C_1+C_2+C_3", "For n equal capacitors C_{eq} = nC."])
N.tbl([["", "Series", "Parallel"], ["Same for all", "charge Q", "potential difference V"], ["Divided", "V (smallest C gets the largest V)", "Q (largest C gets the largest Q)"], ["Equivalent", "less than the smallest", "more than the largest"], ["Used when", "a high voltage is to be divided", "a large capacitance is needed at small voltage"]], [3.4, 6.8, 6.8])
N.figure(fig["ex816"], 7.6, "Network of the next example (values in μF)")
N.example("Find C if the equivalent capacitance between A and B is 1 μF.", ["C_4 and C_5 in parallel: 4 + 4 = 8 μF. In series with C_3:", r"\frac{1\times 8}{1+8}=\frac{8}{9}\;\mu\mathrm{F}", "C_1 and C_2 in series: 8 × 4/12 = 8/3 μF. The two branches are in parallel:", r"\frac{8}{3}+\frac{8}{9}=\frac{32}{9}\;\mu\mathrm{F}", "This is in series with C, and the result is 1 μF:", r"\frac{(32/9)\,C}{32/9+C}=1\;\Rightarrow\;C=\frac{32}{23}\;\mu\mathrm{F}"], "1.39 μF")

N.h1("10. Parallel Plate Capacitor")
N.h2("(a) Without a dielectric")
N.figure(fig["ppcap"], 8.4, "Parallel plate capacitor")
N.derivation("C = Aε₀/d", ["Two thin plates of area A at a small distance d carry charges +Q and –Q. The field of each plate is σ/2ε_0.", "<b>Outside</b> the plates the two fields are opposite:", r"E=\frac{\sigma}{2\varepsilon_0}-\frac{\sigma}{2\varepsilon_0}=0", "<b>Between</b> the plates they add:", r"E=\frac{\sigma}{2\varepsilon_0}+\frac{\sigma}{2\varepsilon_0}=\frac{\sigma}{\varepsilon_0}=\frac{Q}{A\varepsilon_0}", "The potential difference is V = Ed. Therefore", r"V=\frac{Qd}{A\varepsilon_0}\qquad\Rightarrow\qquad C=\frac{Q}{V}=\frac{A\varepsilon_0}{d}", "So C is large if A is large and d is small."])
N.box("remember", "Remember this", ["n parallel plates make (n – 1) capacitors: C = (n – 1)Aε_0/d.", "Spherical capacitor (inner radius a, outer radius b): C = 4πε_0 ab/(b – a).", "Cylindrical capacitor (radii a and b, length ℓ): C = 2πε_0ℓ/log_e(b/a)."])
N.h2("(b) With a dielectric slab")
N.figure(fig["slab"], 9, "A slab of thickness t between the plates")
N.derivation("Capacitance with a slab", ["Without the slab: E_0 = σ/ε_0 = Q/(Aε_0). A slab of thickness t (t < d) is introduced. Its induced charges ∓Q_p produce the opposite field E_p = Q_p/(Aε_0). The net field in the slab is", r"E=E_0-E_p=\frac{E_0}{k}=\frac{Q}{A\varepsilon_0k}\qquad\Rightarrow\qquad Q=Ak\varepsilon_0E", "The field is E_0 over the length (d – t) and E over the length t:", r"V=E_0(d-t)+Et=E_0\left[d-t+\frac{t}{k}\right]=\frac{Q}{A\varepsilon_0}\left[d-t+\frac{t}{k}\right]", r"C=\frac{Q}{V}=\frac{A\varepsilon_0}{d-t+\frac{t}{k}}"])
N.h2("Special cases")
N.figure(fig["nslab"], 12.4, "Capacitor filled with several slabs")
N.tbl([["Case", "Capacitance"], ["1. Slab fills the whole space (t = d)", "C = kAε_0/d = kC_0. The capacitance becomes k times, so k = C/C_0"], ["2. n slabs of thickness t_1, t_2, … one above the other (series)", "C = Aε_0/(t_1/k_1 + t_2/k_2 + … + t_n/k_n)"], ["3. n slabs side by side with areas A_1, A_2, … (parallel)", "C = (ε_0/d)(A_1k_1 + A_2k_2 + … + A_nk_n). For equal areas A/n: C = (Aε_0/dn)(k_1 + k_2 + … + k_n)"], ["4. Metal slab of thickness t (k = ∞)", "C = Aε_0/(d – t) = [d/(d – t)]C_0, which is more than C_0"]], [7, 10])
N.example("A parallel plate capacitor has an area of 4 cm^2 and a separation of 2 mm. Find its capacitance (i) with air, (ii) completely filled with a dielectric of constant 6.7.", [r"C=\frac{A\varepsilon_0}{d}=\frac{4\times 10^{-4}\times 8.85\times 10^{-12}}{2\times 10^{-3}}=1.77\times 10^{-12}\;\mathrm{F}", r"C^{\prime}=kC=6.7\times 1.77\times 10^{-12}=11.86\times 10^{-12}\;\mathrm{F}"], "1.77 pF and 11.86 pF (the book prints 7.90 × 10^-12 F for the second)")
N.example("A capacitor of 20 μF has plates 2 mm apart. A slab of thickness 1 mm and k = 2 is inserted. Find the new capacitance.", [r"\frac{C}{C^{\prime}}=\frac{d-t+t/k}{d}=\frac{2-1+0.5}{2}=0.75\;\Rightarrow\;C^{\prime}=\frac{20}{0.75}"], "26.7 μF")

N.h1("11. Displacement Current")
N.figure(fig["displ"], 8.8, "Conduction current in the wires and displacement current in the capacitor")
N.para("When the key is closed, a current flows in the wires till the capacitor is charged. But between the plates there are no free electrons. Then how is the circuit complete? As the charge on the plates grows, the <b>electric field between the plates changes</b>, and the bound charges of the dielectric shift. This gives the <b>displacement current i_d</b>. It is equal to the conduction current i_c in the wires.")
N.derivation("i_d = Akε₀ dE/dt", ["The charge on the plates is", r"q=Ak\varepsilon_0E", "Differentiating with respect to time:", r"i_c=\frac{dq}{dt}=Ak\varepsilon_0\frac{dE}{dt}=i_d", "With no dielectric (k = 1) i_d = Aε_0(dE/dt). So a displacement current exists even in vacuum."])
N.box("key", "Generalization", "A displacement current exists at any point in space where a <b>time-varying electric field</b> exists (dE/dt ≠ 0). When the capacitor is fully charged, E is constant and both currents become zero.")

N.h1("12. Energy Stored in a Capacitor")
N.para("To charge a capacitor the battery moves electrons from one plate to the other. They are repelled by the negative plate and attracted by the positive plate, so work must be done. The work increases as the charge grows. It is stored as energy in the electric field between the plates.")
N.figure(fig["energy"], 12, "Charging a capacitor, and the work as the area under the graph")
N.derivation("U = ½CV²", ["At some instant let the charge be q′ and the potential difference V′ = q′/C. The work done to transfer a further charge dq is", r"dW=V^{\prime}dq=\frac{q^{\prime}}{C}\,dq", "Total work from 0 to Q:", r"W=\frac{1}{C}\int_0^{Q}q^{\prime}\,dq=\frac{1}{2}\frac{Q^2}{C}", "Using Q = CV:", r"U=\frac{1}{2}\frac{Q^2}{C}=\frac{1}{2}CV^2=\frac{1}{2}QV"])
N.box("act", "Observe and discuss: where does the other half go?", "The battery supplies the energy QV, but only ½QV is stored in the capacitor. The remaining <b>½QV is lost as heat</b> in the connecting wires and the battery.")
N.example("An air capacitor of 3 × 10^-9 F is completely filled with a slab of k = 3. The plates are kept at a constant 400 V. What is the change in energy if the slab is removed?", [r"E_a=\frac{1}{2}\times 3\times 10^{-9}\times(400)^2=24\times 10^{-5}\;\mathrm{J}", r"E_d=\frac{1}{2}\times 9\times 10^{-9}\times(400)^2=72\times 10^{-5}\;\mathrm{J}", "With the slab the energy is larger by 48 × 10^-5 J. So it decreases by this amount when the slab is removed."], "48 × 10^-5 J")

N.h1("13. Van de Graaff Generator")
N.para("It is a device designed by Van de Graaff in <b>1931</b> to produce very high potentials, of the order of <b>10^7 V</b>. They are used to accelerate charged particles.")
N.box("key", "Principle", ["(i) <b>Corona discharge</b> (action of sharp points): charge leaks out from sharp points.", "(ii) Charge given to a <b>hollow conductor</b> goes to its outer surface and spreads uniformly.", "(iii) If charge is continuously supplied to an insulated conductor, its potential goes on increasing."])
N.figure(fig["vdg"], 9.6, "Van de Graaff generator")
N.tbl([["Part", "Description"], ["P_1, P_2", "Pulleys. A motor turns P_1"], ["B", "Endless belt of insulating material (rubber or silk)"], ["A", "Spray brush of pointed wires, joined to the + terminal of the high voltage DC supply P (about 50 kV)"], ["C", "Collector brush, joined to the dome"], ["D", "Large dome-shaped hollow metal conductor on insulating pillars"], ["E and I", "Evacuated accelerating tube, with the electrode (ion source) I at the top, joined to D"], ["M", "Earthed metal plate opposite to A"], ["S", "Earthed steel vessel filled with nitrogen at high pressure and a little Freon, to prevent leakage of charge"]], [3, 14])
N.h2("Working")
N.numbered(["The motor is started and the belt moves. The DC supply is switched on.", "Positive charge is sprayed on the belt from the points of brush A.", "The belt carries it up. Brush C collects it and sends it to the dome D.", "The dome is hollow, so the charge goes to its outer surface. As charge collects, its potential rises to a very high value. The electrode I is at the same potential.", "Positive ions (protons, deuterons) are introduced at the top of the tube E. They are repelled by I and accelerated downward by the large fall of potential. They hit the target with very high energy (about 10 MeV)."])
N.para("<b>Uses:</b> (1) disintegration of nuclei, (2) producing radioactive isotopes, (3) studying nuclear structure, (4) studying nuclear reactions, (5) accelerating electrons to sterilize food and to process materials.")

N.h1("14. Textbook Exercise – Answers")
N.h2("Q1. Multiple choice questions")
N.qa([("(i) A charged capacitor is isolated and the plate separation is increased. Charge, potential, capacitance?", "<b>(D) constant, increases, decreases.</b> C = Aε_0/d falls, Q is fixed, V = Q/C rises."),
      ("(ii) Slab of constant k and thickness 3d/4.", [r"C=\frac{A\varepsilon_0}{\frac{d}{4}+\frac{3d}{4k}}=\frac{A\varepsilon_0}{d}\left(\frac{4k}{k+3}\right)", "<b>Option (D)</b>"]),
      ("(iii) Energy stored : energy dissipated in charging", "<b>(A) 1 : 1</b>"),
      ("(iv) Work done in moving +Q along the semicircle CRD (A has +q, B has –q, AB = 2L, C is the midpoint).", ["V_C = 0. D is at 3L from +q and L from –q.", r"V_D=\frac{q}{4\pi\varepsilon_0}\left(\frac{1}{3L}-\frac{1}{L}\right)=-\frac{q}{6\pi\varepsilon_0L},\qquad W=Q(V_D-V_C)=-\frac{qQ}{6\pi\varepsilon_0L}", "<b>Option (A)</b>"]),
      ("(v) Circular plates of radius 8 cm, 1 mm apart, 100 V.", "C = πr^2ε_0/d = 1.78 × 10^-10 F. Q = CV = <b>(A) 1.78 × 10^-8 C</b>")])
N.h2("Q2. Answer in brief")
N.qa([("(i) Charge moved from A to B in the equatorial plane of a dipole", "V = 0 everywhere on the equatorial plane. So the work done is <b>zero</b>."),
      ("(ii) The difference between the radii of a spherical capacitor is increased.", "C = 4πε_0ab/(b – a). The capacitance <b>decreases</b>."),
      ("(iii) A metal plate is introduced between the plates.", "The effective distance becomes d – t. The capacitance <b>increases</b>. (For a very thin plate it is almost unchanged.)"),
      ("(iv) Why is it safest to be inside a car during lightning?", "The metal body is a hollow conductor. The charge stays on its outer surface and E = 0 inside (electrostatic shielding)."),
      ("(v) A shell of radius b with charge Q expands to the radius a. Work done by the electrical forces?", ["The energy of a charged shell is Q^2/(8πε_0r). The work done is the decrease in energy:", r"W=\frac{Q^2}{8\pi\varepsilon_0}\left(\frac{1}{b}-\frac{1}{a}\right)"])])
N.h2("Q3 to Q13")
N.qa([("Q3. Dipole along the Y axis (–q at –b, +q at +b). The equipotential planes are parallel to the YZ plane.", ["(a) E is perpendicular to the equipotential planes, so it is <b>along the X axis</b>.", "(b) p = q(2b) is along Y, so θ = 90°. Torque τ = pE = <b>2qbE</b>, along the Z axis."]),
      ("Q4. Charges –q, +Q, –q at equal distances on a line; total potential energy is zero.", [r"-\frac{2qQ}{r}+\frac{q^2}{2r}=0\;\Rightarrow\;\frac{Q}{q}=\frac{1}{4}", "<b>Q : q = 1 : 4</b>"]),
      ("Q5. Battery disconnected, then the dielectric removed.", "<b>Charge:</b> constant. <b>Capacitance:</b> decreases k times. <b>Voltage</b> (Q/C), <b>field</b> (V/d) and <b>energy</b> (Q^2/2C): all increase k times. The extra energy comes from the work done in pulling out the slab."),
      ("Q6. C_1 : C_2 = 1 : 2. Ratio of V for equal energy in parallel and in series?", ["Take C_1 = C, C_2 = 2C. C_p = 3C, C_s = 2C/3. ½C_pV_p^2 = ½C_sV_s^2.", r"\frac{V_p}{V_s}=\sqrt{\frac{C_s}{C_p}}=\sqrt{\frac{2}{9}}=\frac{\sqrt{2}}{3}", "<b>√2 : 3</b>"]),
      ("Q7. –4Q at (2a, 0) and +2Q at (5a, 0). Flux through a sphere of radius 4a at the origin?", "Only –4Q is inside. Flux = <b>–4Q/ε_0</b>"),
      ("Q8. A 6 μF capacitor at 300 V is joined to an uncharged 3 μF capacitor.", ["Q = 1.8 × 10^-3 C. Initial energy = ½ × 6 × 10^-6 × 300^2 = 0.27 J.", "Final energy = Q^2/2(C_1 + C_2) = 0.18 J. Energy lost = <b>9 × 10^-2 J</b>"]),
      ("Q9. 125 drops, each 0.5 μC and diameter 0.1 m, form one drop.", ["Volume is constant: R = (125)^{1/3} r = 5 × 0.05 = 0.25 m. Q = 125 × 0.5 = 62.5 μC.", "V = 9 × 10^9 × 62.5 × 10^-6/0.25 = <b>2.25 × 10^6 V</b>"]),
      ("Q10. 10^21 water molecules, p = 6.3 × 10^-30 C m, E = 2.5 × 10^5 N/C, turned from 0° to 90°.", "W = NpE(cos 0° – cos 90°) = 10^21 × 6.3 × 10^-30 × 2.5 × 10^5 = <b>1.575 × 10^-3 J</b>"),
      ("Q11. 6 μC at the origin, –5 μC at (0, 6) m. P is at (8, 0) m.", ["Distance of P from A = √(8^2 + 6^2) = 10 m.", r"V_P=9\times 10^9\left(\frac{6\times 10^{-6}}{8}-\frac{5\times 10^{-6}}{10}\right)=2.25\times 10^3\;\mathrm{V}", "Work for a proton: W = eV_P = 1.6 × 10^-19 × 2250 = <b>+3.6 × 10^-16 J</b>. It is positive, because work is done against the repulsion.", "(The book prints –5.4 × 10^-16 J. This does not agree with V_P = +2250 V. A negative sign would mean that the field itself does the work.)"]),
      ("Q12. A = 6 × 10^-3 m^2, d = 2 mm, 100 V, mica k = 6.", "(a) C = Aε_0/d = <b>2.655 × 10^-11 F</b>. (b) Q = CV = <b>2.655 × 10^-9 C</b>. (c) The supply is connected, so V is constant. Q′ = kQ = <b>15.93 × 10^-9 C</b>"),
      ("Q13. Equivalent capacitance (figure below).", [r"(a)\;C=\frac{A\varepsilon_0}{\frac{d}{3}\left(\frac{1}{1}+\frac{1}{3}+\frac{1}{6}\right)}=\frac{2A\varepsilon_0}{d}", r"(b)\;C=\frac{4\varepsilon_0(A/2)}{d}+\frac{\varepsilon_0(A/2)}{\frac{d}{2}\left(\frac{1}{3}+\frac{1}{6}\right)}=\frac{2A\varepsilon_0}{d}+\frac{2A\varepsilon_0}{d}=\frac{4A\varepsilon_0}{d}"])])
N.figure(fig["q13"], 8.4, "Capacitors of Q13")

N.h1("15. Quick Revision")
N.tbl([["Topic", "Formula"], ["Charged sphere", "E = q/(4πε_0r^2) outside, σ/ε_0 at the surface, 0 inside"], ["Long wire; plane sheet", "E = λ/(2πε_0r); E = σ/(2ε_0)"], ["Potential of a point charge", "V = q/(4πε_0r); E = –dV/dx"], ["Potential of a dipole", "V = p cos θ/(4πε_0r^2)"], ["Energy of two charges", "U = q_1q_2/(4πε_0r)"], ["Dipole in a field", "τ = pE sin θ; U = –pE cos θ"], ["Polarization", "P = χ_eE; E′ = E – E_0"], ["Capacitance", "C = Q/V; series 1/C_s = Σ1/C; parallel C_p = ΣC"], ["Parallel plates", "C = Aε_0/d; with slab Aε_0/(d – t + t/k)"], ["Energy", "½CV^2 = ½QV = Q^2/2C"], ["Displacement current", "i_d = Akε_0(dE/dt)"]], [5, 12])
N.box("exam", "CET / NEET / JEE corner", ["Common potential when two capacitors are joined: V = (C_1V_1 + C_2V_2)/(C_1 + C_2). Energy lost = ½[C_1C_2/(C_1 + C_2)](V_1 – V_2)^2.", "Energy density of an electric field: u = ½ε_0E^2.", "Force between the plates of a capacitor: F = Q^2/(2Aε_0).", "n small drops form a big one: R = n^{1/3}r, V = n^{2/3}v, C = n^{1/3}c.", "k = 1 + χ (susceptibility in units of ε_0). Isolated sphere: C = 4πε_0R.", "Battery connected: V is constant, U becomes kU. Battery removed: Q is constant, U becomes U/k.", "Solid insulating sphere with uniform volume charge: inside, E ∝ r."])

N.h1("16. Practice MCQs"); N.n = 0
N.mcqs([("The electric field of a uniformly charged infinite sheet at a distance r varies as", ["1/r", "1/r^2", "r", "r^0 (constant)"], "d"),
        ("Inside a charged hollow metal sphere", ["E = 0, V = 0", "E = 0, V is constant", "V = 0, E is constant", "both vary"], "b"),
        ("The potential of a short dipole varies with distance as", ["1/r", "1/r^2", "1/r^3", "r"], "b"),
        ("The work done in moving a charge along an equipotential surface is", ["positive", "negative", "zero", "infinite"], "c"),
        ("The potential energy of a dipole in a field is minimum when θ is", ["0°", "45°", "90°", "180°"], "a"),
        ("Which is a polar molecule?", ["CO_2", "H_2", "H_2O", "CH_4"], "c"),
        ("The dielectric constant of a metal is", ["0", "1", "10", "infinite"], "d"),
        ("Three capacitors of 6 μF each are joined in series. The equivalent capacitance is", ["18 μF", "6 μF", "3 μF", "2 μF"], "d"),
        ("A capacitor is charged and disconnected. A dielectric slab is inserted. Its energy", ["increases", "decreases", "remains same", "becomes zero"], "b"),
        ("If the voltage across a capacitor is doubled, its energy becomes", ["2 times", "4 times", "half", "same"], "b"),
        ("Displacement current exists due to", ["free electrons", "a varying electric field", "a steady magnetic field", "ions"], "b"),
        ("The Van de Graaff generator is used to", ["store charge", "produce high potential", "measure voltage", "rectify AC"], "b")])
N.answer_key()
finish(N, "P12_Ch08_Electrostatics", "Electrostatics – Notes", ["Gauss’ law", "Gaussian surface", "spherical shell", "linear charge density", "surface charge density", "Electrostatic potential energy", "conservative", "electron volt", "Electric potential", "Potential difference", "potential gradient", "Zero potential", "spherically symmetric", "dipole moment", "equator", "superposition principle", "Equipotential surface", "never intersect", "external field", "torque", "free charges", "bound", "Electrostatic shielding", "Faraday cage", "Dielectric", "Polar", "Non-polar", "induced dipole", "Polarization", "electric susceptibility", "polarization field", "dielectric constant", "Dielectric strength", "Capacitance", "farad", "Series", "Parallel", "Parallel plate capacitor", "Spherical capacitor", "Cylindrical capacitor", "Displacement current", "conduction current", "Energy stored", "Van de Graaff", "Corona discharge", "Spray brush", "Collector brush", "Freon"])
