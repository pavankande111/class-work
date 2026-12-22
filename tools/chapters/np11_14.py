"""Gurukul NOTES – Physics XI, Ch 14 Semiconductors."""
import tempfile, math
from pn import *
import np11_14_figs as F
T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- verification ----------------
near = lambda a, b, r=0.005: abs(a - b) <= r * abs(b)
assert near(4e28 / 1e6, 4e22) and near(1.2e16**2 / 4e22, 3.6e9) and near(1.5e16**2 / 4.5e22, 5e9) and 30 * 30 / 60 == 15 and sum((2, 8, 18, 18, 5)) == 51
assert near(4.2e22 * 1e-5, 4.2e17) and near(.6 / 5e-3, 120) and near(.02 / 2e-3, 10)

N = PNotes("PHYSICS – XI", "Ch14", class_label="11")
N.title("Chapter 14 : Semiconductors", "Complete notes for HSC Board (Std XI)  •  with CET / NEET / JEE points")
N.box("key", "Chapter at a glance", ["<b>Band theory</b> explains conductors, semiconductors and insulators by the energy gap.", "<b>Intrinsic</b> (pure) semiconductor: n_e = n_h. <b>Extrinsic</b> (doped): n-type (donor) and p-type (acceptor); n_e n_h = n_i^2.", "<b>p-n junction:</b> diffusion, depletion region and potential barrier.", "<b>Diode:</b> conducts in forward bias, blocks in reverse bias. I–V curve, knee voltage, breakdown, static and dynamic resistance.", "<b>Devices</b> made from semiconductors; <b>thermistors</b>."])

N.h1("1. Introduction")
N.para("Cell phones, computers and LED lamps all work with semiconductor devices. A <b>semiconductor</b> has an electrical conductivity between that of a good conductor and an insulator, and this conductivity <b>can be changed to suit our need</b>.")
N.tbl([["Material", "Conductivity (S/m)", "Material", "Conductivity (S/m)"], ["Silver", "6.30 × 10^7", "Germanium", "2.17"], ["Copper", "5.96 × 10^7", "Silicon", "1.56 × 10^-3"], ["Gold", "4.10 × 10^7", "Glass", "10^-11 to 10^-15"], ["Aluminium", "3.5 × 10^7", "Air", "3 × 10^-15 to 8 × 10^-15"], ["Platinum", "9.43 × 10^6", "Wood", "10^-16 to 10^-24"], ["Nichrome", "9.09 × 10^5", "Teflon", "10^-25 to 10^-23"]], [3.4, 4.6, 3.4, 5.6])

N.h1("2. Electrical Conduction in Solids")
N.para("Conduction takes place by the movement of <b>charge carriers</b>. It depends on temperature, the number of carriers, their mobility, the crystal structure and the defects in the solid.")
N.eqs(r"\sigma=n\,q\,\mu")
N.bullets(["n = charge carrier density (number per unit volume), q = charge on a carrier, µ = mobility.", "<b>Mobility</b> is the ease with which a carrier moves in a material under an electric field. It depends on the mass of the carrier, whether the solid is crystalline or amorphous, defects and impurities."])
N.tbl([["Conductors (metals)", "Semiconductors", "Insulators"], ["about 10^28 free electrons per m^3", "carriers can be controlled as required", "very few free electrons"], ["very high conductivity", "medium conductivity", "very low conductivity"], ["copper, silver, aluminium", "Si, Ge, gallium arsenide, gallium nitride, cadmium sulphide", "glass, wood, rubber"]], [5.4, 6.2, 5.4])
N.para("<i>(The book gives 10^23 free electrons per m^3 for insulators. This cannot be right, since even pure silicon has only about 10^16. In an insulator the number is practically nil.)</i>")
N.h2("Effect of temperature")
N.figure(fig["condT"], 13.4, "Conductivity against temperature")
N.bullets(["<b>Metal:</b> the number of free electrons is fixed. On heating, ions vibrate more, collisions increase and conductivity <b>falls</b>.", "<b>Semiconductor:</b> on heating, more bonds break and more carriers are formed. This is much stronger than the effect of collisions, so conductivity <b>rises</b>."])
N.h2("Types of semiconductors")
N.tbl([["Type", "Examples"], ["Elemental", "silicon, germanium"], ["Compound", "cadmium sulphide, zinc sulphide, gallium arsenide"], ["Organic (newer, fewer uses)", "anthracene, doped phthalocyanines, polyaniline"]], [6, 11])
N.para("Si and Ge belong to group 4 and have <b>valence 4</b>. Their atoms are held by covalent bonds. At absolute zero all the bonds are complete in a pure crystal.")

N.h1("3. Band Theory of Solids")
N.para("In an isolated atom electrons occupy sharp, separate energy levels. By <b>Pauli’s exclusion principle</b>, no two electrons can have the same set of quantum numbers. So one level holds only <b>two electrons</b>, with opposite spins.")
N.h2("How a band forms: sodium")
N.para("Sodium is 1s^2 2s^2 2p^6 3s^1. Its outermost 3s level is half filled.")
N.figure(fig["sodium"], 15.6, "Energy levels of an atom become bands in a solid")
N.numbered(["When two atoms come close, both 3s electrons belong to both atoms. To obey Pauli’s principle, the 3s level <b>splits into two</b> close levels.", "In solid sodium atoms are only 2–3 Å apart. Each level splits into about as many sub-levels as there are atoms (of the order of Avogadro’s number).", "The sub-levels are so close that they look continuous. This is an <b>energy band</b>.", "Outer levels overlap more, so their bands are <b>broader</b>. Inner levels are almost unaffected."])
N.box("def", "Important terms", ["<b>Energy band:</b> a nearly continuous group of very closely spaced energy levels in a solid.", "<b>Valence band:</b> the topmost <b>occupied</b> band.", "<b>Conduction band:</b> the next higher band, to which valence electrons can be raised.", "<b>Energy gap or band gap (E_g):</b> the gap between the bottom of the conduction band and the top of the valence band."])
N.figure(fig["nabands"], 14.2, "Bands in sodium, and in a typical non-metal")
N.box("remember", "Why bands form", "Small distances between atoms, the interaction of their electrons, and Pauli’s exclusion principle. Note that a band diagram shows <b>energies</b> of electrons; it is not a picture of the physical structure of the solid.")
N.bullets(["Only electrons that can move to an empty level can take part in conduction. A completely full band cannot conduct.", "Electrons gain thermal energy of about kT (k = Boltzmann constant). Those that gain more than E_g reach the conduction band."])
N.h2("Metals, semiconductors and insulators")
N.figure(fig["three"], 14.6, "Band structure of the three kinds of solids")
N.tbl([["", "Metal", "Semiconductor", "Insulator"], ["Bands", "valence and conduction bands overlap", "small gap", "wide gap"], ["E_g", "zero", "about 1 eV or less: Si 1.12 eV, Ge 0.66 eV", "large: diamond 5.47 eV"], ["Conduction band at 0 K", "has electrons", "empty", "empty"], ["At room temperature", "conducts well", "some electrons cross the gap: conducts a little", "almost none cross: does not conduct"], ["On heating", "resistance rises", "resistance falls", "remains an insulator"]], [3.4, 4.2, 5.2, 4.2])
N.para("<b>1 eV</b> is the energy gained by an electron on crossing a potential difference of one volt. 1 eV = 1.6 × 10^-19 J. (Gaps above are at 300 K.)")

N.h1("4. Intrinsic Semiconductor")
N.box("def", "Intrinsic semiconductor", "A <b>pure</b> semiconductor, such as pure silicon or germanium.")
N.para("Silicon (Z = 14) is 1s^2 2s^2 2p^6 3s^2 3p^2. Each atom shares its 4 valence electrons with four neighbours, which sit at the corners of a regular <b>tetrahedron</b>.")
N.figure(fig["silicon"], 14.0, "Structure of silicon")
N.bullets(["<b>At 0 K</b> all valence electrons are bound in bonds. The crystal does not conduct.", "<b>At room temperature</b> thermal agitation breaks a few bonds. An electron goes to the conduction band and leaves a vacancy in the valence band."])
N.figure(fig["vac"], 14.4, "Creation of electron–hole pairs")
N.box("def", "Hole", "The <b>absence (vacancy) of an electron</b> in the valence band. It behaves as a carrier of positive charge.")
N.para("Every broken bond gives one electron and one hole. So in an intrinsic semiconductor <b>n_e = n_h = n_i</b>, where n_i is the intrinsic carrier density.")
N.h2("Current through a semiconductor")
N.figure(fig["current"], 11.6, "Electrons and holes move in opposite directions; their currents add")
N.para("Electrons move towards the positive terminal and holes towards the negative terminal. Both give a current in the same (conventional) direction. This is different from a metal, where only electrons carry the current.")
N.h2("Transportation of holes")
N.figure(fig["holes"], 12.6, "Movement of a hole")
N.bullets(["Near the + terminal an electron jumps into a hole, leaving a new hole behind it. The next electron fills this hole, and so on.", "So <b>only electrons really move</b>, but the hole seems to move towards the negative terminal. There it is filled by an electron from the battery, which keeps the hole density constant.", "This indirect motion is slower. So the <b>mobility of holes is less than that of electrons</b>."])

N.h1("5. Extrinsic Semiconductors")
N.para("The conductivity of a pure semiconductor is too low for making devices. A small amount of a suitable impurity increases it greatly.")
N.box("def", "Doping", ["<b>Doping:</b> the process of adding impurities to an intrinsic semiconductor.", "<b>Dopant:</b> the impurity added. <b>Host:</b> the parent atoms.", "<b>Extrinsic (doped) semiconductor:</b> a semiconductor with impurity."])
N.bullets(["The size and electronic structure of the dopant must suit the host, so that the crystal structure is not disturbed.", "The amount is given in <b>ppm</b> (parts per million): 1 impurity atom per 10^6 host atoms.", "<b>Do you know?</b> 1 cm^3 of pure germanium has 4.2 × 10^22 atoms but only 2.5 × 10^13 free electrons at 20 °C. Adding 0.001% arsenic gives about 10^17 extra electrons, and the conductivity becomes about 10,000 times larger."])
N.figure(fig["shells"], 11.6, "Electronic structure of a pentavalent and a trivalent dopant")
N.figure(fig["dope"], 14.6, "Dopant atoms in the silicon lattice")
N.h2("n-type semiconductor")
N.bullets(["Dopant: <b>pentavalent</b> – phosphorus (P), arsenic (As) or antimony (Sb).", "Four of its electrons form bonds with four Si atoms. The <b>fifth</b> is very weakly bound: only 0.05 eV (Si) or 0.01 eV (Ge) sets it free.", "Each atom donates one electron, so it is a <b>donor impurity</b>. The donor becomes a fixed positive ion.", "Free electrons come from donors and from broken bonds; holes only from broken bonds. So <b>n_e is much greater than n_h</b>.", "<b>Electrons are the majority carriers; holes are the minority carriers.</b>"])
N.h2("p-type semiconductor")
N.bullets(["Dopant: <b>trivalent</b> – boron (B), aluminium (Al) or indium (In).", "It forms three bonds. The fourth bond lacks an electron. An electron from a neighbouring Si atom fills it, leaving a <b>hole</b> there.", "Each atom accepts one electron, so it is an <b>acceptor impurity</b>. The acceptor becomes a fixed negative ion.", "<b>n_h is much greater than n_e. Holes are the majority carriers; electrons are the minority carriers.</b>"])
N.figure(fig["npband"], 14.4, "Impurity levels in the band gap")
N.bullets(["<b>Donor levels</b> lie in the gap <b>just below the conduction band</b>. Electrons from them jump easily to the conduction band.", "<b>Acceptor levels</b> lie in the gap <b>just above the valence band</b>. Electrons from the valence band jump easily into them and leave holes in the valence band."])
N.tbl([["", "n-type", "p-type"], ["Dopant", "pentavalent: P, As, Sb", "trivalent: B, Al, In"], ["Name of impurity", "donor", "acceptor"], ["Majority carriers", "electrons", "holes"], ["Minority carriers", "holes", "electrons"], ["Dopant ion", "positive", "negative"], ["Impurity level", "just below the conduction band", "just above the valence band"], ["Density", "n_e >> n_h", "n_h >> n_e"]], [4.4, 6.3, 6.3])
N.h2("Charge neutrality")
N.para("The extra electrons of an n-type crystal come from neutral donor atoms, which become positive. The total charge is still zero. The same is true for p-type. So <b>both n-type and p-type semiconductors are electrically neutral</b>. “Excess” electrons means more than needed for the bonds, not an excess of charge.")
N.h2("Law of mass action")
N.eqs(r"n_e\,n_h=n_i^2")
N.para("If doping increases electrons, holes decrease in the same ratio, because more electrons recombine with holes.")
N.tbl([["Intrinsic semiconductor", "Extrinsic semiconductor"], ["pure", "doped with an impurity"], ["n_e = n_h", "n_e and n_h are unequal"], ["low conductivity", "high conductivity"], ["conductivity depends only on temperature", "depends on temperature and mainly on the amount of doping"], ["not used directly for devices", "used for making devices"], ["pure Si, Ge", "Si with P, Si with B"]], [8.5, 8.5])
N.example("A pure Si crystal has 4 × 10^28 atoms/m^3. It is doped with 1 ppm of antimony. Find the number of electrons and holes; n_i = 1.2 × 10^16 /m^3. (Example 14.1)", ["Sb atoms = 4 × 10^28/10^6 = 4 × 10^22 /m^3. Each gives one electron.", "n_h = n_i^2/n_e = (1.2 × 10^16)^2/(4 × 10^22)"], "n_e = 4 × 10^22 m^-3;  n_h = 3.6 × 10^9 m^-3")
N.example("Pure Si at 300 K has n_e = n_h = 1.5 × 10^16 m^-3. Doping with indium makes n_h = 4.5 × 10^22 m^-3. Find n_e. (Example 14.2)", ["n_e = n_i^2/n_h = (1.5 × 10^16)^2/(4.5 × 10^22)"], "5 × 10^9 m^-3")

N.h1("6. p-n Junction")
N.box("def", "p-n junction", "The boundary formed when p-type and n-type semiconductor materials are joined (fused) together. It is the basis of almost all modern electronic devices.")
N.figure(fig["junction"], 15.6, "Formation of a p-n junction")
N.h2("Diffusion and the depletion region")
N.numbered(["The n-side has many electrons and the p-side has many holes. Because of this <b>density gradient</b>, electrons move from n to p and holes from p to n. This is <b>diffusion</b>.", "Electrons that leave the n-side leave behind <b>positive donor ions</b>. On the p-side they fill holes and produce <b>negative acceptor ions</b>. These ions are fixed in the lattice.", "The two layers of ions set up an <b>electric field from n to p</b>, and a potential difference: the n-side is higher.", "This field pushes back further electrons and holes. Diffusion stops and equilibrium is reached."])
N.box("def", "Two terms", ["<b>Depletion region (layer):</b> the region across the junction which has no free charge carriers, only fixed ions.", "<b>Potential barrier:</b> the potential difference across the depletion region. It is <b>0.6–0.7 V for silicon</b> and <b>0.3–0.35 V for germanium</b>. It exists even without any external battery."])
N.h2("Features of the depletion region")
N.bullets(["Formed by the diffusion of electrons from n to p, leaving positive ions in the n-region.", "Negative charge collects on the p-side and positive charge on the n-side of the junction.", "This forms the potential barrier and prevents the flow of charges.", "There are no free charges in it.", "Its n-side is at a higher potential than its p-side."])
N.h2("Fabrication of a junction (Do you know?)")
N.figure(fig["fab"], 9.6, "Making a p-n junction in one crystal")
N.para("In practice two pieces are not joined. Controlled amounts of donor and acceptor impurities are added to the two ends of one Si or Ge crystal and it is heated in a furnace. Sections are cut and electrodes fixed, giving hundreds of diodes. ICs are also made by “growing” junctions where needed. As holes are less mobile, the p-region is doped more heavily so that both currents are equal.")

N.h2("Biasing a p-n junction")
N.para("<b>Biasing</b> means applying an external voltage across the junction.")
N.figure(fig["bias"], 16.0, "Effect of external voltage on the depletion region")
N.tbl([["", "Forward bias", "Reverse bias"], ["Connection", "p to +, n to –", "p to –, n to +"], ["External voltage", "opposes the barrier", "adds to the barrier"], ["Depletion layer", "becomes narrow", "becomes wide"], ["Majority carriers", "pushed towards the junction, cross it", "pulled away from the junction"], ["Current", "large, a few mA (10^-3 A)", "very small, a few µA (10^-6 A)"], ["Resistance", "low", "very high"], ["Acts as", "closed (on) switch", "open (off) switch"]], [4, 6.5, 6.5])
N.h2("Zero biased junction")
N.bullets(["No external voltage is applied.", "A few energetic majority carriers still cross the barrier: <b>forward current</b>. Minority carriers drift the other way: <b>reverse current</b>.", "The two are equal and opposite, so the net current is zero. This is <b>dynamic equilibrium</b>.", "On heating, more minority carriers are formed and the leakage current increases."])

N.h1("7. p-n Junction Diode")
N.para("A p-n junction with a metal contact on each side is a <b>junction diode</b> (di-electrode: two electrodes). The p-side is the <b>anode</b> and the n-side the <b>cathode</b>.")
N.figure(fig["symbol"], 15.4, "Symbol of a diode and its two connections")
N.para("A diode is <b>forward biased</b> when its anode is at a higher potential than its cathode, and reverse biased when it is at a lower one. It is a <b>one-way switch</b>.")
N.h2("I–V characteristics")
N.figure(fig["ivfull"], 12.0, "Characteristics of a junction diode")
N.h2("Forward characteristic")
N.bullets(["At first the current is very small, because the applied voltage must first overcome the barrier.", "Beyond a certain voltage the current rises suddenly. This point is the <b>knee</b>. The <b>knee voltage</b> is about <b>0.7 V for silicon</b> and <b>0.3 V for germanium</b>.", "Above the knee the diode is almost a short circuit. A <b>resistor in series</b> is needed to limit the current, or Joule heating may destroy the diode."])
N.h2("Reverse characteristic")
N.bullets(["A very small <b>leakage current</b> (µA) flows, due to minority carriers. It hardly changes with voltage.", "At a large reverse voltage the current suddenly becomes very large. This is the <b>breakdown voltage</b>.", "<b>Avalanche breakdown:</b> covalent bonds break and set free a large number of carriers. The junction overheats, and the diode no longer behaves like a diode.", "<i>Extra:</i> in an avalanche, fast carriers hit atoms and free more electrons, which free still more."])
N.h2("Static and dynamic resistance")
N.figure(fig["ideal"], 15.0, "Ideal diode; static and dynamic resistance")
N.tbl([["Static (DC) resistance R_g", "Dynamic (AC) resistance r_g"], ["ratio of DC voltage across the diode to the DC current through it at a point", "ratio of a small change in voltage to the change in current at a point"], ["slope of the line from the origin is 1/R_g", "slope of the tangent is 1/r_g"]], [8.5, 8.5])
N.eqs(r"R_g=\frac{V}{I}\qquad\qquad\qquad r_g=\frac{\Delta V}{\Delta I}")
N.bullets(["An <b>ideal diode</b> has zero resistance in forward bias and infinite resistance in reverse bias.", "Example: at 0.6 V a diode carries 5 mA, so R_g = 120 Ω. If the current changes by 2 mA when V changes by 0.02 V, r_g = 10 Ω."])
N.example("A 30 Ω resistor in series with an ideal diode (branch C) is in parallel with another 30 Ω (branch D). Find R_{AB} when the diode is (1) forward biased (2) reverse biased. (Example 14.3)", ["(1) The diode is a plain wire: 30 Ω and 30 Ω in parallel = 900/60", "(2) The diode is an open switch: only branch D conducts"], "(1) 15 Ω;  (2) 30 Ω")
N.figure(fig["ex3"], 13.6, "Circuits of Example 14.3")

N.h1("8. Semiconductor Devices")
N.tbl([["Advantages", "Disadvantages"], ["electronic properties can be controlled", "sensitive to electrostatic charges"], ["small and light", "not very useful for controlling high power"], ["work at low voltage and small current, so use less power", "sensitive to radiation"], ["almost no heating, so thermally stable", "sensitive to changes of temperature"], ["fast, because of small size", "need controlled conditions for manufacture"], ["ICs can be fabricated", "very few materials are semiconductors"]], [8.5, 8.5])
N.h2("Applications")
N.tbl([["Device", "What it does"], ["Solar cell", "converts light energy into electrical energy; used in remote areas, satellites and space stations"], ["Photo resistor", "its resistance changes when light falls on it"], ["Bipolar junction transistor", "two junctions and three terminals; p-n-p or n-p-n; both electrons and holes conduct"], ["Photodiode", "conducts when illuminated"], ["LED (light emitting diode)", "emits light when current passes; low power, small, long life"], ["Solid state laser", "a special LED that emits light of one specific frequency"], ["Integrated circuit (IC)", "a small device with hundreds of diodes and transistors, doing the work of many circuits"]], [5, 12])
N.tbl([["Electric devices", "Electronic devices"], ["convert electrical energy into another form: fan, geyser, refrigerator", "work by controlling the current: calculator, cell phone, remote control"], ["use good conductors", "use semiconductors"], ["currents from mA to amperes", "currents from nA to µA"], ["moderate to high energy use (geyser 2–2.5 kW), large, costly", "very low energy use, compact, cost effective"]], [8.5, 8.5])

N.h1("9. Thermistor")
N.box("def", "Thermistor", "A temperature-sensitive resistor. Its resistance changes a lot with a small change of temperature. It is made from thermally sensitive <b>metal oxide semiconductors</b>.")
N.figure(fig["therm"], 9.0, "Resistance of NTC and PTC thermistors")
N.tbl([["NTC (negative temperature coefficient)", "PTC (positive temperature coefficient)"], ["resistance <b>decreases</b> as temperature rises", "resistance <b>increases</b> as temperature rises"], ["temperature sensors, temperature control circuits", "in series as a resettable fuse, to protect against over-current"]], [8.5, 8.5])
N.para("Being small, a thermistor can measure the temperature of a very small area.")
N.box("board", "CET / NEET / JEE corner", ["Conductivity of a semiconductor: σ = e(n_eµ_e + n_hµ_h).", "Longest wavelength that can create a pair: λ = hc/E_g = 1240/E_g nm (E_g in eV).", "n-type is not negatively charged; p-type is not positively charged.", "Field in the depletion layer: E = V_B/d. For 0.7 V and 10^-6 m, E = 7 × 10^5 V/m.", "Heavier doping gives a <b>thinner</b> depletion layer.", "Replace a forward biased Si diode by a 0.7 V drop, and a reverse biased one by an open switch.", "On heating, a semiconductor’s resistance falls; a metal’s rises."])

N.h1("10. Textbook Exercise – Answers")
N.h2("Q1. Choose the correct option")
N.tbl([["No.", "Answer", "Reason"], ["i", "(D) both electrons and holes", ""], ["ii", "(C) in the band gap but close to valence band", "the acceptor (extra hole) levels of a p-type semiconductor"], ["iii", "(A) breakdown voltage", "avalanche breakdown"], ["iv", "(A) an off switch", "almost no current"], ["v", "(D) accumulation of positive and negative charges near the junction", "fixed ions on the two sides"]], [1.4, 8.2, 7.4])
N.h2("Q2. Answer the following")
N.qa([("i) Importance of the energy gap in a semiconductor?", "It decides how many electrons can reach the conduction band at a given temperature, and so the conductivity. A small gap (about 1 eV) allows control by heat, light and doping."),
      ("ii) Impurity to make germanium n-type?", "A pentavalent element: phosphorus, arsenic or antimony."),
      ("iii) What causes a larger current in forward bias?", "The external voltage lowers the barrier and narrows the depletion layer, and pushes majority carriers of both sides across the junction."),
      ("iv) Conductivity of a pure semiconductor at a given temperature depends on?", "The band gap (which fixes the number of electron–hole pairs) and the mobilities of electrons and holes."),
      ("v) Why is n-type more conducting than p-type for the same doping?", "Its majority carriers are electrons, which have a <b>higher mobility</b> than holes; σ = nqµ.")])
N.h2("Q3. Answer in detail")
N.qa([("i) Classification of solids by band theory.", "See section 3: figure and table."),
      ("ii) Intrinsic and extrinsic semiconductors.", "See the table in section 5."),
      ("iii) Importance of the depletion region.", ["It forms the potential barrier which stops free diffusion of carriers.", "Its width changes with the applied voltage: narrow in forward bias, wide in reverse bias. This makes the diode conduct only one way, which is the basis of rectifiers and most devices."]),
      ("iv) I–V characteristic in forward bias.", "See section 7: slow start, knee voltage (0.7 V Si, 0.3 V Ge), sharp rise, need of a series resistor."),
      ("v) Effect of external voltage on the depletion width.", "Forward voltage opposes the barrier and pushes carriers in, so the width decreases. Reverse voltage adds to the barrier and pulls carriers away, so it increases. (Section 6.)")])

N.h1("Quick Revision")
N.tbl([["Topic", "Fact"], ["Conductivity", "σ = nqµ"], ["Band gap", "Si 1.12 eV;  Ge 0.66 eV;  diamond 5.47 eV"], ["Intrinsic", "n_e = n_h = n_i"], ["Doped", "n_e n_h = n_i^2"], ["n-type", "pentavalent, donor, electrons majority"], ["p-type", "trivalent, acceptor, holes majority"], ["Barrier / knee voltage", "Si 0.7 V;  Ge 0.3 V"], ["Forward bias", "p to +; narrow layer; mA"], ["Reverse bias", "p to –; wide layer; µA; breakdown at high voltage"], ["Resistance", "R_g = V/I;  r_g = ΔV/ΔI"], ["Thermistor", "NTC sensor;  PTC resettable fuse"]], [5, 12])
N.h1("Practice MCQs"); N.n = 0
N.mcqs([("The band gap of silicon at 300 K is about", ["0.3 eV", "0.66 eV", "1.12 eV", "5.47 eV"], "c"),
        ("In a metal the valence and conduction bands", ["are far apart", "overlap", "are both empty", "are both full"], "b"),
        ("At 0 K a pure semiconductor behaves as", ["a conductor", "a superconductor", "an insulator", "a metal"], "c"),
        ("Which gives a p-type semiconductor when added to Ge?", ["arsenic", "antimony", "phosphorus", "indium"], "d"),
        ("Minority carriers in an n-type semiconductor are", ["electrons", "holes", "donor ions", "acceptor ions"], "b"),
        ("An n-type semiconductor is", ["negatively charged", "positively charged", "neutral", "charged only when heated"], "c"),
        ("n_i = 10^16 m^-3 and n_e = 10^21 m^-3. Then n_h is", ["10^5 m^-3", "10^11 m^-3", "10^16 m^-3", "10^37 m^-3"], "b"),
        ("The depletion region contains", ["free electrons", "holes", "fixed ions", "neutral atoms only"], "c"),
        ("In reverse bias the depletion layer", ["becomes narrow", "becomes wide", "does not change", "disappears"], "b"),
        ("The knee voltage of a germanium diode is about", ["0.3 V", "0.7 V", "1.1 V", "5 V"], "a"),
        ("The resistance of an ideal diode in forward bias is", ["zero", "infinite", "0.7 Ω", "30 Ω"], "a"),
        ("A resettable fuse uses", ["an NTC thermistor", "a PTC thermistor", "an LED", "a photodiode"], "b")])
N.answer_key()
finish(N, "P11_Ch14_Semiconductors", "Semiconductors – Notes", ["mobility", "charge carrier density", "gallium arsenide", "anthracene", "polyaniline", "Pauli", "Avogadro", "Energy band", "Valence band", "Conduction band", "Energy gap", "overlap", "Boltzmann", "diamond", "Intrinsic", "tetrahedron", "Hole", "thermal agitation", "Doping", "Dopant", "Host", "ppm", "pentavalent", "trivalent", "donor", "acceptor", "Majority carriers", "Minority carriers", "neutral", "diffusion", "density gradient", "Depletion region", "Potential barrier", "furnace", "Forward bias", "Reverse bias", "dynamic equilibrium", "anode", "cathode", "knee voltage", "leakage current", "breakdown", "Avalanche", "Static", "Dynamic", "ideal diode", "Solar cell", "Photo resistor", "transistor", "Photodiode", "LED", "laser", "Integrated circuit", "Thermistor", "NTC", "PTC", "metal oxide"])
