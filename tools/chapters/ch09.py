import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import tempfile
from qbank import Paper, ROOT
import figs
T = tempfile.mkdtemp()
figs.hub(f"{T}/hub1.png", "Factors disturbing\nsocial health", ["Mental stress", "(A) ______", "Chronic diseases", "(B) ______"], w=7.2, h=3.2)
figs.hub(f"{T}/hub2.png", "Stress\nmanagement", ["Laughter club", "(A) ______", "Music and\noutdoor games", "(B) ______", "Counselling and\npsychotherapy"], w=7.4, h=3.6, fs=9.5)

P = Paper("SCIENCE & TECHNOLOGY – II", "Social Health")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("Social health is the ability of a person to ______.", ["run fast", "establish relationships with other persons", "remember lessons", "earn money"])
P.Q("The Act enacted to curb cyber crimes in India is the ______.", ["IT Act, 2000", "Forest Act, 1980", "Wildlife Act, 1972", "Environment Act, 1986"])
P.Q("The first state in India to start a separate cyber crime unit is ______.", ["Gujarat", "Maharashtra", "Karnataka", "Kerala"])
P.Q("The misuse or illegal sale of the literature, software, photos, videos or music of others obtained from the internet is called ______.", ["hacking", "piracy", "selfiecide", "addiction"])
P.Q("A laughter club helps people to relieve ______.", ["hunger", "mental stress", "fever", "back pain"])
P.Q("Excessive alcohol consumption mainly affects the ______ system.", ["nervous", "skeletal", "excretory", "reproductive"])
P.Q("As per the IT Act, the punishment for committing a cyber crime is imprisonment up to ______ years.", ["1", "3", "5", "10"])
P.Q("Death caused by the risky act of taking selfies without being aware of the dangers is called ______.", ["selfiecide", "hacking", "piracy", "autism"])

P.section("SECTION B: THEORY (1 MARK)")
P.sub("Find the odd man out:")
P.Q("Tobacco, Alcohol, Gutkha, Yoga")
P.Q("Hacking, Piracy, Meditation, Fake account on Facebook")
P.Q("Photography, Cooking, Drawing, Tobacco chewing")
P.sub("Complete the analogy:")
P.Q("Laughter club : Stress relief :: Unified Movement against Tobacco : ______")
P.Q("Tobacco : Cancer of mouth and lungs :: Alcoholism : ______")
P.Q("Music : Changes the mindset :: Meditation : ______")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("The radiation of cell phones penetrates the bones of children less effectively than the bones of adults.")
P.Q("Opening a fake account on Facebook and displaying false information is a cyber crime.")
P.Q("Poisonous liquor is produced when the fermentation is performed in the right way.")
P.sub("Match the pairs:")
P.Q("Match the terms in Column A with their meanings in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Hacking", "a. Illegal sale of the software or music of others"), ("2. Piracy", "b. Obtaining and misusing confidential information from the internet"),
         ("3. Selfiecide", "c. Death due to taking selfies without awareness of the risks"), ("4. Salaam Mumbai Foundation", "d. Works for tobacco-free schools and empowering slum children")])
P.sub("Name the following:")
P.Q("The unit launched in the police department for investigating cyber crimes.")
P.Q("The movement started by 45 organizations like WHO and Tata Trust to control tobacco consumption.")
P.Q("Obtaining the confidential information of institutes and companies from the internet with the help of computer programs and misusing it.")
P.Q("The urge to continuously consume tobacco or alcoholic substances.")
P.sub("Observe the figure and answer:")
P.Q("Observe the following concept map.", keep=True); P.picture(f"{T}/hub1.png", 11.5)
P.parts(["(a) Write the factor A.", "(b) Write the factor B.", "(c) Which factor is related with the ignorance towards persons suffering from AIDS, T.B. and leprosy?"])

P.section("SECTION C: THEORY & NUMERICALS (2 MARKS)")
for q in ["Define social health.",
          "Write any two factors which affect social health.",
          "Why do children face the problems of loneliness and mental stress nowadays?",
          "Why do adolescents get addicted to substances like tobacco and alcohol?",
          "Why does poisonous liquor cause many deaths at a time?",
          "Write any two effects of alcoholism.",
          "What is cyber crime? Give any two examples.",
          "What is hacking? What is piracy?",
          "Write the provisions of the IT Act, 2000.",
          "Give reasons: Banks advise customers not to disclose their PIN, Aadhar or card numbers to anyone.",
          "Write any two physical problems caused by the excessive use of cell phones.",
          "What is selfiecide? Why does it occur?",
          "Write any two ways to manage stress.",
          "What is a laughter club?"]: P.Q(q)
P.Q("Complete the concept map of stress management by writing A and B.", keep=True); P.picture(f"{T}/hub2.png", 12.0)

P.section("SECTION D: THEORY & NUMERICALS (3 MARKS)")
for q in ["Explain the factors that affect social health.",
          "Explain how the excessive use of modern technology and communication media endangers social health.",
          "Explain any three types of cyber crimes.",
          "Explain how gender inequality leads to stress in girls.",
          "Explain any three ways to minimize stress.",
          "Explain the importance of good communication with others.",
          "Write about the Unified Movement against Tobacco and the Salaam Mumbai Foundation.",
          "What will you do if the child of your neighbour is addicted to tobacco chewing? Why?",
          "What will you do if your friend has developed the hobby of snapping selfies? Why?",
          "What will you do if your brother studying in XII has developed stress? Why?"]: P.Q(q)

P.section("SECTION E: LONG ANSWER (4 MARKS)")
for q in ["What are the factors disturbing social health? Explain with examples.",
          "Explain addiction, its causes and its effects on a person.",
          "Explain the problems caused by cyber crimes and the measures taken by the government against them.",
          "Explain the various ways to minimize stress.",
          "What type of changes occur in a home having a chronically ill old person? How will you help to maintain a good atmosphere?",
          "Write three examples each of: (a) hobbies to reduce stress  (b) diseases endangering social health  (c) physical problems arising due to the excessive use of mobile phones."]: P.Q(q)
print(P.save(os.path.join(ROOT, "Ch09_Social_Health", "Ch09_Social_Health_Question_Bank.docx"), "Social Health – Question Bank"))
