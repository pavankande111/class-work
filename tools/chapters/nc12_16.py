"""Gurukul NOTES – Chemistry XII, Ch 16 Green Chemistry and Nanochemistry."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nc12_16_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
# atom economy butan-1-ol -> 1-bromobutane (book values)
bu_oh = 4 * 12 + 10 + 16; nabr = 23 + 80; h2so4 = 2 + 32 + 64
assert (bu_oh, nabr, h2so4) == (74, 103, 98) and bu_oh + nabr + h2so4 == 275
bubr = 4 * 12 + 9 + 80
assert bubr == 137 and abs(137 / 275 * 100 - 49.81) < 0.05
# sum of product masses must equal reactant mass (balanced)
assert bubr + (23 + 1 + 32 + 64) + 18 == 275            # BuBr + NaHSO4 (120) + H2O
# surface area of cube subdivision
for n_side in (1, 2, 3): assert 6 * n_side ** 3 * (1 / n_side) ** 2 == 6 * n_side ** 3 / n_side ** 2 == 6 * n_side
assert (6, 12, 18) == tuple(6 * n for n in (1, 2, 3))
assert abs(100 * 1e-9 - 1e-7) < 1e-20
assert 288 < 303 < 371                                  # Na cluster m.p. rises toward bulk

N = Notes("CHEMISTRY", "Ch16", class_label="12")
N.title("Chapter 16 : Green Chemistry and Nanochemistry", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Green chemistry – definition, sustainable development, the twelve principles with illustrations, atom-economy calculation, role of green chemistry",
      "Nanochemistry – nanoscience, nanotechnology, nanomaterial, 0D/1D/2D structures, size-dependent properties (colour, surface area, catalysis, melting point, strength, conductivity)",
      "Synthesis (top-down / bottom-up, sol–gel), characterisation techniques (UV-vis, XRD, SEM, TEM, FTIR), applications, advantages and risks"])
N.h1("PART A – GREEN CHEMISTRY")
N.h1("1. Introduction and Definition")
N.para("Chemistry improves the quality of life, but its products and processes also threaten health and the environment; energy crisis and pollution are the major global problems of the 21st century. <b>Green chemistry</b> (concept coined by <b>Paul T. Anastas</b>, the 'father of green chemistry', now at Yale University's Center for Green Chemistry and Green Engineering) is the answer.")
N.box("def", "Green chemistry", ["The <b>use of chemistry for pollution prevention</b> by environmentally conscious design of chemical products and processes that <b>reduce or eliminate the use or generation of hazardous substances</b>.", "It aims to maximise efficiency and minimise hazardous effects on human health and the environment."])
N.box("def", "Sustainable development", ["Development that <b>meets the needs of the present without compromising the ability of future generations to meet their own needs</b>. Green chemistry contributes to it by following its twelve principles."])
N.h1("2. Twelve Principles of Green Chemistry")
N.figure(fig["principles"], 15.5, "The twelve principles of green chemistry.")
N.table([["No.", "Principle", "Meaning and illustration (from the book)"],
         ["1", "<b>Prevention of waste</b>", "Prevent waste rather than treat it afterwards – <b>zero waste technology</b>: waste of one process is raw material of another (bottom ash of thermal power station → cement and bricks; machinery cleaning effluent → coolant water)."],
         ["2", "<b>Atom economy</b>", "Incorporate the maximum number of reactant atoms into the desired product (see calculation below)."],
         ["3", "<b>Less hazardous chemical synthesis</b>", "Routes should be as safe as possible; DDT (harmful to living things) was replaced by BHC – its γ-isomer <b>gammexane (lindane)</b> is the insecticide."],
         ["4", "<b>Designing safer chemicals</b>", "Products that are less toxic or need less toxic raw materials (protects workers). Adipic acid: benzene route (benzene is carcinogenic and a volatile organic compound) replaced by <b>enzymatic synthesis from glucose</b> (Draths and Frost)."],
         ["5", "<b>Safer solvents and auxiliaries</b>", "Use benign solvents: <b>water or supercritical CO₂</b> instead of volatile halogenated solvents (CH₂Cl₂, CHCl₃, CCl₄); minimise solvent quantity (they make up much of the waste)."],
         ["6", "<b>Design for energy efficiency</b>", "Run reactions at ambient temperature and pressure – catalysts, micro-organisms (biocatalysts), microwave heating, better heating systems."],
         ["7", "<b>Renewable feedstocks</b>", "Use plant/agricultural raw materials rather than crude oil (non-renewable); products are generally biodegradable and resources are saved for future generations."],
         ["8", "<b>Reduce derivatives</b>", "Avoid protecting/deprotecting groups – extra reagents, extra waste, poor atom economy. Example: m-hydroxybenzaldehyde → m-hydroxybenzoic acid needs –OH protection with C₆H₅CH₂Cl, oxidation of –CHO with [O], then deprotection; biocatalytic steps need no protection."],
         ["9", "<b>Catalysis</b>", "Catalysts increase rate and selectivity, cut waste, time and energy: Ni – hydrogenation of oil; Fe (Mo promoter) – Haber's NH₃; Ziegler–Natta (Et₃Al + TiCl₄) – HDPE; V₂O₅ – contact process H₂SO₄; Fe/Co – Fischer–Tropsch gasoline."],
         ["10", "<b>Design for degradation</b>", "Products should break down to non-toxic, non-persistent, non-bioaccumulative substances (biodegradable polymers and pesticides). Plastic recycling codes help sorting."],
         ["11", "<b>Real-time analysis for pollution prevention</b>", "In-process monitoring and control before hazardous substances form – vital in chemical industries and nuclear reactors."],
         ["12", "<b>Safer chemistry for accident prevention</b>", "Choose substances that minimise explosions, fires, releases; gases are riskier than non-volatile liquids or solids."]], widths=[1.2, 4.6, 11.2]); N.shade_header()
N.h2("Atom economy")
N.box("deriv", "% atom economy", ["% atom economy = (formula mass of desired product / sum of formula masses of all reactants) × 100", "A high value means most reactant atoms end up in the product and little waste forms."])
N.example("Butan-1-ol → 1-bromobutane: CH₃CH₂CH₂CH₂OH + NaBr + H₂SO₄ → CH₃CH₂CH₂CH₂Br + NaHSO₄ + H₂O", ["Reactants: C₄H₁₀O 74 + NaBr 103 + H₂SO₄ 98 = <b>275 u</b>.", "Desired product C₄H₉Br = 4(12) + 9 + 80 = <b>137 u</b>.", "% atom economy = 137 / 275 × 100 ≈ 49.8 % (the book prints 49.81 %)."], "≈ 49.8 % (more than half of the reactant mass ends as waste NaHSO₄ + H₂O)")
N.para("An addition or rearrangement reaction can have 100 % atom economy; substitution and elimination reactions waste atoms in by-products.")
N.h2("Plastic recycling codes (Fig. in the book)")
N.table([["Code", "Plastic", "Used in", "Status"], ["1 PETE/PET", "polyethylene terephthalate", "soft-drink, water bottles, food trays", "hard to clean, absorbs bacteria/flavours – avoid reuse"], ["2 HDPE", "high density polyethylene", "shampoo and cleaner bottles", "no known chemicals transmitted"], ["3 V / PVC", "vinyl", "cooking-oil bottles, food packaging", "phthalates may interfere with hormones – avoid"], ["4 LDPE", "low density polyethylene", "bread and shopping bags", "no known chemicals transmitted"], ["5 PP", "polypropylene", "syrup bottles, straws", "no known chemicals transmitted"], ["6 PS", "polystyrene", "disposable cups, egg cartons", "may leach styrene (possible carcinogen) – avoid"], ["7 Other", "miscellaneous (polycarbonate, nylon)", "water jugs", "may contain bisphenol A – avoid"]], widths=[2.5, 4.5, 5, 5]); N.shade_header()
N.h2("Role of green chemistry")
N.bullets(["Reduces capital expenditure and prevents pollution at source; promotes industrial ecology.", "Protects the <b>ozone layer</b> and helps control the <b>greenhouse effect</b> (global warming).", "Earth can handle some waste, but pollution becomes unsustainable when this natural capacity is exceeded."])
N.h1("PART B – NANOCHEMISTRY")
N.h1("3. Nanoscience, Nanotechnology and Nanomaterials")
N.figure(fig["scale"], 15.5, "The nanoscale on a logarithmic size scale.")
N.box("def", "Key definitions", ["<b>Nanoscience:</b> study of phenomena and manipulation of materials at atomic, molecular and macromolecular scales, where properties differ significantly from those at a larger scale.",
      "<b>Nanotechnology:</b> design, characterisation, production and application of structures, devices and systems by controlling shape and size at the nanometre scale.",
      "<b>Nanomaterial:</b> material with at least one dimension in 1–100 nm (larger than single atoms, smaller than bacteria and cells); nanoparticles, nanowires, nanotubes.",
      "<b>Nanochemistry:</b> chemistry + nanoscience – design and synthesis of materials of nanoscale size, shape, structure and composition and their organisation into functional architectures."])
N.para("'Nano' is Greek for <b>dwarf</b>; 1 nm = one billionth of a metre = 10⁻⁹ m. At 1–100 nm the optical, structural, thermal, catalytic, magnetic and electrical properties change with size and differ from the bulk material.")
N.h2("Dimensions of nanostructures")
N.table([["Type", "Dimensions in nanoscale (< 100 nm)", "Examples"], ["Zero-dimensional (0D)", "all three", "nanoparticles, quantum dots, nanoshells, nanorings, microcapsules"], ["One-dimensional (1D)", "two", "nanowires, nanorods, nanotubes, fibres"], ["Two-dimensional (2D)", "one", "thin films, layers, coatings"]], widths=[4.5, 5.5, 7]); N.shade_header()
N.h1("4. Characteristic Features of Nanoparticles")
N.bullets(["<b>Colour:</b> an optical property that changes – bulk gold is shining yellow but a cube of only ~100 gold atoms is <b>red</b>; the ruby-red colour of ancient glass is due to gold and silver nanoparticles in the glass.",
           "<b>Surface area:</b> very high surface-to-volume ratio; the total volume is unchanged but the surface area rises on subdivision, giving more reaction sites and higher reactivity."])
N.figure(fig["surface"], 15.5, "Subdividing a 1 m³ cube increases its total surface area.")
N.bullets(["<b>Catalytic activity:</b> larger surface → better heterogeneous catalysts, easily separated and recycled: Pd, Pt nanoparticles in hydrogenation; TiO₂, ZnO in photocatalysis; gold, unreactive in bulk, becomes an excellent catalyst as nanoparticles.",
           "<b>Thermal properties (melting point):</b> depends on size – sodium clusters of 1000 atoms melt at 288 K, of 10 000 atoms at 303 K, bulk sodium at 371 K.",
           "<b>Mechanical strength:</b> copper and palladium clusters of 5–7 nm diameter can be up to 500 % harder than the bulk metal.",
           "<b>Electrical conductivity</b> changes: a carbon nanotube may behave as a conductor or a semiconductor."])
N.h1("5. Synthesis of Nanomaterials")
N.figure(fig["synth"], 15.5, "Top-down and bottom-up approaches; steps of the sol–gel process.")
N.bullets(["<b>Top-down:</b> bulk solid is broken (dis-assembled) into finer pieces until they consist of only a few atoms.",
           "<b>Bottom-up:</b> atoms, molecules and clusters self-assemble into larger structures – e.g. nanoparticles by colloidal dispersion.",
           "<b>Sol–gel process</b> (wet chemical, room temperature, widely used for oxide materials): <b>sol</b> = dispersion of colloidal particles (1–100 nm) in a liquid; <b>gel</b> = interconnected rigid network with sub-micrometre pores and long polymeric chains. Steps: hydrolysis, polycondensation, ageing, drying, dehydration (heating up to 800 °C). Reactions: <b>MOR + H₂O → MOH + ROH</b> (hydrolysis of metal alkoxide) and <b>MOH + ROM → M–O–M + ROH</b> (condensation)."])
N.h2("Characterisation techniques (Table 16.1)")
N.table([["Technique", "Instrument", "Information obtained"], ["UV–visible spectroscopy", "UV–visible spectrophotometer", "preliminary confirmation of formation of nanoparticles"], ["X-ray diffraction (XRD)", "X-ray diffractometer", "particle size, crystal structure, geometry"], ["Scanning electron microscopy (SEM)", "scanning electron microscope", "surface structure – morphology"], ["Transmission electron microscopy (TEM)", "transmission electron microscope", "particle size"], ["FTIR", "Fourier-transform infrared spectrophotometer", "absorption by functional groups, binding nature"]], widths=[5, 5.5, 6.5]); N.shade_header()
N.h1("6. History and Natural Nanomaterials")
N.bullets(["Nanomaterials have been used for centuries (ruby-red glass, lustre on medieval pottery from spherical metallic nanoparticles), but understanding them as nanostructures is recent, thanks to advanced instruments.",
           "<b>Carbon black</b> (nanostructured, discovered 1900 as printed) strengthens car tyres and increases their life; <b>fumed silica</b> in silicone rubber, coatings, sealants, adhesives. <b>Carbon nanotubes</b> – graphite sheets rolled to nanosized diameter, highest strength; fullerenes were found after the scanning tunnelling microscope (STM, 1980).",
           "Milestones shown in the book: Watson and Crick (1953), Richard Feynman (1959), Von Neumann machines (1966), Eric Drexler (1986), the term 'nanotechnology' by Nario Taniguchi (1974)."])
N.h1("7. Applications, Advantages and Disadvantages")
N.bullets(["Stronger, lighter, cleaner surfaces: scratch-proof eyeglasses, crack-resistant paints, <b>sunscreens containing ZnO and TiO₂ nanoparticles</b> that absorb or reflect UV rays.",
           "Electronics: e.g. MRAM (magnetoresistive random access memory); energy: cheaper solar power and better storage devices; medicine: smart drugs for cancer and diabetes.",
           "<b>Water purification:</b> filters coated with <b>silver nanoparticles</b> are effective bacterial disinfectants and remove <i>E. coli</i>; 1.1 billion people lack improved water supply.",
           "<b>Self-cleaning materials – lotus effect:</b> leaves of the lotus (<i>Nelumbo nucifera</i>) are <b>superhydrophobic</b> because of surface nanostructures; water rolls off carrying dirt – the basis of self-cleaning windows. Sol–gel coatings give water-repellent windscreens.",
           "<b>Disadvantages:</b> 'nano pollution' (air pollution by nanoparticles); inhaled nanoparticles deposit in the respiratory tract and lungs and can damage them; health effects depend on size, chemical composition and shape."])
N.h1("Exercise – Answers")
N.table([["Q", "Answer"],
         ["1", "i-b (sustainable development);  ii-b (lindane);  iii-b (Greek word meaning dwarf);  iv-a (absorption by functional groups);  v-d (Paul T. Anastas)"],
         ["2", "i. % atom economy = (formula mass of desired product / sum of formula masses of all reactants) × 100;  ii. lindane (gammexane);  iii. scanning electron microscopy (SEM);  iv. carbon black;  v. the book credits the invention of STM to 1980 – scientists Binnig and Rohrer;  vi. 1 nm = 10⁻⁹ m."],
         ["3 i–ii", "i. definitions in section 1;  ii. role of green chemistry – section 2 (role)."],
         ["3 iii", "a. X-ray diffraction;  b. transmission electron microscope;  c. scanning tunnelling microscope;  d. Fourier-transform infrared;  e. scanning electron microscope."],
         ["3 iv–viii", "iv. definitions in section 3;  v. silver nanoparticle-coated filters kill bacteria and remove E. coli;  vi. ZnO and TiO₂ – absorb/reflect harmful UV rays and protect skin;  vii. use water or supercritical CO₂ in place of CH₂Cl₂, CHCl₃, CCl₄;  viii. a catalyst alters the rate without being consumed – e.g. Ni (hydrogenation), V₂O₅ (contact process)."],
         ["4", "i. any three principles (section 2);  ii. atom economy with the butan-1-ol example (49.8 %);  iii. minimisation of steps – avoid protecting groups, e.g. m-hydroxybenzoic acid example;  iv. sol and gel – section 5;  v. lotus."]], widths=[2, 15]); N.shade_header()
N.h1("Quick Revision")
N.table([["Topic", "Key fact"], ["Green chemistry", "pollution prevention at design stage; Anastas; 12 principles"], ["Atom economy", "(M of product / ΣM of reactants) × 100; butan-1-ol → 1-bromobutane = 49.8 %"], ["Safer solvents", "water, supercritical CO₂"], ["Nanoscale", "1–100 nm; 1 nm = 10⁻⁹ m; 'nano' = dwarf"], ["0D / 1D / 2D", "particles / wires, tubes / films"], ["Size effects", "colour, surface area, catalysis, melting point, strength, conductivity"], ["Synthesis", "top-down (break bulk), bottom-up (assemble), sol–gel"], ["Techniques", "UV-vis, XRD, SEM, TEM, FTIR"], ["Applications", "sunscreen ZnO/TiO₂, Ag water filters, lotus effect, carbon black tyres"]], widths=[4, 13]); N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("The γ-isomer of BHC is", ["DDT", "lindane", "chloroform", "benzene"], "b"), ("Which solvent is 'green'?", ["CCl₄", "CHCl₃", "supercritical CO₂", "CH₂Cl₂"], "c"), ("The size range of nanomaterials", ["1–100 nm", "1–100 µm", "0.1–1 nm", "1–100 mm"], "a"), ("Which technique gives surface morphology?", ["XRD", "FTIR", "SEM", "UV–vis"], "c"),
        ("Sunscreen nanoparticles", ["Ag and Au", "ZnO and TiO₂", "Fe₂O₃", "SiO₂"], "b"), ("Atom economy is highest for", ["substitution", "elimination", "addition", "decomposition with by-products"], "c"), ("Number of steps in the sol–gel route that follow hydrolysis (book): condensation, ageing, drying and", ["dehydration", "distillation", "electrolysis", "sublimation"], "a"), ("Carbon black is used to", ["decolourise sugar", "increase life of tyres", "purify water", "make sunscreen"], "b"),
        ("Self-cleaning lotus leaves are", ["hydrophilic", "superhydrophobic", "porous", "amorphous"], "b"), ("Prefix 'nano' comes from the Greek word for", ["billion", "dwarf", "small", "particle"], "b")])
N.answer_key()
N.coverage(["Anastas", "sustainable development", "atom economy", "49.81", "lindane", "supercritical", "nanoscience", "nanotechnology", "nanochemistry", "carbon black", "lotus", "FTIR", "top-down", "bottom-up", "ZnO", "TiO₂", "nano pollution"])
out = os.path.join(ROOT, "NOTES", "C12_Ch16_Green_Chemistry_Nanochemistry", "C12_Ch16_Green_Chemistry_Nanochemistry_Notes.docx")
print(N.save(out, "Green Chemistry and Nanochemistry – Notes"))
