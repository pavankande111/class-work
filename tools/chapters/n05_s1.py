"""Gurukul NOTES – Std 10 Science & Technology Part 1, Ch 5 Heat."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import n05_s1_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- checks ----------------
close = lambda a, b, t=0.05: abs(a - b) <= t
assert 5 * 1 * (100 - 20) == 400                                               # Ex 1 (kcal)
Tf = (100 * 0.1 * 100 + 195 * 20 + 5 * 20) / (10 + 195 + 5); assert close(Tf, 23.8)  # Ex 2
assert 80 * 540 + 80 * 97 == 50960 and 50960 / 80 == 637                        # Ex 3
assert close(80 * 4.18, 334.4, 0.01) and close(540 * 4.18, 2257.2, 0.01)        # 333 kJ/kg, 2256 kJ/kg
cA_over_cB = 5 / 3; assert close(cA_over_cB, 1.667, 0.001)                      # 9a
Q9b = 2000 * 1 * 20 + 2000 * 80; m_nh3 = Q9b / 341; assert Q9b == 200000 and close(m_nh3, 586.5, 0.1)   # 9b (book 586.4)
m_st = (150 * 80 + 150 * 50) / (540 + 50); assert close(m_st, 33.05, 0.01)        # 9c
T9d = (110 * 30 - 800) / (110 + 10); assert close(T9d, 20.83, 0.01)              # 9d
assert 4 * (100 - 0) == 400

N = Notes("SCIENCE & TECHNOLOGY – I", "Ch5", class_label="10")
N.title("Chapter 5 : Heat", "Complete notes for SSC Board  •  with CET / NEET / JEE foundation points")
N.box("key", "Chapter at a glance", ["Latent heat – fusion and vaporization; melting point, boiling point; heating curve of water",
      "Regelation  •  Anomalous behaviour of water; Hope’s apparatus; survival of aquatic life",
      "Dew point, saturated/unsaturated air, absolute and relative humidity",
      "Units of heat (calorie, kcal, joule)  •  Specific heat capacity  •  Principle of heat exchange  •  Calorimeter (method of mixtures)"])
N.box("remember", "Can you recall?", ["<b>Heat</b> is a form of energy that flows from a hotter to a colder body; <b>temperature</b> is the degree of hotness (measured by a thermometer). Heat is the cause, temperature change is the effect.",
      "Heat transfer takes place by <b>conduction</b> (solids), <b>convection</b> (liquids and gases) and <b>radiation</b> (no medium needed).",
      "Generally substances <b>expand on heating</b> and <b>contract on cooling</b>."])

# ---------------- 1 ----------------
N.h1("1. Latent Heat")
N.activity("heating ice till it boils", ["Take ice pieces in a beaker; insert a thermometer and heat on a burner; stir and record the temperature every minute; plot temperature vs time.",
           "Temperature stays at <b>0 °C</b> until all the ice melts, then rises to <b>100 °C</b>, and stays at <b>100 °C</b> until all the water turns into steam."])
N.figure(fig["setup"], 6.5, "Set-up to study latent heat")
N.figure(fig["curve"], 11.0, "Temperature vs time graph for heating ice")
N.h2("Explanation of the graph")
N.bullets(["<b>AB:</b> ice converts into water at constant temperature 0 °C. Heat absorbed is used to <b>weaken the bonds</b> between molecules of the solid and change it to liquid; temperature does not rise.",
           "This constant temperature at which ice changes into water is the <b>melting point</b> of ice.",
           "<b>BC:</b> after all ice melts, temperature of water rises from 0 °C to 100 °C.",
           "<b>CD:</b> at 100 °C heat absorbed is used to <b>break the bonds</b> between liquid molecules and convert water into vapour; temperature remains constant – the <b>boiling point</b>."])
N.box("def", "Definitions", ["<b>Latent heat of fusion:</b> heat energy absorbed at constant temperature during transformation of a solid into a liquid.",
      "<b>Specific latent heat of fusion:</b> heat absorbed at constant temperature by <b>unit mass</b> of a solid to convert into liquid phase.",
      "<b>Latent heat of vaporization:</b> heat absorbed at constant temperature during transformation of a liquid into gas.",
      "<b>Specific latent heat of vaporization:</b> heat absorbed at constant temperature by unit mass of a liquid to convert into gas.",
      "<b>Melting point</b> = constant temperature at which a solid melts;  <b>boiling point</b> = constant temperature at which a liquid boils. Both, and the latent heats, <b>depend on atmospheric pressure</b>.",
      "Heat needed for change of state:  <b>Q = m × L</b>."])
N.table([["Substance", "Melting point (°C)", "Boiling point (°C)", "L<sub>fusion</sub> (cal/g)", "L<sub>vap</sub> (cal/g)"],
         ["Water / ice", "0", "100", "80 (333 kJ/kg)", "540 (2256 kJ/kg)"], ["Copper", "1083", "2562", "49", "1212"], ["Ethyl alcohol", "–117", "78", "26", "200"],
         ["Gold", "1063", "2700", "15.3", "392"], ["Silver", "962", "2162", "25", "564"], ["Lead", "327.5", "1749", "5.9", "207"]], widths=[3.4, 3.2, 3.2, 3.6, 3.6])
N.shade_header()
N.para("<i>Note: 1 cal = 4.18 J, so 80 cal/g ≈ 333 kJ/kg and 540 cal/g ≈ 2256 kJ/kg. (Some kJ/kg entries for other substances in the textbook table do not match their cal/g values; use the cal/g column.)</i>", indent=0.5, size=10)
N.box("exam", "Use your brain power – answers", ["Yes, latent heat applies in the reverse changes too: when a gas condenses to liquid or a liquid freezes to solid, the <b>same latent heat is given out</b> at constant temperature.",
      "The latent heat goes to the <b>surroundings</b> (that is why steam burns are more severe than burns by boiling water – steam gives 540 cal/g extra)."])

# ---------------- 2 ----------------
N.h1("2. Regelation")
N.bullets(["An ice-ball (gola) is made by pressing shredded ice around a stick; two ice pieces pressed together stick to each other. Why?"])
N.activity("wire through an ice slab", ["Place an ice slab on a stand; hang two equal weights on the ends of a thin metal wire placed across the slab.",
           "The wire gradually <b>passes through</b> the slab and comes out at the bottom, but the <b>slab does not break</b>."])
N.figure(fig["regelation"], 9.0, "Regelation – a wire passes through an ice slab")
N.box("def", "Regelation", ["<b>The phenomenon in which ice converts to liquid due to applied pressure and re-converts to ice once the pressure is removed is called regelation.</b>",
      "Pressure <b>lowers the melting point</b> of ice below 0 °C, so ice under the wire melts at 0 °C. The water flows above the wire where the pressure is removed; melting point returns to 0 °C and it freezes again."])
N.box("exam", "Use your brain power – answers", ["The slab does not break because the water formed under the wire <b>refreezes</b> above it, joining the slab again.",
      "Yes – latent heat is related: the latent heat released when water refreezes above the wire is conducted through the wire to melt the ice below it.",
      "At higher altitude pressure is lower, so the melting point of ice becomes slightly <b>higher</b> (pressure lowers it; less pressure raises it) – opposite to the effect on boiling point.",
      "<b>Can you tell?</b> Yes – we feel an object cold if it is at a lower temperature than our body (heat flows from body to it) and hot if it is at a higher temperature."])

# ---------------- 3 ----------------
N.h1("3. Anomalous Behaviour of Water")
N.bullets(["Generally liquids expand on heating. But <b>water contracts when heated from 0 °C to 4 °C</b>; its volume is <b>minimum at 4 °C</b>. Above 4 °C it expands normally.",
           "<b>The behaviour of water between 0 °C and 4 °C is called the anomalous behaviour of water.</b>",
           "Volume is minimum at 4 °C, so the <b>density of water is maximum at 4 °C</b>."])
N.figure(fig["volume"], 8.5, "Volume of water vs temperature (minimum at 4 °C)")
N.h2("Hope’s apparatus")
N.bullets(["A tall cylindrical metal container with a <b>flat bowl around its middle</b>; thermometers at the <b>top (T<sub>2</sub>)</b> and <b>bottom (T<sub>1</sub>)</b>. Water is filled in the cylinder and a <b>freezing mixture (ice + salt)</b> in the bowl.",
           "T<sub>1</sub> and T<sub>2</sub> are recorded every 30 seconds and plotted against time.",
           "<b>Observations:</b> initially T<sub>1</sub> = T<sub>2</sub>. T<sub>1</sub> (lower) falls quickly to 4 °C and then stays steady; T<sub>2</sub> (upper) falls slowly to 4 °C, then falls rapidly to <b>0 °C first</b>; later T<sub>1</sub> falls slowly to 0 °C.",
           "<b>Explanation:</b> water in the middle cools, becomes denser and sinks → T<sub>1</sub> falls fast till 4 °C. Below 4 °C water <b>expands</b>, becomes lighter and rises → T<sub>2</sub> falls fast to 0 °C, while the bottom remains at 4 °C for some time.",
           "The <b>point of intersection</b> of the two curves gives the <b>temperature of maximum density (4 °C)</b>."])
N.figure(fig["hope"], 15.5, "Hope’s apparatus and its time–temperature graph")
N.figure(fig["lake"], 10.5, "Aquatic life survives below the frozen surface")
N.box("exam", "Use your brain power – applications of anomalous behaviour", [
      "<b>Aquatic life in cold regions:</b> as the air cools, surface water cools and sinks until the whole lake is at 4 °C. Further cooling makes the surface water lighter, so it stays on top and freezes. Ice is a <b>poor conductor</b>, so it insulates the water below, which stays at <b>4 °C</b> – fish and plants survive.",
      "<b>Water pipes burst and rocks crack in winter:</b> water in pipes and in cracks of rocks expands on cooling below 4 °C and further on freezing; this expansion exerts great pressure, bursting pipes and cracking rocks (this helps weathering and soil formation)."])

# ---------------- 4 ----------------
N.h1("4. Dew Point and Humidity")
N.bullets(["About <b>71%</b> of the earth’s surface is covered with water; evaporation keeps water vapour always present in air. The moisture in the atmosphere is called <b>humidity</b>.",
           "A given volume of air at a given temperature can hold only a limited amount of vapour. When it holds the maximum possible vapour it is <b>saturated</b>; if it holds less, it is <b>unsaturated</b>. Extra vapour condenses into droplets.",
           "The amount of vapour needed for saturation depends on temperature: at <b>40 °C</b> air can hold <b>49 g</b> of vapour per kg of dry air; at <b>20 °C</b> only <b>14.7 g</b>."])
N.figure(fig["saturation"], 7.0, "Maximum vapour content of air at 20 °C and 40 °C")
N.box("def", "Definitions", ["<b>Dew point:</b> the temperature at which unsaturated air, on cooling, becomes saturated with water vapour.",
      "<b>Absolute humidity:</b> mass of water vapour present in unit volume of air (unit kg/m<sup>3</sup>).",
      "<b>Relative humidity:</b> ratio of the actual mass of vapour in a given volume of air to the mass of vapour needed to saturate that volume at the same temperature."])
N.eqn(r"$\%\ \mathrm{Relative\ humidity} = \dfrac{\mathrm{actual\ mass\ of\ vapour\ in\ given\ volume}}{\mathrm{mass\ of\ vapour\ needed\ to\ saturate\ that\ volume}} \times 100$", fs=11)
N.bullets(["Relative humidity at the dew point is <b>100%</b>. RH <b>> 60%</b> → air feels <b>humid</b>; RH <b>< 60%</b> → air feels <b>dry</b>.",
           "<b>White trail of an aeroplane</b> in winter: vapour from the engine condenses forming a cloud; in air of high RH the trail lasts long, in dry air it is small or absent.",
           "<b>Try this:</b> drops form on the outer surface of a cold bottle taken out of a refrigerator, and dew forms on leaves, grass and car windows in the early morning: the air in contact cools below its dew point, becomes saturated and the excess vapour condenses. The dew point depends on the amount of vapour in air."])

# ---------------- 5 ----------------
N.h1("5. Unit of Heat")
N.bullets(["SI unit: <b>joule (J)</b>; CGS unit: <b>calorie (cal)</b>.",
           "<b>1 calorie</b> = heat required to raise the temperature of <b>1 g of water by 1 °C, from 14.5 °C to 15.5 °C</b>.",
           "<b>1 kcal</b> = heat required to raise the temperature of <b>1 kg of water by 1 °C from 14.5 °C to 15.5 °C</b>;  1 kcal = 1000 cal."])
N.box("remember", "Always remember", ["Heat needed to raise 1 kg of water by 1 °C is slightly different in different temperature ranges, so a <b>specific range (14.5 °C to 15.5 °C)</b> is stated in the definition.",
      "<b>1 cal = 4.18 J.</b>"])
N.box("def", "Introduction to scientist – James Prescott Joule (1818–1889)", ["First showed that the <b>kinetic energy of tiny particles of matter appears as heat</b>, and that energy can be converted from one form to another. Conversion of heat to work gives the <b>first law of thermodynamics</b>. The unit of energy/heat, joule (J), is named after him."])

# ---------------- 6 ----------------
N.h1("6. Specific Heat Capacity")
N.activity("spheres on a wax slab", ["Take <b>iron, copper and lead</b> spheres of <b>equal mass</b>; keep them in boiling water so all reach <b>100 °C</b>; place them immediately on a thick wax slab.",
           "<b>Iron</b> sinks deepest, <b>copper</b> to intermediate depth, <b>lead</b> the least.",
           "A sphere that absorbed more heat gives more heat to wax and melts more wax. So for an equal rise in temperature different substances absorb different amounts of heat – this property is <b>specific heat capacity</b>."])
N.figure(fig["wax"], 10.0, "Different specific heats of iron, copper and lead")
N.box("def", "Specific heat capacity (c)", ["<b>The amount of heat energy required to raise the temperature of unit mass of a substance by 1 °C is called its specific heat capacity.</b>",
      "SI unit: <b>J/kg °C</b>;  CGS unit: <b>cal/g °C</b>.   Water has a very high specific heat: 1 cal/g °C = 1 kcal/kg °C ≈ 4180 J/kg °C."])
N.table([["Substance", "c (cal/g °C)", "Substance", "c (cal/g °C)"], ["Water", "1.0", "Iron", "0.110"], ["Paraffin", "0.54", "Copper", "0.095"],
         ["Kerosene", "0.52", "Silver", "0.056"], ["Aluminium", "0.215", "Mercury", "0.033"]], widths=[4.2, 4.3, 4.2, 4.3])
N.shade_header()
N.eqn(r"$Q = m \times c \times \Delta T \quad (\mathrm{heat\ gained\ on\ heating\ or\ lost\ on\ cooling})$")
N.h2("Principle of heat exchange")
N.bullets(["When a hot and a cold object are in contact, the cold one gains heat and its temperature rises; the hot one loses heat and its temperature falls, until <b>both reach the same temperature</b>.",
           "If the system is isolated in a heat-resistant box (no exchange with surroundings):"])
N.box("key", "Principle of heat exchange", ["<b>Heat energy lost by the hot object = Heat energy gained by the cold object.</b>"])
N.h2("Measurement of specific heat – method of mixtures (calorimeter)")
N.bullets(["A hot solid is dropped into water in a <b>calorimeter</b>; heat is exchanged till the solid, water and calorimeter reach the same temperature.",
           "Heat lost by solid (Q) = heat gained by water (Q<sub>1</sub>) + heat gained by calorimeter (Q<sub>2</sub>), where each = mass × specific heat × change in temperature.",
           "Knowing the specific heats of water and calorimeter, the specific heat of the solid is calculated."])
N.figure(fig["calorimeter"], 8.5, "Calorimeter used in the method of mixtures")
N.derivation("Working formula (method of mixtures)", [
    "Let solid: mass m, specific heat c, initial temperature T<sub>s</sub>; water: m<sub>w</sub>, c<sub>w</sub>; calorimeter: m<sub>c</sub>, c<sub>c</sub>, both at T<sub>0</sub>; final temperature T.",
    ("eq", r"$m\,c\,(T_s - T) = m_w c_w (T - T_0) + m_c c_c (T - T_0)$"),
    ("eq", r"$\Rightarrow\ c = \dfrac{(m_w c_w + m_c c_c)(T - T_0)}{m\,(T_s - T)}$")])

# ---------------- examples ----------------
N.h1("7. Solved Examples")
N.example("How much heat is needed to raise the temperature of 5 kg of water from 20 °C to 100 °C?",
          ["m = 5 kg, c = 1 kcal/kg °C, ΔT = 100 – 20 = 80 °C.", "Q = m c ΔT = 5 × 1 × 80"], "400 kcal")
N.example("A 100 g copper sphere at 100 °C is dropped into 195 g water at 20 °C in a 50 g copper calorimeter (c<sub>Cu</sub> = 0.1 cal/g °C). Find the final temperature.",
          ["Heat lost by ball = 100 × 0.1 × (100 – T) = 10(100 – T).", "Heat gained = 195 × 1 × (T – 20) + 50 × 0.1 × (T – 20) = 200(T – 20).",
           "10(100 – T) = 200(T – 20) → 1000 – 10T = 200T – 4000 → 210T = 5000."], "T = 23.8 °C")
N.example("80 g steam at 97 °C is released on an ice slab at 0 °C. How much ice melts? (L<sub>melt</sub> = 80 cal/g, L<sub>vap</sub> = 540 cal/g)",
          ["Heat released when steam condenses at 97 °C = 80 × 540 cal.", "Heat released when this water cools 97 °C → 0 °C = 80 × 1 × 97 cal.",
           "Total = 80(540 + 97) = 80 × 637 = 50960 cal.", "m<sub>ice</sub> × 80 = 50960 → m<sub>ice</sub> = 637 g."], "637 g of ice melts; 50960 cal (≈ 50.96 kcal) is given to the ice")

# ---------------- exercise ----------------
N.h1("Textbook Exercise – Answer Points")
N.bullets(sym="▪", items=[
    "<b>Q1.</b> (a) <b>absolute humidity</b> (or relative humidity)  (b) <b>specific heat capacities</b>  (c) <b>given out (released)</b>.",
    "<b>Q2.</b> Graph of volume vs temperature: other substances expand on heating, but water contracts from 0 °C to 4 °C (minimum volume at 4 °C) and expands above 4 °C – <b>anomalous behaviour of water</b>.",
    "<b>Q3.</b> Definition of specific heat + wax-slab experiment with iron, copper and lead spheres (Section 6).",
    "<b>Q4.</b> <b>14.5 °C to 15.5 °C</b> – because the heat needed to raise 1 g water by 1 °C is slightly different in different temperature ranges.",
    "<b>Q5.</b> Heating curve: AB (ice + water at 0 °C, latent heat of fusion), BC (water 0 → 100 °C), CD (boiling, latent heat of vaporization at 100 °C).",
    "<b>Q6.</b> (a) See anomalous behaviour – ice layer insulates; water at bottom stays at 4 °C.  (b) Air touching the cold bottle cools below its dew point and its vapour condenses – same process as dew formation on cool surfaces at dawn.  (c) Water in rock cracks expands on cooling below 4 °C and on freezing, exerting pressure that cracks rocks.",
    "<b>Q7.</b> (a) Latent heat – heat absorbed/released at constant temperature during change of state; if latent heat is given off, gas → liquid or liquid → solid.  (b) <b>Principle of heat exchange</b>.  (c) Latent heat breaks/weakens intermolecular bonds without raising temperature (or is released when bonds form).  (d) Compare actual vapour with saturation amount: if RH = 100% (or temperature equals the dew point; droplets begin to form) the air is saturated.",
    "<b>Q8.</b> (i) From the hot object to the cold object.  (ii) Principle of heat exchange.  (iii) Heat lost by hot object = heat gained by cold object.  (iv) Specific heat capacity.",
    "<b>Q9a.</b> Q = m c ΔT with equal m and Q → c ∝ 1/ΔT: c<sub>A</sub>/c<sub>B</sub> = 5/3. <b>A has more specific heat, 5/3 times that of B.</b>",
    "<b>Q9b.</b> Heat removed = 2000 × 1 × 20 + 2000 × 80 = 40 000 + 160 000 = 200 000 cal.  Mass of ammonia = 200 000/341 ≈ <b>586.5 g</b> (book: 586.4 g).",
    "<b>Q9c.</b> Heat gained by ice → water at 50 °C = 150 × 80 + 150 × 1 × 50 = 19 500 cal.  Heat lost by steam m: m × 540 + m × 1 × (100 – 50) = 590 m.  590 m = 19 500 → m ≈ <b>33 g</b>.",
    "<b>Q9d.</b> Heat lost = (100 × 0.1 + 250 × 0.4)(30 – T) = 110(30 – T).  Heat gained by ice = 10 × 80 + 10 × 1 × T = 800 + 10T.  3300 – 110T = 800 + 10T → T = 2500/120 ≈ <b>20.8 °C</b>."])

# ---------------- revision ----------------
N.h1("Formula Sheet and Quick Revision")
N.table([["Quantity", "Formula / value"], ["Heat for temperature change", "Q = m c ΔT"], ["Heat for change of state", "Q = m L"],
         ["Heat exchange", "heat lost = heat gained"], ["Relative humidity", "(actual vapour / saturation vapour) × 100"],
         ["Water", "c = 1 cal/g °C; L<sub>f</sub> = 80 cal/g; L<sub>v</sub> = 540 cal/g; max. density at 4 °C"], ["Units", "1 kcal = 1000 cal; 1 cal = 4.18 J"]], widths=[6.0, 11.0])
N.shade_header()
N.box("board", "Board exam tips", ["Diagrams: heating curve, Hope’s apparatus with graph, regelation set-up, wax-slab experiment.",
      "In calorimetry problems write separate lines for heat lost and heat gained; include latent heat terms whenever a change of state occurs.",
      "Keep units consistent – grams with cal/g °C, kg with kcal/kg °C."])
N.box("exam", "CET / NEET / JEE corner", ["Steam at 100 °C causes more severe burns than water at 100 °C (extra 540 cal/g latent heat).",
      "When ice at 0 °C is mixed with water, first check whether the heat available can melt all the ice; if not, the final temperature is 0 °C.",
      "Water’s high specific heat makes it a good coolant (car radiators) and moderates coastal climate."])
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Specific latent heat of fusion of ice is", ["540 cal/g", "80 cal/g", "1 cal/g", "4.18 cal/g"], "b"),
        ("Density of water is maximum at", ["0 °C", "4 °C", "100 °C", "–4 °C"], "b"),
        ("Regelation shows that the melting point of ice ___ with pressure", ["increases", "decreases", "stays same", "becomes 4 °C"], "b"),
        ("Relative humidity at the dew point is", ["0%", "50%", "60%", "100%"], "d"),
        ("1 cal equals", ["4.18 J", "41.8 J", "0.418 J", "1000 J"], "a"),
        ("SI unit of specific heat is", ["J/kg °C", "cal/g", "J/kg", "kcal"], "a"),
        ("In the wax-slab experiment the sphere going deepest is", ["lead", "copper", "iron", "all equal"], "c"),
        ("In Hope’s apparatus, the thermometer reaching 0 °C first is", ["T<sub>1</sub> (lower)", "T<sub>2</sub> (upper)", "both together", "neither"], "b"),
        ("Heat required to convert 10 g water at 100 °C into steam is", ["800 cal", "5400 cal", "1000 cal", "540 cal"], "b"),
        ("During melting, the temperature of ice", ["rises", "falls", "remains constant", "first rises then falls"], "c"),
        ("Air is said to feel dry when RH is", ["less than 60%", "more than 60%", "100%", "exactly 60%"], "a"),
        ("Absolute humidity is measured in", ["kg/m<sup>3</sup>", "%", "g/kg °C", "cal"], "a"),
        ("The principle used in a calorimeter is", ["regelation", "heat exchange", "anomalous expansion", "conduction"], "b")])
N.answer_key()
assert 10 * 540 == 5400

N.coverage(["latent heat", "melting point", "boiling point", "fusion", "vaporization", "atmospheric pressure", "333", "2256", "Regelation", "ice-ball", "pressure",
            "anomalous", "4 °C", "maximum density", "Hope", "freezing mixture", "T<sub>1</sub>".replace("<sub>", "").replace("</sub>", ""), "intersection",
            "aquatic", "rocks", "71%", "humidity", "saturated", "unsaturated", "49 g", "14.7", "dew point", "absolute humidity", "relative humidity", "60%",
            "aeroplane", "calorie", "14.5", "15.5", "kcal", "4.18", "Joule", "thermodynamics", "specific heat", "wax", "iron", "copper", "lead",
            "paraffin", "kerosene", "mercury", "heat exchange", "calorimeter", "mixtures", "400 kcal", "23.8", "637", "50960", "586", "33 g", "20.8"])
out = os.path.join(ROOT, "NOTES", "S1_Ch05_Heat", "S1_Ch05_Heat_Notes.docx")
print(N.save(out, "Heat – Notes"))
