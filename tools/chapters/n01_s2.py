"""Gurukul NOTES – Std 10 Science & Technology Part 2, Ch 1 Heredity and Evolution (Board + CET/NEET/JEE foundation)."""
import os, sys, tempfile, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import n01_s2_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}
# numeric checks used in the notes
assert abs(0.5 ** (11460 / 5730) - 0.25) < 1e-12            # C-14: two half-lives -> 1/4 left
q = math.sqrt(0.16); p = 1 - q; assert abs(q - 0.4) < 1e-12 and abs(2 * p * q - 0.48) < 1e-12 and abs(p * p + 2 * p * q + q * q - 1) < 1e-12

N = Notes("SCIENCE & TECHNOLOGY – II", "Ch1", class_label="10")
N.title("Chapter 1 : Heredity and Evolution", "Complete notes for SSC Board  •  with CET / NEET / JEE foundation points")
N.box("key", "Chapter at a glance", ["Heredity and hereditary changes", "Central Dogma – transcription, translation, translocation; mutation",
      "Evolution and its evidences (6 types)", "Darwin’s theory of natural selection  •  Lamarckism", "Speciation  •  Human evolution"])

# ---------------- 1 ----------------
N.h1("1. Heredity and Hereditary Changes")
N.box("def", "Definitions", ["<b>Heredity:</b> transfer of biological (physical and mental) characters from one generation to the next through <b>genes</b>.",
      "<b>Gene:</b> a segment of DNA on a chromosome that carries the information for one character (codes for a protein).",
      "<b>Genetics:</b> branch of biology that studies heredity and variation.",
      "<b>Variation:</b> differences among individuals of the same species; raw material for evolution."])
N.h2("History of genetics (important scientists)")
N.table([["Year", "Scientist(s)", "Contribution"],
         ["—", "Gregor Johann Mendel", "Pioneer (father) of modern genetics; laws of inheritance using pea plant"],
         ["1901", "Hugo de Vries", "Mutation theory – explained sudden changes"],
         ["1902", "Walter Sutton", "Observed paired chromosomes in grasshopper cells; genes are carried on chromosomes"],
         ["1944", "Oswald Avery, Maclyn McCarty, Colin MacLeod", "Proved DNA is the genetic material in all organisms (except some viruses)"],
         ["1961", "François Jacob & Jacques Monod", "Model of protein synthesis in bacteria; led to recombinant DNA technology"],
         ["1968", "Dr Har Gobind Khorana", "Nobel Prize for work on triplet codons for 20 amino acids"]], widths=[1.6, 5.4, 10.0])
N.shade_header()
N.h2("Uses of the science of heredity")
N.bullets(["Diagnosis, treatment and prevention of hereditary disorders.", "Production of hybrid varieties of plants and animals.",
           "Industrial processes in which microbes are used.", "Recombinant DNA technology / genetic engineering."])
N.box("exam", "NEET / CET corner", ["Some viruses (e.g. TMV, HIV, influenza) have <b>RNA</b> as the genetic material.",
      "Mendel’s work was rediscovered later by de Vries, Correns and von Tschermak.",
      "Hugo de Vries proposed mutation theory from work on evening primrose (<i>Oenothera lamarckiana</i>)."])

# ---------------- 2 ----------------
N.h1("2. Central Dogma: Transcription, Translation and Translocation")
N.para("Information for making proteins is stored in DNA. DNA makes proteins <b>through RNA</b>. This one-way flow of information "
       "DNA → RNA → Protein is called the <b>Central Dogma</b>.", after=3, keep=True)
N.figure(fig["dogma"], 14.5, "Central Dogma of molecular biology")
N.h2("(a) Transcription (DNA → mRNA)")
N.bullets(["mRNA is formed in the <b>nucleus</b> as per the sequence of nucleotides on DNA.",
           "Only <b>one</b> of the two DNA strands (template strand) is used.",
           "mRNA is <b>complementary</b> to the template strand; RNA has <b>uracil (U)</b> in place of thymine (T).",
           "Enzyme: <b>RNA polymerase</b>. Base pairing: A–U, T–A, G–C, C–G."])
N.figure(fig["transcription"], 15.5, "Transcription of a short gene and the triplet codons of the mRNA")
N.h2("(b) Genetic code and triplet codon")
N.bullets(["The code for one amino acid is a group of <b>three nucleotides</b> on mRNA = <b>triplet codon</b>.",
           "Each mRNA has thousands of triplet codons.",
           "Dr Har Gobind Khorana contributed to the discovery of triplet codons for 20 amino acids (Nobel Prize, 1968, with two other scientists)."])
N.h2("(c) Translation (mRNA → protein)")
N.bullets(["mRNA comes out of the nucleus into the cytoplasm and attaches to a <b>ribosome</b>.",
           "<b>tRNA</b> brings amino acids. Each tRNA has an <b>anticodon</b> complementary to a codon on mRNA.",
           "Amino acids are joined by <b>peptide bonds</b> with the help of <b>rRNA</b>."])
N.h2("(d) Translocation")
N.bullets(["The ribosome moves along mRNA from one end to the other by a distance of <b>one triplet codon</b> at a time.",
           "Many polypeptide chains together form complex proteins, which control body functions and appearance."])
N.figure(fig["translation"], 13.5, "Translation and translocation on a ribosome (codon–anticodon pairing)")
N.h2("DNA vs RNA")
N.table([["Point", "DNA", "RNA"], ["Full form", "Deoxyribonucleic acid", "Ribonucleic acid"], ["Strands", "Double stranded (double helix)", "Usually single stranded"],
         ["Sugar", "Deoxyribose", "Ribose"], ["Bases", "A, G, C, <b>T</b>", "A, G, C, <b>U</b>"], ["Location", "Mainly nucleus (also mitochondria, chloroplast)", "Nucleus and cytoplasm"],
         ["Function", "Stores hereditary information", "Protein synthesis"]], widths=[3.0, 7.0, 7.0])
N.shade_header()
N.table([["Type of RNA", "Function"], ["mRNA (messenger)", "Carries coded message (codons) from DNA to ribosome"],
         ["tRNA (transfer)", "Brings specific amino acid; has anticodon"], ["rRNA (ribosomal)", "Part of ribosome; helps form peptide bonds"]], widths=[5.0, 12.0])
N.shade_header()
N.box("exam", "NEET / CET / JEE corner – Genetic code", ["Total codons = 4<sup>3</sup> = <b>64</b>; 61 code for amino acids, <b>3 stop codons: UAA, UAG, UGA</b>.",
      "<b>AUG</b> = start (initiation) codon; codes for methionine.",
      "Code is triplet, universal, non-overlapping, comma-less and <b>degenerate</b> (one amino acid can have more than one codon).",
      "Khorana shared the 1968 Nobel Prize with <b>M. W. Nirenberg</b> and <b>R. W. Holley</b>.",
      "Jacob & Monod (1961) – <b>lac operon</b> in <i>E. coli</i>.  Beadle & Tatum – one gene–one enzyme hypothesis (<i>Neurospora</i>).",
      "Reverse transcription (RNA → DNA) by reverse transcriptase occurs in retroviruses such as HIV."])

# ---------------- 3 ----------------
N.h1("3. Mutation")
N.box("def", "Definition", "<b>Mutation</b> is a sudden, heritable change in a gene, e.g. a change in a nucleotide (or its position) in DNA. Some mutations are minor, some cause disorders.")
N.figure(fig["mutation"], 14.5, "Point mutation causing sickle cell anaemia")
N.bullets(["Most genes pass to the next generation unchanged; that is why offspring resemble parents.",
           "A sudden change in a gene (mutation) produces new characters → source of <b>variation</b> for evolution.",
           "Example: <b>sickle cell anaemia</b> – one base change (GAG → GTG) replaces glutamic acid by valine in haemoglobin."])
N.box("exam", "NEET corner", ["<b>Point mutation</b>: change in a single base pair (e.g. sickle cell anaemia).",
      "<b>Frameshift mutation</b>: insertion or deletion of a base shifts the reading frame.",
      "<b>Mutagens</b>: agents causing mutation – UV rays, X-rays, certain chemicals."])

# ---------------- 4 ----------------
N.h1("4. Evolution")
N.box("def", "Definition", "<b>Evolution</b> is the gradual change occurring in living organisms over a long duration. Formation of new species due to changes in specific characters over several generations, as a response to natural selection, is evolution.")
N.bullets(["About 3.5 billion years ago life was non-existent on the Earth.",
           "<b>Theory of gradual development:</b> first living material (protoplasm) formed in the ocean → unicellular organisms → multicellular, more complex organisms.",
           "These changes were slow and gradual, taking at most about 300 crore years; changes were all-round and multi-dimensional.",
           "Today crores of species exist, from bacteria to the banyan tree, from the equator to the poles."])
N.box("exam", "NEET corner", ["Oparin–Haldane: life arose from simple inorganic molecules (chemical evolution).",
      "Miller–Urey experiment (1953) produced amino acids from CH<sub>4</sub>, NH<sub>3</sub>, H<sub>2</sub> and water vapour using electric sparks."])

# ---------------- 5 ----------------
N.h1("5. Evidences of Evolution")
N.box("remember", "Mnemonic – “MAP VEC”", "<b>M</b>orphological, <b>A</b>natomical, <b>P</b>alaeontological, <b>V</b>estigial organs, <b>E</b>mbryological, <b>C</b>onnecting links")
N.h2("(1) Morphological evidence")
N.bullets(["Similarities in external features: mouth, eyes, nostrils, ear pinnae and hair in mammals.",
           "Similar shape of leaves and venation in plants of one group.", "Such similarities show a common ancestry."])
N.h2("(2) Anatomical evidence – homologous organs")
N.para("Organs that have the <b>same basic structure and origin</b> but <b>different functions</b> are <b>homologous organs</b>, "
       "e.g. human hand, bat wing (patagium), whale flipper and ox foreleg. They show that these animals had a common ancestor.", after=3, keep=True)
N.figure(fig["limbs"], 14.5, "Homologous forelimbs – same bone plan, different functions")
N.table([["Homologous organs", "Analogous organs"], ["Same structure and origin", "Different structure and origin"], ["Different functions", "Same function"],
         ["e.g. human hand, bat wing, whale flipper", "e.g. wings of butterfly and bird"], ["Show <b>divergent</b> evolution", "Show <b>convergent</b> evolution"]], widths=[8.5, 8.5])
N.shade_header()
N.h2("(3) Vestigial organs")
N.para("Organs which are <b>non-functional (degenerate)</b> in one organism but functional in others are <b>vestigial organs</b>.", after=3, keep=True)
N.table([["Vestigial organ in human", "Functional in"], ["Appendix (vermiform appendix)", "Ruminants / herbivores – digestion of cellulose"],
         ["Ear muscles", "Monkeys, dogs – moving the ear pinna"], ["Coccyx (tail bone)", "Tailed animals – tail"],
         ["Wisdom teeth", "Ancestors who ate raw food"], ["Body hair", "Mammals – keeping body warm"]], widths=[7.0, 10.0])
N.shade_header()
N.h2("(4) Palaeontological evidence – fossils")
N.bullets(["<b>Fossils</b>: remains or impressions of dead organisms preserved in rocks.",
           "Age of fossils is found by <b>carbon dating</b>: the ratio of <sup>14</sup>C to <sup>12</sup>C in the fossil is compared with that in living organisms.",
           "Carbon dating was developed by <b>Willard Libby</b> (Nobel Prize, 1960).",
           "Simpler organisms are found in deeper (older) layers; complex ones in upper (newer) layers."])
N.figure(fig["strata"], 13.5, "Rock strata and fossils (deeper = older)")
N.box("exam", "CET / NEET / JEE corner – Carbon dating", ["Half-life of <sup>14</sup>C ≈ <b>5730 years</b>. After 2 half-lives (11,460 years) only 1/4 of original <sup>14</sup>C remains.",
      "<i>Archaeopteryx</i> – fossil link between <b>reptiles and birds</b> (teeth, tail, claws + feathers, wings)."])
N.h2("(5) Connecting links")
N.para("Organisms showing characters of <b>two different groups</b> are called <b>connecting links</b>. They show that one group evolved from the other.", after=3, keep=True)
N.figure(fig["links"], 13.0, "Connecting links")
N.h2("(6) Embryological evidence")
N.bullets(["Early embryos of fish, salamander, tortoise, chicken, pig, cow, rabbit and human look very similar.",
           "Differences appear only in later stages → common ancestry.",
           "NEET: early embryos of all vertebrates show <b>gill slits</b>; Haeckel’s idea – “ontogeny repeats phylogeny”."])

# ---------------- 6 ----------------
N.h1("6. Darwin’s Theory of Natural Selection")
N.para("Charles Robert Darwin (1809–1882) proposed the theory of <b>natural selection</b> in his book <i>“On the Origin of Species”</i> (textbook: ‘Origin of Species’).", after=3, keep=True)
N.figure(fig["darwin"], 14.0, "Steps of Darwin’s theory of natural selection")
N.numbered(["<b>Over-production:</b> all organisms reproduce in large numbers.",
            "<b>Struggle for existence:</b> food and space are limited, so organisms compete.",
            "<b>Variations:</b> no two individuals are exactly alike.",
            "<b>Survival of the fittest / natural selection:</b> individuals with useful variations survive; others perish.",
            "<b>Origin of new species:</b> useful variations are passed on and accumulate over generations, forming a new species."])
N.box("board", "Objections to Darwin’s theory", ["Natural selection is not the only factor of evolution.",
      "It does not explain useful and useless modifications.", "It does not explain slow and sudden (abrupt) changes."])

# ---------------- 7 ----------------
N.h1("7. Lamarckism")
N.para("Jean-Baptiste Lamarck (1744–1829) proposed the theory of <b>inheritance of acquired characters</b> (book <i>Philosophie Zoologique</i>).", after=3, keep=True)
N.figure(fig["lamarck"], 14.0, "Lamarck’s idea of use and disuse of organs")
N.bullets(["<b>Use and disuse of organs:</b> organs used more develop; organs not used degenerate.",
           "<b>Inheritance of acquired characters:</b> such changes were said to pass to the next generation."])
N.table([["Example", "Lamarck’s explanation"], ["Giraffe’s long neck", "Stretched neck to eat leaves of tall trees"],
         ["Strong shoulders of ironsmith", "Constant use of shoulder muscles"], ["Weak wings of ostrich and emu", "Disuse of wings"],
         ["Webbed feet of swan and duck", "Use of legs for swimming"], ["Legless snakes", "Disuse of legs while crawling into burrows"]], widths=[7.0, 10.0])
N.shade_header()
N.box("board", "Why was Lamarckism rejected?", ["Characters acquired during life are not passed on to offspring, e.g. an ironsmith’s children are not born with strong shoulders.",
      "NEET: August <b>Weismann</b> cut the tails of mice for 22 generations – tail-less mice were never born (germplasm theory)."])
N.table([["Darwinism", "Lamarckism"], ["Natural selection, survival of the fittest", "Use and disuse of organs"],
         ["Variations are inherited", "Acquired characters are inherited"], ["Environment selects the fit", "Environment creates the need"],
         ["Accepted (with modifications)", "Rejected"]], widths=[8.5, 8.5])
N.shade_header()

# ---------------- 8 ----------------
N.h1("8. Speciation")
N.box("def", "Definitions", ["<b>Species:</b> a group of organisms that can interbreed and produce <b>fertile offspring</b>.",
      "<b>Speciation:</b> formation of new species from an existing species."])
N.figure(fig["speciation"], 14.5, "Speciation by geographical and reproductive isolation")
N.bullets(["<b>Genetic variation:</b> mutations and recombination make individuals different.",
           "<b>Geographical isolation:</b> rivers, mountains, seas separate populations.",
           "<b>Reproductive isolation:</b> separated groups can no longer interbreed → new species."])
N.box("exam", "NEET corner", ["Allopatric speciation – due to geographical isolation; sympatric – in the same area.",
      "Hardy–Weinberg principle: p<sup>2</sup> + 2pq + q<sup>2</sup> = 1. If q<sup>2</sup> = 0.16, then q = 0.4, p = 0.6 and carriers 2pq = 0.48.",
      "Adaptive radiation – Darwin’s finches of the Galápagos islands."])

# ---------------- 9 ----------------
N.h1("9. Human Evolution")
N.figure(fig["human"], 15.5, "Human evolution (approximate years ago, as per textbook)")
N.bullets(["Last dinosaurs disappeared about <b>7 crore</b> years ago; monkey-like animals evolved from lemur-like ancestors.",
           "About <b>4 crore</b> years ago the tail disappeared; ape-like animals evolved. Some reached Asia → <b>gibbon</b> and <b>orang-utan</b>.",
           "In Africa, <b>gorilla</b> and <b>chimpanzee</b> evolved about 2.5 crore years ago.",
           "Erect posture and free hands developed about 2 crore years ago (change in pelvic girdle).",
           "First record of human-like animal: <b>Ramapithecus</b> (North India and East Africa).",
           "Ape of South Africa (<i>Australopithecus</i>) – about 40 lakh years ago.",
           "Genus <i>Homo</i> – <b>skilled human</b> about 20 lakh years ago; <b>erect man</b> about 15 lakh years ago; brain developed, fire discovered.",
           "<b>Neanderthal man</b> – first example of wise man (<i>Homo sapiens</i>). <b>Cro-Magnon man</b> – about 50,000 years ago.",
           "Agriculture ~10,000 years ago; writing ~5000 years ago; modern science ~400 years ago; industrial society ~200 years ago."])
N.box("exam", "NEET corner – brain capacity (NCERT XII)", ["<i>Homo habilis</i> 650–800 cc  •  <i>Homo erectus</i> ≈ 900 cc  •  Neanderthal ≈ 1400 cc.",
      "<i>Homo habilis</i> = first human-like being; probably did not eat meat. <i>Homo erectus</i> probably ate meat."])

# ---------------- can you tell ----------------
N.h1("10. ‘Can you tell?’ / ‘Use your brain power’ – Answers")
N.box("ex", "Can you tell? (Transcription section)", [
    "<b>Structure of DNA:</b> double helix (Watson and Crick model); two polynucleotide strands joined by hydrogen bonds between complementary bases A = T (2 H-bonds) and G ≡ C (3 H-bonds). Each nucleotide = deoxyribose sugar + phosphate + nitrogenous base.",
    "<b>Types of RNA:</b> mRNA (messenger – carries the code from DNA to ribosome), tRNA (transfer – brings amino acids; has the anticodon; clover-leaf shape), rRNA (ribosomal – part of ribosome). RNA is single-stranded, has ribose sugar and uracil instead of thymine.",
    "<b>Genetic disorders:</b> diseases caused by abnormalities (mutations) in genes or chromosomes and passed on to the next generation, e.g. sickle cell anaemia, haemophilia, colour blindness, thalassaemia, Down syndrome, Turner syndrome."])
N.box("ex", "Can you tell? (Vestigial organs section)", [
    "Organs of the body: brain, heart, lungs, stomach, intestine, kidneys, liver, eyes, ears, skin, etc.",
    "Not every organ is useful – some, like the appendix, coccyx, ear muscles, wisdom teeth and body hair in humans, are <b>vestigial</b> (non-functional) but are functional in other animals. This supports evolution."])

# ---------------- exercise ----------------
N.h1("Textbook Exercise – Answer Points")
N.h2("Q1. Complete the chart: Evidences of evolution")
N.table([["Evidence", "Example / key point"], ["Morphological evidence", "Similar external features – mouth, eyes, ears, hair in mammals"],
         ["Anatomical evidence", "Homologous bone plan: human hand, ox foreleg, bat patagium, whale flipper"],
         ["Vestigial organs", "Appendix, coccyx, ear muscles, wisdom teeth, body hair"],
         ["Palaeontological evidence", "Fossils; age found by carbon dating (C-14)"],
         ["Connecting links", "Peripatus, duck-billed platypus, lungfish"],
         ["Embryological evidence", "Early embryos of fish to man look alike"]], widths=[6.0, 11.0])
N.shade_header()
N.h2("Q2. Give reasons / justify")
N.bullets([
    "<b>(a) Human evolution began approximately 7 crore years ago.</b> The last dinosaurs disappeared about 7 crore years ago; after that, lemur-like animals gave rise to monkey-like animals, from which apes and finally humans evolved. Hence the beginning of human evolution is placed at about 7 crore years ago.",
    "<b>(b) Geographical and reproductive isolation lead to speciation.</b> Separated populations cannot interbreed; mutations and natural selection act separately on each group; over a long time the differences become so great that they can no longer produce fertile offspring → new species.",
    "<b>(c) Fossils are important for the study of evolution.</b> Fossils are direct proof of organisms that lived in the past; their age (by carbon dating) and rock layer show the sequence in which simple organisms gave rise to complex ones; e.g. Archaeopteryx links reptiles and birds.",
    "<b>(d) Embryology is an evidence of evolution among chordates.</b> Early embryos of fish, salamander, tortoise, chicken, pig, cow, rabbit and man are very similar; similarities decrease in later stages. This indicates a common origin of all these animals."], sym="▪")
N.h2("Q3. Fill in the blanks")
N.numbered(["Hugo de Vries proposed the theory of <b>mutation</b>.",
            "Beadle and Tatum showed that proteins are made through <b>genes</b>.",
            "The process of formation of mRNA from DNA is called <b>transcription</b>.",
            "Evolution means <b>gradual development</b>.",
            "The vestigial organ <b>appendix</b> is functional in ruminants (herbivores)."])
N.h2("Q4. Short notes")
N.bullets([
    "<b>Lamarckism:</b> Jean-Baptiste Lamarck (1744-1829) proposed use and disuse of organs and inheritance of acquired characters (e.g. long neck of giraffe, loss of limbs in snakes). Rejected because acquired characters (e.g. strong muscles of a wrestler, cut tails of rats) are not inherited.",
    "<b>Darwin’s theory of natural selection:</b> Charles Darwin (1809-1882), book ‘Origin of Species’. Overproduction → struggle for existence → variation → survival of the fittest (natural selection) → new species.",
    "<b>Embryology:</b> comparative study of embryonic stages; similar early embryos of vertebrates show common origin.",
    "<b>Evolution:</b> gradual change in living organisms over a very long period, leading to formation of new species from existing ones.",
    "<b>Connecting link:</b> organism showing characters of two groups, e.g. Peripatus (annelida–arthropoda), duck-billed platypus (reptiles–mammals), lungfish (fishes–amphibians)."], sym="▪")
N.h2("Q5. Heredity and mechanism of hereditary changes")
N.para("<b>Heredity</b> is the transfer of biological characters from parents to offspring through genes. Hereditary changes occur by (i) <b>mutation</b> – sudden change in the nucleotide sequence of a gene, which changes the mRNA codons and hence the amino acids in the protein (e.g. sickle cell anaemia); and (ii) recombination during sexual reproduction. The changed gene is copied in DNA replication and passed on through gametes.", after=4)
N.h2("Q6. Vestigial organs in humans and animals in which they are functional")
N.para("Appendix – ruminants/herbivores; coccyx (tail bone) – tailed animals; ear muscles – monkey, dog, cat; wisdom teeth – ancestors eating raw food; body hair – other mammals; nictitating membrane – birds, frogs.", after=4)
N.h2("Q7. Answer in detail (points)")
N.bullets([
    "<b>(a) Hereditary changes and evolution:</b> mutations produce variations; useful variations are selected by nature; they accumulate over generations; isolated populations become new species.",
    "<b>(b) How complex proteins are formed:</b> DNA → (transcription) mRNA → mRNA moves to cytoplasm → ribosome reads triplet codons → tRNA brings the matching amino acid (anticodon pairs with codon) → peptide bonds join amino acids → ribosome moves one codon at a time (translocation) → stop codon ends the chain → chain folds into a functional protein.",
    "<b>(c) Theory of evolution with proof:</b> state Darwin’s theory (natural selection) and give evidences – morphological, anatomical, vestigial organs, fossils, connecting links, embryology.",
    "<b>(d) Anatomical evidences:</b> homologous organs – same bone structure (humerus, radius–ulna, carpals, metacarpals, phalanges) in human hand, ox foreleg, bat wing and whale flipper → common ancestor.",
    "<b>(e) Fossils:</b> definition, formation in sedimentary rocks, deeper layers older, carbon dating (Willard Libby, Nobel Prize 1960), invertebrates → fishes → amphibia → reptiles → birds / mammals.",
    "<b>(f) Evolutionary history of modern man:</b> lemur-like ancestors → monkeys → apes (gibbon, orang-utan in Asia; gorilla, chimpanzee in Africa) → Ramapithecus → ape of South Africa → skilled man → erect man → Neanderthal man → Cro-Magnon man → modern man (Homo sapiens)."], sym="▪")
N.box("act", "Project", ["Prepare a presentation on human evolution using pictures of the stages (Section 9).",
      "Read the book ‘Pruthvivar Manus Uparach’ by Dr. Sureshchandra Nadkarni and summarise the stages of evolution of life on earth."])
N.box("exam", "CET / NEET quick facts", ["DNA → RNA → protein is the <b>Central Dogma</b>; reverse transcription (RNA → DNA) occurs in retroviruses like HIV.",
      "Start codon <b>AUG</b> (methionine); stop codons UAA, UAG, UGA. Codon is on mRNA, anticodon on tRNA.",
      "Homologous organs → divergent evolution; analogous organs → convergent evolution.",
      "Industrial melanism (peppered moth) is a classic example of natural selection."])

# ---------------- revision ----------------
N.h1("Quick Revision – One-line Answers")
N.table([["Question", "Answer"], ["Process of mRNA formation from DNA", "Transcription"], ["Sudden change in a gene", "Mutation"],
         ["Movement of ribosome by one codon", "Translocation"], ["Group of 3 nucleotides coding an amino acid", "Triplet codon"],
         ["Vestigial organ functional in ruminants", "Appendix"], ["Connecting link between annelida and arthropoda", "Peripatus"],
         ["Scientist who developed carbon dating", "Willard Libby"], ["Father of modern genetics", "Gregor Johann Mendel"],
         ["Scientists who showed proteins are made through genes", "George Beadle and Edward Tatum"], ["Book written by Darwin", "On the Origin of Species"]], widths=[10.5, 6.5])
N.shade_header()
N.box("board", "Board exam tips", ["Diagram-based questions: central dogma, homologous organs, connecting links and human evolution – practise labelling.",
      "‘Give reasons’ favourites: vestigial organs are evidence of evolution; Lamarckism was rejected; fossils help in study of evolution.",
      "Write <b>definition + example</b> for every term; for differences use a table with at least 3 points."])

N.h1("Practice MCQs (Board + CET / NEET)")
N.n = 0
N.mcqs([("Which base is present in RNA but not in DNA?", ["Adenine", "Thymine", "Uracil", "Guanine"], "c"),
        ("The anticodon is present on", ["mRNA", "tRNA", "rRNA", "DNA"], "b"),
        ("How many codons are stop codons?", ["1", "2", "3", "4"], "c"),
        ("The wing of a bat and the flipper of a whale are", ["analogous organs", "homologous organs", "vestigial organs", "connecting links"], "b"),
        ("Duck-billed platypus is a connecting link between", ["fish & amphibia", "reptiles & mammals", "reptiles & birds", "annelida & arthropoda"], "b"),
        ("Which of these is NOT a vestigial organ in humans?", ["Appendix", "Coccyx", "Ear muscles", "Liver"], "d"),
        ("Inheritance of acquired characters was proposed by", ["Darwin", "Lamarck", "Mendel", "de Vries"], "b"),
        ("Half-life of <sup>14</sup>C is about", ["573 years", "5730 years", "57,300 years", "1600 years"], "b"),
        ("Sickle cell anaemia is caused by replacement of glutamic acid by", ["valine", "lysine", "glycine", "alanine"], "a"),
        ("Which is the oldest era?", ["Cenozoic", "Mesozoic", "Palaeozoic", "Quaternary"], "c"),
        ("Peripatus is a connecting link between", ["annelida & arthropoda", "fish & amphibia", "reptiles & birds", "reptiles & mammals"], "a"),
        ("The process of mRNA formation from DNA is", ["translation", "transcription", "translocation", "replication"], "b"),
        ("Carbon dating method was developed by", ["Libby", "Khorana", "Sutton", "Darwin"], "a"),
        ("The book ‘Origin of Species’ was written by", ["Lamarck", "Mendel", "Darwin", "de Vries"], "c")])
N.answer_key()
N.coverage(["Heredity", "Gene", "Mendel", "Hugo de Vries", "Sutton", "Avery", "Jacob", "Monod", "Khorana", "Central Dogma", "transcription", "translation",
    "translocation", "codon", "anticodon", "mRNA", "tRNA", "rRNA", "uracil", "ribosome", "Mutation", "sickle cell", "Evolution", "Morphological", "Anatomical",
    "homologous", "analogous", "Vestigial", "appendix", "coccyx", "Fossils", "carbon dating", "Libby", "Connecting link", "Peripatus", "platypus", "Lungfish",
    "Embryolog", "Darwin", "natural selection", "Origin of Species", "Lamarck", "acquired characters", "Speciation", "isolation", "Ramapithecus",
    "Neanderthal", "Cro-Magnon", "Homo sapiens", "gibbon", "chimpanzee", "7 crore", "Beadle", "Tatum", "genetic disorders", "Nadkarni", "Archaeopteryx"])
out = os.path.join(ROOT, "NOTES", "S2_Ch01_Heredity_and_Evolution", "S2_Ch01_Heredity_and_Evolution_Notes.docx")
print(N.save(out, "Heredity and Evolution – Notes"))
