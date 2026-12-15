"""Gurukul NOTES – Std 10 Science & Technology Part 2, Ch 3 Life Processes in Living Organisms Part 2 (Reproduction)."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import n03_s2_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- checks ----------------
P = dict(F.POP)
assert P[1921] < P[1911] and all(P[y + 10] > P[y] for y in range(1921, 2011, 10))         # only fall: 1911 -> 1921
g = lambda a, b: (P[b] - P[a]) / P[a] * 100
assert round(g(2001, 2011), 1) == 17.7 and round(g(1991, 2001), 1) == 21.5
assert round(P[2011] / P[1951], 2) == 3.38 and round(P[2011] / P[1901], 2) == 5.08
assert round(P[2011] / 1e7, 1) == 121.1
assert 13 * (45 - 14) == 403                    # ~13 cycles a year x ~31 reproductive years ~ 400 ova (book: ~400)
assert 44 + 2 == 46 and 22 + 1 == 23           # 2n = 46, n = 23
assert 28 - 14 == 14                            # ovulation around day 14 of a 28-day cycle

N = Notes("SCIENCE & TECHNOLOGY – II", "Ch3", class_label="10")
N.title("Chapter 3 : Life Processes in Living Organisms Part – 2", "Reproduction  •  Complete notes for SSC Board with CET / NEET foundation points")
N.box("key", "Chapter at a glance", ["Reproduction – asexual (in unicellular and multicellular organisms) and sexual",
      "Sexual reproduction in plants – flower, pollination, double fertilisation, seed germination",
      "Human reproductive systems, gamete formation, fertilisation, sex determination, development, menstrual cycle",
      "Modern technology – IVF, surrogacy, sperm bank; twins  •  Reproductive health  •  Population explosion"])
N.box("remember", "Can you recall? – quick answers", ["Important life processes: nutrition, respiration, circulation, excretion, control and co-ordination, reproduction.",
      "Energy-producing life processes: nutrition, respiration (with circulation carrying food and O<sub>2</sub>).",
      "Types of cell division: <b>mitosis</b> (2 identical 2n cells; growth) and <b>meiosis</b> (4 haploid cells; gametes).",
      "Chromosomes carry genes; they are copied and distributed equally (mitosis) or halved (meiosis) in cell division."])

# ---------------- 1 ----------------
N.h1("1. Reproduction")
N.box("def", "Definition", "<b>Reproduction</b> is the formation of a new organism of the same species by an existing organism. It does not keep the individual alive, but it maintains the <b>continuity of the species</b>, and it is one of the reasons for evolution.")
N.box("ex", "Can you tell? – answers", ["<b>Maintenance of species:</b> producing new individuals so that the species does not become extinct.",
      "The new organism is <b>exactly similar</b> only in asexual reproduction; in sexual reproduction it is similar in some characters and different in others.",
      "Similarity is decided by the <b>genes (DNA)</b> received from the parent(s).",
      "Cell division is the basis of reproduction: mitosis in asexual reproduction, meiosis for gametes in sexual reproduction."])
N.table([["Asexual reproduction", "Sexual reproduction"], ["No gametes involved; occurs with somatic cells", "Occurs with the help of two gametes (germ cells)"],
         ["Uniparental – only one parent", "Biparental – male and female parents needed"], ["Only mitosis", "Meiosis (gametes) and mitosis (zygote → embryo)"],
         ["Offspring genetically identical to parent", "Offspring genetically different (recombination)"], ["Fast; no genetic variation (drawback)", "Slower; produces variation, helps adaptation"],
         ["Binary fission, multiple fission, budding, fragmentation, regeneration, vegetative propagation, spore formation",
          "In plants: pollination and double fertilisation; in animals: gamete formation, fertilisation (external or internal), development"]], widths=[8.5, 8.5])
N.shade_header()

# ---------------- 2 ----------------
N.h1("2. Asexual Reproduction")
N.para("Formation of a new organism by an organism of the same species <b>without the involvement of gametes</b>. It is uniparental, occurs by <b>mitotic</b> division, "
       "and the offspring are exact genetic copies. Advantage: fast. Drawback: absence of genetic recombination.", after=4)
N.h2("A. In unicellular organisms")
N.para("<b>1. Binary fission</b> – the parent cell divides into two similar daughter cells (by mitosis or amitosis). Seen in bacteria (prokaryotes), protists "
       "(Amoeba, Paramecium, Euglena) and even in cell organelles such as mitochondria and chloroplasts. It occurs in <b>favourable conditions</b> (plenty of food).", after=3)
N.figure(fig["fission"], 16.5, "Types of binary fission (Figs 3.2–3.4)")
N.table([["Type", "Example", "Plane of division"], ["Simple binary fission", "Amoeba", "Any plane (no fixed shape)"],
         ["Transverse binary fission", "Paramecium", "Across the long axis"], ["Longitudinal binary fission", "Euglena", "Along the long axis"]], widths=[5.5, 4.0, 7.5])
N.shade_header()
N.activity("Activity 1 – Paramecium in pond water", ["Collect stagnant pond water with aquatic plants in a conical flask; add some wheat grains and aquatic plants.",
           "Keep for 3–4 days so that the grains and plants decompose.", "On the fourth day early in the morning, put a drop on a slide, cover with a cover-slip and observe under the compound microscope.",
           "Many paramecia are seen performing (transverse) binary fission."])
N.para("<b>2. Multiple fission</b> – in Amoeba and similar protists in <b>adverse conditions</b> (lack of food). Amoeba stops forming pseudopodia, becomes rounded and forms a "
       "protective covering – it is now a <b>cyst</b>. Repeated nuclear divisions form many nuclei, then the cytoplasm divides → many <b>amoebulae</b>. When conditions become favourable the cyst bursts and amoebulae are released.", after=3)
N.figure(fig["multiple"], 16.0, "Multiple fission in Amoeba (Fig. 3.5)")
N.box("ex", "Use your brain power", ["Does the parent cell exist after fission? <b>No</b> – the parent cell divides completely into daughter cells, so the parent loses its identity (it does not die – there is no dead body)."])
N.para("<b>3. Budding (yeast)</b> – the yeast cell (unicellular fungus) divides its nucleus by mitosis. A small bulge (<b>bud</b>) appears on the surface; one daughter nucleus enters it. "
       "After growing, the bud separates and lives as a new yeast cell.", after=3)
N.figure(fig["yeast"], 15.0, "Budding in yeast (Fig. 3.6)")
N.activity("Activity 2 – budding in yeast", ["Mix 5 g active dry yeast and 10 g table sugar in 50 mL lukewarm water in a conical flask.",
           "Keep in a warm place for an hour, then observe a drop under the compound microscope – buds are seen on many parent cells."])
N.h2("B. In multicellular organisms")
N.bullets(["<b>1. Fragmentation:</b> the body breaks into many fragments and each fragment lives as a new organism, e.g. alga <b>Spirogyra</b> (when water and nutrients are plentiful, filaments grow fast and break), sponge <b>Sycon</b>.",
           "<b>2. Regeneration:</b> lost body parts are formed again. Wall lizard regenerates its tail (<b>limited regeneration</b>). <b>Planaria</b> breaks into two and each part regenerates the missing part → two Planaria."])
N.figure(fig["frag_regen"], 16.0, "Fragmentation and regeneration (Figs 3.7, 3.8)")
N.para("<b>3. Budding (Hydra):</b> under favourable conditions an outgrowth (bud) forms by repeated division of <b>regenerative cells</b> of the body wall. Its dermal layers and digestive cavity are continuous with the parent, which nourishes it. When able to live independently, it separates.", after=3)
N.figure(fig["hydra"], 8.0, "Budding in Hydra (Fig. 3.9)")
N.para("<b>4. Vegetative propagation:</b> reproduction with vegetative parts – root, stem, leaf, bud. Potato – ‘eyes’ on the tuber (stem); Bryophyllum – buds on the leaf margin; sugarcane and grasses – buds on nodes; sweet potato – roots.", after=3)
N.figure(fig["vegetative"], 16.0, "Vegetative propagation (Fig. 3.10)")
N.para("<b>5. Spore formation:</b> fungi like <b>Mucor</b> (bread mould) have a filamentous body (hyphae) with <b>sporangia</b>. When spores are formed, the sporangia burst and release them; spores germinate in moist, warm places to form a new colony.", after=3)
N.figure(fig["mucor"], 9.0, "Spore formation in Mucor on bread (Fig. 3.11)")

# ---------------- 3 ----------------
N.h1("3. Sexual Reproduction")
N.bullets(["Always occurs with two germ cells – <b>female gamete and male gamete</b>.",
           "<b>Gamete formation:</b> by meiosis – chromosome number is halved, so gametes are haploid (n).",
           "<b>Fertilisation:</b> haploid male + female gametes fuse → <b>diploid zygote (2n)</b> → mitosis → embryo → new individual.",
           "The offspring has recombined genes of both parents – similar to parents in some characters and different in others. This <b>genetic variation</b> helps organisms adjust to a changing environment and saves species from extinction."])
N.box("ex", "Let’s think – answers", ["If gametes were diploid, the zygote would be tetraploid (4n); chromosome number would double in every generation and the species could not be maintained.",
      "Without meiosis, haploid gametes could not form, so sexual reproduction (and variation) would be impossible; chromosome number would not stay constant."])
N.h2("A. Sexual reproduction in plants")
N.para("The <b>flower</b> is the structural unit of sexual reproduction. It has four whorls from outside to inside: <b>calyx</b> (sepals, green), <b>corolla</b> (petals, coloured), "
       "<b>androecium</b> (stamens – male) and <b>gynoecium</b> (carpels – female). Androecium and gynoecium are <b>essential whorls</b>; calyx and corolla are <b>accessory whorls</b> (protect inner whorls).", after=3)
N.figure(fig["flower"], 10.5, "Parts of a flower – L.S. (Fig. 3.12)")
N.bullets(["<b>Bisexual flower:</b> both androecium and gynoecium present, e.g. Hibiscus. <b>Unisexual flower:</b> only one present – male flower (androecium) or female flower (gynoecium), e.g. Papaya.",
           "<b>Pedicellate</b> flower has a stalk (pedicel); <b>sessile</b> flower has no stalk.",
           "Stamen = anther + filament. Carpel = ovary (at base) + hollow style + stigma (at tip). Ovary contains one or many <b>ovules</b>.",
           "In each ovule, an <b>embryo sac</b> forms by meiosis: it has a haploid <b>egg cell</b> and two haploid <b>polar nuclei</b> (also synergids and antipodals)."])
N.h2("Pollination")
N.bullets(["Transfer of pollen grains from anther to stigma is <b>pollination</b>. Agents: abiotic (wind, water) and biotic (insects, other animals).",
           "<b>Self-pollination:</b> within one flower or between two flowers of the same plant. <b>Cross-pollination:</b> between flowers on two plants of the same species.",
           "To develop high-yielding, resistant varieties, scientists do pollination with a <b>brush</b> (artificial pollination)."])
N.h2("Double fertilisation")
N.figure(fig["double_fert"], 10.0, "Double fertilisation in angiosperms (Fig. 3.14)")
N.numbered(["The stigma becomes sticky; a pollen grain falling on it germinates, forming a long <b>pollen tube</b> and <b>two male gametes</b>.",
            "The pollen tube carries the male gametes through the style to the embryo sac; its tip bursts and releases them.",
            "<b>First male gamete + egg cell → zygote</b> (fertilisation).",
            "<b>Second male gamete + two polar nuclei → endosperm</b> (food for the embryo).",
            "As two male gametes take part, it is called <b>double fertilisation</b>."])
N.para("After fertilisation, the <b>ovule develops into seed</b> and the <b>ovary into fruit</b>. Seeds germinate in favourable conditions; the zygote grows at the cost of food stored in the endosperm → plantlet (<b>seed germination</b>).", after=4)

# ---------------- 4 ----------------
N.h1("4. Sexual Reproduction in Human Beings")
N.box("ex", "Can you recall? – answers", ["Hormones controlling the reproductive system: <b>FSH and LH</b> (pituitary), <b>testosterone</b> (testes), <b>estrogen and progesterone</b> (ovaries).",
      "Changes at puberty are due to <b>testosterone</b> in boys and <b>estrogen</b> in girls (FSH, LH start them).",
      "Minimum age of marriage (18 girls, 21 boys) ensures physical and mental maturity, safe pregnancy, healthy children, education and population control."])
N.para("Men have <b>XY</b> and women <b>XX</b> sex chromosomes; the reproductive organs develop according to these. X is present in both, Y only in men.", after=3)
N.h2("Male reproductive system")
N.figure(fig["male"], 10.5, "Human male reproductive system (Fig. 3.16)")
N.bullets(["<b>Testes</b> lie in the <b>scrotum</b>, outside the abdominal cavity. They contain numerous <b>seminiferous tubules</b>; their germinal epithelium divides by <b>meiosis</b> to form sperms.",
           "Path of sperms: <b>rete testis → vasa efferentia → epididymis → vas deferens → ejaculatory duct → urinogenital duct (urethra)</b>. Sperms mature as they move.",
           "<b>Seminal vesicles</b> pour secretion into ejaculatory ducts; <b>prostate</b> and <b>Cowper’s glands</b> into the urinogenital duct. <b>Semen</b> = sperms + all these secretions; ejaculated through the penis.",
           "All organs are paired except urinogenital duct, prostate gland, penis and scrotum."])
N.box("remember", "Surprising facts", ["Each epididymis is about <b>6 m</b> long.  A sperm is about <b>60 micrometres</b> long, yet travels about <b>6.5 m</b> to pass out of the male system.",
      "Sperms need a lot of energy – <b>fructose</b> in semen provides it."])
N.h2("Female reproductive system")
N.figure(fig["female"], 12.0, "Human female reproductive system (Fig. 3.17)")
N.bullets(["All organs lie in the abdominal cavity: a pair of <b>ovaries</b>, a pair of <b>oviducts</b>, a single <b>uterus</b> and a <b>vagina</b>; also a pair of <b>Bartholin’s glands</b>.",
           "Every month an ovum is released into the abdominal cavity, alternately from each ovary.",
           "The free end of the oviduct is <b>funnel-like</b> with an opening; the oocyte enters it, and <b>cilia</b> on the inner surface push it towards the uterus."])
N.h2("Gamete formation, fertilisation and sex determination")
N.bullets(["Both sperm and ovum form by <b>meiosis</b>. Sperms are produced from puberty till death.",
           "A female foetus has <b>2–4 million</b> immature oocytes at birth. From puberty (10–17 years) to <b>menopause</b> (about 45–50 years) one ovum is released each month – only about <b>400</b> in a lifetime; the rest degenerate.",
           "<b>Menopause:</b> stoppage of functioning of the female reproductive system as hormone secretion stops or becomes irregular (45–50 years).",
           "<b>Fertilisation</b> (sperm + ovum → zygote) is <b>internal</b> in humans. Semen is ejaculated in the vagina; a few million sperms travel vagina → uterus → oviduct; <b>only one</b> fertilises the ovum in the oviduct.",
           "Oocytes released near menopause are 40–50 years old and may not complete meiosis properly → babies with abnormalities like <b>Down’s syndrome</b>.",
           "Meiosis of the sperm is completed before it leaves the male tract; meiosis of the oocyte completes <b>after ovulation, during fertilisation</b> in the oviduct."])
N.figure(fig["sexdet"], 11.0, "Sex determination in human beings (Fig. 3.19)")
N.para("Germ cells are diploid: <b>44 + XX</b> (female) or <b>44 + XY</b> (male). Gametes are haploid: sperms are of two types <b>(22 + X) or (22 + Y)</b>; ova of one type <b>(22 + X)</b>.", after=3)
N.box("board", "Always remember – who decides the sex of the child? (Exercise Q8)", ["The statement ‘gender of child is determined by the male partner’ is <b>TRUE</b>.",
      "The mother always gives an X chromosome. If the father’s sperm carries <b>X → girl (XX)</b>; if it carries <b>Y → boy (XY)</b>.",
      "So it is wrong to blame the mother for a girl child. We must stop <b>female foeticide</b>."])
N.h2("Development and birth")
N.bullets(["The zygote divides repeatedly by mitosis in the oviduct → embryo, which is pushed to the uterus and <b>implanted</b> there.",
           "The <b>placenta</b> forms to supply food (and O<sub>2</sub>) to the growing embryo. Development is complete in about <b>nine months</b> (about 36–40 weeks)."])
N.box("ex", "Can you tell? – answers", ["When foetal development is complete, the mother’s pituitary releases <b>oxytocin</b>.",
      "Under its effect the <b>uterus</b> (its smooth muscles) contracts strongly and birth (<b>parturition</b>) takes place."])

N.h2("Menstrual cycle")
N.para("Changes in the female reproductive system that begin at puberty and repeat every <b>28–30 days</b> are called the <b>menstrual cycle</b>. It is controlled by four hormones – <b>FSH, LH, estrogen and progesterone</b>.", after=3)
N.figure(fig["menstrual"], 14.0, "Menstrual cycle – hormones, ovary and uterus (Fig. 3.21)")
N.numbered(["Under <b>FSH</b>, one of the follicles in the ovary develops along with its oocyte; the developing follicle secretes <b>estrogen</b>.",
            "Estrogen makes the <b>endometrium</b> of the uterus develop (first cycle) or regenerate (later cycles).",
            "The fully grown follicle bursts under <b>LH</b> and releases the oocyte – <b>ovulation</b> (about day 14).",
            "The remaining tissue of the follicle forms the <b>corpus luteum</b>, which secretes <b>progesterone</b> (and estrogen). Endometrial glands become active – the uterus is ready for implantation.",
            "If the oocyte is not fertilised within <b>24 hours</b>, the corpus luteum becomes inactive → <b>corpus albicans</b>; estrogen and progesterone stop.",
            "Without these hormones the endometrium degenerates; its tissue and the unfertilised ovum are discharged through the vagina with bleeding for about <b>5 days</b> – <b>menstruation</b>.",
            "If an embryo is implanted, the cycle stops till parturition and the period of breast feeding."])
N.box("remember", "Health note", ["Menstruation is natural; it may cause pain, weakness (blood loss) and higher chance of infection – so rest and special personal hygiene are needed."])

# ---------------- 5 ----------------
N.h1("5. Reproduction and Modern Technology")
N.para("Causes of infertility – in women: irregular menstrual cycle, problems in oocyte production, blocked oviduct, problems in implantation; in men: absence of sperms, slow movement of sperms, abnormal sperms.", after=3)
N.figure(fig["ivf"], 16.5, "IVF and surrogacy (Figs 3.22, 3.23)")
N.bullets(["<b>In Vitro Fertilisation (IVF):</b> fertilisation is done in a test tube and the embryo is implanted in the woman’s uterus at the proper time. Used for low sperm count, blocked oviducts, etc. (‘test-tube baby’).",
           "<b>Surrogacy:</b> for women who cannot hold the embryo in the uterus. Her oocyte is fertilised in a test tube with her husband’s sperms and the embryo is implanted in the uterus of another woman with a normal uterus – the <b>surrogate mother</b>.",
           "<b>Sperm bank / semen bank:</b> like a blood bank. Semen of donors is collected after thorough physical and medical check-up and stored. The woman’s oocyte is fertilised by IVF using it; the donor’s name is kept <b>secret by law</b>."])
N.h2("Twins")
N.figure(fig["twins"], 15.0, "Monozygotic and dizygotic twins")
N.table([["Monozygotic (identical) twins", "Dizygotic (fraternal) twins"], ["From one zygote (1 ovum + 1 sperm)", "From two zygotes (2 ova + 2 sperms)"],
         ["Embryo cells separate into two groups within 8 days", "Two ova released together; two embryos implant separately"],
         ["Genetically exactly similar; look alike", "Genetically different"], ["Always the same sex", "Same or different sex"],
         ["Division after 8 days → <b>conjoined (Siamese) twins</b>", "–"]], widths=[8.5, 8.5])
N.shade_header()
N.box("exam", "Internet is my friend – more than two babies", ["Release of several ova at once (often due to fertility drugs/IVF with many embryos), splitting of an embryo, heredity and the mother’s age can lead to triplets, quadruplets, etc."])

# ---------------- 6 ----------------
N.h1("6. Reproductive Health")
N.bullets(["<b>Health</b> is a state of physical, mental and social well-being. There is lack of awareness about reproductive health because of social customs, traditions, illiteracy and shyness – especially towards women.",
           "Genitals must be kept clean, particularly during menstruation, to avoid infections. Men too must keep genitals clean."])
N.table([["Disease (bacterial)", "Symptoms"], ["Syphilis", "Chancre (patches) on body parts including genitals, rash, fever, inflammation of joints, alopecia (hair loss)"],
         ["Gonorrhoea", "Painful, burning urination; pus from penis/vagina; inflammation of urinary tract, anus, throat, eyes"]], widths=[4.0, 13.0])
N.shade_header()
N.box("ex", "Precautions for reproductive health (Exercise Q4 c)", ["Personal hygiene; clean genitals; sanitary pads changed regularly during menstruation.",
      "Avoid unsafe sexual contact and multiple partners; use protection.", "Marry at the legal age; regular medical check-ups; balanced diet; consult a doctor at any symptom.",
      "Awareness and sex education without shyness; avoid self-medication."])

N.h1("7. Population Explosion")
N.para("Excessive growth of population within a short duration is <b>population explosion</b>. It causes unemployment, decreasing per-capita income, increasing loans and stress on natural resources. The only solution is <b>population control</b> through <b>family planning</b>.", after=3)
N.figure(fig["population"], 13.0, "Population of India 1901–2011 (data from textbook)")
N.bullets(["From 1951 (35.8 crore) to 2011 (121.1 crore) the population became about <b>3.4 times</b>; from 1901 to 2011 about <b>5 times</b>.",
           "1911→1921 is the only decade with a fall. Growth 1991→2001 ≈ 21.5%; 2001→2011 ≈ 17.7%.",
           "<b>Family planning methods:</b> natural methods; barrier methods (condom, diaphragm); oral pills; intrauterine devices (Copper-T); surgical methods – <b>vasectomy</b> (men) and <b>tubectomy</b> (women); spacing between children; late marriage (legal age)."])

# ---------------- exercise ----------------
N.h1("Textbook Exercise – Answer Points")
N.h2("Q1. Complete the chart (asexual vs sexual)")
N.para("See the comparison table in Section 1: (1) Sexual reproduction occurs with the help of <b>gametes (germ cells)</b>; (2) asexual reproduction needs <b>only one parent</b>; "
       "(3) sexual reproduction involves <b>meiosis and mitosis</b>; (4) new individual of asexual reproduction is <b>genetically identical</b> to the parent; "
       "(5) sexual reproduction occurs by gamete formation and fertilisation – in plants by pollination and double fertilisation, in humans by internal fertilisation.", after=4)
N.h2("Q2. Fill in the blanks")
N.numbered(["In humans, sperm production occurs in the <b>testes</b>.", "In humans, the <b>Y</b> chromosome is responsible for maleness.",
            "In male and female reproductive systems, the <b>pituitary</b> gland is the same (it secretes FSH and LH for both). [Cowper’s gland of the male corresponds to Bartholin’s gland of the female.]",
            "Implantation of embryo occurs in the <b>uterus</b>.", "<b>Asexual</b> reproduction occurs without fusion of gametes.",
            "Body breaks into fragments, each living as a new individual – <b>fragmentation</b>.", "Pollen grains are formed by <b>meiotic</b> division in the locules of anthers."])
N.h2("Q3. Complete the paragraph")
N.para("Growth of follicles in the ovary occurs under the effect of <b>follicle stimulating hormone</b>. This follicle secretes estrogen. The <b>endometrium of uterus</b> grows/regenerates "
       "under the effect of estrogen. Under the effect of <b>luteinizing hormone</b>, the fully grown follicle bursts, ovulation occurs and the <b>corpus luteum</b> is formed from the remaining part. "
       "It secretes <b>progesterone</b> and <b>estrogen</b>. Under their effect, glands of the <b>endometrium of uterus</b> are activated and it becomes ready for implantation.", after=4)
N.h2("Q4–Q11. Answer points")
N.bullets(["<b>Q4 a.</b> Asexual reproduction in unicellular organisms: binary fission (simple – Amoeba; transverse – Paramecium; longitudinal – Euglena), multiple fission (Amoeba cyst), budding (yeast).",
           "<b>Q4 b.</b> IVF: fertilisation outside the body in a test tube; embryo implanted in uterus; for low sperm count, blocked oviducts.",
           "<b>Q4 c.</b> Precautions – see box in Section 6.  <b>Q4 d.</b> Menstrual cycle – definition, 4 hormones, 7 steps (Section 4).",
           "<b>Q5.</b> In sexual reproduction offspring get one set of chromosomes from each parent; recombination gives a new combination – e.g. a child may have the father’s eye colour and the mother’s hair; siblings differ from each other.",
           "<b>Q6.</b> Diagrams: male system, female system, flower L.S., menstrual cycle – practise the figures above.",
           "<b>Q7 a.</b> Male: testosterone (testes), FSH and LH (pituitary).  <b>b.</b> Ovary: estrogen and progesterone.  <b>c.</b> Monozygotic and dizygotic (conjoined is a kind of monozygotic).  <b>d.</b> Syphilis, gonorrhoea.  <b>e.</b> Family planning methods – Section 7.",
           "<b>Q8.</b> True – sex is decided by the X or Y sperm from the father (box in Section 4).",
           "<b>Q9.</b> Asexual reproduction in plants: vegetative propagation (potato eyes, Bryophyllum leaf buds, sugarcane nodes, sweet potato roots), fragmentation (Spirogyra), spore formation (Mucor), budding (yeast).",
           "<b>Q10.</b> IVF, surrogacy and sperm bank help childless couples with problems such as low sperm count, blocked oviducts, absence of sperms or problems of implantation – so they help human beings.",
           "<b>Q11.</b> Sexual reproduction in plants: flower whorls, pollination, pollen tube, double fertilisation, ovule → seed, ovary → fruit, seed germination."], sym="▪")
N.box("act", "Activity / Project", ["Plot a graph of present and decade-old population of Asian countries and conclude about demographic change.",
      "Prepare a road show to spread awareness against prenatal sex detection and gender bias (sex determination test is illegal)."])

N.h1("Quick Revision – One-line Answers")
N.table([["Question", "Answer"], ["Simple binary fission", "Amoeba"], ["Longitudinal binary fission", "Euglena"], ["Encysted Amoeba is called", "Cyst"],
         ["Budding (unicellular fungus)", "Yeast"], ["Fragmentation in alga", "Spirogyra"], ["Complete regeneration", "Planaria"], ["Buds on leaf margin", "Bryophyllum"],
         ["Spore formation in", "Mucor (bread mould)"], ["Essential whorls", "Androecium and gynoecium"], ["Second male gamete + 2 polar nuclei", "Endosperm"],
         ["Sugar in semen for energy", "Fructose"], ["Hormone causing ovulation", "LH"], ["Hormone secreted by corpus luteum", "Progesterone"],
         ["Hormone for uterine contraction at birth", "Oxytocin"], ["Chromosomes in a human ovum", "22 + X"]], widths=[10.5, 6.5])
N.shade_header()
N.box("board", "Board exam tips", ["Most asked diagrams: male system, female system, flower L.S., double fertilisation, menstrual cycle, binary fission types.",
      "‘Give reasons’ favourites: man decides sex of child; IVF / surrogacy help childless couples; dizygotic twins may differ in sex.",
      "Remember the duct sequence of sperms and the 4 hormones of the menstrual cycle in order."])
N.box("exam", "NEET / CET corner", ["Endosperm is <b>triploid (3n)</b>; zygote is 2n. Double fertilisation is a feature of angiosperms (discovered by Nawaschin).",
      "Embryo sac of angiosperm: <b>7-celled, 8-nucleate</b> (3 antipodals, 2 synergids, 1 egg, 1 central cell with 2 polar nuclei).",
      "Spermatogenesis in seminiferous tubules; Sertoli cells nourish sperms; Leydig cells secrete testosterone.",
      "hCG from the placenta maintains the corpus luteum during pregnancy (basis of pregnancy test).",
      "ZIFT, GIFT, ICSI are other assisted reproductive technologies (ART)."])

N.h1("Practice MCQs (Board + CET / NEET)")
N.n = 0
N.mcqs([("Transverse binary fission occurs in", ["Amoeba", "Paramecium", "Euglena", "Yeast"], "b"),
        ("Multiple fission occurs in Amoeba during", ["favourable conditions", "adverse conditions", "night", "budding"], "b"),
        ("Vegetative propagation by leaf buds is seen in", ["Potato", "Sugarcane", "Bryophyllum", "Mucor"], "c"),
        ("Fragmentation is seen in", ["Spirogyra", "Hydra", "Planaria", "Yeast"], "a"),
        ("The essential whorls of a flower are", ["calyx and corolla", "androecium and gynoecium", "calyx and androecium", "corolla and gynoecium"], "b"),
        ("Fusion of the second male gamete with polar nuclei forms", ["zygote", "endosperm", "embryo", "seed coat"], "b"),
        ("Papaya flowers are", ["bisexual", "unisexual", "sessile only", "without ovary"], "b"),
        ("Sperms are produced in", ["epididymis", "seminiferous tubules of testes", "prostate gland", "seminal vesicle"], "b"),
        ("Fertilisation in humans takes place in the", ["uterus", "ovary", "oviduct", "vagina"], "c"),
        ("Ovulation is caused by", ["FSH", "LH", "progesterone", "oxytocin"], "b"),
        ("Corpus luteum secretes mainly", ["FSH", "LH", "progesterone", "testosterone"], "c"),
        ("A child with 44 + XY chromosomes is formed when the ovum is fertilised by a sperm with", ["22 + X", "22 + Y", "23 + X", "44 + Y"], "b"),
        ("Twins that are always of the same sex are", ["dizygotic", "monozygotic", "fraternal", "none"], "b"),
        ("Syphilis and gonorrhoea are caused by", ["viruses", "bacteria", "fungi", "protozoa"], "b")])
N.answer_key()
N.coverage(["Reproduction", "Asexual", "Sexual", "Binary fission", "Amoeba", "Paramecium", "Euglena", "transverse", "longitudinal", "Multiple fission", "cyst", "amoebulae",
    "Budding", "yeast", "Hydra", "regenerative cells", "Fragmentation", "Spirogyra", "Sycon", "Regeneration", "Planaria", "wall lizard", "Vegetative propagation", "Bryophyllum",
    "potato", "sugarcane", "Spore formation", "Mucor", "sporangi", "gamete", "zygote", "calyx", "corolla", "androecium", "gynoecium", "essential whorls", "accessory whorls",
    "Hibiscus", "Papaya", "pedicel", "sessile", "stamen", "carpel", "ovule", "embryo sac", "polar nuclei", "pollination", "Self-pollination", "Cross-pollination", "pollen tube",
    "double fertilisation", "endosperm", "seed germination", "testes", "scrotum", "seminiferous", "rete testis", "epididymis", "vas deferens", "ejaculatory duct", "seminal vesicle",
    "prostate", "Cowper", "semen", "fructose", "ovaries", "oviduct", "uterus", "vagina", "Bartholin", "cilia", "menopause", "Down’s syndrome", "22 + X", "22 + Y", "44 + XX",
    "female foeticide", "implanted", "placenta", "oxytocin", "parturition", "menstrual cycle", "FSH", "LH", "estrogen", "progesterone", "ovulation", "corpus luteum",
    "corpus albicans", "menstruation", "IVF", "Surrogacy", "surrogate mother", "Sperm bank", "Monozygotic", "Dizygotic", "conjoined", "Siamese", "Syphilis", "Gonorrhoea",
    "alopecia", "Population explosion", "family planning", "1921"])
out = os.path.join(ROOT, "NOTES", "S2_Ch03_Life_Processes_Part2", "S2_Ch03_Life_Processes_Part2_Notes.docx")
print(N.save(out, "Life Processes in Living Organisms Part 2 – Notes"))
