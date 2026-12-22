"""Gurukul NOTES – Physics XI, Ch 2 Mathematical Methods."""
import tempfile, math
import sympy as sp
from pn import *
import np11_02_figs as F
T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- verification ----------------
V = lambda *a: sp.Matrix(a); x = sp.symbols("x")
assert abs(math.sqrt(425) - 20.61) < .01 and abs(math.degrees(math.atan(.25)) - (14 + 2 / 60)) < .02
assert V(1, 2, 3).dot(V(3, 4, -5)) == -4 and list(V(4, 6, -3).cross(V(2, 4, -5))) == [-18, 14, 4]
c = V(5, 6, 4).dot(V(2, -2, 3)) / sp.sqrt(77 * 17); assert abs(float(c) - .2764) < 1e-4 and abs(math.degrees(math.acos(float(c))) - 73.95) < .02
assert (V(3, 4, 1) + V(1, -1, -1)).norm() == 5 and (V(2, -3, 0) + V(-6, 5, 0)).norm() == 2 * sp.sqrt(5) and V(2, 5, -6) == 2 * V(1, sp.Rational(5, 2), -3)
assert list(V(2, 3, 0).cross(V(3, 5, 0))) == [0, 0, 1] and list(V(2, 3, -1).cross(V(1, 2, -3))) == [-7, 5, 1] and 5 * sp.Rational(12, 5) + 2 * -6 == 0
a, b, c = V(2, 3, 6), V(3, -6, 2), V(6, 2, -3); assert a.dot(b) == b.dot(c) == a.dot(c) == 0 and sp.simplify(V(10, -20, 0).norm() / sp.sqrt(5)) == 10
assert sp.simplify(sp.diff(x**3 * sp.sin(x), x) - x**3 * sp.cos(x) - 3 * x**2 * sp.sin(x)) == 0 and sp.simplify(sp.diff(x / sp.sin(x), x) - (1 / sp.sin(x) - x * sp.cos(x) / sp.sin(x)**2)) == 0
assert sp.integrate(sp.sin(x), (x, 0, sp.pi / 2)) == 1 and sp.integrate(x, (x, 1, 5)) == 12 and sp.integrate(x**2, (x, 2, 5)) == 39 and sp.integrate(x**8, x) == x**9 / 9
t = sp.symbols("t"); assert sp.diff(2 * t**3 - 4 * t, t).subs(t, 2) == 20 and sp.integrate(3 * t**2, (t, 0, 2)) == 8
assert V(3, 4, 0).cross(V(1, 2, 0)).norm() == 2 and V(2, 3, 1).dot(V(4, 0, 2)) == 10

N = PNotes("PHYSICS – XI", "Ch2", class_label="11")
N.title("Chapter 2 : Mathematical Methods", "Complete notes for HSC Board (Std XI)  •  with CET / NEET / JEE points")
N.box("key", "Chapter at a glance", ["<b>Vectors</b> need magnitude and direction. We learn to add them (triangle and parallelogram laws), split them (resolution) and multiply them (dot and cross product).", "<b>Differentiation</b> gives the rate of change = slope of the tangent.  <b>Integration</b> is its reverse = area under the curve.", "These are the tools for every later chapter: velocity, force, work, torque, current, fields."])
N.box("remember", "How vectors are written in these notes", "In equations a vector carries an arrow; in running text it is printed in <b>bold</b>, e.g. <b>A</b>, and its magnitude as A or |<b>A</b>|. Unit vectors along x, y, z are î, ĵ, k̂. In the exam always draw the arrow.")

N.h1("1. Scalars and Vectors")
N.tbl([["Point", "Scalar", "Vector"], ["Definition", "Physical quantity completely described by its <b>magnitude</b> (number + unit)", "Physical quantity that needs <b>magnitude as well as direction</b>"], ["Examples", "length, distance, mass, time, temperature, density, speed, work, energy", "displacement, velocity, acceleration, force, momentum, torque"], ["Addition", "simple algebra: 3 kg + 4 kg = 7 kg", "special vector laws: 3 N and 4 N may give anything from 1 N to 7 N"]], [2.6, 7.2, 7.2])
N.para("<b>Why direction matters:</b> if a man walks for 2 hours at 4 km/h, we know the <b>distance</b> (8 km, scalar) but not where he is. For his final position we must also know the direction. That is his <b>displacement</b> (vector).")
N.para("<b>Representation:</b> a vector is drawn as an arrow (directed line segment). Its length, drawn to scale, gives the magnitude. The starting point P is the <b>tail</b>, the end point Q is the <b>head</b>; the vector is written")
N.eqs(r"\vec{PQ}\quad\mathrm{or}\quad\vec{X},\qquad\mathrm{magnitude}=|\vec{X}|=X")
N.box("exam", "Magnitude + direction is necessary, not sufficient", "Electric current has a direction, but it adds like an ordinary number and not by the vector law. So current is a <b>scalar</b>. A true vector must also obey the triangle law of addition.")
N.h2("Types of vectors")
N.figure(fig["types"], 16.6, "Negative, equal, position and unit vectors")
N.numbered(["<b>Zero (null) vector:</b> a vector of zero magnitude with an arbitrary direction. Examples: velocity of a stationary particle; acceleration of a body moving with uniform velocity.", "<b>Resultant vector:</b> the single vector that produces the same effect as all the given vectors together.",
    "<b>Negative (opposite) vector:</b> same magnitude, opposite direction.", "<b>Equal vectors:</b> two vectors of the same physical quantity with the same magnitude <b>and</b> the same direction. Their positions may be different, so a vector can be shifted parallel to itself.",
    "<b>Position vector:</b> the vector drawn from the origin of the chosen coordinate system to the particle, <b>r</b> = <b>OP</b> = xî + yĵ + zk̂.", "<b>Unit vector:</b> a vector of magnitude one in a given direction. It has no unit and no dimensions; it only shows direction."])
N.eqs(r"\vec{M}=\hat{u}_M\,M\qquad\Rightarrow\qquad\hat{u}_M=\frac{\vec{M}}{M}=\frac{\mathrm{vector}}{\mathrm{its\ magnitude}}\qquad\qquad\hat{i}=\frac{\vec{x}}{x},\quad\hat{j}=\frac{\vec{y}}{y},\quad\hat{k}=\frac{\vec{z}}{z}")

N.h1("2. Addition and Subtraction of Vectors")
N.h2("Multiplying a vector by a scalar")
N.para("If <b>Q</b> = s<b>P</b>, then <b>Q</b> has the same direction as <b>P</b> and its magnitude is s times that of <b>P</b>. If s is negative the direction is reversed. Example: <b>F</b> = m<b>a</b>, <b>p</b> = m<b>v</b>.")
N.para("<b>Rule:</b> only vectors of the <b>same type</b> can be added or subtracted. Two forces can be added; a force cannot be added to a velocity.")
N.h2("Vectors along one line")
N.figure(fig["parallel"], 16.0, "Resultant of parallel displacements and of anti-parallel forces")
N.bullets(["<b>Parallel:</b> |<b>AC</b>| = |<b>AB</b>| + |<b>BC</b>|, in the common direction (5 cm + 7 cm = 12 cm).", "<b>Anti-parallel:</b> |<b>AC</b>| = difference of the magnitudes, in the direction of the larger vector (11 N – 5 N = 6 N)."])
N.h2("Triangle law of vector addition")
N.box("def", "Statement", "If two vectors describing the same physical quantity are represented in magnitude and direction by <b>two sides of a triangle taken in order</b>, then their resultant is represented in magnitude and direction by the <b>third side drawn in the opposite sense</b> (from the starting point of the first vector to the end point of the second).")
N.figure(fig["triangle"], 16.6, "Triangle law: join the tail of B to the head of A; subtraction of vectors")
N.para("<b>Subtraction</b> means adding the negative vector: <b>A</b> – <b>B</b> = <b>A</b> + (–<b>B</b>). When both tails are at one point, <b>A</b> – <b>B</b> is the arrow from the tip of <b>B</b> to the tip of <b>A</b>.")
N.figure(fig["laws"], 16.2, "Vector addition is commutative and associative")
N.derivation("(a) Vector addition is commutative", ["In triangle OAB,  <b>OA</b> + <b>AB</b> = <b>OB</b>,  so <b>P</b> + <b>Q</b> = <b>R</b>.", "In triangle OCB,  <b>OC</b> + <b>CB</b> = <b>OB</b>,  so <b>Q</b> + <b>P</b> = <b>R</b>.", r"\therefore\quad\vec{P}+\vec{Q}=\vec{Q}+\vec{P}"])
N.derivation("(b) Vector addition is associative", ["From triangle OQR:   <b>OQ</b> + <b>QR</b> = <b>OR</b>,  i.e. (<b>A</b> + <b>B</b>) + <b>C</b> = <b>R</b>.", "From triangle OPR:   <b>OP</b> + <b>PR</b> = <b>OR</b>,  i.e. <b>A</b> + (<b>B</b> + <b>C</b>) = <b>R</b>.", r"\therefore\quad(\vec{A}+\vec{B})+\vec{C}=\vec{A}+(\vec{B}+\vec{C})", "<b>Meaning:</b> vectors can be added in any order and any grouping. (Subtraction is <b>not</b> commutative: <b>A</b> – <b>B</b> = –(<b>B</b> – <b>A</b>).)"])
N.example("Express AC in terms of AB and CB, where A, B, C are the corners of a triangle. (Example 2.1)", ["By the triangle law, <b>AC</b> + <b>CB</b> = <b>AB</b>"], "<b>AC</b> = <b>AB</b> – <b>CB</b>")
N.h2("More than two vectors: polygon rule")
N.figure(fig["polygon"], 11.0, "Four forces placed head to tail; the closing side OD from start to finish is the resultant")
N.para("<b>Example 2.2:</b> <b>OB</b> = <b>A_1</b> + <b>A_2</b>;  <b>OC</b> = <b>OB</b> + <b>BC</b> = <b>A_1</b> + <b>A_2</b> + <b>A_3</b>;  <b>OD</b> = <b>OC</b> + <b>CD</b> = <b>A_1</b> + <b>A_2</b> + <b>A_3</b> + <b>A_4</b> = <b>A_5</b>. So the closing side is the resultant. If the polygon closes by itself, the resultant is zero (equilibrium).")

N.h1("3. Law of Parallelogram of Vectors")
N.box("def", "Statement", "If two vectors of the same type, <b>originating from the same point</b>, are represented in magnitude and direction by two <b>adjacent sides of a parallelogram</b>, their resultant is given in magnitude and direction by the <b>diagonal</b> of the parallelogram starting from the same point.")
N.figure(fig["parallelogram"], 12.0, "Parallelogram law: OA = P, OB = Q, diagonal OC = R")
N.derivation("Magnitude of the resultant", ["<b>OA</b> = <b>P</b> and <b>OB</b> = <b>Q</b> are inclined at angle θ. Drop CD perpendicular to OA extended. In right-angled triangle ODC:", r"OC^{2}=OD^{2}+DC^{2}=(OA+AD)^{2}+DC^{2}=OA^{2}+2\,OA\cdot AD+(AD^{2}+DC^{2})", "In right-angled triangle ADC,  AD^2 + DC^2 = AC^2, so  OC^2 = OA^2 + 2 OA·AD + AC^2.", "Here OA = P, AC = OB = Q, OC = R and AD = AC cos θ = Q cos θ.", r"R^{2}=P^{2}+Q^{2}+2PQ\cos\theta\qquad\Rightarrow\qquad R=\sqrt{P^{2}+Q^{2}+2PQ\cos\theta}"])
N.derivation("Direction of the resultant", ["Let <b>R</b> make angle α with <b>P</b>. In triangle ODC, and using DC = AC sin θ = Q sin θ:", r"\tan\alpha=\frac{DC}{OD}=\frac{DC}{OA+AD}=\frac{Q\sin\theta}{P+Q\cos\theta}\quad\Rightarrow\quad\alpha=\tan^{-1}\!\left(\frac{Q\sin\theta}{P+Q\cos\theta}\right)", "If β is the angle between <b>R</b> and <b>Q</b>, similarly", r"\beta=\tan^{-1}\!\left(\frac{P\sin\theta}{Q+P\cos\theta}\right)"])
N.tbl([["Angle θ", "Resultant R", "Remark"], ["0° (parallel)", "P + Q", "maximum"], ["90°", "√(P^2 + Q^2)", "tan α = Q/P"], ["180° (anti-parallel)", "|P – Q|", "minimum"], ["any θ, with P = Q", "2P cos(θ/2)", "α = θ/2; for θ = 120°, R = P"]], [5.0, 5.4, 6.6])
N.para("So the resultant always lies between |P – Q| and P + Q. (3 N, 4 N and 8 N can never balance, since 3 + 4 < 8.)")
N.figure(fig["boat"], 8.6, "Resultant velocity of a boat crossing a stream")
N.example("A stream flows east at 5 km/h. A boat, whose speed in still water is 20 km/h, enters it heading north. With what velocity does it actually travel? (Example 2.3)", ["The two velocities are perpendicular: R = √(20^2 + 5^2) = √425 = 20.61 km/h", "tan α = 5/20 = 0.25, so α = tan^-1(0.25) = 14°04′"], "20.61 km/h, 14°04′ east of north")

N.h1("4. Resolution of Vectors")
N.box("def", "Resolution", ["The process of splitting a vector into its <b>components</b> along chosen directions is called resolution of the vector.", "When the chosen directions are <b>mutually perpendicular</b>, the parts are called <b>rectangular components</b>."])
N.figure(fig["resolve"], 16.6, "Rectangular components in two and in three dimensions")
N.derivation("Rectangular components in two dimensions", ["<b>R</b> = <b>OC</b> makes angle θ with the x-axis. Drop perpendiculars CA and CB on the axes. By the parallelogram law", r"\vec{R}=\vec{R_x}+\vec{R_y}=R_x\hat{i}+R_y\hat{j}", r"\cos\theta=\frac{R_x}{R}\ \Rightarrow\ R_x=R\cos\theta\qquad\qquad\sin\theta=\frac{R_y}{R}\ \Rightarrow\ R_y=R\sin\theta", "Square and add:  R^2cos^2θ + R^2sin^2θ = R_x^2 + R_y^2.  Divide:  sin θ/cos θ = R_y/R_x.", r"R=\sqrt{R_x^{2}+R_y^{2}}\qquad\qquad\theta=\tan^{-1}\!\left(\frac{R_y}{R_x}\right)", "In three dimensions:", r"\vec{R}=R_x\hat{i}+R_y\hat{j}+R_z\hat{k}\qquad R=\sqrt{R_x^{2}+R_y^{2}+R_z^{2}}"])
N.bullets(["<b>Equal vectors:</b> if <b>A</b> = <b>B</b> then A_x = B_x, A_y = B_y and A_z = B_z, and vice versa.", "<b>Addition by components:</b> <b>A</b> + <b>B</b> = (A_x + B_x)î + (A_y + B_y)ĵ + (A_z + B_z)k̂.", "<b>Parallel vectors:</b> components are in proportion, A_x/B_x = A_y/B_y = A_z/B_z.", "A component can never be larger than the vector (|cos θ| ≤ 1), and a vector has no component perpendicular to itself."])
N.box("exam", "Check the quadrant", "tan^-1(R_y/R_x) from a calculator gives only the acute or negative angle. Look at the <b>signs</b> of R_x and R_y first. If R_x is negative, add 180°.")
N.example("Find a unit vector in the direction of 3î + 4ĵ. (Example 2.4)", ["|<b>V</b>| = √(3^2 + 4^2) = √25 = 5", "unit vector = <b>V</b>/|<b>V</b>|"], "(3/5)î + (4/5)ĵ")
N.example("a = î + 2ĵ and b = 2î + ĵ. What are their magnitudes? Are the vectors equal? (Example 2.5)", ["|<b>a</b>| = √(1 + 4) = √5;   |<b>b</b>| = √(4 + 1) = √5", "Magnitudes are equal, but a_x ≠ b_x and a_y ≠ b_y"], "Not equal vectors (their directions differ)")

N.h1("5. Scalar (Dot) Product")
N.para("Vectors of the same or of different types can be <b>multiplied</b>. The product is a new physical quantity: a scalar (dot product) or a vector (cross product). A scalar times a vector is always a vector.")
N.box("def", "Scalar product", "The scalar product of two non-zero vectors is the product of their magnitudes and the <b>cosine</b> of the angle θ between them.")
N.eqs(r"\vec{P}\cdot\vec{Q}=PQ\cos\theta")
N.figure(fig["dotp"], 16.6, "Meaning of the dot product: projection, and work done by a force")
N.h2("Characteristics")
N.numbered(["<b>Projection:</b> <b>P</b>·<b>Q</b> = P(Q cos θ) = P × (component of <b>Q</b> along <b>P</b>) = Q × (component of <b>P</b> along <b>Q</b>).", "<b>Commutative:</b> <b>P</b>·<b>Q</b> = PQ cos θ = QP cos θ = <b>Q</b>·<b>P</b>.", "<b>Distributive:</b> <b>P</b>·(<b>Q</b> + <b>R</b>) = <b>P</b>·<b>Q</b> + <b>P</b>·<b>R</b>.", "<b>Special cases:</b> parallel, θ = 0: +PQ.   Anti-parallel, θ = 180°: –PQ.   Perpendicular, θ = 90°: <b>0</b>.",
    "<b>Square:</b> if <b>P</b> = <b>Q</b>, then <b>P</b>·<b>P</b> = P^2.", "If <b>a</b>·<b>b</b> = <b>a</b>·<b>c</b> with <b>a</b> ≠ 0, it does <b>not</b> follow that <b>b</b> = <b>c</b>: <b>a</b>·(<b>b</b> – <b>c</b>) = 0 is also true when <b>a</b> is perpendicular to (<b>b</b> – <b>c</b>)."])
N.eqs(r"\hat{i}\cdot\hat{i}=\hat{j}\cdot\hat{j}=\hat{k}\cdot\hat{k}=1\qquad\qquad\hat{i}\cdot\hat{j}=\hat{j}\cdot\hat{k}=\hat{k}\cdot\hat{i}=0")
N.derivation("Dot product in terms of components", [r"\vec{P}\cdot\vec{Q}=(P_x\hat{i}+P_y\hat{j}+P_z\hat{k})\cdot(Q_x\hat{i}+Q_y\hat{j}+Q_z\hat{k})", "Multiply term by term (distributive law). There are nine terms:", r"=(\hat{i}\cdot\hat{i})P_xQ_x+(\hat{i}\cdot\hat{j})P_xQ_y+(\hat{i}\cdot\hat{k})P_xQ_z+(\hat{j}\cdot\hat{i})P_yQ_x+(\hat{j}\cdot\hat{j})P_yQ_y", r"\quad+(\hat{j}\cdot\hat{k})P_yQ_z+(\hat{k}\cdot\hat{i})P_zQ_x+(\hat{k}\cdot\hat{j})P_zQ_y+(\hat{k}\cdot\hat{k})P_zQ_z", "Like unit vectors give 1 and unlike ones give 0, so only three terms survive:", r"\vec{P}\cdot\vec{Q}=P_xQ_x+P_yQ_y+P_zQ_z", "This also gives the <b>angle between two vectors</b>:", r"\cos\theta=\frac{\vec{P}\cdot\vec{Q}}{PQ}=\frac{P_xQ_x+P_yQ_y+P_zQ_z}{\sqrt{P_x^{2}+P_y^{2}+P_z^{2}}\,\sqrt{Q_x^{2}+Q_y^{2}+Q_z^{2}}}"])
N.box("act", "Do you know? Dot products in physics", ["<b>Work:</b> a toy car is pulled through displacement <b>S</b> by a force <b>F</b> at angle θ. Work = force × displacement along the force = FS cos θ, so <b>W = F·S</b>.", "<b>Power:</b> rate of doing work by a constant force on a body of velocity <b>v</b>, <b>P = F·v</b>."])
N.example("Find v_1·v_2 for v_1 = î + 2ĵ + 3k̂ and v_2 = 3î + 4ĵ – 5k̂. (Example 2.6)", ["= (1)(3) + (2)(4) + (3)(–5) = 3 + 8 – 15"], "–4 (negative, so the angle is obtuse)")
N.example("A = 5î + 6ĵ + 4k̂, B = 2î – 2ĵ + 3k̂. Find the angle between them. (Example 2.8)", ["<b>A</b>·<b>B</b> = 10 – 12 + 12 = 10", "A = √(25 + 36 + 16) = √77;   B = √(4 + 4 + 9) = √17", "cos θ = 10/√(77 × 17) = 0.2764"], "θ ≈ 73°58′")

N.h1("6. Vector (Cross) Product")
N.box("def", "Vector product", "The vector product of two vectors is a <b>vector</b> whose magnitude is the product of their magnitudes and the <b>sine of the smaller angle</b> θ between them. Its direction is <b>perpendicular to the plane</b> containing both vectors, given by the <b>right-hand screw rule</b>.")
N.eqs(r"\vec{R}=\vec{P}\times\vec{Q}=PQ\sin\theta\ \hat{u}_r\qquad\qquad|\vec{P}\times\vec{Q}|=PQ\sin\theta")
N.figure(fig["crossp"], 16.6, "Right-hand screw rule, and the cyclic order of unit vectors")
N.para("<b>Right-hand screw rule:</b> turn a right-handed screw from the first vector to the second through the smaller angle. The direction in which the <b>tip of the screw advances</b> is the direction of the product. (Same result: curl the fingers of the right hand from <b>P</b> to <b>Q</b>; the thumb gives <b>P</b> × <b>Q</b>.)")
N.h2("Characteristics")
N.numbered(["<b>Not commutative:</b> <b>P</b> × <b>Q</b> = –(<b>Q</b> × <b>P</b>). Magnitudes are the same but directions are opposite.", "<b>Distributive:</b> <b>A</b> × (<b>B</b> + <b>C</b>) = <b>A</b> × <b>B</b> + <b>A</b> × <b>C</b> (keep the order).", "<b>Special cases:</b> θ = 0 or 180°: product is the <b>zero vector</b>.   θ = 90°: magnitude is PQ, the maximum.", "<b>P</b> × <b>P</b> = 0, so î × î = ĵ × ĵ = k̂ × k̂ = 0.",
    "Unit vectors in <b>cyclic order</b> give +, in reverse order give –."])
N.eqs(r"\hat{i}\times\hat{j}=\hat{k},\quad\hat{j}\times\hat{k}=\hat{i},\quad\hat{k}\times\hat{i}=\hat{j}\qquad\qquad\hat{j}\times\hat{i}=-\hat{k},\quad\hat{k}\times\hat{j}=-\hat{i},\quad\hat{i}\times\hat{k}=-\hat{j}")
N.derivation("Cross product in terms of components", [r"\vec{P}\times\vec{Q}=(P_x\hat{i}+P_y\hat{j}+P_z\hat{k})\times(Q_x\hat{i}+Q_y\hat{j}+Q_z\hat{k})", "Multiply term by term; the i×i, j×j, k×k terms vanish and the other six are replaced from the table above:", r"=0+P_xQ_y\hat{k}-P_xQ_z\hat{j}-P_yQ_x\hat{k}+0+P_yQ_z\hat{i}+P_zQ_x\hat{j}-P_zQ_y\hat{i}+0", r"\vec{P}\times\vec{Q}=(P_yQ_z-P_zQ_y)\,\hat{i}+(P_zQ_x-P_xQ_z)\,\hat{j}+(P_xQ_y-P_yQ_x)\,\hat{k}", "The easy way to remember it is the determinant:"])
IJK = [r"\hat{i}", r"\hat{j}", r"\hat{k}"]
N.det(r"\vec{P}\times\vec{Q}\ =", [IJK, ["P_x", "P_y", "P_z"], ["Q_x", "Q_y", "Q_z"]])
N.derivation("Cross product = area of a parallelogram", ["Let <b>OA</b> = <b>P</b> and <b>OB</b> = <b>Q</b> be adjacent sides with angle θ between them, and BD = h the height on OA.", r"\sin\theta=\frac{BD}{OB}\ \Rightarrow\ h=Q\sin\theta", r"\mathrm{Area}=\mathrm{base}\times\mathrm{height}=OA\times BD=P\,(Q\sin\theta)=|\vec{P}\times\vec{Q}|", "The area of <b>triangle</b> OAB is half of this, ½|<b>P</b> × <b>Q</b>|."])
N.figure(fig["area"], 9.6, "Area of a parallelogram and the vector product")
N.box("act", "Do you know? Cross products in physics", ["<b>Magnetic force</b> on a charge q moving with velocity <b>v</b> in a magnetic field <b>B</b>:  <b>F</b> = q(<b>v</b> × <b>B</b>), an experimental law.", "<b>Linear velocity</b> of a point of a rotating body:  <b>v</b> = <b>ω</b> × <b>r</b>, where <b>ω</b> (angular velocity) is the rate of change of angular displacement.",
    "<b>Torque</b> (turning effect of a force):  <b>τ</b> = <b>r</b> × <b>F</b>, directed along the axis of rotation.   <b>Angular momentum:</b>  <b>L</b> = <b>r</b> × <b>p</b>."])
N.example("L = r × p. If r = 4î + 6ĵ – 3k̂ and p = 2î + 4ĵ – 5k̂, find L. (Example 2.7)", ["î: (6)(–5) – (–3)(4) = –30 + 12 = –18", "ĵ: (–3)(2) – (4)(–5) = –6 + 20 = 14", "k̂: (4)(4) – (6)(2) = 16 – 12 = 4", "Check: <b>L</b>·<b>r</b> = –72 + 84 – 12 = 0, so <b>L</b> is perpendicular to <b>r</b> as it must be."], "<b>L</b> = –18î + 14ĵ + 4k̂")
N.example("P = 4î – ĵ + 8k̂ and Q = 2î – mĵ + 4k̂ have the same direction. Find m. (Example 2.9)", ["Components are in proportion: 4/2 = (–1)/(–m) = 8/4 = 2", "1/m = 2"], "m = ½")
N.tbl([["Point", "Scalar product", "Vector product"], ["Formula", "PQ cos θ", "PQ sin θ, direction by screw rule"], ["Result", "scalar", "vector perpendicular to both"], ["Order", "commutative", "changes sign when the order is changed"], ["θ = 0°", "maximum, PQ", "zero vector"], ["θ = 90°", "zero", "maximum magnitude PQ"], ["Test for", "perpendicular vectors (<b>P</b>·<b>Q</b> = 0)", "parallel vectors (<b>P</b> × <b>Q</b> = 0)"], ["Examples", "work, power, flux", "torque, angular momentum, magnetic force"]], [2.8, 6.6, 7.6])

N.h1("7. Introduction to Calculus")
N.para("<b>Calculus</b> is the study of <b>continuous</b> (not discrete) changes in mathematical quantities. It was developed by G. W. Leibnitz and Sir Isaac Newton in the 17th century. It has two branches: differential and integral calculus.")
N.para("<b>Function:</b> in y = f(x), x is the <b>independent variable</b> and y the <b>dependent variable</b>; each x gives a value of y. Example: x = position of a particle, y = its velocity at that position.")
N.h2("Differential calculus: rate of change")
N.figure(fig["deriv"], 16.4, "From average rate of change (chord AB) to rate at a point (tangent PQ)")
N.derivation("Derivative as the slope of the tangent", ["A and B are points on the curve y = f(x) at x_0 and x_0 + Δx. The slope of the line AB is the <b>average rate of change</b>:", r"\tan\theta=\frac{\Delta y}{\Delta x}", "Make Δx smaller: B slides towards A. When Δx → 0, B coincides with A and the line AB becomes the <b>tangent</b> PQ at A. Both Δy and Δx tend to zero, but their <b>ratio does not become zero</b>; it becomes the slope of the tangent:", r"\frac{dy}{dx}=\lim_{\Delta x\to0}\frac{\Delta y}{\Delta x}=\lim_{\Delta x\to0}\frac{f(x+\Delta x)-f(x)}{\Delta x}", "<b>dy/dx is the derivative of y with respect to x = rate of change of y with x.</b> Finding it is called <b>differentiation</b>."])
N.para("<b>Illustration (y = x^2):</b>  [(x + Δx)^2 – x^2]/Δx = [2xΔx + (Δx)^2]/Δx = 2x + Δx.  As Δx → 0 this becomes <b>2x</b>, in agreement with the rule nx^{n–1}.")
N.para("<b>In physics:</b> velocity v = dx/dt (slope of the x–t graph), acceleration a = dv/dt (slope of the v–t graph), force F = dp/dt, current I = dq/dt.")
N.h2("Properties of derivatives")
N.para("Property 3 is the <b>product rule</b>, 4 the <b>quotient rule</b> and 5 the <b>Chain rule</b> (when x itself depends on time t):", after=1)
N.eqs(r"1.\ \ \frac{d(s\,f)}{dx}=s\,\frac{df}{dx}\ \ (s=\mathrm{constant})\qquad\qquad 2.\ \ \frac{d}{dx}(f_1+f_2)=\frac{df_1}{dx}+\frac{df_2}{dx}", r"3.\ \ \frac{d}{dx}(f_1f_2)=f_1\frac{df_2}{dx}+f_2\frac{df_1}{dx}\qquad\qquad 4.\ \ \frac{d}{dx}\!\left(\frac{f_1}{f_2}\right)=\frac{1}{f_2}\frac{df_1}{dx}-\frac{f_1}{f_2^{\,2}}\frac{df_2}{dx}", r"5.\ \ \frac{df(x)}{dt}=\frac{df(x)}{dx}\cdot\frac{dx}{dt}")
N.h2("Integral calculus: area under a curve")
N.para("Integration is the <b>reverse of differentiation</b>. Physically, the integral of f(x) is the <b>area under the curve</b> of f(x) against x.")
N.figure(fig["integ"], 16.4, "Area under a straight line, and under any curve by thin strips")
N.derivation("Area under a curve as an integral", ["<b>Straight line:</b> area from a to b = rectangle + triangle = f(a)(b – a) + ½(b – a)[f(b) – f(a)].", "<b>Any curve:</b> no simple formula exists, so divide the area into n thin vertical strips. Each strip is so thin that it is almost a rectangle of width (x_i – x_{i–1}) and height f(x_i):", r"\mathrm{Area}\approx\sum_{i=1}^{n}\Delta A_i=\sum_{i=1}^{n}(x_i-x_{i-1})\,f(x_i)", "As n increases, the rectangles fit the curve better. In the limit n → ∞ the sum is exact:", r"\int_{a}^{b}f(x)\,dx=\lim_{n\to\infty}\sum_{i=1}^{n}(x_i-x_{i-1})\,f(x_i)", "This is the <b>definite integral</b> of f(x) from x = a to x = b."])
N.eqs(r"F(x)=\int f(x)\,dx\ \ (\mathrm{indefinite\ integral})\qquad\Rightarrow\qquad f(x)=\frac{dF(x)}{dx}", r"\int_a^b f(x)\,dx=\left[F(x)\right]_a^b=F(b)-F(a)")
N.para("<b>Properties:</b>  (1) ∫[f_1(x) + f_2(x)]dx = ∫f_1(x)dx + ∫f_2(x)dx    (2) ∫K f(x)dx = K∫f(x)dx, K constant.   An indefinite integral also carries a constant of integration C, because the derivative of a constant is zero.")
N.para("<b>In physics:</b> displacement = ∫v dt (area under the v–t graph);  change in velocity = ∫a dt;  work = ∫F dx (area under the F–x graph);  impulse = ∫F dt.")
N.h2("Standard derivatives and integrals")
N.tbl([["f(x)", "Derivative df/dx", "f(x)", "Integral ∫f(x)dx"], ["x^n", "nx^{n–1}", "x^n (n ≠ –1)", "x^{n+1}/(n + 1)"], ["e^x ;  e^{ax}", "e^x ;  ae^{ax}", "1/x", "ln x"], ["ln x", "1/x", "sin x", "–cos x"], ["sin x", "cos x", "cos x", "sin x"], ["cos x", "–sin x", "e^x", "e^x"], ["tan x", "sec^2 x", "constant k", "kx"], ["cot x", "–cosec^2 x", "", ""], ["sec x", "sec x tan x", "", ""], ["cosec x", "–cosec x cot x", "", ""]], [3.6, 4.8, 3.8, 4.8])
N.box("remember", "Sign trick", "Derivatives of all the ‘<b>co</b>’ functions (cos, cot, cosec) are <b>negative</b>. Angles must be in <b>radian</b> in calculus.")
N.example("Find the derivatives of (a) x^8, (b) x^3 + sin x, (c) x^3 sin x. (Example 2.10)", ["(a) nx^{n–1} = 8x^7", "(b) add the separate derivatives: 3x^2 + cos x", "(c) product rule: x^3 d(sin x)/dx + sin x d(x^3)/dx"], "8x^7;   3x^2 + cos x;   x^3cos x + 3x^2 sin x")
N.example("Evaluate (a) ∫x^8 dx, (b) ∫x^2 dx from 2 to 5, (c) ∫(x + sin x)dx. (Example 2.11)", ["(a) x^9/9", "(b) [x^3/3] from 2 to 5 = (5^3 – 2^3)/3 = (125 – 8)/3 = 117/3 = 39", "(c) x^2/2 – cos x"], "x^9/9;   39;   x^2/2 – cos x")
N.example("The position of a particle is x = 2t^3 – 4t (metre, second). Find its velocity and acceleration at t = 2 s.", ["v = dx/dt = 6t^2 – 4 = 24 – 4 = 20 m/s", "a = dv/dt = 12t = 24 m/s^2"], "v = 20 m/s,  a = 24 m/s^2")

N.box("board", "CET / NEET / JEE corner", ["Equal forces P at 120° give resultant P.  If |<b>A</b> + <b>B</b>| = |<b>A</b> – <b>B</b>|, then <b>A</b> is perpendicular to <b>B</b>.", "If |<b>A</b> × <b>B</b>| = <b>A</b>·<b>B</b>, then tan θ = 1, θ = 45°.   For any two vectors, |<b>A</b> × <b>B</b>|^2 + (<b>A</b>·<b>B</b>)^2 = A^2B^2.", "<b>Direction cosines:</b> cos α = A_x/A, cos β = A_y/A, cos γ = A_z/A and cos^2α + cos^2β + cos^2γ = 1.", "<b>Maxima and minima:</b> dy/dx = 0 at both; the second derivative is negative at a maximum and positive at a minimum.", "Unit vector perpendicular to both <b>A</b> and <b>B</b> = (<b>A</b> × <b>B</b>)/|<b>A</b> × <b>B</b>|."])

N.h1("8. Textbook Exercise – Answers")
N.h2("Q1. Choose the correct option")
N.tbl([["No.", "Answer", "Reason"], ["i", "(D) 5 N along –x-axis", "opposite forces: 15 – 10, towards the larger"], ["ii", "(C) same magnitude and direction", "definition of equal vectors"], ["iii", "(A) zero", "1 × 1 × cos 90° = 0"], ["iv", "(D) √3/2", "1 × 1 × sin 60°"], ["v", "(C) A × B = B × A", "wrong: the cross product changes sign"]], [1.4, 6.2, 9.4])
N.h2("Q2. Answer the following")
N.qa([("i) Show that a = (î – ĵ)/√2 is a unit vector.", "|<b>a</b>| = √[(1/√2)^2 + (–1/√2)^2] = √(½ + ½) = <b>1</b>. Hence it is a unit vector."), ("ii) v_1 = 3î + 4ĵ + k̂, v_2 = î – ĵ – k̂. Magnitude of v_1 + v_2?", "Sum = 4î + 3ĵ + 0k̂;  magnitude = √(16 + 9) = <b>5</b>"),
    ("iii) v_1 = 2î – 3ĵ, v_2 = –6î + 5ĵ. Magnitude and direction of the sum?", "Sum = –4î + 2ĵ;  magnitude = √(16 + 4) = √20 = <b>2√5</b>;  tan θ = 2/(–4), so <b>θ = tan^-1(–½)</b>. Since x is negative and y positive, the vector is in the second quadrant: 180° – 26.6° = 153.4° with +x-axis."),
    ("iv) A vector parallel to v = î – 2ĵ with magnitude 10?", "|<b>v</b>| = √5; unit vector = (î – 2ĵ)/√5; required vector = <b>(10/√5)î – (20/√5)ĵ</b>"), ("v) Show that a = 2î + 5ĵ – 6k̂ and b = î + (5/2)ĵ – 3k̂ are parallel.", "Ratios of components: 2/1 = 5/(5/2) = (–6)/(–3) = 2. So <b>a</b> = 2<b>b</b>; the vectors are parallel.")])
N.h2("Q3. Solve the following")
N.qa([("i) a × b for a = 2î + 3ĵ, b = 3î + 5ĵ?", "Only k̂ survives: (2)(5) – (3)(3) = 1.  <b>a × b = k̂</b>"), ("ii) Show that a = 2î + 3ĵ + 6k̂, b = 3î – 6ĵ + 2k̂, c = 6î + 2ĵ – 3k̂ are mutually perpendicular.", ["<b>a</b>·<b>b</b> = 6 – 18 + 12 = 0;   <b>b</b>·<b>c</b> = 18 – 12 – 6 = 0;   <b>a</b>·<b>c</b> = 12 + 6 – 18 = 0", "Each dot product is zero, so each pair is perpendicular."]),
    ("iii) v_1 × v_2 for v_1 = 2î + 3ĵ – k̂, v_2 = î + 2ĵ – 3k̂?", "î[(3)(–3) – (–1)(2)] + ĵ[(–1)(1) – (2)(–3)] + k̂[(2)(2) – (3)(1)] = <b>–7î + 5ĵ + k̂</b>"), ("iv) v_1 = 5î + 2ĵ and v_2 = aî – 6ĵ are perpendicular. a = ?", "Dot product = 0: 5a – 12 = 0 → <b>a = 12/5</b>"),
    ("v) Derivatives of x sin x;  x^4 + cos x;  x/sin x?", ["(i) <b>sin x + x cos x</b>     (ii) <b>4x^3 – sin x</b>", "(iii) quotient rule: <b>1/sin x – x cos x/sin^2 x</b>."]),
    ("vi) Prove that d/dx (sin x/cos x) = sec^2 x.", ["Take f_1 = sin x, f_2 = cos x in the quotient rule:", r"\frac{d}{dx}\!\left(\frac{\sin x}{\cos x}\right)=\frac{1}{\cos x}(\cos x)-\frac{\sin x}{\cos^{2}x}(-\sin x)=\frac{\cos^{2}x+\sin^{2}x}{\cos^{2}x}=\frac{1}{\cos^{2}x}=\sec^{2}x"]),
    ("vii) Evaluate ∫sin x dx from 0 to π/2, and ∫x dx from 1 to 5.", ["(i) [–cos x] = –cos(π/2) + cos 0 = 0 + 1 = <b>1</b>", "(ii) [x^2/2] = (25 – 1)/2 = <b>12</b>"])])

N.h1("Quick Revision")
N.tbl([["Topic", "Remember"], ["Unit vector", "vector ÷ its magnitude"], ["Resultant", "R = √(P^2 + Q^2 + 2PQ cos θ);  tan α = Q sin θ/(P + Q cos θ)"], ["Components", "R_x = R cos θ, R_y = R sin θ;  R = √(R_x^2 + R_y^2 + R_z^2)"], ["Dot product", "PQ cos θ = P_xQ_x + P_yQ_y + P_zQ_z;  zero if perpendicular"], ["Cross product", "PQ sin θ, by determinant;  zero if parallel;  = area of parallelogram"], ["Unit vectors", "î × ĵ = k̂, ĵ × k̂ = î, k̂ × î = ĵ (cyclic +)"], ["Derivative", "slope of tangent;  d(x^n)/dx = nx^{n–1}"], ["Product / quotient", "(uv)′ = uv′ + vu′;   (u/v)′ = u′/v – uv′/v^2"], ["Integral", "area under the curve;  ∫x^n dx = x^{n+1}/(n + 1);  F(b) – F(a)"]], [3.8, 13.2])
N.h1("Practice MCQs"); N.n = 0
N.mcqs([("Which is a vector quantity?", ["work", "speed", "displacement", "energy"], "c"), ("Two forces 3 N and 4 N act at 90°. The resultant is", ["1 N", "5 N", "7 N", "12 N"], "b"), ("Two equal forces of 10 N act at 120°. The resultant is", ["0 N", "10 N", "17.3 N", "20 N"], "b"), ("The unit vector along 3î + 4ĵ is", ["3î + 4ĵ", "(3î + 4ĵ)/5", "(3î + 4ĵ)/7", "î + ĵ"], "b"),
    ("If A·B = 0 for two non-zero vectors, the angle between them is", ["0°", "45°", "90°", "180°"], "c"), ("k̂ × ĵ equals", ["î", "–î", "ĵ", "0"], "b"), ("The area of a parallelogram with sides 3î + 4ĵ and î + 2ĵ is", ["2 units", "5 units", "10 units", "11 units"], "a"), ("(2î + 3ĵ + k̂)·(4î + 2k̂) =", ["8", "10", "12", "13"], "b"),
    ("d/dx (cos x) is", ["sin x", "–sin x", "sec x", "–cos x"], "b"), ("The integral of 3t^2 from t = 0 to t = 2 is", ["6", "8", "12", "24"], "b"), ("The area under a velocity–time graph gives", ["acceleration", "displacement", "force", "power"], "b"), ("If |A × B| = A·B, the angle between A and B is", ["30°", "45°", "60°", "90°"], "b")])
N.answer_key()
finish(N, "P11_Ch02_Mathematical_Methods", "Mathematical Methods – Notes", ["scalar", "vector", "Zero (null)", "Resultant", "Negative", "Equal vectors", "Position vector", "Unit vector", "same type", "Parallel", "Anti-parallel", "Triangle law", "commutative", "associative", "Parallelogram", "Resolution", "rectangular components", "Scalar product", "Projection", "Distributive", "Power", "Work", "Vector product", "right-hand screw", "determinant", "Magnetic force", "Torque", "Angular momentum", "Linear velocity", "Leibnitz", "independent variable", "derivative", "tangent", "Chain rule", "definite integral", "indefinite", "strips"])
