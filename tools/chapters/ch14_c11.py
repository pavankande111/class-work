from c11 import *
f, ax = canvas(7.0, 1.6)
items = [("A", "CH₃–CH₂–CH(CH₃)–CH₂–CH₃"), ("B", "CH₃–CH=CH–CH₃"), ("C", "CH₃–CH₂–OH"), ("D", "CH₃–CO–CH₃")]
for i, (k, s) in enumerate(items):
    x = (i % 2) * 3.6; y = 1.0 - (i // 2) * 0.9
    ax.text(x, y, f"{k}.  {s}", fontsize=11, va="center")
ax.set_xlim(-0.2, 7.2); ax.set_ylim(-0.2, 1.5)
f1 = save(f, "compounds")

P = new("Basic Principles of Organic Chemistry")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The hybridisation of carbon in ethene is ______.", ["sp", "sp<sup>2</sup>", "sp<sup>3</sup>", "sp<sup>3</sup>d"])
P.Q("The IUPAC name of CH<sub>3</sub>–CH(CH<sub>3</sub>)–CH<sub>3</sub> is ______.", ["butane", "2-methylpropane", "isobutane", "2-methylbutane"])
P.Q("The functional group –CHO is present in ______.", ["alcohols", "aldehydes", "ketones", "carboxylic acids"])
P.Q("The number of σ bonds in ethyne (C<sub>2</sub>H<sub>2</sub>) is ______.", ["2", "3", "4", "5"])
P.Q("A carbocation is stabilised by ______.", ["–I effect", "+I effect", "electron-withdrawing groups", "–M groups only"])
P.Q("Which of the following is an electrophile?", ["NH<sub>3</sub>", "OH<sup>–</sup>", "NO<sub>2</sub><sup>+</sup>", "H<sub>2</sub>O"])
P.Q("The homolytic fission of a covalent bond gives ______.", ["free radicals", "carbocation and carbanion", "two cations", "two anions"])
P.Q("Ethanol and dimethyl ether (C<sub>2</sub>H<sub>6</sub>O) are examples of ______ isomers.", ["chain", "position", "functional", "metamers"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The type of hybridisation of carbon in methane is ______.")
P.Q("A species with a lone pair of electrons that attacks an electron-deficient centre is called a ______.")
P.Q("The compounds having the same molecular formula but different structures are called ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("A C=C double bond consists of two σ bonds.")
P.Q("The tertiary carbocation is more stable than the primary carbocation.")
P.Q("Hyperconjugation is also called ‘no-bond resonance’.")
P.sub("Match the pairs:")
P.Q("Match the functional groups in Column A with the class of compounds in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. –OH", "a. Carboxylic acid"), ("2. –COOH", "b. Alcohol"), ("3. –NH<sub>2</sub>", "c. Amine"), ("4. –CO–", "d. Ketone")])
P.sub("Name the following:")
P.Q("The effect due to the permanent polarisation of a σ bond.")
P.Q("The reaction in which an atom or a group is replaced by another atom or group.")
P.sub("Observe the figure and answer:")
P.Q("Four organic compounds A, B, C and D are shown below.", keep=True); P.picture(f1, 12.5)
P.parts(["(a) Which compound contains a carbon–carbon double bond?", "(b) Write the IUPAC name of compound A.", "(c) Identify the functional group in compound D."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["What is catenation? Why is carbon able to show it?",
          "Define homologous series and write two characteristics of it.",
          "Write the IUPAC names of: (a) CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>OH  (b) CH<sub>3</sub>CH=CH<sub>2</sub>.",
          "Distinguish between nucleophile and electrophile with one example each.",
          "Distinguish between homolytic and heterolytic fission.",
          "Write the structures of the two chain isomers of C<sub>4</sub>H<sub>10</sub>.",
          "What is the inductive effect? Give one example of a +I group and one of a –I group.",
          "Draw the resonance structures of the carboxylate ion (CH<sub>3</sub>COO<sup>–</sup>).",
          "Write the condensed and bond-line formulas of pentane."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Explain the sp, sp<sup>2</sup> and sp<sup>3</sup> hybridisation of carbon with one example each.",
          "Explain the different types of structural isomerism with examples.",
          "Explain the rules of IUPAC nomenclature of the branched alkanes with an example.",
          "Explain the electromeric effect and resonance effect with examples.",
          "Arrange in the increasing order of stability, giving reasons: primary, secondary and tertiary carbocations.",
          "Classify organic reactions with one example of each: substitution, addition and elimination.",
          "Write the IUPAC names of the following: (a) CH<sub>3</sub>CH(OH)CH<sub>3</sub>  (b) CH<sub>3</sub>COCH<sub>3</sub>  (c) CH<sub>3</sub>CH<sub>2</sub>COOH."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Explain hyperconjugation and its effect on the stability of alkenes and carbocations.",
          "Explain the Lassaigne’s test for the detection of nitrogen, sulphur and halogens.",
          "Explain the Kjeldahl method for the estimation of nitrogen in an organic compound.",
          "A compound contains 40% C, 6.67% H and 53.33% O. Find its empirical formula. (C = 12, H = 1, O = 16)"]: P.Q(q)
done(P, "C11_Ch14_Basic_Principles_of_Organic_Chemistry", "Basic Principles of Organic Chemistry")
