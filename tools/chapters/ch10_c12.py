from c12 import *
f1 = scheme("hal", ["C₂H₅Br", "(A) ______", "(B) ______", "(C) ______"], [("aq. KOH", ""), ("Cu, 573 K", ""), ("Tollens’ reagent", "[Ag(NH₃)₂]⁺, OH⁻, Δ")], w=7.2, h=1.4, step=2.4)
P = new("Halogen Derivatives")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The IUPAC name of CH<sub>3</sub>–CH(Cl)–CH<sub>3</sub> is ______.", ["1-chloropropane", "2-chloropropane", "isopropyl chloride", "propyl chloride"])
P.Q("The reaction of an alkyl halide with aqueous KOH is a ______ reaction.", ["nucleophilic substitution", "electrophilic substitution", "elimination only", "addition"])
P.Q("The SN2 reaction takes place with ______ of the configuration at the chiral carbon.", ["retention", "inversion", "racemisation", "no change"])
P.Q("Which of the following alkyl halides undergoes the SN1 reaction most readily?", ["CH<sub>3</sub>Cl", "CH<sub>3</sub>CH<sub>2</sub>Cl", "(CH<sub>3</sub>)<sub>2</sub>CHCl", "(CH<sub>3</sub>)<sub>3</sub>CCl"])
P.Q("Chlorobenzene is less reactive towards nucleophilic substitution because ______.", ["the C–Cl bond has partial double-bond character due to resonance", "chlorine is a poor leaving group", "benzene is non-polar", "it has no lone pairs"])
P.Q("The reagent used in the Finkelstein reaction is ______.", ["NaI in dry acetone", "AgNO<sub>2</sub>", "KCN", "Na in dry ether"])
P.Q("The reaction of chlorobenzene with sodium in dry ether is known as ______.", ["Wurtz–Fittig", "Fittig", "Wurtz", "Sandmeyer"])
P.Q("A racemic mixture is ______.", ["optically active", "optically inactive due to external compensation", "an equimolar mixture of the d and l forms", "the meso form"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("Alkyl halides are prepared from alcohols by the reaction with ______ (a reagent which gives gaseous by-products).")
P.Q("The reaction of an alkyl halide with alcoholic KOH gives an ______.")
P.Q("The compound CHCl<sub>3</sub> is commonly called ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The boiling points of alkyl halides are higher than those of the corresponding alkanes.")
P.Q("The order of the C–X bond strength is C–I > C–Br > C–Cl.")
P.Q("Alkyl halides are soluble in water.")
P.sub("Match the pairs:")
P.Q("Match the reactions in Column A with the reagents in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Swarts reaction", "a. Alkyl halide + AgF / Hg<sub>2</sub>F<sub>2</sub>"), ("2. Finkelstein reaction", "b. Alkyl chloride / bromide + NaI in dry acetone"), ("3. Wurtz reaction", "c. 2 R–X + 2Na in dry ether"), ("4. Sandmeyer reaction", "d. Diazonium salt + CuCl / HCl")])
P.sub("Name the following:")
P.Q("The type of isomerism shown by a molecule that contains an asymmetric carbon atom.")
P.Q("The Lewis acid catalyst used for the halogenation of benzene.")
P.sub("Observe the figure and answer:")
P.Q("The following reaction sequence starts from ethyl bromide.", keep=True); P.picture(f1, 14.0)
P.parts(["(a) Write the names of the compounds A, B and C.", "(b) Name the type of reaction in the first step."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Write the IUPAC names of (a) CH<sub>3</sub>CH<sub>2</sub>CH(Br)CH<sub>3</sub>  (b) C<sub>6</sub>H<sub>5</sub>CH<sub>2</sub>Cl.",
          "Distinguish between SN1 and SN2 reactions (any two points).",
          "Write the Swarts reaction with an example.",
          "Convert: (a) ethanol into chloroethane  (b) chlorobenzene into biphenyl.",
          "Convert: (a) bromoethane into ethane  (b) bromoethane into propanenitrile.",
          "Convert: (a) benzene into chlorobenzene  (b) propene into 2-bromopropane.",
          "State Saytzeff’s rule with an example.",
          "Why are haloarenes less reactive than haloalkanes towards nucleophilic substitution?",
          "What is a racemic mixture? Why is it optically inactive?"]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Explain the SN2 mechanism of the hydrolysis of bromomethane with the energy profile.",
          "Explain the SN1 mechanism of the hydrolysis of tert-butyl bromide.",
          "How will you convert: (a) propene into propan-1-ol  (b) chlorobenzene into phenol  (c) ethyl bromide into ethylamine?",
          "How will you convert: (a) bromoethane into ethanol and then to ethene  (b) benzene into bromobenzene and then to toluene?",
          "Explain the preparation of haloalkanes from alcohols using SOCl<sub>2</sub>, PCl<sub>5</sub> and HX. Which method is preferred and why?",
          "Explain the nitration and the Friedel–Crafts alkylation of chlorobenzene, giving the products.",
          "Write the uses and environmental effects of dichloromethane, chloroform and DDT."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Write the conversions: (a) ethanol into ethyl iodide  (b) ethyl bromide into ethanoic acid  (c) chlorobenzene into toluene  (d) 2-bromopropane into propene.",
          "Explain the optical activity, chirality and the enantiomers with the example of 2-bromobutane.",
          "Compare the reactivity of primary, secondary and tertiary alkyl halides towards SN1 and SN2 reactions with reasons.",
          "Explain the elimination reaction of haloalkanes (dehydrohalogenation) and the competition between substitution and elimination."]: P.Q(q)
done(P, "C12_Ch10_Halogen_Derivatives", "Halogen Derivatives")
