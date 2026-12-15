"""Gurukul NOTES – Std 10 Science & Technology Part 1, Ch 3 Chemical Reactions and Equations.
Every equation goes through nf.eq(), which asserts atom (and charge) balance."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nf
import n03_s1_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
E = nf.eq


def unbal(lhs, rhs):
    """Show an UNBALANCED skeleton equation (asserts it really is unbalanced)."""
    try: nf.check(lhs, rhs); raise SystemExit(f"expected unbalanced: {lhs} -> {rhs}")
    except AssertionError: pass
    return " + ".join(nf.rich(x) for x in lhs) + " → " + " + ".join(nf.rich(x) for x in rhs)


N = Notes("SCIENCE & TECHNOLOGY – I", "Ch3", class_label="10")
N.title("Chapter 3 : Chemical Reactions and Equations", "Complete notes for SSC Board  •  with CET / NEET / JEE foundation points")
N.box("key", "Chapter at a glance", ["Physical and chemical changes  •  Chemical reaction, reactants and products",
      "Word equation and chemical equation  •  Rules of writing a chemical equation  •  Balancing by trial and error (law of conservation of mass)",
      "Types: combination, decomposition, displacement, double displacement  •  Endothermic and exothermic processes / reactions",
      "Rate of reaction and its five factors (nature, particle size, concentration, temperature, catalyst)",
      "Oxidation, reduction, oxidants, reductants, nascent oxygen, redox reactions (oxygen, hydrogen and electron definitions)",
      "Corrosion (rusting – electrochemical) and rancidity"])
N.box("remember", "Can you recall?", ["Molecules of elements contain one kind of atom (monoatomic He, diatomic O<sub>2</sub>, polyatomic S<sub>8</sub>); molecules of compounds contain two or more kinds of atoms.",
      "<b>Valency</b> = combining capacity of an element = number of electrons lost, gained or shared to complete the octet.",
      "Molecular formula of a compound is written by <b>cross-multiplying valencies</b> of the ions/radicals (e.g. Al<sup>3+</sup> and O<sup>2–</sup> → Al<sub>2</sub>O<sub>3</sub>).",
      "Atoms form bonds to attain a <b>complete octet</b> by giving, taking or sharing electrons."])

# ---------------- 1 ----------------
N.h1("1. Physical Change and Chemical Change")
N.table([["Physical change", "Chemical change"],
         ["Only the <b>state</b> (or shape/size) of matter changes; <b>composition remains the same</b>.", "<b>Composition changes</b>; new substances with new properties are formed."],
         ["Caused by change in parameters such as temperature, pressure.", "Bonds in reactants break and new bonds form."],
         ["Often <b>temporary / reversible</b> (ice ⇌ water).", "Usually <b>permanent</b> (curd cannot become milk)."],
         ["No new substance is formed.", "One or more chemical reactions take place."]], widths=[8.5, 8.5])
N.shade_header()
N.h2("Some common phenomena (Table 3.1) – answers")
N.table([["Phenomenon", "Change"], ["1. Ice → water", "Physical"], ["2. Cooking of food", "Chemical"], ["3. Ripening of fruit", "Chemical"],
         ["4. Milk → curd", "Chemical"], ["5. Evaporation of water", "Physical"], ["6. Digestion of food in stomach", "Chemical"],
         ["7. Naphthalene balls become smaller in air (sublimation)", "Physical"], ["8. Shahabad / Kadappa tile stained by lemon juice (acid reacts with CaCO<sub>3</sub>)", "Chemical"],
         ["9. Glass object breaks on falling", "Physical"]], widths=[12.0, 5.0])
N.shade_header()
N.h2("Try this – observation table (Activities 1–5)")
N.table([["Activity", "Observation", "Gas?", "Temp.", "Nature"],
         ["1. Heat lime stone powder strongly", "White powder (CaO) remains", "Yes – CO<sub>2</sub>", "(heat supplied)", "Chemical"],
         ["2. Zinc dust + CuSO<sub>4</sub> solution", "Blue → colourless; reddish Cu deposits", "No", "Rises", "Chemical"],
         ["3. K<sub>2</sub>CrO<sub>4</sub> + barium salt solution*", "Yellow precipitate (BaCrO<sub>4</sub>)", "No", "No marked change", "Chemical"],
         ["4. Na<sub>2</sub>CO<sub>3</sub> + CaCl<sub>2</sub> solution", "White precipitate (CaCO<sub>3</sub>)", "No", "No marked change", "Chemical"],
         ["5. Heat phthalic anhydride (funnel on top)", "Vapours form crystals on the funnel (sublimation)", "No", "–", "Physical"]], widths=[4.6, 5.0, 2.2, 2.6, 2.6])
N.shade_header()
N.para("<i>*The textbook prints ‘barium sulphate solution’; BaSO<sub>4</sub> is insoluble, so a soluble barium salt such as <b>barium chloride</b> is used in practice.</i>", indent=0.5, size=10)
for line in [E(["K2CrO4", "BaCl2"], ["BaCrO4↓", "2KCl"], note="yellow ppt – double displacement"),
             E(["Na2CO3", "CaCl2"], ["CaCO3↓", "2NaCl"], note="white ppt – double displacement")]:
    N.para(line, indent=1.0, after=1)

# ---------------- 2 ----------------
N.h1("2. Chemical Reaction and Chemical Equation")
N.box("def", "Definitions", ["<b>Chemical reaction:</b> a process in which some substances undergo <b>bond breaking</b> and are transformed into <b>new substances</b> by formation of new bonds.",
      "<b>Reactants:</b> substances taking part in a reaction.   <b>Products:</b> substances formed by the reaction.",
      "Example: combustion of coal – carbon and oxygen (reactants) form carbon dioxide (product): " + E(["C", "O2"], ["CO2"]),
      "<b>Word equation:</b> reaction written in words.  <b>Chemical equation:</b> reaction written in condensed form using chemical formulae."])
N.para("Word equation:  Aqueous copper sulphate + zinc dust → aqueous zinc sulphate + copper", indent=0.5, after=1)
N.para("Chemical equation:  " + E(["CuSO4", "Zn"], ["ZnSO4", "Cu"]), indent=0.5, after=1)
N.bullets(["Blue CuSO<sub>4</sub> solution becomes <b>colourless</b> ZnSO<sub>4</sub>; reddish copper particles appear. Products have totally different properties.",
           "The <b>ionic bond in CuSO<sub>4</sub> breaks</b> and the <b>ionic bond in ZnSO<sub>4</sub> forms</b>."])
N.h2("Rules (conventions) for writing a chemical equation")
N.numbered(["<b>Reactants on the left</b>, <b>products on the right</b>; an <b>arrow</b> pointing towards the products shows the direction of the reaction.",
            "Two or more reactants (or products) are joined by a <b>plus sign (+)</b>.",
            "<b>Physical states</b> are shown in brackets: (s) solid, (l) liquid, (g) gas, (aq) aqueous solution. A gaseous product may be shown by an <b>upward arrow ↑</b>; an insoluble precipitate by a <b>downward arrow ↓</b>.   " + E(["CuSO4(aq)", "Zn(s)"], ["ZnSO4(aq)", "Cu(s)"]),
            "Heat supplied from outside is shown by <b>Δ</b> above the arrow; heat released is written as ‘+ Heat’ on the product side.   " + E(["CaCO3(s)"], ["CaO(s)", "CO2↑"], "Δ") + ";   " + E(["CuSO4(aq)", "Zn(s)"], ["ZnSO4(aq)", "Cu(s)"]) + " + Heat",
            "Conditions such as <b>temperature, pressure, catalyst</b> are written above / below the arrow:  Vegetable oil (l) + H<sub>2</sub>(g) —60 °C, Ni catalyst→ Vanaspati ghee (s).",
            "<b>Special information or names</b> (concentrated/dilute, colour) are written below the formulae."])
N.para(E(["Cu(s)", "4HNO3(aq)"], ["Cu(NO3)2(aq)", "2NO2(g)", "2H2O(l)"], note="concentrated HNO₃ – reddish-brown poisonous NO₂"), indent=1.0, after=1)
N.para(E(["3Cu(s)", "8HNO3(aq)"], ["3Cu(NO3)2(aq)", "2NO(g)", "4H2O(l)"], note="dilute HNO₃ – nitric oxide"), indent=1.0, after=2)
N.box("exam", "Textbook notes", ["In eq. (4) the textbook calls CaO ‘slaked lime’; CaO is <b>quick lime</b> and Ca(OH)<sub>2</sub> is <b>slaked lime</b>. Similarly, in Activity 3 of combination reactions, the pieces added to water are quick lime (CaO)."])

# ---------------- 3 ----------------
N.h1("3. Balancing a Chemical Equation")
N.activity("NaCl + AgNO₃ in a closed flask (law of conservation of mass)", ["Take NaCl solution in a conical flask and AgNO<sub>3</sub> solution in a test tube hung inside by a thread; close with a rubber cork and <b>weigh</b>.",
           "Tilt the flask to mix; a <b>white insoluble precipitate</b> of AgCl forms. Weigh again – <b>the mass does not change</b>.",
           "Silver nitrate + Sodium chloride → Silver chloride + Sodium nitrate:   " + E(["AgNO3(aq)", "NaCl(aq)"], ["AgCl↓", "NaNO3(aq)"], note="white ppt")])
N.figure(fig["conservation"], 9.0, "Reaction of NaCl with AgNO₃ in a closed flask – mass is conserved")
N.table([["Element", "Ag", "N", "O", "Na", "Cl"], ["Atoms in reactants", "1", "1", "3", "1", "1"], ["Atoms in products", "1", "1", "3", "1", "1"]], widths=[4.2] + [2.0] * 5)
N.shade_header()
N.box("def", "Balanced and unbalanced equation", ["<b>Balanced equation:</b> the number of atoms of each element is the <b>same on both sides</b>.  <b>Unbalanced (skeleton) equation:</b> not the same.",
      "<b>Always remember:</b> the total mass of each element in the reactants equals that in the products – <b>law of conservation of mass</b>. Hence every equation must be balanced.",
      "<b>Do you know?</b> Silver nitrate is used in <b>voters’ ink</b> (also in photography, silvering of mirrors, as an antiseptic and as a laboratory reagent for chloride ions)."])
N.derivation("Steps in balancing (trial and error) – Sodium hydroxide + Sulphuric acid → Sodium sulphate + Water", [
    "<b>Step I – write the skeleton equation:</b>  " + unbal(["NaOH", "H2SO4"], ["Na2SO4", "H2O"]),
    "<b>Step II – count atoms:</b>  Na 1 / 2;  O 5 / 5;  H 3 / 2;  S 1 / 1  → not balanced.",
    "<b>Step III – start with the compound having the maximum number of atoms</b> (Na<sub>2</sub>SO<sub>4</sub> or H<sub>2</sub>SO<sub>4</sub> – 7 atoms each). Choose Na<sub>2</sub>SO<sub>4</sub> and balance <b>sodium</b>: put factor 2 before NaOH (<b>never change a formula</b> – NaOH cannot be written Na<sub>2</sub>OH):  " + unbal(["2NaOH", "H2SO4"], ["Na2SO4", "H2O"]),
    "Now Na 2/2, S 1/1 but O 6/5 and H 4/2. Balance <b>hydrogen</b> first (needs a smaller factor): put 2 before H<sub>2</sub>O.",
    "<b>Step IV – check and write the final balanced equation:</b>  " + E(["2NaOH", "H2SO4"], ["Na2SO4", "2H2O"]) + "   (Na 2/2, O 6/6, H 4/4, S 1/1 ✔)"])
N.box("exam", "Use your brain power – answers", [
      "<b>1(a)</b> Eq. (6): reactants – vegetable oil and hydrogen; product – vanaspati ghee.",
      "<b>1(b)</b> " + unbal(["N2", "H2"], ["NH3"]) + " → balance N: 2NH<sub>3</sub> (N 2/2, H 2/6) → balance H: 3H<sub>2</sub> → " + E(["N2(g)", "3H2(g)"], ["2NH3(g)"]),
      "<b>2.</b> " + E(["CaCl2", "H2SO4"], ["CaSO4", "2HCl"]),
      "<b>3.</b> " + E(["SO2(g)", "2H2S(g)"], ["3S(s)", "2H2O(l)"]) + ";   " + E(["2Ag(s)", "2HCl(aq)"], ["2AgCl(s)", "H2(g)"]) + "  <i>(equation as given in the textbook)</i>"])

# ---------------- 4 ----------------
N.h1("4. Types of Chemical Reactions")
N.para("Classified according to the nature and number of reactants and products. In every reaction some bonds break and new bonds form.", indent=0.5)
N.figure(fig["types"], 15.0, "Four basic types of chemical reactions")
N.h2("(1) Combination reaction")
N.box("def", "Definition", ["When <b>two or more reactants combine to form a single product</b>, it is a combination reaction."])
N.bullets(["<b>Activity 1:</b> heat HCl in a test tube; hold a glass rod dipped in ammonia solution at the mouth → <b>white smoke</b>. NH<sub>3</sub> gas and HCl vapours form ammonium chloride (gas first, then solid on cooling).   " + E(["NH3(g)", "HCl(g)"], ["NH4Cl(s)"]),
           "<b>Activity 2:</b> burn a magnesium ribbon (held in tongs) → <b>white powder of MgO</b>, a single product.   " + E(["2Mg", "O2"], ["2MgO"]),
           "<b>Activity 3:</b> add pieces of quick lime (CaO) to water → Ca(OH)<sub>2</sub> with a <b>large amount of heat</b>.   " + E(["CaO", "H2O"], ["Ca(OH)2"]) + " + Heat",
           "More: " + E(["H2O(l)", "CO2(g)"], ["H2CO3(aq)"]) + ";   " + E(["N2", "3H2"], ["2NH3"]) + ";   " + E(["Fe", "S"], ["FeS"])])
N.para("<b>Use your brain power:</b> reactions (12), (13), (14) have 2 reactants each; molecules of reactants: 2, 3 and 2 respectively; each forms <b>one</b> product.", indent=0.5, size=10.5)
N.h2("(2) Decomposition reaction")
N.box("def", "Definition", ["The reaction in which <b>a single reactant gives two or more products</b> is a decomposition reaction."])
N.bullets(["<b>Heating sugar</b> → burnt black substance (carbon) and water:   " + E(["C12H22O11"], ["12C", "11H2O"], "heat"),
           "<b>Heating calcium carbonate</b> → CO<sub>2</sub> turns freshly prepared lime water milky; CaO remains in the tube.   " + E(["CaCO3(s)"], ["CaO(s)", "CO2↑"], "Δ") + ";   " + E(["Ca(OH)2", "CO2"], ["CaCO3↓", "H2O"], note="milkiness"),
           "<b>Hydrogen peroxide</b> decomposes slowly by itself:   " + E(["2H2O2(l)"], ["2H2O(l)", "O2↑"]),
           "<b>Electrolysis of acidulated water</b> (by electrical energy):   " + E(["2H2O(l)"], ["2H2↑", "O2↑"], "electrical energy"),
           "Also: " + E(["2KClO3"], ["2KCl", "3O2"], "Δ") + ";   " + E(["2AgCl(s)"], ["2Ag(s)", "Cl2(g)"], "sunlight") + "  (photochemical)"])
N.figure(fig["limestone"], 12.0, "Decomposition of calcium carbonate – CO₂ turns lime water milky")
N.box("def", "Thermal, electrolytic and photolytic decomposition", ["Decomposition may be brought about by <b>heat</b> (thermal), <b>electricity</b> (electrolysis) or <b>light</b> (photolysis).",
      "In nature, <b>organic waste is decomposed by micro-organisms</b> to form <b>manure and biogas</b>; biogas is used as a fuel."])
N.h2("(3) Displacement reaction")
N.box("def", "Definition", ["The reaction in which the place of the ion of a <b>less reactive element</b> in a compound is taken by a <b>more reactive element</b> by formation of its own ions."])
N.bullets(["Zinc dust in blue CuSO<sub>4</sub> → colourless ZnSO<sub>4</sub> + copper + heat. Zn atoms form Zn<sup>2+</sup> ions which take the place of Cu<sup>2+</sup>; Cu<sup>2+</sup> ions become Cu atoms. <b>Zn displaces Cu.</b>",
           "Iron and lead also displace copper (answers to ‘Use your brain power’):",
           E(["CuSO4(aq)", "Fe(s)"], ["FeSO4(aq)", "Cu(s)"], note="iron(II) sulphate / ferrous sulphate + copper"),
           E(["CuSO4(aq)", "Pb(s)"], ["PbSO4", "Cu(s)"], note="lead sulphate + copper"),
           "Reactivity of metals is studied in the chapter on Metallurgy (K > Na > Ca > Mg > Al > Zn > Fe > Pb > H > Cu > Hg > Ag > Au)."])
N.h2("(4) Double displacement reaction")
N.box("def", "Definition", ["The reaction in which the <b>ions in the reactants are exchanged</b> to form a <b>precipitate</b> is a double displacement reaction."])
N.bullets(["AgNO<sub>3</sub> + NaCl: Ag<sup>+</sup> and Na<sup>+</sup> exchange partners → white ppt of AgCl (eq. 9).",
           "Activity 3 (answers): <b>yellow</b> precipitate of <b>barium chromate</b>;  " + E(["K2CrO4(aq)", "BaCl2(aq)"], ["BaCrO4↓", "2KCl(aq)"]) + " – a <b>double displacement</b> reaction.",
           E(["BaCl2(aq)", "ZnSO4(aq)"], ["BaSO4↓", "ZnCl2(aq)"], note="white ppt"),
           E(["BaCl2(aq)", "H2SO4(aq)"], ["BaSO4↓", "2HCl(aq)"], note="white ppt"),
           "Neutralisation is also a double displacement: " + E(["HCl", "NaOH"], ["NaCl", "H2O"])])

# ---------------- 5 ----------------
N.h1("5. Endothermic and Exothermic Processes and Reactions")
N.table([["", "Endothermic", "Exothermic"], ["Meaning", "Heat is <b>absorbed</b> from the surroundings (or supplied continuously)", "Heat is <b>given out</b> to the surroundings"],
         ["Temperature of surroundings / solution", "Falls", "Rises"],
         ["Physical processes", "Melting of ice; dissolving KNO<sub>3</sub> in water", "Freezing of water; dissolving NaOH in water; diluting conc. H<sub>2</sub>SO<sub>4</sub>"],
         ["Chemical reactions", E(["CaCO3(s)"], ["CaO(s)", "CO2(g)"], "Δ") + "; decomposition of KClO<sub>3</sub>", E(["CaO(s)", "H2O(l)"], ["Ca(OH)2(aq)"]) + " + heat; neutralisation; combustion"]],
        widths=[3.8, 6.6, 6.6])
N.shade_header()
N.activity("dissolving KNO₃ and NaOH", ["Take 100 mL water in each of two <b>plastic bottles</b> (plastic is a heat insulator, so heat is not lost) and note the temperature.",
           "Add 5 g potassium nitrate (KNO<sub>3</sub>) to one and 5 g NaOH (corrosive – handle with teacher) to the other; shake and note temperatures.",
           "KNO<sub>3</sub> solution becomes <b>colder</b> → endothermic. NaOH solution becomes <b>hotter</b> → exothermic."])
N.figure(fig["bottles"], 9.5, "Endothermic and exothermic dissolution")
N.box("key", "Why acid is added to water (and never water to acid)", ["Dilution of concentrated H<sub>2</sub>SO<sub>4</sub> is <b>highly exothermic</b>. If water is poured into the acid, the small amount of water boils instantly and acid splashes out – an accident.",
      "So <b>concentrated acid is added slowly, a little at a time, to water with constant stirring</b> in a glass container – only a little heat is released at a time."])
N.box("exam", "Use your brain power – dissolution vs chemical reaction", ["In <b>dissolution</b> no new substance is formed – the solute only spreads in the solvent (physical change; it can be recovered by evaporation).",
      "In a <b>chemical reaction</b> new substances with new properties are formed.",
      "<b>NaOH in water vs CaO in water (Ex. 2e):</b> both are <b>exothermic</b>; but NaOH only dissolves (physical) while CaO reacts to form a new substance Ca(OH)<sub>2</sub> (chemical)."])

# ---------------- 6 ----------------
N.h1("6. Rate of Chemical Reaction")
N.bullets(["<b>Can you tell? – classification:</b> <b>Fast reactions</b> – cooking gas burning on ignition, effervescence of baking soda with dilute acid, white ppt with dilute H<sub>2</sub>SO<sub>4</sub> and BaCl<sub>2</sub>.  <b>Slow reactions</b> – rusting of iron, erosion of rocks to form soil, formation of alcohol from glucose with yeast.",
           "Different reactions have different rates; the same reaction has a different rate under different conditions – milk sets into curd <b>slowly in winter</b> and <b>quickly in summer</b>."])
N.h2("Factors affecting the rate of a chemical reaction")
N.numbered([
    "<b>Nature of reactants:</b> Al and Zn both give H<sub>2</sub> with dilute HCl, but <b>Al reacts faster</b> because Al is more reactive than Zn.   " + E(["2Al", "6HCl"], ["2AlCl3", "3H2↑"]) + ";   " + E(["Zn", "2HCl"], ["ZnCl2", "H2↑"]),
    "<b>Size of particles:</b> equal masses of Shahabad tile <b>pieces</b> and <b>powder</b> with 10 mL dilute HCl – CO<sub>2</sub> effervescence is <b>slow with pieces, fast with powder</b>. Smaller particles → larger surface area → higher rate.   " + E(["CaCO3", "2HCl"], ["CaCl2", "H2O", "CO2↑"]),
    "<b>Concentration of reactants:</b> concentrated HCl reacts with CaCO<sub>3</sub> powder faster than dilute HCl. Rate is proportional to concentration.",
    "<b>Temperature:</b> lime water does not turn milky before heating lime stone (rate is zero at room temperature); on heating, CO<sub>2</sub> is evolved. Rate increases with temperature.",
    "<b>Catalyst:</b> KClO<sub>3</sub> decomposes slowly on heating; the rate is not increased by reducing particle size or raising temperature, but it decomposes <b>rapidly in presence of MnO<sub>2</sub></b>, which itself undergoes no chemical change.   " + E(["2KClO3"], ["2KCl", "3O2↑"], "Δ, MnO₂")])
N.figure(fig["rate"], 9.0, "Effect of particle size on the rate of reaction")
N.box("def", "Catalyst", ["<b>The substance in whose presence the rate of a chemical reaction increases, without itself undergoing any chemical change, is called a catalyst.</b>",
      "Decomposition of H<sub>2</sub>O<sub>2</sub> is slow at room temperature but fast on adding <b>MnO<sub>2</sub></b> powder (Ex. 2b: add MnO<sub>2</sub>, warm it, or use a more concentrated solution)."])
N.box("remember", "Do you know?", ["One or more reactions take place in every chemical change; some are fast, some slow. <b>Strong acid and strong base react instantaneously.</b>",
      "<b>Enzymes</b> increase the rate of physiological reactions in our body.",
      "Food stays fresh longer in a <b>refrigerator</b> – low temperature lowers the rate of decomposition.",
      "Vegetables cook faster in oil than in water (higher temperature).  Fast reactions make chemical factories profitable.",
      "Rate is important for the environment too: the <b>ozone layer</b> (protects us from the Sun’s UV radiation) depends on the rate of production and destruction of ozone molecules."])

# ---------------- 7 ----------------
N.h1("7. Oxidation and Reduction")
N.h2("Oxidation")
N.box("def", "Oxidation (oxygen–hydrogen definition)", ["The reaction in which a reactant <b>combines with oxygen</b> or <b>loses hydrogen</b> is called oxidation."])
N.bullets([E(["2Mg", "O2"], ["2MgO"]) + "  and  " + E(["C", "O2"], ["CO2"]) + "  – addition of oxygen",
           E(["MgH2"], ["Mg", "H2"]) + "  and  CH<sub>3</sub>–CH<sub>3</sub> → CH<sub>2</sub>=CH<sub>2</sub> + H<sub>2</sub>  – removal of hydrogen"])
nf.check(["C2H6"], ["C2H4", "H2"])
N.bullets(["<b>Oxidants (oxidising agents)</b> are substances that bring about oxidation by making oxygen available. Acidified potassium dichromate oxidises ethyl alcohol to acetic acid:",
           "CH<sub>3</sub>–CH<sub>2</sub>–OH + 2[O] —K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub>/H<sub>2</sub>SO<sub>4</sub>→ CH<sub>3</sub>–COOH + H<sub>2</sub>O   (ethyl alcohol → acetic acid)"])
nf.check(["CH3CH2OH", "2[O]"], ["CH3COOH", "H2O"])
N.box("def", "Do you know? – common oxidants and nascent oxygen", ["K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub>/H<sub>2</sub>SO<sub>4</sub> and KMnO<sub>4</sub>/H<sub>2</sub>SO<sub>4</sub> are common oxidants; H<sub>2</sub>O<sub>2</sub> is a mild oxidant; ozone (O<sub>3</sub>) is also an oxidant.",
      "<b>Nascent oxygen [O]</b> is the state before the formation of the O<sub>2</sub> molecule – the reactive form of oxygen generated by oxidants:",
      E(["O3"], ["O2", "[O]"]) + ";   " + E(["H2O2"], ["H2O", "[O]"]),
      E(["K2Cr2O7", "4H2SO4"], ["K2SO4", "Cr2(SO4)3", "4H2O", "3[O]"]),
      E(["2KMnO4", "3H2SO4"], ["K2SO4", "2MnSO4", "3H2O", "5[O]"])])
N.box("exam", "Use your brain power – answers", ["Oxidant used for purification of drinking water: <b>chlorine</b> (bleaching powder) or <b>ozone</b>.",
      "KMnO<sub>4</sub> is used when cleaning water tanks because it is a strong <b>oxidant</b> that kills germs (disinfectant) and oxidises organic impurities."])
N.h2("Oxidation as loss of electrons")
N.para(E(["2KMnO4", "10FeSO4", "8H2SO4"], ["K2SO4", "2MnSO4", "5Fe2(SO4)3", "8H2O"]), indent=0.5, after=1)
N.bullets(["FeSO<sub>4</sub> is oxidised by acidified KMnO<sub>4</sub> to Fe<sub>2</sub>(SO<sub>4</sub>)<sub>3</sub>.  Ionic form: 2Fe<sup>2+</sup> + 2SO<sub>4</sub><sup>2–</sup> → 2Fe<sup>3+</sup> + 3SO<sub>4</sub><sup>2–</sup> (the extra sulphate comes from H<sub>2</sub>SO<sub>4</sub>).",
           "Net ionic reaction: " + E(["Fe^2+"], ["Fe^3+", "e^-"], note="ferrous → ferric") + " – the positive charge increases by one; the ferrous ion <b>loses one electron</b>.",
           "<b>Oxidation means losing one or more electrons.</b>"])
N.h2("Reduction")
N.box("def", "Reduction", ["The reaction in which a reactant <b>gains hydrogen</b> or <b>loses oxygen</b> is called reduction. In terms of electrons, <b>reduction means gaining one or more electrons</b>.",
      "The substance that brings about reduction is a <b>reductant (reducing agent)</b>.",
      "<b>Can you tell?</b> Vegetable oil + H<sub>2</sub> → vanaspati ghee (eq. 6) is a <b>reduction (hydrogenation)</b> – the oil gains hydrogen."])
N.bullets(["Hydrogen passed over <b>black copper oxide</b> → <b>reddish layer of copper</b>:  " + E(["CuO", "H2"], ["Cu", "H2O"], "Δ"),
           "CuO loses oxygen → <b>reduced</b>; H<sub>2</sub> gains oxygen → <b>oxidised</b>. <b>H<sub>2</sub> is the reductant, CuO is the oxidant.</b>"])
N.figure(fig["redox"], 11.0, "Redox reaction: reduction of CuO and oxidation of H₂ occur together")
N.box("key", "Redox reaction", ["Oxidation and reduction <b>occur simultaneously</b>: the reductant is oxidised by the oxidant and the oxidant is reduced by the reductant.",
      "<b>Redox reaction = Reduction + Oxidation.</b>",
      "In terms of charge: <b>increase in positive charge (or decrease in negative charge) = oxidation</b>; decrease in positive charge (or increase in negative charge) = reduction.   Fe ⇌ FeO ⇌ Fe<sub>2</sub>O<sub>3</sub> (forward oxidation, backward reduction)."])
N.table([["Process", "Oxygen", "Hydrogen", "Electrons", "Positive charge"], ["Oxidation", "Gain", "Loss", "Loss", "Increases"], ["Reduction", "Loss", "Gain", "Gain", "Decreases"]], widths=[3.4, 3.4, 3.4, 3.4, 3.4])
N.shade_header()
N.box("exam", "Use your brain power – answers", [
      "<b>(27)</b> " + E(["2H2S", "SO2"], ["3S", "2H2O"]) + " – reductant <b>H<sub>2</sub>S</b> (loses H), oxidant <b>SO<sub>2</sub></b> (loses O).",
      "<b>(28)</b> " + E(["MnO2", "4HCl"], ["MnCl2", "2H2O", "Cl2"]) + " – reductant <b>HCl</b> (loses H → Cl<sub>2</sub>), oxidant <b>MnO<sub>2</sub></b> (loses O).",
      "<b>Reduction</b> means gaining electrons:  " + E(["Fe^3+", "e^-"], ["Fe^2+"]),
      "<b>Think about it:</b> aluminium utensils lose lustre because Al reacts with oxygen of air to form a dull layer of aluminium oxide:  " + E(["4Al", "3O2"], ["2Al2O3"])])
N.box("def", "Do you know?", ["A redox reaction takes place during <b>cellular respiration</b>; the enzyme <b>cytochrome C oxidase</b> helps the transport of electrons."])

# ---------------- 8 ----------------
N.h1("8. Corrosion")
N.activity("conditions for rusting", ["Four test tubes with an iron nail each: (1) boiled water with an oil layer (no air), (2) salt water, (3) only (moist) air, (4) air dried by anhydrous calcium chloride, corked.",
           "After a few days: nails in tubes 1 and 4 remain as before; nail in tube 3 rusts; nail in tube 2 rusts the most.",
           "<b>Conclusion:</b> both <b>water and air (oxygen)</b> are necessary for rusting; <b>salt speeds it up</b>."])
N.figure(fig["rusting"], 14.0, "Experiment to study the conditions of rusting")
N.bullets(["New vehicles are shiny; old vehicles look dull with a <b>reddish layer – rust</b>, Fe<sub>2</sub>O<sub>3</sub>·xH<sub>2</sub>O.",
           "Rust is <b>not</b> formed by simple reaction of oxygen with iron; it is an <b>electrochemical</b> reaction. Different regions of the iron surface act as <b>anode</b> and <b>cathode</b>."])
N.derivation("Mechanism of rusting", [
    "<b>1. Anode (oxidation):</b>  " + E(["Fe(s)"], ["Fe^2+(aq)", "2e^-"]),
    "<b>2. Cathode (reduction):</b>  " + E(["O2(g)", "4H^+(aq)", "4e^-"], ["2H2O(l)"]),
    "<b>3.</b> Fe<sup>2+</sup> ions migrate from the anode region and are further oxidised to Fe<sup>3+</sup> (by dissolved oxygen):  " + E(["4Fe^2+", "O2", "4H^+"], ["4Fe^3+", "2H2O"]),
    "<b>4.</b> Fe<sup>3+</sup> forms the reddish hydrated oxide – <b>rust</b> – which collects on the surface:  " + E(["2Fe^3+(aq)", "4H2O(l)"], ["Fe2O3·H2O(s)", "6H^+(aq)"])])
N.figure(fig["rust_cell"], 14.0, "Rusting of iron under a water drop – an electrochemical cell")
N.box("def", "Corrosion", ["Oxidation of metals by components of the atmosphere (air, moisture, gases), resulting in their damage, is called <b>corrosion</b>. Rusting is corrosion of iron. (Prevention – painting, oiling, galvanizing with <b>zinc</b>, tinning, alloying – is studied in Metallurgy.)",
      "<b>Find out:</b> blackened silver (Ag<sub>2</sub>S layer) is cleaned with toothpaste or with baking soda and aluminium foil in hot water; greenish patina on brass/copper (basic copper carbonate) is removed with tamarind or lemon juice (acid)."])

# ---------------- 9 ----------------
N.h1("9. Rancidity")
N.bullets(["Old, left-over cooking oil, or oil/ghee and fried food kept for a long time, undergoes <b>air oxidation</b> and develops a <b>foul odour and changed taste</b> – this is <b>rancidity</b>.",
           "<b>Prevention:</b> add <b>antioxidants</b>; store in <b>air tight containers</b> (Ex. 4d); keep in a refrigerator; flush packets with nitrogen (chips packets)."])

# ---------------- exercise ----------------
N.h1("Textbook Exercise – Answer Points")
N.bullets(sym="▪", items=[
    "<b>Q1.</b> (a) <b>zinc</b> – galvanizing; zinc is more reactive and protects iron.  (b) <b>oxidation</b> – Fe<sup>2+</sup> loses an electron to become Fe<sup>3+</sup>.  (c) <b>electrolysis</b> – water decomposes into H<sub>2</sub> and O<sub>2</sub> by electric current.  (d) <b>double displacement</b> – ions exchange to give white ppt of BaSO<sub>4</sub>.",
    "<b>Q2a.</b> Redox reaction, e.g. CuO + H<sub>2</sub> → Cu + H<sub>2</sub>O (CuO reduced, H<sub>2</sub> oxidised).  <b>2b.</b> Add MnO<sub>2</sub> catalyst / raise temperature / increase concentration.  <b>2c.</b> Reactants and products – C + O<sub>2</sub> → CO<sub>2</sub>.  <b>2d.</b> Oxidation: gain of O or loss of H (2Mg + O<sub>2</sub> → 2MgO; MgH<sub>2</sub> → Mg + H<sub>2</sub>); reduction: loss of O or gain of H (CuO + H<sub>2</sub> → Cu + H<sub>2</sub>O; oil + H<sub>2</sub> → ghee).  <b>2e.</b> See box in Section 5.",
    "<b>Q3.</b> (a) Endothermic: heat absorbed, e.g. CaCO<sub>3</sub> → CaO + CO<sub>2</sub>.  (b) Combination: 2Mg + O<sub>2</sub> → 2MgO.  (c) Balanced equation: 2NaOH + H<sub>2</sub>SO<sub>4</sub> → Na<sub>2</sub>SO<sub>4</sub> + 2H<sub>2</sub>O.  (d) Displacement: CuSO<sub>4</sub> + Zn → ZnSO<sub>4</sub> + Cu.",
    "<b>Q4.</b> (a) CO<sub>2</sub> from lime stone reacts with lime water to form insoluble white CaCO<sub>3</sub>.  (b) Powder has smaller particles (more surface area) → faster rate.  (c) Dilution is highly exothermic; adding acid slowly to water with stirring releases little heat at a time and avoids splashing.  (d) Air-tight container prevents air oxidation (rancidity).",
    "<b>Q5.</b> Rusting under a water drop – write the anode, cathode and rust equations (Section 8) and explain anode/cathode regions.",
    "<b>Q6.</b> (a) Fe oxidised, S reduced.  (b) Ag<sub>2</sub>O is reduced to Ag (and its oxide ion is oxidised to O<sub>2</sub>).  (c) Mg oxidised, O<sub>2</sub> reduced.  (d) NiO reduced, H<sub>2</sub> oxidised.",
    "<b>Q7.</b> (a) " + E(["H2S2O7(l)", "H2O(l)"], ["2H2SO4(l)"]) + "  (b) " + E(["SO2(g)", "2H2S(aq)"], ["3S(s)", "2H2O(l)"]) + "  (c) " + E(["2Ag(s)", "2HCl(aq)"], ["2AgCl", "H2"]) + "  (d) " + E(["2NaOH(aq)", "H2SO4(aq)"], ["Na2SO4(aq)", "2H2O(l)"]),
    "<b>Q8.</b> Exothermic: (a) and (c).  Endothermic: (b) and (d).",
    "<b>Q9.</b> BaCl<sub>2</sub> + ZnSO<sub>4</sub> → BaSO<sub>4</sub> + ZnCl<sub>2</sub> – double displacement;  2AgCl → 2Ag + Cl<sub>2</sub> – decomposition;  CuSO<sub>4</sub> + Fe → FeSO<sub>4</sub> + Cu – displacement;  H<sub>2</sub>O + CO<sub>2</sub> → H<sub>2</sub>CO<sub>3</sub> – combination."])
for l, r in ((["Fe", "S"], ["FeS"]), (["2Ag2O"], ["4Ag", "O2"]), (["NiO", "H2"], ["Ni", "H2O"]), (["2Mg", "O2"], ["2MgO"]), (["HCl", "NaOH"], ["NaCl", "H2O"])):
    nf.check(l, r)

# ---------------- revision ----------------
N.h1("Quick Revision")
N.table([["Type", "General form", "Example"], ["Combination", "A + B → AB", E(["CaO", "H2O"], ["Ca(OH)2"])], ["Decomposition", "AB → A + B", E(["CaCO3"], ["CaO", "CO2"], "Δ")],
         ["Displacement", "A + BC → AC + B", E(["CuSO4", "Zn"], ["ZnSO4", "Cu"])], ["Double displacement", "AB + CD → AD + CB", E(["AgNO3", "NaCl"], ["AgCl↓", "NaNO3"])],
         ["Redox", "oxidation + reduction", E(["CuO", "H2"], ["Cu", "H2O"])]], widths=[3.8, 4.4, 8.8])
N.shade_header()
N.box("board", "Board exam tips", ["Balancing questions: show steps (skeleton → count atoms → factor → check).  Never change subscripts.",
      "Identify oxidant/reductant by the substance that <b>loses oxygen</b> (oxidant) and the one that <b>gains oxygen / loses hydrogen</b> (reductant).",
      "Learn the colours: CuSO<sub>4</sub> blue, AgCl white, BaSO<sub>4</sub> white, BaCrO<sub>4</sub> yellow, NO<sub>2</sub> reddish brown, rust reddish brown, CuO black, Cu reddish."])
N.box("exam", "CET / NEET / JEE corner", ["‘OIL RIG’: Oxidation Is Loss, Reduction Is Gain (of electrons). Oxidation number concept (Std 11) extends this.",
      "Catalyst does not change the products or the heat of reaction; it only changes the rate.",
      "Rusting needs O<sub>2</sub> + H<sub>2</sub>O; electrolytes (salt) speed it up – coastal areas rust faster."])
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("CaO + H<sub>2</sub>O → Ca(OH)<sub>2</sub> is a", ["decomposition", "combination", "displacement", "double displacement"], "b"),
        ("The colour of BaCrO<sub>4</sub> precipitate is", ["white", "blue", "yellow", "black"], "c"),
        ("Dissolving KNO<sub>3</sub> in water is", ["exothermic", "endothermic", "redox", "decomposition"], "b"),
        ("In CuO + H<sub>2</sub> → Cu + H<sub>2</sub>O, the reductant is", ["CuO", "H<sub>2</sub>", "Cu", "H<sub>2</sub>O"], "b"),
        ("Fe<sup>2+</sup> → Fe<sup>3+</sup> + e<sup>–</sup> is", ["reduction", "oxidation", "neutralisation", "displacement"], "b"),
        ("The catalyst used in decomposition of KClO<sub>3</sub> is", ["Ni", "Fe", "MnO<sub>2</sub>", "V<sub>2</sub>O<sub>5</sub>"], "c"),
        ("Formula of rust is", ["FeO", "Fe<sub>3</sub>O<sub>4</sub>", "Fe<sub>2</sub>O<sub>3</sub>·xH<sub>2</sub>O", "Fe(OH)<sub>2</sub>"], "c"),
        ("Rancidity is prevented by", ["oxidants", "antioxidants", "catalysts", "acids"], "b"),
        ("Electrolysis of water is a ___ reaction", ["combination", "decomposition", "displacement", "redox only"], "b"),
        ("Which reacts faster with dilute HCl?", ["Zn", "Al", "Cu", "Ag"], "b"),
        ("Coefficient of H<sub>2</sub>O in balanced NaOH + H<sub>2</sub>SO<sub>4</sub> reaction is", ["1", "2", "3", "4"], "b"),
        ("Nascent oxygen is represented as", ["O<sub>2</sub>", "O<sub>3</sub>", "[O]", "O<sup>2–</sup>"], "c"),
        ("Gas that turns lime water milky", ["O<sub>2</sub>", "H<sub>2</sub>", "CO<sub>2</sub>", "N<sub>2</sub>"], "c")])
N.answer_key()

N.coverage(["physical change", "chemical change", "naphtha", "Shahabad", "phthalic anhydride", "reactants", "products", "word equation", "chemical equation",
            "(aq)", "Δ", "Vanaspati", "Ni catalyst", "concentrated", "dilute", "voters", "balanced equation", "conservation of mass", "trial and error",
            "combination", "ammonium chloride", "magnesium", "decomposition", "sugar", "lime water", "hydrogen peroxide", "electrolysis", "biogas",
            "displacement", "double displacement", "precipitate", "endothermic", "exothermic", "potassium nitrate", "plastic", "constant stirring",
            "rate", "curd", "particle", "concentration", "temperature", "catalyst", "enzymes", "refrigerator", "ozone", "oxidation", "oxidant",
            "nascent oxygen", "potassium dichromate", "KMnO", "electron", "reduction", "reductant", "redox", "cytochrome", "corrosion", "rust",
            "anode", "cathode", "anhydrous calcium chloride", "rancidity", "antioxidants", "air tight"])
out = os.path.join(ROOT, "NOTES", "S1_Ch03_Chemical_Reactions_and_Equations", "S1_Ch03_Chemical_Reactions_and_Equations_Notes.docx")
print(N.save(out, "Chemical Reactions and Equations – Notes"))
