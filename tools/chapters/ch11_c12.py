from c12 import *
f1 = scheme("alc", ["C₆H₅OH", "(A) ______", "(B) ______", "(C) ______"], [("Zn dust, Δ", ""), ("CH₃Cl", "anhydrous AlCl₃"), ("(i) alk. KMnO₄, Δ", "(ii) H₃O⁺")], w=7.2, h=1.4, step=2.4)
P = new("Alcohols, Phenols and Ethers")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The IUPAC name of CH<sub>3</sub>CH(OH)CH<sub>2</sub>CH<sub>3</sub> is ______.", ["butan-1-ol", "butan-2-ol", "2-methylpropan-1-ol", "2-methylpropan-2-ol"])
P.Q("Ethanol on heating with conc. H<sub>2</sub>SO<sub>4</sub> at 443 K gives ______.", ["diethyl ether", "ethene", "ethyne", "ethane"])
P.Q("The reagent used in Lucas test is ______.", ["anhydrous ZnCl<sub>2</sub> + conc. HCl", "Tollens’ reagent", "Fehling’s solution", "neutral FeCl<sub>3</sub>"])
P.Q("Phenol is more acidic than ethanol because ______.", ["the phenoxide ion is stabilised by resonance", "phenol has more hydrogen atoms", "the O–H bond in ethanol is weaker", "ethanol is a gas"])
P.Q("The reaction of phenol with CHCl<sub>3</sub> and NaOH followed by acidification gives ______.", ["salicylaldehyde", "salicylic acid", "picric acid", "benzaldehyde"])
P.Q("Williamson’s synthesis is used for the preparation of ______.", ["alcohols", "ethers", "phenols", "aldehydes"])
P.Q("The oxidation of a secondary alcohol gives ______.", ["an aldehyde", "a ketone", "a carboxylic acid with fewer carbon atoms", "an ether"])
P.Q("Which of the following gives violet colour with neutral FeCl<sub>3</sub>?", ["Ethanol", "Phenol", "Diethyl ether", "Propan-2-ol"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The compound 2,4,6-trinitrophenol is commonly known as ______.")
P.Q("Alcohols are ______ than water in their acidity.")
P.Q("The general formula of saturated monohydric alcohols is ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The boiling points of alcohols are higher than those of the ethers of comparable molar mass.")
P.Q("Tertiary alcohols are easily oxidised.")
P.Q("Phenol undergoes electrophilic substitution reactions at the ortho and para positions.")
P.sub("Match the pairs:")
P.Q("Match the reactions in Column A with their names in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Phenol + CHCl<sub>3</sub> + NaOH", "a. Reimer–Tiemann reaction"), ("2. Sodium phenoxide + CO<sub>2</sub>, then H<sup>+</sup>", "b. Kolbe’s reaction"), ("3. R–ONa + R′–X", "c. Williamson’s synthesis"), ("4. Alkene + H<sub>2</sub>O / H<sup>+</sup>", "d. Hydration of alkenes")])
P.sub("Name the following:")
P.Q("The product obtained when phenol is treated with bromine water.")
P.Q("The process of converting grain into ethanol by yeast.")
P.sub("Observe the figure and answer:")
P.Q("The following reaction sequence starts from phenol.", keep=True); P.picture(f1, 14.0)
P.parts(["(a) Write the names of the compounds A, B and C.", "(b) Name the type of reaction in the second step."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Classify alcohols as primary, secondary and tertiary with an example of each.",
          "Why is the boiling point of ethanol higher than that of methoxymethane?",
          "Write the Lucas test for the distinction of primary, secondary and tertiary alcohols.",
          "Convert: (a) ethene into ethanol  (b) propene into propan-2-ol.",
          "Convert: (a) ethanol into diethyl ether  (b) phenol into anisole.",
          "Convert: (a) phenol into picric acid  (b) phenol into salicylic acid.",
          "Convert: (a) benzene into phenol  (b) phenol into benzene.",
          "Write the Kolbe’s reaction of phenol.",
          "Why is phenol more acidic than ethanol? Give two reasons."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Explain the Williamson’s synthesis with an example. Why does it fail with tertiary alkyl halides?",
          "How will you convert: (a) ethanol into ethanoic acid  (b) ethanol into ethene  (c) propan-1-ol into propene?",
          "Explain the acidic nature of phenol and its reaction with sodium and NaOH.",
          "Explain the mechanism of the dehydration of ethanol to ethene (conc. H<sub>2</sub>SO<sub>4</sub>, 443 K).",
          "How will you convert: (a) anisole into phenol  (b) phenol into 2,4,6-tribromophenol  (c) cumene into phenol?",
          "Explain the Reimer–Tiemann reaction with the mechanism steps in brief.",
          "Write the reactions of diethyl ether with (a) HI (excess)  (b) conc. H<sub>2</sub>SO<sub>4</sub> in cold."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Write the conversions: (a) methanol into ethanol (via a haloalkane)  (b) ethanol into propan-1-ol  (c) benzene into phenol  (d) phenol into salicylaldehyde.",
          "Explain the preparation of alcohols from (a) alkenes by hydroboration–oxidation  (b) aldehydes and ketones by reduction  (c) Grignard reagent with formaldehyde.",
          "Explain the electrophilic substitution reactions of phenol: halogenation, nitration and sulphonation.",
          "Explain the industrial preparation of phenol from cumene and write the uses of ethanol and phenol."]: P.Q(q)
done(P, "C12_Ch11_Alcohols_Phenols_and_Ethers", "Alcohols, Phenols and Ethers")
