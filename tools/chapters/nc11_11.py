"""Gurukul NOTES – Chemistry XI, Ch 11 Adsorption and Colloids."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
from nf import eq
import nc11_11_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
# surface-area / volume ratio of a sphere = 3/r  (activity)
for r in (1.0, 0.1, 0.01): assert abs(4 * 3.141592653589793 * r**2 / (4 / 3 * 3.141592653589793 * r**3) - 3 / r) < 1e-6
assert 3 / 0.01 == 300 and 3 / 1 == 3
# cube of side 1 cm cut into 10^3 cubes of side 1 mm: area 6 cm2 -> 60 cm2
assert 6 * 1 == 6 and abs(1000 * 6 * 0.1**2 - 60.0) < 1e-9
e = eq
E = dict(agcl=e(["NaCl", "AgNO3"], ["AgCl", "NaNO3"]), so3=e(["2SO2", "O2"], ["2SO3"], "NO"), h2o2=e(["2H2O2"], ["2H2O", "O2"]),
         suc=e(["C12H22O11", "H2O"], ["2C6H12O6"], "H₂SO₄"), haber=e(["N2", "3H2"], ["2NH3"], "Fe, K₂O, Al₂O₃"), chl=e(["4CHCl3", "3O2"], ["4COCl2", "2H2O", "2Cl2"]),
         s=e(["SO2", "2H2S"], ["3S", "2H2O"]), au=e(["2AuCl3", "3HCHO", "3H2O"], ["2Au", "3HCOOH", "6HCl"]), fe=e(["FeCl3", "3H2O"], ["Fe(OH)3", "3HCl"]),
         ch4=e(["CO", "3H2"], ["CH4", "H2O"], "Ni"), meoh=e(["CO", "2H2"], ["CH3OH"], "Cu/ZnO–Cr₂O₃"), eth1=e(["2C2H4", "O2"], ["2CH3CHO"], "Pd/Al₂O₃"))

N = Notes("CHEMISTRY", "Ch11", class_label="11")
N.title("Chapter 11 : Adsorption and Colloids", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Adsorption – why it occurs, adsorbent/adsorbate, desorption, sorption; adsorption vs absorption",
      "Physisorption vs chemisorption; factors affecting adsorption of gases on solids; Freundlich isotherm",
      "Applications of adsorption; catalysis – homogeneous, heterogeneous, inhibitors, promoters, adsorption theory, selectivity, zeolites",
      "Colloids – classification, preparation, purification, properties (Tyndall, Brownian, electrophoresis), coagulation, Hardy–Schulze rule, emulsions, applications"])

N.h1("1. Adsorption")
N.para("A metal spoon dipped in milk is coated with a film of milk; a cold bottle becomes wet outside as water vapour condenses on it; charcoal shaken with methylene blue decolourises the dye. In each case a substance <b>accumulates on the surface</b> of another – this is <b>adsorption</b>.")
N.h2("1.1 Why does adsorption occur?")
N.para("A molecule in the bulk of a liquid or solid is pulled equally from all sides; a surface molecule (or ion of a crystal) has <b>unbalanced, unsaturated forces</b> (Fig. 11.1) and attracts gases or dissolved substances that touch it. The attraction is by <b>London dispersion / van der Waals forces</b>, which are short-range and additive. The surface tension (energy needed to enlarge the surface by unit area) tends to a minimum – adsorption lowers the surface free energy, so it is spontaneous.")
N.figure(fig["surface"], 12, "Unbalanced forces at the surface – bulk molecule A and surface molecule B (textbook fig. 11.1).")
N.table([["Term", "Meaning"], ["Adsorbent", "the material in the bulk on whose surface adsorption occurs (charcoal, silica gel, finely divided Pt, Pd, Ni)"], ["Adsorbate", "the substance that accumulates on the surface (gas, dye, acetic acid)"],
         ["Desorption", "removal of an adsorbed substance from the surface"], ["Sorption", "adsorption and absorption occurring together – e.g. a chalk dipped in ink: the dye is adsorbed on the surface while the solvent goes deep into the chalk"]], widths=[3.2, 13.8])
N.shade_header()
N.box("exam", "Why can we read a blackboard written with chalk?", ["Chalk particles are <b>adsorbed</b> on the rough surface of the board and stay on it – the board is the adsorbent, chalk the adsorbate."])
N.h2("1.2 Adsorption and absorption (Table 11.1)")
N.table([["Adsorption", "Absorption"], ["Surface phenomenon – matter concentrated only at the surface", "Bulk phenomenon – matter uniformly distributed throughout the bulk"], ["Concentration high only at the surface", "Concentration uniform throughout"],
         ["Depends on temperature and pressure", "Independent of temperature and pressure"], ["Accompanied by evolution of heat (heat of adsorption)", "No heat evolved or absorbed"], ["Depends on surface area", "Independent of surface area"],
         ["e.g. acetic acid / gases on activated charcoal", "e.g. water absorbed by cotton, ink by blotting paper"]], widths=[8.5, 8.5])
N.shade_header()
N.h2("1.3 Examples of adsorption")
N.bullets(["Gases H₂, O₂ adsorbed by finely divided Pt, Pd, Cu, Ni.", "N₂ and CO₂ adsorbed by activated charcoal.", "Removal of colouring matter (methylene blue) by charcoal; raw sugar solution is decolourised by animal charcoal (Exercise 3J) – the coloured impurities are adsorbed."])

N.h1("2. Types of Adsorption")
N.h2("2.1 Physical adsorption (physisorption)")
N.para("Adsorbate is held by weak van der Waals forces, like those that condense a gas into a liquid; so the <b>heat of adsorption (20–40 kJ mol⁻¹)</b> is of the order of heat of condensation. Not specific (all gases adsorb on all solids), <b>reversible</b>, favoured by <b>low temperature</b> and high pressure, equilibrium is attained rapidly, and <b>multimolecular layers</b> may form at high pressure.")
N.h2("2.2 Chemical adsorption (chemisorption)")
N.para("First investigated by <b>Irving Langmuir (1916)</b>. The adsorbate is held by <b>chemical bonds</b> (covalent or ionic). It is <b>specific</b>, usually exothermic with <b>heat of adsorption 40–200 kJ mol⁻¹</b>, irreversible, forms only a <b>monomolecular layer</b>, and has a large energy of activation (<b>activated adsorption</b>). It increases with temperature at first (more molecules possess the activation energy) but decreases at very high temperature as the bonds break. (Exception: adsorption of H₂ on glass is endothermic because H₂ dissociates.) At low T a physisorbed gas may change over to chemisorption as T is raised – e.g. N₂ on iron: physisorbed at low T, chemisorbed as iron nitride at high T, desorbed at very high T.")
N.table([["Physisorption", "Chemisorption"], ["van der Waals forces (weak)", "chemical bonds (covalent/ionic)"], ["Not specific – all gases on all solids", "Highly specific – needs possibility of bond formation (O₂ on W, H₂ on Ni)"],
         ["ΔH 20–40 kJ mol⁻¹", "ΔH 40–200 kJ mol⁻¹"], ["Low temperature; decreases as T rises", "High temperature; falls at very high T"], ["Reversible", "Irreversible"], ["Multimolecular layer possible", "Monomolecular layer only"],
         ["No activation energy", "Large activation energy"]], widths=[8.5, 8.5])
N.shade_header()

N.h1("3. Factors Affecting Adsorption of Gases on Solids")
N.numbered(["<b>Nature of adsorbate:</b> easily liquefiable gases (high critical temperature) are adsorbed more: SO₂ (T<sub>c</sub> 430 K, 380 cm³), Cl₂ (417 K, 235 cm³), NH₃ (406 K, 181 cm³), HCl (324 K, 72 cm³) ≫ N₂ (126 K, 8 cm³). (Table 11.3 – the volume adsorbed rises with critical temperature.)",
            "<b>Nature of adsorbent:</b> porous solids with large surface area for their mass – activated charcoal, silica gel – are effective.",
            "<b>Surface area:</b> adsorption ∝ surface area; finely divided metals, rough surfaces and colloids are good adsorbents. (Activity: surface/volume ratio of a sphere = 3/r, so it increases as the radius decreases.)",
            "<b>Temperature:</b> adsorption is exothermic, so by Le Chatelier’s principle it is favoured by <b>low temperature</b>; at constant P the amount adsorbed falls as T rises (193 K → 273 K, Fig. 11.2).",
            "<b>Pressure:</b> at constant T the amount adsorbed rises with P and finally becomes independent of P when the surface is fully covered (saturation)."])
N.box("exam", "Why is a finely divided substance a better adsorbent?", ["Adsorption occurs only at the surface. Subdividing a solid greatly increases its surface area for the same mass (cutting a 1 cm cube into 10³ cubes of 1 mm raises the area from 6 cm² to 60 cm²), so more adsorbate can be held."])

N.h2("3.1 Adsorption isotherm – Freundlich equation")
N.para("The relation between the amount adsorbed per unit mass of adsorbent and the equilibrium pressure (or concentration) at a <b>constant temperature</b> is the <b>adsorption isotherm</b>. Freundlich’s empirical equation:")
N.eqn(r"$\dfrac{x}{m} = k\,P^{1/n}\quad (n>1)\qquad\qquad \log\dfrac{x}{m} = \log k + \dfrac{1}{n}\log P$", fs=14)
N.bullets(["x = mass of gas adsorbed, m = mass of adsorbent, P = equilibrium pressure; k and n are constants depending on adsorbate, adsorbent and temperature. For solutions P is replaced by concentration C: x/m = kC<sup>1/n</sup>.",
           "A plot of log(x/m) against log P (or log C) is a <b>straight line</b>: <b>slope = 1/n</b>, <b>intercept = log k</b>. 1/n lies between 0 and 1.",
           "1/n = 0: x/m = constant (adsorption independent of pressure – saturation). 1/n = 1: x/m = kP (directly proportional to pressure). Experimental isotherms tend to saturate at high pressure; the equation holds over a limited range of pressure."])
N.figure(fig["freundlich"], 16, "Effect of T and P; adsorption isotherm; Freundlich log–log plot (textbook figs. 11.2–11.4).")

N.h2("3.2 Applications of adsorption")
N.table([["Application", "Principle / example"], ["Heterogeneous catalysis", "Fe in Haber process, Pt in contact process, Ni in hydrogenation of oils"], ["Gas masks", "activated charcoal adsorbs poisonous gases (coal mines)"],
         ["Control of humidity", "silica and alumina gels adsorb moisture"], ["High vacuum", "coconut charcoal cooled by liquid air adsorbs the last traces of gas"],
         ["Adsorption indicators", "eosin, fluorescein in precipitation titrations: " + E["agcl"] + "; at the end point fluorescein is adsorbed on the AgCl, giving pale yellow → reddish pink"],
         ["Separation of inert gases", "different noble gases adsorb to different extents on coconut charcoal"], ["Froth flotation", "pine oil preferentially wets (adsorbs on) the sulphide ore, which rises in the froth"],
         ["Chromatography", "selective adsorption on silica or alumina gel"], ["Water purification, surface-area determination", "—"]], widths=[4.6, 12.4])
N.shade_header()

N.h1("4. Catalysis")
N.para("A <b>catalyst</b> is a substance which, when added to a reacting system, increases the rate of the reaction without itself undergoing any permanent chemical change. Catalysts lower the temperature and energy cost of industrial processes.")
N.h2("4.1 Homogeneous catalysis")
N.para("Reactants and catalyst are in the <b>same phase</b>.")
N.bullets(["Decomposition of aqueous H₂O₂ catalysed by I⁻ (both in the same aqueous phase): " + E["h2o2"],
           "Lead-chamber process – NO catalyses oxidation of SO₂: " + E["so3"],
           "Hydrolysis of sucrose catalysed by H⁺: " + E["suc"] + " (glucose + fructose).", "Enzyme catalysis (biological)."])
N.h2("4.2 Heterogeneous catalysis")
N.para("Reactants and catalyst are in <b>different phases</b> – generally a solid catalyst with gaseous or liquid reactants; the reaction occurs on the catalyst surface.")
N.bullets(["Haber process: " + E["haber"] + ". <b>Promoters</b> improve the catalyst: Al₂O₃ prevents fusion of Fe particles, K₂O causes chemisorption of nitrogen atoms; Mo is also used.",
           "Hydrogenation of vegetable oil (C=C) to solid vanaspati ghee (C–C) with finely divided <b>Ni</b>, Pd or Pt.",
           "<b>Catalytic converter</b> in vehicle exhaust turns CO, NO etc. into CO₂, H₂O, N₂, O₂. Lead is a <b>poison</b> (it is adsorbed on and blocks the surface), so such cars need unleaded petrol."])
N.h2("4.3 Inhibitors")
N.para("Substances that <b>decrease</b> the rate of a reaction. Chloroform in air forms poisonous phosgene: " + E["chl"] + " – 2% ethanol is added as an inhibitor. H₂O₂ decomposition (" + E["h2o2"] + ") is inhibited by dilute acid or glycerol.")
N.h2("4.4 Adsorption theory of heterogeneous catalysis")
N.figure(fig["catalysis"], 16, "The five steps of heterogeneous catalysis.")
N.para("The cycle repeats with fresh reactant molecules replacing the products – this explains why the catalyst is unchanged in mass and chemical composition at the end.")
N.bullets(["<b>Catalytic activity</b> depends on the strength of chemisorption: reactants must be adsorbed strongly enough to be held, but not so strongly that they are immobilised. d-block metals such as Fe, V, Cr adsorb O₂, C₂H₂, C₂H₄, CO, H₂, CO₂, N₂ strongly; Mn and Cu cannot adsorb N₂ and CO₂; Mg and Li adsorb O₂ selectively.",
           "<b>Selectivity:</b> the same reactants give different products with different catalysts – " + E["eth1"] + " (Ag/Al₂O₃ instead gives ethylene oxide); " + E["ch4"] + "; " + E["meoh"],
           "<b>Shape-selective catalysis – zeolites:</b> aluminosilicates with a 3-D network in which some Si are replaced by Al (Al–O–Si framework) giving a microporous structure; the reaction depends on the size and shape of reactants/products and the pores. ZSM-5 converts alcohols directly to gasoline (a hydrocarbon mixture) by dehydration."])

N.h1("5. Colloids")
N.para("A solution has solute particles of 0.1–2 nm (ion or small molecule): transparent, no settling. A suspension has particles large enough to see and settle. Between them are <b>colloids</b> – heterogeneous mixtures whose dispersed-phase particles have diameters of <b>2–500 nm</b> (10⁻⁹ m to 10⁻⁶ m): translucent, and they do not settle on standing. The substance in the largest proportion is the <b>dispersion medium</b>; the other component is the <b>dispersed phase</b>. Examples: milk, butter, jelly, mayonnaise, fog; the blue colour of sky (scattering of blue light by dust and water droplets), blood (plasma proteins in water), fertile soil (humus acts as a protective colloid).")
N.h2("5.1 Classification by physical state (Table 11.4)")
N.table([["Dispersed phase", "Medium", "Type", "Examples"], ["solid", "solid", "solid sol", "coloured glass, gem stones"], ["solid", "liquid", "sol / gel", "paints, gelatin, muddy water, starch solution"], ["solid", "gas", "aerosol", "smoke, dust"],
         ["liquid", "solid", "gel", "cheese, butter, jelly"], ["liquid", "liquid", "emulsion", "milk, hair cream"], ["liquid", "gas", "aerosol", "fog, mist, cloud, sprays"], ["gas", "solid", "solid sol (foam)", "pumice stone, foam rubber"],
         ["gas", "liquid", "foam", "froth, whipped cream, soap lather"]], widths=[3.2, 2.6, 3.6, 7.6])
N.shade_header()
N.h2("5.2 Classification by affinity (lyophilic and lyophobic)")
N.table([["Lyophilic (liquid-loving)", "Lyophobic (liquid-hating)"], ["Formed by direct mixing (gelatin, starch, gum)", "Formed only by special methods (Au, Ag, Fe(OH)₃, As₂S₃)"], ["Reversible", "Irreversible"],
         ["Self-stabilised", "Unstable – need traces of stabiliser"], ["Coagulated only by large amounts of electrolyte", "Coagulated by small amounts of electrolyte"], ["Particles not easily seen even in ultramicroscope", "Particles easily detected in ultramicroscope"],
         ["Viscosity much higher than medium; surface tension lower", "Viscosity and surface tension ≈ those of the medium"]], widths=[8.5, 8.5])
N.shade_header()
N.h2("5.3 Classification by molecular size")
N.bullets(["<b>Multimolecular</b> – aggregates of many atoms/small molecules (< 10³ pm) held by van der Waals forces: gold sol, sulphur sol (S₈).", "<b>Macromolecular</b> – giant molecules of colloidal size: starch, cellulose, proteins, polythene, nylon.",
           "<b>Associated colloids (micelles)</b> – behave as normal electrolytes at low concentration but aggregate at higher concentration: soap, detergent."])
N.para("<b>Soap micelle:</b> a soap molecule has a long hydrophobic hydrocarbon <b>tail</b> and a hydrophilic ionic <b>head</b> (carboxylate). In water the molecules arrange into spheres with the tails pointing to the centre and the heads on the surface – this makes the dispersion stable and explains the cleansing action (oily dirt is trapped in the hydrophobic interior).", after=2)
N.figure(fig["micelle"], 6.5, "Soap micelle in water (textbook fig. 11.5).")

N.h1("6. Preparation and Purification of Colloids")
N.bullets(["<b>Chemical methods</b> – oxidation, reduction, hydrolysis or double decomposition give insoluble products that aggregate into sols: " + E["s"] + " (oxidation, sulphur sol); " + E["au"] + " (reduction, gold sol); " + E["fe"] + " (hydrolysis, red Fe(OH)₃ sol).",
           "<b>Bredig’s arc method</b> – an electric arc between metal electrodes (Au, Ag, Pt) immersed in the dispersion medium (cooled in ice): the intense heat vaporises the metal, which condenses into colloidal particles (dispersion + condensation).",
           "<b>Peptization</b> – a freshly formed precipitate is converted into a colloidal sol by shaking with the dispersion medium and a trace of electrolyte (the <b>peptizing agent</b>); the precipitate adsorbs one kind of ion, becomes charged and breaks into colloidal-size particles."])
N.figure(fig["bredig"], 9, "Bredig’s arc method (textbook fig. 11.6).")
N.para("<b>Purification – dialysis.</b> A sol contains excess electrolyte and soluble impurities (a little electrolyte is needed for stability, a lot causes coagulation). <b>Dialysis</b> is removal of a dissolved substance from a colloidal solution by diffusion through a suitable membrane. The sol is placed in a bag of parchment/animal membrane suspended in flowing fresh water; ions and small molecules pass out, while the large colloidal particles stay inside. Persistent dialysis removes all electrolyte and the sol becomes unstable (see coagulation).")
N.figure(fig["dialysis"], 10, "Dialysis (textbook fig. 11.7).")

N.h1("7. Properties of Colloidal Dispersions")
N.bullets(["<b>General:</b> heterogeneous, two phases; particles pass through ordinary filter paper but only slowly through parchment or animal membrane; not detectable by an ordinary microscope."])
N.h2("7.1 Optical – Tyndall effect")
N.para("When light passes through a true solution its path is invisible; through a colloid the particles <b>scatter light in all directions</b> and the path becomes visible from the side as a bright <b>Tyndall cone</b>. Conditions: (i) the particle diameter is not much smaller than the wavelength of light; (ii) the refractive indices of dispersed phase and medium differ largely. <b>Importance:</b> distinguishes colloids from true solutions and helps determine particle number and size (ultramicroscope).")
N.figure(fig["tyndall"], 11, "Tyndall effect (textbook fig. 11.8).")
N.para("<b>Colour</b> depends on the wavelength of light scattered, and on particle size: finest gold sol is red, larger particles look purple. A few drops of milk in much water look blue by scattered light and red by transmitted light.")
N.h2("7.2 Kinetic – Brownian motion")
N.para("Colloidal particles move in ceaseless random zig-zag motion – <b>Brownian motion</b> (observed by botanist Robert Brown in pollen grains; explained by <b>Albert Einstein, 1905</b>). Cause: constant bombardment of the dispersed particles by the fast-moving molecules of the dispersion medium. It opposes gravity and so keeps the sol from settling – a source of stability.")
N.h2("7.3 Electrical properties")
N.para("Colloidal particles carry a <b>charge of the same sign</b> in a given sol (due to preferential adsorption of ions from the medium). Positive sols: hydrated metal oxides (Al₂O₃·xH₂O, Fe₂O₃·xH₂O, CrO₃·xH₂O), basic dyes (methylene blue), haemoglobin, TiO₂. Negative sols: metals (Cu, Ag, Au), metal sulphides (As₂S₃, Sb₂S₃, CdS), acid dyes (eosin, Congo red), starch, gelatin, gum, clay.")
N.bullets(["<b>Electrophoresis</b> – movement of colloidal particles under an applied electric potential: positive particles go to the cathode, negative to the anode, where they get discharged and deposited. Uses: find the <b>sign of charge</b>, measure the <b>rate of migration</b>, <b>separate</b> a mixture of colloids.",
           "<b>Electro-osmosis</b> – when the dispersed particles are held back by a membrane, the <b>dispersion medium</b> moves in the electric field."])
N.figure(fig["brownian"], 14, "Brownian motion and electrophoresis (textbook figs. 11.9–11.10).")

N.h1("8. Coagulation")
N.para("<b>Coagulation</b> is the precipitation of a colloid by removal of the charge on its particles. For lyophobic sols the charge itself must be removed; for lyophilic sols the layer of medium round the particle must also be removed. Methods:")
N.numbered(["<b>Electrophoresis</b> – particles go to the opposite electrode, are discharged and precipitate.", "<b>Mixing oppositely charged sols</b> in nearly equal proportion – <b>mutual coagulation</b> (Fe(OH)₃ + As₂S₃).",
            "<b>Boiling</b> – collisions disturb the adsorbed layer, reducing charge.", "<b>Persistent dialysis</b> – removes the stabilising electrolyte.", "<b>Adding electrolyte</b> – the oppositely charged ion neutralises the particle charge."])
N.box("key", "Hardy–Schulze rule", ["The greater the valence of the flocculating (oppositely charged) ion, the greater its power to cause precipitation.",
      "Negative sol (e.g. As₂S₃) – coagulating power: <b>Al³⁺ > Ba²⁺ > Na⁺</b>", "Positive sol (e.g. Fe(OH)₃) – coagulating power: <b>[Fe(CN)₆]⁴⁻ > PO₄³⁻ > SO₄²⁻ > Cl⁻</b>"])

N.h1("9. Emulsions")
N.para("An <b>emulsion</b> is a colloid in which one liquid is dispersed in another immiscible liquid. Emulsifiers stabilise it.")
N.figure(fig["emulsion"], 11, "Types of emulsion (textbook fig. 11.11).")
N.table([["Oil in water (o/w)", "Water in oil (w/o)"], ["Oil is dispersed phase, water is medium", "Water is dispersed phase, oil is medium"], ["Milk, vanishing cream, paint", "Butter, cream, cod-liver oil"],
         ["Dilutes with water", "Dilutes with oil"], ["A little electrolyte makes it conducting", "No effect on conductance"], ["Water is the continuous phase", "Oil is the continuous phase"], ["Emulsifiers: water-soluble alkali-metal soaps", "Emulsifiers: water-insoluble soaps of Zn, Al, Fe, alkaline earths"]], widths=[8.5, 8.5])
N.shade_header()
N.para("Emulsions show Brownian motion and the Tyndall effect, have negatively charged droplets that can be precipitated by electrolytes, and can be separated into two layers by heating, freezing or centrifuging.")

N.h1("10. Applications of Colloids")
N.bullets(["<b>Cottrell precipitator</b> – smoke (colloidal carbon, dust) passes between charged plates; particles lose charge and settle.", "<b>Purification of drinking water</b> – <b>alum</b> coagulates colloidal impurities.",
           "<b>Medicines</b> – colloidal medicines act better (large surface-area-to-volume ratio, easy assimilation); argyrol (silver sol) as eye lotion; milk of magnesia (emulsion).", "<b>Rubber</b> – obtained by coagulation of latex.",
           "Cleansing action of soaps and detergents; photographic plates and films, paints, inks, plastics, lubricants, cement."])

N.h1("Exercise – Short Answers")
N.table([["Q", "Answer"], ["1A", "colloidal particles: 10⁻⁹ m to 10⁻⁶ m (b)"], ["1B", "gum in water – lyophilic sol (c)"], ["1C", "K₂O in Haber process – promoter (c)"], ["1D", "fruit jam – gel (b)"],
         ["2", "A. physisorption  B. chemisorption  C. x/m = kP<sup>1/n</sup>"], ["3A", "Inhibition: decrease in rate by an inhibitor (section 4.3); electrophoresis (section 7.3); catalysis (section 4)"],
         ["3E", "milk – fat liquid in water; blood – plasma proteins (solid) in water; printing ink – solid pigment in liquid; fog – liquid droplets in gas (air)"],
         ["3B, 3H, 3J, 6", "adsorption is a surface effect; finely divided solids have large area; animal charcoal adsorbs coloured impurities of raw sugar"], ["Others", "Sections 1–10 above (Tyndall, Brownian motion, emulsions, Hardy–Schulze, Bredig, micelle, dialysis diagrams are in the figures)"]], widths=[2.6, 14.4])
N.shade_header()
N.h1("Quick Revision")
N.table([["Item", "Key fact"], ["Adsorption", "surface phenomenon, exothermic, ΔS < 0"], ["Physisorption / chemisorption ΔH", "20–40 / 40–200 kJ mol⁻¹"], ["Freundlich", "x/m = kP<sup>1/n</sup>; log–log line, slope 1/n"], ["Catalyst", "changes rate, not permanently changed"],
         ["Promoter", "Al₂O₃, K₂O (Haber)"], ["Colloid size", "2–500 nm (10⁻⁹–10⁻⁶ m)"], ["Tyndall effect", "scattering of light by colloid particles"], ["Brownian motion", "explained by Einstein, 1905"], ["Hardy–Schulze", "higher valence → greater coagulating power"],
         ["o/w emulsion", "milk;  w/o: butter"]], widths=[5.6, 11.4])
N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Adsorption is accompanied by", ["increase in free energy", "evolution of heat", "absorption of heat always", "no heat change"], "b"), ("Heat of adsorption is about 100 kJ/mol for", ["physisorption", "chemisorption", "absorption", "none"], "b"),
        ("Gas most readily adsorbed on charcoal", ["H₂", "N₂", "SO₂", "O₂"], "c"), ("Slope of log(x/m) vs log P", ["n", "1/n", "k", "log k"], "b"),
        ("Colloidal sol prepared by Bredig’s arc method", ["Fe(OH)₃", "gold", "sulphur", "starch"], "b"), ("Process of removing electrolyte from a sol", ["peptization", "dialysis", "electrophoresis", "coagulation"], "b"),
        ("Best coagulant for a negative sol", ["NaCl", "BaCl₂", "AlCl₃", "KCl"], "c"), ("Butter is a", ["o/w emulsion", "w/o emulsion", "foam", "aerosol"], "b"),
        ("Zig-zag motion of colloidal particles", ["Tyndall effect", "Brownian motion", "electro-osmosis", "dialysis"], "b"), ("Catalyst and reactants in different phases", ["homogeneous", "heterogeneous", "auto", "negative"], "b")])
N.answer_key()
N.coverage(["unbalanced", "Adsorbent", "Adsorbate", "Desorption", "Sorption", "Irving Langmuir", "20–40", "40–200", "Freundlich", "1/n", "Le Chatelier", "Gas masks", "fluorescein", "Froth flotation",
            "Homogeneous", "Heterogeneous", "Inhibitors", "Promoters", "catalytic converter", "zeolite", "ZSM-5", "Lyophilic", "Lyophobic", "Micelle", "Bredig", "Peptization", "Dialysis", "Tyndall", "Brownian",
            "Albert Einstein", "Electrophoresis", "Electro-osmosis", "Coagulation", "Hardy–Schulze", "Emulsions", "Cottrell", "alum", "argyrol"] if False else
           ["unbalanced", "Adsorbent", "Adsorbate", "Desorption", "Sorption", "Irving Langmuir", "20–40", "40–200", "Freundlich", "1/n", "Le Chatelier", "fluorescein", "Homogeneous", "Heterogeneous", "Inhibitors", "Promoters",
            "catalytic converter", "ZSM-5", "Lyophilic", "Lyophobic", "micelle", "Bredig", "Peptization", "Dialysis", "Tyndall", "Brownian", "Albert Einstein", "Electrophoresis", "Electro-osmosis", "Coagulation", "Hardy–Schulze",
            "Emulsions", "Cottrell", "alum", "argyrol"])
out = os.path.join(ROOT, "NOTES", "C11_Ch11_Adsorption_and_Colloids", "C11_Ch11_Adsorption_and_Colloids_Notes.docx")
print(N.save(out, "Adsorption and Colloids – Notes"))
