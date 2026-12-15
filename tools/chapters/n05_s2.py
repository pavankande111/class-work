"""Gurukul NOTES – Std 10 Science & Technology Part 2, Ch 5 Towards Green Energy."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
from nf import eq
import n05_s2_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- checks ----------------
assert 235 + 1 == 236 == 141 + 92 + 3 * 1            # mass numbers in U-235 fission
assert 92 + 0 == 92 == 56 + 36 + 3 * 0                 # atomic numbers
assert 30 * 100 == 3000                                # 30 mA/cm2 x 100 cm2 = 3000 mA = 3 A
assert 36 * 0.5 == 18.0 and 18 * 3 == 54               # 36 cells in series -> 18 V, 3 A, 54 W
assert 100 * 15 // 100 == 15                           # 15 % efficiency
assert 4 * 18 == 72 and 3 * 3 == 9 and 4 * 3 == 12 and 72 * 9 == 648   # Q14 b
assert 2 * 0.5 == 1.0 and 2 * 30 == 60                 # two cells series / parallel
W = [41, 22, 16, 11, 4, 6]; I = [60, 8, 14, 2, 0.3, 15.7]
assert sum(W) == 100 and abs(sum(I) - 100) < 1e-9
assert 7 * 1000 == 7000                                # 7 MW = 7000 kW
E_C = eq(["C", "O2"], ["CO2"]) + " + heat"
E_CO = eq(["2C", "O2"], ["2CO"], note="incomplete combustion – poisonous carbon monoxide")
E_S = eq(["S", "O2"], ["SO2"], note="sulphur in coal → acid rain")
E_N = eq(["N2", "2O2"], ["2NO2"], "high temp.", "acid rain")
E_CH4 = eq(["CH4", "2O2"], ["CO2", "2H2O"]) + " + heat   <i>(natural gas – no sulphur)</i>"

N = Notes("SCIENCE & TECHNOLOGY – II", "Ch5", class_label="10")
N.title("Chapter 5 : Towards Green Energy", "Complete notes for SSC Board  •  with CET / NEET / JEE foundation points")
N.box("key", "Chapter at a glance", ["Energy and its use; electromagnetic induction – generator, turbine",
      "Thermal, nuclear and natural-gas power plants – working, energy conversion, problems",
      "Electricity generation and environment; green energy", "Hydroelectric, wind, solar photovoltaic and solar thermal power plants",
      "Energy share of sources – World and India"])
N.box("remember", "Can you recall? – quick answers", [
    "<b>Energy</b> is the capacity to do work. SI unit: joule (J). Commercial unit of electrical energy: kWh (1 kWh = 3.6 × 10<sup>6</sup> J).",
    "<b>Types of energy:</b> kinetic energy (due to motion) and potential energy (due to position or configuration).",
    "<b>Forms of energy:</b> mechanical, chemical, heat (thermal), light, sound, electrical, magnetic, nuclear energy.",
    "<b>Law of conservation of energy:</b> energy can neither be created nor destroyed; it can only be converted from one form to another. The total energy remains constant."])

# ---------------- 1 ----------------
N.h1("1. Energy and Use of Energy")
N.para("In modern civilisation <b>energy has become a primary need</b> along with food, clothing and shelter. We need energy in different forms – mechanical, chemical, sound, light or heat – for different types of work. "
       "Energy is converted from one form to another by devices. Among all forms, <b>electrical energy</b> is the most convenient because it can be easily transmitted over long distances and converted into any other form.", after=3)
N.h2("Let’s discuss / Make a table – forms of energy and devices")
N.table([["Work / device", "Energy used", "Energy converted into"], ["Electric fan, mixer, washing machine", "Electrical", "Mechanical (kinetic)"],
         ["Electric bulb, LED, tube light", "Electrical", "Light (+ some heat)"], ["Electric iron, heater, geyser", "Electrical", "Heat"],
         ["Loudspeaker, radio, bell", "Electrical", "Sound"], ["Cell / battery (torch, mobile)", "Chemical", "Electrical"],
         ["Gas stove, burning of wood", "Chemical", "Heat and light"], ["Car / motorcycle engine", "Chemical (petrol)", "Mechanical"],
         ["Microphone", "Sound", "Electrical"], ["Solar cell", "Light (solar)", "Electrical"], ["Generator / dynamo", "Mechanical", "Electrical"],
         ["Our body (walking, running)", "Chemical (food)", "Mechanical + heat"]], widths=[6.5, 4.5, 6.0])
N.shade_header()
N.box("ex", "Can you tell?", ["<b>1. Where do we use electrical energy?</b> Lights, fans, TV, refrigerator, computer, mobile charging, water pumps, trains, industries, hospitals, street lights.",
      "<b>2. How is electric energy produced?</b> Mostly by an <b>electric generator</b> based on the principle of <b>electromagnetic induction</b>; a turbine rotates the generator and an energy source drives the turbine. It can also be produced directly from sunlight by <b>solar photovoltaic cells</b> (no generator), and from chemical energy in cells."])

# ---------------- 2 ----------------
N.h1("2. Generation of Electrical Energy")
N.box("def", "Principle of electromagnetic induction (Michael Faraday)", ["Whenever the <b>magnetic field around a conductor changes</b>, a <b>potential difference is generated across the conductor</b>.",
      "The field can be changed in two ways: (i) conductor stationary and magnet rotating; (ii) magnet stationary and conductor moving. In both cases a potential difference (induced emf) is produced.",
      "The machine that produces electricity on this principle is the <b>electric generator</b>."])
N.figure(fig["emi"], 16.5, "Fig. 5.1 Electromagnetic induction and Fig. 5.4 general flow chart of electricity generation")
N.h2("Turbine")
N.para("Large generators are used in commercial power stations. A <b>turbine</b> is used to rotate the magnet in the generator. A turbine has <b>blades</b>; when a flow of liquid or gas is directed on the blades, it rotates because of the <b>kinetic energy of the flow</b>. "
       "The turbine shaft is connected to the generator, so the magnet in the generator rotates and electrical energy is produced (Fig. 5.3).", after=3)
N.figure(fig["turbine"], 8.5, "Fig. 5.2 Steam turbine – high-velocity steam from the nozzle strikes the blades and rotates the wheel")
N.box("key", "Three essentials of a power station", ["<b>Generator</b> – to produce electricity by electromagnetic induction.", "<b>Turbine</b> – to rotate the generator.",
      "<b>Energy source</b> – to drive the turbine (steam from coal / nuclear fuel / sun, hot gas from natural gas, falling water, wind).",
      "Power stations are named after the energy source; <b>the design of the turbine is different</b> in different power stations because the working fluid (steam, hot gas, water, wind), its speed and pressure differ."])

# ---------------- 3 ----------------
N.h1("3. Thermal Power Plant (Coal)")
N.para("In a thermal power plant the turbine is rotated using <b>steam</b>. Water is heated in a <b>boiler</b> using the thermal energy released by <b>burning coal</b>; steam of very high temperature and pressure is produced. "
       "The steam drives the turbine, the turbine rotates the generator and electricity is produced. The used steam is converted back into water in the <b>condenser</b> and re-circulated to the boiler.", after=3)
N.para("<b>Flow chart (Fig. 5.5):</b> Fuel (coal) → Boiler (water → steam) → Steam turbine → Generator → Electrical energy; system for converting steam back to water returns water to the boiler.", after=2)
N.para("<b>Energy transformation (Fig. 5.6):</b> Chemical energy in coal → Thermal energy → Kinetic energy in steam → Kinetic energy in turbine → Electrical energy.", bold=False, after=3)
N.figure(fig["thermal"], 15.5, "Fig. 5.7 Schematic of a thermal power plant")
N.h2("Working of the parts (schematic)")
N.bullets(["<b>Boiler:</b> coal burns in air; water in tubes becomes steam at high temperature and high pressure.",
           "<b>Stack (chimney):</b> very tall tower through which combustion gases are released high into the atmosphere.",
           "<b>Turbine:</b> steam strikes the blades and rotates it; the temperature and pressure of steam decrease after rotating the turbine.",
           "<b>Condenser:</b> takes heat out of the used steam so that it condenses back to water, which is pumped back to the boiler. Water from the cooling tower circulates through the condenser.",
           "<b>Cooling tower:</b> the warm water gives its heat to the atmosphere as vapour and heated air; the cooled water returns to the condenser.",
           "So a thermal power station has <b>two types of towers</b> – the tall, thin <b>stack</b> (chimney) and the wide <b>cooling tower</b>."])
N.box("ex", "Let’s think", ["<b>1. Why is the energy in coal called chemical energy?</b> Energy is stored in the chemical bonds of carbon compounds in coal; it is released only by a chemical reaction (combustion with oxygen): " + E_C + ".",
      "<b>2. Why is steam used to rotate the turbine?</b> Water is cheap and easily available; steam at high temperature and pressure carries a lot of energy and expands with great velocity, giving large kinetic energy to the blades; it can be condensed and reused again and again."])
N.h2("Problems of thermal power plants")
N.numbered(["<b>Air pollution:</b> burning coal emits carbon dioxide, sulphur oxides and nitrogen oxides which are harmful to health.",
            "<b>Soot particles</b> are released which cause serious respiratory problems.",
            "<b>Coal reserves are limited</b>; in future there will be limits on its availability (non-renewable)."])
N.para("<b>Reactions:</b>  " + E_S + ";   " + E_N, after=3)
N.table([["Some major thermal power plants (book)", "State", "Capacity (MW)"], ["Vindhyanagar", "Madhya Pradesh", "4760"], ["Mundra", "Gujarat", "4620"],
         ["Mundra", "Gujarat", "4000"], ["Tamnaar", "Chhattisgarh", "3400"], ["Chandrapur", "Maharashtra", "3340"]], widths=[7.0, 5.0, 5.0])
N.shade_header()

# ---------------- 4 ----------------
N.h1("4. Nuclear Power Plant")
N.para("Here also a <b>steam turbine</b> rotates the generator, but the heat to produce high-temperature, high-pressure steam comes from <b>nuclear fission</b> of nuclei of <b>Uranium or Plutonium</b> in a nuclear reactor.", after=2)
N.para("<b>Flow chart (Fig. 5.8):</b> Nuclear reactor (fuel U / Pu) → Steam generation from water → Steam turbine → Generator → Electrical energy; steam is converted back into water and reused.", after=2)
N.para("<b>Energy transformation (Fig. 5.9):</b> Nuclear energy → Thermal energy → Kinetic energy in steam → Kinetic energy in turbine → Electrical energy.", after=3)
N.h2("How does nuclear fission take place? (Can you tell)")
N.para("When a <b>neutron is bombarded on Uranium-235</b>, it absorbs the neutron and becomes its isotope <b>Uranium-236</b>. U-236 is extremely unstable and splits into <b>Barium and Krypton</b>, releasing <b>three neutrons</b> and about <b>200 MeV</b> energy. "
       "These three neutrons cause fission of three more U-235 nuclei, releasing more neutrons and energy. This self-sustaining process is called the <b>chain reaction</b>. In a nuclear power plant the chain reaction is <b>controlled</b> (using control rods) so that heat is released at a steady rate.", after=2)
N.eqn(r"$^{235}_{92}\mathrm{U} + ^{1}_{0}\mathrm{n} \rightarrow ^{236}_{92}\mathrm{U} \rightarrow ^{141}_{56}\mathrm{Ba} + ^{92}_{36}\mathrm{Kr} + 3\,^{1}_{0}\mathrm{n} + 200\ \mathrm{MeV}$")
N.box("deriv", "Check the nuclear equation (conservation)", ["Mass number: 235 + 1 = 236 = 141 + 92 + 3 × 1 ✔", "Atomic number: 92 + 0 = 92 = 56 + 36 + 3 × 0 ✔",
      "The small loss of mass appears as energy, E = mc<sup>2</sup> (Einstein) – about 200 MeV per fission."])
N.figure(fig["fission"], 15.0, "Fig. 5.10 Nuclear fission and chain reaction")
N.figure(fig["nuclear"], 15.5, "Fig. 5.11 Schematic of a nuclear power plant")
N.para("<b>Advantages:</b> no fossil fuel is burnt, so <b>no air pollution</b>; a small amount of fuel gives huge energy; if sufficient nuclear fuel is available it is a good source of electricity.", after=2)
N.h2("Problems of nuclear power plants")
N.numbered(["Products of fission are also <b>radioactive</b> and emit harmful radiations; they are called <b>nuclear waste</b>. Safe disposal of nuclear waste is a big challenge.",
            "An <b>accident</b> in a nuclear power plant can be very fatal because harmful radiations may be released."])
N.table([["Compare", "Thermal power plant", "Nuclear power plant"], ["Similarities", "Steam turbine, generator, condenser, cooling tower, pumps", "Same – both are steam-based"],
         ["Source of heat", "Combustion of coal in boiler", "Fission of U-235 / Pu in reactor"], ["Fuel needed", "Very large amount", "Very small amount"],
         ["Stack (chimney)", "Present – flue gases", "Absent – no combustion"], ["Pollution", "CO<sub>2</sub>, SO<sub>2</sub>, NO<sub>x</sub>, soot", "No air pollution; radioactive waste"],
         ["Special parts", "Boiler, stack", "Reactor with control rods, steam generator"], ["Main risk", "Air pollution, fuel depletion", "Radiation leak, waste disposal"]], widths=[3.5, 6.75, 6.75])
N.shade_header()
N.table([["Internet is my friend – nuclear plants", "State", "Capacity (approx.)"], ["Kudankulam", "Tamil Nadu", "about 2000 MW (more units under construction)"],
         ["Tarapur", "Maharashtra", "about 1400 MW"], ["Rawatbhata (Ravatbhata)", "Rajasthan", "about 1180 MW (new units being added)"], ["Kaiga", "Karnataka", "about 880 MW"]], widths=[6.0, 4.0, 7.0])
N.shade_header()

# ---------------- 5 ----------------
N.h1("5. Natural Gas Power Plant")
N.para("The turbine is run by <b>gas at very high temperature and pressure</b> produced by <b>combustion of natural gas</b>. There are three main sections: "
       "(1) a <b>compressor</b> introduces pressurised air into the combustion chamber; (2) natural gas burns in air in the <b>combustion chamber</b>; (3) the hot high-pressure gas runs the <b>gas turbine</b>, which drives the generator.", after=3)
N.figure(fig["gas"], 15.5, "Fig. 5.12 / 5.14 Natural-gas power plant")
N.para("<b>Energy transformation (Fig. 5.13):</b> Chemical energy in natural gas → Kinetic energy of hot gases from combustion → Kinetic energy in turbine → Electrical energy.", after=2)
N.para("<b>Reaction:</b> " + E_CH4, after=2)
N.box("key", "Why natural gas is better than coal", ["<b>Efficiency</b> of a natural gas plant is <b>higher</b> than a coal-based plant.",
      "Natural gas <b>does not contain sulphur</b>, so its burning causes <b>less pollution</b> (no SO<sub>2</sub>, very little soot).", "No steam, boiler or condenser is needed – the gas itself drives the turbine."])
N.table([["Some natural gas plants (book)", "State", "Capacity (MW)"], ["Samarlakota", "Andhra Pradesh", "2620"], ["Anjanvel", "Maharashtra", "2220"],
         ["Bawana", "Delhi", "1500"], ["Kondapalli", "Andhra Pradesh", "1466"]], widths=[7.0, 5.0, 5.0])
N.shade_header()
N.box("remember", "Always remember", ["Though use of energy is unavoidable in our day-to-day life, it is necessary to use it <b>carefully and only in the required amount</b>."])

# ---------------- 6 ----------------
N.h1("6. Electric Energy Generation and Environment")
N.para("Electricity generation based on fossil fuels (coal, natural gas) and nuclear fuels (uranium, plutonium) is <b>not environment friendly</b> – it leads to environmental degradation:", after=2)
N.numbered(["<b>Air pollution:</b> burning fossil fuels emits gases and soot. Incomplete combustion forms <b>carbon monoxide</b> (harmful to health): " + E_CO + ". "
            "Increase of <b>CO<sub>2</sub></b> causes <b>global warming</b>. <b>Nitrogen dioxide</b> from burning coal, diesel, petrol leads to <b>acid rain</b>. Soot causes respiratory problems like <b>asthma</b>.",
            "<b>Limited reserves:</b> fossil fuels (coal, crude oil, natural gas – LPG, CNG) took <b>millions of years</b> to form. At the present rate of use, world coal reserves will last about <b>200 years</b> and natural gas about <b>200–300 years</b>.",
            "<b>Nuclear energy:</b> problems of nuclear-waste disposal and possibility of disaster due to accidents."])
N.box("def", "Green energy", ["Electricity generated from <b>water reservoirs, wind, sunlight, biofuels</b>, etc. avoids the above problems. These sources are <b>never-ending (perpetual)</b> and do not cause pollution; hence they are environment-friendly.",
      "Energy produced from such environment-friendly sources is called <b>green energy</b>. The world is now heading towards green energy."])
N.table([["Conventional sources", "Non-conventional (alternative / renewable) sources"], ["Used for a long time on a large scale", "Used recently; technology still developing"],
         ["Mostly non-renewable – coal, petroleum, natural gas, nuclear fuel (+ hydro is conventional but renewable)", "Renewable – solar, wind, biofuel, tidal, geothermal"],
         ["Cause pollution (except hydro)", "Clean, little or no pollution – green energy"], ["Reserves limited – will be exhausted", "Inexhaustible / perpetual"],
         ["Large, centralised plants", "Can be small and local (rooftop solar, home wind turbine)"]], widths=[8.5, 8.5])
N.shade_header()

# ---------------- 7 ----------------
N.h1("7. Hydroelectric Power Plant")
N.para("The kinetic energy of flowing water or the <b>potential energy of water in a reservoir</b> is a conventional source of energy. In a hydroelectric plant, the potential energy of water stored in a <b>dam</b> is converted into kinetic energy; "
       "water enters through <b>sluice gates</b> and fast-flowing water is brought through the <b>penstock</b> to the <b>turbine at the bottom</b> of the dam. The turbine drives the generator to produce electricity.", after=2)
N.para("<b>Stages (Fig. 5.15):</b> Water reservoir with potential energy → Water turbine → Generator → Electrical energy.", after=1)
N.para("<b>Energy transformation (Fig. 5.16):</b> Potential energy in water → Kinetic energy in flowing water → Kinetic energy in turbine → Electrical energy.", after=3)
N.figure(fig["hydro"], 15.5, "Fig. 5.17 Schematic of a hydroelectric power plant – water is taken from about the middle height (point B)")
N.box("ex", "Use your brain power – points A, B, C", [
    "<b>1. Point B:</b> only the water <b>above point B</b> (above the inlet of the penstock) can flow out; so the potential energy of the water lying between the water surface and point B (with the head from there to the turbine) is converted into kinetic energy. Water below B stays in the dam.",
    "<b>2. Channel starting at A (top):</b> water flows only while the level is above A; very little water can be used, and in the dry season the level falls below A – <b>generation stops / becomes very small and irregular</b>.",
    "<b>3. Channel starting at C (bottom):</b> almost all water could be drained; the reservoir would empty fast, silt and mud at the bottom would enter and damage the turbine, and the storage for later use would be lost – <b>generation cannot be continuous</b>. Hence the inlet is kept at the middle (B)."])
N.table([["Advantages of hydroelectricity", "Problems of hydroelectric plants"],
         ["No fuel is burnt – no pollution from combustion.", "Back-water of the dam may submerge villages / towns → rehabilitation problem of displaced people."],
         ["If enough water is stored, electricity can be generated as and when needed.", "Forests and fertile land get submerged."],
         ["Reservoir is replenished every rainy season → uninterrupted generation; renewable.", "Obstruction of river flow affects living organisms in the river."]], widths=[8.5, 8.5])
N.shade_header()
N.box("ex", "Your opinion – is hydroelectricity environment friendly? (Q13)", ["It causes <b>no air pollution</b> and uses a renewable source, so in that sense it is green. But large dams cause forced migration of large communities, submerge forests and fertile land and harm river life. "
      "So <b>small and medium projects with proper rehabilitation and environmental planning are environment friendly</b>; very large dams are a matter of debate."])
N.table([["Major hydroelectric plants (book)", "State", "Capacity (MW)"], ["Tehri (Tehari)", "Uttarakhand", "2400"], ["Koyna (Koyana)", "Maharashtra", "1960"],
         ["Srisailam (Srishailam)", "Andhra Pradesh", "1670"], ["Nathpa Jhakri", "Himachal Pradesh", "1500"]], widths=[7.0, 5.0, 5.0])
N.shade_header()
N.box("act", "Find out – What is lake tapping?", ["<b>Lake tapping</b> is a technique of drawing water from a lake / reservoir by blasting a tunnel through the rock from below, so that an opening is made into the <b>bottom of the lake</b> without emptying it or building a new intake above the water.",
      "Why: to use water lying <b>below the existing outlet</b> for power generation / irrigation, to increase capacity of a hydroelectric project and to get continuous supply even when the level falls. Example: lake tapping at the <b>Koyna dam</b> (Maharashtra) for the Koyna hydroelectric project – one of the first in Asia."])

# ---------------- 8 ----------------
N.h1("8. Wind Energy")
N.para("The kinetic energy of wind has long been used to lift water and run flour mills. The machine that converts kinetic energy of wind into electrical energy is the <b>wind turbine</b>. "
       "Wind strikes the blades and they rotate; the axle (shaft) of the turbine is connected to the generator through a <b>gear box</b>, whose function is to <b>increase the rotations per unit time (rpm)</b>. The generator then produces electricity.", after=2)
N.para("<b>Stages (Fig. 5.19):</b> Wind with required velocity → Wind turbine with large fins → Gear box → Generator → Electrical energy.", after=1)
N.para("<b>Energy transformation (Fig. 5.21):</b> Kinetic energy in wind → Kinetic energy in turbine → Electrical energy.", after=3)
N.figure(fig["wind"], 10.0, "Fig. 5.20 Schematic of a wind mill (wind turbine)")
N.table([["Wind turbine (Fig. 5.22)", "Blade length", "Capacity"], ["Home wind turbine", "1.5 m", "2 kW"], ["Wind farm", "50 m", "2000 kW"], ["Offshore wind turbine", "100 m", "6000–7000 kW"]], widths=[7.0, 5.0, 5.0])
N.shade_header()
N.bullets(["Wind turbines from <b>less than 1 kW to about 7 MW (7000 kW)</b> are available; the capacity is selected according to wind velocity at the site, which depends on geographical factors.",
           "Wind velocity is usually high on <b>sea shores</b> – suitable for wind turbines.", "Wind energy is a <b>clean</b> source, but the required wind velocity is <b>not available everywhere</b>, so its use is limited.",
           "Major wind-power areas in India (Get information): Tamil Nadu (Muppandal), Gujarat (Kutch), Maharashtra (Satara – Chalkewadi, Vankusawade), Rajasthan (Jaisalmer), Karnataka."])

# ---------------- 9 ----------------
N.h1("9. Electric Energy from Solar Energy")
N.para("Sunlight can give electricity in <b>two ways</b>: (1) directly, <b>without a generator and without electromagnetic induction</b>, by <b>solar photovoltaic cells</b>; (2) solar radiation is first converted into <b>thermal energy</b> which drives a turbine-generator (<b>solar thermal plant</b>).", after=3)
N.h2("9.1 Solar photovoltaic (PV) cell")
N.box("def", "Solar photovoltaic effect", ["Direct conversion of solar radiation energy into electrical energy by a solar cell is the <b>photovoltaic effect</b>. Energy in sunlight → (photovoltaic effect) → <b>DC</b> electric power.",
      "Solar cells are made of a <b>semiconductor</b> (e.g. <b>silicon</b>).", "A silicon cell of <b>1 cm<sup>2</sup></b> gives about <b>30 mA</b> current and about <b>0.5 V</b>. The <b>potential difference of a solar cell is independent of its area</b>; the current is proportional to area."])
N.example("What current and voltage does a 100 cm<sup>2</sup> silicon solar cell give?", ["Current = 30 mA/cm<sup>2</sup> × 100 cm<sup>2</sup> = 3000 mA = <b>3 A</b>", "Voltage does not depend on area = <b>0.5 V</b>"], "3 A at 0.5 V (power = 1.5 W)")
N.figure(fig["solarcells"], 15.5, "Fig. 5.23 / 5.24 Solar cells in series and in parallel")
N.table([["", "Series connection", "Parallel connection"], ["Potential difference", "Added: V = V<sub>1</sub> + V<sub>2</sub>", "Same: V = V<sub>1</sub> = V<sub>2</sub>"],
         ["Current", "Same: I = I<sub>1</sub> = I<sub>2</sub>", "Added: I = I<sub>1</sub> + I<sub>2</sub>"], ["Two cells (0.5 V, 30 mA)", "1.0 V, 30 mA", "0.5 V, 60 mA"], ["Used to", "increase voltage", "increase current"]], widths=[5.0, 6.0, 6.0])
N.shade_header()
N.example("A solar panel has 36 cells, each 100 cm<sup>2</sup>, in series. Find its output. If it receives 100 W of solar power at 15% efficiency, what is the electrical output?",
          ["Series: V = 36 × 0.5 V = 18 V; current = current of one cell = 3 A; P = VI = 18 × 3 = 54 W (maximum rating).", "Efficiency 15% → output = 15/100 × 100 W = 15 W."], "18 V, 3 A;  15 W from 100 W")
N.box("key", "Cell → module → string → array (Fig. 5.26)", ["<b>Solar cell</b> – basic unit.  <b>Solar panel (module)</b> – many cells in series (and parallel).",
      "<b>Solar string</b> – many panels connected in <b>series</b>.  <b>Solar array</b> – many strings connected in <b>parallel</b>.",
      "So any required power can be obtained – from <b>mW (solar calculator) to MW (solar power station)</b>."])
N.figure(fig["array72"], 14.0, "Exercise Q14 (b) – 72 V and 9 A from 18 V, 3 A panels (battery symbol = one panel)")
N.example("Q14 (b): Using panels of 18 V, 3 A, obtain 72 V and 9 A.", ["Panels in series per string = 72 V ÷ 18 V = <b>4</b> → each string gives 72 V, 3 A.",
          "Strings in parallel = 9 A ÷ 3 A = <b>3</b> → array gives 72 V, 9 A.", "Total panels = 4 × 3 = 12; power = 72 × 9 = 648 W."], "4 panels in series × 3 strings in parallel = 12 panels")
N.h2("DC, battery and inverter")
N.bullets(["Solar cells give <b>DC</b>. DC appliances (e.g. <b>LED lights</b>) can use it directly.", "Electricity is available <b>only in sunlight</b> (day-time), so energy is stored in <b>batteries</b> for later use.",
           "Most domestic and industrial equipment runs on <b>AC</b>, so DC is converted to AC by an electronic device called the <b>inverter</b> (Fig. 5.27)."])
N.figure(fig["pvstation"], 16.5, "Fig. 5.28 Solar photovoltaic power station – array → inverter → transformer → power grid")
N.para("In a PV station the DC from many panels is converted into AC by inverters; a <b>transformer</b> changes the voltage and current levels and the power is fed to the distribution network (grid). "
       "<b>No fuel combustion – no air pollution</b>; but generation is possible <b>only during the day</b>. Major PV plants in India (Find out): Bhadla (Rajasthan), Pavagada (Karnataka), Kurnool (Andhra Pradesh), Rewa (Madhya Pradesh), Kamuthi (Tamil Nadu).", after=3)
N.h2("9.2 Solar thermal power plant")
N.para("Many <b>reflectors (concentrators)</b> reflect and concentrate solar radiation on an <b>absorber</b>, where solar energy is converted into <b>heat</b>. This heat produces steam that drives the turbine and generator (rest is like a thermal plant – condenser, pump, cooling tower).", after=2)
N.para("<b>Stages (Fig. 5.29):</b> Concentrators for collecting sunlight → Absorber for absorbing concentrated sunlight → Steam turbine → Electric generator → Electrical energy.", after=3)
N.figure(fig["solarthermal"], 15.5, "Fig. 5.30 Schematic of a solar thermal power plant (Exercise Q12)")
N.table([["Thermal (coal) power plant", "Solar thermal power plant"], ["Heat from burning coal", "Heat from concentrated sunlight"], ["Boiler + stack; fuel needed continuously", "Reflectors + absorber; no fuel"],
         ["Pollutes air – CO<sub>2</sub>, SO<sub>2</sub>, soot", "No pollution – green energy"], ["Works day and night", "Works only in sunlight (unless heat is stored)"], ["Coal is non-renewable", "Sun is renewable"]], widths=[8.5, 8.5])
N.shade_header()
N.h2("Energy sources used for electricity – World vs India (Do you know?)")
N.figure(fig["share"], 13.5, "Share of energy sources in electricity generation (book data)")
N.table([["Source", "World (%)", "India (%)"]] + [[s, str(w), str(i)] for s, w, i in zip(["Coal", "Natural gas", "Hydroelectric", "Nuclear", "Petroleum", "Renewable (wind, solar etc.)"], W, I)] + [["Total", "100", "100"]], widths=[7.0, 5.0, 5.0])
N.shade_header()
N.para("India depends mostly on <b>coal (60%)</b> – hence the maximum energy generation in India is <b>thermal</b>; India’s share of renewable energy (15.7%) is higher than the world average (6%).", after=3)

# ---------------- energy chain summary ----------------
N.h1("10. All Energy Transformations – One Table")
N.table([["Power plant", "Step-by-step energy conversion", "Steps"],
         ["Thermal (coal)", "Chemical → Thermal → KE of steam → KE of turbine → Electrical", "4"],
         ["Nuclear", "Nuclear → Thermal → KE of steam → KE of turbine → Electrical", "4"],
         ["Natural gas", "Chemical → KE of hot gases → KE of turbine → Electrical", "3"],
         ["Solar thermal", "Solar (light) → Thermal → KE of steam → KE of turbine → Electrical", "4"],
         ["Hydroelectric", "PE of water → KE of flowing water → KE of turbine → Electrical", "3"],
         ["Wind", "KE of wind → KE of turbine → Electrical", "2"],
         ["Solar photovoltaic", "Solar (light) → Electrical (DC) – directly", "1"]], widths=[3.8, 11.0, 2.2])
N.shade_header()
N.box("board", "Remember", ["<b>Maximum</b> conversion steps: thermal, nuclear and solar thermal plants (4 steps). <b>Minimum</b>: solar photovoltaic (1 step), then wind (2).",
      "Plants using <b>thermal energy</b>: coal thermal, nuclear, natural gas (hot gases), solar thermal. All except solar PV use a <b>generator (EMI)</b>."])

# ---------------- exercise ----------------
N.h1("Textbook Exercise – Answer Points")
N.h2("Q1. Remake the table (matching)")
N.table([["I (source)", "II (energy)", "III (plant)"], ["Coal", "Thermal energy", "Thermal power plant"], ["Uranium", "Nuclear energy", "Nuclear power plant"],
         ["Water reservoir", "Potential energy", "Hydroelectric plant"], ["Wind", "Kinetic energy", "Wind electricity plant"]], widths=[5.5, 5.5, 6.0])
N.shade_header()
N.h2("Q2–Q4")
N.bullets(["<b>Q2.</b> Fuel in thermal power plant: <b>coal</b>. Problems: air pollution by CO<sub>2</sub>, SO<sub>2</sub>, NO<sub>x</sub>; soot causing respiratory diseases; global warming and acid rain; limited coal reserves.",
           "<b>Q3.</b> Other plants using thermal energy: <b>nuclear</b> (heat from fission of U-235 / Pu), <b>natural gas</b> (heat from combustion of natural gas – hot gases run the turbine), <b>solar thermal</b> (heat from concentrated sunlight on absorber).",
           "<b>Q4.</b> Maximum steps: thermal / nuclear / solar thermal plants (chemical or nuclear or solar → thermal → KE steam → KE turbine → electrical). Minimum: <b>solar photovoltaic</b> (light → electrical directly)."], sym="▪")
N.h2("Q5. Crossword answers")
N.table([["Clue", "Answer"], ["a. Maximum energy generation in India is done using …. energy", "THERMAL (coal – 60%)"], ["b. …. energy is a renewable source", "SOLAR (or WIND)"],
         ["c. Solar energy can be called …. energy", "GREEN"], ["d. …. energy of wind is used in wind mills", "KINETIC"], ["e. …. energy of water in dams is used for electricity", "POTENTIAL"]], widths=[11.5, 5.5])
N.shade_header()
N.h2("Q6–Q9")
N.bullets(["<b>Q6 (a)</b> Conventional vs non-conventional sources – see table in Section 6.  <b>(b)</b> Thermal vs solar thermal generation – see table in Section 9.2.",
           "<b>Q7. Green energy:</b> energy obtained from sources that are perpetual and cause no pollution – hydro, wind, solar, biofuel. Example: solar energy – no fuel, no smoke, inexhaustible.",
           "<b>Q8 (a)</b> Fossil-fuel energy is not green: burning gives CO<sub>2</sub> (global warming), CO, SO<sub>2</sub>, NO<sub>2</sub> (acid rain), soot (asthma); reserves are limited and took millions of years to form.",
           "<b>Q8 (b)</b> Saving energy is the need of the hour: fossil fuels will last only ~200–300 years, generation causes pollution, demand is rising; ‘energy saved is energy generated’ – switch off lights/fans, use LEDs, star-rated appliances, public transport.",
           "<b>Q9 (a)</b> Required energy from panels: connect panels in series to increase voltage (string) and strings in parallel to increase current (array) – see Q14(b).",
           "<b>Q9 (b)</b> Advantages of solar energy: renewable, free, no pollution, no fuel, low maintenance, usable from mW to MW, useful in remote areas. Limitations: only in day-time and clear weather; needs batteries; DC needs inverter; low efficiency (~15%); large area needed; high initial cost."], sym="▪")
N.h2("Q10. Step-by-step energy conversion with diagram")
N.para("Write the energy chains from Section 10 and draw: (a) Fig. 5.7 thermal, (b) Fig. 5.11 nuclear, (c) Fig. 5.30 solar thermal, (d) Fig. 5.17 hydroelectric.", after=3)
N.h2("Q11. Give scientific reasons")
N.bullets(["<b>(a) Turbine construction differs:</b> the working fluid differs – steam (thermal, nuclear, solar thermal), hot combustion gases (natural gas), water (hydro), wind; their speed, pressure, temperature and density differ, so blade shape, size and material must be designed for each.",
           "<b>(b) Fission must be controlled:</b> each fission releases 3 neutrons which cause more fissions; an uncontrolled chain reaction releases enormous energy instantly (like an atom bomb) and can cause explosion and radiation leak. So control rods absorb extra neutrons and keep the rate steady.",
           "<b>(c) Hydro, solar and wind are renewable:</b> water is replenished every rainy season by the water cycle, sunlight and wind are available continuously from nature – these sources never get exhausted.",
           "<b>(d) mW to MW using solar PV:</b> each cell gives fixed small power; by connecting the required number of cells and panels in series and parallel, any voltage and current can be obtained – from a calculator (mW) to a power station (MW)."], sym="▪")
N.h2("Q12–Q15")
N.bullets(["<b>Q12.</b> Draw the solar thermal schematic (Fig. 5.30 above).", "<b>Q13.</b> Opinion on hydroelectric plants – see box in Section 7.",
           "<b>Q14 (a)</b> Solar thermal energy chain: Solar energy → (reflectors, absorber) thermal energy → KE of steam → KE of turbine → electrical energy.  <b>(b)</b> 72 V, 9 A array – see Section 9.1.",
           "<b>Q15. Short note – Electrical energy generation and environment:</b> write the three points of Section 6 (air pollution & global warming, limited fossil reserves, nuclear hazards) and conclude that the world is moving to green energy – hydro, wind, solar, biofuel."], sym="▪")
N.box("act", "Projects", ["1. Solar devices: <b>solar light</b> (PV cell + battery + LED), <b>solar water heater</b> (black-painted collector tubes absorb heat; hot water rises to an insulated tank – thermosiphon), <b>solar cooker</b> (box type: black inner box, glass lid for greenhouse effect, plane mirror reflector).",
      "2. Visit a nearby power plant (e.g. Chandrapur / Koradi thermal, Koyna hydro, Tarapur nuclear, Chalkewadi wind farm) and note its source, capacity and energy chain."])

# ---------------- revision ----------------
N.h1("Quick Revision – One-line Answers")
N.table([["Question", "Answer"], ["Principle of generator", "Electromagnetic induction (Michael Faraday)"], ["Device to rotate generator", "Turbine"],
         ["Function of gear box in wind mill", "Increase rotations per unit time"], ["Material of solar cell", "Semiconductor – silicon"], ["1 cm<sup>2</sup> silicon cell gives", "≈ 30 mA, 0.5 V"],
         ["Efficiency of a good solar cell", "About 15%"], ["Device converting DC to AC", "Inverter"], ["Energy per U-235 fission", "≈ 200 MeV"], ["Products of U-236 fission (book)", "Barium + Krypton + 3 neutrons"],
         ["Gas causing acid rain", "NO<sub>2</sub> (and SO<sub>2</sub>)"], ["Coal / natural-gas reserves will last", "≈ 200 years / 200–300 years"], ["Largest share in India’s electricity", "Coal – 60%"],
         ["Largest hydro plant in table", "Tehri, Uttarakhand – 2400 MW"], ["Largest wind turbine capacity available", "About 7 MW"]], widths=[8.5, 8.5])
N.shade_header()
N.box("board", "Board exam tips", ["Diagrams asked often: thermal, nuclear, hydroelectric, solar thermal plants, wind mill, solar cell series/parallel, cell → array. Label at least 6 parts.",
      "Energy-transformation flow charts carry easy marks – write all steps with arrows.", "Practise the numerical: cells/panels in series and parallel (Q14 b type) and 30 mA/cm<sup>2</sup> calculation.",
      "For ‘differences’ give at least 4 points in a table."])
N.box("exam", "NEET / CET / JEE corner", ["Faraday’s law: induced emf e = −dΦ/dt; AC generator: e = NBAω sin ωt. Lenz’s law gives the minus sign.",
      "Mass defect: ΔE = Δm c<sup>2</sup>; 1 u ≈ 931.5 MeV. Moderator (heavy water / graphite) slows neutrons; control rods (cadmium / boron) absorb neutrons; coolant removes heat.",
      "Multiplication factor k = 1 – controlled (critical) chain reaction in a reactor; k > 1 – uncontrolled (bomb).",
      "Solar cell is a p-n junction working without external bias; its V–I curve lies in the fourth quadrant. Efficiency = electrical output ÷ incident solar power."])

N.h1("Practice MCQs (Board + CET / NEET)")
N.n = 0
N.mcqs([("Most power plants work on the principle of", ["photovoltaic effect", "electromagnetic induction", "nuclear fusion", "photoelectric effect"], "b"),
        ("The function of a gear box in a wind turbine is to", ["reduce speed", "increase rotations per unit time", "store energy", "convert DC to AC"], "b"),
        ("Energy conversion in a thermal plant begins with", ["nuclear energy", "potential energy", "chemical energy in coal", "kinetic energy of wind"], "c"),
        ("U-236 splits into", ["Ba and Kr", "Sr and Xe", "Pb and He", "Th and He"], "a"),
        ("Energy released per fission of U-235 is about", ["2 MeV", "20 MeV", "200 MeV", "2000 MeV"], "c"),
        ("Natural gas causes less pollution than coal because it does not contain", ["carbon", "hydrogen", "sulphur", "oxygen"], "c"),
        ("In a hydroelectric plant the water is taken to the turbine from", ["the top of the dam", "about the middle of the dam height", "the bottom of the dam", "the river below"], "b"),
        ("A 100 cm<sup>2</sup> silicon solar cell gives a current of about", ["30 mA", "0.3 A", "3 A", "30 A"], "c"),
        ("Two cells of 0.5 V, 30 mA in parallel give", ["1 V, 30 mA", "0.5 V, 60 mA", "1 V, 60 mA", "0.5 V, 30 mA"], "b"),
        ("Solar panels in series form a", ["cell", "module", "string", "array"], "c"),
        ("Device that converts DC into AC is", ["transformer", "inverter", "generator", "rectifier"], "b"),
        ("Minimum number of energy conversion steps occurs in", ["thermal plant", "nuclear plant", "solar photovoltaic", "hydroelectric plant"], "c"),
        ("The largest share of electricity generation in India is from", ["hydro", "coal", "nuclear", "renewable"], "b"),
        ("Number of 18 V, 3 A panels needed for 72 V, 9 A", ["4", "7", "9", "12"], "d")])
N.answer_key()
N.coverage(["primary need", "electromagnetic induction", "Michael Faraday", "potential difference", "generator", "Turbine", "blades", "boiler", "condenser", "cooling tower", "Stack",
    "Chemical energy in coal", "Kinetic energy in steam", "sulphur", "soot", "Vindhyanagar", "Mundra", "Tamnaar", "Chandrapur", "4760", "3340", "Uranium", "Plutonium",
    "Uranium-236", "Barium", "Krypton", "three neutrons", "200 MeV", "chain reaction", "control rods", "nuclear waste", "accident", "Kudankulam", "Tarapur", "Rawatbhata", "Kaiga",
    "compressor", "combustion chamber", "gas turbine", "Efficiency", "Samarlakota", "Anjanvel", "Bawana", "Kondapalli", "carbon monoxide", "global warming", "acid rain", "asthma",
    "200 years", "200–300 years", "green energy", "perpetual", "biofuel", "penstock", "sluice", "Point B", "rehabilitation", "Tehri", "Koyna", "Srisailam", "Nathpa Jhakri", "lake tapping",
    "wind turbine", "gear box", "7 MW", "1.5 m", "100 m", "sea shores", "photovoltaic effect", "semiconductor", "silicon", "30 mA", "0.5 V", "independent of its area", "series", "parallel",
    "36", "18 V", "15%", "string", "array", "mW", "MW", "DC", "inverter", "batteries", "LED", "transformer", "day-time", "reflectors", "absorber", "solar thermal",
    "41", "60", "15.7", "Conventional", "Non-conventional", "Saving energy", "solar cooker", "solar water heater", "72 V", "9 A"])
out = os.path.join(ROOT, "NOTES", "S2_Ch05_Towards_Green_Energy", "S2_Ch05_Towards_Green_Energy_Notes.docx")
print(N.save(out, "Towards Green Energy – Notes"))
