from c11 import *
f, ax = plt.subplots(figsize=(3.9, 2.8), dpi=200)
t = np.linspace(0, 40, 200); ax.plot(t, 100 * 0.5 ** (t / 10), color="#1F4E79", lw=2)
ax.set_xlabel("Time (days)", fontsize=9); ax.set_ylabel("Mass of radioactive sample (g)", fontsize=9)
ax.set_xticks([0, 10, 20, 30, 40]); ax.set_yticks([0, 25, 50, 75, 100]); ax.tick_params(labelsize=8)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, ls=":", lw=0.6); f1 = save(f, "decay")

P = new("Nuclear Chemistry and Radioactivity")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("An alpha particle is identical to ______.", ["a helium nucleus", "an electron", "a proton", "a neutron"])
P.Q("Beta emission results in ______ in the atomic number.", ["a decrease by 2", "an increase by 1", "a decrease by 1", "no change"])
P.Q("Gamma rays are ______.", ["streams of electrons", "streams of He nuclei", "electromagnetic radiation", "streams of neutrons"])
P.Q("The SI unit of radioactivity is ______.", ["becquerel", "curie", "rad", "gray only"])
P.Q("Nuclei having the same mass number but different atomic numbers are called ______.", ["isotopes", "isobars", "isotones", "isomers"])
P.Q("The process in which a heavy nucleus splits into lighter nuclei is called ______.", ["nuclear fusion", "nuclear fission", "radioactive decay", "ionisation"])
P.Q("The half-life of a first-order radioactive decay is ______.", ["0.693/λ", "λ/0.693", "0.693 × λ", "1/λ"])
P.Q("______ is used as a moderator in a nuclear reactor.", ["Heavy water", "Cadmium rod", "Uranium", "Liquid sodium"])

P.section("SECTION B: 1 MARK QUESTIONS")
P.sub("Fill in the blanks:")
P.Q("The phenomenon of spontaneous emission of radiation from unstable nuclei is called ______.")
P.Q("Radioactivity was discovered by ______.")
P.Q("The energy of the Sun is produced by nuclear ______.")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("Alpha particles have greater penetrating power than gamma rays.")
P.Q("Radioactive decay is a first-order process.")
P.Q("Control rods in a nuclear reactor absorb neutrons.")
P.sub("Match the pairs:")
P.Q("Match the radiations in Column A with their nature in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. α-particle", "a. Electromagnetic radiation"), ("2. β-particle", "b. Helium nucleus"), ("3. γ-ray", "c. Fast-moving electron"), ("4. Neutron", "d. Neutral particle in the nucleus")])
P.sub("Name the following:")
P.Q("The time in which half of the radioactive nuclei in a sample decay.")
P.Q("The mass equivalent of the energy that binds the nucleons in a nucleus.")
P.sub("Observe the figure and answer:")
P.Q("The graph shows the decay of a radioactive sample of initial mass 100 g.", keep=True); P.picture(f1, 7.0)
P.parts(["(a) Find the half-life from the graph.", "(b) What mass remains after 30 days?"])

P.section("SECTION C: 2 MARKS QUESTIONS")
for q in ["Define half-life and write its relation with the decay constant.",
          "Distinguish between isotopes and isobars with one example each.",
          "Complete the nuclear reaction: <sub>92</sub><sup>238</sup>U → <sub>90</sub><sup>234</sup>Th + ______.",
          "Write the displacement laws for α and β emissions.",
          "What is the mass defect? Write the relation of the binding energy with it.",
          "Distinguish between nuclear fission and nuclear fusion (any two points).",
          "A sample has a half-life of 5 years. What fraction remains after 15 years?",
          "State any two uses of radioisotopes in medicine.",
          "What is the neutron-to-proton ratio? What is its importance for nuclear stability?"]: P.Q(q)

P.section("SECTION D: 3 MARKS QUESTIONS")
for q in ["Compare α, β and γ radiations on the basis of nature, charge and penetrating power.",
          "Explain the radioactive decay law and derive N = N<sub>0</sub>e<sup>–λt</sup>.",
          "The half-life of a radioisotope is 20 minutes. Calculate the decay constant. How much of 80 g remains after 60 minutes?",
          "Explain the nuclear fission chain reaction with the reaction of <sup>235</sup>U.",
          "Explain the working of a nuclear reactor, mentioning the fuel, moderator and control rods.",
          "Explain the radiocarbon dating technique.",
          "Calculate the binding energy per nucleon if the total binding energy of a nucleus with 4 nucleons is 28 MeV."]: P.Q(q)

P.section("SECTION E: 4 MARKS QUESTIONS")
for q in ["Explain the stability of a nucleus on the basis of the n/p ratio and magic numbers.",
          "Describe the uses of radioactivity in agriculture, industry and medicine.",
          "Explain the hazards of radiation and the safety measures to be taken while handling radioactive substances.",
          "A fossil wood contains 25% of the <sup>14</sup>C present in a fresh sample. If the half-life of <sup>14</sup>C is 5730 years, find the age of the fossil."]: P.Q(q)
done(P, "C11_Ch13_Nuclear_Chemistry_and_Radioactivity", "Nuclear Chemistry and Radioactivity")
