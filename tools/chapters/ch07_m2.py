from m2 import *

# F1: sector OAB, r = 21, angle 60
f, ax = canvas(3.2, 2.8)
O = (0, 0); r = 3.0
A = (r, 0); B = (r * math.cos(math.radians(60)), r * math.sin(math.radians(60)))
ax.add_patch(Wedge(O, r, 0, 60, fc="#FFF2CC", ec=INK, lw=1.6)); ax.add_patch(Arc(O, 1.0, 1.0, theta1=0, theta2=60, color=INK, lw=1.1))
pts(ax, dict(O=O, A=A, B=B), off=dict(O=(-.25, -.2), A=(.25, -.15), B=(.1, .3)))
txt(ax, (0.78, 0.25), "60°", fs=9); perp_label(ax, O, A, "21 cm", -1, .28)
f1 = save(f, "sector")

# F2: segment, r = 10, angle 90
f, ax = canvas(3.2, 2.8)
r = 3.0; A, B = (r, 0), (0, r)
th = np.linspace(0, math.pi / 2, 60); arc = [(r * math.cos(t), r * math.sin(t)) for t in th]
ax.add_patch(Polygon([A] + arc[::-1][::-1] + [B], closed=True, fc="#DDEBF7", ec="none")); ax.plot([p[0] for p in arc], [p[1] for p in arc], color=INK, lw=1.6)
seg(ax, A, B); seg(ax, O, A, lw=1.1, ls="--"); seg(ax, O, B, lw=1.1, ls="--")
pts(ax, dict(O=O, A=A, B=B), off=dict(O=(-.25, -.2), A=(.25, -.15), B=(-.1, .28)))
txt(ax, (0.5, 0.5), "90°", fs=9); perp_label(ax, O, A, "10 cm", -1, .28); rt_mark(ax, O, A, B, .25)
f2 = save(f, "segment")

# F3: toy = cone on hemisphere (r = 7, cone height 24)
f, ax = canvas(2.8, 3.6)
r = 1.4; h = 4.8
ax.add_patch(Wedge((0, 0), r, 180, 360, fc="#FCE4D6", ec=INK, lw=1.6))
ax.plot([-r, r], [0, 0], color=INK, lw=1.2, ls="--")
ax.add_patch(Polygon([(-r, 0), (r, 0), (0, h)], closed=True, fc="#DDEBF7", ec=INK, lw=1.6))
seg(ax, (0, 0), (0, h), lw=1.1, ls="--"); seg(ax, (0, 0), (r, 0), lw=1.1)
txt(ax, (0.7, -0.22), "7 cm", fs=9); txt(ax, (0.42, 2.4), "24 cm", fs=9)
f3 = save(f, "toy")

# F4: capsule = cylinder with hemispherical ends (r = 3.5, total length 20)
f, ax = canvas(4.8, 1.8)
r = 1.0; L = 4.2
ax.add_patch(Polygon([(0, -r), (L, -r), (L, r), (0, r)], closed=True, fc="#E2F0D9", ec="none"))
ax.add_patch(Wedge((0, 0), r, 90, 270, fc="#E2F0D9", ec=INK, lw=1.6)); ax.add_patch(Wedge((L, 0), r, -90, 90, fc="#E2F0D9", ec=INK, lw=1.6))
seg(ax, (0, r), (L, r)); seg(ax, (0, -r), (L, -r)); seg(ax, (0, -r), (0, r), lw=1, ls="--"); seg(ax, (L, -r), (L, r), lw=1, ls="--")
txt(ax, (L / 2, 0), "cylinder", fs=9); txt(ax, (L / 2, -1.45), "length of cylindrical part = 13 cm", fs=9); txt(ax, (0.0, 0.0), "", fs=9)
txt(ax, (-0.5, 0.0), "r", fs=10)
f4 = save(f, "capsule")

P = new("Mensuration")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The length of an arc of a circle of radius r subtending an angle θ° at the centre is ______.", ["(θ/360) × 2πr", "(θ/360) × πr<sup>2</sup>", "(θ/180) × πr<sup>2</sup>", "θ × 2πr"])
P.Q("The area of a sector of a circle of radius r with central angle θ° is ______.", ["(θ/360) × πr<sup>2</sup>", "(θ/360) × 2πr", "θ × πr<sup>2</sup>", "(360/θ) × πr<sup>2</sup>"])
P.Q("The curved surface area of a cone of radius r and slant height l is ______.", ["2πrl", "πrl", "πr<sup>2</sup>l", "πr(r + l)"])
P.Q("The volume of a sphere of radius r is ______.", ["(4/3)πr<sup>3</sup>", "4πr<sup>2</sup>", "(2/3)πr<sup>3</sup>", "πr<sup>3</sup>"])
P.Q("The total surface area of a hemisphere of radius r is ______.", ["2πr<sup>2</sup>", "3πr<sup>2</sup>", "4πr<sup>2</sup>", "(2/3)πr<sup>3</sup>"])
P.Q("When a solid is melted and recast into another solid, ______ remains the same.", ["the surface area", "the volume", "the shape", "the height"])
P.Q("The volume of a cone of radius r and height h is ______.", ["(1/3)πr<sup>2</sup>h", "πr<sup>2</sup>h", "(2/3)πr<sup>2</sup>h", "(1/3)πrh"])
P.Q("The area of a minor segment of a circle is ______.", ["area of the sector + area of the triangle", "area of the sector – area of the triangle", "area of the sector × area of the triangle", "area of the circle – area of the sector"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The curved surface area of a cylinder of radius r and height h is ______.")
P.Q("The slant height of a cone with radius 7 cm and height 24 cm is ______ cm.")
P.Q("The portion of a circular region bounded by a chord and the corresponding arc is called a ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The volume of a hemisphere of radius r is (2/3)πr<sup>3</sup>.")
P.Q("A frustum of a cone is obtained by cutting a cone with a plane parallel to its base and removing the smaller cone.")
P.Q("The area of a sector is directly proportional to its central angle.")
P.sub("Match the pairs:")
P.Q("Match the solid in Column A with its volume in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Cylinder", "a. (4/3)πr<sup>3</sup>"), ("2. Cone", "b. πr<sup>2</sup>h"), ("3. Sphere", "c. (1/3)πr<sup>2</sup>h"), ("4. Hemisphere", "d. (2/3)πr<sup>3</sup>")])
P.sub("Observe the figure and answer:")
P.Q("The figure shows a sector OAB of a circle of radius 21 cm with central angle 60°.", keep=True); P.picture(f1, 4.5)
P.parts(["(a) Write the formula for the length of arc AB.", "(b) Find the area of the sector. (π = 22/7)"])
P.Q("The figure shows a toy in the form of a cone mounted on a hemisphere. Both have the same radius 7 cm and the height of the cone is 24 cm.", keep=True); P.picture(f3, 4.0)
P.parts(["(a) Find the slant height of the cone.", "(b) Which parts of the toy contribute to its curved surface area?"])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Write the formulae for the length of an arc and the area of a sector.",
          "Write the formulae for the curved surface area and the volume of a cone.",
          "Find the length of an arc of a circle of radius 14 cm which subtends an angle of 90° at the centre. (π = 22/7)",
          "Find the area of a sector of a circle of radius 6 cm with central angle 120°. (π = 3.14)",
          "The radius of a sphere is 7 cm. Find its surface area and volume. (π = 22/7)",
          "A cylinder has radius 7 cm and height 10 cm. Find its curved surface area and volume. (π = 22/7)",
          "A cone has base radius 6 cm and height 8 cm. Find its slant height and curved surface area. (π = 3.14)",
          "A metallic sphere of radius 3 cm is melted and recast into small spheres of radius 1 cm. How many small spheres are formed?",
          "What is a frustum of a cone? Write the formula for its volume."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Find the area of the minor segment of a circle of radius 10 cm, if the chord subtends a right angle at the centre. (π = 3.14)",
          "A toy is in the form of a cone mounted on a hemisphere, both having radius 7 cm. The height of the cone is 24 cm. Find the total surface area of the toy. (π = 22/7)",
          "A solid metallic cylinder of radius 3 cm and height 8 cm is melted and recast into cones of radius 2 cm and height 3 cm. How many cones are formed?",
          "A bucket in the shape of a frustum of a cone has top radius 22 cm, bottom radius 7 cm and height 20 cm. Find its slant height. (Use l = √(h<sup>2</sup> + (R – r)<sup>2</sup>))",
          "A sector with central angle 90° is cut from a circular park of radius 14 m. Find the length of the curved boundary (arc) of the sector and its area. (π = 22/7)",
          "The radius and height of a cone are 5 cm and 12 cm. It is melted and recast into a cylinder of radius 5 cm. Find the height of the cylinder.",
          "A capsule is in the shape of a cylinder with a hemisphere on both ends. The radius is 3.5 cm and the length of the cylindrical part is 13 cm. Find the total length and the volume of the capsule. (π = 22/7)"]: P.Q(q)
P.picture(f4, 7.5)
P.Q("In the figure, the minor segment is shaded. Find its area. (Radius 10 cm, angle 90°, π = 3.14)", keep=True); P.picture(f2, 4.5)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["A solid is in the shape of a cone standing on a hemisphere with both their radii equal to 1 cm and the height of the cone equal to its radius. Find the volume of the solid in terms of π.",
          "A hemispherical tank of radius 1.75 m is full of water. It is connected with a pipe which empties it at the rate of 7 litres per second. How much time will it take to empty the tank completely? (π = 22/7; 1 m<sup>3</sup> = 1000 litres)",
          "A sector of a circle of radius 10 cm has central angle 216°. It is rolled up into a cone. Find the radius and the height of the cone.",
          "The radii of the circular ends of a frustum of a cone are 14 cm and 7 cm and its height is 24 cm. Find its volume. (π = 22/7)"]: P.Q(q)
done(P, "M2_Ch07_Mensuration", "Mensuration")
