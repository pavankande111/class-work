from m2 import *
def pc(c, r, deg): a = math.radians(deg); return (c[0] + r * math.cos(a), c[1] + r * math.sin(a))
def circ(ax, c=(0, 0), r=1.0): ax.add_patch(Circle(c, r, fill=False, ec=INK, lw=1.6))
def ang_arc(ax, v, a, b, r=0.28, **kw):
    a1 = math.degrees(math.atan2(a[1] - v[1], a[0] - v[0])); a2 = math.degrees(math.atan2(b[1] - v[1], b[0] - v[0]))
    lo, hi = sorted([a1, a2]);
    if hi - lo > 180: lo, hi = hi, lo + 360
    ax.add_patch(Arc(v, 2 * r, 2 * r, theta1=lo, theta2=hi, color=INK, lw=1.1))

# F1: tangents PA, PB from external P; angle APB = 50
f, ax = canvas(3.6, 2.6)
O = (0, 0); d = 1 / math.sin(math.radians(25)); Pp = (d, 0)
A, B = pc(O, 1, 65), pc(O, 1, -65)
circ(ax); seg(ax, Pp, A); seg(ax, Pp, B); seg(ax, O, A, lw=1.2, ls="--"); seg(ax, O, B, lw=1.2, ls="--")
rt_mark(ax, A, O, Pp, .12); rt_mark(ax, B, O, Pp, .12)
pts(ax, dict(O=O, A=A, B=B, P=Pp), off=dict(O=(-.22, 0), A=(0, .22), B=(0, -.22), P=(.28, 0)))
txt(ax, (Pp[0] - 0.75, 0.0), "50°", fs=9); ax.set_xlim(-1.4, 3.0)
f1 = save(f, "tang")

# F2: cyclic quadrilateral
f, ax = canvas(3.4, 3.0)
circ(ax); Q = {"A": pc(O, 1, 120), "B": pc(O, 1, 210), "C": pc(O, 1, 320), "D": pc(O, 1, 50)}
for a, b in [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A")]: seg(ax, Q[a], Q[b])
pts(ax, Q, ctr=O)
txt(ax, (Q["A"][0] + 0.22, Q["A"][1] - 0.28), "100°", fs=9); txt(ax, (Q["B"][0] + 0.38, Q["B"][1] + 0.1), "70°", fs=9)
f2 = save(f, "cyc")

# F3: intersecting chords
f, ax = canvas(3.4, 3.0)
circ(ax); A, B = pc(O, 1, 200), pc(O, 1, 20); C, D = pc(O, 1, 110), pc(O, 1, 290)
# chords AB and CD intersect at P
def inter(p1, p2, p3, p4):
    p1, p2, p3, p4 = map(np.array, (p1, p2, p3, p4)); M = np.array([p2 - p1, p3 - p4]).T; t = np.linalg.solve(M, p3 - p1); return tuple(p1 + t[0] * (p2 - p1))
Pp = inter(A, B, C, D)
seg(ax, A, B); seg(ax, C, D)
pts(ax, dict(A=A, B=B, C=C, D=D, P=Pp), ctr=O, off=dict(P=(.2, .2)))
perp_label(ax, A, Pp, "4", -1, .2); perp_label(ax, Pp, B, "6", -1, .2); perp_label(ax, C, Pp, "3", 1, .2); perp_label(ax, Pp, D, "x", 1, .2)
f3 = save(f, "chord")

# F4: tangent PT and secant PAB
f, ax = canvas(4.2, 2.6)
circ(ax); T_ = pc(O, 1, 100); dist = 1 / math.cos(math.radians(80)) if False else None
# external point P on tangent at T: tangent direction at T is perpendicular to OT
tdir = np.array([math.sin(math.radians(100)), -math.cos(math.radians(100))]); Pp = tuple(np.array(T_) + tdir * 2.3)
# secant from P through the circle
Pn = np.array(Pp); u = (np.array(O) + np.array([0.0, -0.1]) - Pn); u /= np.hypot(*u)
b = Pn.dot(u) * 0 ; # solve |P+tu|=1
ph = Pn; B_ = ph; qa = 1.0; qb = 2 * ph.dot(u); qc = ph.dot(ph) - 1; disc = math.sqrt(qb * qb - 4 * qa * qc)
t1, t2 = (-qb - disc) / 2, (-qb + disc) / 2; A_ = tuple(ph + t1 * u); B_ = tuple(ph + t2 * u)
seg(ax, Pp, T_); seg(ax, Pp, tuple(np.array(B_) + u * 0.0))
pts(ax, dict(T=T_, P=Pp, A=A_, B=B_), ctr=O, off=dict(T=(-.05, .24), P=(.3, 0), A=(-.05, .26), B=(-.05, -.26)))
perp_label(ax, Pp, A_, "4", 1, .24); perp_label(ax, A_, B_, "5", -1, .3); perp_label(ax, Pp, T_, "x", 1, .25)
f4 = save(f, "ts")

# F5: inscribed angle
f, ax = canvas(3.4, 3.0)
circ(ax); A, B, C = pc(O, 1, 230), pc(O, 1, 310 - 360 + 360 - 0), pc(O, 1, 95)
A, B = pc(O, 1, 220), pc(O, 1, 300)
Cc = pc(O, 1, 100)
seg(ax, Cc, A); seg(ax, Cc, B); seg(ax, O, A, lw=1.2, ls="--"); seg(ax, O, B, lw=1.2, ls="--")
pts(ax, dict(O=O, A=A, B=B, C=Cc), ctr=O, off=dict(O=(.0, .2)))
txt(ax, (Cc[0] + 0.02, Cc[1] - 0.28), "40°", fs=9)
ax.add_patch(Arc(O, 2.25, 2.25, theta1=220, theta2=300, color="#C00000", lw=2.2))
f5 = save(f, "insc")

P = new("Circle")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The number of tangents that can be drawn to a circle from a point outside it is ______.", ["0", "1", "2", "infinite"])
P.Q("A tangent to a circle is ______ to the radius at the point of contact.", ["parallel", "perpendicular", "at 45°", "equal"])
P.Q("The opposite angles of a cyclic quadrilateral are ______.", ["equal", "complementary", "supplementary", "right angles"])
P.Q("The measure of an inscribed angle is ______ the measure of the arc it intercepts.", ["equal to", "twice", "half of", "one-third of"])
P.Q("Two circles of radii 5 cm and 3 cm touch each other externally. The distance between their centres is ______.", ["2 cm", "8 cm", "15 cm", "4 cm"])
P.Q("If chords AB and CD of a circle intersect inside the circle at P, then ______.", ["AP × PB = CP × PD", "AP + PB = CP + PD", "AP × CP = PB × PD", "AP = CP"])
P.Q("The angle subtended by a diameter on the circle is ______.", ["60°", "90°", "120°", "180°"])
P.Q("The tangent segments drawn from an external point to a circle are ______.", ["unequal", "equal", "parallel", "perpendicular"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("A line which intersects a circle in two distinct points is called a ______.")
P.Q("The angle between a tangent and a chord through the point of contact is equal to the ______ angle in the alternate segment.")
P.Q("A circle can be drawn through ______ non-collinear points, and the circle is unique.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("A tangent to a circle intersects the circle in exactly one point.")
P.Q("A parallelogram inscribed in a circle must be a rectangle.")
P.Q("Two circles touching internally have exactly two common points.")
P.sub("Match the pairs:")
P.Q("Match the theorem in Column A with its result in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Tangent segment theorem", "a. PT<sup>2</sup> = PA × PB"), ("2. Tangent–secant theorem", "b. Tangent segments from an external point are congruent"), ("3. Theorem of intersecting chords", "c. AP × PB = CP × PD"), ("4. Cyclic quadrilateral theorem", "d. Opposite angles are supplementary")], widths=[7.0, 10.0])
P.sub("Observe the figure and answer:")
P.Q("In the figure, PA and PB are tangents to the circle with centre O, and ∠APB = 50°.", keep=True); P.picture(f1, 6.0)
P.parts(["(a) Find ∠OAP.", "(b) Find ∠AOB."])
P.Q("ABCD is a cyclic quadrilateral. ∠A = 100° and ∠B = 70° (figure not to scale).", keep=True); P.picture(f2, 5.2)
P.parts(["(a) Find ∠C.", "(b) Find ∠D."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["State the tangent segment theorem.",
          "State the theorem of the inscribed angle.",
          "State the theorem of the angle between a tangent and a secant.",
          "State the theorem of intersecting chords of a circle.",
          "Two circles of radii 4 cm and 9 cm touch each other externally. Find the distance between their centres. What would it be if they touched internally?",
          "The radius of a circle is 5 cm. A tangent is drawn from a point P at a distance of 13 cm from the centre. Find the length of the tangent segment.",
          "The measure of an arc of a circle is 110°. Find the measure of the inscribed angle that intercepts this arc.",
          "ABCD is a cyclic quadrilateral. If ∠A = 85°, find ∠C. If ∠B = 100°, find ∠D."]: P.Q(q)
P.Q("In the figure, chords AB and CD intersect at P. Find x.", keep=True); P.picture(f3, 5.2)
P.Q("In the figure, PT is a tangent and PAB is a secant to the circle. Find x.", keep=True); P.picture(f4, 6.5)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Prove that the tangent at any point of a circle is perpendicular to the radius through the point of contact.",
          "Prove that the tangent segments drawn from an external point to a circle are equal.",
          "A, B and C are points on a circle with centre O, and the inscribed angle ∠ACB = 40°. Find the measure of arc AB (not containing C) and ∠AOB.",
          "The tangent at a point T on a circle makes an angle of 50° with chord TA. Find the measure of the arc TA intercepted by the angle.",
          "Chords AB and CD of a circle intersect at P inside the circle. If AP = 6, PB = 4 and CP = 3, find PD.",
          "From an external point P, a tangent PT and a secant PAB are drawn to a circle. If PA = 3 cm and AB = 9 cm, find PT.",
          "Prove that if a quadrilateral is cyclic, then its opposite angles are supplementary."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Prove that the angle subtended by an arc at the centre of a circle is double the angle subtended by it at any point on the remaining part of the circle.",
          "Prove that the angle between a tangent and a chord through the point of contact is equal to the angle subtended by the chord in the alternate segment.",
          "Prove the theorem of intersecting chords: if chords AB and CD of a circle intersect at P inside the circle, then AP × PB = CP × PD.",
          "Prove the tangent–secant theorem: if a tangent PT and a secant PAB are drawn to a circle from an external point P, then PT<sup>2</sup> = PA × PB."]: P.Q(q)
done(P, "M2_Ch03_Circle", "Circle")
