import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import tempfile
from qbank import Paper, ROOT
import figs
T = tempfile.mkdtemp()
figs.hub(f"{T}/types.png", "Types of\ndisasters", ["Geophysical", "(A) ______", "Man-made"], w=7.0, h=3.2)
figs.flow(f"{T}/auth.png", ["National Disaster\nManagement\nAuthority", "State Disaster\nManagement\nAuthority", "(A) ______", "Taluka Disaster\nManagement\nAuthority", "(B) ______"],
          ["", "", "", ""], w=9.6, fs=8.3, bw=2.0, gap=0.7)

P = Paper("SCIENCE & TECHNOLOGY – II", "Disaster Management")
P.section("SECTION A: MCQ (1 MARK)")
P.Q("Which of the following is a man-made disaster?", ["Earthquake", "Flood", "Terrorism", "Drought"])
P.Q("Which of the following is a biological disaster?", ["Volcano", "Cholera epidemic", "Tsunami", "Hail storm"])
P.Q("The chairman of the National Disaster Management Authority is the ______.", ["President", "Prime Minister", "Chief Minister", "Collector"])
P.Q("The chairman of the District Disaster Management Authority is the ______.", ["Sarpanch", "Tahsildar", "Collector", "Chief Minister"])
P.Q("The Disaster Management Act was passed in the year ______.", ["1994", "2005", "2009", "2014"])
P.Q("The helpline number of the fire fighting force is ______.", ["100", "101", "102", "108"])
P.Q("The maximum number of lives can be saved during the ______ phase of a disaster.", ["emergency", "transitional", "reconstruction", "recovery"])
P.Q("The Chernobyl disaster took place at a ______.", ["dam", "thermal power plant", "atomic energy plant", "chemical factory"])

P.section("SECTION B: THEORY (1 MARK)")
P.sub("Find the odd man out:")
P.Q("Earthquake, Volcano, Tsunami, Forest fire")
P.Q("Cyclone, Hail storm, Drought, Landslide")
P.Q("War, Terrorism, Bomb blast, Cholera")
P.sub("Complete the analogy:")
P.Q("Earthquake : Geological :: Cyclone : ______")
P.Q("Prime Minister : National disaster management authority :: Sarpanch : ______")
P.Q("Fire fighting force : 101 :: Ambulance : ______")
P.sub("Write whether the statement is True or False. Correct the false statement:")
P.Q("A disaster can be predicted accurately well in advance, so all precautions can always be taken.")
P.Q("Man-made disasters can be avoided.")
P.Q("The National Disaster Response Force was established as per the Disaster Management Act, 2005.")
P.sub("Match the pairs:")
P.Q("Match the phases in Column A with their features in Column B.", keep=True)
P.table([("Column A", "Column B"), ("1. Emergency phase", "a. Clearing of debris, restoring water supply and repairing roads"), ("2. Transitional phase", "b. Search and rescue, first aid and medical assistance"),
         ("3. Reconstruction phase", "c. A practice to check the preparedness for a disaster"), ("4. Mock drill", "d. Rebuilding houses, roads and restarting farming")], widths=[5, 12])
P.sub("Name the following:")
P.Q("The practice in which a virtual situation of a disaster is created to check the preparedness to face it.")
P.Q("The force established as per the Disaster Management Act, 2005, whose headquarter is in Delhi.")
P.Q("The primary help given to the victims of a disaster before actual medical treatment.")
P.Q("The arrangement made to prevent disasters, to face them or at least to achieve the ability to face them.")
P.sub("Observe the figure and answer:")
P.Q("Observe the following classification chart.", keep=True); P.picture(f"{T}/types.png", 11.0)
P.parts(["(a) Write the type of disaster A.", "(b) Write one example of a geophysical disaster.", "(c) Write one example of a man-made disaster."])

P.section("SECTION C: THEORY & NUMERICALS (2 MARKS)")
for q in ["How has the United Nations defined disaster? Which two words are important in this definition?",
          "Which are the two main types of disasters? Give one example of each.",
          "Write any two effects of a disaster on the economy of a nation.",
          "Write any two administrative problems that arise during a disaster.",
          "What is a mock drill? Write any two of its objectives.",
          "What is first aid? Write any two of its objectives.",
          "Write the names of any four articles in a first aid box.",
          "Write the helpline numbers of the police, the fire fighting force, the ambulance and the disaster control unit.",
          "What is the role of the District Collector in disaster management?",
          "Give reasons: Direct participation of citizens is necessary in disaster management.",
          "Give reasons: Mock drill is useful.",
          "Give reasons: Effective disaster management makes us well prepared for the future.",
          "Write the reasons for the increase in man-made disasters after the Second World War."]: P.Q(q)
P.Q("Complete the following table of the disaster management authorities.", keep=True)
P.table([("Level of authority", "Chairman"), ("National", "Prime Minister"), ("State", "______"), ("District", "______"), ("Taluka", "______"), ("Village level committee", "______")], widths=[9, 8])

P.section("SECTION D: THEORY & NUMERICALS (3 MARKS)")
for q in ["Classify disasters into types with two examples of each type.",
          "Explain the effects of a disaster on the social, political and administrative life of the affected area.",
          "Explain the three phases of a disaster which are important for the common citizens.",
          "Explain pre-disaster management.",
          "Explain post-disaster management.",
          "Write any three objectives of disaster management.",
          "Write the functions of the district disaster control unit.",
          "Write a note on the National Disaster Response Force.",
          "Identify the type of each disaster: Terrorism, Soil erosion, Hepatitis, Forest fire, Cyclone, Child labour."]: P.Q(q)
P.Q("Observe the following flow chart of the structure of the disaster management authority and answer the questions.", keep=True); P.picture(f"{T}/auth.png", 16.0)
P.parts(["(a) Name the authority A.", "(b) Name the committee B.", "(c) Who is the chairman of the authority at the state level?"])
P.Q("Complete the following table for the two disasters.", keep=True)
P.table([("Disaster", "Symptoms / warning", "Effects", "Remedy"), ("Flood", "______", "______", "______"), ("Earthquake", "______", "______", "______")], widths=[3, 4.7, 4.7, 4.7])

P.section("SECTION E: LONG ANSWER (4 MARKS)")
for q in ["What is disaster management? Explain its objectives.",
          "Explain the effects of disasters on the economic, social, political, administrative, environmental and medical aspects.",
          "Explain the structure of the disaster management authority in our country and the Disaster Management Act, 2005.",
          "Explain first aid, its objectives and the material required in a first aid kit.",
          "What is a mock drill? Explain its objectives and how it helps in disaster management.",
          "Write any four precautions which you should follow in daily life to avoid disasters.",
          "Which aspects of disaster management would you check for your school? Why?"]: P.Q(q)
print(P.save(os.path.join(ROOT, "Ch10_Disaster_Management", "Ch10_Disaster_Management_Question_Bank.docx"), "Disaster Management – Question Bank"))
