from p1 import *
import numpy as np
from matplotlib.patches import Rectangle

# Ray through a rectangular glass slab (n = 1.5, i = 45 deg), labelled A, B, C
f, ax, slab = fig("slab", 4.8, 3.6)
ax.add_patch(Rectangle((-2.4, -0.9), 4.8, 1.8, fc="#DDEBF7", ec="#444", lw=1.4))
i = np.radians(45); r = np.arcsin(np.sin(i) / 1.5); t = 0.9
x0 = 0.0; xin = -0.3
# incidence point on top face at (xin, 0.9)
P0 = (xin, 0.9); inc_start = (P0[0] - 1.5*np.tan(i), 0.9 + 1.5)
ax.plot([inc_start[0], P0[0]], [inc_start[1], P0[1]], color="#C00000", lw=1.8)
Q = (P0[0] + 1.8*np.tan(r), -0.9)
ax.plot([P0[0], Q[0]], [P0[1], Q[1]], color="#C00000", lw=1.8)
end = (Q[0] + 1.5*np.tan(i), -0.9 - 1.5)
ax.plot([Q[0], end[0]], [Q[1], end[1]], color="#C00000", lw=1.8)
ax.plot([P0[0], P0[0]], [-1.7+0.9+0.9, 2.2], color="#555", lw=1, ls="--"); ax.plot([Q[0], Q[0]], [-2.4, -0.1], color="#555", lw=1, ls="--")
ax.plot([P0[0], P0[0]], [0.9, 2.2], color="#555", lw=1, ls="--")
ax.text(inc_start[0] - 0.12, inc_start[1] + 0.02, "A", fontsize=14, fontweight="bold", ha="right")
ax.text((P0[0] + Q[0]) / 2 + 0.18, 0.05, "B", fontsize=14, fontweight="bold")
ax.text(end[0] + 0.1, end[1] - 0.05, "C", fontsize=14, fontweight="bold")
ax.text(P0[0] - 0.55, 1.45, "∠1", fontsize=11); ax.text(P0[0] + 0.06, 0.35, "∠2", fontsize=11)
ax.text(Q[0] + 0.06, -1.55, "∠3", fontsize=11)
ax.text(-2.3, 1.15, "Air", fontsize=11, style="italic"); ax.text(-2.3, 0.55, "Glass", fontsize=11, style="italic"); ax.text(-2.3, -1.2, "Air", fontsize=11, style="italic")
ax.set_xlim(-3.0, 3.0); ax.set_ylim(-2.5, 2.3); ax.set_aspect("equal"); ax.axis("off")
finish(f, slab)

P = new("Refraction of Light")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The bending of light when it passes from one transparent medium to another is called ______.", ["reflection", "refraction", "dispersion", "diffraction"])
P.Q("The refractive index of a medium is given by ______.", ["speed of light in the medium / speed of light in vacuum", "speed of light in vacuum / speed of light in the medium", "sin r / sin i", "i × r"])
P.Q("The ratio sin i / sin r for a given pair of media is called ______.", ["Snell’s constant", "dispersion", "critical angle", "focal length"])
P.Q("Among the following, the medium with the highest refractive index is ______.", ["water", "crown glass", "diamond", "kerosene"])
P.Q("Splitting of white light into its seven colours is called ______.", ["refraction", "dispersion", "total internal reflection", "scattering"])
P.Q("In a rainbow, the colour at the top (outer edge) of the primary rainbow is ______.", ["violet", "red", "green", "blue"])
P.Q("Total internal reflection occurs when light travels from ______.", ["a rarer to a denser medium", "a denser to a rarer medium at an angle less than the critical angle", "a denser to a rarer medium at an angle greater than the critical angle", "vacuum to air"])
P.Q("A mirage is formed due to ______.", ["reflection of light", "refraction and total internal reflection of light", "dispersion of light", "scattering of light"])

P.section("SECTION B: THEORY (1 MARK)")
P.sub("Find the odd man out:")
P.Q("Mirage, Rainbow, Twinkling of stars, Formation of shadow")
P.Q("Red, Orange, Green, White")
P.sub("Complete the analogy:")
P.Q("Refractive index : No unit :: Speed of light : ______")
P.Q("Primary colour at the top of a rainbow : Red :: Colour at the bottom : ______")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("A ray of light incident along the normal does not bend on entering a denser medium.")
P.Q("The refractive index of a medium is the same for all colours of light.")
P.Q("The emergent ray from a rectangular glass slab is parallel to the incident ray.")
P.sub("Match the pairs:")
P.Q("Match the phenomena in Column A with their causes in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Rainbow", "a. Atmospheric refraction"), ("2. Twinkling of stars", "b. Refraction, dispersion and total internal reflection"), ("3. Mirage", "c. Refraction and total internal reflection due to hot air layers"), ("4. Dispersion", "d. Different speeds of different colours in a medium")], widths=[4.5, 12.5])
P.sub("Name the following:")
P.Q("The angle of incidence in the denser medium for which the angle of refraction in the rarer medium is 90°.")
P.Q("The law that states sin i / sin r = constant for a given pair of media.")
P.Q("The colour of visible light which has the smallest wavelength.")
P.sub("Observe the figure and answer:")
P.Q("A ray of light passes through a rectangular glass slab as shown. A, B and C are rays and ∠1, ∠2, ∠3 are angles.", keep=True); P.picture(slab, 8.0)
P.parts(["(a) Name the rays A, B and C (incident, refracted, emergent).", "(b) Which two of the angles ∠1, ∠2 and ∠3 are equal?", "(c) How is the emergent ray related to the incident ray?"])

P.section("SECTION C: THEORY & NUMERICALS (2 MARKS)")
for q in ["State the laws of refraction of light.",
          "What is meant by the absolute refractive index of a medium? Write its formula.",
          "What is dispersion of light? Which colour deviates the most and which the least in a prism?",
          "What is total internal reflection? State the conditions for it.",
          "Give scientific reasons: A pencil kept partly in a glass of water appears bent at the water surface.",
          "Give scientific reasons: Stars twinkle at night.",
          "Give scientific reasons: Diamond sparkles brilliantly.",
          "The speed of light in vacuum is 3 × 10<sup>8</sup> m/s. Find its speed in glass of refractive index 1.5.",
          "A ray of light passes from air into a medium. The angle of incidence is 45° and the angle of refraction is 30°. Find the refractive index of the medium. (sin 45° = 0.707, sin 30° = 0.5)",
          "The speed of light in a medium is 1.5 × 10<sup>8</sup> m/s. Find the absolute refractive index of the medium. (c = 3 × 10<sup>8</sup> m/s)",
          "The refractive index of a medium is 2. Calculate the critical angle for it. (sin 30° = 0.5)"]: P.Q(q)

P.section("SECTION D: THEORY & NUMERICALS (3 MARKS)")
for q in ["Describe an experiment to verify the laws of refraction using a glass slab and pins. Draw a ray diagram.",
          "Explain the formation of a rainbow with the help of a diagram.",
          "Explain the formation of a mirage with the help of a diagram.",
          "Prove that for a ray passing through a rectangular glass slab, the angle of incidence is equal to the angle of emergence.",
          "The absolute refractive indices of water and glass are 1.33 and 1.52. Find the refractive index of glass with respect to water. Also find the speed of light in water. (c = 3 × 10<sup>8</sup> m/s)",
          "Explain the term critical angle. Derive the relation between the critical angle and the refractive index of a medium."]: P.Q(q)

P.section("SECTION E: LONG ANSWER (4 MARKS)")
for q in ["Explain the phenomenon of dispersion of light using a glass prism and draw a labelled diagram showing the spectrum of white light.",
          "Explain partial and total internal reflection with ray diagrams for angles of incidence smaller than, equal to and greater than the critical angle.",
          "Explain how atmospheric refraction causes (i) twinkling of stars and (ii) advanced sunrise and delayed sunset."]: P.Q(q)
done(P, "P1_Ch06_Refraction_of_Light", "Refraction of Light")
