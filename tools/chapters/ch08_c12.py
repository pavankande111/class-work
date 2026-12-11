from c12 import *
f, ax = plt.subplots(figsize=(6.4, 3.2), dpi=200); ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(-1.2, 19.2); ax.set_ylim(-4.2, 7.8)
def cell(c, r, col):
    ax.add_patch(Rectangle((c, 7 - r), 1, 1, fc=col, ec="white", lw=0.8))
for r in range(1, 8):
    for c in range(1, 19):
        if r == 1 and c not in (1, 18): continue
        if r in (2, 3) and 3 <= c <= 12: continue
        if 3 <= c <= 12 and r >= 4: col = "#9DC3E6"
        elif c <= 2: col = "#E2EFDA"
        else: col = "#FFE699" if c >= 13 else "#E2EFDA"
        if c == 18: col = "#FFE699"
        cell(c - 1, r, col)
for i in range(14):
    cell(2 + i, 9, "#F4B183"); cell(2 + i, 10, "#A9D18E")
ax.text(-0.9, 2.0, "", fontsize=8)
for c in range(1, 19): ax.text(c - 0.5, 7.9 - 0 + 0.0, str(c), fontsize=5.5, ha="center", va="bottom") if False else None
for r in range(1, 8): ax.text(-0.35, 7.5 - r + 0.0, str(r), fontsize=6.5, ha="center", va="center")
ax.text(7.5, 4.1 - 2.0 + 0.0, "", fontsize=1)
label(ax, (7.5, 1.5 + 1.0), "A", fs=15); label(ax, (8.5, -1.5), "B", fs=12); label(ax, (8.5, -2.5), "C", fs=12)
ax.text(9, 0.2 + 0.0, "", fontsize=1)
f1 = save(f, "ptable")
P = new("Transition and Inner Transition Elements")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("The general outer electronic configuration of the d-block elements is ______.", ["ns<sup>1–2</sup>", "(n–1)d<sup>1–10</sup> ns<sup>0–2</sup>", "ns<sup>2</sup> np<sup>1–6</sup>", "(n–2)f<sup>1–14</sup> (n–1)d<sup>0–1</sup> ns<sup>2</sup>"])
P.Q("The electronic configuration of Cr (Z = 24) is ______.", ["[Ar] 3d<sup>4</sup> 4s<sup>2</sup>", "[Ar] 3d<sup>5</sup> 4s<sup>1</sup>", "[Ar] 3d<sup>6</sup> 4s<sup>0</sup>", "[Ar] 3d<sup>3</sup> 4s<sup>2</sup>"])
P.Q("The highest oxidation state shown by manganese is ______.", ["+5", "+6", "+7", "+4"])
P.Q("Which of the following ions is colourless?", ["Cu<sup>2+</sup>", "Ti<sup>4+</sup>", "Fe<sup>3+</sup>", "Ni<sup>2+</sup>"])
P.Q("The magnetic moment (spin only) of Fe<sup>3+</sup> (3d<sup>5</sup>) is ______ BM.", ["2.83", "3.87", "4.90", "5.92"])
P.Q("The lanthanoid contraction is due to the poor shielding by ______ electrons.", ["s", "p", "d", "f"])
P.Q("In acidic medium, KMnO<sub>4</sub> is reduced to ______.", ["MnO<sub>2</sub>", "Mn<sup>2+</sup>", "MnO<sub>4</sub><sup>2–</sup>", "Mn<sub>2</sub>O<sub>3</sub>"])
P.Q("The common oxidation state of the lanthanoids is ______.", ["+2", "+3", "+4", "+5"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The d-block elements show variable oxidation states because the ______ and ______ electrons have similar energies.")
P.Q("The alloy of copper and zinc is called ______.")
P.Q("The elements from Ce to Lu and from Th to Lr are collectively called ______ elements.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Zinc is a transition element.")
P.Q("Transition metals and their compounds are often good catalysts.")
P.Q("All actinoids are radioactive.")
P.sub("Match the pairs:")
P.Q("Match the catalysts in Column A with the processes in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Finely divided iron", "a. Contact process"), ("2. V<sub>2</sub>O<sub>5</sub>", "b. Haber process"), ("3. Nickel", "c. Hydrogenation of oils"), ("4. TiCl<sub>4</sub> + Al(C<sub>2</sub>H<sub>5</sub>)<sub>3</sub>", "d. Ziegler–Natta polymerisation of ethene")])
P.sub("Name the following:")
P.Q("The transition metal that is liquid at room temperature.")
P.Q("The alloy of iron and lanthanoid metals used in making flints (lighters).")
P.sub("Observe the figure and answer:")
P.Q("The figure shows a block diagram of the periodic table. The regions A, B and C are shaded.", keep=True); P.picture(f1, 11.0)
P.parts(["(a) Name the block A.", "(b) Name the series B and C."])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["What are transition elements? Why is zinc not considered a transition element?",
          "Write the electronic configurations of Cu (Z = 29) and Fe<sup>2+</sup> (Z = 26).",
          "Why do transition metal ions form coloured compounds?",
          "What is the lanthanoid contraction? State one consequence.",
          "Why do transition metals form alloys easily?",
          "Calculate the spin-only magnetic moment of Mn<sup>2+</sup> (Z = 25).",
          "Write the uses of two actinoids.",
          "State the reasons for the high enthalpy of atomisation of the transition metals.",
          "Write the reaction of K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub> with FeSO<sub>4</sub> in acidic medium."]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Explain the variable oxidation states of the first-row transition elements.",
          "Explain the catalytic properties of transition metals with examples.",
          "Explain the preparation of potassium dichromate from chromite ore.",
          "Explain the preparation of potassium permanganate from pyrolusite.",
          "Compare the lanthanoids and the actinoids on the basis of oxidation states, magnetic and radioactive properties.",
          "Explain why Cu<sup>2+</sup> compounds are coloured while Zn<sup>2+</sup> compounds are colourless.",
          "Explain the trend in the atomic radii of the first-row transition elements."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Explain the oxidising properties of KMnO<sub>4</sub> in acidic, neutral and alkaline media with the reactions.",
          "Explain the interconversion of chromate and dichromate ions with the effect of pH.",
          "Explain the general characteristics of the d-block elements: metallic character, melting points, ionisation enthalpy and magnetic behaviour.",
          "Write the uses of KMnO<sub>4</sub> and K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub>."]: P.Q(q)
done(P, "C12_Ch08_Transition_and_Inner_Transition_Elements", "Transition and Inner Transition Elements")
