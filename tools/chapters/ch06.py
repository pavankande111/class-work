import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tempfile
from qbank import Paper, ROOT
import ch06_figs
T = tempfile.mkdtemp(); ch06_figs.symmetry(f"{T}/sym.png"); ch06_figs.coelom(f"{T}/coel.png")

P = Paper("SCIENCE & TECHNOLOGY – II", "Animal Classification")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The first scientist to classify animals was ______.", ["Linnaeus", "Aristotle", "John Ray", "Robert Whittaker"])
P.Q("<i>Amoeba</i> and <i>Paramecium</i> show ______ grade of organization.", ["cellular", "protoplasmic", "cell-tissue", "organ-system"])
P.Q("Animals showing radial symmetry in the adult stage belong to the phylum ______.", ["Annelida", "Mollusca", "Echinodermata", "Arthropoda"])
P.Q("All animals of the phylum ______ are diploblastic.", ["Cnidaria", "Annelida", "Arthropoda", "Mollusca"])
P.Q("Collar cells are present in the body of animals of the phylum ______.", ["Cnidaria", "Porifera", "Mollusca", "Hemichordata"])
P.Q("Jointed appendages and a chitinous exoskeleton are the characters of the phylum ______.", ["Annelida", "Mollusca", "Arthropoda", "Aschelminthes"])
P.Q("According to the course of evolution, the first true terrestrial animals are the ______.", ["amphibians", "reptiles", "birds", "mammals"])
P.Q("The presence of mammary glands is a typical character of the class ______.", ["Aves", "Reptilia", "Pisces", "Mammalia"])

P.section("SECTION B: THEORY (1 MARK)")
P.sub("Find the odd man out:")
P.Q("<i>Hydra</i>, Jellyfish, Sea anemone, <i>Planaria</i>")
P.Q("<i>Ascaris</i>, Filarial worm, <i>Loa loa</i>, Liver fluke")
P.Q("Frog, Toad, Salamander, Lizard")
P.sub("Complete the analogy:")
P.Q("Porifera : Cellular grade :: Cnidaria : ______")
P.Q("Cnidaria : Diploblastic :: Platyhelminthes : ______")
P.Q("Aves : Feathers :: Mammalia : ______")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The classification proposed by Aristotle is known as the natural system of classification.")
P.Q("In Hemichordata, the notochord is present in the proboscis region only.")
P.Q("Echinoderms are found only in fresh water.")
P.sub("Match the pairs:")
P.Q("Match the animals in Column A with their phyla in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Earthworm", "a. Hemichordata"), ("2. Octopus", "b. Echinodermata"), ("3. <i>Balanoglossus</i>", "c. Annelida"), ("4. Star fish", "d. Mollusca")])
P.sub("Name the following:")
P.Q("The long, rod-like supporting structure present on the dorsal side of chordate animals.")
P.Q("The special type of cells present in the body of sponges.")
P.Q("The cavity between the body wall and the internal organs.")
P.Q("The body divided into small, similar units, each unit being called a ______.")
P.sub("Observe the figure and answer:")
P.Q("Observe the following figures of animal bodies.", keep=True); P.picture(f"{T}/sym.png", 13.0)
P.parts(["(a) Name the type of body symmetry of A.", "(b) Name the type of body symmetry of B.", "(c) Name the type of body symmetry of C and give one example of an animal having it."])

P.section("SECTION C: THEORY & NUMERICALS (2 MARKS)")
for q in ["What is animal classification? Write any two benefits of it.",
          "Distinguish between chordates and non-chordates (any two points).",
          "Distinguish between radial symmetry and bilateral symmetry.",
          "Distinguish between diploblastic and triploblastic animals.",
          "What is a coelom? What are acoelomate animals? Give one example.",
          "Give scientific reasons: Though a tortoise lives on land as well as in water, it cannot be included in the class Amphibia.",
          "Give scientific reasons: Our body gets irritated if it comes in contact with a jellyfish.",
          "Give scientific reasons: All vertebrates are chordates but all chordates are not vertebrates.",
          "Give scientific reasons: <i>Balanoglossus</i> is a connecting link between non-chordates and chordates.",
          "Give scientific reasons: The body temperature of reptiles is not constant.",
          "Give scientific reasons: Sponges are called sedentary animals.",
          "Write any two characters of the phylum Echinodermata.",
          "Identify me: (a) I am diploblastic and acoelomate. To which phylum do I belong? (b) I live in your small intestine; I have a thread-like body with a pseudocoelom. To which phylum do I belong?"]: P.Q(q)
P.Q("Complete the following table.", keep=True)
P.table([("Phylum", "Body cavity", "Germ layers"), ("Cnidaria", "Acoelomate", "______"), ("Platyhelminthes", "______", "Triploblastic"), ("Aschelminthes", "______", "Triploblastic"), ("Annelida", "Eucoelomate", "______")], widths=[5, 6, 6])

P.section("SECTION D: THEORY & NUMERICALS (3 MARKS)")
for q in ["Write in brief about the progressive changes in animal classification.",
          "Explain the grades of organization in animals with one example of each.",
          "Explain the types of body symmetry with examples.",
          "Write any three characters of the phylum Porifera.",
          "Write four distinguishing characters of the phylum Echinodermata.",
          "Distinguish between a butterfly and a bat with the help of any three properties.",
          "Give the scientific classification of a shark up to the class."]: P.Q(q)
P.Q("Observe the following cross-sections of animal bodies and answer the questions.", keep=True); P.picture(f"{T}/coel.png", 13.0)
P.parts(["(a) Name the type of body cavity in A, B and C.", "(b) Write the name of one phylum having the body cavity type shown in C.", "(c) Which germ layers are present in all three bodies?"])
P.Q("Complete the following table of classes of subphylum Vertebrata.", keep=True)
P.table([("Class", "Characteristic", "Example"), ("Cyclostomata", "______", "<i>Petromyzon</i>"), ("Pisces", "Respiration with gills", "______"), ("Amphibia", "______", "Frog"),
         ("Reptilia", "Dry, scaly skin; claws on digits", "______"), ("Aves", "______", "Pigeon"), ("Mammalia", "Mammary glands", "______")], widths=[4, 8, 5])

P.section("SECTION E: LONG ANSWER (4 MARKS)")
for q in ["Explain the criteria used in the new system of animal classification.",
          "Write the characters of the phylum Arthropoda and give four examples.",
          "Write the characters of the phylum Mollusca and give examples.",
          "Write the characters of chordates. Explain the three subphyla of the phylum Chordata.",
          "Write any four characters each of any two classes of the subphylum Vertebrata.",
          "Distinguish between the phyla Platyhelminthes and Aschelminthes."]: P.Q(q)
print(P.save(os.path.join(ROOT, "Ch06_Animal_Classification", "Ch06_Animal_Classification_Question_Bank.docx"), "Animal Classification – Question Bank"))
