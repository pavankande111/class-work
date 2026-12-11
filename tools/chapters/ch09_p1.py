from p1 import *

def bond(ax, p, q, shorten=0.16):
    import numpy as np
    p, q = np.array(p, float), np.array(q, float); d = q - p; L = np.hypot(*d); u = d / L
    a, b = p + u * shorten, q - u * shorten; ax.plot([a[0], b[0]], [a[1], b[1]], color="#222", lw=1.6)

def atom(ax, xy, s): ax.text(xy[0], xy[1], s, ha="center", va="center", fontsize=13, fontweight="bold")

f, axs = plt.subplots(1, 2, figsize=(7.6, 3.0), dpi=200)
def draw(ax, carbons, cbonds, hs, label, lx):
    for c in carbons: atom(ax, c, "C")
    for a, b in cbonds: bond(ax, carbons[a], carbons[b], 0.3)
    for ci, h in hs:
        atom(ax, h, "H"); bond(ax, carbons[ci], h, 0.3)
    ax.text(lx, -2.6, label, fontsize=14, fontweight="bold", color="#C00000", ha="center")
    ax.set_aspect("equal"); ax.axis("off")
# P: straight chain C4H10
ax = axs[0]
C = [(0, 0), (2, 0), (4, 0), (6, 0)]
H = [(0, (-1.4, 0)), (3, (7.4, 0))] + [(i, (C[i][0], dy)) for i in range(4) for dy in (1.4, -1.4)]
draw(ax, C, [(0, 1), (1, 2), (2, 3)], H, "P", 3); ax.set_xlim(-2.0, 8.0); ax.set_ylim(-3.0, 2.0)
# Q: branched C4H10 (methylpropane)
ax = axs[1]
C = [(0, 0), (2, 0), (4, 0), (2, 2)]
H = [(0, (-1.4, 0)), (0, (0, -1.4)), (0, (0, 1.4)), (2, (4 - 2, -1.4)), (2, (5.4, 0)), (2, (4, -1.4)), (2, (4, 1.4)),
     (3, (0.6, 2)), (3, (3.4, 2)), (3, (2, 3.4))]
H[3] = (1, (2, -1.4))
draw(ax, C, [(0, 1), (1, 2), (1, 3)], H, "Q", 2); ax.set_xlim(-2.0, 6.8); ax.set_ylim(-3.0, 3.9)
iso = f"{T}/iso.png"; f.savefig(iso, bbox_inches="tight", pad_inches=0.05); plt.close(f)

P = new("Carbon Compounds")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The general formula of alkanes is ______.", ["C<sub>n</sub>H<sub>2n</sub>", "C<sub>n</sub>H<sub>2n+2</sub>", "C<sub>n</sub>H<sub>2n–2</sub>", "C<sub>n</sub>H<sub>n</sub>"])
P.Q("The functional group present in ethanol is ______.", ["–CHO", "–COOH", "–OH", ">C=O"])
P.Q("The IUPAC name of CH<sub>3</sub>–CH<sub>2</sub>–COOH is ______.", ["propanol", "propanal", "propanoic acid", "propanone"])
P.Q("The allotrope of carbon that conducts electricity is ______.", ["diamond", "graphite", "coal", "none of these"])
P.Q("The number of carbon atoms in a fullerene molecule is ______.", ["20", "40", "60", "100"])
P.Q("The reaction in which hydrogen is added to an unsaturated hydrocarbon in the presence of nickel is called ______.", ["oxidation", "substitution", "addition", "esterification"])
P.Q("The gas evolved when ethanoic acid reacts with sodium carbonate is ______.", ["hydrogen", "oxygen", "carbon dioxide", "carbon monoxide"])
P.Q("The product of the reaction between ethanol and ethanoic acid in the presence of conc. H<sub>2</sub>SO<sub>4</sub> is ______.", ["ethane", "an ester", "an aldehyde", "a ketone"])

P.section("SECTION B: THEORY (1 MARK)")
P.sub("Find the odd man out:")
P.Q("Methane, Ethane, Ethene, Propane")
P.Q("Diamond, Graphite, Fullerene, Marble")
P.sub("Complete the analogy:")
P.Q("Alkane : C<sub>n</sub>H<sub>2n+2</sub> :: Alkene : ______")
P.Q("–OH : Alcohol :: –COOH : ______")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Carbon compounds generally have low melting and boiling points.")
P.Q("Ethene is a saturated hydrocarbon.")
P.Q("Soaps are formed by the hydrolysis of fats with alkali (saponification).")
P.sub("Match the pairs:")
P.Q("Match the compounds in Column A with the functional groups in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Ethanal", "a. Carboxylic acid"), ("2. Propanone", "b. Aldehyde"), ("3. Ethanoic acid", "c. Ketone"), ("4. Ethanol", "d. Alcohol")])
P.sub("Name the following:")
P.Q("The property of carbon atoms to form long chains by bonding with each other.")
P.Q("The compounds having the same molecular formula but different structural formulae.")
P.Q("The reaction in which an atom or group in a molecule is replaced by another atom or group.")
P.sub("Observe the figure and answer:")
P.Q("The structural formulae of two compounds P and Q having the same molecular formula are given.", keep=True); P.picture(iso, 13.0)
P.parts(["(a) Write the molecular formula of the two compounds.", "(b) What is this phenomenon called? Write the IUPAC names of P and Q.", "(c) Which one of P and Q has a branched chain?"])

P.section("SECTION C: THEORY & NUMERICALS (2 MARKS)")
for q in ["What are saturated and unsaturated hydrocarbons? Give one example of each.",
          "What is a homologous series? Write any two characteristics.",
          "Write the IUPAC names of: (a) CH<sub>3</sub>–CH<sub>2</sub>–CH<sub>2</sub>–OH  (b) CH<sub>3</sub>–CHO",
          "Give scientific reasons: Carbon forms a large number of compounds.",
          "Give scientific reasons: Diamond is a very hard substance but graphite is soft and slippery.",
          "Give scientific reasons: Carbon compounds are poor conductors of electricity.",
          "Give scientific reasons: Ethanol is called denatured alcohol when methanol is mixed in it.",
          "Write the balanced equation for the combustion of methane. State whether the reaction is exothermic or endothermic.",
          "What is the substitution reaction? Write the reaction of methane with chlorine in sunlight.",
          "Write the balanced chemical equation for the reaction of ethanol with sodium metal. Name the gas liberated.",
          "How can ethanoic acid be distinguished from ethanol using a chemical test?"]: P.Q(q)
P.Q("Complete the following table of the homologous series of alkanes.", keep=True)
P.table([("Name", "Molecular formula", "Number of carbon atoms"), ("Methane", "CH<sub>4</sub>", "1"), ("Ethane", "______", "2"), ("______", "C<sub>3</sub>H<sub>8</sub>", "3"), ("Butane", "______", "______")], widths=[4.5, 6.0, 6.5])

P.section("SECTION D: THEORY & NUMERICALS (3 MARKS)")
for q in ["Explain the formation of a covalent bond in the methane molecule with the electron dot structure.",
          "Draw the structural formulae of the two isomers of butane and write their IUPAC names.",
          "Write the names, molecular formulae and structural formulae of the first three members of the alkene series.",
          "Explain the esterification reaction with a balanced equation and mention the use of esters.",
          "Explain the oxidation of ethanol to ethanoic acid using alkaline potassium permanganate. Write the reaction.",
          "Explain the addition reaction with the example of ethene and hydrogen. State the condition and the product."]: P.Q(q)

P.section("SECTION E: LONG ANSWER (4 MARKS)")
for q in ["Explain the allotropes of carbon: diamond, graphite and fullerene, with their structure and any two uses of each.",
          "Explain the cleansing action of soap with the formation of micelles. Why does soap not work in hard water?",
          "What are polymers? Explain addition polymerisation with the example of polythene and write any two uses of plastics. Why is the use of plastic harmful to the environment?"]: P.Q(q)
done(P, "P1_Ch09_Carbon_Compounds", "Carbon Compounds")
