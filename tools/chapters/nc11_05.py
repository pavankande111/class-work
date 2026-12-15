"""Gurukul NOTES – Chemistry XI, Ch 5 Chemical Bonding."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import nc11_05_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
fc = lambda v, n, b: v - n - b / 2
assert (fc(6, 2, 6), fc(6, 4, 4), fc(6, 6, 2)) == (1, 0, -1)                       # O3
assert (fc(4, 0, 8), fc(6, 4, 4), fc(6, 2, 6), fc(6, 6, 2)) == (0, 0, 1, -1)       # CO2
assert (fc(6, 4, 4), fc(5, 4, 4), fc(6, 6, 2), fc(5, 2, 6), fc(6, 2, 6), fc(5, 6, 2)) == (0, -1, -1, 0, 1, -2)   # SCN-
assert fc(5, 0, 8) == 1                                                            # N in NH4+
assert 5 + 12 + 1 == 18 and 4 + 6 == 10 and (502 + 427) / 2 == 464.5
bo = lambda nb, na: (nb - na) / 2
assert bo(2, 0) == 1 and bo(4, 2) == 1 and bo(10, 4) == 3 and bo(10, 6) == 2 and bo(10, 8) == 1 and bo(2, 2) == 0
assert sorted({"LiCl": 853, "NaCl": 788, "BeF2": 3020, "CaCl2": 2258, "AlCl3": 5492}.items(), key=lambda t: -t[1])[0][0] == "AlCl3"

N = Notes("CHEMISTRY", "Ch5", class_label="11")
N.title("Chapter 5 : Chemical Bonding", "Concept notes for HSC Board  •  CET / NEET / JEE foundation")
N.box("key", "Chapter at a glance", ["Kossel–Lewis approach, octet rule; ionic bond, lattice enthalpy", "Covalent bond, Lewis structures, formal charge, limitations of octet rule",
      "VSEPR theory – shapes of molecules, NH₃ and H₂O bond angles", "Valence bond theory – overlap, σ and π bonds, hybridization sp³, sp², sp (CH₄, C₂H₄, BF₃, C₂H₂, BeCl₂)",
      "Molecular orbital theory – LCAO, bond order, H₂, Li₂, N₂, O₂, F₂", "Bond parameters, polarity, dipole moment, Fajans’ rules, resonance"])

N.h1("1. Kossel–Lewis Approach and the Octet Rule")
N.para("Atoms are held together in compounds by <b>chemical bonds</b>. Bonds form either by <b>transfer</b> (loss and gain) of electrons or by <b>sharing</b> a pair of electrons; in both cases each atom attains a stable <b>noble gas configuration</b>. Only <b>valence (outermost) electrons</b> take part.", after=2)
N.para("<b>W. Kossel and G. N. Lewis</b> independently proposed the <b>electronic theory of valence (1916)</b> based on the inertness of noble gases. Lewis pictured an atom as a positive <b>kernel</b> (nucleus + inner electrons) and an outer shell holding up to eight electrons.", after=2)
N.box("def", "Octet rule", ["During bond formation an atom <b>loses, gains or shares</b> electrons so that its valence shell contains <b>eight electrons</b> (ns²np⁶), i.e. the nearest inert-gas configuration.",
      "H and Li attain two electrons like He (1s²) – the <b>duplet</b>."])

N.h1("2. Ionic (Electrovalent) Bond")
N.para("Na (2, 8, 1) loses one electron → Na⁺ (2, 8 = Ne); Cl (2, 8, 7) gains it → Cl⁻ (2, 8, 8 = Ar). The ions are held by a <b>strong electrostatic force of attraction</b> – the <b>ionic bond</b>. Similarly Ca (2, 8, 8, 2) gives one electron to each of two Cl atoms → Ca²⁺(Cl⁻)₂ = CaCl₂.", after=2)
N.figure(fig["nacl"], 15.5, "Formation of the ionic bond in NaCl")
N.bullets(["Ionisation M(g) → M⁺(g) + e⁻ is always <b>endothermic</b>; electron gain X(g) + e⁻ → X⁻(g) may be exo- or endothermic.",
           "Elements of <b>low ionization enthalpy</b> (metals) form ionic bonds with elements of <b>high negative electron-gain enthalpy</b> (non-metals).",
           "CsF is the most ionic compound – Cs is the most electropositive and F the most electronegative element."])
N.h2("Ionic solids and lattice enthalpy")
N.para("In an ionic solid every cation is surrounded by a definite number of anions and vice versa in an ordered <b>crystal lattice</b> held by coulombic forces. For NaCl: Na(g) → Na⁺(g) + e⁻, ΔᵢH = +495.8 kJ mol⁻¹; Cl(g) + e⁻ → Cl⁻(g), ΔegH = −348.7 kJ mol⁻¹. These alone need net energy, but forming the solid lattice releases 788 kJ mol⁻¹ – much more. So the <b>stability of an ionic compound is decided by the energy released in lattice formation</b>, not merely by achieving octets.", after=2)
N.figure(fig["lattice"], 7.5, "NaCl crystal lattice")
N.box("def", "Lattice enthalpy", ["Energy required to <b>completely separate one mole of a solid ionic compound into its gaseous ions</b>. NaCl: 788 kJ mol⁻¹ is needed to separate 1 mol NaCl(s) into Na⁺(g) and Cl⁻(g) at infinite distance."])
N.table([["Compound", "LiCl", "NaCl", "BeF₂", "CaCl₂", "AlCl₃"], ["Lattice enthalpy (kJ mol⁻¹)", "853", "788", "3020", "2258", "5492"]], widths=[5, 2.4, 2.4, 2.4, 2.4, 2.4])
N.shade_header()
N.bullets(["Higher cation charge → higher lattice enthalpy: AlCl₃ > CaCl₂ > NaCl.", "Smaller cation → higher lattice enthalpy: LiF > NaF > KF.",
           "Ex. 7B order: AlCl₃ > BeF₂ > CaCl₂ > LiCl > NaCl."])

N.h1("3. Covalent Bond and Lewis Structures")
N.para("Lewis (1919): atoms can attain an inert-gas configuration by <b>sharing</b> electron pairs; each contributes one electron. <b>Langmuir</b> called it a <b>covalent bond</b> (Lewis–Langmuir concept). A shared pair is shown by a dash.", after=2)
N.box("def", "Covalent bond", ["The attractive force due to <b>mutual sharing of electrons</b> between two atoms of similar electronegativity (or small difference) is a covalent bond.",
      "One shared pair = single bond (H–H, Cl–Cl); two pairs = double bond (O=C=O, C=C in ethylene); three pairs = triple bond (N≡N, H–C≡C–H)."])
N.figure(fig["lewis"], 16.0, "Lewis structures of some molecules and ions (see textbook fig. 5.1, table 5.2)")
N.h2("Steps to write Lewis structures")
N.numbered(["Add total valence electrons of all atoms; <b>add one</b> for each negative charge, <b>subtract one</b> for each positive charge.",
            "Write the skeleton; the <b>least electronegative atom is central</b> (S in SO₄²⁻, N in NO₃⁻); H is never central.", "Join atoms by single bonds; complete octets of outer atoms with lone pairs.",
            "If the central atom lacks an octet, convert lone pairs into multiple bonds.", "Remaining pairs stay as lone pairs."])
N.example("Problem 5.1 – Lewis structure of NO₂⁻", ["Electrons: 5 + 2 × 6 + 1 = 18. Skeleton O N O.", "Single bonds + octets on O leave N short → one N=O double bond; remaining pair is a lone pair on N.",
          "[O=N–O]⁻ ↔ [O–N=O]⁻"])
N.example("Problem 5.2 – CO", ["4 + 6 = 10 electrons; single bond + octet on O leaves C with 4 → triple bond: :C≡O:"])

N.h2("Formal charge")
N.para("When several Lewis structures are possible (e.g. three for CO₃²⁻) formal charge helps choose the best one. It is the charge on an atom assuming all bonding electrons are shared equally:", after=2)
N.eqn(r"$FC = V - N - \dfrac{B}{2}$   (V = valence electrons, N = non-bonding, B = bonding electrons)", fs=13)
N.table([["Species / structure", "Formal charges", "Conclusion"], ["O₃ (central O, double-bonded O, single-bonded O)", "+1, 0, −1", "O₃ written with + on centre, − on one end"],
         ["CO₂  O=C=O", "0, 0, 0", "lowest energy – preferred"], ["CO₂  O≡C–O", "+1, 0, −1", "less stable"],
         ["SCN⁻  S=C=N", "S 0, C 0, N −1", "best (charge on most EN atom)"], ["S–C≡N", "−1, 0, 0", "possible"], ["S≡C–N", "+1, 0, −2", "unlikely"],
         ["NH₄⁺", "N = 5 − 0 − 4 = +1", "+1 is on N"]], widths=[6.5, 4.5, 6])
N.shade_header()
N.box("remember", "Rule", ["The structure with the <b>smallest formal charges</b> (closest to zero) and negative charge on the more electronegative atom has the lowest energy."])

N.h2("Limitations of the octet rule")
N.table([["Type", "Examples", "Electrons on central atom"], ["Incomplete octet", "LiCl, BeCl₂, BF₃", "Li 2, Be 4, B 6"],
         ["Expanded octet (period 3 onward, d orbitals)", "PCl₅, SF₆, H₂SO₄, IF₇", "P 10, S 12, S 12, I 14"], ["Odd-electron molecules", "NO, NO₂", "odd number – cannot all pair"]], widths=[6, 5, 6])
N.shade_header()
N.bullets(["Octet rule cannot explain the <b>shapes</b> of molecules.", "It cannot explain differences in <b>energies and reactivities</b> of molecules though all bonds are formed by sharing pairs.",
           "S also obeys the octet in SCl₂. H₂ is stable with only a duplet – stability comes from energy lowering, not the magic number eight."])

N.h1("4. VSEPR Theory")
N.para("Proposed by <b>Sidgwick and Powell</b>: electron pairs (bond pairs and lone pairs) around the central atom <b>repel</b> each other and arrange themselves to keep <b>repulsion minimum</b>, giving the molecule minimum energy and maximum stability.", after=2)
N.box("def", "Rules", ["Shape depends on the number of electron pairs (bonded + lone) around the central atom.", "Lone pairs also determine the shape but are not ‘seen’ in the molecular geometry.",
      "Repulsion order: <b>LP–LP > LP–BP > BP–BP</b> (a lone pair is held by one nucleus only, so it spreads more).", "Molecules with no lone pair have regular geometry."])
N.figure(fig["vsepr"], 16.0, "VSEPR shapes – without and with lone pairs (textbook tables 5.3, 5.4)")
N.table([["Type", "BP", "LP", "Shape", "Examples"], ["AB₂", "2", "0", "linear 180°", "BeBr₂, CO₂"], ["AB₃", "3", "0", "trigonal planar 120°", "BF₃, BCl₃, BH₃"], ["AB₄", "4", "0", "tetrahedral 109°28′", "CH₄, NH₄⁺, SiCl₄"],
         ["AB₅", "5", "0", "trigonal bipyramidal", "PCl₅, SbF₅, AsF₅"], ["AB₆", "6", "0", "octahedral 90°", "SF₆, TeF₆, SeF₆"], ["AB₂E", "2", "1", "bent 119.3°", "SO₂, O₃"],
         ["AB₃E", "3", "1", "trigonal pyramidal 107°", "NH₃, PCl₃"], ["AB₂E₂", "2", "2", "bent 104.5°", "H₂O, OF₂, H₂S, SCl₂"], ["AB₄E", "4", "1", "see-saw", "SF₄"],
         ["AB₃E₂", "3", "2", "T-shape", "ClF₃, BrF₃"], ["AB₅E", "5", "1", "square pyramid", "BrF₅, IF₅"], ["AB₄E₂", "4", "2", "square planar", "XeF₄"]], widths=[2, 1.3, 1.3, 5.4, 7])
N.shade_header()
N.h2("Bond angles of NH₃ and H₂O (Ex. 3G)")
N.bullets(["Both have 4 electron pairs → expected tetrahedral, 109°28′.", "<b>NH₃:</b> 3 BP + 1 LP. LP–BP repulsion pushes the N–H bonds closer → <b>107°</b>, pyramidal.",
           "<b>H₂O:</b> 2 BP + 2 LP. LP–LP repulsion is strongest, compressing the H–O–H angle further → <b>104°35′</b>, angular (bent).", "More lone pairs → smaller bond angle: CH₄ 109.5° > NH₃ 107° > H₂O 104.5°."])

N.h1("5. Valence Bond Theory")
N.para("Developed by <b>Heitler and London</b> on wave mechanics, extended by <b>Pauling and Slater</b>.", after=2)
N.h2("Postulates")
N.numbered(["A covalent bond forms when a <b>half-filled</b> valence orbital of one atom overlaps a half-filled orbital of another.", "The two electrons must have <b>opposite spins</b>.",
            "Overlap increases electron density between nuclei, reducing nuclear repulsion; energy is released.", "Greater the overlap, stronger the bond (complete overlap is prevented by internuclear repulsion).",
            "Number of bonds = number of half-filled orbitals (unpaired electrons).", "At the equilibrium distance attractive and repulsive forces balance; energy is minimum.",
            "Paired electrons can take part only if they can be unpaired into a vacant orbital of slightly higher energy.",
            "s orbitals overlap in any direction; p, d, f only along their axes – so a <b>covalent bond is directional</b> (Ex. 7D)."])
N.para("<b>Interacting forces (Ex. 7E):</b> attraction between nucleus of one atom and electrons of the other (and its own), repulsion between the two nuclei and between the electrons. If attraction outweighs repulsion the energy falls and a bond forms; atoms with parallel spins only repel.", after=2)
N.figure(fig["pecurve"], 11.0, "Potential energy diagram for formation of H₂ (textbook fig. 5.2)")
N.h2("Overlap of orbitals: σ and π bonds")
N.figure(fig["overlap"], 16.0, "s–s, s–p, p–p (σ) and p–p (π) overlaps")
N.table([["σ (sigma) bond", "π (pi) bond"], ["axial / head-on overlap along internuclear axis", "lateral / sideways overlap, perpendicular to axis"], ["s–s, s–p, p–p, hybrid orbitals", "only p–p (or d)"],
         ["large overlap → stronger", "smaller overlap → weaker"], ["can exist alone; free rotation", "formed only after a σ bond; restricts rotation"], ["electron density on the axis", "density above and below the axis"]], widths=[8.5, 8.5])
N.shade_header()

N.h1("6. Hybridization")
N.para("Simple VBT says bonds = unpaired electrons, but Be (2s²) forms 2 bonds, B (2s²2p¹) 3 and C (2s²2p²) 4, and all the bonds in BeF₂, BF₃ and CH₄ are identical. Promotion explains the number but not the equality – hence <b>hybridization</b>.", after=2)
N.box("def", "Hybridization", ["Mixing of valence orbitals of the <b>same atom</b>, of nearly equal energy, and recasting them into an equal number of new <b>equivalent hybrid orbitals</b>.",
      "Steps: (i) formation of excited state (promotion of an electron), (ii) mixing and recasting.",
      "Conditions: orbitals of the same atom; nearly the same energy (2s with 2p, not 3s with 2p)."])
N.bullets(["Number of hybrid orbitals = number of atomic orbitals mixed; all have the <b>same energy and shape</b>.", "They orient for minimum repulsion – directional; each holds max 2 electrons.",
           "Each has one large and one small lobe; bonds formed are <b>stronger</b> than those from pure orbitals because the large lobe gives better overlap."])
N.figure(fig["hyb_boxes"], 15.5, "Electron promotion and sp³ hybridization of carbon")
N.figure(fig["hybrid"], 15.5, "Shapes and orientation of sp, sp² and sp³ hybrid orbitals (textbook figs. 5.3–5.5)")
N.table([["Type", "Orbitals mixed", "Angle / shape", "Unhybridised p", "Examples"], ["sp³", "1s + 3p", "109°28′ tetrahedral", "0", "CH₄, NH₃, H₂O, CCl₄"], ["sp²", "1s + 2p", "120° trigonal planar", "1 (⊥ plane)", "BF₃, C₂H₄"],
         ["sp", "1s + 1p", "180° linear", "2", "BeCl₂, C₂H₂"]], widths=[1.6, 3, 4.4, 3, 5])
N.shade_header()
N.figure(fig["molecules"], 16.0, "Bonding in CH₄, C₂H₄ and C₂H₂")
N.bullets(["<b>CH₄:</b> C ground state 2s²2pₓ¹2py¹ → excited 2s¹2pₓ¹2py¹2pz¹ → four sp³; each overlaps H 1s → four sp³–s σ bonds, tetrahedral 109°28′ (Ex. 3F).",
           "<b>NH₃, H₂O:</b> N and O are also sp³; one / two hybrid orbitals hold lone pairs (Ex. 3I: NH₃ sp³, pyramidal, 107°).",
           "<b>C₂H₄:</b> each C sp²; sp²–sp² σ (C–C), four sp²–s σ (C–H); unhybridised p orbitals overlap sideways → one π bond. Planar, 120°.",
           "<b>BF₃:</b> B 2s²2p¹ → excited 2s¹2pₓ¹2py¹ → three sp² overlap with F 2pz → three sp²–p σ bonds; trigonal planar 120° (Ex. 3L: no lone pair on B; NH₃ has one).",
           "<b>C₂H₂:</b> each C sp; sp–sp σ + two sp–s σ; two pairs of p orbitals give two π bonds → <b>3 bonds between C atoms (1 σ + 2 π)</b>; total 3 σ + 2 π; linear (Ex. 3M).",
           "<b>BeCl₂ (Problem 5.4):</b> Be 2s² → 2s¹2pz¹ → two sp at 180°; overlap with Cl 3p → two sp–p σ bonds, linear (Ex. 3K: F–Be–F linear, but O in H₂O is sp³ with 2 lone pairs → angular)."])
N.h2("Importance and limitations of VBT")
N.para("<b>Introduced:</b> delocalisation of electrons over two nuclei, shielding, covalent character, partial ionic character, resonance and resonance energy.  <b>Limitations:</b> (i) no explanation of coordinate bonds (both electrons from one atom), (ii) predicts O₂ to be diamagnetic but it is <b>paramagnetic</b> with two unpaired electrons, (iii) cannot explain electron-deficient molecules like B₂H₆.", after=2)

N.h1("7. Molecular Orbital Theory")
N.para("MOT treats the molecule as a whole: atomic orbitals of the bonded atoms combine to form <b>molecular orbitals (MOs)</b> spread over the whole molecule. Like AOs, MOs have definite energies and shapes and hold at most two electrons of opposite spin.", after=2)
N.h2("LCAO – formation of MOs")
N.para("By <b>Linear Combination of Atomic Orbitals</b>: electron waves interfere constructively (addition, ψA + ψB) giving a <b>bonding MO</b> lower in energy with high electron density between nuclei, or destructively (subtraction, ψA − ψB) giving an <b>antibonding MO</b> (σ*, π*) higher in energy with a node between nuclei. Electrons in bonding MOs stabilise, in antibonding MOs destabilise the bond.", after=2)
N.figure(fig["mo_form"], 15.5, "Linear combination of two 1s orbitals (textbook figs. 5.5, 5.6)")
N.bullets(["Conditions: comparable energies (1s with 1s, not 1s with 2s); same symmetry about the molecular z-axis (2s with 2pz, not 2pₓ); maximum overlap.",
           "σ MOs are symmetrical about the bond axis (from s, or pz end-on); π MOs (from pₓ, py sideways) have lobes above and below the axis and a nodal plane along it (textbook fig. 5.7).",
           "Number of MOs formed = number of AOs combined."])
N.h2("Energy order and information from configuration")
N.para("For B₂, C₂, N₂ (up to 14 electrons): σ1s < σ*1s < σ2s < σ*2s < (π2pₓ = π2py) < σ2pz < (π*2pₓ = π*2py) < σ*2pz.", after=2)
N.para("For O₂ and F₂: σ1s < σ*1s < σ2s < σ*2s < σ2pz < (π2pₓ = π2py) < (π*2pₓ = π*2py) < σ*2pz.", after=2)
N.eqn(r"$\mathrm{Bond\ order}=\dfrac{N_b-N_a}{2}$", fs=15)
N.bullets(["Nb > Na → molecule stable; bond order 0 → does not exist.", "All MOs doubly filled → <b>diamagnetic</b> (repelled by magnetic field); any singly filled MO → <b>paramagnetic</b> (attracted).",
           "Higher bond order → higher bond enthalpy, shorter bond length."])
N.figure(fig["h2mo"], 12.5, "MO diagram of H₂ (textbook fig. 5.8)")
N.figure(fig["modiag"], 16.0, "MO diagrams (valence part) of N₂, O₂ and F₂ (textbook figs. 5.10–5.12)")
N.table([["Molecule", "Electrons", "Configuration", "B.O.", "Magnetic"], ["H₂", "2", "σ1s²", "1", "dia (74 pm, 438 kJ mol⁻¹)"], ["Li₂", "6", "σ1s² σ*1s² σ2s²", "1", "dia (exists in vapour)"],
         ["N₂", "14", "KK σ2s² σ*2s² π2pₓ² π2py² σ2pz²", "3", "dia"], ["O₂", "16", "KK σ2s² σ*2s² σ2pz² π2p⁴ π*2pₓ¹ π*2py¹", "2", "PARA (2 unpaired)"],
         ["F₂", "18", "KK σ2s² σ*2s² σ2pz² π2p⁴ π*2p⁴", "1", "dia"], ["He₂", "4", "σ1s² σ*1s²", "0", "does not exist"]], widths=[2, 2, 7.5, 1.5, 4])
N.shade_header()
N.para("(KK = σ1s² σ*1s². Bond order counted over all electrons: N₂ (10 − 4)/2 = 3, O₂ (10 − 6)/2 = 2, F₂ (10 − 8)/2 = 1.) <b>MOT explains the paramagnetism of O₂</b>, which VBT could not (Ex. 7I).", after=2)

N.h1("8. Parameters of a Covalent Bond")
N.table([["Parameter", "Definition", "Facts"], ["Bond angle", "angle between orbitals holding bonding electrons (spectroscopy)", "H₂O 104°28′, NH₃ 107°, BF₃ 120°"],
         ["Bond enthalpy", "energy to break one mole of bonds of one type between two atoms in the gaseous state", "H₂ 435.8; HCl 431.0; N₂ 946 kJ mol⁻¹ (highest)"],
         ["Bond length", "equilibrium distance between nuclei of two bonded atoms (X-ray / electron diffraction)", "increases with atomic size, decreases with multiplicity: C–C 154 > C=C 133 > C≡C 120 pm"],
         ["Bond order", "number of bonds between two atoms (Lewis) or (Nb − Na)/2", "H₂ 1, O₂ 2, N₂ 3; isoelectronic N₂, CO, NO⁺ all 3; F₂, O₂²⁻ 1"]], widths=[3, 7, 7])
N.shade_header()
N.para("<b>Average bond enthalpy</b> in polyatomic molecules: H₂O(g) → H + OH, ΔH₁ = 502; OH → H + O, ΔH₂ = 427 kJ mol⁻¹. The two O–H bonds need different energies because the environment of O changes after the first break, so ΔₐH(O–H) = (502 + 427)/2 = <b>464.5 kJ mol⁻¹</b>.", after=2)
N.table([["Bond", "ΔₐH (kJ mol⁻¹)", "Bond", "ΔₐH", "Bond", "Length (pm)", "Bond", "Length (pm)"],
         ["C–H", "400–415", "C–C", "345", "O–H", "96", "H–H", "74"], ["N–H", "390", "C=C", "610–630", "C–H", "107", "F–F", "144"], ["O–H", "460–464", "C≡C", "835", "C–O", "143", "Cl–Cl", "199"],
         ["C–O", "355–380", "C=O", "724–757", "C=O", "121", "N≡N", "109"], ["C–Cl", "330", "C≡N", "854", "C≡N", "116", "H–Cl", "127"]], widths=[1.6, 2.6, 1.6, 2.0, 1.6, 2.4, 1.6, 2.4])
N.shade_header()
N.box("ex", "Ex. 4 – ethane, ethene, ethyne", ["C–C 0.154 nm / 348; C=C 0.134 nm / 612; C≡C 0.120 nm / 837 kJ mol⁻¹.",
      "a. More unsaturation → shorter bond. b. Strongest C–C bond: ethyne (highest bond enthalpy). c. Bond strength ∝ bond enthalpy. d. Shorter bond → larger bond enthalpy → stronger bond → more stable linkage."])

N.h1("9. Polarity and Dipole Moment")
N.para("In H–H, F–F the shared pair is midway – <b>non-polar covalent bond</b>. Between atoms of different electronegativity the pair shifts towards the more electronegative atom, which gets δ⁻ and the other δ⁺ – a <b>polar covalent bond</b> (H<sup>δ+</sup>–F<sup>δ−</sup>). Polarity increases with electronegativity difference; at a difference of about <b>1.7</b> the bond is 50 % ionic.", after=2)
N.box("def", "Dipole moment", ["μ = Q × r (charge × distance between centres of + and − charge). Unit: <b>Debye</b>, 1 D = 3.33564 × 10⁻³⁰ C m. It is a vector, drawn with a crossed arrow from + to −. HF μ = 1.91 D.",
      "For polyatomic molecules μ = <b>vector sum</b> of bond dipoles and lone-pair moments; depends on <b>shape</b>."])
N.figure(fig["dipole"], 16.0, "Dipole moments: BeF₂ and BF₃ (zero), NH₃ vs NF₃")
N.bullets(["Symmetrical molecules – BeF₂, CO₂ (linear), BF₃ (planar), CH₄, CCl₄ (tetrahedral) – have μ = 0 although bonds are polar (so C=O bond is polar but CO₂ is non-polar, Ex. 1D).",
           "H₂O (1.85 D) > NH₃ (1.47 D): O has two lone pairs reinforcing the bond dipoles.",
           "NH₃ (4.90 × 10⁻³⁰ C m) ≫ NF₃ (0.80 × 10⁻³⁰ C m): in NH₃ the lone-pair moment adds to the N–H resultant; in NF₃ the N–F bond moments point away from N, opposite to the lone-pair moment, and partly cancel.",
           "CHCl₃ (1.04 D) is polar – dipoles unequal; CCl₄ is non-polar.", "Polar (Can you tell?): HI, H₂O, HBr, NH₃; non-polar: Br₂, N₂, I₂."])
N.table([["Molecule", "μ (D)", "Geometry", "Molecule", "μ (D)", "Geometry"], ["HF", "1.91", "linear", "NH₃", "1.47", "pyramidal"], ["HCl", "1.03", "linear", "NF₃", "0.23", "pyramidal"],
         ["HBr", "0.79", "linear", "BF₃", "0", "trigonal planar"], ["H₂O", "1.85", "bent", "CH₄, CCl₄", "0", "tetrahedral"], ["H₂S", "0.95", "bent", "CHCl₃", "1.04", "tetrahedral"], ["CO₂", "0", "linear", "H₂", "0", "linear"]], widths=[2.4, 1.8, 3.6, 2.4, 1.8, 3.6])
N.shade_header()
N.h2("Covalent character of ionic bonds – Fajans’ rules")
N.para("Many ionic compounds show partial covalent character (LiCl is more soluble in organic solvents than in water), because the cation <b>polarises</b> (distorts) the anion’s electron cloud.", after=2)
N.numbered(["<b>Smaller cation and larger anion</b> → more covalent: LiCl > NaCl; LiI > LiCl.", "<b>Higher cation charge</b> → more covalent: AlCl₃ > MgCl₂ > NaCl.",
            "Cation with <b>s²p⁶d¹⁰</b> (pseudo-noble gas) configuration polarises more than one with s²p⁶ of the same size and charge, since d electrons shield poorly: CuCl more covalent than NaCl."])

N.h1("10. Resonance")
N.para("Some species cannot be represented by one Lewis structure. CO₃²⁻ has three structures differing only in electron positions (atoms fixed). The actual structure is a combination – the <b>resonance hybrid</b>; the individual structures are <b>canonical forms</b>.", after=2)
N.figure(fig["resonance"], 15.0, "Resonance in O₃ (textbook fig. 5.13)")
N.bullets(["In O₃, canonical forms I and II have one O–O single (148 pm) and one O=O double (121 pm) bond; the real molecule (III) has both bonds equal, <b>128 pm</b>.",
           "<b>Resonance energy</b> = difference between energy of the most stable canonical form and the resonance hybrid.", "The hybrid has lower energy than any canonical form – resonance <b>stabilises</b> the molecule; properties are the average of the contributing structures."])

N.h1("Exercise – Short Answers")
N.para("<b>Q1:</b> A–b (CO₂)  B–a  C–b  D–A (C=O polar, CO₂ non-polar)  E–c (MOT)  F–d (H₂O).", after=2)
N.table([["Q", "Answer"], ["2A, 2C", "Lewis structures as in Fig. 3: H–H; H–O–H (2 LP on O); O=C=O; CH₄; Li⁺[:F:]⁻; HF, C₂H₆, C₂H₄, CF₃Cl (C central), SO₂ (S central, bent)"],
         ["2B, 2D", "Fig. 10 (ethene); F₂ = p–p σ, HF = s–p σ (Fig. 7)"], ["3A", "σ vs π table (Sec 5)"], ["3B", "O: 2 BP + 2 LP, sp³, angular, 104°35′"], ["3C", "octet rule & limitations (Sec 3)"],
         ["3D", "ionic NaCl; covalent Cl₂; coordinate – both electrons from one atom (e.g. NH₄⁺, H₃O⁺)"], ["3E–3M", "Sec 6 (hybridization, CH₄, NH₃ vs H₂O, C₂H₂: 5 bonds = 3σ + 2π, sp)"],
         ["3H", "a. σ: axial overlap, larger;  b. F much more electronegative → δ⁺H–Fδ⁻;  c. excited state 2s¹2p³ → four half-filled (sp³) orbitals"], ["3J", "H₂ s–s, F₂ p–p, HF s–p"], ["3N", "Sec 8"],
         ["3O", "CF₄ tetrahedral 109.5°; NF₃ pyramidal ~107°; HCN linear 180°; H₂S bent ~92° (VSEPR: bent, < 109.5°)"],
         ["5", "BeCl₂ Cl–Be–Cl linear 180°; CO₂ O=C=O linear 180°; C₂H₂ H–C≡C–H linear 180°"], ["6", "CH₄ sp³, 4 σ, tetrahedral 109°28′; NH₃ sp³, 3 σ, pyramidal 107°"],
         ["7A", "lattice enthalpy"], ["7B", "AlCl₃ > BeF₂ > CaCl₂ > LiCl > NaCl"], ["7C", "12"], ["7D–7J", "see Secs 5–8 and formal-charge table"]], widths=[2.4, 14.6])
N.shade_header()

N.h1("Quick Revision")
N.table([["Item", "Key fact"], ["Electronic theory of valence", "Kossel & Lewis 1916"], ["Covalent bond", "Lewis 1919, named by Langmuir"], ["Formal charge", "V − N − B/2"], ["VSEPR", "Sidgwick & Powell; LP–LP > LP–BP > BP–BP"],
         ["VBT", "Heitler & London; Pauling & Slater"], ["sp³ / sp² / sp", "109°28′ / 120° / 180°"], ["Bond order", "(Nb − Na)/2"], ["O₂", "B.O. 2, paramagnetic"], ["Debye", "3.33564 × 10⁻³⁰ C m"],
         ["50 % ionic", "ΔEN ≈ 1.7"], ["O₃ bond", "128 pm (hybrid)"]], widths=[6, 11])
N.shade_header()
N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Shape of NH₃", ["planar", "pyramidal", "tetrahedral", "bent"], "b"), ("Hybridisation of C in C₂H₂", ["sp³", "sp²", "sp", "dsp²"], "c"), ("Bond order of O₂", ["1", "2", "2.5", "3"], "b"),
        ("Molecule with zero dipole moment", ["NH₃", "H₂O", "BF₃", "CHCl₃"], "c"), ("Number of π bonds in C₂H₂", ["1", "2", "3", "0"], "b"), ("Expanded octet is shown by", ["BF₃", "SF₆", "NH₃", "CH₄"], "b"),
        ("Highest lattice enthalpy", ["NaCl", "LiCl", "CaCl₂", "AlCl₃"], "d"), ("Formal charge on central O in O₃", ["0", "+1", "−1", "+2"], "b"), ("Most covalent", ["NaCl", "MgCl₂", "AlCl₃", "KCl"], "c"),
        ("Paramagnetism of O₂ is explained by", ["VBT", "VSEPR", "MOT", "hybridisation"], "c"), ("Bond angle in H₂O", ["109°28′", "107°", "104°35′", "120°"], "c"), ("XeF₄ shape", ["tetrahedral", "square planar", "see-saw", "octahedral"], "b")])
N.answer_key()
N.coverage(["Kossel", "Lewis", "1916", "kernel", "Octet rule", "duplet", "ionic bond", "CaCl₂", "lattice", "Lattice enthalpy", "788", "Langmuir", "1919", "covalent bond", "Lewis structures",
    "Formal charge", "incomplete octet", "Expanded octet", "Odd-electron", "VSEPR", "Sidgwick and Powell", "LP–LP", "107°", "104°35′", "Heitler and London", "Pauling and Slater", "directional",
    "σ (sigma)", "π (pi)", "Hybridization", "excited state", "sp³", "sp²", "sp ", "BF₃", "C₂H₄", "C₂H₂", "BeCl₂", "B₂H₆", "paramagnetic", "LCAO", "bonding MO", "antibonding", "Bond order",
    "diamagnetic", "Li₂", "N₂", "O₂", "F₂", "He₂", "Bond angle", "Bond enthalpy", "Bond length", "464.5", "Dipole moment", "Debye", "NF₃", "CHCl₃", "Fajans", "Resonance", "canonical forms",
    "resonance hybrid", "Resonance energy"])
out = os.path.join(ROOT, "NOTES", "C11_Ch05_Chemical_Bonding", "C11_Ch05_Chemical_Bonding_Notes.docx")
print(N.save(out, "Chemical Bonding – Notes"))
