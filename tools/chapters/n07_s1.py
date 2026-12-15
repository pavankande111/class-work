"""Gurukul NOTES – Std 10 Science & Technology Part 1, Ch 7 Lenses."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import n07_s1_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- checks ----------------
close = lambda a, b, t=0.01: abs(a - b) <= t
img = lambda u, f: 1 / (1 / f + 1 / u)
v1 = img(-20, 10); assert close(v1, 20) and close(v1 / -20 * 5, -5) and close(v1 / -20, -1)          # Solved ex 1
assert close(1 / 0.2, 5)                                                                       # Solved ex 2
assert close(1 / 1.5, 0.667, 0.001)                                                            # Q8 i
v2 = img(-25, 10); assert close(v2, 16.67) and close(v2 / -25 * 5, -3.33)                        # Q8 ii
assert close(2 + 2.5 + 1.7, 6.2)                                                               # Q8 iii
f4 = 1 / (1 / -20 - 1 / -60); assert close(f4, -30)                                             # Q8 iv
v3 = img(-30, 10); assert close(v3, 15) and close(v3 / -30, -0.5)                               # extra example
v4 = img(-6, -12); assert close(v4, -4) and close(v4 / -6, 0.667, 0.001)                        # concave example
assert close(1 / (1 / 0.25 + 1 / -0.5), 0.5) and close(4 - 2, 2)                                 # combination example
assert close(1 / 0.02, 50)

N = Notes("SCIENCE & TECHNOLOGY – I", "Ch7", class_label="10")
N.title("Chapter 7 : Lenses", "Complete notes for SSC Board  •  with CET / NEET / JEE foundation points")
N.box("key", "Chapter at a glance", ["Lenses – convex and concave; terms: centre of curvature, radius of curvature, principal axis, optical centre, principal focus, focal length",
      "Rules for ray diagrams; images formed by convex lens (6 positions) and concave lens",
      "Cartesian sign convention; lens formula 1/v – 1/u = 1/f; magnification; power (dioptre); combination of lenses",
      "Human eye – construction, accommodation, near point and far point",
      "Defects of vision – myopia, hypermetropia, presbyopia – and correction; uses of lenses: microscopes, telescope; persistence of vision; colour vision"])
N.box("remember", "Can you recall? (spherical mirrors)", ["<b>Pole (P):</b> centre of the reflecting surface.  <b>Centre of curvature (C):</b> centre of the sphere of which the mirror is a part.  <b>Radius of curvature (R):</b> radius of that sphere.",
      "<b>Principal focus (F):</b> point where rays parallel to the principal axis meet (concave) or appear to come from (convex) after reflection;  f = R/2.",
      "A <b>concave mirror</b> is part of a sphere silvered on the outside (reflects from the inner surface); a <b>convex mirror</b> is silvered on the inside (reflects from the outer bulging surface)."])

# ---------------- 1 ----------------
N.h1("1. Lenses")
N.bullets(["Lenses are used in spectacles, magnifying glasses (reading lens for elderly people, watch-maker’s eye lens), door peep-holes, cameras, microscopes and telescopes.",
           "<b>A lens is a transparent medium bound by two surfaces</b>, of which at least one is spherical (curved).",
           "<b>Convex (double convex) lens:</b> both spherical surfaces bulge outwards; <b>thicker at the centre</b> than at the edges. It <b>converges</b> light.",
           "<b>Concave (double concave) lens:</b> both surfaces curved inwards; <b>thinner at the centre</b> than at the edges. It <b>diverges</b> light.",
           "Types (Fig. 1): <b>biconvex, plano-convex, positive meniscus</b> (converging); <b>biconcave, plano-concave, negative meniscus</b> (diverging).",
           "A ray is refracted <b>twice</b> while passing through a lens – once on entering and once on leaving – which changes its direction."])
N.figure(fig["types"], 14.5, "Types of lenses")
N.figure(fig["cross"], 15.0, "Cross-sections of convex and concave lenses – surface 1 is part of sphere S1, surface 2 of sphere S2")
N.box("def", "Terms related to a lens", ["<b>Centre of curvature (C):</b> centres of the spheres whose parts form the surfaces of the lens. A lens has two: C<sub>1</sub> and C<sub>2</sub>.",
      "<b>Radius of curvature (R):</b> radii R<sub>1</sub> and R<sub>2</sub> of those spheres.",
      "<b>Principal axis:</b> the imaginary straight line passing through both centres of curvature.",
      "<b>Optical centre (O):</b> the point inside the lens on the principal axis through which light rays pass <b>without changing their path</b>.",
      "<b>Principal focus (F):</b> rays parallel to the principal axis <b>converge</b> to a point on the axis after refraction through a convex lens; for a concave lens they <b>diverge</b> so as to <b>appear to come from</b> a point on the axis. A lens has two foci F<sub>1</sub> and F<sub>2</sub> (one on each side).",
      "<b>Focal length (f):</b> distance between the optical centre and the principal focus."])
N.figure(fig["focus"], 15.0, "Principal focus of (a) convex and (b) concave lens")
N.activity("finding focal length of a convex lens", ["With a fixed screen, obtain a sharp image of a distant tree/building using a convex lens. Measure the lens–screen distance.",
           "Turn the lens around and repeat: the distance is the <b>same</b> on both sides.",
           "Image of a distant object is formed (almost) at the focus, so this distance is the <b>focal length</b>. (For a thin lens of equal curvatures, f is about half the radius of curvature.)",
           "With a <b>concave lens</b>, no image is obtained on the screen because it forms only virtual images."])

# ---------------- 2 ----------------
N.h1("2. Ray Diagrams – Images Formed by a Convex Lens")
N.figure(fig["rules"], 15.5, "Three rules for drawing ray diagrams (convex lens)")
N.box("key", "Rules for ray diagrams (convex lens)", ["<b>Rule 1:</b> A ray parallel to the principal axis, after refraction, passes through the principal focus F<sub>2</sub>.",
      "<b>Rule 2:</b> A ray passing through the principal focus F<sub>1</sub>, after refraction, becomes parallel to the principal axis.",
      "<b>Rule 3:</b> A ray passing through the optical centre O goes <b>without changing its direction</b>.",
      "Any two of these rays are enough to locate the image of a point."])
N.activity("images by a convex lens on a table", ["Draw a line along a long table; keep the lens at O. Find F<sub>1</sub> using a distant object; mark 2F<sub>1</sub> at twice the distance. Repeat on the other side (F<sub>2</sub>, 2F<sub>2</sub>).",
           "Place a burning candle beyond 2F<sub>1</sub>, at 2F<sub>1</sub>, between 2F<sub>1</sub> and F<sub>1</sub>, at F<sub>1</sub> and between F<sub>1</sub> and O; each time move the screen to get a sharp image and note its position, size and nature."])
N.box("remember", "Real and virtual images", ["<b>Real image:</b> formed where refracted rays actually meet; can be obtained on a screen; always <b>inverted</b>.",
      "<b>Virtual image:</b> formed where refracted rays only <b>appear</b> to meet when extended backwards; cannot be obtained on a screen; <b>erect</b>."])
N.bullets(["<b>Explanation (object beyond 2F<sub>1</sub>):</b> ray BC parallel to the axis passes through F<sub>2</sub> along CT; ray BO through the optical centre goes straight along OS. They meet at B′ – the image of B. A lies on the axis, so its image A′ is on the axis directly above B′. The image A′B′ lies <b>between F<sub>2</sub> and 2F<sub>2</sub></b>, is <b>real, inverted and smaller</b>."])
N.figure(fig["convex_all"], 15.5, "Images formed by a convex lens for different positions of the object (traced with f = 2 units)")
N.table([["No.", "Position of object", "Position of image", "Size of image", "Nature of image"],
         ["1", "At infinity", "At focus F<sub>2</sub>", "Point image", "Real and inverted"],
         ["2", "Beyond 2F<sub>1</sub>", "Between F<sub>2</sub> and 2F<sub>2</sub>", "Smaller", "Real and inverted"],
         ["3", "At 2F<sub>1</sub>", "At 2F<sub>2</sub>", "Same size", "Real and inverted"],
         ["4", "Between F<sub>1</sub> and 2F<sub>1</sub>", "Beyond 2F<sub>2</sub>", "Larger", "Real and inverted"],
         ["5", "At focus F<sub>1</sub>", "At infinity", "Very large", "Real and inverted"],
         ["6", "Between F<sub>1</sub> and O", "Same side of lens as object", "Very large (enlarged)", "Virtual and erect"]], widths=[1.1, 3.8, 4.4, 3.4, 3.6])
N.shade_header()

# ---------------- 3 ----------------
N.h1("3. Images Formed by a Concave Lens")
N.box("key", "Rules for concave lens", ["<b>Rule 1:</b> A ray parallel to the principal axis, after refraction, diverges; when extended backwards it appears to pass through the focus F<sub>1</sub>.",
      "<b>Rule 2:</b> A ray directed towards the focus (on the other side), after refraction, becomes parallel to the principal axis.",
      "<b>Rule 3:</b> A ray through the optical centre goes undeviated."])
N.bullets(["Object PQ between F<sub>1</sub> and 2F<sub>1</sub>: ray PA parallel to the axis goes along AD; AD extended backwards passes through F<sub>1</sub>. Ray PO goes straight. PO meets the extended ray AF<sub>1</sub> at P<sub>1</sub>, so P<sub>1</sub> is the image of P; Q<sub>1</sub> is on the axis below P<sub>1</sub>.",
           "<b>A concave lens always forms a virtual, erect and diminished image, between O and F<sub>1</sub>, on the same side as the object.</b>"])
N.figure(fig["concave_img"], 11.5, "Image formed by a concave lens")
N.table([["No.", "Position of object", "Position of image", "Size", "Nature"],
         ["1", "At infinity", "At focus F<sub>1</sub>", "Point image", "Virtual and erect"],
         ["2", "Anywhere between O and infinity", "Between O and F<sub>1</sub>", "Small (diminished)", "Virtual and erect"]], widths=[1.1, 4.8, 4.0, 3.2, 3.2])
N.shade_header()

# ---------------- 4 ----------------
N.h1("4. Sign Convention, Lens Formula and Magnification")
N.figure(fig["sign"], 11.0, "Cartesian sign convention for lenses")
N.box("key", "Cartesian sign convention", ["(1) Optical centre O is the origin; principal axis is the X-axis. The object is always placed on the <b>left</b> of the lens; all distances are measured from O.",
      "(2) Distances measured to the <b>right</b> of O (direction of incident light) are <b>positive</b>; to the <b>left</b> are <b>negative</b>. So u is always negative.",
      "(3) Heights <b>above</b> the principal axis are <b>positive</b>;  (4) heights <b>below</b> are <b>negative</b>.",
      "(5) Focal length of a <b>convex lens is positive</b>; of a <b>concave lens is negative</b>."])
N.h2("Lens formula")
N.eqn(r"$\frac{1}{v} - \frac{1}{u} = \frac{1}{f}$", 18)
N.bullets(["u = object distance, v = image distance, f = focal length. The formula is the same for every spherical lens and every object position – only the signs must be used correctly.",
           "If v comes out <b>positive</b> → image on the right → <b>real, inverted</b>. If v is <b>negative</b> → image on the same side as object → <b>virtual, erect</b>."])
N.h2("Magnification (M)")
N.eqn(r"$M = \frac{\mathrm{height\ of\ image}\ (h_2)}{\mathrm{height\ of\ object}\ (h_1)} = \frac{v}{u}$", 15)
N.box("exam", "Use your brain power – relation between h₁, h₂, u, v", ["From the two expressions:  h<sub>2</sub>/h<sub>1</sub> = v/u, i.e. <b>h<sub>2</sub> = (v/u) × h<sub>1</sub></b>.",
      "M negative → image inverted and real; M positive → image erect and virtual. |M| > 1 enlarged, |M| < 1 diminished, |M| = 1 same size.",
      "Convex lens with v positive: u negative, so M is negative (real images are inverted)."])

# ---------------- 5 ----------------
N.h1("5. Power of a Lens and Combination of Lenses")
N.activity("burning paper with two lenses", ["Focus sunlight on a paper with two convex lenses of different focal lengths and note the time taken for the paper to start burning.",
           "The lens with the <b>shorter focal length</b> converges light more strongly and burns the paper faster – it has <b>more power</b>."])
N.box("def", "Power (P)", ["<b>The capacity of a lens to converge or diverge incident rays is called its power.</b>  Power is the reciprocal of focal length expressed in metres.",
      "SI unit: <b>dioptre (D)</b>.  1 D is the power of a lens of focal length 1 m.  Convex lens: positive power; concave lens: negative power."])
N.eqn(r"$P = \frac{1}{f\,(\mathrm{m})}\qquad 1\ \mathrm{D} = \frac{1}{1\ \mathrm{m}} = 1\ \mathrm{m}^{-1}$", 15)
N.h2("Combination of lenses in contact")
N.eqn(r"$\frac{1}{f} = \frac{1}{f_1} + \frac{1}{f_2}\qquad P = P_1 + P_2$", 15)
N.bullets(["When two (or more) lenses are kept touching each other, the power of the combination equals the <b>sum of the individual powers</b>. Used in cameras, microscopes and spectacles to improve image quality."])
N.example("A convex lens of focal length 25 cm is in contact with a concave lens of focal length 50 cm. Find the power and focal length of the combination.",
          ["P<sub>1</sub> = 1/0.25 = +4 D;  P<sub>2</sub> = 1/(–0.5) = –2 D", "P = P<sub>1</sub> + P<sub>2</sub> = +2 D;  f = 1/P"], "P = +2 D, f = 0.5 m = 50 cm (converging)")

# ---------------- 6 ----------------
N.h1("6. Solved Examples")
N.example("An object 5 cm high is placed at 20 cm from a convex lens of focal length 10 cm. Find the position, size and nature of the image. How much bigger is the image?",
          ["Given: h<sub>1</sub> = 5 cm, f = +10 cm, u = –20 cm",
           "1/v = 1/f + 1/u = 1/10 + 1/(–20) = (2 – 1)/20 = 1/20  ⇒  v = +20 cm",
           "h<sub>2</sub> = (v/u) × h<sub>1</sub> = (20/–20) × 5 = –5 cm;   M = v/u = –1"],
          "Image at 20 cm on the other side, 5 cm high, real and inverted, same size (M = –1)")
N.example("Focal length of a convex lens is 20 cm. What is its power?", ["f = 20 cm = 0.2 m;  P = 1/f = 1/0.2"], "P = 5 D")
N.example("An object is placed 30 cm from a convex lens of focal length 10 cm. Find the image distance and magnification.",
          ["1/v = 1/10 + 1/(–30) = (3 – 1)/30 = 1/15", "M = v/u = 15/(–30)"], "v = +15 cm, M = –0.5 (real, inverted, half size)")
N.example("An object is 6 cm from a concave lens of focal length 12 cm. Find the image position and magnification.",
          ["f = –12 cm, u = –6 cm;  1/v = 1/f + 1/u = –1/12 – 1/6 = –3/12", "M = v/u = (–4)/(–6)"], "v = –4 cm (virtual, same side), M = +0.67 (erect, diminished)")

# ---------------- 7 ----------------
N.h1("7. Human Eye and Working of its Lens")
N.figure(fig["eye"], 12.0, "Construction of the human eye")
N.table([["Part", "Description / function"],
         ["Cornea", "Thin transparent front membrane; light enters through it. <b>Maximum refraction</b> of light occurs at its outer surface."],
         ["Iris", "Dark muscular screen behind the cornea; gives colour to the eye; controls the size of the pupil."],
         ["Pupil", "Hole of changing diameter at the centre of the iris; controls the amount of light entering – <b>contracts in bright light</b>, <b>widens in dim light</b>."],
         ["Crystalline (eye) lens", "Double convex transparent lens behind the pupil; makes small adjustments of focal length; forms a <b>real and inverted</b> image on the retina."],
         ["Ciliary muscles", "Hold the lens and change its curvature (focal length) – accommodation."],
         ["Retina", "Light-sensitive screen made of <b>rods and cones</b>; converts light into electrical signals."],
         ["Optic nerve", "Carries the signals to the brain, which interprets them so that we see the object erect, as it actually is."],
         ["Sclera / choroid", "Sclera (sclerotic coat): tough white outer protective layer. Choroid: dark middle layer supplying blood."]], widths=[3.6, 13.2])
N.shade_header()
N.figure(fig["accommodation"], 15.0, "Change in shape of the eye lens for distant and nearby objects")
N.bullets(["For distant objects the ciliary muscles relax, the lens becomes <b>thin (flat)</b> and its focal length <b>increases</b>. For nearby objects they contract, the lens becomes <b>more rounded</b> and its focal length <b>decreases</b>.",
           "<b>Power of accommodation:</b> the capacity of the eye lens to change its focal length as per need. It can do so only within a limit."])
N.box("def", "Near point and far point", ["<b>Minimum distance of distinct vision:</b> minimum distance at which an object is clearly visible to a normal eye without stress. The position of the object at this distance is the <b>near point – 25 cm</b> for a normal eye.",
      "<b>Far point:</b> the farthest point at which an object is clearly visible without stress – <b>at infinity</b> for a normal eye.",
      "<b>Do you know?</b> The eyeball is nearly spherical, about <b>2.4 cm</b> in diameter. In the relaxed state the focal length of a healthy eye lens is about <b>2 cm</b>; its other focus is on the retina."])
N.box("exam", "Try this – reading at different distances", ["Very far: letters too small (subtend a very small angle).  Very close (less than 25 cm): blurred, the lens cannot become round enough.  At about 25 cm: <b>clearest</b>, because this is the near point (least distance of distinct vision)."])

# ---------------- 8 ----------------
N.h1("8. Defects of Vision and their Correction")
N.bullets(["Due to loss of the power of accommodation, refraction by the eye becomes defective and vision becomes faint/fuzzy. Three common refractive defects:"])
N.figure(fig["defects"], 15.5, "Myopia and hypermetropia, and their correction (rays traced)")
N.h2("(1) Nearsightedness (Myopia)")
N.bullets(["Nearby objects are seen clearly but <b>distant objects appear indistinct</b>. The <b>far point shifts closer</b> than infinity. Image of a distant object forms <b>in front of the retina</b>.",
           "<b>Causes:</b> (i) curvature of the cornea and eye lens increases – muscles cannot relax, so converging power remains large; (ii) the <b>eyeball elongates</b>, increasing the lens–retina distance.",
           "<b>Correction:</b> spectacles with a <b>concave lens</b> of suitable focal length. It diverges the rays, which the eye lens then focuses on the retina. Power is <b>negative</b>."])
N.h2("(2) Farsightedness (Hypermetropia)")
N.bullets(["Distant objects are seen clearly but <b>nearby objects are not</b>. The <b>near point shifts farther</b> than 25 cm. Image of a nearby object forms <b>behind the retina</b>.",
           "<b>Causes:</b> (i) curvature of the cornea and eye lens decreases – converging power becomes less; (ii) <b>flattening of the eyeball</b> – lens–retina distance decreases.",
           "<b>Correction:</b> spectacles with a <b>convex lens</b> of suitable focal length, which converges the rays before they reach the eye. Power is <b>positive</b>."])
N.h2("(3) Presbyopia")
N.bullets(["With <b>age</b>, the focusing power of the eye lens decreases; the ciliary muscles lose the ability to change the focal length; the near point shifts away – old people cannot see nearby objects clearly.",
           "When a person has both myopia and hypermetropia, <b>bifocal lenses</b> are used: <b>upper part concave</b> (for distant vision), <b>lower part convex</b> (for reading)."])
N.table([["Point", "Myopia (nearsightedness)", "Hypermetropia (farsightedness)"],
         ["Sees clearly", "Nearby objects", "Distant objects"], ["Defective point", "Far point comes closer", "Near point moves beyond 25 cm"],
         ["Image formed", "In front of retina", "Behind retina"], ["Eyeball", "Elongated", "Flattened (shortened)"],
         ["Curvature of lens", "Increases (too strong)", "Decreases (too weak)"], ["Correcting lens", "Concave, negative power", "Convex, positive power"]], widths=[3.8, 6.4, 6.6])
N.shade_header()
N.h2("Apparent size of an object")
N.figure(fig["apparent"], 10.0, "Apparent size depends on the angle subtended at the eye")
N.bullets(["Objects PQ and P<sub>1</sub>Q<sub>1</sub> of the same size: PQ (nearer) subtends a larger angle α than β, so it appears bigger. <b>Apparent size depends on the angle subtended by the object at the eye.</b>"])
N.box("exam", "Use your brain power – answers", ["(1) A small object is brought near the eye so that it <b>subtends a larger angle</b> and its image on the retina is bigger; details become visible.",
      "(2) Closer than 25 cm the angle is larger, but the eye lens <b>cannot increase its curvature further</b> (limit of accommodation), so the image forms behind the retina and is blurred."])

# ---------------- 9 ----------------
N.h1("9. Uses of Lenses")
N.h2("Uses of concave lenses")
N.bullets(["<b>Medical equipment, scanners, CD players</b> – use laser light, and concave lenses for proper working.",
           "<b>Peep-hole in doors</b> – one or more concave lenses give a wide view of the area outside.",
           "<b>Spectacles</b> – to correct nearsightedness.  <b>Torch</b> – spreads the light of a small bulb widely.",
           "<b>Camera, telescope, microscope</b> – mainly convex lenses, but a concave lens is used in front of / inside the eyepiece for good-quality images."])
N.h2("Uses of convex lenses")
N.bullets(["<b>(a) Simple microscope (magnifying glass):</b> a convex lens of <b>small focal length</b>; object placed between F and O gives a <b>virtual, erect, enlarged</b> image (up to about 20 times). Used by <b>watch repairers</b> and for testing <b>precious gems</b>."])
N.figure(fig["simple_mic"], 15.0, "Simple microscope")
N.bullets(["<b>(b) Compound microscope:</b> used for minute objects (blood cells, plant/animal cells, bacteria). Two convex lenses: <b>objective</b> (smaller cross-section, <b>smaller focal length</b>) and <b>eyepiece</b> (bigger cross-section, larger focal length). Magnification in two stages – the real image formed by the objective acts as the object for the eyepiece. Axes along one line; lenses in a metal tube whose length can be changed."])
N.figure(fig["compound"], 13.5, "Compound microscope (traced, magnification in two stages)")
N.bullets(["<b>(c) Telescope:</b> to see distant objects clearly in magnified form; astronomical telescopes for stars and planets. Types: <b>refracting</b> (uses lenses) and <b>reflecting</b> (uses mirrors and also lenses).",
           "<b>Objective:</b> large diameter and <b>large focal length</b> – collects maximum light from the distant object and forms its real image at its focus. <b>Eyepiece:</b> smaller size and <b>small focal length</b> – magnifies that image. Different eyepieces with the same objective give different magnifications."])
N.figure(fig["telescope"], 14.0, "Refracting (astronomical) telescope")
N.bullets(["<b>(d) Optical instruments:</b> camera, projector, spectrograph.  <b>(e) Spectacles:</b> convex lenses correct farsightedness."])

# ---------------- 10 ----------------
N.h1("10. Persistence of Vision and Colour Vision")
N.activity("burning incense stick and bird-in-cage", ["Rotate a burning incense stick fast in a circle – a <b>circle of light</b> is seen.",
           "Draw a cage on one side of a card and a bird on the other; twist the thread and release – the <b>bird appears inside the cage</b>.",
           "Reason: persistence of vision – the earlier image stays on the retina while the next one forms."])
N.box("def", "Persistence of vision", ["The image of an object remains imprinted on the retina for about <b>1/16th of a second</b> after the object is removed. This continuation of sensation is called <b>persistence of vision</b>.",
      "Examples: motion pictures (cinema – frames shown faster than 16 per second appear continuous), a rotating fan appears as a disc, sparkler/incense-stick circles."])
N.h2("How do we perceive colours?")
N.bullets(["The retina has light-sensitive cells shaped like <b>rods</b> and <b>cones</b>.",
           "<b>Rod cells</b> respond to the <b>intensity</b> of light (brightness or dimness) and work even in faint light.",
           "<b>Cone cells</b> respond to <b>colour</b>; they respond to <b>red, green and blue</b> differently, and <b>do not respond in faint light</b> – so we see colours only in bright light.",
           "People lacking cone cells for certain colours cannot recognise/distinguish those colours – <b>colour blindness</b>. Their eyesight is otherwise normal."])

# ---------------- Exercise ----------------
N.h1("Textbook Exercise – Answer Points")
sym = "▪"
N.h2("Q1. Match the columns")
N.table([["Defect", "Can see clearly", "Correcting lens"], ["Farsightedness", "Far away objects", "Convex lens"],
         ["Presbyopia", "Problem of old age", "Bifocal lens"], ["Nearsightedness", "Nearby objects", "Concave lens"]], widths=[5.0, 6.0, 5.8])
N.shade_header()
N.h2("Q2 – Q7")
N.bullets(["<b>Q2.</b> Figure of terms of a lens – draw the cross-section with C<sub>1</sub>, C<sub>2</sub>, R<sub>1</sub>, R<sub>2</sub>, principal axis, O, F<sub>1</sub>, F<sub>2</sub>, f (Figs. 2 and 3).",
           "<b>Q3.</b> To get a real image of the same size, keep the object <b>at 2F<sub>1</sub></b>; the image is formed at 2F<sub>2</sub>, real and inverted (case 3 in the figure).",
           "<b>Q4(a)</b> Simple microscope for watch repairs: the tiny parts placed within its focal length give an <b>enlarged, erect, virtual image</b> (about 20×), so fine parts are seen clearly while working with both hands.",
           "<b>Q4(b)</b> Colours only in bright light: colours are sensed by <b>cone cells</b>, which do not respond in faint light; rods respond in dim light but sense only brightness.",
           "<b>Q4(c)</b> Object closer than 25 cm is not clear: the eye lens cannot become more rounded (decrease focal length) beyond a limit, so the image falls behind the retina.",
           "<b>Q5.</b> Astronomical telescope: objective of large aperture and large focal length forms a real, inverted, diminished image of a distant star at its focus by refraction; the eyepiece of small focal length placed so that this image is at (or within) its focus acts as a magnifier and gives a magnified final image; magnification ≈ f<sub>o</sub>/f<sub>e</sub>.",
           "<b>Q6.</b> Differences – see the myopia/hypermetropia table above. Concave vs convex lens: thinner vs thicker at centre; diverging vs converging; always virtual/erect/diminished image vs real or virtual images; focal length and power negative vs positive; used for myopia vs hypermetropia.",
           "<b>Q7.</b> <b>Iris</b> controls the size of the pupil and hence the amount of light entering the eye. <b>Ciliary muscles</b> change the curvature (focal length) of the eye lens, i.e. accommodation, so that objects at different distances are focused on the retina."], sym=sym)
N.h2("Q8. Solve the following")
N.example("(i) A doctor prescribes a lens of power +1.5 D. Find its focal length, type of lens and the defect of vision.",
          ["f = 1/P = 1/1.5 m"], "f = +0.67 m (67 cm); convex lens; farsightedness (hypermetropia)")
N.example("(ii) A 5 cm high object is placed 25 cm from a converging lens of focal length 10 cm. Find the position, size and type of image.",
          ["u = –25 cm, f = +10 cm;  1/v = 1/10 – 1/25 = (5 – 2)/50 = 3/50", "v = 50/3 = 16.7 cm;  h<sub>2</sub> = (v/u) h<sub>1</sub> = (16.7/–25) × 5"],
          "v = 16.7 cm on the other side; h<sub>2</sub> = –3.3 cm; real, inverted, diminished")
N.example("(iii) Three lenses of power 2 D, 2.5 D and 1.7 D are kept touching. Find the total power.", ["P = P<sub>1</sub> + P<sub>2</sub> + P<sub>3</sub> = 2 + 2.5 + 1.7"], "P = 6.2 D")
N.example("(iv) An object 60 cm from a lens gives a virtual image 20 cm in front of the lens. Find the focal length. Is the lens converging or diverging?",
          ["u = –60 cm, v = –20 cm (virtual, same side)", "1/f = 1/v – 1/u = –1/20 + 1/60 = (–3 + 1)/60 = –2/60"], "f = –30 cm; concave (diverging) lens")
N.h2("Project")
N.bullets(["Binoculars: two small telescopes side by side; each has an objective, a pair of totally reflecting prisms (to make the image erect and shorten the length) and an eyepiece – make a presentation on construction and uses."], sym=sym)

# ---------------- Revision ----------------
N.h1("Formula Sheet and Quick Revision")
N.table([["Quantity", "Formula / fact"], ["Lens formula", "1/v – 1/u = 1/f"], ["Magnification", "M = h<sub>2</sub>/h<sub>1</sub> = v/u"],
         ["Power", "P = 1/f (f in metre); unit dioptre (D)"], ["Lenses in contact", "1/f = 1/f<sub>1</sub> + 1/f<sub>2</sub>;  P = P<sub>1</sub> + P<sub>2</sub>"],
         ["Signs", "u always –; convex f +; concave f –; real image v +; virtual image v –"],
         ["Normal eye", "near point 25 cm; far point infinity; eyeball ≈ 2.4 cm; relaxed f ≈ 2 cm"],
         ["Persistence of vision", "1/16 s"], ["Defect – lens", "myopia – concave (–P); hypermetropia – convex (+P); presbyopia – bifocal"]], widths=[4.6, 12.2])
N.shade_header()
N.box("board", "Board exam tips", ["Ray diagrams most asked: object at 2F<sub>1</sub>, between F<sub>1</sub> and 2F<sub>1</sub>, between F<sub>1</sub> and O, concave lens; human eye; myopia/hypermetropia with correction.",
      "Write ‘Given’, the sign of each quantity, formula, substitution and the final answer with unit and nature of image.",
      "Convert focal length to metres before calculating power."])
N.box("exam", "CET / NEET / JEE corner", ["Lens maker’s formula (higher class): 1/f = (n – 1)(1/R<sub>1</sub> – 1/R<sub>2</sub>). A convex lens in a liquid of higher refractive index behaves as a diverging lens.",
      "Magnifying power of a simple microscope: m = 1 + D/f (image at near point D = 25 cm); telescope (normal adjustment): m = f<sub>o</sub>/f<sub>e</sub>, tube length f<sub>o</sub> + f<sub>e</sub>.",
      "Minimum distance between a real object and its real image for a convex lens is 4f (object at 2F)."])
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("SI unit of power of a lens is", ["metre", "dioptre", "watt", "joule"], "b"),
        ("Focal length of a concave lens is taken as", ["positive", "negative", "zero", "infinite"], "b"),
        ("To get a real image of the same size, the object is placed at", ["F<sub>1</sub>", "2F<sub>1</sub>", "between F<sub>1</sub> and O", "infinity"], "b"),
        ("A concave lens always forms an image that is", ["real and inverted", "virtual, erect and diminished", "virtual and enlarged", "real and enlarged"], "b"),
        ("Power of a convex lens of focal length 50 cm is", ["+0.5 D", "+2 D", "–2 D", "+50 D"], "b"),
        ("Near point of a normal eye is at", ["infinity", "2.4 cm", "25 cm", "1 m"], "c"),
        ("Myopia is corrected by", ["convex lens", "concave lens", "bifocal lens", "cylindrical lens"], "b"),
        ("In hypermetropia the image of a nearby object forms", ["on retina", "in front of retina", "behind retina", "on cornea"], "c"),
        ("Persistence of vision lasts for about", ["1/16 s", "1/2 s", "1 s", "1/100 s"], "a"),
        ("Cells of retina sensitive to colour are", ["rods", "cones", "neurons", "ciliary"], "b"),
        ("Pupil of the eye in bright light", ["widens", "contracts", "disappears", "stays same"], "b"),
        ("Two lenses of +3 D and –1 D in contact have total power", ["+4 D", "+2 D", "–2 D", "–3 D"], "b"),
        ("If magnification is –1, the image is", ["virtual, erect, same size", "real, inverted, same size", "real, erect, enlarged", "virtual, inverted"], "b"),
        ("Objective of an astronomical telescope has", ["small aperture, small f", "large aperture, large f", "large aperture, small f", "small aperture, large f"], "b")])
N.answer_key()
assert close(1 / 0.5, 2) and close(3 - 1, 2)

N.coverage(["lens", "convex", "concave", "converging", "diverging", "plano", "meniscus", "centre of curvature", "radius of curvature", "principal axis",
            "optical centre", "principal focus", "focal length", "Rule 1", "Rule 2", "Rule 3", "2F", "infinity", "real", "virtual", "inverted", "erect",
            "sign convention", "lens formula", "magnification", "power", "dioptre", "combination", "cornea", "iris", "pupil", "crystalline", "retina",
            "optic nerve", "ciliary", "accommodation", "near point", "far point", "25 cm", "2.4 cm", "2 cm", "Myopia", "Hypermetropia", "Presbyopia",
            "bifocal", "elongate", "apparent size", "peep-hole", "torch", "CD", "simple microscope", "compound microscope", "objective", "eyepiece",
            "telescope", "refracting", "reflecting", "persistence of vision", "1/16", "rods", "cones", "colour blind", "16.7", "3.3", "6.2", "–30", "0.67",
            "watch", "gems", "binoculars"])
out = os.path.join(ROOT, "NOTES", "S1_Ch07_Lenses", "S1_Ch07_Lenses_Notes.docx")
print(N.save(out, "Lenses – Notes"))
