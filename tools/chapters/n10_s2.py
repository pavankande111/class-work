"""Gurukul NOTES – Std 10 Science & Technology Part 2, Ch 10 Disaster Management."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import n10_s2_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- checks (book data) ----------------
HELP = {"Police": 100, "Fire fighting force": 101, "Ambulance": 102, "Disaster Control Unit": 108}
assert len(set(HELP.values())) == 4
KIT = ["Bandage strips of different size", "Wound gauze", "Triangular and circular bandage", "Medicated cotton", "Hand gloves", "Clean and dry cloth pieces", "Soap",
       "Antiseptic (Dettol / Savlon)", "Safety pins", "Blade", "Small pins", "Needle", "Band aid", "Torch", "Scissor", "Thermometer", "Petroleum jelly"]
assert len(KIT) == 17                       # book lists 17 items
PHASES = ["Pre-disaster", "Warning", "Emergency", "Rehabilitation", "Recovery", "Reconstruction"]
assert len(PHASES) == 6
LEVELS = [("National", "Prime Minister"), ("State", "Chief Minister"), ("District", "Collector"), ("Taluka", "Tahsildar"), ("Village", "Sarpanch")]
assert len(LEVELS) == 5

N = Notes("SCIENCE & TECHNOLOGY – II", "Ch10", class_label="10")
N.title("Chapter 10 : Disaster Management", "Complete notes for SSC Board  •  explanations, charts and all exercise answers")
N.box("key", "Chapter at a glance", ["Disaster – definition (United Nations), types of disaster", "Effects / impact of disaster; nature and extent (scope) of disaster",
      "Disaster management – objectives, pre- and post-disaster management, disaster management cycle, structure of authority, NDRF",
      "First aid and emergency action, transport of patients, first aid kit, safety symbols, mock drill, helplines"])
N.box("remember", "Can you recall? – quick answers", ["<b>1. Disaster:</b> a sudden dangerous event causing huge loss of life and property.",
      "<b>2–3.</b> Disasters in our area (e.g. flood, drought, landslide, fire, road accident) – effects: loss of life, homes and crops; roads and bridges damaged; water contaminated; epidemics; shortage of food; people displaced."])

N.h1("1. Disaster")
N.para("Dangerous events occurring in the environment are called <b>disasters</b>. Main <b>natural disasters</b>: floods, wet and dry famine, cyclones, earthquakes, volcanoes, etc. – ‘<b>all of a sudden</b>’ troubles to mankind. "
       "The environment is also damaged by use of natural resources for development, leading to sudden, unexpected disasters – <b>man-made disasters</b>.", after=2)
N.box("def", "Definition – United Nations", ["Disaster is ‘<b>the sudden event that leads to the huge loss of life and property</b>’. The words ‘<b>huge</b>’ and ‘<b>sudden</b>’ are important.",
      "As a disaster occurs suddenly, it <b>cannot be predicted</b> and precautions are not possible; there are <b>long-term effects</b> on society – economic, social, cultural, political, law and administration."])
N.bullets(["No two disasters are similar; the <b>period</b> of each is different – some are <b>short-term</b>, some <b>long-term</b>; reasons are also different.",
           "From the nature of a disaster, we can find which component of the environment will be affected more."])
N.box("ex", "Can you tell? – two main types of disasters; other classification", ["<b>Two main types: natural and man-made.</b>",
      "<b>Catastrophic (short, violent) disasters:</b> cyclones in Odisha, earthquakes of Gujarat and Latur, frequent cyclones of coastal Andhra Pradesh – total chaos and huge loss, but life returns to normal in a short time.",
      "<b>Long-duration disasters:</b> after-effects are severe or increase with time – famine, crop problems, strikes of workers, rising levels of oceans, desertification."])
N.box("act", "Let’s discuss (Fig. 10.1) / Internet is my friend", ["Identify disasters in pictures (flood, earthquake, landslide, fire), discuss their effect on public life and how losses could have been reduced: early warning, safe construction, evacuation, awareness, not building on river banks and slopes."])

N.h1("2. Types of Disasters")
N.figure(fig["types"], 16.5, "Classification of disasters (as given in the textbook)")
N.table([["Type", "Sub-type", "Examples"], ["Geophysical", "Geological", "Earthquake, volcano, tsunami, landslides, land-fall, erosion, alkalization, flooding"],
         ["", "Atmospheric", "Hot and cold waves, snow-storms, snowfall, cyclones, hail storm, drought, flood, meteorite, sun spots"],
         ["Biological", "Plant", "Forest fire, fungal disease spreading (blister), weeds (aquatic, carrot grass, common grass)"],
         ["", "Animal", "Infectious viruses, bacteria (cholera, malaria, hepatitis, plague), insects, bite of poisonous animals"],
         ["Man-made", "Unknown", "Poisonous gases, atomic test, unplanned action, accident"], ["", "International", "War, fire, bomb blast, forced migration, terrorism, rapes, child labour"]], widths=[3.0, 3.0, 11.0])
N.shade_header()
N.box("remember", "Can you recall? – effects of some disasters", [
    "<b>Flood:</b> bridges collapse, coastal / low-lying villages flooded, crops and houses destroyed, shortage of food and drinking water, epidemics.",
    "<b>Dry famine (drought):</b> shortage of water and food, crop failure, death of cattle, migration, malnutrition, farmers’ debts.",
    "<b>Earthquake:</b> houses and buildings collapse, cracks in land, landslides, fires, tsunami (if under sea), many deaths and injuries.",
    "<b>Forest fire:</b> uncontrolled fire in forest (natural – lightning, friction; or man-made); destroys trees, wildlife and habitats, increases CO<sub>2</sub> and smoke pollution, soil erosion, loss of biodiversity."])

N.h1("3. Effects / Impact of Disaster")
N.bullets(["Floods – collapsing of bridges, flooding of coastal villages, shortage of food. Earthquake – collapsing houses, cracks in land. Forest fire and drought adversely affect the environment.",
           "To understand the <b>nature and gravity</b> of a disaster we think: its exact nature, changes in nature before it occurs, how long and how its effects last.",
           "<b>Economy:</b> disasters always affect the economy of the nation, relative to the disaster – e.g. if a port is destroyed, long-lasting effect due to huge reconstruction expenses.",
           "<b>Social leadership:</b> if local leadership is weak, citizens become confused – affects their participation in rescue and rehabilitation.",
           "<b>Administration:</b> if local governing bodies are affected, related departments cannot respond efficiently – the entire system collapses."])
N.figure(fig["effects"], 16.5, "Concept map – effects of disaster (Complete the chart – filled)")
N.box("ex", "Let’s think – accident during sports in school", ["Injury, pain, fear and panic among students; the game stops; teachers busy with first aid and hospital; parents worried; studies disturbed; the school must review safety arrangements."])
N.box("ex", "Use your brain power – effects of a railway accident", [
    "<b>Medical:</b> deaths, serious injuries, mental shock. <b>Economic:</b> loss of coaches, track, compensation and relief expenses. <b>Administrative:</b> trains cancelled or diverted, stress on railway staff, rescue arrangements.",
    "<b>Social:</b> families lose earning members, children orphaned. <b>Professional:</b> passengers miss jobs/exams, trade delayed. <b>Environmental:</b> fire, spilled fuel or chemicals. <b>Political:</b> enquiry, demands for safety and resignation."])

N.h1("4. Nature and Scope (Extent) of Disaster")
N.figure(fig["phases"], 16.5, "Six phases of disaster and three phases important for citizens")
N.numbered(["<b>Phase of emergency:</b> <b>maximum lives can be saved by quick actions</b> in this phase only – search and rescue operations, medical assistance, first aid, restoring communication, removing people from the affected area. Gravity of disaster can be estimated in this phase only.",
            "<b>Transitional phase:</b> <b>rehabilitation</b> starts after the disaster subsides – clearing debris, restoring water supply, repairing roads to bring normalcy. Institutes give money and other help. Offering victims a <b>permanent means of livelihood</b> soothes mental stress – this is <b>true rehabilitation</b>.",
            "<b>Reconstruction phase:</b> <b>highly complicated</b>; begins in the transitional phase; people rebuild buildings, roads and water supply are restored, farming is restarted; it takes a <b>long time</b>."])
N.box("ex", "Let’s think – nature and scope of flood with six points", [
    "<b>1. Pre-disaster:</b> study flood-prone areas, build embankments, make plans, store food & boats.  <b>2. Warning:</b> IMD rain forecast, dam water release warning – evacuate low areas.",
    "<b>3. Emergency:</b> rescue by boats/NDRF, first aid, shelters, food packets.  <b>4. Rehabilitation:</b> clean debris and mud, disinfect water, prevent epidemics, temporary houses.",
    "<b>5. Recovery:</b> financial help, restart schools, markets and transport.  <b>6. Reconstruction:</b> rebuild houses on higher ground, repair bridges and roads, restart farming."])
N.bullets(["Most disasters and unprecedented situations have occurred in the <b>Asian continent and the Pacific Ocean region</b>. Such natural imbalance arises largely due to the <b>greed of economic progress</b> of humans.",
           "Old problems have become fierce – increasing <b>population</b> and its needs. Disasters <b>increased after World War-II</b>; instability arises due to <b>economic inequality, racial and religious differences</b>; terrorism, abduction and social differences are now routine.",
           "Harmful chemicals banned in developed countries are still produced in developing and poor countries.",
           "<b>Atomic energy plants</b> are another threat – radiation leakage after a blast at <b>Chernobyl, Ukraine</b> (plant used only for electricity); ill-effects are still experienced. Risk of leakage increases due to carelessness."])
N.box("remember", "Do you know?", ["In <b>2014</b> a huge <b>landslide</b> occurred in village <b>Malin, Tal. Ambegaon, Dist. Pune</b>; the school was later reconstructed."])
N.para("Hence <b>disaster management</b> is the foremost need of all nations. Citizens are the main sufferers, so their <b>direct participation</b> is necessary. Schemes should change with location, time and nature of disaster and not be restricted to a particular period.", after=3)

N.h1("5. Disaster Management")
N.box("def", "Disaster management", ["Disaster management is either <b>prevention of disasters</b>, or <b>making arrangements to face them</b>, or at least <b>achieving the abilities to face them</b>.",
      "It is achieving or improving from time to time the ability to face disasters through <b>scientific and careful observation and analysis of data</b> – preparing an action plan (preventive measures, rehabilitation, reconstruction) and executing it.",
      "<b>Disasters are never planned, but losses due to them can be prevented in a planned manner.</b> There is a close relationship between disaster management and public participation."])
N.h2("Objectives of disaster management (Exercise Q3 c)")
N.numbered(["Saving human life during the calamity and release (rescue) of people.", "Supply of essential commodities to reduce the effect of disaster.", "Restoring human life in the region by creating reconciliation.",
            "Rehabilitating disaster victims.", "Taking protective measures so that such a disaster does not recur in future and its intensity is reduced."])
N.h2("Pre-disaster and post-disaster management")
N.figure(fig["prepost"], 16.0, "Two parts of disaster management")
N.h2("Disaster management cycle (Observe)")
N.figure(fig["cycle"], 16.0, "Main aspects of disaster management cycle")
N.box("ex", "Observe – explain each aspect for an earthquake", [
    "<b>Preparation:</b> earthquake-resistant buildings, building codes, emergency kits, drills.  <b>Redemption (mitigation):</b> avoid construction on faults and weak soil, retrofit old buildings.",
    "<b>Preparedness:</b> trained rescue teams, hospitals and shelters ready, people know ‘drop, cover, hold’.  <b>Impact:</b> magnitude measured on seismograph; damage and casualties assessed.",
    "<b>Response:</b> immediate search and rescue from debris, first aid, food, water and tents.  <b>Resurgence:</b> temporary shelters, restoring power, water, roads; link to normal life.",
    "<b>Restoration:</b> permanent reconstruction, livelihood support, lessons used for national development and better planning."])
N.box("act", "Try this – pre-disaster plan for school / home", ["Factors: location (near river, hill, highway, factory), building strength, number of exits and staircases, fire extinguishers, first aid kits, emergency phone numbers, evacuation map and assembly point, trained teachers and students, electric wiring, gas cylinder safety, regular mock drills."])
N.box("remember", "Always remember", ["Though avoidance of <b>natural disasters is impossible</b>, loss can be <b>minimised</b>. <b>Man-made disasters can be avoided.</b>", "Helping each other in the crisis of disaster is our <b>ethical responsibility</b>."])

N.h1("6. Structure of Disaster Management Authority")
N.para("<b>Disaster Management Act, 2005</b> has been passed in our country. An authority is established at government level for control and coordination from national to village level.", after=2)
N.figure(fig["authority"], 15.0, "Structure of Disaster Management Authority")
N.bullets(["<b>District Disaster Management Authority:</b> the <b>district collector</b> is responsible for disaster management and rehabilitation schemes – planning, coordinating, controlling, giving instructions and reviewing; designs schemes for each district separately for each type of disaster and gets them sanctioned from state-level authorities.",
           "<b>District-wise Disaster Control Unit (Exercise Q3 a):</b> established <b>immediately</b> after the impact of disaster or getting intimation; reviews various aspects; keeps continuous contact with <b>army, air force, navy, telecommunication department, paramilitary forces</b> for help; coordinates with voluntary organisations."])
N.box("act", "Internet is my friend – international organisations", ["1. United Nations Disaster Relief Organization  2. United Nations Centre for Human Settlements  3. Asian Disaster Reduction Centre  4. Asian Disaster Preparedness Centre  5. World Health Organization  6. UNESCO – they give relief funds, early warning, research, training, health and reconstruction help."])
N.box("remember", "Who does what? – National Disaster Response Force (NDRF)", ["Established as per the <b>Disaster Management Act, 2005</b>. Overall <b>12 divisions</b> work in the country; headquarters in <b>Delhi</b>; acts all over the country with help of the army.",
      "In Maharashtra, NDRF works through the <b>State Reserve Police Force</b>. Contribution in rescue in cyclones, cliff-sliding, building collapse, etc. Website: <b>www.ndrf.gov.in</b>."])

N.h1("7. First Aid and Emergency Action")
N.box("def", "Can you tell? – first aid", ["<b>First aid</b> is the immediate primary help given to an injured or sick person <b>before actual medical treatment</b> is available.",
      "<b>How:</b> keep calm, make the place safe, check breathing and pulse, stop bleeding by pressure, clean and bandage wounds, support fractures with splints, cool burns with water, keep the victim warm and comfortable, call ambulance (102 / 108) and shift carefully."])
N.para("Disasters around us: <b>accidents, stampede, injuries in fighting, electric shock, burns, heat shock, snake bite, dog bite, fire due to electric short circuit, epidemics</b>. Sometimes we face disaster due to our own <b>unawareness</b>; safety symbols must not be ignored.", after=2)
N.figure(fig["firstaid"], 15.0, "Objectives of First Aid (Complete the chart – filled)")
N.para("<b>Objectives of first aid:</b> (1) Saving lives  (2) Relieving the pains  (3) Preventing deterioration of condition of victims  (4) Attempt to improve the condition  (5) Giving confidence and mental support  (6) Getting medical help as early as possible.", after=2)
N.h2("Transportation of patients (Exercise Q3 e)")
N.table([["Method", "How", "When / why"], ["Cradle method", "Rescuer lifts victim in both arms, one under knees and one behind back", "Children and light-weight victims; quick shifting over short distance"],
         ["Carrying on back", "Victim holds rescuer’s neck from behind; rescuer holds thighs", "Conscious victim who can hold on, with leg injury"],
         ["Carrying on two hands (two-hand seat)", "Two rescuers hold each other’s wrists to form a seat; victim sits and holds their shoulders", "Conscious victim unable to walk; longer distance"],
         ["Human crutch / stretcher", "Support victim’s arm over shoulder; stretcher for serious injury", "Minor leg injury / spinal injury, fracture, unconscious victim"]], widths=[4.0, 7.0, 6.0])
N.shade_header()
N.para("The method depends on the <b>condition of the victim</b> – wrong method may increase injury (e.g. spinal injury needs a flat stretcher).", after=2)
N.box("ex", "Let’s think (Fig. 10.2) – precautions during disasters", [
    "<b>A. Earthquake:</b> drop, cover and hold under a strong table; stay away from glass, walls; go to open ground after shaking; do not use lifts.",
    "<b>B. Fire:</b> raise alarm, call 101, switch off electricity and gas, crawl low below smoke, cover nose with wet cloth, use stairs; if clothes catch fire – stop, drop and roll.",
    "<b>C. Snake bite:</b> keep victim calm and still, keep bitten part below heart level, remove tight objects, do not cut or suck the wound, take to hospital for anti-venom immediately."])
N.box("ex", "Observe (Fig. 10.4) – activities and their importance", ["Pictures show first-aid and rescue activities: giving first aid / CPR to an unconscious person, placing in recovery position, supporting an injured person to walk, carrying on back or shoulder, two-person carry. They save lives before medical help arrives. Other activities: bandaging, splinting fractures, stopping bleeding, fire extinguishing."])
N.h2("First aid kit")
N.table([["No.", "Material", "No.", "Material", "No.", "Material"]] + [[str(i + 1), KIT[i], str(i + 7), KIT[i + 6], str(i + 13) if i + 12 < 17 else "", KIT[i + 12] if i + 12 < 17 else ""] for i in range(6)], widths=[1.0, 4.7, 1.0, 4.4, 1.0, 4.4])
N.shade_header()
N.para("Use whatever material is available in the given condition for first aid. <i>Get information:</i> meet the medical officer / doctor of your village about first aid.", after=2)
N.h2("Safety / hazard symbols (Exercise Q8)")
N.figure(fig["hazards"], 15.5, "Hazard warning symbols (simplified drawings)")
N.table([["Symbol", "Meaning", "Disaster if ignored"], ["Flame", "Flammable liquid / gas (petrol, LPG, kerosene)", "Fire, burns, explosion"],
         ["Exploding bomb", "Explosive material (fire-crackers, dynamite)", "Explosion, injury, death, building collapse"], ["Skull and crossbones", "Toxic / poison", "Poisoning, death"],
         ["Corrosion", "Corrosive acids / alkalis", "Severe skin burns, eye damage, damage to metals"], ["Flame over circle", "Oxidiser – makes fire more intense", "Violent fire, explosion"],
         ["Gas cylinder", "Gas under pressure", "Cylinder burst, explosion, gas leak"], ["Exclamation mark", "Harmful / irritant", "Skin and eye irritation, allergy"],
         ["Health hazard", "Causes cancer, organ damage", "Long-term illness"], ["Dead tree and fish", "Hazardous to environment", "Water and soil pollution, death of aquatic life"]], widths=[4.0, 6.5, 6.5])
N.shade_header()

N.h1("8. Mock Drill")
N.box("def", "Mock drill", ["A <b>practice to check the preparedness</b> of facing a disaster. A virtual / apparent situation of disaster is created to check the <b>reaction time</b>; trained personnel perform their responsibilities to check execution of the plan and efficacy of the system."])
N.para("Fire fighters arrange mock drills on fire in schools – <b>extinguishing fire, rescuing people trapped on higher floors, rescuing persons whose clothes caught fire</b>. Police and voluntary organisations also arrange them.", after=2)
N.h2("Objectives of mock drill")
N.numbered(["Evaluating the response to the disaster.", "Improving coordination between various departments of disaster control.", "Identification of own abilities.", "Improving the ability of quick response.",
            "Checking the competency of planned actions.", "Identifying possible errors and risks."])
N.box("remember", "Always remember", ["1. Do not make chaos and push each other on the school staircase.", "2. Remember helplines – <b>Police 100, Fire fighting force 101, Ambulance 102, Disaster Control Unit 108</b>.",
      "3. Follow traffic rules; look left and right while crossing.", "4. Do not touch any unclaimed object. Do not spread rumours.", "5. Do not make chaos at crowded places."])

# ---------------- exercise ----------------
N.h1("Textbook Exercise – Answer Points")
N.h2("Q1. Complete the table")
N.table([["Disaster", "Symptoms (signs)", "Effects", "Remedy"],
         ["Motor accident", "Over-speeding, rash driving, bad roads", "Injury, death, traffic jam", "Follow traffic rules, helmet/seat belt, first aid, call 108"],
         ["Land sliding", "Heavy rain, cracks on slopes, falling stones", "Houses buried, roads blocked, deaths", "Afforestation, retaining walls, evacuate slopes"],
         ["Forest fire", "Dry season, smoke, high temperature", "Loss of trees, wildlife, pollution", "Fire lines, watch towers, ban on burning"],
         ["Theft", "Unlocked houses, crowds, careless behaviour", "Loss of property, fear", "Locks, CCTV, alertness, inform police (100)"],
         ["Riot", "Rumours, tension, provocative speech", "Violence, injury, property damage, curfew", "Do not spread rumours, maintain peace, police help"],
         ["War", "Border tension, military build-up", "Huge loss of life and property, migration", "Peace talks, diplomacy, shelters, civil defence"],
         ["Epidemic", "Many people with same illness", "Many deaths, hospitals overloaded", "Vaccination, clean water, hygiene, isolation"],
         ["Drought", "Scanty rainfall, dry wells", "Crop failure, water and fodder shortage", "Water conservation, rainwater harvesting, drought-resistant crops"],
         ["Locust attack", "Swarms of locusts, warm humid weather", "Crops eaten, famine", "Insecticide spray, early warning, digging egg beds"],
         ["Financial crisis", "Falling markets, bank failures", "Unemployment, poverty", "Savings, government relief, sound policies"],
         ["Flood", "Very heavy rain, rising river level", "Villages submerged, crops and houses lost, epidemics", "Embankments, early warning, evacuation, dams"],
         ["Famine", "Crop failure, rising food prices", "Starvation, malnutrition, migration", "Food storage, public distribution, irrigation"]], widths=[2.8, 4.4, 4.6, 5.2])
N.shade_header()
N.h2("Q2. Write notes")
N.bullets(["<b>(a) Disaster Management Authority:</b> formed under the DM Act 2005; National (Chairman – Prime Minister) → State (Chief Minister) → District (Collector) → Taluka (Tahsildar) → Village committee (Sarpanch); coordinates with warning agencies, social organisations, rescue systems and the public.",
           "<b>(b) Nature of disaster management:</b> six phases – pre-disaster, warning, emergency, rehabilitation, recovery, reconstruction; for citizens three phases matter – emergency (save lives), transitional (rehabilitation), reconstruction (long, complicated).",
           "<b>(c) Mock drill:</b> see Section 8 – definition, fire drill in schools, six objectives.",
           "<b>(d) Disaster Management Act, 2005:</b> passed by Government of India; set up a structure of authorities from national to village level for control and coordination; NDRF (12 divisions, HQ Delhi) established under it."], sym="▪")
N.h2("Q3. Answer the following")
N.bullets(["<b>(a) Role of district disaster control unit</b> – see Section 6.",
           "<b>(b) Reasons for increase in human disasters after World War-II:</b> increasing population and its needs; greed for economic progress; economic inequality, racial and religious differences; terrorism, abduction; production of harmful chemicals in developing countries; atomic energy plants and weapons; overuse of resources.",
           "<b>(c) Objectives of disaster management</b> – see Section 5.",
           "<b>(d) Why first-aid training is essential:</b> victims need help before medical treatment; trained persons can save lives, prevent condition from worsening, relieve pain, avoid wrong handling (e.g. moving spinal injury), and help classmates and people around; we may face accidents, burns, bites anywhere.",
           "<b>(e) Methods of transportation of patients:</b> cradle method, carrying on back, carrying on two hands (two-hand seat), stretcher – chosen according to condition of the victim so that injury does not increase."], sym="▪")
N.h2("Q4. School disaster management structure")
N.para("Chairman – <b>Principal</b> → Vice-principal / supervisor (coordinator) → teams: <b>Warning & communication team</b> (teacher + students – alarm, phone calls to 100/101/108), <b>Evacuation team</b> (class teachers, monitors), <b>First-aid team</b> (science teacher, NCC/Scouts), <b>Fire safety team</b> (trained staff), <b>Search & rescue team</b>, <b>Security & transport team</b> → all students and staff; links with parents, local fire station, police, hospital.", after=2)
N.h2("Q5. Two disasters experienced – sample answer")
N.table([["Disaster", "Reasons", "Effects", "Remedial measures"], ["Flood (heavy monsoon)", "Very heavy rainfall, release of dam water, blocked drains, construction on river banks", "Houses and roads under water, school closed, crops lost, diseases", "Evacuation, relief camps, cleaning drains, early warning, no building on flood plains"],
         ["Fire in a shop / house", "Electric short circuit, LPG leak, carelessness", "Loss of property, burns, smoke", "Fire extinguisher, call 101, safe wiring, check gas regulator"]], widths=[3.0, 5.0, 4.5, 4.5])
N.shade_header()
N.h2("Q6. Aspects of disaster management to check in school – why?")
N.para("Strength of building; number and width of staircases and exits; fire extinguishers and their expiry; first-aid kits; electric wiring; emergency phone numbers displayed; evacuation map and assembly point; water storage; training of teachers and students; regular mock drills; safety of laboratory chemicals and gas. <b>Why:</b> large number of children gather in school; quick, orderly response prevents stampede and saves lives.", after=2)
N.h2("Q7. Identify the type of disaster")
N.table([["Disaster", "Type"], ["(a) Terrorism", "Man-made (international)"], ["(b) Soil erosion", "Natural – geophysical (geological)"], ["(c) Hepatitis", "Natural – biological (animal: virus)"],
         ["(d) Forest fire", "Natural – biological (plant) [can also be man-made]"], ["(e) Famine", "Natural – geophysical (atmospheric, long-duration)"], ["(f) Theft", "Man-made"]], widths=[6.0, 11.0])
N.shade_header()
N.h2("Q8. Symbols (Exercise page)")
N.para("The nine symbols are hazard warning signs (exclamation, skull, environment, health hazard, corrosion, flame over circle, flame, exploding bomb, gas cylinder) – meaning and disasters if ignored are given in the table in Section 7. Fig. 10.2 signs: <b>Flammable liquid, Flammable gas, Explosives</b> – fire and explosion if ignored.", after=2)
N.h2("Q9. Explain why it is said so")
N.bullets(["<b>A] Mock drill is useful:</b> it tests our preparedness and reaction time, improves coordination, teaches correct actions, finds mistakes and risks in the plan before a real disaster, and removes panic.",
           "<b>B] Effective disaster management makes us well prepared for future:</b> it studies past disasters scientifically, identifies prone areas, trains people, keeps resources ready and reduces intensity – so losses in future disasters are minimised."], sym="▪")
N.h2("Q10. Properties of pre-disaster management")
N.para("(1) Identifying disaster-prone areas  (2) Collecting information through predictive intensity maps and hazard maps  (3) Special training for disaster management  (4) Increasing public awareness through training programmes and mass media.", after=2)
N.h2("Q11. Pre- and post-disaster management for the pictured disasters")
N.table([["Disaster", "Pre-disaster", "Post-disaster"], ["(a) Gas cylinder leak / fire", "Check regulator and pipe, ISI cylinder, ventilation, keep fire extinguisher", "Close regulator, open windows, no switches or flame, call 101, first aid for burns"],
         ["(b) Stampede / fight injury", "Orderly lines, wide exits, crowd control, no rumours", "First aid, carry injured properly, call 108, inform authorities"],
         ["(c) Flood / storm with lightning", "Follow weather warnings, keep emergency kit, move to higher place", "Avoid flood water and electric wires, drink boiled water, relief camps"],
         ["(d) Cyclone / tornado", "Strong shelters, warnings via radio, secure loose objects, evacuate coast", "Stay inside till all-clear, clear debris, restore power and water, rehabilitation"]], widths=[4.0, 6.5, 6.5])
N.shade_header()
N.box("act", "Projects", ["1. Demonstrate first-aid activities (Std IX textbook) to other classes and make a video.", "2. Form a student group to demonstrate a mock drill in school."])

N.h1("Quick Revision – One-line Answers")
N.table([["Question", "Answer"], ["Disaster (UN)", "Sudden event causing huge loss of life and property"], ["Two main types", "Natural and man-made"], ["Phase in which maximum lives are saved", "Emergency phase"],
         ["True rehabilitation", "Permanent means of livelihood to victims"], ["Most complicated phase", "Reconstruction phase"], ["Disaster Management Act", "2005"],
         ["Chairman – National / State authority", "Prime Minister / Chief Minister"], ["Chairman – District / Taluka / Village", "Collector / Tahsildar / Sarpanch"],
         ["NDRF divisions; headquarters", "12; Delhi"], ["NDRF in Maharashtra works through", "State Reserve Police Force"], ["Radiation leakage example", "Chernobyl, Ukraine"],
         ["Malin landslide", "2014, Ambegaon, Pune"], ["Helplines", "Police 100, Fire 101, Ambulance 102, Disaster Control Unit 108"], ["Items in first aid box (book)", "17"]], widths=[8.5, 8.5])
N.shade_header()
N.box("board", "Board exam tips", ["Learn the authority flow chart with chairmen – frequently asked.", "Remember helpline numbers, NDRF facts and DM Act 2005.", "For ‘complete the table / chart’ questions, practise the effects concept map and objectives of first aid."])

N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Which words are important in the UN definition of disaster?", ["huge and sudden", "slow and small", "natural and planned", "local and short"], "a"),
        ("Tsunami is a ___ disaster.", ["biological", "geological", "man-made", "atmospheric"], "b"),
        ("Plague is a ___ disaster.", ["geological", "atmospheric", "biological", "man-made"], "c"),
        ("Maximum lives can be saved in the", ["reconstruction phase", "emergency phase", "transitional phase", "recovery phase"], "b"),
        ("Rehabilitation work starts in the", ["emergency phase", "transitional phase", "warning phase", "pre-disaster phase"], "b"),
        ("The Disaster Management Act was passed in", ["1994", "2000", "2005", "2014"], "c"),
        ("Chairman of the National Disaster Management Authority is", ["President", "Prime Minister", "Home Minister", "Chief Justice"], "b"),
        ("At district level disaster management is headed by the", ["Tahsildar", "Collector", "Sarpanch", "Chief Minister"], "b"),
        ("Number of NDRF divisions in the country is", ["8", "10", "12", "14"], "c"),
        ("In Maharashtra, NDRF works through", ["CRPF", "State Reserve Police Force", "Home Guards", "NCC"], "b"),
        ("Helpline number of fire fighting force is", ["100", "101", "102", "108"], "b"),
        ("Radiation leakage occurred at an atomic energy plant at", ["Chernobyl", "Tarapur", "Kalpakkam", "Bhopal"], "a"),
        ("Malin landslide (2014) occurred in district", ["Satara", "Raigad", "Pune", "Nashik"], "c"),
        ("A practice to check preparedness for a disaster is", ["first aid", "mock drill", "rehabilitation", "reconstruction"], "b")])
N.answer_key()
N.coverage(["disasters", "floods", "famine", "cyclones", "earthquakes", "volcanoes", "man-made disasters", "United Nations", "huge", "sudden", "short-term", "long-term", "Odisha", "Gujarat",
    "Latur", "Andhra Pradesh", "desertification", "rising levels of oceans", "Geophysical", "Geological", "Atmospheric", "Biological", "tsunami", "land-fall", "alkalization", "hail storm",
    "meteorite", "sun spots", "forest fire", "blister", "carrot grass", "cholera", "malaria", "hepatitis", "plague", "poisonous gases", "atomic test", "bomb blast", "forced migration",
    "terrorism", "child labour", "economy", "port", "leadership", "Administrative", "Environmental", "Medical", "Economic", "Political", "railway accident", "Pre-disaster", "Warning",
    "Emergency", "Rehabilitation", "Recovery", "Reconstruction", "Transitional", "true rehabilitation", "Asian continent", "Pacific Ocean", "World War-II", "economic inequality",
    "Chernobyl", "Ukraine", "Malin", "Ambegaon", "2014", "Disaster management", "public participation", "Objectives", "hazard maps", "predictive intensity maps", "Preparation",
    "Redemption", "Preparedness", "Impact of disaster", "Response", "Resurgence", "Restoration", "ethical responsibility", "Disaster Management Act, 2005", "Prime Minister",
    "Chief Minister", "Collector", "Tahsildar", "Sarpanch", "Disaster Control Unit", "army", "air force", "navy", "paramilitary", "United Nations Disaster Relief Organization",
    "Asian Disaster Reduction Centre", "Asian Disaster Preparedness Centre", "World Health Organization", "National Disaster Response Force", "12 divisions", "Delhi",
    "State Reserve Police Force", "ndrf.gov.in", "First aid", "stampede", "electric shock", "burns", "heat shock", "snake bite", "dog bite", "short circuit", "cradle method",
    "carrying on back", "two hands", "Saving lives", "Relieving the pains", "Preventing deterioration", "First aid kit", "Wound gauze", "Medicated cotton", "Antiseptic", "Safety pins",
    "Thermometer", "Petroleum jelly", "Flammable", "Explosive", "Mock drill", "reaction time", "fire fighters", "Police 100", "101", "102", "108", "rumours", "unclaimed object"])
out = os.path.join(ROOT, "NOTES", "S2_Ch10_Disaster_Management", "S2_Ch10_Disaster_Management_Notes.docx")
print(N.save(out, "Disaster Management – Notes"))
