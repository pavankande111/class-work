from c12 import *
f1 = scheme("amine", ["C₆H₅NO₂", "(A) ______", "(B) ______", "(C) ______"], [("Sn, conc. HCl", ""), ("NaNO₂ + HCl", "273–278 K"), ("CuCl / HCl", "")], w=7.2, h=1.4, step=2.4)
P = new("Amines")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The IUPAC name of CH<sub>3</sub>CH<sub>2</sub>NHCH<sub>3</sub> is ______.", ["N-methylethanamine", "propan-1-amine", "N-ethylmethanamine only", "dimethylamine"])
P.Q("The reaction of a primary amine with CHCl<sub>3</sub> and alcoholic KOH gives ______.", ["an isocyanide", "a nitrile", "an amide", "an alcohol"])
P.Q("The order of basic strength of amines in the gaseous phase is ______.", ["3° > 2° > 1° > NH<sub>3</sub>", "NH<sub>3</sub> > 1° > 2° > 3°", "1° > 2° > 3° > NH<sub>3</sub>", "2° > 3° > 1° > NH<sub>3</sub>"])
P.Q("Hofmann bromamide degradation converts an amide into an amine having ______ carbon atom(s) less.", ["one", "two", "no", "three"])
P.Q("Aniline reacts with nitrous acid at 273–278 K to give ______.", ["benzenediazonium chloride", "phenol", "nitrobenzene", "benzamide"])
P.Q("Benzenesulphonyl chloride is known as ______.", ["Hinsberg’s reagent", "Tollens’ reagent", "Fehling’s reagent", "Lucas reagent"])
P.Q("The reduction of nitrobenzene in a neutral medium (Zn / NH<sub>4</sub>Cl) gives ______.", ["aniline", "N-phenylhydroxylamine", "azobenzene", "benzene"])
P.Q("Which of the following is a primary amine?", ["(CH<sub>3</sub>)<sub>2</sub>NH", "(CH<sub>3</sub>)<sub>3</sub>N", "CH<sub>3</sub>CH<sub>2</sub>NH<sub>2</sub>", "(C<sub>2</sub>H<sub>5</sub>)<sub>2</sub>NH"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The hybridisation of the nitrogen atom in amines is ______.")
P.Q("Aniline is less basic than ammonia because the lone pair on nitrogen is ______ with the benzene ring.")
P.Q("The reaction of a primary aromatic amine with HNO<sub>2</sub> followed by coupling with phenol gives an ______ dye.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Amines are basic in nature.")
P.Q("Aniline gives the carbylamine test.")
P.Q("Tertiary amines have the highest boiling points among isomeric amines.")
P.sub("Match the pairs:")
P.Q("Match the reactions in Column A with the reagents in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Gabriel phthalimide synthesis", "a. Phthalimide + KOH, then R–X"), ("2. Hofmann bromamide degradation", "b. RCONH<sub>2</sub> + Br<sub>2</sub> + NaOH"), ("3. Sandmeyer reaction", "c. Ar–N<sub>2</sub><sup>+</sup>Cl<sup>–</sup> + CuCl / HCl"), ("4. Carbylamine reaction", "d. R–NH<sub>2</sub> + CHCl<sub>3</sub> + alc. KOH")])
P.sub("Name the following:")
P.Q("The reaction in which a diazonium salt reacts with phenol or aniline to form an azo compound.")
P.Q("The test used to distinguish primary amines from secondary and tertiary amines using CHCl<sub>3</sub> and alcoholic KOH.")
P.sub("Observe the figure and answer:")
P.Q("The following reaction sequence starts from nitrobenzene.", keep=True); P.picture(f1, 14.0)
P.parts(["(a) Write the names of the compounds A, B and C.", "(b) Name the reaction used in the third step."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Classify amines into primary, secondary and tertiary with one example each.",
          "Write the IUPAC names of (a) C<sub>6</sub>H<sub>5</sub>NH<sub>2</sub>  (b) (CH<sub>3</sub>)<sub>2</sub>NC<sub>2</sub>H<sub>5</sub>.",
          "Why is aniline less basic than methylamine?",
          "Convert: (a) nitrobenzene into aniline  (b) aniline into benzenediazonium chloride.",
          "Convert: (a) ethanamide into methanamine  (b) bromoethane into ethylamine.",
          "Convert: (a) methyl cyanide into ethylamine  (b) ethanol into ethylamine (any route).",
          "Convert: (a) aniline into phenol  (b) aniline into iodobenzene.",
          "Write the carbylamine reaction of ethylamine.",
          "Distinguish between aniline and N-methylaniline by the Hinsberg test."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Explain the Gabriel phthalimide synthesis. Why can it not be used for the preparation of aromatic primary amines?",
          "Explain the Hofmann bromamide degradation with the reaction of benzamide.",
          "Convert: (a) benzoic acid into aniline  (b) aniline into p-bromoaniline  (c) benzene into aniline.",
          "Explain the factors affecting the basic strength of aliphatic amines in aqueous solution.",
          "Explain the Sandmeyer and the Gattermann reactions of benzenediazonium chloride.",
          "Explain the coupling reaction of benzenediazonium chloride with phenol and aniline.",
          "Convert: (a) benzonitrile into benzylamine  (b) propanenitrile into propan-1-amine  (c) ethylamine into N-ethylethanamide (acetylation)."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Write the conversions: (a) aniline into benzene  (b) nitrobenzene into phenol  (c) aniline into p-nitroaniline  (d) benzene into sulphanilic acid.",
          "Explain the electrophilic substitution of aniline (bromination, nitration, sulphonation) and the reason for protecting the –NH<sub>2</sub> group by acetylation.",
          "Explain the preparation of amines by the reduction of nitro compounds, nitriles and amides.",
          "Write the importance of the diazonium salts in the synthesis of aromatic compounds with at least four conversions."]: P.Q(q)
done(P, "C12_Ch13_Amines", "Amines")
