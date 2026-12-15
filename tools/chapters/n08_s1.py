"""Gurukul NOTES – Std 10 Science & Technology Part 1, Ch 8 Metallurgy (Board + CET/NEET/JEE foundation).
Every equation goes through nf.eq(), which asserts atom (and charge) balance."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
from nf import eq, rich as r
import n08_s1_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
D = "Δ"

N = Notes("SCIENCE & TECHNOLOGY – I", "Ch8", class_label="10")
N.title("Chapter 8 : Metallurgy", "Complete notes for SSC Board  •  with CET / NEET / JEE foundation points")
N.box("key", "Chapter at a glance", ["Physical and chemical properties of metals and nonmetals", "Reactivity series of metals  •  Ionic compounds",
      "Metallurgy: concentration of ores → extraction → refining", "Extraction of aluminium (Bayer’s / Hall’s process, electrolysis)",
      "Corrosion and its prevention  •  Alloys"])

# ---------------- 1 ----------------
N.h1("1. Physical Properties of Metals and Nonmetals")
N.table([["Property", "Metals", "Nonmetals"],
         ["State", "Solids (<b>Hg, Ga</b> are liquids at room temp.)", "Solids or gases (<b>bromine</b> is liquid)"],
         ["Lustre", "Lustrous (lustre fades in air and moisture)", "Non-lustrous (<b>iodine</b> crystals are shiny)"],
         ["Hardness", "Hard (<b>Li, Na, K</b> are soft – cut with knife)", "Not hard (<b>diamond</b> – hardest natural substance)"],
         ["Malleability & ductility", "Malleable and ductile", "Brittle"],
         ["Conductivity", "Good conductors of heat and electricity", "Bad conductors (<b>graphite</b> conducts electricity)"],
         ["M.P. and B.P.", "High (<b>W</b> highest, 3422 °C; Na, K, Hg, Ga low)", "Low"],
         ["Sonority", "Sonorous – produce sound when struck", "Not sonorous"]], widths=[3.6, 6.8, 6.6])
N.shade_header()
N.box("remember", "Exceptions to remember", ["Liquid metals: mercury, gallium  •  Liquid nonmetal: bromine.",
      "Diamond: bad conductor of electricity but <b>good conductor of heat</b>.",
      "Good conductors of heat are usually good conductors of electricity."])

# ---------------- 2 ----------------
N.h1("2. Chemical Properties of Metals")
N.para("Metals lose electrons easily and form positive ions (cations); hence metals are called <b>electropositive elements</b>.", after=3)
N.h2("(a) Reaction with oxygen → metal oxides (basic)")
N.bullets([eq(["4Na", "O2"], ["2Na2O"]) + "   (Na catches fire in air → stored in <b>kerosene</b>)",
           eq(["Na2O", "H2O"], ["2NaOH"]) + "   (soluble oxide + water → alkali)",
           eq(["2Mg", "O2"], ["2MgO"]) + ";   " + eq(["MgO", "H2O"], ["Mg(OH)2"])])
N.h2("(b) Reaction with water")
N.bullets(["Na and K react <b>rapidly and vigorously</b> with cold water: " + eq(["2Na", "2H2O"], ["2NaOH", "H2"]) + " + heat;  " + eq(["2K", "2H2O"], ["2KOH", "H2"]) + " + heat",
           "Ca reacts slowly; H<sub>2</sub> bubbles stick to it, so <b>calcium floats</b>: " + eq(["Ca", "2H2O"], ["Ca(OH)2", "H2"]),
           "Al, Fe, Zn do not react with cold or hot water but react with <b>steam</b>:",
           eq(["2Al", "3H2O"], ["Al2O3", "3H2"]) + ";   " + eq(["3Fe", "4H2O"], ["Fe3O4", "4H2"]) + ";   " + eq(["Zn", "H2O"], ["ZnO", "H2"]),
           "Gold, silver and copper do not react with water."])
N.h2("(c) Reaction with dilute acids (HCl, H<sub>2</sub>SO<sub>4</sub>) → salt + H<sub>2</sub>")
N.para("Order of reactivity: <b>Mg > Al > Zn > Fe</b>", after=2)
N.bullets([eq(["Mg", "2HCl"], ["MgCl2", "H2"]), eq(["2Al", "6HCl"], ["2AlCl3", "3H2"]), eq(["Fe", "2HCl"], ["FeCl2", "H2"]), eq(["Zn", "2HCl"], ["ZnCl2", "H2"])])
N.h2("(d) Reaction with nitric acid → nitrate + oxides of nitrogen")
N.bullets([eq(["Cu", "4HNO3"], ["Cu(NO3)2", "2NO2", "2H2O"], note="concentrated HNO<sub>3</sub>"),
           eq(["3Cu", "8HNO3"], ["3Cu(NO3)2", "2NO", "4H2O"], note="dilute HNO<sub>3</sub>")])
N.box("def", "Aqua regia (“royal water”)", "Freshly prepared mixture of <b>conc. HCl and conc. HNO<sub>3</sub> in the ratio 3 : 1</b>. Highly corrosive, fuming liquid; dissolves noble metals <b>gold and platinum</b>.")
N.h2("(e) Displacement reaction with salt solutions")
N.para("A more reactive metal displaces a less reactive metal from the solution of its salt.  Metal A + salt of B → salt of A + metal B (if A is more reactive).", after=2)
N.bullets([eq(["Fe", "CuSO4"], ["FeSO4", "Cu"]) + "  – blue solution turns pale green; brown Cu coats the iron nail.",
           "Copper wire in FeSO<sub>4</sub> solution – <b>no reaction</b> (Cu is less reactive than Fe).",
           eq(["Cu", "2AgNO3"], ["Cu(NO3)2", "2Ag"]) + "  – a silver glitter appears on a copper coin."])
N.box("board", "Textbook corrections (equations balanced here)", ["Calcium with water: " + eq(["Ca", "2H2O"], ["Ca(OH)2", "H2"]) + " (one Ca, not two).",
      "Zinc with acid needs 2HCl; copper with dilute HNO<sub>3</sub> gives <b>3</b>Cu(NO<sub>3</sub>)<sub>2</sub>."])

# ---------------- 3 ----------------
N.h1("3. Reactivity Series of Metals")
N.para("The arrangement of metals in decreasing order of reactivity, found from displacement reactions, is called the <b>reactivity series</b>.", after=3, keep=True)
N.figure(fig["reactivity"], 12.5, "Reactivity series of metals and the extraction method for each group")
N.box("exam", "CET / NEET corner", ["Metals above hydrogen liberate H<sub>2</sub> from dilute acids; Cu, Hg, Ag, Au do not.",
      "Reactivity of a metal ∝ ease of losing electrons; down a group it increases (Li < Na < K).",
      "Mnemonic: <b>“Please Send Lions Cats Monkeys And Zebras In Large Hungry Cages Making Silly Growls”</b> – K, Na, Li, Ca, Mg, Al, Zn, Fe, Pb, H, Cu, Hg, Ag, Au (Sn lies between Fe and Pb)."])

# ---------------- 4 ----------------
N.h1("4. Reaction of Metals with Nonmetals – Ionic Compounds")
N.bullets(["Noble gases (He, Ne, Ar) have a complete octet and are chemically inert.",
           "Metals lose electrons and nonmetals gain electrons to attain the configuration of the nearest noble gas.",
           eq(["2Na", "Cl2"], ["2NaCl"]) + ";  similarly MgCl<sub>2</sub> and KCl are formed."])
N.figure(fig["nacl"], 14.5, "Formation of NaCl by transfer of one electron")
N.box("def", "Ionic compound and ionic bond", ["<b>Ionic compound:</b> compound formed from cations and anions; electrically neutral.",
      "<b>Ionic bond:</b> electrostatic force of attraction between oppositely charged ions.",
      "Crystal structure depends on (1) size of the ions and (2) magnitude of charge on the ions."])
N.h2("General properties of ionic compounds")
N.numbered(["Solid and <b>hard</b> (strong attraction between ions); <b>brittle</b> – break on applying pressure.",
            "<b>High melting and boiling points</b> – large energy needed to overcome strong attraction.",
            "<b>Soluble in water</b>; insoluble in kerosene and petrol.",
            "Do not conduct electricity in solid state (ions fixed), but <b>conduct in molten state and in aqueous solution</b> (ions mobile) → called <b>electrolytes</b>."])
N.table([["Compound", "Ionic / nonionic", "M.P. (°C)", "B.P. (°C)"], ["H<sub>2</sub>O", "nonionic", "0", "100"], ["ZnCl<sub>2</sub>", "ionic", "290", "732"],
         ["MgCl<sub>2</sub>", "ionic", "714", "1412"], ["NaCl", "ionic", "801", "1465"], ["NaBr", "ionic", "747", "1390"], ["KCl", "ionic", "772", "1407"],
         ["MgO", "ionic", "2852", "3600"]], widths=[4.0, 4.4, 4.3, 4.3])
N.shade_header()

# ---------------- 5 ----------------
N.h1("5. Chemical Properties of Nonmetals")
N.para("Nonmetals gain electrons and form negative ions; they are called <b>electronegative elements</b>.", after=2)
N.table([["Reaction", "Examples"],
         ["With oxygen → acidic (sometimes neutral) oxides", eq(["C", "O2"], ["CO2"], note="acidic") + ";  " + eq(["2C", "O2"], ["2CO"], note="neutral") + ";  " + eq(["S", "O2"], ["SO2"], note="acidic")],
         ["With water – generally no reaction (halogens are exception)", eq(["Cl2", "H2O"], ["HOCl", "HCl"])],
         ["With dilute acids – generally no reaction (halogens are exception)", eq(["Cl2", "2HBr"], ["2HCl", "Br2"]) + "  (HBr is oxidised; Cl<sub>2</sub> is the oxidant)"],
         ["With hydrogen (proper temperature, pressure, catalyst)", eq(["S", "H2"], ["H2S"]) + ";  " + eq(["N2", "3H2"], ["2NH3"])]], widths=[6.4, 10.6])
N.shade_header()
N.box("exam", "Metal oxides vs nonmetal oxides", ["Metal oxides are <b>basic</b> (Na<sub>2</sub>O, MgO); nonmetal oxides are <b>acidic</b> (CO<sub>2</sub>, SO<sub>2</sub>) or neutral (CO).",
      "<b>Amphoteric oxides</b> (react with both acid and base to give salt + water): Al<sub>2</sub>O<sub>3</sub>, ZnO.",
      eq(["Al2O3", "6HCl"], ["2AlCl3", "3H2O"]) + ";   " + eq(["Al2O3", "2NaOH"], ["2NaAlO2", "H2O"])])

# ---------------- 6 ----------------
N.h1("6. Metallurgy – Basic Concepts")
N.box("def", "Definitions", ["<b>Metallurgy:</b> the science and technology of extracting metals from ores and purifying them for use.",
      "<b>Minerals:</b> compounds of metals occurring in nature along with impurities.",
      "<b>Ores:</b> minerals from which a metal can be separated <b>economically</b>.",
      "<b>Gangue:</b> impurities such as soil, sand and rocky substances present in the ore."])
N.bullets(["Reactive metals occur in <b>combined state</b> – oxides, carbonates, sulphides, nitrates.",
           "Unreactive metals – <b>silver, gold, platinum</b> – generally occur in <b>free state</b>.",
           "<b>All ores are minerals, but all minerals are not ores.</b>"])
N.figure(fig["flow"], 14.5, "Stages of metallurgy")
N.box("exam", "NEET / CET corner – Important ores", ["<b>Al:</b> bauxite Al<sub>2</sub>O<sub>3</sub>·2H<sub>2</sub>O, cryolite Na<sub>3</sub>AlF<sub>6</sub>   •   <b>Fe:</b> haematite Fe<sub>2</sub>O<sub>3</sub>, magnetite Fe<sub>3</sub>O<sub>4</sub>",
      "<b>Zn:</b> zinc blende ZnS, calamine ZnCO<sub>3</sub>   •   <b>Cu:</b> copper pyrites CuFeS<sub>2</sub>, copper glance Cu<sub>2</sub>S, cuprite Cu<sub>2</sub>O",
      "<b>Hg:</b> cinnabar HgS   •   <b>Sn:</b> cassiterite SnO<sub>2</sub>   •   <b>Pb:</b> galena PbS"])

# ---------------- 7 ----------------
N.h1("7. Concentration of Ores")
N.para("Separating gangue from the ore is called <b>concentration of ore</b>. The method depends on physical properties of ore and gangue, reactivity of the metal, facilities available and pollution.", after=3)
N.h2("(a) Gravitation method – (i) Wilfley table")
N.bullets(["Inclined, continuously <b>vibrating</b> table with narrow wooden <b>riffles</b>.",
           "Powdered ore (from ball mill) is poured on it with a stream of water.",
           "Light gangue is carried away by water; <b>heavier ore particles</b> are held by riffles and collect in the slits."])
N.figure(fig["wilfley"], 12.0, "Wilfley table method")
N.h2("(ii) Hydraulic separation")
N.bullets(["Tank tapering at the bottom; water inlet at the lower side, outlet at the upper side.",
           "A forceful jet of water from below carries the <b>light gangue</b> out through the upper outlet.",
           "<b>Heavy ore particles</b> settle and are collected at the bottom. (Particles of the same size are separated by weight.)"])
N.figure(fig["hydraulic"], 9.5, "Hydraulic separation method")
N.h2("(b) Magnetic separation")
N.bullets(["Machine: conveyor belt (leather/brass) moving over a <b>non-magnetic roller</b> and an <b>electromagnetic roller</b>.",
           "Powdered ore is poured near the non-magnetic roller.",
           "Magnetic particles stick to the magnetic roller and fall in the nearer collector; non-magnetic particles are thrown farther.",
           "Example: <b>cassiterite</b> (tin ore) – non-magnetic SnO<sub>2</sub> is separated from magnetic FeWO<sub>4</sub> (ferrous tungstate)."])
N.figure(fig["magnetic"], 12.5, "Magnetic separation method")
N.h2("(c) Froth floatation")
N.bullets(["Principle: sulphide ore particles are <b>hydrophobic</b> (wetted by oil); gangue is <b>hydrophilic</b> (wetted by water).",
           "Finely ground ore + water + <b>pine oil / eucalyptus oil</b>; pressurised air is blown and an agitator rotates.",
           "Froth carrying sulphide ore floats on top and is skimmed off; gangue settles at the bottom.",
           "Used for <b>zinc blende (ZnS)</b> and <b>copper pyrites (CuFeS<sub>2</sub>)</b>."])
N.figure(fig["froth"], 10.5, "Froth floatation method")
N.h2("(d) Leaching")
N.bullets(["Ore is soaked in a suitable solution for a long time; the ore dissolves by a chemical reaction, gangue does not.",
           "First step in extraction of <b>aluminium, gold and silver</b>. Example: bauxite is leached with aqueous NaOH or Na<sub>2</sub>CO<sub>3</sub>."])
N.table([["Method", "Principle", "Example"], ["Wilfley table / hydraulic", "Difference in density (gravity)", "Heavy oxide ores"],
         ["Magnetic separation", "Magnetic vs non-magnetic", "Cassiterite (SnO<sub>2</sub> + FeWO<sub>4</sub>)"],
         ["Froth floatation", "Hydrophobic vs hydrophilic", "ZnS, CuFeS<sub>2</sub> (sulphide ores)"], ["Leaching", "Selective dissolution (chemical)", "Bauxite, gold, silver ores"]], widths=[4.6, 6.0, 6.4])
N.shade_header()
N.box("exam", "NEET corner", ["In froth floatation, pine oil = <b>frother</b>; xanthates = collectors; NaCN = <b>depressant</b> (separates ZnS from PbS).",
      "Gold and silver are leached with dilute NaCN / KCN solution in presence of air."])

# ---------------- 8 ----------------
N.h1("8. Extraction of Metals")
N.para("Metal is obtained from its cation, so extraction is a <b>reduction</b> (gain of electrons). The method depends on the reactivity of the metal.", after=3)
N.h2("(a) Highly reactive metals – electrolytic reduction")
N.para("Na, Ca, Mg are obtained by <b>electrolysis of their molten chlorides</b>: metal at cathode, chlorine at anode. For molten NaCl:", after=2)
N.bullets(["Cathode (reduction): " + eq(["Na^+", "e^-"], ["Na"]), "Anode (oxidation): " + eq(["2Cl^-"], ["Cl2", "2e^-"]),
           "For MgCl<sub>2</sub>: cathode " + eq(["Mg^2+", "2e^-"], ["Mg"]) + ";  for CaCl<sub>2</sub>: cathode " + eq(["Ca^2+", "2e^-"], ["Ca"]) + ";  anode 2Cl<sup>-</sup> → Cl<sub>2</sub> + 2e<sup>-</sup>"])
N.h2("Extraction of aluminium")
N.table([["Symbol", "Atomic no.", "Electronic config.", "Valency", "Colour"], ["Al", "13", "2, 8, 3", "3", "Silver white"]], widths=[3.0, 3.0, 4.0, 3.0, 4.0])
N.shade_header()
N.bullets(["Third most abundant element in earth’s crust (after oxygen and silicon); occurs only in combined state.",
           "Ore: <b>bauxite (Al<sub>2</sub>O<sub>3</sub>·nH<sub>2</sub>O)</b> – 30% to 70% Al<sub>2</sub>O<sub>3</sub>; impurities SiO<sub>2</sub>, Fe<sub>2</sub>O<sub>3</sub>, TiO<sub>2</sub>."])
N.para("<b>Step I – Concentration of bauxite by leaching</b>", after=2)
N.figure(fig["bayer"], 14.5, "Concentration of bauxite: Bayer’s and Hall’s processes")
N.bullets(["<b>Bayer’s process</b> (Al<sub>2</sub>O<sub>3</sub> is amphoteric): " + eq(["Al2O3·2H2O", "2NaOH"], ["2NaAlO2", "3H2O"]),
           "Fe<sub>2</sub>O<sub>3</sub> does not dissolve – filtered off (SiO<sub>2</sub> dissolves as sodium silicate). Then " + eq(["NaAlO2", "2H2O"], ["NaOH", "Al(OH)3"]),
           "<b>Hall’s process:</b> " + eq(["Al2O3·2H2O", "Na2CO3"], ["2NaAlO2", "CO2", "2H2O"]) + ";   " + eq(["2NaAlO2", "3H2O", "CO2"], ["2Al(OH)3", "Na2CO3"]),
           "<b>Calcination</b> (both processes, 1000 °C): " + eq(["2Al(OH)3"], ["Al2O3", "3H2O"], cond=D)])
N.para("<b>Step II – Electrolytic reduction of alumina</b>", after=2, keep=True)
N.figure(fig["cell"], 12.0, "Electrolytic reduction of alumina")
N.bullets(["Steel tank with <b>graphite lining = cathode</b>; <b>graphite rods = anode</b>.",
           "Alumina melts above 2000 °C; <b>cryolite (Na<sub>3</sub>AlF<sub>6</sub>) and fluorspar (CaF<sub>2</sub>)</b> lower the melting point to about 1000 °C.",
           "Cathode: " + eq(["Al^3+", "3e^-"], ["Al"]) + " (reduction);   Anode: " + eq(["2O^2-"], ["O2", "4e^-"]) + " (oxidation)",
           "Molten Al is heavier than the electrolyte, collects at the bottom and is tapped out.",
           "O<sub>2</sub> reacts with the graphite anodes: " + eq(["C", "O2"], ["CO2"]) + " → anodes are <b>replaced from time to time</b>."])
N.h2("(b) Moderately reactive metals (Zn, Fe, Pb, Cu) – roasting / calcination, then reduction")
N.table([["Roasting", "Calcination"], ["Ore heated strongly <b>in excess air</b>", "Ore heated strongly <b>in limited air</b>"], ["Used for <b>sulphide</b> ores", "Used for <b>carbonate</b> ores"],
         [eq(["2ZnS", "3O2"], ["2ZnO", "2SO2"], cond=D), eq(["ZnCO3"], ["ZnO", "CO2"], cond=D)], ["SO<sub>2</sub> evolved", "CO<sub>2</sub> evolved"]], widths=[8.5, 8.5])
N.shade_header()
N.bullets(["Oxide is reduced by carbon: " + eq(["ZnO", "C"], ["Zn", "CO"], cond=D),
           "Reactive metals (Na, Ca, Al) also act as reducing agents: " + eq(["3MnO2", "4Al"], ["3Mn", "2Al2O3"]) + " + heat",
           "<b>Thermit reaction:</b> " + eq(["Fe2O3", "2Al"], ["2Fe", "Al2O3"]) + " + heat → molten iron is used for <b>welding railway tracks</b>.",
           "Oxidation: Al → Al<sub>2</sub>O<sub>3</sub> (Al is the reducing agent); reduction: Fe<sub>2</sub>O<sub>3</sub> → Fe (Fe<sub>2</sub>O<sub>3</sub> is the oxidising agent)."])
N.h2("(c) Less reactive metals – heating alone")
N.bullets(["Au, Ag, Pt are found free. Copper now mainly occurs as Cu<sub>2</sub>S and is obtained just by heating in air:",
           eq(["2Cu2S", "3O2"], ["2Cu2O", "2SO2"], cond=D) + ";   " + eq(["2Cu2O", "Cu2S"], ["6Cu", "SO2"], cond=D),
           "Mercury from cinnabar: " + eq(["2HgS", "3O2"], ["2HgO", "2SO2"], cond=D) + ";   " + eq(["2HgO"], ["2Hg", "O2"], cond=D)])

# ---------------- 9 ----------------
N.h1("9. Refining of Metals")
N.para("Metals obtained by reduction contain impurities. Pure metal is obtained by <b>electrolytic refining</b>: impure metal = anode, thin strip of pure metal = cathode, salt solution of the metal = electrolyte.", after=3, keep=True)
N.figure(fig["refining"], 15.0, "(a) Electrolytic refining of copper  (b) Electroplating")
N.bullets(["Anode: " + eq(["Cu"], ["Cu^2+", "2e^-"]) + ";   Cathode: " + eq(["Cu^2+", "2e^-"], ["Cu"]),
           "Pure copper deposits on the cathode; insoluble impurities collect below the anode as <b>anode mud</b>."])

# ---------------- 10 ----------------
N.h1("10. Corrosion of Metals")
N.table([["Metal", "Effect of air and moisture", "Product"],
         ["Iron", "<b>Rusting</b> – reddish deposit", "Rust, Fe<sub>2</sub>O<sub>3</sub>·H<sub>2</sub>O: " + eq(["4Fe", "3O2", "2H2O"], ["2Fe2O3·H2O"])],
         ["Copper", "<b>Patination</b> – green layer (with CO<sub>2</sub> + moisture)", "Copper carbonate CuCO<sub>3</sub> (basic: CuCO<sub>3</sub>·Cu(OH)<sub>2</sub>)"],
         ["Silver", "Turns black (with H<sub>2</sub>S in air)", "Silver sulphide: " + eq(["4Ag", "2H2S", "O2"], ["2Ag2S", "2H2O"])],
         ["Aluminium", "Thin protective oxide layer", eq(["4Al", "3O2"], ["2Al2O3"])]], widths=[2.6, 6.2, 8.2])
N.shade_header()
N.box("board", "Give reasons – favourites", ["<b>Gold and platinum always glitter</b> – they are unreactive and do not corrode.",
      "<b>Lemon or tamarind cleans green copper vessels</b> – their acids dissolve the basic copper carbonate layer.",
      "<b>Painting is not a permanent remedy</b> – a scratch exposes iron and rusting starts below the paint."])
N.h2("Prevention of corrosion")
N.bullets(["Keep the metal away from air and moisture: <b>paint, oil, grease, varnish</b> (short-term).",
           "Coat with a non-corrodible metal or layer:"])
N.numbered(["<b>Galvanizing</b> – thin layer of <b>zinc</b> on iron/steel. Zinc is more electropositive, so <b>zinc corrodes first</b> and protects iron (e.g. shiny nails, new iron sheets).",
            "<b>Tinning (kalhaee)</b> – layer of molten <b>tin</b> on copper/brass vessels; prevents the poisonous green layer that spoils buttermilk and curry.",
            "<b>Anodization</b> – a thin, strong <b>oxide layer</b> is formed on Cu or Al by electrolysis (article is the <b>anode</b>).",
            "<b>Electroplating</b> – a less reactive metal is coated on a more reactive metal by electrolysis (silver-plated spoons, gold-plated ornaments).",
            "<b>Alloying</b> – mixing metals reduces corrosion."], indent=0.8)
N.figure(fig["galv"], 14.5, "Steps of galvanizing")

# ---------------- 11 ----------------
N.h1("11. Alloys")
N.box("def", "Definitions", ["<b>Alloy:</b> homogeneous mixture formed by mixing a metal with other metals or nonmetals in a certain proportion.",
      "<b>Amalgam:</b> alloy in which one metal is <b>mercury</b>, e.g. sodium amalgam, zinc amalgam; silver amalgam (dental fillings); gold amalgam (extraction of gold)."])
N.table([["Alloy", "Composition", "Property / use"], ["Bronze", "90% Cu + 10% Sn", "Statues – not affected by sun and rain"],
         ["Stainless steel", "74% Fe + 18% Cr + 8% Ni*", "Does not rust or stain – utensils"], ["Brass", "Cu + Zn", "Vessels, fittings"],
         ["Solder", "Pb + Sn", "Low melting – joining wires"], ["Coins", "Various alloys", "Hard, durable, corrosion-resistant"]], widths=[3.6, 6.4, 7.0])
N.shade_header()
N.para("<i>*The textbook prints “8% carbon”; stainless steel actually contains about 8% nickel (carbon is less than 1%). Write as your teacher advises.</i>", after=4)

# ---------------- exercise ----------------
N.h1("Textbook Exercise – Answer Points")
sym = "▪"
N.h2("Q1 – Q4")
N.bullets(["<b>Q1.</b> (a) Sodium amalgam  (b) Al<sub>2</sub>O<sub>3</sub>·2H<sub>2</sub>O (bauxite)  (c) Amphoteric oxide, e.g. Al<sub>2</sub>O<sub>3</sub>, ZnO  (d) Ball mill  (e) Graphite  (f) Aqua regia (conc. HCl : conc. HNO<sub>3</sub> = 3 : 1).",
           "<b>Q2.</b> Potassium bromide – soluble in water (ionic);  Gold – high ductility;  Sulphur – combustible;  Neon – no chemical reaction (noble gas, stable octet).",
           "<b>Q3.</b> Bauxite – aluminium;  Cassiterite – tin;  Cinnabar – mercury.",
           "<b>Q4.</b> <b>Metallurgy:</b> the processes of extraction of a metal from its ore and its refining.  <b>Minerals:</b> compounds of metals occurring naturally along with soil and rocks.  <b>Ores:</b> minerals from which a metal can be extracted <b>profitably and conveniently</b> (all ores are minerals, not all minerals are ores).  <b>Gangue:</b> impurities such as soil, sand and rocky material present in the ore."], sym=sym)
N.h2("Q5. Scientific reasons")
N.bullets(["(a) A green layer of <b>basic copper carbonate</b> forms on copper in moist air (patination). Lemon/tamarind contain <b>acids</b> (citric, tartaric) which react with this basic layer and dissolve it, so the vessel becomes shiny.",
           "(b) In ionic compounds oppositely charged ions are held by <b>strong electrostatic forces of attraction</b> in a crystal; a large amount of energy is needed to overcome them, so melting points are high.",
           "(c) Sodium is highly reactive: it catches fire on exposure to air and reacts vigorously with water. Kerosene does not react with sodium and keeps away air and moisture.",
           "(d) In froth floatation the <b>sulphide ore particles are wetted by pine oil</b> and rise with the froth, while gangue particles are wetted by water and settle down – so pine oil separates the ore from gangue.",
           "(e) Oxygen liberated at the graphite anodes reacts with carbon at high temperature: " + eq(["C", "O2"], ["CO2"]) + " – the anodes get oxidised and burn away, so they must be replaced."], sym=sym)
N.h2("Q6 – Q8")
N.bullets(["<b>Q6.</b> Copper is more reactive than silver and displaces it from silver nitrate; the deposited silver gives a glitter: " + eq(["Cu", "2AgNO3"], ["Cu(NO3)2", "2Ag"]) + ". The solution slowly turns bluish.",
           "<b>Q7.</b> A (2,8,1) is sodium and B (2,8,2) is magnesium. <b>A is more reactive</b> – it has to lose only one electron, and that outer electron is held less strongly. " + eq(["2Na", "2HCl"], ["2NaCl", "H2"]) + ";  " + eq(["Mg", "2HCl"], ["MgCl2", "H2"]),
           "<b>Q8.</b> Labelled diagrams – magnetic separation, froth floatation, electrolytic reduction of alumina, hydraulic separation: see Figures in Sections 7 and 8."], sym=sym)
N.h2("Q9. Chemical equations")
N.bullets(["(a) " + eq(["4Al", "3O2"], ["2Al2O3"]) + " (protective oxide layer)",
           "(b) " + eq(["Fe", "CuSO4"], ["FeSO4", "Cu"]) + " (blue → pale green)",
           "(c) " + eq(["Fe2O3", "2Al"], ["2Fe", "Al2O3"]) + " + heat (thermit)",
           "(d) " + eq(["2Al2O3"], ["4Al", "3O2"], cond="electrolysis") + ";  cathode: " + eq(["Al^3+", "3e^-"], ["Al"]) + ";  anode: " + eq(["2O^2-"], ["O2", "4e^-"]),
           "(e) " + eq(["ZnO", "2HCl"], ["ZnCl2", "H2O"])], sym=sym)
N.h2("Q10. During the extraction of aluminium …")
N.bullets(["(a) Bauxite (Al<sub>2</sub>O<sub>3</sub>·nH<sub>2</sub>O) contains <b>30% to 70% Al<sub>2</sub>O<sub>3</sub></b>; the gangue is <b>SiO<sub>2</sub>, Fe<sub>2</sub>O<sub>3</sub> and TiO<sub>2</sub></b> (with soil and sand).",
           "(b) <b>Leaching:</b> the ore is treated with a suitable solution in which the mineral dissolves but the gangue does not. Bauxite is leached with NaOH (Bayer’s) or Na<sub>2</sub>CO<sub>3</sub> (Hall’s); insoluble Fe<sub>2</sub>O<sub>3</sub> is filtered off.",
           "(c) Hall’s process: " + eq(["Al2O3·2H2O", "Na2CO3"], ["2NaAlO2", "CO2", "2H2O"]) + ";  " + eq(["2NaAlO2", "3H2O", "CO2"], ["2Al(OH)3", "Na2CO3"]) + ";  " + eq(["2Al(OH)3"], ["Al2O3", "3H2O"], cond=D),
           "(d) Bayer’s process (heating with conc. caustic soda): " + eq(["Al2O3·2H2O", "2NaOH"], ["2NaAlO2", "3H2O"]) + ", then " + eq(["NaAlO2", "2H2O"], ["NaOH", "Al(OH)3"]) + " and calcination at 1000 °C."], sym=sym)
N.h2("Q11 and Project")
N.bullets(["<b>Reactive:</b> Na, Li, Ca, Mg  •  <b>Moderately reactive:</b> Zn, Fe  •  <b>Less reactive:</b> Cu.",
           "<b>Project – giving glitter to metal articles:</b> wash with soap water; clean copper/brass with lemon or tamarind (acid dissolves the green layer); clean silver with a paste of baking soda (or dip in hot water with aluminium foil and salt, which reduces Ag<sub>2</sub>S back to silver); rinse, dry and polish with a soft cloth."], sym=sym)
N.box("exam", "Use your brain power – answers", ["<b>Cl<sub>2</sub> + 2HBr → 2HCl + Br<sub>2</sub>:</b> HBr loses hydrogen (Br<sup>–</sup> loses an electron) to give Br<sub>2</sub>, so yes, it is <b>oxidation</b>; the oxidant is <b>chlorine</b>.",
      "<b>Electrolysis of molten MgCl<sub>2</sub> / CaCl<sub>2</sub>:</b> cathode Mg<sup>2+</sup> + 2e<sup>–</sup> → Mg (Ca<sup>2+</sup> + 2e<sup>–</sup> → Ca);  anode 2Cl<sup>–</sup> → Cl<sub>2</sub> + 2e<sup>–</sup>.",
      "<b>Coin alloys</b> must be hard, durable, corrosion-resistant, with a fixed composition and lustre, and difficult to counterfeit."])
N.box("exam", "CET / NEET / JEE corner", ["Concentration methods depend on properties: gravity (density – hydraulic, Wilfley), magnetic (magnetite, wolframite), froth floatation (sulphide ores), leaching (chemical – bauxite).",
      "Roasting (sulphide ores, excess air) vs calcination (carbonate/hydrated ores, limited air) – both convert ore into oxide.",
      "Cryolite (Na<sub>3</sub>AlF<sub>6</sub>) and fluorspar (CaF<sub>2</sub>) lower the melting point of alumina from about 2000 °C to about 1000 °C and increase conductivity.",
      "Self-reduction: Cu<sub>2</sub>S + 2Cu<sub>2</sub>O → 6Cu + SO<sub>2</sub>.  Thermit process – Al as reducing agent (Goldschmidt).",
      "Galvanised iron is protected even if scratched (sacrificial protection by Zn); tin plating protects only while unbroken."])

# ---------------- revision ----------------
N.h1("Quick Revision – One-line Answers")
N.table([["Question", "Answer"], ["Alloy of sodium with mercury", "Sodium amalgam"], ["Formula of the common ore of aluminium", "Al<sub>2</sub>O<sub>3</sub>·2H<sub>2</sub>O (bauxite)"],
         ["Oxide that reacts with both acid and base", "Amphoteric oxide, e.g. Al<sub>2</sub>O<sub>3</sub>"], ["Device used for grinding an ore", "Ball mill"],
         ["Nonmetal that conducts electricity", "Graphite"], ["Reagent that dissolves noble metals", "Aqua regia"], ["Ores: bauxite / cassiterite / cinnabar", "Aluminium / tin / mercury"],
         ["Metal with highest melting point", "Tungsten (3422 °C)"], ["Oil used in froth floatation", "Pine oil (eucalyptus oil)"],
         ["Reactive / moderately / less reactive (Cu, Zn, Ca, Mg, Fe, Na, Li)", "Ca, Mg, Na, Li / Zn, Fe / Cu"]], widths=[9.0, 8.0])
N.shade_header()
N.box("board", "Board exam tips", ["Diagrams asked most: magnetic separation, froth floatation, electrolytic reduction of alumina, hydraulic separation – practise labelling.",
      "Write <b>balanced equations</b> with conditions (Δ, electrolysis) – marks are given for balancing.",
      "Configuration questions: 2,8,1 (Na) is more reactive than 2,8,2 (Mg) – it loses one electron more easily: " + eq(["2Na", "2HCl"], ["2NaCl", "H2"]) + ";  " + eq(["Mg", "2HCl"], ["MgCl2", "H2"]),
      "ZnO + dilute HCl: " + eq(["ZnO", "2HCl"], ["ZnCl2", "H2O"])])

N.h1("Practice MCQs (Board + CET / NEET)")
N.n = 0
N.mcqs([("Which metal is a liquid at room temperature?", ["Sodium", "Mercury", "Tungsten", "Zinc"], "b"),
        ("Aqua regia is a mixture of conc. HCl and conc. HNO<sub>3</sub> in the ratio", ["1 : 3", "3 : 1", "1 : 1", "2 : 1"], "b"),
        ("Froth floatation is used to concentrate", ["bauxite", "cassiterite", "zinc blende", "haematite"], "c"),
        ("In the electrolytic reduction of alumina, the cathode is", ["graphite rods", "steel tank", "graphite lining", "molten aluminium"], "c"),
        ("Cryolite is added to alumina to", ["remove gangue", "lower melting point", "oxidise Al", "form froth"], "b"),
        ("Heating a carbonate ore in limited air is called", ["roasting", "calcination", "smelting", "leaching"], "b"),
        ("Which oxide is amphoteric?", ["Na<sub>2</sub>O", "CO<sub>2</sub>", "Al<sub>2</sub>O<sub>3</sub>", "MgO"], "c"),
        ("In galvanizing, iron is coated with", ["tin", "zinc", "chromium", "nickel"], "b"),
        ("Which metal does NOT liberate H<sub>2</sub> from dilute HCl?", ["Mg", "Zn", "Fe", "Cu"], "d"),
        ("The thermit reaction uses", ["Fe<sub>2</sub>O<sub>3</sub> + Al", "ZnO + C", "Cu<sub>2</sub>S + O<sub>2</sub>", "MnO<sub>2</sub> + C"], "a"),
        ("The ore of mercury is", ["bauxite", "cassiterite", "cinnabar", "haematite"], "c"),
        ("Green layer on copper vessels is", ["CuO", "basic copper carbonate", "CuSO<sub>4</sub>", "Cu<sub>2</sub>S"], "b"),
        ("Bronze is an alloy of", ["Cu and Zn", "Cu and Sn", "Fe and Cr", "Pb and Sn"], "b"),
        ("The nonmetal which is liquid at room temperature is", ["iodine", "bromine", "chlorine", "sulphur"], "b")])
N.answer_key()
N.coverage(["mercury", "gallium", "bromine", "iodine", "diamond", "graphite", "malleable", "ductile", "sonorous", "lustre", "kerosene", "calcium floats",
            "aqua regia", "reactivity series", "displacement", "ionic compounds", "electrostatic", "cation", "anion", "amphoteric", "metallurgy", "minerals",
            "ores", "gangue", "Wilfley", "hydraulic", "magnetic separation", "froth floatation", "pine oil", "leaching", "Bayer", "Hall", "calcination", "roasting",
            "cryolite", "fluorspar", "graphite", "thermit", "cinnabar", "bauxite", "cassiterite", "electrolytic refining", "corrosion", "rust", "patination",
            "galvanizing", "tinning", "anodization", "electroplating", "alloy", "amalgam", "bronze", "stainless steel", "brass", "solder", "ball mill",
            "lemon", "tamarind", "railway"])
out = os.path.join(ROOT, "NOTES", "S1_Ch08_Metallurgy", "S1_Ch08_Metallurgy_Notes.docx")
print(N.save(out, "Metallurgy – Notes"))
