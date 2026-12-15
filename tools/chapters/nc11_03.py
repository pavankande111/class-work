"""Gurukul NOTES – Chemistry XI, Ch 3 Some Analytical Techniques."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nc11_03_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
assert round(6.8 / 9.0, 2) == 0.76 and 329 < 337.7 and 373 - 363 == 10 and 56 < 100

N = Notes("CHEMISTRY", "Ch3", class_label="11")
N.title("Chapter 3 : Some Analytical Techniques", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Why purify? – natural and synthesised substances are impure", "Purification of solids – filtration, filtration under suction, crystallization, fractional crystallization",
      "Distillation – simple, fractional, under reduced pressure", "Solvent extraction and continuous extraction",
      "Chromatography – adsorption (column, TLC) and partition (paper); Rf value; visualising colourless spots"])
N.box("remember", "One idea runs through the chapter", ["Every technique separates substances by a difference in a <b>physical property</b>: solubility (filtration, crystallization, extraction), boiling point (distillation) or affinity for two phases (chromatography). Ask “which property differs?” and you can choose the method."])

N.h1("1. Introduction")
N.para("Chemical substances occur in nature in an impure state, and when synthesised in the laboratory they are obtained in <b>crude</b> form. Before studying composition and properties they must be purified. Methods of purification and separation depend on the <b>difference in physical properties</b> of the components.", after=2)
N.figure(fig["overview"], 16.0, "Purification and separation techniques at a glance")

N.h1("2. Purification of Solids")
N.para("A solid may contain impurities that are (i) <b>soluble</b> in the same solvent as the main substance, or (ii) <b>insoluble</b> in it. Type (ii) is removed by dissolving the main compound and <b>filtering</b> – just like separating tea leaves from tea or sand from water.", after=2)
N.h2("Simple filtration")
N.para("A circular filter paper is folded into a cone, fitted in a funnel on a stand with a beaker below, and <b>moistened</b> (so it sticks to the funnel and does not absorb the filtrate). The mixture is poured on the paper.", after=2)
N.box("def", "Residue and filtrate", ["<b>Residue</b> – the insoluble part remaining on the filter paper.", "<b>Filtrate</b> – the clear liquid collected in the beaker."])
N.h2("Filtration under suction")
N.para("Filtration using a <b>vacuum pump</b> is <b>faster and more efficient</b>. Assembly: a <b>thick-walled conical flask with a side arm</b> joined through a <b>safety bottle</b> (prevents filtrate being sucked into the pump) to the pump. A porcelain <b>Buchner funnel</b> with a porous circular bottom carrying a correctly sized filter paper is fitted on the flask with a rubber cork. The paper is moistened, the pump started and the liquid poured; crystals collect on the paper and filtrate in the flask.", after=2)
N.figure(fig["filtration"], 16.0, "Simple filtration and filtration under suction (textbook figs. 3.1, 3.2)")

N.h2("3.2.1 Crystallization")
N.para("A crude solid that is mainly one substance with some impurities is purified by <b>crystallization</b>, in four steps:", after=2)
N.numbered(["<b>Preparation of saturated solution</b> – a saturated solution cannot dissolve any more solute. Boil the crude solid in a small but sufficient quantity of a suitable solvent. The main solute nearly saturates the solution, but soluble impurities (small in amount) do not.",
            "<b>Hot filtration</b> – filter quickly while hot (suction helps). <b>Insoluble impurities</b> remain as residue.",
            "<b>Cooling the filtrate</b> – solubility decreases on cooling, so the solution becomes <b>supersaturated</b> with the main solute and the excess separates as <b>crystals</b>. Soluble impurities, being few, do not supersaturate and stay dissolved.",
            "<b>Filtration</b> – crystals are filtered off. The filtrate is called the <b>mother liquor</b>. Crystals are free from soluble and insoluble impurities."])
N.figure(fig["crystal"], 16.0, "The four steps of crystallization (textbook fig. 3.3)")
N.box("def", "Choice of solvent for crystallization", ["Compound should be <b>sparingly soluble at room temperature but highly soluble at high temperature</b>.",
      "Solvent must <b>not react chemically</b> with the compound.", "Solvent should be <b>volatile</b> so that it is removed easily.",
      "Common solvents: water, ethyl alcohol, methyl alcohol, acetone, ether or mixtures – chosen by <b>trial and error</b>.",
      "Examples: impure copper sulphate and benzoic acid are crystallized from water."])
N.activity("Crystallization of common salt from impure sample", ["Apparatus: beaker, glass rod, funnel, filter paper, stand, evaporating dish. Material: market salt or salt + fine sand.",
           "Dissolve salt in water with stirring till no more dissolves (saturated); heat; filter hot – siliceous matter stays on paper.",
           "Collect filtrate in an evaporating dish and cool – pure NaCl crystals separate, soluble impurities stay in mother liquor; filter and dry crystals."])
N.h2("3.2.2 Fractional crystallization")
N.para("Used to separate two or more soluble substances having <b>widely different solubilities</b> in the same solvent. A hot saturated solution of A + B is filtered (to remove dust) and cooled: the <b>less soluble</b> solute crystallizes first and is filtered, washed and dried. The mother liquor is concentrated by evaporation, and the second solute then crystallizes.", after=2)
N.figure(fig["solubility"], 9.5, "Different solubilities make fractional crystallization possible")

N.h1("3. Distillation")
N.para("Distillation separates (i) <b>volatile liquids from non-volatile impurities</b> and (ii) liquids with a <b>sufficient difference in boiling points</b>. It is <b>vaporisation followed by condensation</b>.", after=2)
N.h2("3.3.1 Simple distillation")
N.para("For liquids that boil <b>without decomposition</b> at atmospheric pressure. Apparatus: round-bottom flask with a cork carrying a thermometer, side arm connected to a <b>condenser</b> (jacket with two outlets for circulating water), and a receiver. The flask is heated on a water bath, oil bath or wire gauze. The <b>thermometer bulb is just below the side arm</b> so that it reads the temperature of the vapour that is actually distilling.", after=2)
N.figure(fig["simple"], 14.0, "Simple distillation (textbook fig. 3.4)")
N.box("remember", "Why water enters at the LOWER outlet", ["Cold water entering from below fills the jacket completely and flows against the vapour (counter-current), giving the most efficient cooling. If connected at the upper outlet the jacket would not fill, air pockets remain and much vapour escapes uncondensed (Exercise 2F).",
      "The <b>condenser</b> converts the vapour back into liquid so that the pure liquid can be collected (Exercise 2C)."])
N.activity("Separate acetone (b.p. 56 °C) and water (b.p. 100 °C)", ["Principle: miscible liquids with a wide difference in boiling points.",
           "Heat the mixture on a water bath; at 56 °C acetone distils – collect in receiver 1.", "When temperature rises, change the receiver, discard a few mL; at 100 °C water distils – collect in receiver 2."])
N.h2("3.3.2 Fractional distillation")
N.para("When boiling points are <b>close</b>, simple distillation fails. A <b>fractionating column</b> (packed with beads / glass rings to give a large surface) is fitted between the flask and condenser.", after=2)
N.figure(fig["fractional"], 15.0, "Fractional distillation with a fractionating column (textbook fig. 3.5)")
N.para("Example: A (b.p. 363 K, more volatile) and B (373 K). Vapours of A with a little B rise and meet the large surface of the column. B condenses more readily and drips back; while passing up, ascending vapours exchange with descending liquid, which <b>scrubs out B</b>. Each contact enriches the vapour in A, so nearly pure A reaches the condenser and the flask becomes richer in B. Repeating purifies further.", after=2)
N.bullets(["Separated this way: acetone (329 K) + methyl alcohol (337.7 K); acetone + benzene (353 K).", "Used in the <b>petroleum industry</b> to separate fractions of crude oil."])
N.h2("3.3.3 Distillation under reduced pressure")
N.para("Liquids with <b>very high boiling points</b> or which <b>decompose on heating</b> are distilled under reduced pressure. A liquid boils when its vapour pressure equals the external pressure, so lowering the pressure (water pump / vacuum pump) makes it boil <b>below its normal boiling point</b>. Example: <b>glycerol is separated from soap</b> (spent lye) in the soap industry.", after=2)
N.table([["Type", "Used when", "Example"], ["Simple", "volatile liquid + non-volatile impurity, or b.p. differ widely", "acetone–water"],
         ["Fractional", "b.p. close to each other", "acetone–methanol, crude oil"], ["Reduced pressure", "high b.p. or decomposes at b.p.", "glycerol from soap"]], widths=[3.5, 8.0, 5.5])
N.shade_header()

N.h1("4. Solvent Extraction")
N.para("An organic substance in aqueous solution is extracted by shaking with an organic solvent in which it is <b>more soluble</b>. The organic solvent must be <b>immiscible with water</b> and form <b>two layers</b>. The solute <b>distributes itself</b> between the two liquids and passes mostly into the organic phase. Shaking several times with <b>small volumes</b> extracts most of the solute; the organic solvent is then distilled off.", after=2)
N.figure(fig["extraction"], 13.0, "Solvent extraction in a separating funnel (textbook fig. 3.6)")
N.bullets(["Advantage: clean separation in a short time.", "Useful solvent properties (Ex. 2H): immiscible with water, solute much more soluble in it, does not react, volatile (easily removed), forms distinct layers.",
           "<b>Continuous extraction (Soxhlet)</b>: if the solute is only slightly soluble in the organic phase, the same small quantity of solvent is distilled and recycled continuously in one assembly – avoids using a large volume of solvent."])

N.h1("5. Chromatography")
N.box("def", "Chromatography", ["A technique to <b>separate components of a mixture and purify compounds</b>. Name from Greek <b>chroma</b> = colour. Discovered by <b>Tswett in 1903</b> to separate coloured plant pigments.",
      "Uses two phases: <b>stationary phase</b> (solid or liquid, does not move) and <b>mobile phase</b> (pure solvent or mixture that moves over it).",
      "Principle: components move at <b>different rates</b> through the stationary phase under the influence of the mobile phase, depending on their relative affinity for the two phases."])
N.table([["", "Adsorption chromatography", "Partition chromatography"], ["Stationary phase", "solid (silica gel, alumina)", "liquid (water held in paper fibres)"],
         ["Mobile phase", "liquid", "liquid"], ["Principle", "differential adsorption", "continuous differential partitioning between two liquids"],
         ["Examples", "column chromatography, TLC", "paper chromatography"]], widths=[3.5, 6.5, 7.0])
N.shade_header()
N.h2("Column chromatography")
N.para("A slurry of <b>alumina or silica gel</b> is filled in a long glass tube with a stopcock and a glass wool plug. The mixture, dissolved in a little solvent, is loaded on top and the mobile phase is poured over it. As it moves down, solutes are adsorbed to different extents and form <b>bands</b>. The <b>less strongly adsorbed</b> component is desorbed and <b>leaves the column first</b>; the strongly adsorbed one is <b>eluted later</b>. Fractions are collected separately and the solvent evaporated.", after=2)
N.figure(fig["column"], 15.5, "Column chromatography – stages of separation (textbook fig. 3.7)")
N.box("remember", "Why bands? (Ex. 2O)", ["Each component has its own degree of adsorption, so each travels at its own speed and occupies its own zone – a band."])
N.h2("Thin Layer Chromatography (TLC)")
N.para("A thin layer (<b>0.2 mm</b>) of silica gel or alumina on a glass plate is the stationary phase – the <b>TLC plate or chromplate</b>. The mixture is spotted about <b>2 cm from one end</b>, and the plate is placed in a closed jar of mobile phase with the spot <b>above</b> the solvent level (otherwise the sample would dissolve into the solvent pool instead of moving up the plate). Components rise to different distances depending on adsorption.", after=2)
N.figure(fig["tlc"], 16.0, "Stages of TLC / paper chromatography and the Rf value (textbook figs. 3.8–3.10)")
N.box("def", "Visualising colourless spots (Ex. 2P)", ["<b>UV light</b> – for fluorescent compounds.", "<b>Iodine chamber</b> – iodine vapour is adsorbed, spots turn brown.",
      "<b>Spraying agent</b> – e.g. <b>ninhydrin</b> for amino acids.", "(Infrared light is NOT used.)"])
N.h2("Paper chromatography (partition)")
N.para("Special paper, <b>Whatman No. 1</b>, is used; <b>water trapped in the paper fibres is the stationary phase</b>. The mixture is spotted 2 cm from one end with a glass capillary and the strip is suspended in a chamber with mobile phase, the spot kept above the solvent. The solvent rises by <b>capillary action</b>, and components partition between water and the mobile phase. The developed strip is the <b>chromatogram</b>.", after=2)
N.h2("Retention factor, Rf")
N.eqn(r"$R_f=\dfrac{\mathrm{distance\ travelled\ by\ the\ solute\ from\ the\ base\ line}}{\mathrm{distance\ travelled\ by\ the\ solvent\ from\ the\ base\ line}}$", fs=13)
N.bullets(["Rf is always less than 1; it has no unit.", "Higher Rf → component less retained by stationary phase (more affinity for mobile phase).", "Under fixed conditions Rf is characteristic of a substance and helps identify it."])
N.table([["", "TLC", "Paper chromatography"], ["Type", "adsorption", "partition"], ["Stationary phase", "silica gel / alumina layer on glass", "water in Whatman paper"],
         ["Speed", "faster, sharper spots", "slower"], ["Common features", "spot 2 cm above base, solvent rises, Rf, visualisation", "same"]], widths=[4, 6.5, 6.5])
N.shade_header()
N.box("exam", "CET / NEET corner", ["Steam distillation (aniline from water) – for steam-volatile, water-immiscible liquids (beyond book, often asked).",
      "Sublimation – camphor, naphthalene, iodine pass directly from solid to vapour.", "Differential extraction ↔ distribution law; Rf ↔ identify compound."])

N.h1("Exercise – Short Answers")
N.para("<b>Q1:</b> A–a  B–a  C–b  D–b  E–d.", after=2)
N.table([["Q2", "Answer"], ["A", "Crystallisation"], ["B", "Residue – insoluble part on filter paper; filtrate – liquid passing through"],
         ["C", "to condense the vapour back to liquid for collection"], ["D", "so the paper sticks to the funnel and does not soak up filtrate"],
         ["E", "water trapped in fibres of Whatman paper"], ["F", "jacket does not fill, cooling poor, vapour escapes"], ["G", "silica gel, alumina"],
         ["H", "immiscible with water, dissolves solute better, unreactive, volatile"], ["I", "so the spot does not dissolve in the solvent pool"],
         ["J", "stationary phase – phase that stays fixed (solid or liquid); saturated solution – cannot dissolve more solute at that temperature"],
         ["K", "simple – b.p. widely different, no column; fractional – b.p. close, uses fractionating column"],
         ["L", "solvent extraction – Sec 4; distillation – vaporisation followed by condensation"], ["M", "see solvent box (Sec 2)"],
         ["N", "adsorption (column, TLC) and partition (paper) – see Sec 5"], ["O, P, Q", "see boxes and comparison table in Sec 5"]], widths=[2, 15])
N.shade_header()
N.para("<b>Q3 (label and explain):</b> use Fig. 2, 5, 6, 7, 8 – labels: funnel, filter paper, residue, filtrate; thermometer, side arm, condenser, water in/out, receiver; separating funnel layers; column, adsorbent, bands; TLC plate, base line, solvent front.", after=2)

N.h1("Quick Revision")
N.table([["Need", "Method"], ["insoluble impurity", "filtration"], ["fast filtration", "suction with Buchner funnel"], ["one main solid", "crystallization"], ["two solids, different solubility", "fractional crystallization"],
         ["b.p. far apart", "simple distillation"], ["b.p. close", "fractional distillation"], ["decomposes at b.p.", "reduced-pressure distillation"], ["organic solute in water", "solvent extraction"],
         ["tiny amounts / coloured mixtures", "chromatography"], ["Rf", "solute distance / solvent distance"]], widths=[7, 10])
N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Liquid collected after filtration is", ["residue", "filtrate", "mother liquor", "distillate"], "b"), ("Safety bottle in suction filtration prevents", ["air entry", "filtrate entering pump", "cracking", "evaporation"], "b"),
        ("Glycerol from spent lye is obtained by", ["steam distillation", "reduced-pressure distillation", "crystallization", "sublimation"], "b"),
        ("Stationary phase in paper chromatography", ["paper cellulose", "water in fibres", "solvent", "alumina"], "b"), ("Chromatography was discovered by", ["Tswett", "Dalton", "Whatman", "Soxhlet"], "a"),
        ("Rf value is always", ["> 1", "< 1", "= 1", "negative"], "b"), ("Amino acid spots are seen with", ["iodine", "ninhydrin", "UV only", "IR"], "b"),
        ("Crude oil fractions are separated by", ["simple distillation", "fractional distillation", "extraction", "filtration"], "b"),
        ("In column chromatography the component eluted first is", ["most strongly adsorbed", "least strongly adsorbed", "heaviest", "coloured"], "b"),
        ("Thickness of adsorbent in TLC", ["2 mm", "0.2 mm", "2 cm", "0.02 mm"], "b")])
N.answer_key()
N.coverage(["crude", "physical properties", "filtration", "Residue", "Filtrate", "Filtration under suction", "safety bottle", "Buchner funnel", "Crystallization", "saturated solution",
    "Hot filtration", "supersaturated", "mother liquor", "trial and error", "copper sulphate", "benzoic acid", "Fractional crystallization", "Distillation", "Simple distillation",
    "condenser", "thermometer", "acetone", "Fractional distillation", "fractionating column", "petroleum", "reduced pressure", "glycerol", "Solvent extraction", "immiscible",
    "Continuous extraction", "Soxhlet", "Chromatography", "chroma", "Tswett", "1903", "stationary phase", "mobile phase", "Adsorption chromatography", "Partition chromatography",
    "Column chromatography", "alumina", "silica gel", "glass wool", "bands", "Thin Layer Chromatography", "chromplate", "UV light", "Iodine", "ninhydrin", "Whatman", "capillary action",
    "chromatogram", "Retention factor"])
out = os.path.join(ROOT, "NOTES", "C11_Ch03_Analytical_Techniques", "C11_Ch03_Some_Analytical_Techniques_Notes.docx")
print(N.save(out, "Some Analytical Techniques – Notes"))
