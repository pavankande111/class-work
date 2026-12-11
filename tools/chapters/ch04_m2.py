from m2 import *
def circ(ax, c=(0, 0), r=1.0, **kw): ax.add_patch(Circle(c, r, fill=False, ec=kw.get("ec", INK), lw=kw.get("lw", 1.6), ls=kw.get("ls", "-")))

# F1: tangent from external point P using semicircle on OP
f, ax = canvas(5.0, 2.6)
O, Pp, M = (0.0, 0.0), (3.0, 0.0), (1.5, 0.0); Tt, Tb = (1 / 3, math.sqrt(8) / 3), (1 / 3, -math.sqrt(8) / 3)
circ(ax); circ(ax, M, 1.5, ls="--", lw=1.1)
seg(ax, O, Pp, lw=1.2); seg(ax, Pp, Tt); seg(ax, Pp, Tb); seg(ax, O, Tt, lw=1.2); seg(ax, O, Tb, lw=1.2)
rt_mark(ax, Tt, O, Pp, .12); rt_mark(ax, Tb, O, Pp, .12)
pts(ax, dict(O=O, P=Pp, M=M, T=Tt, S=Tb), off=dict(O=(-.22, 0), P=(.25, 0), M=(0, -.25), T=(-.05, .24), S=(-.05, -.24)))
f1 = save(f, "tang_ext")

# F2: similar triangle construction (scale factor 5/3)
f, ax = canvas(5.4, 3.0)
B, C, A = (0.0, 0.0), (6.0, 0.0), (2.0, 4.0); Cp = (10.0, 0.0)
u = np.array([math.cos(math.radians(-28)), math.sin(math.radians(-28))]); s = 1.5
Bi = [tuple(np.array(B) + u * s * i) for i in range(1, 6)]
for p, q in [(A, B), (B, C), (C, A)]: seg(ax, p, q)
seg(ax, B, Bi[4], lw=1.3); seg(ax, C, Bi[2], lw=1.3, ls="--"); seg(ax, Cp, Bi[4], lw=1.3, ls="--"); seg(ax, C, Cp, lw=1.6); seg(ax, A, Cp, lw=1.6)
for i, b in enumerate(Bi, 1): ax.plot(*b, "o", ms=3, color=INK); ax.text(b[0] - 0.2, b[1] - 0.28, f"B$_{i}$", fontsize=9, ha="center")
pts(ax, dict(A=A, B=B, C=C), off=dict(A=(0, .3), B=(-.3, .15), C=(.25, .25))); ax.plot(*Cp, "o", ms=3, color=INK); ax.text(Cp[0] + 0.25, Cp[1] + 0.25, "C′", fontsize=12, fontweight="bold")
f2 = save(f, "simcon")

# F3: tangent at point P of circle
f, ax = canvas(3.4, 2.6)
circ(ax); Pp = (0, 1.0); seg(ax, (0, 0), Pp, lw=1.3); seg(ax, (-1.6, 1.0), (1.6, 1.0)); rt_mark(ax, Pp, (0, 0), (1.6, 1.0), .15)
pts(ax, dict(O=(0, 0), P=Pp), off=dict(O=(-.2, -.1), P=(.0, .25))); ax.text(1.55, 1.2, "l", fontsize=12, style="italic")
f3 = save(f, "tang_pt")

P = new("Geometric Constructions")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("A tangent to a circle at a point P is perpendicular to ______.", ["the diameter through P", "the radius through P", "any chord through P", "the secant through P"])
P.Q("To draw a triangle similar to ΔABC with sides in the ratio 3 : 5 (new : old), the ray BX is divided into ______ equal parts.", ["3", "5", "8", "2"])
P.Q("If the scale factor is 7/4 (new triangle larger), the number of equal parts marked on the auxiliary ray is ______.", ["4", "7", "11", "3"])
P.Q("The number of tangents that can be drawn from an external point to a circle is ______.", ["1", "2", "3", "4"])
P.Q("In the construction of a tangent from an external point P, the circle drawn on OP as diameter is used because ______.", ["OP is the longest chord", "the angle in a semicircle is 90°", "the tangent is equal to OP", "O is the midpoint of OP"])
P.Q("The incentre of a triangle is the point where the ______ meet.", ["medians", "altitudes", "angle bisectors", "perpendicular bisectors"])
P.Q("The circumcentre of a triangle is the point of intersection of its ______.", ["perpendicular bisectors of sides", "angle bisectors", "medians", "altitudes"])
P.Q("To construct a tangent at a point on a circle, we first draw ______.", ["a chord", "the radius to that point", "a secant", "a diameter parallel to it"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The ratio of the sides of the triangle to be constructed to the corresponding sides of the given triangle is called the ______.")
P.Q("The tangent to a circle at a point is ______ to the radius drawn to that point.")
P.Q("The angle between two tangents drawn from an external point is bisected by the line joining the point to the ______ of the circle.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Only one tangent can be drawn to a circle at a given point on it.")
P.Q("A tangent can be drawn to a circle from a point inside the circle.")
P.Q("In constructing a similar triangle with scale factor less than 1, the points on the auxiliary ray are marked up to the larger of the two numbers in the ratio.")
P.sub("Match the pairs:")
P.Q("Match the point in Column A with how it is found in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Circumcentre", "a. Intersection of angle bisectors"), ("2. Incentre", "b. Intersection of perpendicular bisectors of sides"), ("3. Centre of a circle", "c. Intersection of perpendicular bisectors of two chords")], widths=[6.0, 11.0])
P.sub("Observe the figure and answer:")
P.Q("The figure shows the construction of tangents PT and PS to a circle with centre O from the external point P. M is the midpoint of OP. The dashed circle has OP as its diameter.", keep=True); P.picture(f1, 8.5)
P.parts(["(a) Why is ∠OTP = 90°?", "(b) What is the relation between PT and PS?"])
P.Q("In the figure, ΔAB′C′-type construction (here ΔABC′) is made similar to ΔABC using the auxiliary ray BX with points B<sub>1</sub>, …, B<sub>5</sub> at equal distances. B<sub>3</sub> is joined to C and a line through B<sub>5</sub> is drawn parallel to B<sub>3</sub>C meeting BC produced at C′.", keep=True); P.picture(f2, 9.0)
P.parts(["(a) What is the scale factor of ΔABC′ to ΔABC?", "(b) If BC = 6 cm, find BC′."])

P.section("SECTION C: 2 MARKS QUESTIONS")
P.sub("Construct (write the steps only for the first two questions; for the rest draw the figure with the construction arcs):")
for q in ["Draw a circle of radius 3.5 cm and take a point P on it. Construct a tangent to the circle at P (use the centre).",
          "Draw a circle of radius 3 cm. Take a point Q on it and construct the tangent at Q without using the centre (use the tangent–chord theorem).",
          "Draw a circle of radius 2.8 cm with centre O. Take a point A on it and draw the tangent to the circle at A.",
          "Draw ΔABC in which AB = 5 cm, BC = 6 cm and ∠B = 60°. Draw its circumcircle.",
          "Draw ΔPQR with PQ = 6 cm, QR = 5.5 cm and ∠Q = 80°. Draw its incircle.",
          "Draw a circle with radius 3 cm. Draw a chord AB of length 5 cm and the perpendicular bisector of AB. Where does it pass?"]: P.Q(q)
P.Q("In the figure, a tangent l is drawn at P to a circle with centre O. Why is l perpendicular to OP?", keep=True); P.picture(f3, 5.0)

P.section("SECTION D: 3 MARKS QUESTIONS")
P.sub("Construct:")
for q in ["Draw ΔABC in which BC = 6 cm, ∠B = 50° and ∠C = 60°. Construct ΔAB′C′ similar to ΔABC such that its sides are 3/4 of the corresponding sides of ΔABC.",
          "Draw ΔPQR with PQ = 4 cm, QR = 6 cm and ∠Q = 70°. Construct ΔPQ′R′ similar to ΔPQR such that its sides are 5/3 times the corresponding sides of ΔPQR.",
          "Draw a circle of radius 3 cm. Take a point P at a distance of 7 cm from its centre. Construct two tangents to the circle from P. Measure the length of the tangent segments.",
          "Draw a circle of radius 3.2 cm with centre O. Take a point A outside it such that OA = 6.5 cm. Draw tangents from A to the circle.",
          "Draw ΔABC with AB = 7 cm, BC = 6 cm and ∠B = 90°. Construct ΔABC′ similar to ΔABC with scale factor 4/7.",
          "Draw ΔDEF in which DE = 5 cm, EF = 6 cm and DF = 7 cm. Construct a triangle similar to it with sides 6/5 times those of ΔDEF."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Draw ΔABC with BC = 7 cm, ∠B = 60° and AB = 5 cm. Construct a triangle similar to ΔABC with sides 5/7 of the corresponding sides of ΔABC. Write the steps of construction.",
          "Draw a circle with centre O and radius 3.5 cm. Take a point P at a distance of 8 cm from O. Draw the two tangents from P. Write the steps and justify the construction (why ∠OTP = 90°).",
          "Draw an equilateral triangle of side 6 cm. Construct its incircle and circumcircle. Measure the radius of each and verify that circumradius = 2 × inradius.",
          "Draw ΔXYZ with XY = 6 cm, ∠Y = 45° and ∠X = 75°. Construct a similar triangle whose sides are 7/4 of the corresponding sides of ΔXYZ."]: P.Q(q)
done(P, "M2_Ch04_Geometric_Constructions", "Geometric Constructions")
