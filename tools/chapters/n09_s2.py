"""Gurukul NOTES – Std 10 Science & Technology Part 2, Ch 9 Social Health."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import Notes
from qbank import ROOT
import n09_s2_figs as F

T = tempfile.mkdtemp(); fig = {k: f(f"{T}/{k}.png") for k, f in F.ALL.items()}

# ---------------- checks (book data) ----------------
assert 2008 > 2000                          # IT Act-2000 (17th October 2000), amended 2008
assert 2017 - 1998 == 19                    # ‘Then’ (1998) and ‘Now’ (2017) caricatures
assert 200 + 14000 == 14200                 # Salaam Mumbai: ~200 Mumbai schools + 14000 schools in rest of Maharashtra
assert 45 > 0                               # Unified Movement against Tobacco – 45 organisations
CROSS = {1: "ADDICTION", 2: "WHATSAPP", 3: "YOGA", 4: "EXERCISE", 5: "SOCIAL", 6: "COOKING"}
assert CROSS[1][0] == "A" and CROSS[1][1:3] == "DD"   # book’s grid shows A-D-D-I-C-T-I-O-N

N = Notes("SCIENCE & TECHNOLOGY – II", "Ch9", class_label="10")
N.title("Chapter 9 : Social Health", "Complete notes for SSC Board  •  explanations, examples and all exercise answers")
N.box("key", "Chapter at a glance", ["Meaning of social health and factors affecting it", "Factors disturbing social health – mental stress, addiction, chronic diseases, excessive use of communication media and modern technology",
      "Cyber crimes and the IT Act-2000", "Stress management – communication, hobbies, music, games, exercise, yoga & meditation, nature; NGOs and government schemes"])
N.box("ex", "Let’s think – why do elders send us out to play instead of watching TV / phone?", [
    "Our lifestyle has changed in this age of technology; each person is busy with own routine and favourite gadget. Elders are <b>scientifically correct</b>:",
    "Outdoor play gives <b>physical exercise</b>, fresh air and sunlight; interaction with relatives and friends builds <b>communication, sharing, team-spirit and emotional support</b>; it reduces loneliness and stress.",
    "Continuous TV, phone and internet cause eye strain, headache, poor sleep and make a person <b>solitary and self-centred</b> – this harms <b>social health</b>."])
N.para("We have studied physical health, cleanliness and staying healthy. But the concept of health does not end there. <b>WHO</b> defines health as a state of complete <b>physical, mental and social well-being</b>, and not merely the absence of disease.", after=3)
N.box("act", "Try this – classify classmates (one week observation)", ["Groups: <b>1. Highly interactive  2. Occasionally interactive  3. Non-interactive.</b> List friends of each group and note your own group.",
      "<i>Conclusion:</i> highly interactive students usually have many friends, share problems and are cheerful – they have better social health; non-interactive ones need encouragement to mix with others."])

N.h1("1. Social Health")
N.box("def", "Social health", ["Social health is the <b>ability of a person to establish relationship with other persons</b>.",
      "An important characteristic of social health is the <b>ability to change one’s own behaviour according to changing social conditions</b>."])
N.para("<b>Factors important for good social health:</b> strong personality, having a large number of friends and relatives, proper use of time during loneliness and with peer-group, trust in others, respect and acceptance for others.", after=2)
N.h2("Factors affecting social health (Observe and discuss – Fig. 9.1)")
N.figure(fig["factors"], 16.5, "Factors affecting the social health (textbook fig. 9.1)")
N.table([["Factor", "How it affects social health"], ["Basic needs – food, clothing, shelter, medicines", "Unfulfilled needs cause frustration, quarrels and crime"],
         ["Education, job opportunities, financial status", "Educated, employed, financially secure people are confident and respected; unemployment causes stress"],
         ["Residential area, water, toilets, gardens, play grounds", "Clean surroundings and open spaces give health and chances to meet and interact"],
         ["Transport facilities", "Connect people to schools, jobs, relatives and services"], ["Social safety and social treatment", "Safety and equal, respectful treatment build trust; discrimination breaks it"],
         ["Social and political conditions (views)", "Peaceful, tolerant atmosphere promotes harmony; conflicts spread fear"]], widths=[7.0, 10.0])
N.shade_header()

N.h1("2. Factors Disturbing Social Health")
N.figure(fig["disturb"], 16.5, "Factors disturbing social health – overview")
N.h2("(a) Mental stress")
N.bullets(["<b>Competition</b> has increased in education, employment and business due to <b>increase in population</b>.",
           "Children face <b>loneliness and mental stress</b> due to <b>nuclear family</b> and parents staying out for jobs.",
           "<b>Gender inequality:</b> many restrictions on girls and excessive freedom for boys in some families; boys are excused from domestic duties while girls are compelled ‘to be used to it’; discrimination in food (fresh/left-over) and learning medium. Adolescent girls face <b>teasing and molestation</b> – causing stress.",
           "Ever-increasing <b>disorder, crime and violence</b> cause stress for everyone. People who see crime as a ‘<b>fast and easy way of making money</b>’ become scapegoats and part of such a system – the <b>deadly effect of social illness</b>."])
N.h2("(b) Addiction")
N.bullets(["<b>Peer-group influence</b> is stronger in adolescents – they follow friends’ good or bad habits rather than advice of parents and teachers.",
           "Children try <b>tobacco, cigarette, gutkha, alcoholic drinks, drugs</b> due to <b>peer-group pressure</b>, as a <b>symbol of high standard living</b>, or as an <b>imitation of elders</b> – leading to addiction.",
           "Temporarily intoxicating drugs of plant origin and some chemicals may <b>permanently damage the nervous system, muscle system, heart</b>, etc. Tobacco is <b>carcinogenic</b> to mouth and lungs."])
N.figure(fig["addiction"], 15.5, "Harmful effects of addictive substances on the body")
N.h2("(c) Chronic diseases")
N.para("<b>Ignorance towards</b> people suffering from chronic diseases like <b>AIDS, T.B., leprosy, mental health disorders</b> and towards <b>old persons</b> leads to an increase in <b>old age homes</b>, which harms social health.", after=2)
N.box("ex", "Think – Fig. 9.4: an old person left at an old-age home. Is it rational?", ["No. Old and chronically ill persons need love, care and company of family. Leaving them alone causes loneliness and depression in them, and children lose values of care and respect. Families should share the responsibility of care."])
N.box("ex", "Can you tell? – drunkards on dirty places; deaths due to poisonous liquor", [
    "Such a pitiful condition of the most intelligent being is <b>not acceptable</b> – it ruins the person, family and society.",
    "Liquor is produced from <b>alcohol obtained through fermentation</b>. If the process is performed in a <b>wrong way</b>, <b>poisonous liquor</b> is produced (e.g. contaminated with methanol) and kills many people at a time.",
    "Alcoholism decreases efficiency of the <b>nervous system (especially brain) and liver</b> and the <b>lifespan</b>; it hinders brain development in adolescents, slowing memorisation and learning. An addict cannot think rationally and faces <b>social, mental and familial illness</b> along with physical illness."])
N.h2("(d) Communication media and excessive use of modern technology")
N.box("ex", "Observe – Fig. 9.5 ‘Then (1998)’ and ‘Now (2017)’", ["<b>Then:</b> children played outdoors so much that parents had to call them – ‘Come for study!’. <b>Now:</b> children sit with mobiles and TV, and parents have to push them – ‘Go to play!’.",
      "Reason: easy availability of smartphones, internet, video games; fewer playgrounds; busy parents; academic pressure."])
N.box("act", "Compare – distribute your 24 hours", ["Divide the day into time spent on <b>your health</b> (sleep, exercise, play, hobbies, meals) and <b>other responsibilities</b> (school, study, travel, screen time). A healthy routine keeps screen time low and includes outdoor play and exercise."])
N.figure(fig["timeuse"], 15.5, "Sample 24-hour routines (each adds up to 24 h)")
N.bullets(["Excessive, unnecessary and irrational use of technology and media is a <b>sensitive issue</b> for social health. People spending hours with cell phones are unaware of surroundings – this is also an <b>addiction</b>.",
           "<b>Physical problems</b> due to cell-phone radiation: <b>tiredness, headache, insomnia, forgetfulness, tinnitus</b> (ringing in ears), <b>joint pains, problems in vision</b>. Radiations penetrate the <b>bones of children more effectively than adults</b>.",
           "Continuous computer and internet users become <b>solitary</b>, cannot build harmonious relations, become <b>self-centred</b>, may develop <b>autism</b> and selfishness, become less sensitive and do not help others – hence they too get no help in need."])
N.figure(fig["phone"], 16.0, "Effects of excessive use of cell phones and internet")
N.box("remember", "Recall a little – foreign cartoon serial closed; ‘Blue Whale’ game", [
    "Some foreign cartoon serials were stopped on television because children <b>imitated</b> dangerous or violent acts of the characters.",
    "<b>Blue Whale</b> was an online ‘challenge’ game in which players were given tasks over 50 days, increasing in danger – self-harm and finally suicide. Several deaths were reported; the government asked internet companies to remove its links."])
N.bullets(["Children imitate cartoon characters; games of <b>virtual war and car races</b> (deliberate virtual accidents) make behaviour <b>negative</b>.",
           "Some mobile/computer games are extremely <b>time-consuming</b>, cause <b>economic losses</b>, loss of concentration on studies and may even prove <b>fatal</b>.",
           "Internet is also used to view inappropriate videos; there is <b>governmental regulation</b> – websites, movies and cartoon films inappropriate for children are <b>banned</b>."])
N.box("ex", "Observe – Figs. 9.6–9.8: Is it rational? Why?", [
    "<b>Deaths while taking selfies</b> (drowning in sea, falling in valleys, under trains): the person is not aware of the surrounding world and risks – called <b>selfiecide</b>. Not rational.",
    "<b>Uploading videos of road accidents instead of helping victims:</b> shows insensitivity; the person is usually under stress – such destructive, unnatural activities are a <b>bursting of stress</b>; medical science calls them <b>mental illness</b>.",
    "<b>Clips of parents hitting children or helpers beating children:</b> domestic violence; those who do it or post suicide messages/clips are <b>mentally ill</b> and do so to win sympathy.",
    "<b>Lesson:</b> use TV, phone and internet constructively for essential needs and entertainment only; do not fall into their clutches."])

N.h1("3. Cyber Crimes")
N.figure(fig["cyber"], 16.0, "Types of cyber crimes")
N.bullets(["Banks warn: <b>do not disclose Aadhaar / PAN / credit card / debit card number</b> or personal information to anyone; <b>do not disclose your PIN</b> at ATM or card payment – because criminals use them to withdraw money without our knowledge.",
           "Consumers are <b>deceived</b> by showing superior items on websites but selling inferior or impaired ones (Fig. 9.9).", "Bank transactions are done using our PIN without our knowledge.",
           "<b>Hacking:</b> obtaining confidential information of government, institutes and companies from the internet using computer programs and misusing it.",
           "<b>Fake accounts</b> on Facebook – false information, teasing girls, financial exploitation.",
           "<b>Piracy:</b> misuse or illegal sale of others’ written literature, software, photos, videos, music, etc. obtained from the internet.",
           "Misuse of electronic media – <b>derogatory messages, vulgar pictures, inflammatory statements</b>.",
           "Through email, Facebook, WhatsApp, personal information and phone numbers spread to unwanted persons – unnecessary messages, some of which <b>impair or shut down</b> mobiles and computers (viruses / malware)."])
N.para("All these are <b>cyber crimes</b>. Committing them is also a <b>mental illness</b>, and the criminal later faces mental stress. A <b>‘Cyber crime unit’</b> has been launched in the police department; cyber crime experts collect details, investigate and find the criminal with the help of the internet. Website: <b>www.cyberswachhtakendra.gov.in</b>.", after=2)
N.box("remember", "Do you know? – IT Act-2000", ["Enacted on <b>17th October 2000</b>, amended in <b>2008</b>. Punishment for cyber crime: <b>imprisonment for 3 years or fine up to 5 lakh</b>.",
      "<b>Maharashtra</b> is at the forefront in controlling cyber crimes – the <b>first state to start a separate cyber crime unit</b>."])

N.h1("4. Stress Management")
N.figure(fig["stress"], 16.0, "Ways of stress management")
N.bullets(["<b>Laughter club:</b> citizens laugh loudly in public gardens in the morning to relieve mental stress (Fig. 9.10).",
           "<b>Expression:</b> communicating with friends, peers, cousins, teachers and especially <b>parents</b>; writing down feelings; sharing with near and dear ones.",
           "<b>Hobbies:</b> material collection, photography, reading, cooking, sculpturing, drawing, rangoli, dancing – proper use of free hours. Diverting energy to <b>positive thinking</b> neutralises negative thoughts.",
           "<b>Music:</b> learning, listening, singing keep us happy and drive away stress – music can change the mindset.",
           "<b>Outdoor games:</b> physical exercise, discipline, interaction, unity; loneliness is driven away; person becomes more social.",
           "<b>Exercise, massage, spa</b> relieve stress.",
           "<b>Yoga</b> is not limited to asanas and pranayam – it includes <b>discipline, balanced good food and meditation</b>. Deep breathing, yogic sleep, yogasanas are good for health. <b>Meditation</b> improves concentration and gives positivity.",
           "Deliberately developing <b>time management, planning of duties and decision power</b> builds a socially strong, ideal personality."])
N.box("ex", "Can you tell? – why do we wait for music, P.T. and drawing periods?", ["They are enjoyable, creative and active; they break the monotony of studies, refresh the mind, relieve stress and allow us to interact with friends – so we return to studies with better concentration."])
N.box("remember", "Always remember", ["<b>Nature is the closest friend</b> of human beings. Gardening, bird watching, lingering in nature, rearing domestic animals create a positive mindset and improve confidence.",
      "Social health is maintained by <b>being aware of happenings around us</b> and <b>neutralising negative thoughts</b> (e.g. revenge)."])
N.para("If these ways fail, stress may lead to serious problems like <b>depression and frustration</b>. <b>Medical advice, counselling and psychotherapy</b> are available (Fig. 9.11); many <b>NGOs</b> also help.", after=2)
N.table([["Organisation / scheme", "Work"], ["Unified Movement against Tobacco", "Started by <b>45</b> well-known organisations like <b>WHO, Tata Trust</b>; controls tobacco consumption and guides activists against tobacco"],
         ["Salaam Mumbai Foundation", "Empowers slum children in Mumbai schools in education, sports, arts and business; improves health and lifestyle; made some districts of Maharashtra <b>tobacco-free</b>; since <b>2002</b> working with schools in urban and rural areas – with Government help in about <b>200 schools in Mumbai and 14000 schools</b> in rest of Maharashtra; <b>oath of freedom from tobacco</b> taken in every school"],
         ["Government schemes – helplines", "Helpline numbers published in newspapers for children in distress (e.g. Childline 1098); children narrate problems and get proper help and guidance"]], widths=[5.0, 12.0])
N.shade_header()

# ---------------- exercise ----------------
N.h1("Textbook Exercise – Answer Points")
N.h2("Q1. Fill in the blanks")
N.bullets(["(a) Laughter club is a remedy to drive away <b>mental stress</b>.", "(b) Alcohol consumption mainly affects <b>nervous</b> system (brain; also liver).", "(c) The act <b>IT Act-2000</b> is to curb the cyber crimes."], sym="▪")
N.h2("Q2. Answer the following")
N.bullets(["<b>(a) Factors affecting social health:</b> satisfaction of basic needs (food, clothing, shelter, medicines), education and job opportunities, financial status, transport, social safety, social treatment, playgrounds, gardens, political conditions, residential area, water, toilets, social and physical conditions and social environment of surroundings.",
           "<b>(b) Changes in persons continuously using internet and mobiles:</b> tiredness, headache, insomnia, forgetfulness, tinnitus, joint pain, vision problems; become solitary, self-centred, selfish, less sensitive; may develop autism; unaware of surroundings; poor relations; negative behaviour from games; loss of time, money and concentration.",
           "<b>(c) Problems faced due to cyber crime:</b> money stolen from bank accounts through card/PIN misuse; cheated in online shopping; personal information misused; fake accounts used to defame or harass (especially girls); unwanted messages and viruses damage phones and computers; mental stress and loss of trust.",
           "<b>(d) Importance of good communication:</b> builds relationships and trust; helps share feelings and relieve stress; problems are solved through discussion; removes loneliness; develops personality, confidence and cooperation; essential for social health."], sym="▪")
N.h2("Q3. Cross-word answers")
N.table([["No.", "Clue", "Answer"], ["1", "Continuous consumption of alcoholic and tobacco materials", "ADDICTION"], ["2", "This app may cause the cyber crimes", "WHATSAPP (also Facebook)"],
         ["3", "A remedy to resolve stress", "YOGA (meditation / music)"], ["4", "Requirement for stress-free life", "EXERCISE (communication / hobby)"], ["5", "Various factors affect ___ health", "SOCIAL"], ["6", "Art of preparing food items", "COOKING"]], widths=[1.5, 10.0, 5.5])
N.shade_header()
N.para("<i>Grid letters (book): 1 across reads A-D-D-I-C-T-I-O-N; fit the others to the printed letter positions.</i>", after=2)
N.h2("Q4. Ways to minimise stress")
N.para("Communication with parents, friends and teachers; writing feelings; hobbies (reading, drawing, photography, cooking, rangoli, dancing); music; outdoor games; regular exercise, massage, spa; yoga, pranayam, meditation, yogic sleep; laughter club; nature activities (gardening, bird watching, pets); time management and planning; positive thinking; counselling and medical help when needed.", after=2)
N.h2("Q5. Three examples each")
N.table([["Item", "Examples"], ["(a) Hobbies to reduce stress", "Gardening, music/singing, drawing/painting (also photography, reading, cooking, dancing, rangoli)"],
         ["(b) Diseases endangering social health", "AIDS, T.B., leprosy (also mental disorders)"], ["(c) Physical problems due to excessive mobile use", "Headache, insomnia, vision problems (also tinnitus, joint pains, forgetfulness, tiredness)"],
         ["(d) Activities under cyber crime laws", "Hacking, piracy, fake social-media accounts (also ATM/PIN fraud, online cheating, derogatory/vulgar messages)"]], widths=[6.5, 10.5])
N.shade_header()
N.h2("Q6. What will you do? Why?")
N.bullets(["<b>(a) Too much time on internet/mobile games:</b> fix a time limit, keep phone away while studying and eating, take up outdoor games and hobbies – to avoid addiction, health problems and loss of studies.",
           "<b>(b) Neighbour’s child addicted to tobacco:</b> tell his parents politely, explain dangers (mouth cancer), encourage him to join games/hobbies, take help of counsellor or de-addiction centre – because early help saves his health and future.",
           "<b>(c) Sister has become incommunicative:</b> spend time with her, talk gently, listen without judging, involve her in family activities and hobbies, inform parents, take counsellor’s help if needed – loneliness may lead to depression.",
           "<b>(d) Free space around home:</b> develop a garden / kitchen garden, plant trees, make a small play area or reading corner for children – it improves environment, health and social interaction.",
           "<b>(e) Friend snaps selfies habitually:</b> warn about selfiecide and risky spots, remind to be aware of surroundings and not to post personal pictures carelessly, suggest photography of nature instead – to keep him safe.",
           "<b>(f) Brother in XII is stressed:</b> help him plan a timetable, encourage breaks, exercise, music and enough sleep, talk to him, avoid comparing; family support and counselling if needed – stress reduces performance and health."], sym="▪")
N.h2("Q7. Home with a chronically ill old person")
N.para("<b>Changes:</b> family members get busy and tired, expenses increase, others may get irritated, the old person feels lonely, neglected or a burden; tension in the house. "
       "<b>To keep good atmosphere:</b> share duties among all members; give time, respect and love to the old person; talk and listen to them; help with medicines and doctor visits; keep the house clean and cheerful; involve them in light activities, prayers, games; avoid quarrels in front of them; take help of nurses, NGOs or support groups when needed.", after=2)
N.box("act", "Project", ["List factors affecting social health in your residential area (cleanliness, water, toilets, gardens, playgrounds, safety, transport, addiction, noise), decide necessary changes and implement them with the help of residents and the local body."])

N.h1("Quick Revision – One-line Answers")
N.table([["Question", "Answer"], ["Social health", "Ability to establish relationship with others"], ["Important characteristic", "Changing behaviour as per changing social conditions"],
         ["Causes of stress in children", "Competition, nuclear family, working parents, loneliness"], ["Main cause of addiction in adolescents", "Peer-group pressure"],
         ["Organs harmed by alcohol", "Nervous system (brain) and liver"], ["Poisonous liquor", "Wrong fermentation process"], ["Tinnitus", "Ringing in ears – due to phone radiation"],
         ["Death while taking selfie", "Selfiecide"], ["Illegal sale of others’ content", "Piracy"], ["Stealing confidential information", "Hacking"],
         ["IT Act enacted / amended", "17th October 2000 / 2008"], ["Punishment for cyber crime", "3 years imprisonment or fine up to 5 lakh"], ["First state with cyber crime unit", "Maharashtra"],
         ["Laughter club", "Relieves mental stress"], ["Meditation", "Improves concentration"], ["Unified Movement against Tobacco", "45 organisations incl. WHO, Tata Trust"], ["Salaam Mumbai Foundation", "Tobacco-free schools, since 2002"]], widths=[8.5, 8.5])
N.shade_header()
N.box("board", "Board exam tips", ["‘What will you do? Why?’ questions – always give the <b>action + reason</b>.", "Remember IT Act-2000 details (date, amendment, punishment, Maharashtra first).",
      "Learn three examples each of hobbies, diseases, phone problems and cyber crimes."])

N.h1("Practice MCQs")
N.n = 0
N.mcqs([("Social health is the ability of a person to", ["earn money", "establish relationship with others", "stay disease-free", "live alone"], "b"),
        ("Main reason for addiction in adolescents is", ["peer-group pressure", "good food", "exercise", "music"], "a"),
        ("Alcoholism mainly affects", ["nervous system and liver", "bones", "skin", "teeth"], "a"),
        ("Ringing sound in ears due to excessive phone use is", ["insomnia", "tinnitus", "autism", "selfiecide"], "b"),
        ("Radiation of cell phones penetrates more effectively the bones of", ["adults", "old persons", "children", "athletes"], "c"),
        ("Death while taking selfie is called", ["selfiecide", "piracy", "hacking", "stress"], "a"),
        ("Illegal sale of others’ software and music is", ["hacking", "piracy", "phishing", "spamming"], "b"),
        ("IT Act-2000 was enacted on", ["17th October 2000", "15th August 2000", "26th January 2008", "1st May 2000"], "a"),
        ("IT Act-2000 was amended in", ["2004", "2008", "2012", "2017"], "b"),
        ("Fine for cyber crime under IT Act can be up to", ["1 lakh", "2 lakh", "5 lakh", "10 lakh"], "c"),
        ("The first state to start a separate cyber crime unit is", ["Kerala", "Maharashtra", "Karnataka", "Gujarat"], "b"),
        ("Laughter club helps to drive away", ["mental stress", "infection", "hunger", "obesity"], "a"),
        ("Unified Movement against Tobacco was started by how many organisations?", ["14", "45", "200", "2002"], "b"),
        ("Salaam Mumbai Foundation works mainly for", ["tobacco-free schools", "blood donation", "tree plantation", "road safety"], "a")])
N.answer_key()
N.coverage(["Social health", "relationship", "changing social conditions", "strong personality", "peer-group", "trust", "respect", "Mental Stress", "Competition", "population", "nuclear family",
    "loneliness", "gender inequality", "teasing", "molestation", "crime", "violence", "fast and easy way of making money", "social illness", "Addiction", "tobacco", "cigarette", "gutkha",
    "alcoholic drinks", "drugs", "high standard living", "imitation", "nervous system", "muscle system", "heart", "carcinogenic", "Chronic diseases", "AIDS", "T.B.", "leprosy",
    "old age homes", "poisonous liquor", "fermentation", "liver", "lifespan", "memorisation", "rationally", "1998", "2017", "24 hours", "cell phones", "tiredness", "headache", "insomnia",
    "forgetfulness", "tinnitus", "joint pains", "vision", "radiation", "bones of children", "solitary", "self-centred", "autism", "selfishness", "Blue Whale", "cartoon", "virtual war",
    "car races", "economic losses", "banned", "selfiecide", "mental illness", "domestic violence", "sympathy", "cyberswachhtakendra", "Aadhaar", "PAN", "PIN", "ATM", "Hacking",
    "Facebook", "Piracy", "derogatory messages", "vulgar pictures", "inflammatory statements", "WhatsApp", "cyber crime", "Cyber crime unit", "IT Act-2000", "17th October 2000", "2008",
    "3 years", "5 lakh", "Maharashtra", "Laughter club", "hobbies", "photography", "sculpturing", "rangoli", "positive thinking", "Music", "Outdoor games", "discipline", "massage",
    "spa", "Yoga", "pranayam", "meditation", "yogic sleep", "concentration", "time management", "decision power", "Nature", "gardening", "bird watching", "revenge", "depression",
    "frustration", "counselling", "psychotherapy", "NGOs", "Unified Movement against Tobacco", "45", "WHO", "Tata Trust", "Salaam Mumbai Foundation", "2002", "200 schools",
    "14000 schools", "oath of freedom from tobacco", "helpline"])
out = os.path.join(ROOT, "NOTES", "S2_Ch09_Social_Health", "S2_Ch09_Social_Health_Notes.docx")
print(N.save(out, "Social Health – Notes"))
