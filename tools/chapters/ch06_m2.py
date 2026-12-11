from m2 import *

# F1: right triangle, AB = 5, BC = 12, AC = 13, right angle at B
f, ax = canvas(3.4, 3.0)
B, C, A = (0.0, 0.0), (6.0, 0.0), (0.0, 2.5)
for p, q in [(A, B), (B, C), (C, A)]: seg(ax, p, q)
rt_mark(ax, B, A, C, .3); pts(ax, dict(A=A, B=B, C=C), off=dict(A=(0, .3), B=(-.3, -.2), C=(.3, -.2)))
perp_label(ax, A, B, "5", 1); perp_label(ax, B, C, "12", -1); perp_label(ax, A, C, "13", -1)
f1 = save(f, "rt")

# F2: tower, observer at distance 30 m, elevation 30 deg
f, ax = canvas(5.0, 2.6)
h = 30 * math.tan(math.radians(30)); X = (0, 0); Bt = (30, 0); Tt = (30, h)
seg(ax, (-3, 0), (34, 0), lw=1.6); seg(ax, Bt, Tt, lw=5, c="#7F7F7F"); seg(ax, X, Tt, lw=1.6, c="#C00000")
ax.add_patch(Arc(X, 12, 12, theta1=0, theta2=30, color=INK, lw=1.2)); txt(ax, (8.3, 1.5), "30°", fs=9)
pts(ax, dict(P=X, B=Bt, T=Tt), off=dict(P=(-.2, -1.6), B=(.2, -1.7), T=(.2, 1.4)), fs=11)
txt(ax, (15, -2.2), "30 m"); txt(ax, (31.9, h / 2), "h"); ax.set_ylim(-4, h + 3.5)
f2 = save(f, "tower")

# F3: angle of depression from a 20 m high cliff, boat at distance
f, ax = canvas(5.0, 2.6)
seg(ax, (0, 0), (0, 20), lw=5, c="#7F7F7F"); seg(ax, (-3, 0), (24, 0), lw=1.6, c="#2E75B6")
seg(ax, (0, 20), (24, 20), lw=1, ls="--"); seg(ax, (0, 20), (20, 0), lw=1.6, c="#C00000")
ax.add_patch(Arc((0, 20), 14, 14, theta1=-45, theta2=0, color=INK, lw=1.2)); txt(ax, (9.5, 17.2), "45°", fs=9)
pts(ax, dict(A=(0, 20), B=(0, 0), S=(20, 0)), off=dict(A=(-1.5, 0.6), B=(-1.5, -1.2), S=(1.3, -1.7)), fs=11)
txt(ax, (-2.6, 10), "20 m"); txt(ax, (10, -2.6), "x"); ax.set_ylim(-5, 23); ax.set_xlim(-6, 26)
f3 = save(f, "depr")

P = new("Trigonometry")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("In a right-angled triangle, sin θ = ______.", ["opposite / hypotenuse", "adjacent / hypotenuse", "opposite / adjacent", "hypotenuse / opposite"])
P.Q("sin<sup>2</sup> θ + cos<sup>2</sup> θ = ______.", ["0", "1", "2", "sin 2θ"])
P.Q("The value of tan 45° is ______.", ["0", "1", "√3", "1/√3"])
P.Q("The value of sin 30° is ______.", ["1/2", "√3/2", "1", "1/√2"])
P.Q("1 + tan<sup>2</sup> θ = ______.", ["sec<sup>2</sup> θ", "cosec<sup>2</sup> θ", "cot<sup>2</sup> θ", "1"])
P.Q("The angle of elevation is the angle formed by the line of sight with the ______ when the object is above the horizontal level.", ["vertical", "horizontal", "tangent", "diagonal"])
P.Q("The value of cos 60° + sin 30° is ______.", ["0", "1", "1/2", "√3"])
P.Q("If sin θ = 3/5, then cos θ = ______ (θ is acute).", ["3/4", "4/5", "5/3", "5/4"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The value of sin 90° is ______.")
P.Q("sec θ is the reciprocal of ______.")
P.Q("The angle of depression and the angle of elevation of the same two points are ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The value of sin θ is always less than or equal to 1.")
P.Q("tan 60° = 1/√3.")
P.Q("cos 0° = 0.")
P.sub("Match the pairs:")
P.Q("Match the trigonometric ratios of 30° in Column A with their values in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. sin 30°", "a. √3/2"), ("2. cos 30°", "b. 1/2"), ("3. tan 30°", "c. 1/√3"), ("4. sec 30°", "d. 2/√3")])
P.sub("Observe the figure and answer:")
P.Q("In the figure, ΔABC is right-angled at B with AB = 5, BC = 12 and AC = 13.", keep=True); P.picture(f1, 5.0)
P.parts(["(a) Write sin A and cos A.", "(b) Write tan C and cot C."])
P.Q("The figure shows an observer at P looking at the top T of a tower BT from a distance of 30 m.", keep=True); P.picture(f2, 8.5)
P.parts(["(a) Name the angle of elevation of T from P and write its measure.", "(b) Which trigonometric ratio connects h and 30 m?"])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Write the three Pythagorean trigonometric identities.",
          "Define the angle of elevation and the angle of depression.",
          "If sin θ = 5/13, find cos θ and tan θ.",
          "Find the value of sin 30° cos 60° + cos 30° sin 60°.",
          "Prove that (1 – sin θ)(1 + sin θ) = cos<sup>2</sup> θ.",
          "Prove that tan θ × cot θ = 1.",
          "Evaluate: (sin 45° + cos 45°)<sup>2</sup>.",
          "If tan θ = 1 and θ is acute, find sin θ + cos θ.",
          "Find the value of 2 tan<sup>2</sup> 45° + cos<sup>2</sup> 30° – sin<sup>2</sup> 60°."]: P.Q(q)
P.Q("In the figure, the angle of elevation of the top of a tower from a point 30 m from its foot is 30°. Find the height h of the tower. (√3 = 1.73)", keep=True); P.picture(f2, 8.5)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Prove that sec<sup>2</sup> θ – tan<sup>2</sup> θ = 1.",
          "Prove that (1 + tan<sup>2</sup> θ) cos<sup>2</sup> θ = 1.",
          "Prove that sin θ / (1 + cos θ) + (1 + cos θ) / sin θ = 2 cosec θ.",
          "If sec θ = 5/4, find the values of sin θ, cos θ and cot θ.",
          "From the top of a cliff 20 m high, the angle of depression of a boat is 45°. Find the distance of the boat from the foot of the cliff.",
          "A ladder 10 m long leans against a wall and makes an angle of 60° with the ground. Find the height reached by the ladder on the wall and the distance of its foot from the wall. (√3 = 1.73)",
          "The shadow of a vertical pole of height 6 m is 6√3 m long. Find the angle of elevation of the Sun."]: P.Q(q)
P.Q("In the figure, the angle of depression of the boat S from the top A of a 20 m high cliff is 45°. Find x.", keep=True); P.picture(f3, 8.5)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Prove that (sin θ + cosec θ)<sup>2</sup> + (cos θ + sec θ)<sup>2</sup> = 7 + tan<sup>2</sup> θ + cot<sup>2</sup> θ.",
          "From the top of a 60 m high building, the angles of depression of the top and the bottom of a tower are 30° and 60°. Find the height of the tower. (√3 = 1.73)",
          "From a point on the ground, the angles of elevation of the bottom and the top of a transmission tower fixed at the top of a 20 m high building are 45° and 60°. Find the height of the tower. (√3 = 1.73)",
          "Prove that (cos θ)/(1 – sin θ) = (1 + sin θ)/(cos θ)."]: P.Q(q)
done(P, "M2_Ch06_Trigonometry", "Trigonometry")
