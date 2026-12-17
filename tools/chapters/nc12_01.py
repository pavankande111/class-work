"""Gurukul NOTES – Chemistry XII, Ch 1 Solid State."""
import os, sys, tempfile, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nc12_01_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
NA = 6.022e23
# packing efficiency
pe = lambda n, V: 100 * n * 4 / 3 * math.pi * V ** 3
assert abs(100 * math.pi / 6 - 52.36) < 0.01
assert abs(100 * math.sqrt(3) * math.pi / 8 - 68.0) < 0.05
assert abs(100 * math.pi / (3 * math.sqrt(2)) - 74.05) < 0.05
assert abs(1 / (2 * math.sqrt(2)) - 0.3535) < 1e-4 and abs(math.sqrt(3) / 4 - 0.4330) < 1e-4
# Problem 1.1 gold
a = 4.08e-8; d = 197 * 4 / (a ** 3 * NA); assert abs(d - 19.27) < 0.02
# Problem 1.3 silver
r = 144.4e-10; a = r / 0.3535; assert abs(a - 4.085e-8) < 0.002e-8
Vat = 4 / 3 * math.pi * r ** 3; assert abs(Vat - 1.261e-23) < 0.01e-23
pe_ag = 4 * Vat / a ** 3 * 100; assert abs(pe_ag - 74) < 0.3
# Problem 1.5 niobium
a = 330.6e-10; atoms = 0.5 * 2 / (8.55 * a ** 3); cells = atoms / 2
assert abs(atoms - 3.25e21) < 0.02e21 and abs(cells - 1.62e21) < 0.02e21
# Problem 1.6 hcp 0.4 mol
N = 0.4 * NA; assert abs(N - 2.4088e23) < 0.001e23 and abs(2 * N - 4.818e23) < 0.003e23 and abs(3 * N - 7.227e23) < 0.004e23
# Problem 1.4: A occupies 1/3 of tetrahedral voids of ccp B -> A:B = 2/3 : 1
assert (2 / 3) / 1 == 2 / 3
# Exercise numerics
assert abs(495 / (2 * math.sqrt(2)) - 175) < 0.1                                      # Pb r (1 vii)
r_ir = (192.2 * 4 / (22.4 * NA)) ** (1 / 3) * 1e10                                      # a in pm (Ex 4)
assert abs(r_ir / (2 * math.sqrt(2)) - 136) < 1
assert abs(353.6 / (2 * math.sqrt(2)) - 125) < 0.1                                      # Al (Ex 5)
assert abs(1 / (353.6e-10) ** 3 - 2.26e22) < 0.02e22
n = 2.7 * (405e-10) ** 3 * NA / 27; assert abs(n - 4) < 0.1                              # Ex 9 -> fcc
a_ = 288e-10; rho_cr = 52 * 2 / (a_ ** 3 * NA); assert abs(200 / (rho_cr * a_ ** 3) - 1.16e24) < 0.03e24   # Ex 10 inferred Cr
assert abs(0.5 * NA - 3.011e23) < 0.001e23                                              # Ex 1 vii

N_ = Notes("CHEMISTRY", "Ch1", class_label="12")
N_.title("Chapter 1 : Solid State", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N = N_
N.box("key", "Chapter at a glance", ["Crystalline vs amorphous solids; isomorphism, polymorphism; four classes of crystalline solids",
      "Lattice, basis, unit cell; 7 crystal systems / 14 Bravais lattices; cubic cells (sc, bcc, fcc) and number of atoms per cell",
      "Density relation ρ = nM/(a³N<sub>A</sub>); close packing, voids, coordination number, packing efficiency (52.36 %, 68 %, 74 %)",
      "Point defects; band theory – conductors, insulators, semiconductors, doping; magnetic properties"])
N.h1("1. Introduction")
N.para("In the solid state the strong interparticle forces give most solids a <b>definite shape and volume</b>, which change only slightly with temperature and pressure. The smallest constituent particles (atoms, ions or molecules) are called <b>particles</b> in this chapter.")
N.h1("2. Types of Solids")
N.table([["Property", "Crystalline solids", "Amorphous solids"], ["Arrangement", "regular, periodic, <b>long-range order</b> throughout the bulk", "random; only <b>short-range order</b>"], ["Melting point", "<b>sharp</b> melting point (melt at a definite temperature)", "no sharp m.p.; soften gradually over a range and flow (supercooled liquids)"],
         ["Directional properties", "<b>anisotropic</b> (refractive index, conductivity differ with direction) – except cubic crystals", "<b>isotropic</b> – same in every direction"], ["Examples", "NaCl, ice, sugar, copper sulphate (blue vitriol), Na, Au, Cu, diamond, graphite", "glass, plastic, rubber, tar, metallic glass"]], widths=[3.5, 7, 6.5])
N.shade_header()
N.bullets(["A <b>single crystal</b> has an ordered arrangement throughout its bulk (diamond is a natural single crystal, hard to obtain). Most crystalline solids including metals are <b>polycrystalline</b> – a granule is made of many small crystals (crystallites) in different orientations.",
           "<b>Isomorphism:</b> two or more substances with the same crystal structure and the same atomic ratio are isomorphous – NaF and MgO (1:1); NaNO₃ and CaCO₃ (1:1:3).",
           "<b>Polymorphism:</b> one substance exists in two or more crystalline forms, formed under different conditions – calcite and aragonite (CaCO₃); α-quartz, β-quartz, cristobalite (SiO₂). In elements it is <b>allotropy</b>: diamond, graphite, fullerene."])
N.h1("3. Classification of Crystalline Solids")
N.table([["Property", "Ionic", "Covalent network", "Molecular", "Metallic"], ["Particles", "cations and anions", "atoms", "molecules", "metal ions in a sea of electrons"], ["Interparticle force", "electrostatic (coulomb)", "covalent bonds", "London, dipole–dipole, H-bonds", "metallic bond"], ["Hardness", "hard, brittle", "very hard", "soft", "soft to very hard"],
         ["Melting point", "high (873–3273 K)", "high (1473–4273 K)", "low (≈ 1–673 K)", "wide range (234–3673 K)"], ["Conductivity", "insulator when solid; conducts when molten or dissolved", "poor (exceptions: graphite conducts electricity; diamond conducts heat)", "poor – insulators", "good conductors of heat and electricity"],
         ["Examples", "NaCl, KCl, CaF₂, K₂SO₄", "diamond, SiO₂ (quartz), BN, SiC (carborundum)", "ice, Cl₂, CH₄, CO₂, benzoic acid", "Na, Mg, Cu, Au, Fe"]], widths=[2.8, 3.6, 3.7, 3.4, 3.5])
N.shade_header()
N.bullets(["<b>Ionic crystals:</b> held by coulomb forces; hard and brittle; high m.p.; non-conductors in solid state because ions are fixed; conduct when melted or in solution.",
           "<b>Covalent network crystals:</b> continuous 3-D network of covalent bonds – the entire crystal is one giant molecule; the hardest and most incompressible; electrons are localised so they are poor conductors. <i>Graphite</i> is a covalent solid yet soft and conducting: its carbon atoms are in layers held by weak forces (the layers slide), and each carbon uses one electron in a delocalised π system that is mobile.",
           "<b>Molecular crystals:</b> particles are molecules held by weak dipole–dipole forces (HCl, H₂O, SO₂), London forces (CH₄, H₂, Ar) or hydrogen bonds (ice, NH₃, HF); soft, low m.p., insulators.",
           "<b>Metallic crystals:</b> metal cations in a <b>sea of delocalised valence electrons</b>; attraction between cations and electrons = metallic bond; malleable, ductile, good conductors.",
           "<b>Distinguishing ionic and covalent solids:</b> both are hard with high m.p. and are insulators at low temperature, but ionic solids become good conductors above their melting point, while covalent solids show no abrupt rise on melting."])

N.h1("4. Crystal Structure")
N.para("<b>Lattice</b> (space lattice) is a geometrical arrangement of points in a three-dimensional periodic array. A crystal structure is obtained by attaching a constituent particle (the <b>basis</b>) to each lattice point: <b>Lattice + Basis = Crystal</b>.")
N.para("The <b>unit cell</b> is the smallest repeating structural unit of a crystalline solid; stacking unit cells generates the crystal, so each cell shares faces, edges and corners with neighbours. Its shape is the same as that of the macroscopic crystal. Its dimensions are the edge lengths a, b, c and the angles α, β, γ between them.")
N.h2("4.1 Types of unit cell")
N.bullets(["<b>Primitive (simple):</b> particles at the corners only.", "<b>Body-centred:</b> corners + one particle at the body centre.", "<b>Face-centred:</b> corners + particle at the centre of each face.", "<b>Base-centred:</b> corners + particles at the centres of two opposite faces."])
N.h2("4.2 Crystal systems")
N.para("Only <b>14 different space lattices (Bravais lattices)</b> are possible; they are grouped into <b>7 crystal systems</b> according to the relations of a, b, c and α, β, γ.")
N.table([["System", "No. of Bravais lattices", "Types"], ["Cubic", "3", "simple, body-centred, face-centred"], ["Orthorhombic", "4", "simple, body-centred, face-centred, base-centred"], ["Tetragonal", "2", "simple, body-centred"], ["Monoclinic", "2", "simple, base-centred"], ["Rhombohedral", "1", "simple"], ["Triclinic", "1", "simple"], ["Hexagonal", "1", "simple"]], widths=[4, 4, 9])
N.shade_header()
N.para("Total 3 + 4 + 2 + 2 + 1 + 1 + 1 = 14.")
N.h1("5. Cubic System")
N.figure(fig["unitcells"], 15.5, "Simple, body-centred and face-centred cubic unit cells (textbook fig. 1.2).")
N.box("remember", "Sharing of particles", ["Corner particle is shared by <b>8</b> cells (contributes 1/8); face particle by <b>2</b> cells (1/2); edge particle by <b>4</b> cells (1/4); body-centre particle belongs wholly (1)."])
N.table([["Cell", "Particles per unit cell (n)", "Calculation"], ["sc", "1", "8 × 1/8"], ["bcc", "2", "8 × 1/8 + 1"], ["fcc", "4", "8 × 1/8 + 6 × 1/2"]], widths=[3, 5, 9])
N.shade_header()
N.h2("5.1 Density of a substance and unit cell edge")
N.derivation("Relation between density and unit cell edge length", ["Let the edge be a; volume of cell = a³. Mass of one particle = m; particles per cell = n.", "Mass of unit cell = n m,  density ρ = (n m)/a³ (1.2)",
        "Molar mass M = m N<sub>A</sub>, so m = M/N<sub>A</sub> (1.3)", ('eq', "$\\rho = \\dfrac{n\\,M}{a^{3}\\,N_A}$"), "Knowing four of ρ, n, M, a, N<sub>A</sub> the fifth can be found."])
N.bullets(["Number of particles in x g of metal = xN<sub>A</sub>/M = <b>xn/(ρa³)</b> (substituting M = ρa³N<sub>A</sub>/n).", "Number of unit cells in x g = x/(ρa³);   number of unit cells in volume V = V/a³."])
N.example("Problem 1.1 – density of gold (fcc, a = 408 pm, M = 197 g mol⁻¹)", ["ρ = nM/(a³N<sub>A</sub>), n = 4, a = 4.08 × 10⁻⁸ cm", "ρ = (4 × 197)/[(4.08 × 10⁻⁸)³ × 6.022 × 10²³]"], "ρ = 19.27 g cm⁻³ = 19.27 × 10³ kg m⁻³")
N.example("Problem 1.2 – formula of compound: C at corners, D at face centres of a cube", ["C: 8 × 1/8 = 1;  D: 6 × 1/2 = 3"], "CD₃")
N.example("Problem 1.3 – silver, fcc, r = 144.4 pm", ["a = r/0.3535 = 4.085 × 10⁻⁸ cm", "volume of one atom = (4/3)πr³ = 1.261 × 10⁻²³ cm³", "4 atoms: 5.044 × 10⁻²³ cm³; cell volume a³ = 6.817 × 10⁻²³ cm³"], "74 % occupied, 26 % empty")
N.example("Problem 1.4 – B in ccp; A occupies 1/3 of tetrahedral voids", ["tetrahedral voids = 2B; A = 2B × 1/3 = 2B/3;  A : B = 2/3 : 1 = 2 : 3"], "A₂B₃")
N.example("Problem 1.5 – niobium (bcc), ρ = 8.55 g cm⁻³, a = 330.6 pm, 0.5 g", ["atoms = xn/(ρa³) = (0.5 × 2)/[8.55 × (3.306 × 10⁻⁸)³] = 3.25 × 10²¹", "unit cells = x/(ρa³) = 1.62 × 10²¹"], "3.25 × 10²¹ atoms; 1.62 × 10²¹ unit cells")
N.example("Problem 1.6 – hcp compound, 0.4 mol", ["atoms N = 0.4 × 6.022 × 10²³ = 2.4098 × 10²³", "octahedral voids = N = 2.41 × 10²³; tetrahedral = 2N = 4.82 × 10²³; total = 3N = 7.23 × 10²³"], "octahedral 2.41 × 10²³; tetrahedral 4.82 × 10²³; total 7.23 × 10²³")

N.h1("6. Packing of Particles")
N.para("Particles are treated as hard spheres, packed closely to maximise attraction. The <b>coordination number</b> is the number of spheres touching a given sphere – the measure of compactness.")
N.h2("6.1 Close packing in one and two dimensions")
N.bullets(["<b>One dimension:</b> spheres touching in a row.", "<b>Two dimensions – square close packing:</b> rows stacked directly over each other (AAAA…); each sphere touches 4 others; centres form a square; coordination number 4.",
           "<b>Two dimensions – hexagonal close packing:</b> second row fits in the depressions of the first (ABAB…); each sphere touches 6 others; centres form a hexagon; coordination number 6; less free space (triangular voids) – more efficient than square packing."])
N.figure(fig["packing2d"], 12.5, "Square and hexagonal close packing in two dimensions (textbook fig. 1.3).")
N.h2("6.2 Close packing in three dimensions")
N.bullets(["<b>Square layers</b> stack one way: AAAA… → <b>simple cubic</b> (coordination number 6: 4 in the layer, 1 above, 1 below). Polonium is the only metal with this structure.",
           "<b>Hexagonal layers</b> stack in two ways. The second layer B sits in the depressions of layer A: the triangular voids of A that are covered by spheres of B form <b>tetrahedral voids</b> (4 spheres); the uncovered voids of A lie below uncovered voids of B and together form <b>octahedral voids</b> (6 spheres). Apices of the two triangles point in opposite directions."])
N.figure(fig["voids"], 14.5, "Tetrahedral and octahedral voids (textbook figs. 1.6, 1.7).")
N.bullets(["<b>Third layer over the first (ABAB…): hexagonal close packed (hcp)</b> – Mg, Zn.", "<b>Third layer covering the octahedral voids (ABCABC…): cubic close packed (ccp) = fcc</b> – Cu, Ag, Au. The fourth layer lies over the first.", "In hcp and ccp each sphere has <b>12</b> neighbours (6 in own layer, 3 above, 3 below): coordination number 12."])
N.figure(fig["stacking"], 13, "ABAB… (hcp) and ABCABC… (ccp) stacking (textbook fig. 1.8).")
N.box("key", "Voids", ["For N spheres in hcp or ccp: <b>tetrahedral voids = 2N</b>; <b>octahedral voids = N</b> (two tetrahedral and one octahedral void per atom)."])
N.h1("7. Packing Efficiency")
N.para("<b>Packing efficiency = (volume occupied by particles in unit cell / total volume of unit cell) × 100.</b>")
N.figure(fig["geometry"], 16, "Geometry used to find radius–edge relations for sc, fcc and bcc.")
N.derivation("Packing efficiency of sc, bcc and fcc", ["<b>Simple cubic:</b> particles touch along the edge, a = 2r, r = a/2. n = 1. Volume of particle = (4/3)π(a/2)³ = πa³/6.", ('eq', "$\\mathrm{PE}_{sc} = \\dfrac{\\pi a^3/6}{a^3}\\times 100 = 52.36\\,\\%$"),
        "<b>bcc:</b> body diagonal AF = 4r. Face diagonal FD² = a² + a² = 2a²; AF² = a² + 2a² = 3a², so √3 a = 4r and r = √3a/4 = 0.433a. n = 2; volume = 2 × (4/3)π(√3a/4)³ = √3πa³/8.", ('eq', "$\\mathrm{PE}_{bcc} = \\dfrac{\\sqrt{3}\\pi a^3/8}{a^3}\\times 100 = 68\\,\\%$"),
        "<b>fcc:</b> face diagonal AC = √2 a = 4r, r = a/(2√2) = 0.3535a. n = 4; volume = 4 × (4/3)π(a/2√2)³ = πa³/(3√2).", ('eq', "$\\mathrm{PE}_{fcc} = \\dfrac{\\pi a^3/(3\\sqrt{2})}{a^3}\\times 100 = 74\\,\\%$")])
N.table([["Lattice", "Coordination no.", "n", "r in terms of a", "Packing efficiency", "Void"], ["sc", "6", "1", "a/2 = 0.5000a", "52.4 %", "47.6 %"], ["bcc", "8 (4 above, 4 below)", "2", "√3a/4 = 0.4330a", "68 %", "32 %"], ["fcc / ccp / hcp", "12", "4 (fcc)", "√2a/4 = 0.3535a", "74 %", "26 %"]], widths=[2.8, 3.4, 1.6, 3.4, 3.2, 2.6])
N.shade_header()
N.para("<b>Use your brain power:</b> fcc (ccp/hcp) is most efficient; simple cubic is least efficient.")

N.h1("8. Crystal Defects (Imperfections)")
N.para("Real crystals are never perfect; irregularities arise during crystallisation (more when crystallisation is fast, so slow crystallisation reduces defects). Ideal crystals exist only at absolute zero. Electrical neutrality is always maintained. Defects are sometimes introduced deliberately to get desired properties. Types: point defects, line defects, plane defects (only <b>point defects</b> are studied).")
N.figure(fig["defects"], 16, "Point defects in crystals (textbook figs. 1.12–1.16).")
N.h2("8.1 Stoichiometric point defects (ratio of ions unchanged)")
N.bullets(["<b>Vacancy defect:</b> a particle is missing from a lattice site (also on heating); mass falls, volume same → <b>density decreases</b>.",
           "<b>Self-interstitial defect</b> (elemental solid): (a) an extra particle occupies an interstitial site – mass increases, <b>density increases</b>; (b) a particle shifts from its site to an interstitial site – vacancy + interstitial, density unchanged.",
           "<b>Schottky defect:</b> equal numbers of cations and anions missing (two holes per ion pair). Found in ionic compounds with high ionic character, <b>high coordination number</b>, and cation/anion sizes nearly equal (r<sub>+</sub>/r<sub>−</sub> not far below 1). Density <b>decreases</b>; electrical neutrality preserved. NaCl, KCl, AgBr.",
           "<b>Frenkel defect:</b> an ion (usually the smaller cation) leaves its site and occupies an interstitial position – vacancy + interstitial defect. Occurs when sizes differ greatly and coordination number is low. Density and chemical properties <b>unchanged</b>; neutral. ZnS, AgCl, AgBr, AgI, CaF₂. Not found in pure alkali halides (large cations cannot fit in interstitial spaces). AgBr shows both Schottky and Frenkel."])
N.h2("8.2 Impurity defects")
N.bullets(["<b>Substitutional:</b> foreign atoms occupy lattice sites – brass (Zn in Cu).", "<b>Vacancy through aliovalent impurity:</b> add a little SrCl₂ to NaCl; each Sr²⁺ replaces two Na⁺ (one site taken by Sr²⁺, the other left vacant) so that electrical neutrality is maintained.", "<b>Interstitial:</b> impurity atoms in interstitial spaces – carbon atoms in the Fe lattice of steel."])
N.h2("8.3 Non-stoichiometric defects")
N.para("The ratio of atoms (or cations to anions) differs from the formula, but the crystal structure is unchanged.")
N.bullets(["<b>Metal deficiency</b> (only for metals of variable oxidation state): a cation is missing and the charge is balanced by a higher-oxidation-state cation of the same metal. NiO: some Ni²⁺ missing, two Ni³⁺ present → Ni<sub>0.97</sub>O<sub>1.0</sub>.",
           "<b>Metal excess</b> – (a) a neutral atom or extra positive ion in an interstitial position: ZnO has interstitial Zn (Zn<sub>1+x</sub>O); on heating ZnO → Zn²⁺ + ½O₂ + 2e⁻, and the Zn²⁺ and electrons are trapped interstitially – ZnO turns yellow when hot (colour), white again on cooling (<b>Can you think?</b>). (b) <b>Anion vacancy – F-centres (colour centres):</b> heating NaCl in sodium vapour deposits Na atoms on the surface; Cl⁻ ions diffuse to the surface (Na + Cl → NaCl + e⁻) and the released electrons occupy the anion vacancies – these F-centres give <b>yellow</b> colour; formula Na<sub>1+x</sub>Cl."])

N.h1("9. Electrical Properties of Solids")
N.table([["Class", "Conductivity (Ω⁻¹ m⁻¹)", "Examples"], ["Conductors", "10⁴ – 10⁷", "metals (electron conduction), electrolytes (ionic conduction)"], ["Semiconductors", "10⁻⁶ – 10⁴", "Si, Ge (metalloids)"], ["Insulators", "10⁻²⁰ – 10⁻¹⁰", "most non-metals and molecular solids"]], widths=[3.5, 5, 8.5])
N.shade_header()
N.h2("9.1 Band theory")
N.para("Interaction of closely spaced atomic energy levels in a solid gives <b>bands</b> (as MOs form from AOs). <b>Conduction band</b> – the highest-energy band containing electrons (partly filled or vacant); electrons are mobile. <b>Valence band</b> – lower energy; electrons bound to nuclei. <b>Band gap</b> – energy difference between them; a large gap is a <b>forbidden zone</b>. Band gaps: diamond 5.47 eV, sodium 0, silicon 1.12 eV, germanium 0.67 eV.")
N.figure(fig["bands"], 16, "Band structure of metals, insulators and semiconductors (textbook figs. 1.23–1.25).")
N.bullets(["<b>Metals:</b> outer electrons in the conduction band, which is partly filled (Na: [Ne]3s¹ – 3s band half filled, no gap) or overlaps with a vacant band (Mg: filled 3s overlaps vacant 3p). Conductivity <b>decreases</b> with rise in temperature because increased vibration of the cations interrupts the flow of electrons.",
           "<b>Insulators:</b> valence band full, conduction band empty, large forbidden gap; thermal energy cannot promote electrons.",
           "<b>Semiconductors:</b> valence band full, conduction band empty, but a <b>small gap</b>; at T > 0 K some electrons jump across, leaving holes. Pure material is an <b>intrinsic</b> semiconductor. Conductivity <b>increases</b> with temperature (more mobile electrons and vacancies) – insulators at low T, conductors at high T."])
N.h2("9.2 Extrinsic semiconductors – doping")
N.para("<b>Doping</b> is adding a minute quantity of impurity (<b>dopant</b>) to increase conductivity; the doped material is an <b>extrinsic semiconductor</b>. The material remains electrically neutral.")
N.figure(fig["doping"], 14, "n-type and p-type semiconductors (textbook figs. 1.26, 1.28).")
N.bullets(["<b>n-type:</b> Si or Ge doped with group-15 elements (P, As, Sb, Bi). Four of P's five valence electrons bond with four Si neighbours; the extra electron enters the conduction band – charge carriers are <b>electrons</b> (negative). Total number of electrons is greater, but the crystal is neutral (P nucleus has one more proton).",
           "<b>p-type:</b> Si or Ge doped with group-13 elements (B, Ga, In). B has only three valence electrons and cannot complete four bonds – an electron vacancy called a <b>hole</b> forms in the valence band; the hole accepts electrons from neighbours and behaves like a <b>positive</b> charge moving opposite to the electrons."])
N.h1("10. Magnetic Properties of Solids")
N.para("A spinning electron acts as a tiny magnet. An orbital with one electron shows magnetism; paired electrons cancel (opposite spins).")
N.figure(fig["magnetic"], 14, "Diamagnetic, paramagnetic and ferromagnetic arrangements of electron spins.")
N.table([["Type", "Electrons", "Behaviour in field", "Examples"], ["Diamagnetic", "all paired", "weakly repelled", "N₂, F₂, NaCl, H₂O, benzene"], ["Paramagnetic", "unpaired electrons", "weakly attracted; magnetism only while the field is present, lost on removal", "O₂, Cu²⁺, Fe³⁺, Cr³⁺"], ["Ferromagnetic", "large number of unpaired electrons", "strongly attracted; can be permanently magnetised and retain magnetism", "Fe, Co, Ni, Gd, CrO₂"]], widths=[3, 3.8, 6, 4.2])
N.shade_header()

N.h1("Exercise – Short Answers")
N.table([["Q", "Answer"], ["1", "i-a crystalline;  ii-b (Si doped with As);  iii-d;  iv-c (32 %);  v-d (8);  vi-b (centres of spheres around an octahedral void lie at the apices of an octahedron, not a tetrahedron; note option c is also wrong as octahedral voids = N, not 2N);  vii-a (0.5 mol hcp: octahedral 3.011 × 10²³, tetrahedral 6.022 × 10²³);  viii (second ‘vii’, Pb fcc, a = 495 pm): r = a/(2√2) = 175 pm → d"],
         ["2", "i. ionic – cations/anions; covalent – atoms; molecular – molecules; metallic – cations in electron sea.  ii. most efficient fcc/ccp (74 %) ; least simple cubic (52.4 %).  iii. (as in the book figure) a full valence band + empty conduction band with large gap – insulator; small gap – semiconductor; overlapping/partly filled – metal.  v. conductivity rises with temperature (more electrons promoted to the conduction band).  vii. an ionic solid.  viii. coordination number 12 and packing efficiency 74 %; both have 2 tetrahedral and 1 octahedral void per atom."],
         ["3 iii", "fcc has 4 atoms per unit cell (8 × 1/8 + 6 × 1/2)"], ["3 v", "52.36 % (see section 7)"], ["3 viii", "CsCl: Cl⁻ at corners (8 × 1/8 = 1) and Cs⁺ at body centre (1): 1 CsCl per unit cell"], ["3 ix", "Cu fcc a = 495 pm (book data): r = a/(2√2) = 175 pm"],
         ["4", "Ir fcc: a³ = nM/(ρN<sub>A</sub>) = 4 × 192.2/(22.4 × 6.022 × 10²³); a = 384 pm; r = a/(2√2) = 136 pm"], ["5", "Al ccp: r = 353.6/(2√2) = 125 pm; unit cells per cm³ = 1/(353.6 × 10⁻¹⁰ cm)³ = 2.26 × 10²²"], ["6", "Y forms hcp (N atoms) → 2N tetrahedral voids; X = 2N/3; X : Y = 2/3 : 1 = 2 : 3 → X₂Y₃"],
         ["9", "n = ρa³N<sub>A</sub>/M = 2.7 × (4.05 × 10⁻⁸)³ × 6.022 × 10²³/27 = 4 → fcc (ccp)"], ["10", "bcc, a = 288 pm. The book gives answer 1.16 × 10²⁴ unit cells and 2.32 × 10²⁴ atoms (taking molar mass ≈ 52 g mol⁻¹, i.e. chromium, which the question omits): cells = x/(ρa³), atoms = 2 × cells"]], widths=[2, 15])
N.shade_header()
N.h1("Quick Revision")
N.table([["Item", "Key fact"], ["Atoms/cell", "sc 1, bcc 2, fcc 4"], ["r and a", "sc a/2; bcc √3a/4; fcc a/(2√2)"], ["Packing efficiency", "52.4 %, 68 %, 74 %"], ["Coordination no.", "6, 8, 12"], ["Voids", "tetrahedral 2N, octahedral N"], ["Density", "ρ = nM/(a³N<sub>A</sub>)"], ["Schottky / Frenkel", "density ↓ / unchanged"], ["n-type / p-type", "group 15 dopant, electrons / group 13 dopant, holes"], ["Conductivity vs T", "metals ↓; semiconductors ↑"]], widths=[5, 12])
N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Atoms per unit cell in fcc", ["1", "2", "4", "6"], "c"), ("Packing efficiency of bcc", ["52.4 %", "68 %", "74 %", "32 %"], "b"), ("Tetrahedral voids in 2 mol of ccp atoms", ["2 N<sub>A</sub>", "4 N<sub>A</sub>", "N<sub>A</sub>", "8 N<sub>A</sub>"], "b"), ("Density decreases in", ["Frenkel defect", "Schottky defect", "interstitial impurity", "metal excess ZnO"], "b"),
        ("Frenkel defect is shown by", ["NaCl", "KCl", "AgBr", "CsCl"], "c"), ("Silicon doped with boron is", ["n-type", "p-type", "intrinsic", "insulator"], "b"), ("Conductivity of a semiconductor with increasing temperature", ["increases", "decreases", "constant", "zero"], "a"),
        ("Ferromagnetic substance", ["NaCl", "O₂", "Fe", "N₂"], "c"), ("Number of Bravais lattices", ["7", "14", "12", "4"], "b"), ("Coordination number in hcp", ["6", "8", "12", "4"], "c")])
N.answer_key()
N.coverage(["Crystalline", "Amorphous", "anisotropic", "Isomorphism", "Polymorphism", "Covalent network", "Molecular crystals", "metallic bond", "Lattice", "Unit cell", "Bravais", "Problem 1.1", "Problem 1.2", "Problem 1.3", "Problem 1.4", "Problem 1.5", "Problem 1.6", "coordination number", "tetrahedral void", "octahedral void",
            "Packing efficiency", "Vacancy defect", "Schottky defect", "Frenkel defect", "Impurity defect", "Metal deficiency", "F-centre", "Band theory", "Valence band", "Band gap", "Doping", "n-type", "p-type", "Diamagnetic", "Paramagnetic", "Ferromagnetic"])
out = os.path.join(ROOT, "NOTES", "C12_Ch01_Solid_State", "C12_Ch01_Solid_State_Notes.docx")
print(N.save(out, "Solid State – Notes"))
