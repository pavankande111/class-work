from p1 import *
import numpy as np
from matplotlib.patches import Ellipse, Arc, FancyArrowPatch, Circle

# --- Figure 1: convex lens, object beyond 2F (f = 10 cm, u = -30 cm), image left for the student ---
f, ax, lens = fig("lens", 6.6, 2.8)
fl, u, ho = 10, -30, 3
ax.plot([-38, 26], [0, 0], color="#333", lw=1)
ax.annotate("", xy=(0, 6.2), xytext=(0, -6.2), arrowprops=dict(arrowstyle="<|-|>", lw=1.6, color="#1F4E79"))
ax.annotate("", xy=(u, ho), xytext=(u, 0), arrowprops=dict(arrowstyle="-|>", lw=2.2, color="#222"))
ax.text(u - 1.2, ho + 0.4, "B", fontsize=11, fontweight="bold"); ax.text(u - 1.0, -1.2, "A", fontsize=11, fontweight="bold")
for xx, lab in [(-20, "2F$_1$"), (-10, "F$_1$"), (10, "F$_2$"), (20, "2F$_2$")]:
    ax.plot(xx, 0, "ko", ms=3.5); ax.text(xx, -1.6, lab, ha="center", fontsize=10)
ax.text(0.8, -1.6, "O", fontsize=10)
# ray 1: parallel to axis then through F2 ; ray 2: through optical centre
v = 15; hi = -ho * v / (-u)
ax.plot([u, 0], [ho, ho], color="#C00000", lw=1.6); ax.plot([0, v * 1.6], [ho, ho + (0 - ho) * 1.6 * v / fl * (fl / (fl)) * 0 + (-ho / fl) * (v * 1.6)], color="#C00000", lw=1.6)
ax.plot([u, v * 1.4], [ho, hi * 1.4 * 1.0 + 0 * 0 + (ho - ho)], color="#2E75B6", lw=1.6)
ax.set_xlim(-38, 26); ax.set_ylim(-7, 6.5); ax.axis("off")
finish(f, lens)

# --- Figure 2: human eye with P, Q, R, S ---
f, ax, eye = fig("eye", 5.2, 3.4)
ax.add_patch(Circle((0, 0), 2.0, fc="#FDF2E9", ec="#444", lw=1.8))
th = np.linspace(-0.55, 0.55, 40); ax.plot(-2.0 + 0.7 * (1 - np.cos(th * 3)) - 0.0, 1.5 * np.sin(th * 1.7) * 0 + 1.9 * np.sin(th) * 0.85 * 0, alpha=0)  # placeholder (no-op)
ax.add_patch(Arc((-1.95, 0), 1.0, 2.4, theta1=-80, theta2=80, color="#1F4E79", lw=2.6))   # cornea
ax.plot([-1.25, -1.25], [0.45, 1.1], color="#555", lw=3.2); ax.plot([-1.25, -1.25], [-0.45, -1.1], color="#555", lw=3.2)  # iris
ax.add_patch(Ellipse((-0.85, 0), 0.55, 1.3, fc="#BDD7EE", ec="#444", lw=1.5))   # lens
ax.add_patch(Arc((0, 0), 4.0, 4.0, theta1=-65, theta2=65, color="#C00000", lw=3.4))  # retina
ax.plot([1.8, 3.0], [-0.8, -1.2], color="#E6B800", lw=5, solid_capstyle="round")  # optic nerve
for (xy, txy, lab) in [((-2.4, 0.0), (-3.5, 0.9), "P"), ((-1.25, 0.8), (-2.4, 2.35), "Q"), ((-0.85, 0.55), (-0.3, 2.45), "R"), ((1.95, 0.5), (3.0, 1.2), "S"), ((2.6, -1.0), (3.4, -1.6), "T")]:
    ax.annotate("", xy=xy, xytext=txy, arrowprops=dict(arrowstyle="-", lw=1.1, color="#222"))
    ax.text(*txy, lab, fontsize=13, fontweight="bold", color="#C00000", ha="center", va="center")
ax.set_xlim(-4.0, 3.9); ax.set_ylim(-2.2, 2.8); ax.set_aspect("equal"); ax.axis("off")
finish(f, eye)

P = new("Lenses")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The lens formula is ______.", ["1/f = 1/v + 1/u", "1/f = 1/v – 1/u", "f = u + v", "1/f = u – v"])
P.Q("The SI unit of the power of a lens is ______.", ["metre", "dioptre", "watt", "newton"])
P.Q("A lens of focal length 50 cm has a power of ______.", ["0.5 D", "2 D", "50 D", "5 D"])
P.Q("The defect of vision in which a person cannot see distant objects clearly is ______.", ["hypermetropia", "myopia", "presbyopia", "cataract"])
P.Q("Myopia is corrected by using a ______.", ["convex lens", "concave lens", "bifocal lens", "plane mirror"])
P.Q("The near point of a normal human eye is ______.", ["10 cm", "25 cm", "50 cm", "infinity"])
P.Q("The part of the eye that controls the amount of light entering the eye is the ______.", ["cornea", "retina", "iris", "lens"])
P.Q("The focal length of a concave lens is taken as ______.", ["positive", "negative", "zero", "infinite"])

P.section("SECTION B: THEORY (1 MARK)")
P.sub("Find the odd man out:")
P.Q("Cornea, Iris, Retina, Prism")
P.Q("Myopia, Hypermetropia, Presbyopia, Rainbow")
P.sub("Complete the analogy:")
P.Q("Myopia : Concave lens :: Hypermetropia : ______")
P.Q("Power of a lens : Dioptre :: Focal length of a lens : ______")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("A convex lens is thicker at the centre than at the edges.")
P.Q("The magnification produced by a lens is negative for a virtual image.")
P.Q("A concave lens always forms a virtual and diminished image.")
P.sub("Match the pairs:")
P.Q("Match the defects in Column A with their causes in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Myopia", "a. Loss of accommodation due to ageing"), ("2. Hypermetropia", "b. Eyeball too long / lens too curved; image formed in front of retina"), ("3. Presbyopia", "c. Eyeball too short / lens too flat; image formed behind retina")], widths=[4.5, 12.5])
P.sub("Name the following:")
P.Q("The ability of the eye lens to change its focal length.")
P.Q("The light sensitive screen at the back of the eye on which the image is formed.")
P.Q("The point from the eye up to which an object can be seen distinctly without strain.")
P.sub("Observe the figure and answer:")
P.Q("The figure shows a convex lens of focal length 10 cm. F<sub>1</sub>, F<sub>2</sub> are its foci and AB is an object. Two rays from B are drawn.", keep=True); P.picture(lens, 12.0)
P.parts(["(a) Where is the object placed with respect to 2F<sub>1</sub>?", "(b) Mention the nature of the image formed by the lens and its position on the principal axis."])
P.Q("The figure shows a cross-section of the human eye with parts marked P, Q, R, S and T.", keep=True); P.picture(eye, 8.5)
P.parts(["(a) Name the parts P, Q and R.", "(b) Which part, S or T, is the light sensitive screen?"])

P.section("SECTION C: THEORY & NUMERICALS (2 MARKS)")
for q in ["State the sign convention used for lenses.",
          "Distinguish between a convex lens and a concave lens (any two points).",
          "What is meant by the power of a lens? Write its formula and its unit.",
          "What is myopia? Write its causes.",
          "What is hypermetropia? How is it corrected?",
          "Give scientific reasons: A convex lens is called a converging lens.",
          "Give scientific reasons: The pupil of the eye becomes smaller in bright light.",
          "Find the power of a convex lens of focal length 20 cm.",
          "The focal length of a concave lens is 25 cm. Find its power.",
          "An object 5 cm high is placed at 30 cm from a convex lens of focal length 10 cm. Find the position of the image and the magnification.",
          "An object is placed at 20 cm from a convex lens, and its real image is formed at 20 cm on the other side. Find the focal length of the lens and its power."]: P.Q(q)

P.section("SECTION D: THEORY & NUMERICALS (3 MARKS)")
for q in ["Draw a ray diagram showing the formation of an image by a convex lens when the object is placed beyond 2F<sub>1</sub>. State the nature of the image.",
          "Draw a ray diagram for the image formed by a concave lens and write the nature of the image.",
          "Write the lens formula and the formula for magnification. An object is placed at 15 cm from a convex lens of focal length 10 cm. Find the image distance and the nature of the image.",
          "Two lenses of powers +2 D and +3 D are kept in contact. Find the power and the focal length of the combination.",
          "Describe the structure of the human eye. State the function of the cornea, iris, pupil, lens and retina.",
          "Explain the working of the human eye with a neat diagram, including the term accommodation."]: P.Q(q)

P.section("SECTION E: LONG ANSWER (4 MARKS)")
for q in ["Explain myopia and hypermetropia with ray diagrams. Write the type of lens used to correct each defect.",
          "What is presbyopia? Write its cause and the way it is corrected. List any three uses of lenses in daily life.",
          "A convex lens forms a real image of an object placed 25 cm from it. The image is 50 cm from the lens. Calculate (i) the focal length, (ii) the magnification and (iii) the nature of the image."]: P.Q(q)
done(P, "P1_Ch07_Lenses", "Lenses")
