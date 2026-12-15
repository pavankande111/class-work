"""Gurukul NOTES – Std 10 Science & Technology Part 1, Ch 6 Refraction of Light."""
import os, sys, math, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import n06_s1_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- checks ----------------
close = lambda a, b, t=0.01: abs(a - b) <= t
c = 3e8
assert close(c / 1.36 / 1e8, 2.21)                       # Solved ex 1: alcohol
assert close(1.5 / 0.75, 2.0)                            # Solved ex 2: 2n1 = v2... given v1/v2
assert close(c / 1.5e8, 2.0)                             # Ex Q4a
assert close((3 / 2) / (4 / 3), 9 / 8, 1e-12)            # Ex Q4b glass w.r.t. water
assert close(1 / (3 / 2), 2 / 3, 1e-12)                  # Ex Q3C air w.r.t. glass
assert close(c / 1.33 / 1e8, 2.26) and close(c / 2.42 / 1e8, 1.24) and close(c / 1.52 / 1e8, 1.97)
assert close(math.degrees(math.asin(1 / 1.33)), 48.75, 0.02) and close(math.degrees(math.asin(1 / 1.5)), 41.81, 0.02) and close(math.degrees(math.asin(1 / 2.42)), 24.41, 0.02)
r30 = math.degrees(math.asin(math.sin(math.radians(30)) / 1.5)); assert close(r30, 19.47, 0.01)
# chain rule 1n3 = 1n2 x 2n3 with absolute indices
n1, n2, n3 = 1.33, 1.5, 2.42; assert close((n2 / n1) * (n3 / n2), n3 / n1, 1e-12)

N = Notes("SCIENCE & TECHNOLOGY – I", "Ch6", class_label="10")
N.title("Chapter 6 : Refraction of Light", "Complete notes for SSC Board  •  with CET / NEET / JEE foundation points")
N.box("key", "Chapter at a glance", ["Refraction of light – meaning and everyday examples (pencil in water, coin in a bowl)",
      "Refraction through a rectangular glass slab; angle of emergence; lateral shift",
      "Laws of refraction; Snell’s law; refractive index (absolute and relative) and its relation with speed of light",
      "Atmospheric refraction – mirage, shimmering air, twinkling of stars, early sunrise and delayed sunset",
      "Dispersion of light by a prism (VIBGYOR); total internal reflection and critical angle; formation of a rainbow"])
N.box("remember", "Can you recall?", ["Light travels in a <b>straight line</b> in a uniform (homogeneous) medium. Its speed in vacuum (and nearly in air) is <b>c = 3 × 10<sup>8</sup> m/s</b>.",
      "When light falls on a polished surface it bounces back – <b>reflection</b>. Laws of reflection: angle of incidence = angle of reflection; incident ray, reflected ray and normal lie in one plane.",
      "The <b>normal</b> is the line drawn perpendicular to the surface at the point of incidence. All angles are measured <b>from the normal</b>, not from the surface."])

# ---------------- 1 ----------------
N.h1("1. Refraction of Light")
N.activity("pencil in water", ["Take a glass of water and keep a pencil in it, partly immersed, slanting.",
           "Seen from the side, the part of the pencil in water appears <b>thicker</b> and the pencil appears <b>broken</b> at the water surface."])
N.activity("the coin that reappears", ["Put a coin at the bottom of an opaque bowl. Move back slowly until the coin just disappears from view (hidden by the edge).",
           "Without moving your head, ask a friend to pour water slowly into the bowl. The coin <b>becomes visible again</b>.",
           "Reason: light from the coin bends at the water–air surface (away from the normal) and reaches the eye; the coin appears <b>raised</b>."])
N.figure(fig["coin"], 10.5, "Coin in water appears raised – light bends on leaving water")
N.box("def", "Refraction", ["<b>The change in the direction of light when it passes obliquely from one transparent medium into another is called refraction of light.</b>",
      "Cause: the <b>speed of light is different in different media</b>. Light travels fastest in vacuum, slightly slower in air, slower in water and still slower in glass.",
      "A medium in which light travels slower is <b>optically denser</b>; one in which it travels faster is <b>optically rarer</b>. (Optical density is not the same as mass density – kerosene is lighter than water but optically denser.)"])
N.figure(fig["three"], 15.5, "Rarer → denser: towards normal; denser → rarer: away from normal; normal incidence: no bending")
N.bullets(["Light going from a <b>rarer to a denser</b> medium bends <b>towards the normal</b> (r < i), e.g. air → glass.",
           "Light going from a <b>denser to a rarer</b> medium bends <b>away from the normal</b> (r > i), e.g. glass → air, water → air.",
           "Light falling <b>along the normal</b> (i = 0°) passes <b>without bending</b> (r = 0°), though its speed still changes."])

# ---------------- 2 ----------------
N.h1("2. Refraction through a Rectangular Glass Slab")
N.activity("tracing the path of light", ["Fix a white paper on a drawing board; place a rectangular glass slab and draw its outline <b>PQRS</b>.",
           "Draw a slanting line on side PQ meeting it at <b>N</b>; fix two pins <b>A</b> and <b>B</b> on this line.",
           "Look through the opposite face SR and fix pins <b>C</b> and <b>D</b> so that they appear in a straight line with the images of A and B.",
           "Remove the slab; join C–D and extend it to meet SR at <b>M</b>; join N–M. Draw normals at N and M.",
           "AN = incident ray, NM = refracted ray, MD = <b>emergent ray</b>. Measure the angles i, r, i<sub>1</sub> (= r) and e."])
N.figure(fig["slab"], 10.5, "Refraction through a glass slab (traced with n = 1.5, i = 40°)")
N.bullets(["At N (air → glass) the ray bends <b>towards the normal</b>; at M (glass → air) it bends <b>away from the normal</b>.",
           "<b>Angle of emergence e = angle of incidence i</b>, so the emergent ray MD is <b>parallel</b> to the incident ray AN.",
           "But the emergent ray is shifted sideways – this perpendicular distance between the incident ray (extended) and the emergent ray is the <b>lateral shift (lateral displacement)</b>. It increases with the thickness of the slab, the angle of incidence and the refractive index."])
N.derivation("Proof that the emergent ray is parallel to the incident ray (i = e)", [
    "At surface PQ (air → glass), by Snell’s law:", ("eq", r"$\frac{\sin i}{\sin r} = n_g$"),
    "The normals at N and M are parallel (both perpendicular to parallel faces PQ and SR), so NM is a transversal and the alternate angles are equal:  i<sub>1</sub> = r.",
    "At surface SR (glass → air):", ("eq", r"$\frac{\sin i_1}{\sin e} = \frac{1}{n_g}\ \ \Rightarrow\ \ \frac{\sin e}{\sin r} = n_g$"),
    "Comparing the two results:  sin i / sin r = sin e / sin r, hence sin i = sin e, i.e.  <b>i = e</b>.",
    "Since the incident ray and emergent ray make equal angles with parallel normals, <b>the emergent ray is parallel to the incident ray</b>."])

# ---------------- 3 ----------------
N.h1("3. Laws of Refraction")
N.box("key", "Laws of refraction", ["<b>First law:</b> The incident ray and the refracted ray lie on <b>opposite sides of the normal</b> at the point of incidence, and all three (incident ray, refracted ray, normal) lie in the <b>same plane</b>.",
      "<b>Second law (Snell’s law):</b> For a given pair of media, the ratio of the sine of the angle of incidence to the sine of the angle of refraction is <b>constant</b>.",
      "This constant n is the <b>refractive index of the second medium with respect to the first</b>. If i = 0, then r = 0 (no bending)."])
N.eqn(r"$\frac{\sin i}{\sin r} = n\ \ (\mathrm{constant})$", 16)
N.example("A ray of light falls on glass (n = 1.5) at 30°. Find the angle of refraction.",
          ["sin r = sin i / n = sin 30° / 1.5 = 0.5 / 1.5 = 0.333", "r = sin<sup>–1</sup>(0.333)"], f"r ≈ {r30:.1f}°  (smaller than i – bends towards the normal)")

# ---------------- 4 ----------------
N.h1("4. Refractive Index")
N.bullets(["Refractive index tells <b>how much the speed of light changes</b> in a medium and hence how much light bends.",
           "<b>Relative refractive index:</b> if light goes from medium 1 to medium 2,  <sub>2</sub>n<sub>1</sub> denotes the refractive index of medium 2 w.r.t. medium 1 (textbook writes it as the ratio of speeds v<sub>1</sub>/v<sub>2</sub>):"])
N.eqn(r"$n_{21} = \frac{\mathrm{speed\ of\ light\ in\ medium\ 1}\ (v_1)}{\mathrm{speed\ of\ light\ in\ medium\ 2}\ (v_2)} = \frac{\sin i}{\sin r}$", 14)
N.bullets(["Refractive index of medium 1 w.r.t. medium 2 is the reciprocal:  <sub>1</sub>n<sub>2</sub> = v<sub>2</sub>/v<sub>1</sub> = 1 / <sub>2</sub>n<sub>1</sub>.",
           "<b>Absolute refractive index:</b> refractive index of a medium with respect to <b>vacuum</b>:  <b>n = c / v</b>, where c = 3 × 10<sup>8</sup> m/s. It is always greater than 1 and has <b>no unit</b> (ratio of two speeds).",
           "In terms of absolute indices:  <sub>2</sub>n<sub>1</sub> = n<sub>2</sub>/n<sub>1</sub>.  Chain rule for three media:  <sub>3</sub>n<sub>1</sub> = <sub>2</sub>n<sub>1</sub> × <sub>3</sub>n<sub>2</sub> (textbook form: <sub>1</sub>n<sub>2</sub> × <sub>2</sub>n<sub>3</sub> = <sub>1</sub>n<sub>3</sub>).",
           "Higher refractive index ⇒ lower speed of light ⇒ optically denser medium ⇒ more bending."])
N.table([["Medium", "Abs. refractive index", "Medium", "Abs. refractive index"],
         ["Air", "1.0003", "Turpentine oil", "1.47"], ["Ice", "1.31", "Benzene", "1.50"], ["Water", "1.33", "Crown glass", "1.52"],
         ["Alcohol", "1.36", "Rock salt", "1.54"], ["Kerosene", "1.39", "Carbon disulphide", "1.63"], ["Fused quartz", "1.46", "Dense flint glass", "1.66"],
         ["Ruby / Sapphire", "1.76", "Diamond", "2.42"]], widths=[4.2, 4.0, 4.6, 4.0])
N.shade_header()
N.box("exam", "Use your brain power – from the table", ["Diamond (2.42) has the highest refractive index, so light is slowest in diamond:  v = 3 × 10<sup>8</sup>/2.42 ≈ 1.24 × 10<sup>8</sup> m/s.",
      "Speed of light in water = 3 × 10<sup>8</sup>/1.33 ≈ 2.26 × 10<sup>8</sup> m/s; in crown glass ≈ 1.97 × 10<sup>8</sup> m/s.",
      "Kerosene (1.39) is optically denser than water (1.33), though kerosene floats on water (lower mass density)."])
N.example("Refractive index of alcohol is 1.36. Find the speed of light in alcohol (c = 3 × 10<sup>8</sup> m/s).",
          ["n = c / v  ⇒  v = c / n", "v = 3 × 10<sup>8</sup> / 1.36"], "v = 2.21 × 10<sup>8</sup> m/s")
N.example("Speed of light in medium 1 is 1.5 × 10<sup>8</sup> m/s and in medium 2 is 0.75 × 10<sup>8</sup> m/s. Find the refractive index of medium 2 w.r.t. medium 1.",
          ["<sub>2</sub>n<sub>1</sub> = v<sub>1</sub> / v<sub>2</sub>", "= 1.5 × 10<sup>8</sup> / 0.75 × 10<sup>8</sup>"], "<sub>2</sub>n<sub>1</sub> = 2")

# ---------------- 5 ----------------
N.h1("5. Atmospheric Refraction – Natural Phenomena")
N.bullets(["The atmosphere is not uniform: its <b>temperature and density change with height</b>, so its refractive index changes from layer to layer. Light passing through it bends gradually – this is <b>atmospheric refraction</b>.",
           "Hot air is lighter (rarer) and has a lower refractive index; cold air is denser and has a higher refractive index."])
N.h2("(a) Mirage")
N.bullets(["On a hot day, the road or desert sand heats the air just above it. Air near the ground is hottest (rarest); upper layers are cooler (denser).",
           "Light from a distant tree/car travelling down passes from denser to rarer layers and keeps bending <b>away from the normal</b>; near the ground the angle exceeds the critical angle and it undergoes <b>total internal reflection</b>, then curves upward to the eye.",
           "The eye sees an <b>inverted image</b> of the object below the ground, as if reflected from a pool of water. This optical illusion is a <b>mirage</b>. Mirages are also seen in cold regions (images appearing above the object)."])
N.figure(fig["mirage"], 13.5, "Mirage on a hot road – gradual refraction through layers of air")
N.h2("(b) Shimmering objects seen through hot air")
N.bullets(["Objects seen through hot air above a fire (holi, bonfire) or a hot stove appear to <b>shake/flicker</b>.",
           "The air above the fire is hot and its density keeps changing irregularly, so its refractive index keeps changing; light from the object bends by varying amounts and the <b>apparent position keeps changing</b>."])
N.h2("(c) Twinkling of stars")
N.bullets(["Starlight enters the atmosphere and bends <b>towards the normal</b> as it moves into denser lower layers, so the star appears <b>higher</b> than its real position.",
           "Stars are very far and behave as <b>point sources</b>. Because the atmosphere keeps changing (temperature, wind), the amount of bending, the apparent position and the amount of light reaching the eye keep changing – the star <b>twinkles</b>.",
           "<b>Planets do not twinkle:</b> they are much nearer and appear as <b>extended sources</b> (a collection of many point sources); the variations from different points cancel out on average."])
N.h2("(d) Advance sunrise and delayed sunset")
N.bullets(["When the Sun is just <b>below the horizon</b>, its light bends in the atmosphere and reaches us, so we see the Sun about <b>2 minutes before</b> actual sunrise and about <b>2 minutes after</b> actual sunset.",
           "Thus the day appears longer by about <b>4 minutes</b>. (The Sun near the horizon also appears slightly flattened due to unequal refraction.)"])
N.figure(fig["star_sun"], 15.5, "Atmospheric refraction – apparent position of a star; Sun seen before sunrise")

# ---------------- 6 ----------------
N.h1("6. Dispersion of Light")
N.activity("Newton’s prism experiment", ["In a dark room let a narrow beam of sunlight fall on one face of a glass prism; place a white screen on the other side.",
           "A band of seven colours is obtained on the screen: <b>Violet, Indigo, Blue, Green, Yellow, Orange, Red</b> (VIBGYOR) – the <b>spectrum</b>.",
           "<b>Red</b> is at the top (deviated least); <b>violet</b> at the bottom (deviated most)."])
N.figure(fig["prism"], 13.5, "Dispersion of white light by a glass prism")
N.box("def", "Dispersion", ["<b>The splitting of white light into its component colours on passing through a transparent medium (prism) is called dispersion of light.</b>",
      "Cause: the refractive index of glass is <b>different for different colours</b> (different wavelengths). Speed of red light in glass is the highest, so red bends least; violet slows down most and bends most.",
      "White light is a mixture of seven colours. Each colour has a definite <b>wavelength</b>; the visible spectrum ranges from about <b>400 nm (violet) to 700 nm (red)</b>, where 1 nm = 10<sup>–9</sup> m.",
      "In vacuum all colours travel with the same speed c; in a medium their speeds differ."])
N.figure(fig["spectrum"], 13.0, "Visible spectrum – wavelengths of colours")
N.box("exam", "Use your brain power – answers", ["<b>Two identical prisms, the second inverted:</b> the first prism disperses white light; the second (inverted) prism bends each colour back by the same amount in the opposite direction, so the colours <b>recombine into white light</b>. This proves white light is made of seven colours (Newton).",
      "<b>Glass chandelier pieces</b> show a spectrum with an ordinary bulb (white light). With an <b>LED</b> of a single colour, there is <b>no spectrum</b> (only that one colour), because there is no mixture of wavelengths to separate."])

# ---------------- 7 ----------------
N.h1("7. Partial and Total Internal Reflection")
N.bullets(["When light goes from a <b>denser to a rarer</b> medium (e.g. water → air), part of it is refracted (bending away from the normal) and part is reflected back into the denser medium – <b>partial reflection</b>.",
           "As the angle of incidence increases, the angle of refraction increases faster. At a certain angle of incidence the refracted ray grazes along the surface, i.e. <b>r = 90°</b>. This angle of incidence is the <b>critical angle (i<sub>c</sub>)</b>.",
           "If i > i<sub>c</sub>, no light is refracted; <b>all of it is reflected</b> back into the denser medium. This is <b>total internal reflection</b>."])
N.figure(fig["tir"], 14.0, "Partial reflection, critical angle and total internal reflection (water → air)")
N.box("key", "Conditions for total internal reflection", ["(1) Light must travel from an optically <b>denser</b> medium to a <b>rarer</b> medium.",
      "(2) The angle of incidence must be <b>greater than the critical angle</b> for that pair of media."])
N.derivation("Relation between critical angle and refractive index", [
    "For light going from denser medium 1 to rarer medium 2, at i = i<sub>c</sub>, r = 90°:",
    ("eq", r"$\frac{\sin i_c}{\sin 90^\circ} = {}_{2}n_{1} = \frac{n_2}{n_1}\ \ \Rightarrow\ \ \sin i_c = \frac{n_2}{n_1}$"),
    "If the rarer medium is air (n<sub>2</sub> = 1) and the denser medium has refractive index n:",
    ("eq", r"$\sin i_c = \frac{1}{n}$"),
    "Water: i<sub>c</sub> ≈ 48.8°;  crown glass (1.5): i<sub>c</sub> ≈ 41.8°;  diamond (2.42): i<sub>c</sub> ≈ 24.4°. Smaller critical angle → more total internal reflection → diamond sparkles."])
N.bullets(["Applications: sparkling of diamond, <b>optical fibres</b> (endoscopy, communication), mirage, totally reflecting prisms in periscopes and binoculars."])

# ---------------- 8 ----------------
N.h1("8. Rainbow")
N.bullets(["A rainbow is seen in the sky after a shower when the <b>Sun is behind the observer</b> and water droplets are in front.",
           "It is formed due to a combination of <b>refraction, dispersion and internal reflection</b> of sunlight in water droplets: sunlight is refracted and dispersed on entering a droplet, <b>reflected internally</b> at the back surface, and refracted again (further dispersed) on coming out.",
           "Each droplet acts like a tiny prism. Red appears on the <b>outer</b> side and violet on the <b>inner</b> side of the (primary) rainbow.",
           "A rainbow can also be seen near a waterfall or a fountain, or by spraying water against the Sun at your back."])
N.figure(fig["rainbow"], 10.5, "Formation of rainbow in a water droplet (colour spread exaggerated)")

# ---------------- Exercise ----------------
N.h1("Textbook Exercise – Answer Points")
sym = "▪"
N.h2("Q1. Fill in the blanks and explain")
N.bullets(["(a) The refractive index depends on the <b>velocity (speed) of light</b> in the medium:  n = c/v.",
           "(b) The change in <b>direction</b> of light when it passes from one medium to another obliquely is called refraction."], sym=sym)
N.h2("Q2. Answer the following")
N.bullets(["(a) <b>Prove that i = e for a glass slab</b> – see the derivation in Section 2 (Snell’s law at both faces + alternate angles i<sub>1</sub> = r).",
           "(b) <b>Rainbow formation:</b> sunlight entering water droplets undergoes refraction and dispersion, then internal reflection at the back of the droplet, and refraction again on emerging; colours separate and reach the eye at slightly different angles – see Section 8 with diagram."], sym=sym)
N.h2("Q3. Choose the correct option")
N.bullets(["(A) Twinkling of stars is due to <b>(iv) changing refractive index of atmospheric gases</b>.",
           "(B) A pencil in water appears broken / a coin appears raised due to <b>(ii) refraction of light</b>.",
           "(C) If the refractive index of glass w.r.t. air is 3/2, the refractive index of air w.r.t. glass is <b>(d) 2/3</b>  (reciprocal)."], sym=sym)
N.h2("Q4. Solve the following")
N.example("Speed of light in medium 1 is 3 × 10<sup>8</sup> m/s and in medium 2 is 1.5 × 10<sup>8</sup> m/s. Find the refractive index of medium 2 w.r.t. medium 1.",
          ["<sub>2</sub>n<sub>1</sub> = v<sub>1</sub> / v<sub>2</sub> = 3 × 10<sup>8</sup> / 1.5 × 10<sup>8</sup>"], "<sub>2</sub>n<sub>1</sub> = 2")
N.example("Refractive index of water w.r.t. air is 4/3 and that of glass w.r.t. air is 3/2. Find the refractive index of glass w.r.t. water.",
          ["<sub>g</sub>n<sub>w</sub> = n<sub>g</sub> / n<sub>w</sub> = (3/2) ÷ (4/3) = (3/2) × (3/4)"], "<sub>g</sub>n<sub>w</sub> = 9/8 = 1.125")
N.h2("Project")
N.bullets(["Pass a laser beam (low-power pointer, never into the eyes) through a transparent tank of water with a few drops of soap/milk to make the path visible. Increase the angle of incidence from below and observe partial reflection, the critical angle and total internal reflection."], sym=sym)

# ---------------- Revision ----------------
N.h1("Formula Sheet and Quick Revision")
N.table([["Quantity", "Formula / fact"],
         ["Snell’s law", "sin i / sin r = <sub>2</sub>n<sub>1</sub> (constant)"],
         ["Relative refractive index", "<sub>2</sub>n<sub>1</sub> = v<sub>1</sub>/v<sub>2</sub> = n<sub>2</sub>/n<sub>1</sub>;  <sub>1</sub>n<sub>2</sub> = 1/<sub>2</sub>n<sub>1</sub>"],
         ["Absolute refractive index", "n = c / v  (no unit, n > 1)"],
         ["Chain rule", "<sub>1</sub>n<sub>2</sub> × <sub>2</sub>n<sub>3</sub> = <sub>1</sub>n<sub>3</sub>"],
         ["Glass slab", "i = e; emergent ray parallel to incident ray; lateral shift"],
         ["Critical angle", "sin i<sub>c</sub> = 1/n (denser medium to air), r = 90°"],
         ["Visible spectrum", "400 nm (violet) – 700 nm (red); 1 nm = 10<sup>–9</sup> m"],
         ["Rainbow", "refraction + dispersion + internal reflection"]], widths=[5.2, 11.6])
N.shade_header()
N.box("board", "Board exam tips", ["Diagrams to practise: glass slab (with i, r, e, lateral shift), refraction towards/away from normal, prism dispersion, rainbow in droplet, total internal reflection.",
      "Always draw the normal as a dotted line and mark arrows on every ray; angles are measured from the normal.",
      "‘Give reasons’ favourites: stars twinkle but planets don’t; pencil appears broken; Sun seen before sunrise; mirage; diamond sparkles."])
N.box("exam", "CET / NEET / JEE corner", ["Frequency of light does <b>not</b> change on refraction; speed and wavelength change (λ<sub>medium</sub> = λ<sub>vacuum</sub>/n).",
      "Apparent depth = real depth / n (an object in water appears raised – coin activity).",
      "Lateral shift = t sin(i – r)/cos r; it is zero for normal incidence.",
      "Sky is blue and sunsets are red due to <b>scattering</b> (studied in higher classes) – do not confuse with dispersion."])
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("The unit of refractive index is", ["m/s", "s/m", "no unit", "degree"], "c"),
        ("Light travelling from air into glass bends", ["away from normal", "towards normal", "does not bend", "along surface"], "b"),
        ("For a glass slab, the emergent ray is", ["perpendicular to incident ray", "parallel to incident ray", "along the normal", "reflected back"], "b"),
        ("Speed of light in a medium of n = 1.5 is", ["4.5 × 10<sup>8</sup> m/s", "2 × 10<sup>8</sup> m/s", "1.5 × 10<sup>8</sup> m/s", "3 × 10<sup>8</sup> m/s"], "b"),
        ("Which colour deviates the most in a prism?", ["red", "yellow", "green", "violet"], "d"),
        ("Wavelength range of visible light is", ["4–7 nm", "40–70 nm", "400–700 nm", "4000–7000 nm"], "c"),
        ("At the critical angle the angle of refraction is", ["0°", "45°", "60°", "90°"], "d"),
        ("Total internal reflection is possible when light goes from", ["air to water", "air to glass", "glass to air", "vacuum to air"], "c"),
        ("Planets do not twinkle because they are", ["very far", "extended sources", "self-luminous", "point sources"], "b"),
        ("Highest refractive index among these:", ["water", "crown glass", "diamond", "kerosene"], "c"),
        ("If <sub>a</sub>n<sub>g</sub> = 3/2 and <sub>a</sub>n<sub>w</sub> = 4/3, then <sub>w</sub>n<sub>g</sub> is", ["2", "1/2", "9/8", "8/9"], "c"),
        ("A rainbow is seen when the Sun is", ["in front of the observer", "behind the observer", "overhead", "below horizon"], "b"),
        ("Mirage is an example of", ["dispersion", "only reflection", "refraction and total internal reflection", "scattering"], "c")])
N.answer_key()
assert close(3e8 / 1.5, 2e8, 1)

N.coverage(["refraction", "pencil", "coin", "optically denser", "optically rarer", "towards the normal", "away from the normal", "glass slab", "PQRS",
            "emergent ray", "angle of emergence", "lateral shift", "parallel", "laws of refraction", "same plane", "Snell", "sine", "refractive index",
            "relative refractive index", "absolute refractive index", "vacuum", "no unit", "1.0003", "1.31", "1.33", "1.36", "1.39", "1.46", "1.47", "1.50",
            "1.52", "1.54", "1.63", "1.66", "1.76", "2.42", "2.21", "atmospheric refraction", "mirage", "holi", "twinkle", "point sources", "extended sources",
            "planets", "sunrise", "sunset", "dispersion", "VIBGYOR", "spectrum", "Newton", "wavelength", "400 nm", "700 nm", "LED", "chandelier",
            "partial reflection", "critical angle", "total internal reflection", "optical fibres", "rainbow", "internal reflection", "9/8", "2/3", "laser"])
out = os.path.join(ROOT, "NOTES", "S1_Ch06_Refraction_of_Light", "S1_Ch06_Refraction_of_Light_Notes.docx")
print(N.save(out, "Refraction of Light – Notes"))
