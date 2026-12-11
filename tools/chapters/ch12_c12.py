from c12 import *
f1 = scheme("ald", ["C₂H₅OH", "(A) ______", "(B) ______", "(C) ______"], [("Cu, 573 K", ""), ("(i) CH₃MgBr", "(ii) H₃O⁺"), ("Cu, 573 K", "")], w=7.2, h=1.4, step=2.4)
P = new("Aldehydes, Ketones and Carboxylic Acids")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The IUPAC name of CH<sub>3</sub>COCH<sub>2</sub>CH<sub>3</sub> is ______.", ["propanone", "butan-2-one", "butanal", "butan-1-one"])
P.Q("The reagent used in the Rosenmund reduction is ______.", ["H<sub>2</sub>, Pd/BaSO<sub>4</sub>", "LiAlH<sub>4</sub>", "Zn–Hg / HCl", "NaBH<sub>4</sub>"])
P.Q("Which of the following gives a positive Tollens’ test?", ["Propanone", "Propanal", "Ethanol", "Ethoxyethane"])
P.Q("Which of the following gives the iodoform test?", ["Methanal", "Ethanal", "Benzaldehyde", "Benzophenone"])
P.Q("The reaction of an aldehyde with an alcohol in the presence of dry HCl gives ______.", ["an acetal", "an ester", "an acid", "a ketone"])
P.Q("The reaction in which an aldehyde without α-hydrogen is treated with conc. NaOH is known as the ______ reaction.", ["Aldol", "Cannizzaro", "Clemmensen", "Wolff–Kishner"])
P.Q("The acid strength of carboxylic acids is increased by the presence of ______ groups.", ["electron-donating", "electron-withdrawing", "alkyl", "methyl"])
P.Q("Carboxylic acids are reduced to primary alcohols by ______.", ["NaBH<sub>4</sub>", "LiAlH<sub>4</sub>", "H<sub>2</sub>/Pd–BaSO<sub>4</sub>", "Zn–Hg"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The functional group present in aldehydes is ______.")
P.Q("The common name of ethanoic acid is ______.")
P.Q("Ketones on reduction by Zn–Hg / conc. HCl give ______ (Clemmensen reduction).")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Aldehydes are more reactive than ketones towards nucleophilic addition.")
P.Q("Formic acid reduces Tollens’ reagent.")
P.Q("Carboxylic acids have lower boiling points than alcohols of comparable molar mass.")
P.sub("Match the pairs:")
P.Q("Match the reactions in Column A with the reagents in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Etard reaction", "a. Toluene + CrO<sub>2</sub>Cl<sub>2</sub> in CS<sub>2</sub>"), ("2. Stephen reaction", "b. R–CN + SnCl<sub>2</sub> / HCl, then H<sub>2</sub>O"), ("3. Gattermann–Koch reaction", "c. Benzene + CO + HCl / anhydrous AlCl<sub>3</sub>"), ("4. Hell–Volhard–Zelinsky reaction", "d. RCH<sub>2</sub>COOH + Br<sub>2</sub> / red P")])
P.sub("Name the following:")
P.Q("The reagent that gives a silver mirror with aldehydes.")
P.Q("The product of the reaction of two molecules of ethanal in the presence of dilute NaOH.")
P.sub("Observe the figure and answer:")
P.Q("The following reaction sequence starts from ethanol.", keep=True); P.picture(f1, 14.0)
P.parts(["(a) Write the names of the compounds A, B and C.", "(b) Name the reagent in the second step."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Write the IUPAC names of (a) CH<sub>3</sub>CH<sub>2</sub>CHO  (b) C<sub>6</sub>H<sub>5</sub>COOH.",
          "Write the structure of the products of the reaction of ethanal with HCN and with NH<sub>2</sub>OH.",
          "Distinguish between ethanal and propanone by a chemical test.",
          "Convert: (a) ethanol into ethanal  (b) ethanal into ethanoic acid.",
          "Convert: (a) toluene into benzaldehyde  (b) benzaldehyde into benzoic acid.",
          "Convert: (a) benzene into acetophenone  (b) acetyl chloride into ethanal.",
          "Convert: (a) ethanoic acid into methane  (b) ethanoic acid into ethanol.",
          "What is the aldol condensation? Write it for ethanal.",
          "Why is the boiling point of carboxylic acids higher than those of the aldehydes and ketones of comparable molar mass?"]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Explain the Cannizzaro reaction with benzaldehyde.",
          "Convert: (a) propanone into 2-methylpropan-2-ol  (b) ethanal into propan-2-ol  (c) ethanal into but-2-enal.",
          "Explain the nucleophilic addition reaction of aldehydes and ketones with the mechanism of the addition of HCN.",
          "Explain the Clemmensen and the Wolff–Kishner reductions with one example each.",
          "Explain the esterification of ethanoic acid with ethanol and the hydrolysis of the ester.",
          "Explain the effect of the substituents on the acidity of carboxylic acids with examples.",
          "Convert: (a) benzoic acid into benzaldehyde  (b) ethanoic acid into ethanamide  (c) ethanoic acid into ethanoyl chloride."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Write the conversions: (a) ethyne into ethanal  (b) ethene into propanoic acid  (c) propanal into butan-2-ol  (d) benzaldehyde into benzyl alcohol and benzoic acid.",
          "Explain the preparation of aldehydes and ketones by the oxidation of alcohols, the hydration of alkynes and the ozonolysis of alkenes.",
          "Explain the preparation of carboxylic acids from (a) Grignard reagents  (b) nitriles  (c) oxidation of alkylbenzenes  (d) hydrolysis of esters.",
          "Explain the haloform (iodoform) reaction with the example of propanone and write its use in the distinction of compounds."]: P.Q(q)
done(P, "C12_Ch12_Aldehydes_Ketones_and_Carboxylic_Acids", "Aldehydes, Ketones and Carboxylic Acids")
