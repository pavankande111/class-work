"""Gurukul NOTES – Chemistry XI, Ch 8 Elements of Groups 1 and 2."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
from nf import eq
import nc11_08_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
assert round(68 * 45.4 / 22.7) == 136 and round(136 / 1000 * 100, 1) == 13.6
assert abs(68 * 100 / 22.7 - 300) < 1                              # 100 volume ≈ 30 %
assert 2 * 1 + 2 * 1 - 2 * 2 == 0                                   # Na2O2: Na +1
assert round(2 / 31, 3) == 0.065 and round(3 / 53.55, 3) == 0.056

e = eq
E = dict(zn=e(["Zn", "2HCl"], ["ZnCl2", "H2"]), znb=e(["Zn", "2NaOH"], ["Na2ZnO2", "H2"]), el=e(["2H2O"], ["2H2", "O2"], "electrolysis"),
         s1=e(["CH4", "H2O"], ["CO", "3H2"], "1270 K, Ni"), s1c=e(["C", "H2O"], ["CO", "H2"], "1270 K"), s2=e(["CO", "H2O"], ["CO2", "H2"], "673 K, iron chromate"),
         nah=e(["2Na", "H2"], ["2NaH"]), h2o=e(["2H2", "O2"], ["2H2O"]), hx=e(["H2", "Cl2"], ["2HCl"]), cuo=e(["CuO", "H2"], ["Cu", "H2O"]),
         fe=e(["Fe3O4", "4H2"], ["3Fe", "4H2O"]), pd=e(["Pd^2+", "H2"], ["Pd", "2H^+"]), meoh=e(["2H2", "CO"], ["CH3OH"], "cobalt catalyst"), nacl=e(["2Na", "Cl2"], ["2NaCl"]),
         h3o=e(["H^+", "H2O"], ["H3O^+"]),
         li=e(["4Li", "O2"], ["2Li2O"]), na=e(["2Na", "O2"], ["Na2O2"]), k=e(["K", "O2"], ["KO2"]), ko2=e(["4KO2", "2CO2"], ["2K2CO3", "3O2"]),
         li2o=e(["Li2O", "H2O"], ["2LiOH"]), mgo=e(["2Mg", "O2"], ["2MgO"]), mgn=e(["3Mg", "N2"], ["Mg3N2"]), naw=e(["2Na", "2H2O"], ["2NaOH", "H2"]),
         caw=e(["Ca", "2H2O"], ["Ca(OH)2", "H2"]), mh=e(["2Na", "H2"], ["2NaH"], "673 K"), mh2=e(["Ca", "H2"], ["CaH2"]), cax=e(["Ca", "Cl2"], ["CaCl2"]),
         sv1=e(["2NH3", "H2O", "CO2"], ["(NH4)2CO3"]) if False else "2NH₃ + H₂O + CO₂ → (NH₄)₂CO₃",
         sv2=e(["H2O", "CO2"], ["H2CO3"]) if False else "(NH₄)₂CO₃ + H₂O + CO₂ → 2NH₄HCO₃",
         sv3=e(["NH4HCO3", "NaCl"], ["NH4Cl", "NaHCO3"]), sv4=e(["2NaHCO3"], ["Na2CO3", "H2O", "CO2"], "Δ"),
         sv5=e(["2NH4Cl", "Ca(OH)2"], ["2NH3", "CaCl2", "2H2O"]),
         dec1=e(["Na2CO3·10H2O"], ["Na2CO3·H2O", "9H2O"], "373 K"), dec2=e(["Na2CO3·H2O"], ["Na2CO3", "H2O"], "> 373 K"),
         hyd=e(["Na2CO3", "H2O"], ["NaHCO3", "NaOH"]), soft=e(["Ca(HCO3)2", "Na2CO3"], ["CaCO3", "2NaHCO3"]), softm=e(["Mg(HCO3)2", "Na2CO3"], ["MgCO3", "2NaHCO3"]),
         ck=e(["2NaHg", "2H2O"], ["2NaOH", "2Hg", "H2"]) if False else "2Na–Hg + 2H₂O → 2NaOH + 2Hg + H₂",
         ca1=e(["Ca(OH)2", "CO2"], ["CaCO3", "H2O"]), ca2=e(["CaCl2", "Na2CO3"], ["CaCO3", "2NaCl"]), cad=e(["CaCO3"], ["CaO", "CO2"], "1200 K"),
         cah=e(["CaCO3", "2HCl"], ["CaCl2", "CO2", "H2O"]), cas=e(["CaCO3", "H2SO4"], ["CaSO4", "CO2", "H2O"]), bic=e(["CaCO3", "H2O", "CO2"], ["Ca(HCO3)2"]),
         p1=e(["BaO2·8H2O", "H2SO4"], ["BaSO4", "H2O2", "8H2O"], "273 K"), p2=e(["Na2O2", "H2SO4"], ["H2O2", "Na2SO4"], "273 K"),
         p3=e(["2HSO4^-"], ["H2S2O8", "2e^-"], "electrolysis"), p3b=e(["H2S2O8", "2H2O"], ["2H2SO4", "H2O2"]),
         ox=e(["2Fe^2+", "2H^+", "H2O2"], ["2Fe^3+", "2H2O"]), red=e(["2MnO4^-", "6H^+", "5H2O2"], ["2Mn^2+", "8H2O", "5O2"]), dh=e(["2H2O2"], ["2H2O", "O2"]),
         lah=e(["4LiH", "AlCl3"], ["LiAlH4", "3LiCl"]), ph3=e(["4PCl3", "3LiAlH4"], ["4PH3", "3AlCl3", "3LiCl"]),
         beo1=e(["BeO", "2HCl"], ["BeCl2", "H2O"]), beo2=e(["BeO", "2NaOH"], ["Na2BeO2", "H2O"]), al1=e(["Al2O3", "6HCl"], ["2AlCl3", "3H2O"]), al2=e(["Al2O3", "2NaOH"], ["2NaAlO2", "H2O"]),
         mgo2=e(["MgO", "2HCl"], ["MgCl2", "H2O"]), li2co3=e(["Li2CO3"], ["Li2O", "CO2"], "Δ"), mgco3=e(["MgCO3"], ["MgO", "CO2"], "Δ"))

N = Notes("CHEMISTRY", "Ch8", class_label="11")
N.title("Chapter 8 : Elements of Groups 1 and 2", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Hydrogen: occurrence, position in periodic table, isotopes, preparation (lab and industrial), properties, uses",
      "Alkali and alkaline earth metals: configuration, trends in physical properties, chemical properties (O₂, H₂O, H₂, halogens, reducing nature, liquid NH₃)",
      "Anomalous Li and Be, diagonal relationship Li–Mg and Be–Al", "Uses and biological importance of s-block elements",
      "Important compounds: Na₂CO₃ (Solvay), NaOH (Castner–Kellner), CaCO₃, H₂O₂, LiAlH₄"])

N.h1("1. Hydrogen")
N.para("Hydrogen is the <b>first element</b> of the periodic table and has the simplest atom: a nucleus of charge +1 and <b>one electron</b>. It has little tendency to lose this electron but easily pairs it with another electron to form a covalent bond; it exists as the diatomic molecule H₂, hence the name <b>dihydrogen</b>.", after=2)
N.h2("1.1 Occurrence")
N.bullets(["Most abundant element in the universe – about <b>70 % of the total mass of the universe</b>; principal element of the solar system.",
           "On earth: <b>tenth</b> most abundant element by mass and <b>third</b> most abundant by number of atoms. Free hydrogen exists as dihydrogen gas."])
N.h2("1.2 Position in the periodic table")
N.table([["Resembles alkali metals (group 1)", "Resembles halogens (group 17)"], ["Configuration 1s¹ like ns¹", "1s¹ is one electron short of a noble gas (He 1s²), like ns²np⁵"],
         ["Forms H⁺ (like M⁺); monovalent", "Forms H⁻ (hydride) like X⁻"], ["H₂ + X₂ → 2HX, like 2M + X₂ → 2MX", "2Na + H₂ → 2NaH, like 2Na + Cl₂ → 2NaCl"],
         ["Reducing agent", "Exists as diatomic molecule H₂ like X₂"]], widths=[8.5, 8.5])
N.shade_header()
N.para("Uniqueness: <b>H⁺ is just a proton</b> and cannot exist freely; it is always associated with other molecules, e.g. " + E["h3o"] + ". Therefore hydrogen is placed <b>separately at the top of group 1</b>. (Metastable metallic hydrogen was reported at Harvard University, USA, in January 2017.)", after=2)
N.example("Problem 8.1 – Justify placing H in group 1 using reaction with halogens", ["H₂ + X₂ → 2HX, e.g. " + E["hx"], "Alkali metals: 2M + X₂ → 2MX, e.g. " + E["nacl"]],
          "Both H and alkali metals are monovalent and more electropositive than halogens – so H can be placed in group 1")
N.h2("1.3 Isotopes of hydrogen")
N.figure(fig["isotopes"], 13, "Isotopes of hydrogen (textbook fig. 8.1)")
N.table([["Isotope", "Symbol", "Z", "A", "Neutrons", "Abundance", "Stability"], ["Hydrogen (protium)", "H, ¹₁H, H-1", "1", "1", "0", "99.98 %", "stable"],
         ["Deuterium", "D, ²₁H, H-2", "1", "2", "1", "0.015 %", "stable"], ["Tritium", "T, ³₁H, H-3", "1", "3", "2", "trace", "radioactive"]], widths=[3.4, 2.8, 1, 1, 2, 2.2, 2.2])
N.shade_header()
N.para("Tritium is radioactive: half-life <b>12.4 years</b>, emits low-energy <b>β particles</b>. All isotopes have 1 proton and 1 electron; they differ only in neutrons, so chemical properties are almost the same.", after=2)
N.h2("1.4 Preparation of dihydrogen")
N.para("<b>A. Laboratory methods</b>", after=1)
N.bullets(["Dilute HCl on zinc granules: " + E["zn"], "Aqueous NaOH on zinc: " + E["znb"] + " (sodium zincate)"])
N.para("<b>B. Industrial methods</b>", after=1)
N.bullets(["<b>Electrolysis of water:</b> pure water is a poor conductor, so dilute acid or alkali is added. Electrolysis of dilute H₂SO₄ gives <b>2 volumes of H₂ at the cathode and 1 volume of O₂ at the anode</b>: " + E["el"] + ". Very pure H₂ (> 99.5 %) is obtained by electrolysing warm aqueous <b>barium hydroxide</b> between nickel electrodes.",
           "<b>From hydrocarbons or coke (three stages):</b>"])
N.numbered(["<b>Water-gas (syngas):</b> " + E["s1"] + ";  " + E["s1c"] + ". The CO + H₂ mixture is called <b>water-gas</b>; as it is used to synthesise CH₃OH and hydrocarbons it is also called <b>syngas</b>. This is also the first stage of coal gasification; sawdust or scrap wood can replace carbon.",
            "<b>Water-gas shift reaction:</b> " + E["s2"], "<b>Removal of CO₂</b> by scrubbing with <b>sodium arsenite</b> solution."])
N.figure(fig["hydrogen"], 15, "Industrial production of dihydrogen from steam and hydrocarbon / coke")
N.para("Today’s industrial H₂: about 77 % from petrochemicals, 18 % from coal, 4 % by electrolysis, 1 % other methods.", after=2)
N.h2("1.5 Properties of dihydrogen")
N.para("<b>Physical:</b> colourless, tasteless, odourless gas; burns with a <b>pale blue flame</b>; non-polar, insoluble in water, lighter than air.", after=1)
N.box("remember", "Why H₂ reactions need heat or a catalyst", ["The H–H bond dissociation energy is high – <b>436 kJ mol⁻¹</b>."])
N.para("<b>Chemical:</b>", after=1)
N.bullets(["<b>With reactive metals</b> (alkali metals, Ca, Sr, Ba) at high temperature → metal hydrides: " + E["nah"] + " (like halogens forming halides). Here Na is oxidised (0 → +1) and H is reduced (0 → −1).",
           "<b>With dioxygen</b> (catalyst or heating), highly exothermic: " + E["h2o"] + ". (The book prints ΔH = −235 kJ mol⁻¹; the standard value is −286 kJ per mole of water.)",
           "<b>With halogens:</b> H₂(g) + X₂(g) → 2HX(g). H₂ inflames with F₂ even at −250 °C in the dark but needs a catalyst with I₂ – vigour decreases with increasing atomic number of halogen.",
           "<b>Reducing nature:</b> reduces oxides and ions of metals less reactive than iron: " + E["cuo"] + ";  " + E["fe"] + ";  " + E["pd"],
           "<b>Hydrogenation</b> of vegetable oils (C=C) with Ni catalyst gives saturated solid fat (<b>vanaspati ghee</b>)."])
N.h2("1.6 Uses of dihydrogen")
N.bullets(["Largest use: manufacture of <b>ammonia</b> (Haber process).", "Vanaspati ghee by catalytic hydrogenation of oils.", "Liquid H₂ as <b>rocket fuel</b>.",
           "Bulk organic compounds such as methanol: " + E["meoh"], "Preparation of HCl and metal hydrides."])

N.h1("2. Alkali Metals and Alkaline Earth Metals")
N.para("Groups 1 and 2 are on the left of the periodic table; the last electron enters the <b>ns</b> subshell, so they form the <b>s-block</b>.", after=1)
N.bullets(["<b>Group 1:</b> H, Li, Na, K, Rb, Cs, Fr. Except H they are called <b>alkali metals</b>. Na and K are the 6th and 7th most abundant elements in the earth’s crust; Fr is radioactive with a short half-life and does not occur appreciably.",
           "<b>Group 2:</b> Be, Mg, Ca, Sr, Ba, Ra – <b>alkaline earth metals</b> (they occur as minerals in rocks). Mg and Ca are abundant; Ra is rare – it was one of the first two radioactive elements discovered by <b>Madame Curie</b>."])
N.table([["Group 1", "Z", "Configuration", "Group 2", "Z", "Configuration"], ["Li", "3", "[He]2s¹", "Be", "4", "[He]2s²"], ["Na", "11", "[Ne]3s¹", "Mg", "12", "[Ne]3s²"],
         ["K", "19", "[Ar]4s¹", "Ca", "20", "[Ar]4s²"], ["Rb", "37", "[Kr]5s¹", "Sr", "38", "[Kr]5s²"], ["Cs", "55", "[Xe]6s¹", "Ba", "56", "[Xe]6s²"], ["Fr", "87", "[Rn]7s¹", "Ra", "88", "[Rn]7s²"]], widths=[2.2, 1.2, 3.4, 2.2, 1.2, 3.4])
N.shade_header()
N.para("The loosely held s electrons are easily lost, so these metals are <b>never found free</b> in nature. (Book misprint: strontium printed as ‘St’; symbol is Sr.)", after=2)
N.h2("2.1 Trends in atomic and physical properties")
N.table([["Property", "Li", "Na", "K", "Rb", "Cs"], ["Atomic radius / pm", "152", "186", "227", "248", "265"], ["Ionic radius M⁺ / pm", "76", "102", "138", "152", "167"],
         ["Density / g cm⁻³", "0.54", "0.97", "0.86", "1.53", "1.90"], ["ΔᵢH₁ / kJ mol⁻¹", "520", "496", "419", "403", "376"], ["Electronegativity", "1.0", "0.9", "0.8", "0.8", "0.7"],
         ["m.p. / K", "454", "371", "336", "312", "302"], ["E° / V", "−3.04", "−2.714", "−2.925", "−2.930", "−2.927"]], widths=[4.2, 2.5, 2.5, 2.5, 2.5, 2.5])
N.shade_header()
N.table([["Property", "Be", "Mg", "Ca", "Sr", "Ba"], ["Atomic radius / pm", "111", "160", "197", "215", "222"], ["Ionic radius M²⁺ / pm", "31", "72", "100", "118", "135"],
         ["Density / g cm⁻³", "1.84", "1.74", "1.55", "2.63", "3.59"], ["ΔᵢH₁ / ΔᵢH₂ (kJ mol⁻¹)", "899 / 1757", "737 / 1450", "590 / 1145", "549 / 1064", "503 / 965"],
         ["Electronegativity", "1.5", "1.2", "1.0", "1.0", "0.9"], ["m.p. / K", "1560", "924", "1124", "1062", "1002"], ["E° / V", "−1.97", "−2.36", "−2.84", "−2.89", "−2.92"]], widths=[4.2, 2.5, 2.5, 2.5, 2.5, 2.5])
N.shade_header()
N.figure(fig["trends"], 15, "Atomic radius increases and ionization enthalpy decreases down groups 1 and 2")
N.bullets(["Alkali metals: silvery white, <b>soft</b>, low density (large atoms); the most <b>electropositive</b> elements.",
           "Alkaline earth metals: silvery white, lustrous, harder than alkali metals; strongly electropositive but less than group 1.",
           "<b>Down both groups:</b> atomic and ionic radii and densities increase; ionization enthalpies and electronegativities decrease. Both groups have <b>high negative E°</b>.",
           "M⁺ and M²⁺ ions have inert-gas configurations with no unpaired electrons → compounds are <b>diamagnetic and colourless</b>.",
           "<b>Li and Be</b> differ from the rest of their groups because of <b>extremely small size</b> and comparatively high electronegativity."])
N.example("Problem 8.3 – ΔᵢH₁ of Na (496) and Mg (737 kJ mol⁻¹)", ["Na [Ne]3s¹ → Na⁺ [Ne]: the ion has a stable noble gas configuration, so removal is easy",
          "Mg [Ne]3s² → Mg⁺ [Ne]3s¹: the electron is taken from a completely filled 3s subshell, Mg has greater nuclear charge and smaller size, and Mg⁺ is not a noble-gas configuration"],
          "ΔᵢH₁(Mg) > ΔᵢH₁(Na)")
N.para("<b>Problem 8.2:</b> Na always shows +1 in NaCl, NaH, Na₂CO3 (Na⁺Cl⁻, Na⁺H⁻, 2Na⁺CO₃²⁻) because [Ne]3s¹ loses one electron easily giving stable Na⁺ (Ne configuration). <b>Problem 8.4:</b> In Na₂O₂ the peroxide ion is O₂²⁻, so each Na is +1. <b>Problem 8.5:</b> r(K) 227 > r(Na) 186 (K has a larger valence shell); r(Mg) 160 < r(Na) (same shell, larger nuclear charge).".replace("Na₂CO3", "Na₂CO₃"), after=2)

N.h2("2.2 Chemical properties")
N.para("Both groups are very reactive (always found combined) because of low ionization enthalpies; reactivity <b>increases down the groups</b> as atomic radius increases and ionization enthalpy falls. Differences between the groups arise from radii, ionization enthalpies and valencies.", after=2)
N.table([["Reaction", "Group 1", "Group 2"],
         ["i. With O₂ / air", "Tarnish quickly. " + E["li"] + " (oxide); " + E["na"] + " (peroxide); " + E["k"] + " (superoxide). Na and K catch fire in air.",
          "Protected by oxide film; burn on ignition: " + E["mgo"] + ", " + E["mgn"] + " (mixture of oxide and nitride); further heating gives peroxide"],
         ["Nature of oxide", "Strongly basic: " + E["li2o"], "Basic (BeO amphoteric)"],
         ["ii. With water", "Li slow; Na, K vigorous, catch fire; they float due to H₂ bubbles: " + E["naw"], "Be does not react; Mg decomposes hot water; others react with cold water: " + E["caw"]],
         ["iii. With H₂", "at 673 K: " + E["mh"] + " (ionic hydrides M⁺H⁻)", "except Be, on heating: M + H₂ → MH₂, e.g. " + E["mh2"]],
         ["iv. With halogens", "vigorous: 2M + X₂ → 2M⁺X⁻ (ionic)", "at high temperature: M + X₂ → MX₂, e.g. " + E["cax"]],
         ["v. Reducing nature", "high negative E° (M⁺ + e⁻ → M); <b>Li most powerful</b>, Na least in the group", "high negative E°, strong reducing agents but weaker than group 1"],
         ["vi. Liquid NH₃", "deep <b>blue</b>, conducting, paramagnetic solutions", "deep blue-black solutions"]], widths=[2.8, 7.4, 6.8])
N.shade_header()
N.para("(Book misprints: Li oxide printed as LiO – correct Li₂O, so 4Li + O₂ → 2Li₂O and Li₂O + H₂O → 2LiOH.)", after=2)
N.box("exam", "KO₂ in breathing equipment", ["Potassium superoxide absorbs CO₂ and releases O₂ at the same time: " + E["ko2"],
      "Used in breathing apparatus for mountaineers, submarines and space."])
N.box("deriv", "Solutions of alkali metals in liquid ammonia", ["M + (x + y)NH₃ → [M(NH₃)ₓ]⁺ + [e(NH₃)ᵧ]⁻",
      "The <b>ammoniated electron</b> causes the deep blue colour, electrical conductivity and paramagnetism.",
      "On standing, H₂ is liberated and metal amide forms: M⁺(am) + e⁻(am) + NH₃(l) → MNH₂(am) + ½H₂(g). The colour changes to <b>bronze</b> and the solution becomes <b>diamagnetic</b>.",
      "Group 2: M + (x + 2y)NH₃ → [M(NH₃)ₓ]²⁺ + 2[e(NH₃)ᵧ]⁻"])
N.example("Problem 8.6 – NaCl is ionic but LiCl has covalent character", ["Li⁺ is very small → high charge density", "It distorts (polarises) the electron cloud of the large Cl⁻ ion → partial covalent character (Fajans’ rule)",
          "Na⁺ is larger and cannot polarise Cl⁻ much"], "LiCl partly covalent; NaCl ionic")

N.h2("2.3 Diagonal relationship")
N.para("Li (first alkali metal) and Be (first alkaline earth metal) differ from their own group members. Li resembles <b>Mg</b> and Be resembles <b>Al</b> – elements placed <b>diagonally</b> (period 2, group n ↔ period 3, group n + 1). This is the <b>diagonal relationship</b>. Reason: Li and Mg have similar atomic and ionic radii; Be²⁺ and Al³⁺ have similar <b>charge/radius ratio</b> (2/31 ≈ 0.065 and 3/53.55 ≈ 0.056).", after=1)
N.table([["Criterion", "Li", "Mg", "Group 1 (except Li)", "Group 2"], ["Products with air", "Li₂O + Li₃N", "MgO + Mg₃N₂", "M₂O / M₂O₂ / MO₂", "MO + M₃N₂"],
         ["Heating carbonate", E["li2co3"], E["mgco3"], "no decomposition", "MO + CO₂"], ["Chloride", "deliquescent, LiCl·2H₂O", "deliquescent, MgCl₂·8H₂O", "not deliquescent, MCl", "deliquescent, MCl₂·xH₂O"]], widths=[3, 3.6, 3.6, 3.6, 3.2])
N.shade_header()
N.table([["Criterion", "Be", "Al", "Group 2 (others)"], ["Bonding in chloride", "covalent; polymeric chain with Cl bridges", "covalent; Al₂Cl₆ dimer with Cl bridges", "ionic"],
         ["Lewis acid?", "BeCl₂ strong Lewis acid", "AlCl₃ strong Lewis acid", "not Lewis acids"], ["Solubility of chloride in organic solvents", "soluble", "soluble", "insoluble"],
         ["Oxide", "amphoteric: " + E["beo1"] + "; " + E["beo2"], "amphoteric: " + E["al1"] + "; " + E["al2"], "basic: " + E["mgo2"] + "; MO + NaOH → no reaction"]], widths=[3.4, 5, 5, 3.6])
N.shade_header()
N.figure(fig["bridges"], 14.5, "Chloride-bridged structures of BeCl₂ and Al₂Cl₆ (textbook Table 8.8)")
N.para("(Book misprints in Table 8.8: ‘BeO + 2HCl → BeCl₂ + H₂’ and ‘MO + HCl → MCl₂ + H₂’ – the product is H₂O, as written above.)", after=2)

N.h2("2.4 Uses")
N.table([["Group 1", "Group 2"], ["Li – long-life batteries (watches, calculators, computers)", "Be – moderator in nuclear reactors"], ["Liquid Na – heat transfer in nuclear power stations", "Mg–Al alloy – structural material, aircraft"],
         ["KCl – fertiliser", "Ca²⁺ – bones and teeth"], ["K – making KO₂ (O₂ generation, CO₂ absorbent)", "BaSO₄ – ‘barium meal’ for X-ray of intestine"], ["Cs – photoelectric cells", "Ra – radiotherapy for cancer"]], widths=[8.5, 8.5])
N.shade_header()
N.h2("2.5 Biological importance")
N.bullets(["<b>Na⁺</b>: main ion of extracellular fluids – carries nutrients to cells, regulates flow of water across membranes, transmits nerve signals.",
           "<b>K⁺</b>: most abundant ion inside cells – needed for protein synthesis and oxidation of glucose.",
           "<b>Mg²⁺</b>: part of <b>chlorophyll</b>; helps break down glucose and fats, protein synthesis with enzymes, regulates cholesterol.",
           "<b>Ca²⁺</b>: bones and teeth (apatite, Ca₃(PO₄)₂), blood clotting, contraction of muscles, regular beating of the heart."])
N.para("<b>Problem 8.7:</b> Ca (period 4) has greater metallic character and lower ionization enthalpy than Mg (period 3), so Ca is readily attacked by O₂ and N₂ of air while Mg slowly forms a thin oxide film (tarnishes). (The book prints periods 2 and 3; Mg is in period 3 and Ca in period 4.)", after=2)

N.h1("3. Important Compounds of s-Block Elements")
N.h2("3.1 Sodium carbonate (washing soda), Na₂CO₃·10H₂O – Solvay process")
N.para("<b>Stage 1:</b> CO₂ is passed into concentrated NaCl solution saturated with NH₃:", after=1)
N.numbered([E["sv1"], E["sv2"], E["sv3"] + "  – NaHCO₃ has low solubility and crystallises out (double decomposition)."])
N.para("<b>Stage 2:</b> " + E["sv4"] + ".  <b>Recovery of NH₃:</b> " + E["sv5"] + " (by-product CaCl₂).", after=2)
N.figure(fig["solvay"], 15, "Flow chart of the Solvay (ammonia–soda) process")
N.box("exam", "Why not K₂CO₃ by Solvay?", ["KHCO₃ is highly soluble in water, so it cannot be precipitated by reaction of KCl – the Solvay process fails for K₂CO₃."])
N.bullets(["<b>Properties:</b> white crystalline solid Na₂CO₃·10H₂O, highly soluble. " + E["dec1"] + ";  " + E["dec2"] + " (anhydrous = <b>soda-ash</b>).",
           "Aqueous solution is <b>alkaline</b> due to hydrolysis: " + E["hyd"],
           "<b>Uses:</b> cleaning (emulsifies grease), <b>water softening</b> – " + E["soft"] + "; manufacture of soap and caustic soda; laboratory reagent."])
N.h2("3.2 Sodium hydroxide (caustic soda), NaOH – Castner–Kellner cell")
N.para("Brine (saturated NaCl) is electrolysed using a <b>mercury cathode</b> and <b>carbon (graphite) anode</b>. Na liberated at the cathode forms <b>sodium amalgam</b>; Cl₂ is evolved at the anode. The amalgam is treated with water to give NaOH.", after=1)
N.figure(fig["castner"], 13, "Castner–Kellner cell for NaOH")
N.bullets(["Cathode: Na⁺ + e⁻ —Hg→ Na-amalgam;  Anode: Cl⁻ → ½Cl₂ + e⁻;  " + E["ck"],
           "<b>Properties:</b> white <b>deliquescent</b> solid, m.p. 591 K, highly soluble, strongly alkaline; its solution absorbs atmospheric CO₂ forming Na₂CO₃.",
           "<b>Uses:</b> purification of bauxite; soap, paper, artificial silk; <b>mercerising</b> cotton; petroleum refining; lab reagent."])
N.h2("3.3 Calcium carbonate, CaCO₃")
N.para("Occurs as <b>chalk, limestone, marble</b>.", after=1)
N.bullets(["<b>Preparation:</b> (i) " + E["ca1"] + " – excess CO₂ must be avoided as it forms soluble bicarbonate: " + E["bic"] + ";  (ii) " + E["ca2"],
           "<b>Properties:</b> soft, light white powder, practically insoluble. " + E["cad"] + ";  " + E["cah"] + ";  " + E["cas"],
           "<b>Uses:</b> marble – building material; quicklime (CaO) for cement; CaCO₃ + MgCO₃ as <b>flux</b> in metallurgy; high-quality paper; toothpaste, chewing gum, calcium supplements, filler in cosmetics."])
N.h2("3.4 Hydrogen peroxide, H₂O₂")
N.para("A low-cost, clean, mild oxidising agent; available commercially as 30 % aqueous solution.", after=1)
N.numbered(["Hydrated barium peroxide with ice-cold dilute H₂SO₄: " + E["p1"] + " – BaSO₄ is filtered off.",
            "<b>Merck process:</b> Na₂O₂ added to ice-cold dilute H₂SO₄ with stirring: " + E["p2"],
            "Electrolytic oxidation of 50 % H₂SO₄ gives peroxydisulfuric acid at the anode: " + E["p3"] + ";  hydrolysis: " + E["p3b"] + "  (HO–SO₂–O–O–SO₂–OH). This method is used to prepare D₂O₂ in the laboratory.",
            "<b>Industrial – auto-oxidation:</b> air oxidation of 2-ethylanthraquinol gives H₂O₂ and 2-ethylanthraquinone, which is reduced back by H₂/Pd."])
N.figure(fig["anthra"], 12.5, "Anthraquinol cycle for industrial H₂O₂")
N.bullets(["Pure H₂O₂ is a very pale blue liquid, b.p. 272.4 K (as printed); miscible with water, forms hydrate H₂O₂·H₂O.",
           "Strength is expressed in <b>‘volume’</b>: ‘100 volume’ means 1 mL solution gives 100 mL O₂ at STP on decomposition (" + E["dh"] + "); 30 % (by mass) H₂O₂ ≈ 100 volume.",
           "<b>Oxidising</b> (acidic): " + E["ox"], "<b>Reducing</b> (acidic): " + E["red"],
           "<b>Uses:</b> mouthwash, germicide, mild antiseptic, preservative for milk and wine, bleaching soft materials; <b>antichlor</b> (removes excess Cl₂ from bleached fabrics); pollution control, restoring aerobic conditions in sewage."])
N.example("Problem 8.8 – % by mass of 45.4 volume H₂O₂", ["2H₂O₂ → 2H₂O + O₂: 68 g H₂O₂ give 22.7 L O₂ at STP", "1 L of solution gives 45.4 L O₂ → mass H₂O₂ = 68 × 45.4 / 22.7 = 136 g",
          "Strength = 136 g L⁻¹ ≈ 136 g per 1000 g → 13.6 % (book’s approximation)"], "13.6 % by mass")
N.h2("3.5 Lithium aluminium hydride, LiAlH₄ (LAH)")
N.bullets(["<b>Preparation:</b> " + E["lah"], "<b>Properties:</b> colourless solid; reacts violently with water and even moisture.",
           "<b>Uses:</b> source of hydride ion – reducing agent in organic synthesis (esters RCOOR′ and acids RCOOH → primary alcohols RCH₂OH in dry ether); preparation of phosphine: " + E["ph3"] + " (book prints AlCl₃ + LiCl without coefficients)."])

N.h1("Exercise – Short Answers")
N.table([["Q", "Answer"], ["1A", "Section 1.2 table"], ["1B", "low ΔᵢH → strong tendency to lose electron → strong reducing agents"], ["1C", "large size, low Zeff; size increases down the group"],
         ["1D", "ammoniated electrons and ammoniated cations carry current"], ["1E", "Be²⁺ very small, high polarising power → covalent (Fajans); Mg²⁺ larger → ionic"],
         ["1F", "Li reacts slowly (high ΔᵢH, small size); Na reacts vigorously, highly exothermic, H₂ catches fire"],
         ["2A", E["sv3"] + " (after NH₃ + CO₂ → NH₄HCO₃)"], ["2B", E["p3"] + ";  " + E["p3b"]], ["2C", E["mgo"] + ";  " + E["mgn"]], ["2D", E["beo1"] + ";  " + E["beo2"]],
         ["3A", "both form oxide + nitride with air; carbonates decompose to oxide + CO₂; chlorides deliquescent hydrates (Table above)"], ["3B", "Section 1.4 – three stages (water-gas, shift, CO₂ scrubbing)"],
         ["3C", "Washing soda: " + E["soft"] + ";  " + E["softm"]], ["3D", "Protium, deuterium, tritium (fig. 1); tritium radioactive"],
         ["4", "A. Li  B. hydrogen  C. francium  D. K⁺  E. LiAlH₄"], ["5", "A–c (H-3)  B–a (Rb – group 1; others group 2)  C–c (BeCl₂)  D–b (loses H₂O)"]], widths=[1.8, 15.2])
N.shade_header()

N.h1("Quick Revision")
N.table([["Item", "Key fact"], ["H in universe", "70 % by mass"], ["H–H bond energy", "436 kJ mol⁻¹"], ["Tritium t½", "12.4 years, β emitter"], ["Water-gas", "CO + H₂ (syngas)"],
         ["Shift catalyst", "iron chromate, 673 K"], ["Superoxide", "KO₂ (O₂ generator)"], ["Strongest reducing alkali metal", "Li (E° −3.04 V)"], ["Blue NH₃ solution", "ammoniated electron"],
         ["Diagonal pairs", "Li–Mg, Be–Al"], ["Solvay", "NaHCO₃ precipitates; heat → Na₂CO₃"], ["Castner–Kellner", "Hg cathode, NaOH"], ["100 volume H₂O₂", "≈ 30 %"]], widths=[6, 11])
N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Radioactive isotope of hydrogen", ["protium", "deuterium", "tritium", "none"], "c"), ("Water-gas is", ["CO + H₂", "CO₂ + H₂", "CO + N₂", "CH₄ + H₂"], "a"),
        ("Product of K burning in excess O₂", ["K₂O", "K₂O₂", "KO₂", "KOH"], "c"), ("Element that does not react with water", ["Mg", "Be", "Ca", "Ba"], "b"),
        ("Diagonal relationship exists between", ["Li and Na", "Be and Mg", "Li and Mg", "B and Al"], "c"), ("Blue colour of Na in liquid NH₃ is due to", ["Na⁺", "ammoniated electron", "NH₂⁻", "N₂"], "b"),
        ("Solvay process manufactures", ["NaOH", "Na₂CO₃", "NaHCO₃ only", "K₂CO₃"], "b"), ("Cathode in Castner–Kellner cell", ["graphite", "iron", "mercury", "platinum"], "c"),
        ("Antichlor is", ["H₂O₂", "NaOH", "CaCO₃", "LiAlH₄"], "a"), ("Amphoteric oxide", ["MgO", "BeO", "CaO", "Na₂O"], "b"), ("Strongest reducing agent among alkali metals in water", ["Li", "Na", "K", "Cs"], "a"),
        ("% of 20 volume H₂O₂ is about", ["3 %", "6 %", "10 %", "30 %"], "b")])
N.answer_key()
assert round(68 * 20 / 22.7 / 10, 0) == 6
N.coverage(["dihydrogen", "70 %", "tenth", "proton", "Harvard", "Problem 8.1", "Deuterium", "Tritium", "12.4 years", "water-gas", "syngas", "shift reaction", "sodium arsenite",
    "barium hydroxide", "436", "vanaspati", "rocket fuel", "Madame Curie", "Li₂O", "peroxide", "superoxide", "KO₂", "ammoniated electron", "bronze", "Problem 8.6",
    "diagonal relationship", "Li₃N", "Lewis acid", "Cl bridges", "chlorophyll", "apatite", "Problem 8.7", "Solvay", "soda-ash", "Castner–Kellner", "amalgam", "mercerising",
    "chalk", "flux", "Merck", "peroxydisulfuric", "2-ethylanthraquinol", "100 volume", "antichlor", "Problem 8.8", "LiAlH₄", "phosphine"])
out = os.path.join(ROOT, "NOTES", "C11_Ch08_Group_1_and_2", "C11_Ch08_Elements_of_Groups_1_and_2_Notes.docx")
print(N.save(out, "Elements of Groups 1 and 2 – Notes"))
